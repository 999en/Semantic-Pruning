# Potatura semantica delle RFD — glass_22_4, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_glass.csv`
- Dataset: `glass_22_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 27445 |
| RFD dopo il pruning | 14326 |
| RFD rimosse | 13119 |
| Riduzione | 47.8% |
| Gruppi (RHS, soglia RHS) | 106 |
| Cluster totali | 14326 |
| Cluster con più di una RFD | 3097 |
| Cluster da una sola RFD | 11229 |
| RFD con donor set vuoto (non fuse) | 9830 |
| Stima del fattore quadratico (iniziali/finali)^2 | 3.67x |

## Lettura del risultato

La riduzione è 47.8% (13119 regole su 27445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 3097 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=7. Cluster di 13 regole; rappresentante scelta: #16613 `Ca <- (K<=1.2, Mg<=1.5, Si<=1.5) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 16542 | `Ca <- (Al<=0.8, Na<=1.5, Si<=1.5) [RHS<=7]` | 3 | 665 | 1.6428 | 0.1462 | sbilanciata (somma distanze 1.6428 contro 1.0583) |
| 16613 | `Ca <- (K<=1.2, Mg<=1.5, Si<=1.5) [RHS<=7]` | 3 | 623 | 1.0583 | 0.0000 | **rappresentante** |
| 16614 | `Ca <- (Ba<=2, K<=1.5, Mg<=1.5, Si<=1.5) [RHS<=7]` | 4 | 615 | 1.0548 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #16614 ha 4 attributi LHS contro 3 di #16613, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Type, soglia RHS=1. Cluster di 24 regole; rappresentante scelta: #26884 `Type <- (ID<=3, K<=0.1) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 26884 | `Type <- (ID<=3, K<=0.1) [RHS<=1]` | 2 | 11 | 1.2121 | 0.0000 | **rappresentante** |
| 27049 | `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | 2 | 10 | 4.1152 | 0.1818 | sbilanciata (somma distanze 4.1152 contro 1.2121) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #26884 ha la somma di distanze minima (1.2121). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #27049 (4.1152). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.5 | #220 `Na <- (ID<=1, K<=0.1, Si<=1) [RHS<=1.5]` | #12, #14, #53, #105, #349, #352 | condizione ridondante × 6 |
| RHS=Na, soglia 1.5 | #15 `Na <- (Ba<=2, ID<=1, Mg<=0.1, Si<=0.7) [RHS<=1.5]` | #310 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #16 `Na <- (ID<=5, Si<=0.1) [RHS<=1.5]` | #227, #295 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #17 `Na <- (ID<=3, Si<=0.2) [RHS<=1.5]` | #371 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #209 `Na <- (Al<=0.7, Ca<=0, Mg<=0.2, Si<=0.7) [RHS<=1.5]` | #19, #20, #21, #27, #29, #35, #37, #56, #57, #62, #63, #64, #65, #67, #69, #70, #72, #74, #75, #76, #77, #78, #79, #80, #81, #84, #85, #86, #90, #91, #92, #109, #116, #117, #118, #119, #120, #121, #123, #124, #125, #126, #127, #128, #129, #130, #187, #188, #189, #190, #191, #192, #195, #235, #238, #240, #301, #305, #309, #311, #360, #361, #367, #368 | condizione ridondante × 58; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Na, soglia 1.5 | #236 `Na <- (Al<=0, Ca<=3, Mg<=0.1, Type<=1) [RHS<=1.5]` | #22, #374 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #355 `Na <- (Al<=0.2, ID<=3, K<=0, Si<=1.1) [RHS<=1.5]` | #24, #108, #110, #377 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #223 `Na <- (ID<=2, K<=0, Si<=0.6) [RHS<=1.5]` | #25, #96, #98, #363 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #26 `Na <- (Al<=0.2, Ca<=3, K<=0, Mg<=0.3, Type<=1) [RHS<=1.5]` | #375, #376, #383 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.5 | #237 `Na <- (Al<=0, Ca<=4, Mg<=0.3, Type<=0) [RHS<=1.5]` | #32, #33, #34, #38, #239, #321, #380, #381 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.5 | #146 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.5]` | #36, #88, #89, #94, #147, #308, #364 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.5 | #44 `Na <- (Ca<=1, ID<=15, K<=0.4, Mg<=1.5, Si<=0.8, Type<=0) [RHS<=1.5]` | #39, #40, #42, #133, #135, #136, #138, #140, #269, #277, #278 | sbilanciata × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.5 | #174 `Na <- (Al<=0.4, Ca<=1, ID<=9, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #41, #51, #137, #141, #164, #178, #199, #201, #259, #264, #266, #276 | condizione ridondante × 7; sbilanciata × 5 |
| RHS=Na, soglia 1.5 | #153 `Na <- (Al<=0.3, Ca<=1, ID<=13, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #43, #159, #160, #161, #162 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #332 `Na <- (Ca<=1, ID<=7, Mg<=0.5, Si<=0.5) [RHS<=1.5]` | #46, #258 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #185 `Na <- (ID<=8, Si<=0.1, Type<=0) [RHS<=1.5]` | #52, #104, #218, #241, #290, #292, #294, #338, #339, #340, #356, #357 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #71 `Na <- (Al<=0.4, Ca<=2, Mg<=0.7, Si<=0.4, Type<=0) [RHS<=1.5]` | #68, #114, #115 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #335 `Na <- (Al<=0.4, ID<=6, Mg<=1.5, Si<=0.3) [RHS<=1.5]` | #99, #336, #337, #373 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #343 `Na <- (Al<=0.3, ID<=15, Mg<=1.3, Si<=0.1) [RHS<=1.5]` | #100, #101, #102, #157, #158, #166, #214, #242, #243, #265, #267, #291, #372 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #341 `Na <- (Al<=0.3, ID<=13, Mg<=0.7, Si<=0.3) [RHS<=1.5]` | #103, #131, #358, #370 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #112 `Na <- (Al<=0.3, Ca<=2, K<=0.3, Mg<=0.8, Si<=0.6, Type<=0) [RHS<=1.5]` | #111, #113 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #331 `Na <- (Ca<=1, ID<=4, Mg<=0.5, Si<=0.6) [RHS<=1.5]` | #139, #151, #172, #176, #203, #244, #257, #272, #274 | condizione ridondante × 9 |
| RHS=Na, soglia 1.5 | #148 `Na <- (Ca<=1, Fe<=0, ID<=4, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #228 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #149 `Na <- (Ca<=1, Fe<=0, ID<=7, Mg<=1.5, Si<=0.5) [RHS<=1.5]` | #226, #230 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #167 `Na <- (Al<=0.9, Ca<=1, ID<=15, Mg<=0.3, Si<=0.7) [RHS<=1.5]` | #152, #165, #270, #286 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #328 `Na <- (Ca<=1, ID<=14, Mg<=0.2, Si<=0.6) [RHS<=1.5]` | #163, #170, #173, #177, #204, #245, #247, #249, #250, #256, #273, #285 | condizione ridondante × 12 |
| RHS=Na, soglia 1.5 | #347 `Na <- (Al<=0.2, ID<=15, Mg<=0.2, Si<=0.4) [RHS<=1.5]` | #169 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #183 `Na <- (Al<=1.2, Ca<=1, ID<=15, Mg<=0.1, Si<=0.7) [RHS<=1.5]` | #200, #248, #252, #254, #268 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #327 `Na <- (Ca<=1, ID<=3, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #261 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #318 `Na <- (Al<=0.3, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1.5]` | #322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #319 `Na <- (Al<=0.1, Mg<=0.1, Si<=1, Type<=0) [RHS<=1.5]` | #323 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #329 `Na <- (Ca<=1, ID<=15, Mg<=0.2, Si<=0.3) [RHS<=1.5]` | #348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #344 `Na <- (Al<=0.2, ID<=10, Mg<=1.3, Si<=0.4) [RHS<=1.5]` | #345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #397 `Na <- (Al<=0.2, Ca<=3, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #483, #541, #551, #688, #697 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #456 `Na <- (Ca<=1, ID<=7, K<=0.4, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #407, #411, #440, #442, #474, #495 | condizione ridondante × 6 |
| RHS=Na, soglia 1.4 | #409 `Na <- (Ca<=1, ID<=15, K<=0.3, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.4]` | #410, #476, #477, #487, #488 | sbilanciata × 5 |
| RHS=Na, soglia 1.4 | #414 `Na <- (Ca<=2, ID<=15, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.4]` | #486 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #507 `Na <- (Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.4]` | #429, #445, #463, #510, #518, #550, #552 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #433 `Na <- (Al<=0.8, Ca<=4, ID<=14, K<=0.4, Si<=0.1) [RHS<=1.4]` | #434, #437, #461, #470, #485, #490, #542, #543, #544, #545, #554, #569 | sbilanciata × 5; condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.4 | #558 `Na <- (Ca<=2, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.4]` | #436, #643, #644, #645 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #475 `Na <- (Al<=0.2, Ca<=1, ID<=15, K<=0.4, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #439 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #493 `Na <- (Al<=0.4, Ca<=1, ID<=14, K<=0.4, Mg<=0.1, Si<=0.9) [RHS<=1.4]` | #441 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #444 `Na <- (Ca<=2, ID<=11, K<=0.4, Mg<=0.2, Si<=0.2) [RHS<=1.4]` | #454, #455, #460, #555 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.4 | #446 `Na <- (Ca<=1, ID<=14, K<=0.3, Mg<=0.2, Si<=1) [RHS<=1.4]` | #448, #449, #451, #453, #492, #496 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #586 `Na <- (Ca<=0, K<=0.3, Mg<=0.2, Si<=0.7) [RHS<=1.4]` | #464, #465, #466, #515, #516, #517, #533, #536, #539, #574, #578, #580, #582, #662 | condizione ridondante × 14 |
| RHS=Na, soglia 1.4 | #631 `Na <- (Al<=0.1, ID<=8, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #479, #540, #547, #568, #618, #680 | condizione ridondante × 6 |
| RHS=Na, soglia 1.4 | #480 `Na <- (Al<=0.2, Ca<=2, ID<=15, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.4]` | #481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #589 `Na <- (Ca<=1, K<=0, Mg<=1.3, Si<=0.6) [RHS<=1.4]` | #512, #513, #514, #575 | condizione ridondante × 4 |
| RHS=Na, soglia 1.4 | #587 `Na <- (Ca<=2, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1.4]` | #519, #577, #604 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #527 `Na <- (Al<=0.2, Ca<=2, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.4]` | #535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #529 `Na <- (Al<=0.2, Ca<=2, K<=0.3, Mg<=0.2, Si<=1, Type<=0) [RHS<=1.4]` | #530 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #532 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #534 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #537 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #566 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.4]` | #701 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #581 `Na <- (Al<=0.8, Ca<=2, K<=0, Mg<=0.8, Si<=0.6) [RHS<=1.4]` | #690, #696, #703 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.4 | #596 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.6, Type<=0) [RHS<=1.4]` | #700 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #598 `Na <- (Al<=0, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #599, #686 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #632 `Na <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=1.4]` | #617, #619, #633, #635 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #685 `Na <- (Al<=0.2, K<=0, Mg<=0.3, Si<=1, Type<=1) [RHS<=1.4]` | #687, #693 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #976 `Na <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.9) [RHS<=1.3]` | #706, #730, #834 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #710 `Na <- (Al<=0.2, Ca<=3, ID<=5, K<=0, Mg<=1.5) [RHS<=1.3]` | #828, #830, #833, #843 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.3 | #737 `Na <- (Ca<=1, ID<=7, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.3]` | #718, #720, #741, #743, #749, #750 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #739 `Na <- (Ca<=1, ID<=7, K<=0.3, Mg<=1.5, Si<=0.8) [RHS<=1.3]` | #719, #721, #722, #770, #783 | condizione ridondante × 5 |
| RHS=Na, soglia 1.3 | #784 `Na <- (Al<=0.7, Ca<=2, ID<=15, K<=0.2, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #723, #726, #787 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #796 `Na <- (Ca<=1, ID<=5, K<=0, Mg<=1.5) [RHS<=1.3]` | #736, #745, #747, #748, #792, #801, #831, #832, #842, #844, #850 | condizione ridondante × 11 |
| RHS=Na, soglia 1.3 | #837 `Na <- (Al<=0.7, ID<=15, K<=0.3, Mg<=0.7, Si<=0.3) [RHS<=1.3]` | #738, #782, #785, #800, #836, #839, #845, #870 | sbilanciata × 4; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #742 `Na <- (Ca<=1, ID<=11, K<=0.4, Mg<=0.2, Si<=0.3) [RHS<=1.3]` | #848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #755 `Na <- (Ca<=2, ID<=5, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.3]` | #849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #859 `Na <- (Al<=0.1, Ca<=0, K<=0.1, Si<=0.7) [RHS<=1.3]` | #757, #758, #759, #760, #762, #764, #789, #794, #803, #805, #806, #807, #811, #816, #879, #892, #894, #897, #899, #907, #958, #963, #985 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #914 `Na <- (Al<=0, Mg<=0.1, Si<=1.2, Type<=0) [RHS<=1.3]` | #761, #920, #1021 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #775 `Na <- (Al<=0.2, Ca<=2, ID<=8, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.3]` | #776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #825 `Na <- (Al<=0.1, ID<=15, K<=0.3, Mg<=1.4, Si<=1) [RHS<=1.3]` | #779, #869 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #840 `Na <- (Al<=0.2, ID<=10, K<=0.3, Mg<=1.5, Si<=0.4) [RHS<=1.3]` | #780 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #788 `Na <- (Al<=0.1, ID<=8, Si<=0.2) [RHS<=1.3]` | #946, #951, #952, #978 | condizione ridondante × 4 |
| RHS=Na, soglia 1.3 | #905 `Na <- (Ca<=1, K<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #790, #882, #901 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #808 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.3]` | #819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #812 `Na <- (Al<=0.4, Ca<=1, K<=0.3, Mg<=0.1, Si<=0.7, Type<=0) [RHS<=1.3]` | #818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #813 `Na <- (Al<=0.4, Ca<=2, K<=0.2, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #815, #817 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #977 `Na <- (Al<=0.1, ID<=15, K<=0.1, Si<=0.5) [RHS<=1.3]` | #824, #826, #827, #867, #868 | condizione ridondante × 5 |
| RHS=Na, soglia 1.3 | #953 `Na <- (Al<=0.1, ID<=15, Mg<=0.2, Si<=1) [RHS<=1.3]` | #835, #939, #1004 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #855 `Na <- (Al<=0.2, Ca<=2, K<=0.1, Si<=0.1) [RHS<=1.3]` | #926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #862 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.3]` | #903, #904, #959, #967, #969, #970, #993, #1002, #1016, #1019 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #883 `Na <- (Al<=0.2, Ca<=2, K<=0, Mg<=1.5, Si<=0.7) [RHS<=1.3]` | #902, #1013, #1030, #1037 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.3 | #924 `Na <- (Al<=0.1, K<=0.1, Mg<=0, Si<=0.3) [RHS<=1.3]` | #885, #1035 | condizione ridondante × 2 |
| RHS=Na, soglia 1.3 | #889 `Na <- (Al<=0.7, Ca<=2, K<=0, Mg<=0.8, Si<=0.6) [RHS<=1.3]` | #1015, #1029, #1039 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.3 | #911 `Na <- (Al<=0.1, Mg<=0.3, Si<=0.5, Type<=0) [RHS<=1.3]` | #913, #1020 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #912 `Na <- (Al<=0.1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=1.3]` | #917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #1009 `Na <- (Al<=0.1, K<=0.3, Mg<=1.4, Si<=0.6, Type<=0) [RHS<=1.3]` | #1011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #1031 `Na <- (Al<=0.4, K<=0.2, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.3]` | #1022, #1036 | sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #1026 `Na <- (Al<=0, K<=0.3, Mg<=0.7, Si<=1.2, Type<=1) [RHS<=1.3]` | #1032, #1033 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1268 `Na <- (Al<=0.1, ID<=3, Mg<=1.5, Si<=1) [RHS<=1.2]` | #1043, #1089, #1301 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1100 `Na <- (Ca<=1, ID<=3, K<=0.4, Mg<=1.5, Si<=0.9) [RHS<=1.2]` | #1064, #1101, #1127, #1128 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1123 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #1069, #1078, #1186, #1191, #1197, #1231, #1244, #1246, #1257, #1273, #1276, #1310, #1344, #1345 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1195 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #1072, #1130, #1147, #1166, #1187, #1293 | condizione ridondante × 6 |
| RHS=Na, soglia 1.2 | #1073 `Na <- (ID<=5, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #1183, #1298 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1074 `Na <- (ID<=9, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #1085, #1088, #1104, #1118, #1119, #1148, #1157, #1168, #1184, #1294, #1311, #1312, #1330, #1331 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #1075 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #1243, #1275, #1306, #1343 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1076 `Na <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=1.2]` | #1077, #1144, #1169, #1180, #1185, #1307, #1308 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1087 `Na <- (Al<=0.2, Ca<=2, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #1259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1285 `Na <- (Al<=0.2, Ca<=3, ID<=3, K<=0) [RHS<=1.2]` | #1090, #1159, #1303, #1304 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1182 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #1091, #1099, #1173, #1213, #1229, #1254, #1260, #1261, #1332 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1299 `Na <- (Al<=0.1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #1106, #1245, #1356 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #1228 `Na <- (Ca<=1, ID<=2, Mg<=0.1, Si<=0.7) [RHS<=1.2]` | #1107 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1335 `Na <- (Al<=0.1, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.2]` | #1315 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #1357 `Na <- (ID<=15, K<=0.4, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1360, #1414 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1369 `Na <- (Ca<=1, ID<=7, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1358, #1363, #1406, #1409, #1410, #1421, #1422, #1423, #1442, #1446, #1447, #1449, #1451, #1459, #1460, #1461, #1462, #1475, #1477 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 6; sbilanciata × 2 |
| RHS=Na, soglia 1.1 | #1359 `Na <- (Al<=0.8, ID<=4, K<=0.4, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #1413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1373 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1408, #1448 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1390 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1434, #1439 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #1395 `Na <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=1.1]` | #1429, #1479 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1463 `Na <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=1.1]` | #1432, #1441 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #1471 `Na <- (Al<=0.4, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1436, #1437, #1440, #1484, #1485, #1486 | condizione ridondante × 6 |
| RHS=Na, soglia 1 | #1540 `Na <- (Al<=0.2, ID<=11, K<=0.2, Si<=0.1) [RHS<=1]` | #1490, #1500, #1518, #1520 | condizione ridondante × 4 |
| RHS=Na, soglia 1 | #1503 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #1499, #1513, #1521, #1534 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #1596 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #1559, #1569, #1572, #1578, #1579, #1592, #1594, #1608 | condizione ridondante × 8 |
| RHS=Na, soglia 0.9 | #1563 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #1568, #1590, #1591, #1593 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 0.8 | #1615 `Na <- (Al<=0.2, ID<=4, K<=0.4, Mg<=1.5, Si<=0.1) [RHS<=0.8]` | #1619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #1650 `Na <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.8]` | #1621, #1631, #1646 | condizione ridondante × 3 |
| RHS=Na, soglia 0.7 | #1689 `Na <- (Al<=0.1, ID<=4, Si<=0.1) [RHS<=0.7]` | #1670, #1679 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1855 `Mg <- (Al<=0.3, ID<=3, K<=0.2, Na<=0.8, Si<=0.2) [RHS<=1.5]` | #1826, #1887, #1890, #1893, #1916, #2009, #2012, #2100, #2103 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #2013 `Mg <- (Al<=0.5, Ca<=1, ID<=2, Na<=1) [RHS<=1.5]` | #1829, #1860, #1915, #2014, #2016, #2039, #2052, #2069, #2070, #2127 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.5 | #1831 `Mg <- (Al<=0.5, Ba<=1, Ca<=2, Na<=0, Si<=1.5, Type<=1) [RHS<=1.5]` | #1834, #2028, #2029 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1965 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Si<=1.5) [RHS<=1.5]` | #1832, #2030, #2082, #2088, #2095 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.5 | #1847 `Mg <- (Al<=0.6, K<=0.1, Na<=0, Type<=0) [RHS<=1.5]` | #1833, #1962, #1988, #1990, #1996, #2023, #2027, #2054, #2107, #2114, #2115, #2142, #2143, #2144 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1973 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1835 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2004 `Mg <- (Al<=0.4, ID<=2, K<=0) [RHS<=1.5]` | #1840, #1841, #1856, #1857, #1858, #1861, #1864, #1866, #1867, #1868, #1870, #1873, #1876, #1889, #1891, #1894, #1895, #2002, #2034, #2047, #2050, #2084, #2119, #2123 | condizione ridondante × 24 |
| RHS=Mg, soglia 1.5 | #2006 `Mg <- (Al<=0.2, ID<=3, Na<=0.5, Si<=0.2) [RHS<=1.5]` | #1843, #1859, #1869, #1885, #1914, #1924, #1928, #1932, #1934, #1936, #1943, #2102 | condizione ridondante × 12 |
| RHS=Mg, soglia 1.5 | #1902 `Mg <- (Al<=0.7, Ca<=0, Na<=0.5, Si<=0.1) [RHS<=1.5]` | #1844, #1845, #1846, #1904, #1946, #1948, #1949, #1950, #1957, #1963, #1964, #1975, #1976, #1978, #1979, #1980, #2077, #2078, #2085, #2089, #2090, #2091, #2096, #2117 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #2040 `Mg <- (Al<=0, ID<=10, K<=0.1, Na<=1.1) [RHS<=1.5]` | #1863, #2003, #2010, #2042, #2060, #2128, #2129, #2131 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1881 `Mg <- (Al<=0.6, K<=0.2, Na<=0, Si<=0.3, Type<=1) [RHS<=1.5]` | #1989, #1992, #2059 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1898 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.9) [RHS<=1.5]` | #1952, #1972, #1994 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #1900 `Mg <- (Al<=0.8, Ca<=1, Na<=0.4, Si<=0) [RHS<=1.5]` | #1901, #1968, #1995, #2000 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1903 `Mg <- (Al<=0.4, Ca<=1, Na<=0.2, Si<=0.1) [RHS<=1.5]` | #1985 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1926 `Mg <- (Al<=0.3, Ca<=2, ID<=3, Na<=0.5, Si<=1) [RHS<=1.5]` | #1918, #1929, #2063 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1937 `Mg <- (Ca<=1, ID<=4, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1927, #1939, #2024, #2025, #2101, #2116 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1931 `Mg <- (Al<=0.3, Ca<=1, ID<=7, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1933 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1938 `Mg <- (Ca<=1, ID<=3, Na<=0.5, Si<=0.3) [RHS<=1.5]` | #2046, #2064 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2113 `Mg <- (Ba<=0, Ca<=1, ID<=4, Na<=0.8, Si<=0.2) [RHS<=1.5]` | #1940, #2071 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #1942 `Mg <- (Al<=0.6, Ba<=0, Ca<=1, ID<=6, Na<=0.9, Si<=0.2) [RHS<=1.5]` | #1944 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1951 `Mg <- (Al<=0.2, Ba<=0, Ca<=1, Na<=0.4, Si<=0.3) [RHS<=1.5]` | #1993 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1954 `Mg <- (Al<=0.2, Ba<=0, Ca<=1, Na<=0.9, Si<=0.2) [RHS<=1.5]` | #1956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1955 `Mg <- (Al<=0.4, Ba<=0, Ca<=1, Na<=1, Si<=0) [RHS<=1.5]` | #2087 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2118 `Mg <- (Al<=0.1, Ba<=0, Ca<=1, Si<=0.2) [RHS<=1.5]` | #1958, #1966, #2136 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.5 | #1974 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1984, #2058 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2068 `Mg <- (Al<=0.1, ID<=3, Si<=0.2) [RHS<=1.5]` | #2125 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2109 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.5, Type<=3) [RHS<=1.5]` | #2137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2147 `Mg <- (Al<=0.1, ID<=2, Na<=0.9) [RHS<=1.4]` | #2173, #2218, #2221, #2262 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.4 | #2192 `Mg <- (Ca<=2, ID<=2, Na<=0.9, Si<=0.3) [RHS<=1.4]` | #2148, #2166, #2167, #2168, #2177, #2178, #2188, #2228, #2229, #2244, #2252, #2261, #2273, #2279, #2280, #2284 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 1 |
| RHS=Mg, soglia 1.4 | #2270 `Mg <- (Al<=0.6, Ba<=0, Ca<=1, Si<=0, Type<=0) [RHS<=1.4]` | #2149 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2150 `Mg <- (Al<=0.4, Ba<=0, Ca<=1, Na<=1.3, Si<=0, Type<=3) [RHS<=1.4]` | #2263 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2176 `Mg <- (Al<=0.3, Ca<=1, Na<=0, Si<=1.5) [RHS<=1.4]` | #2151 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2162 `Mg <- (Ca<=0, K<=0.2, Na<=0.4, Si<=0) [RHS<=1.4]` | #2157, #2159, #2195, #2196, #2197, #2204, #2206, #2278, #2293, #2296 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2174 `Mg <- (Al<=0, ID<=9, Si<=0.5, Type<=0) [RHS<=1.4]` | #2165, #2181, #2193, #2225, #2234, #2281, #2282 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.4 | #2275 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.2) [RHS<=1.4]` | #2198, #2199, #2266, #2292 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.4 | #2207 `Mg <- (Al<=0.5, Ca<=1, K<=0.2, Na<=0.5, Si<=0) [RHS<=1.4]` | #2208, #2265 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2209 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2259 `Mg <- (Al<=0.5, ID<=2, Si<=0.2) [RHS<=1.4]` | #2216, #2274 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2322 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0) [RHS<=1.3]` | #2300, #2372, #2444, #2538, #2541 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2626 `Mg <- (Al<=0.4, Ba<=0, Ca<=1, K<=0.4, Si<=0) [RHS<=1.3]` | #2302, #2514, #2516 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2350 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1.3]` | #2304, #2310, #2333, #2367, #2405, #2415, #2560, #2561, #2563, #2567 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2307 `Mg <- (Al<=0.5, Ba<=1, Ca<=1, Na<=0, Si<=1.5, Type<=1) [RHS<=1.3]` | #2309, #2518, #2519 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2317 `Mg <- (Al<=0.1, Na<=0, Type<=0) [RHS<=1.3]` | #2308, #2312, #2359, #2453, #2472, #2473, #2517, #2520, #2588, #2604, #2605 | condizione ridondante × 11 |
| RHS=Mg, soglia 1.3 | #2313 `Mg <- (ID<=1, Na<=0.2) [RHS<=1.3]` | #2324, #2325, #2326, #2328, #2329, #2334, #2338, #2340, #2433, #2500, #2521, #2527, #2528 | condizione ridondante × 13 |
| RHS=Mg, soglia 1.3 | #2593 `Mg <- (ID<=1, K<=0.3, Na<=0.9) [RHS<=1.3]` | #2330, #2487, #2503, #2610, #2611, #2612 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.3 | #2335 `Mg <- (Al<=0.6, K<=0.2, Na<=0, Si<=0.2, Type<=2) [RHS<=1.3]` | #2411, #2439, #2459, #2463, #2470, #2478, #2547, #2548 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2347 `Mg <- (Al<=0.1, Ca<=1, Na<=0.1, Si<=0.7) [RHS<=1.3]` | #2427 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2353 `Mg <- (Al<=0, Ca<=1, Na<=0.2, Si<=0.9) [RHS<=1.3]` | #2410, #2437, #2438, #2445, #2461, #2462, #2598 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2358 `Mg <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0) [RHS<=1.3]` | #2434, #2435, #2465, #2540 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.3 | #2360 `Mg <- (Al<=0.4, Ca<=0, Na<=0.5, Si<=0.2) [RHS<=1.3]` | #2404, #2412, #2414, #2450, #2570, #2574, #2578, #2579, #2580, #2581, #2582, #2583, #2584, #2619 | condizione ridondante × 14 |
| RHS=Mg, soglia 1.3 | #2377 `Mg <- (Al<=0.2, Ca<=1, ID<=9, Na<=0.4, Si<=0.3) [RHS<=1.3]` | #2394 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2622 `Mg <- (Ca<=2, ID<=2, Na<=0.2) [RHS<=1.3]` | #2378, #2391, #2397, #2398, #2400, #2471, #2486, #2489, #2495, #2507, #2590, #2591 | condizione ridondante × 12 |
| RHS=Mg, soglia 1.3 | #2383 `Mg <- (Al<=0.3, Ca<=2, ID<=3, Na<=0.4, Si<=1) [RHS<=1.3]` | #2385, #2389 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2402 `Mg <- (Ca<=1, ID<=3, Na<=0.4, Si<=0.3) [RHS<=1.3]` | #2387 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2624 `Mg <- (Ca<=4, ID<=2, Na<=0.1) [RHS<=1.3]` | #2395 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2621 `Mg <- (Ca<=2, ID<=1, Na<=0.9) [RHS<=1.3]` | #2396, #2479, #2480, #2485, #2493, #2557, #2623 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2401 `Mg <- (Ca<=1, ID<=3, Na<=0.2, Si<=1) [RHS<=1.3]` | #2488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2428 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.1, Si<=0.5) [RHS<=1.3]` | #2429 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2431 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Si<=0.4) [RHS<=1.3]` | #2562, #2564, #2571, #2573, #2600, #2627 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2441 `Mg <- (Al<=0.4, Ca<=1, K<=0.3, Na<=0.2, Si<=0.1) [RHS<=1.3]` | #2542 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2615 `Mg <- (Ca<=4, Fe<=0, ID<=1, Na<=0.9) [RHS<=1.3]` | #2536 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #2639 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Type<=0) [RHS<=1.2]` | #2635, #2684, #2685, #2716, #2717, #2741 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2666 `Mg <- (Al<=0.9, Ca<=0, K<=0.1, Na<=0.4, Si<=0.2) [RHS<=1.2]` | #2667, #2668, #2669, #2670, #2673, #2726, #2728, #2730, #2731, #2732, #2733, #2742, #2743, #2745 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 6 |
| RHS=Mg, soglia 1.2 | #2681 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0, Type<=2) [RHS<=1.2]` | #2700, #2701, #2702, #2703, #2706, #2710 | condizione ridondante × 6 |
| RHS=Mg, soglia 1.1 | #2773 `Mg <- (Ca<=2, ID<=2, Na<=0.8, Si<=0.3) [RHS<=1.1]` | #2768, #2811 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.1 | #2787 `Mg <- (Ca<=2, ID<=2, Si<=0.1) [RHS<=1.1]` | #2772, #2775, #2804, #2808, #2809, #2812, #2815, #2824, #2853, #2867, #2880, #2883 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 1.1 | #2805 `Mg <- (Al<=0.7, ID<=2, Na<=0.8, Si<=0.2) [RHS<=1.1]` | #2807, #2871 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.1 | #2858 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0, Na<=0.9, Si<=1.2) [RHS<=1.1]` | #2861, #2862, #2863 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1 | #2884 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #2975, #3020, #3092, #3093 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #2888 `Mg <- (Al<=0.6, Ba<=0, Ca<=1, Na<=1.5, Si<=0, Type<=0) [RHS<=1]` | #2891, #3063 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #3012 `Mg <- (Al<=0, K<=0.1, Na<=1, Si<=0.1) [RHS<=1]` | #2893, #2895, #2912, #2944, #2947, #2960, #2965, #3062, #3097, #3098, #3111 | condizione ridondante × 11 |
| RHS=Mg, soglia 1 | #3021 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.5) [RHS<=1]` | #2910, #3054 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #3090 `Mg <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=1]` | #2933, #2978, #2994 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #2957 `Mg <- (Al<=0.5, Ca<=0, K<=0.2, Na<=0.8, Si<=0.1) [RHS<=1]` | #3068, #3074, #3075, #3076, #3077, #3080, #3081 | condizione ridondante × 7 |
| RHS=Mg, soglia 1 | #3114 `Mg <- (ID<=1, Na<=0.4, Si<=1.1) [RHS<=1]` | #2977, #2981, #2993, #2995, #3055 | condizione ridondante × 5 |
| RHS=Mg, soglia 1 | #2979 `Mg <- (Al<=0.2, Ca<=2, ID<=2, Na<=0.7) [RHS<=1]` | #3019 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3091 `Mg <- (ID<=2, K<=0.1, Na<=0.2) [RHS<=1]` | #2980, #3015 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #3017 `Mg <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.4) [RHS<=1]` | #3018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3058 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=1.1) [RHS<=1]` | #3108 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3142 `Mg <- (Al<=0.1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #3134, #3136, #3399 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #3146 `Mg <- (Ca<=0, K<=0.1, Na<=0.4, Si<=0) [RHS<=0.9]` | #3272, #3276, #3277, #3281, #3283, #3284, #3288, #3289, #3292, #3437, #3439, #3440, #3441, #3442, #3446, #3447, #3449, #3451, #3494, #3495, #3499, #3501 | condizione ridondante × 22 |
| RHS=Mg, soglia 0.9 | #3149 `Mg <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #3151, #3152, #3343, #3404, #3408 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #3348 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.9]` | #3150 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3242 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #3153, #3154, #3155, #3221, #3222, #3235, #3323, #3473 | condizione ridondante × 6; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3156 `Mg <- (Al<=0.2, ID<=15, K<=0, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3161, #3167, #3172, #3173, #3174, #3176, #3307, #3342, #3344, #3345, #3383, #3469, #3470, #3471 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 5 |
| RHS=Mg, soglia 0.9 | #3496 `Mg <- (Ca<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #3168, #3169, #3175, #3217, #3228, #3232, #3233, #3234, #3236, #3237, #3238, #3239, #3243, #3244, #3313, #3322, #3340, #3459, #3460 | condizione ridondante × 19 |
| RHS=Mg, soglia 0.9 | #3320 `Mg <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #3171, #3240, #3305, #3311, #3314 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.9 | #3334 `Mg <- (Al<=0, Ca<=1, ID<=14, Si<=0.5) [RHS<=0.9]` | #3210, #3230, #3403, #3406, #3407, #3464, #3480 | condizione ridondante × 7 |
| RHS=Mg, soglia 0.9 | #3317 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #3319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3367 `Mg <- (Al<=0.3, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #3409 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3507 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.7) [RHS<=0.8]` | #3591, #3647, #3651, #3656, #3674, #3680, #3717, #3737, #3741, #3743, #3744 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #3594 `Mg <- (Al<=0.5, ID<=1, Si<=0.2) [RHS<=0.8]` | #3508, #3525, #3528, #3552, #3560, #3561, #3566, #3579, #3580, #3584, #3675, #3679, #3716, #3721 | condizione ridondante × 14 |
| RHS=Mg, soglia 0.8 | #3575 `Mg <- (Fe<=0, ID<=1, Na<=0.9, Si<=0.4) [RHS<=0.8]` | #3530, #3576, #3707 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3570 `Mg <- (Ca<=0, K<=0, Na<=0.4, Si<=0.1) [RHS<=0.8]` | #3613, #3614, #3689, #3695, #3704, #3750 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.8 | #3738 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #3745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #3911 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #3761, #3849, #3869, #3888, #3895, #3898, #3906 | condizione ridondante × 7 |
| RHS=Mg, soglia 0.7 | #3763 `Mg <- (Ca<=1, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #3794, #3803 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #3765 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #3811, #3817, #3852, #3857, #3858, #3872, #3900, #3901, #3904, #3905 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #3807 `Mg <- (Ca<=0, K<=0, Na<=0.4, Si<=0) [RHS<=0.7]` | #3875 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3897 `Mg <- (Al<=0.1, ID<=2, Na<=0.7, Si<=0.7) [RHS<=0.7]` | #3899 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.6 | #3926 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.3) [RHS<=0.6]` | #3974, #4052 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.5 | #4142 `Mg <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.5]` | #4061, #4062, #4067, #4069, #4072, #4091, #4113, #4118, #4121, #4122, #4125, #4126, #4127, #4128, #4143, #4192, #4200, #4203, #4220, #4225 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #4227 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #4063, #4124, #4174, #4175, #4180, #4193, #4221, #4234 | condizione ridondante × 8 |
| RHS=Mg, soglia 0.4 | #4298 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #4264, #4299 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.4 | #4271 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #4280, #4288, #4289, #4290, #4292, #4305, #4306 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #4333 `Mg <- (ID<=2, K<=0, Si<=0.1) [RHS<=0.3]` | #4313, #4335, #4339, #4340, #4375, #4384, #4385, #4388, #4389, #4403 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.3 | #4402 `Mg <- (ID<=2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #4332, #4341, #4395, #4398 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.3 | #4338 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #4377, #4380, #4381, #4399, #4400 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #4415 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #4354 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4382 `Mg <- (Al<=0.1, ID<=2, K<=0.4, Na<=0.8, Si<=0.3) [RHS<=0.3]` | #4392 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #4490 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #4416, #4417 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.2 | #4486 `Mg <- (ID<=1, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #4418, #4419, #4443, #4447, #4448, #4449, #4471, #4472, #4481, #4484 | condizione ridondante × 10 |
| RHS=Al, soglia 1.5 | #4593 `Al <- (ID<=4, Si<=1.4) [RHS<=1.5]` | #4638, #4674, #4692, #4709, #4721, #4737, #4764, #4771, #4785, #4786, #4788, #4791, #4821 | condizione ridondante × 13 |
| RHS=Al, soglia 1.5 | #4594 `Al <- (ID<=7, Si<=1) [RHS<=1.5]` | #4595, #4597, #4598, #4621, #4622, #4697, #4710, #4711, #4716, #4740, #4753, #4754, #4756, #4766, #4797, #4798 | condizione ridondante × 16 |
| RHS=Al, soglia 1.5 | #4675 `Al <- (Ca<=1, ID<=14, Si<=1) [RHS<=1.5]` | #4596, #4599, #4628, #4642, #4661, #4693, #4735, #4739, #4778, #4783, #4799 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4655 `Al <- (Ca<=3, ID<=2, Mg<=0.8) [RHS<=1.5]` | #4600, #4601, #4604, #4630, #4644, #4687, #4715, #4767, #4787 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4718 `Al <- (Ca<=2, ID<=1) [RHS<=1.5]` | #4602, #4653, #4656, #4701, #4712, #4742, #4751, #4773, #4789 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4768 `Al <- (ID<=3, K<=1.3, Na<=0.6) [RHS<=1.5]` | #4605 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4606 `Al <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=1.5]` | #4640, #4680, #4719, #4729, #4731, #4732, #4734, #4736, #4741, #4747, #4748, #4749, #4813 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4746 `Al <- (Ba<=0, Na<=0.3, Si<=0.4) [RHS<=1.5]` | #4608, #4636, #4637, #4792 | condizione ridondante × 4 |
| RHS=Al, soglia 1.5 | #4609 `Al <- (ID<=5, Na<=0.1) [RHS<=1.5]` | #4806 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4678 `Al <- (Ba<=0, K<=1.5, Na<=0.7, Type<=0) [RHS<=1.5]` | #4610, #4694 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4679 `Al <- (Ba<=0, K<=0.9, Na<=0.3, Type<=3) [RHS<=1.5]` | #4613, #4728 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4620 `Al <- (Ba<=0, Ca<=1, Mg<=1.4, Na<=1.5) [RHS<=1.5]` | #4614, #4720, #4726 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4762 `Al <- (ID<=7, Mg<=1, Na<=0.3) [RHS<=1.5]` | #4615, #4667 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4763 `Al <- (ID<=12, Mg<=1, Na<=0.2) [RHS<=1.5]` | #4616, #4688 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4664 `Al <- (Ba<=1, ID<=13, Na<=0.2) [RHS<=1.5]` | #4617 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4627 `Al <- (Ba<=0, ID<=8, Si<=1) [RHS<=1.5]` | #4618, #4624, #4626, #4691, #4695, #4723, #4755, #4816, #4819 | condizione ridondante × 9 |
| RHS=Al, soglia 1.5 | #4717 `Al <- (Ca<=0, ID<=4) [RHS<=1.5]` | #4619, #4633, #4635, #4651, #4671, #4673, #4704, #4706, #4725, #4781, #4800, #4808, #4809, #4815 | condizione ridondante × 14 |
| RHS=Al, soglia 1.5 | #4683 `Al <- (Ca<=1, K<=0.5, Mg<=1.5, Si<=1.5) [RHS<=1.5]` | #4623, #4682, #4730, #4814 | sbilanciata × 4 |
| RHS=Al, soglia 1.5 | #4652 `Al <- (Ca<=2, ID<=6, Mg<=1.5) [RHS<=1.5]` | #4625, #4629, #4654, #4738, #4782 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4812 `Al <- (Ba<=0, Ca<=1, Si<=0.5, Type<=1) [RHS<=1.5]` | #4631, #4702, #4703, #4705 | condizione ridondante × 4 |
| RHS=Al, soglia 1.5 | #4811 `Al <- (Ba<=0, Ca<=1, Si<=0.3, Type<=3) [RHS<=1.5]` | #4634, #4827 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4699 `Al <- (Na<=0.6, Si<=1.4, Type<=0) [RHS<=1.5]` | #4639, #4676, #4727, #4759, #4774 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4643 `Al <- (ID<=15, K<=1.1, Na<=0.7, Type<=0) [RHS<=1.5]` | #4672, #4684, #4685, #4696, #4770 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4824 `Al <- (Ca<=1, ID<=14, Na<=0.7) [RHS<=1.5]` | #4647 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4648 `Al <- (ID<=6, K<=1.5, Na<=0.6, Type<=0) [RHS<=1.5]` | #4649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4765 `Al <- (ID<=7, K<=1, Na<=0.7) [RHS<=1.5]` | #4650, #4659, #4686, #4724, #4790, #4823, #4825 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4690 `Al <- (Ca<=5, ID<=4, Na<=1.2, Type<=0) [RHS<=1.5]` | #4657, #4689 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4801 `Al <- (Ca<=1, K<=0, Mg<=1.5) [RHS<=1.5]` | #4660 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4784 `Al <- (Ca<=3, ID<=3, K<=1) [RHS<=1.5]` | #4662, #4772 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4663 `Al <- (Ba<=0, Si<=1, Type<=0) [RHS<=1.5]` | #4677, #4761, #4807 | condizione ridondante × 3 |
| RHS=Al, soglia 1.5 | #4802 `Al <- (Ca<=1, K<=0.6, Mg<=0.2) [RHS<=1.5]` | #4681, #4733, #4803 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4743 `Al <- (Na<=0.2, Si<=0.1) [RHS<=1.5]` | #4700 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4708 `Al <- (Ca<=1, Mg<=0.1, Si<=1.5) [RHS<=1.5]` | #4804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4769 `Al <- (ID<=7, K<=1.3, Na<=0.4) [RHS<=1.5]` | #4713, #4714 | condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4758 `Al <- (Ca<=1, K<=0.9, Na<=0.2, Type<=3) [RHS<=1.5]` | #4760 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4775 `Al <- (Ca<=1, Na<=0.3, Type<=1) [RHS<=1.5]` | #4780 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4793 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=1.5]` | #4829 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4795 `Al <- (Ba<=0, Ca<=1, Na<=1.1, Si<=0.1) [RHS<=1.5]` | #4810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4796 `Al <- (Ba<=0, Ca<=1, Na<=0.2, Si<=0.9) [RHS<=1.5]` | #4830 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4874 `Al <- (Ba<=0, Ca<=1, Na<=0.9, Si<=0.2, Type<=3) [RHS<=1.4]` | #4834 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4893 `Al <- (ID<=13, K<=1.3, Na<=0.2) [RHS<=1.4]` | #4836, #4885, #4920, #4929, #4938 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4894 `Al <- (ID<=7, K<=0.7, Na<=0.3) [RHS<=1.4]` | #4837, #4839, #4889, #4891 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 1.4 | #4913 `Al <- (Ba<=0, Ca<=4, Na<=0.3, Si<=0.4) [RHS<=1.4]` | #4838, #4840, #4860, #4923, #4933, #4934 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4906 `Al <- (Ba<=0, K<=0.5, Na<=0.3, Type<=2) [RHS<=1.4]` | #4841, #4845, #4847, #4853, #4855, #4859, #4877, #4905, #4941 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Al, soglia 1.4 | #4852 `Al <- (Ba<=0, K<=0, Na<=0.2, Si<=1.5) [RHS<=1.4]` | #4846, #4856, #4892, #4928, #4940, #4952 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.4 | #4858 `Al <- (Ca<=1, Mg<=1.4, Na<=0.2) [RHS<=1.4]` | #4848, #4882 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4850 `Al <- (Ba<=1, K<=0.3, Na<=0.2, Si<=0.1) [RHS<=1.4]` | #4864, #4867, #4871, #4902, #4903, #4909, #4922, #4924, #4931 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 1.4 | #4926 `Al <- (Ba<=0, K<=0.6, Mg<=1.5, Na<=0.1) [RHS<=1.4]` | #4851, #4861, #4878, #4907, #4927 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4854 `Al <- (Ba<=0, K<=0.5, Na<=0.2, Si<=0.7) [RHS<=1.4]` | #4912, #4942, #4943 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4872 `Al <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=1.4]` | #4862, #4904, #4925, #4932 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4870 `Al <- (Ba<=0, Ca<=1, K<=0.5, Si<=0.1) [RHS<=1.4]` | #4915, #4949, #4953 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4914 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.5) [RHS<=1.4]` | #4875, #4918, #4944, #4945, #4948, #4950 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4879 `Al <- (K<=1.5, Mg<=1.5, Na<=0.3, Type<=0) [RHS<=1.4]` | #4886 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4887 `Al <- (Ca<=1, K<=0.5, Si<=0, Type<=3) [RHS<=1.4]` | #4901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4900 `Al <- (Ca<=3, Na<=0.3, Type<=0) [RHS<=1.4]` | #4888 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4896 `Al <- (ID<=13, K<=1.5, Na<=0.1) [RHS<=1.4]` | #4936, #4939 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.3 | #4960 `Al <- (Ca<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #4958, #4959, #5066 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5006 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6, Type<=3) [RHS<=1.3]` | #4961, #5080 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #4991 `Al <- (Ba<=0, Ca<=1, Mg<=1.4, Na<=0.3) [RHS<=1.3]` | #4966, #5007, #5042, #5054 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #4972 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.3) [RHS<=1.3]` | #4973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5040 `Al <- (Ba<=0, Mg<=0, Na<=0.1) [RHS<=1.3]` | #4974, #4981, #4982, #5000, #5041, #5043, #5046, #5064, #5082 | condizione ridondante × 9 |
| RHS=Al, soglia 1.3 | #4978 `Al <- (Ca<=1, Mg<=1.5, Na<=0.3, Type<=1) [RHS<=1.3]` | #4993, #5016, #5031, #5033, #5089 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5025 `Al <- (Ca<=1, Na<=0.2, Type<=1) [RHS<=1.3]` | #4979, #4980, #5015, #5018, #5020 | condizione ridondante × 5 |
| RHS=Al, soglia 1.3 | #5011 `Al <- (K<=0.5, Na<=0.3, Type<=0) [RHS<=1.3]` | #4984, #4989, #5024, #5030, #5032, #5061 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #4996 `Al <- (Na<=0.3, Si<=0) [RHS<=1.3]` | #5072 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5028 `Al <- (Ca<=1, Na<=0.1, Type<=2) [RHS<=1.3]` | #4997, #5035, #5070 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #5012 `Al <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.3) [RHS<=1.3]` | #4998, #5017, #5090 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5023 `Al <- (Ca<=3, Na<=0.2, Type<=0) [RHS<=1.3]` | #5010, #5014, #5019, #5060 | condizione ridondante × 4 |
| RHS=Al, soglia 1.3 | #5029 `Al <- (Ba<=1, ID<=2, Na<=0.3) [RHS<=1.3]` | #5058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5036 `Al <- (Ca<=1, Na<=0.4, Si<=0.1, Type<=5) [RHS<=1.3]` | #5091 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5048 `Al <- (Ca<=1, ID<=15, Si<=0.4) [RHS<=1.3]` | #5049, #5057 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5131 `Al <- (Ba<=1, Ca<=3, ID<=4, Na<=0.3) [RHS<=1.2]` | #5094, #5155 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5216 `Al <- (ID<=9, K<=1.3, Na<=0.2) [RHS<=1.2]` | #5095, #5128, #5156, #5235 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #5213 `Al <- (ID<=9, Mg<=0.2, Na<=0.2) [RHS<=1.2]` | #5098, #5139, #5207, #5218 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5100 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Type<=1) [RHS<=1.2]` | #5120, #5144 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5102 `Al <- (Ba<=0, Ca<=1, Mg<=0.7, Na<=0.3) [RHS<=1.2]` | #5101, #5124, #5125, #5143, #5245 | condizione ridondante × 5 |
| RHS=Al, soglia 1.2 | #5196 `Al <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=1.2]` | #5103, #5105, #5107, #5108, #5200, #5202 | condizione ridondante × 6 |
| RHS=Al, soglia 1.2 | #5197 `Al <- (Ca<=1, Mg<=1.4, Na<=0.1) [RHS<=1.2]` | #5106, #5130, #5198 | condizione ridondante × 3 |
| RHS=Al, soglia 1.2 | #5109 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.3) [RHS<=1.2]` | #5223 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5152 `Al <- (Ca<=0, ID<=15, Si<=0.6) [RHS<=1.2]` | #5110, #5111, #5123, #5126, #5184, #5226 | condizione ridondante × 6 |
| RHS=Al, soglia 1.2 | #5115 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #5170, #5219, #5220 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5158 `Al <- (K<=0.5, Na<=0.2, Si<=0) [RHS<=1.2]` | #5116, #5135, #5159, #5173, #5221 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #5118 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #5247, #5249 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5119 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #5248 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5127 `Al <- (K<=1.5, Na<=0.1, Type<=0) [RHS<=1.2]` | #5174, #5217 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5243 `Al <- (Ca<=2, ID<=13, Na<=0.2) [RHS<=1.2]` | #5129, #5134, #5157, #5190, #5201, #5238, #5241 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5133 `Al <- (Ba<=0, Ca<=3, ID<=15, Na<=0.2) [RHS<=1.2]` | #5191, #5239 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #5150 `Al <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=1.2]` | #5136, #5140 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5160 `Al <- (ID<=15, Si<=0.6, Type<=0) [RHS<=1.2]` | #5137, #5153, #5225, #5229 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5141 `Al <- (Ca<=1, ID<=15, Na<=0.3, Si<=1.5) [RHS<=1.2]` | #5154, #5162, #5185, #5186 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5148 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5147, #5183, #5192, #5193 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #5161 `Al <- (Ba<=0, Na<=1.5, Si<=0.5, Type<=0) [RHS<=1.2]` | #5233, #5234 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5188 `Al <- (Ba<=0, ID<=15, K<=0.7, Na<=0.3) [RHS<=1.2]` | #5163, #5164, #5203, #5206, #5208, #5237 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5210 `Al <- (Ca<=1, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5166 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5169 `Al <- (Ca<=1, K<=0, Na<=0.5, Si<=0.6, Type<=3) [RHS<=1.2]` | #5171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5180 `Al <- (Ba<=0, Ca<=1, K<=0.4, Na<=0.5, Si<=0.6, Type<=4) [RHS<=1.2]` | #5182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5214 `Al <- (ID<=10, Mg<=0.2, Na<=0.1) [RHS<=1.2]` | #5199, #5215, #5240 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5251 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #5270, #5318, #5323, #5397 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #5516 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #5253, #5257, #5267, #5329, #5350, #5398, #5401, #5403, #5413, #5454, #5465, #5510, #5513 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5254 `Al <- (Ca<=1, ID<=15, Mg<=1.5, Na<=0.3) [RHS<=1.1]` | #5305, #5324, #5325, #5342 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5463 `Al <- (ID<=7, K<=1.3, Na<=0.2) [RHS<=1.1]` | #5255, #5304, #5309, #5352, #5354, #5414, #5457, #5506 | condizione ridondante × 8 |
| RHS=Al, soglia 1.1 | #5256 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #5308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5258 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=1.3) [RHS<=1.1]` | #5259, #5260, #5297, #5298, #5299, #5336, #5347, #5348, #5353, #5378, #5382, #5394, #5420, #5423, #5429, #5455, #5458 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 1.1 | #5262 `Al <- (Ba<=0, Ca<=1, K<=0.2, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5261, #5283, #5387, #5389, #5405 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5319 `Al <- (Ca<=1, ID<=13, K<=0.4, Si<=0.6) [RHS<=1.1]` | #5265, #5321, #5326, #5355, #5370, #5371, #5407, #5434, #5439, #5469, #5470 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Al, soglia 1.1 | #5302 `Al <- (K<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5266, #5307, #5349, #5409, #5417, #5426, #5432, #5449, #5478, #5481, #5499, #5502 | condizione ridondante × 12 |
| RHS=Al, soglia 1.1 | #5467 `Al <- (ID<=7, K<=0.5, Na<=0.3) [RHS<=1.1]` | #5268, #5341, #5399, #5412, #5460, #5489, #5515 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5272 `Al <- (Ca<=0, Mg<=0.2, Na<=1.2, Si<=0.6) [RHS<=1.1]` | #5282, #5338, #5380, #5395, #5436, #5492, #5504 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5273 `Al <- (Ca<=1, Mg<=1.5, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #5313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5274 `Al <- (Ca<=1, Mg<=1.3, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #5275, #5311, #5443, #5444, #5482, #5483, #5484, #5485, #5490 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5339 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.1]` | #5277, #5488 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5278 `Al <- (Ca<=1, Mg<=0.4, Na<=0.7, Si<=0.6) [RHS<=1.1]` | #5486, #5491, #5493 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5466 `Al <- (ID<=4, K<=1.3, Na<=0.3) [RHS<=1.1]` | #5286, #5306, #5402 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5287 `Al <- (Ca<=1, K<=0, Na<=0.4, Si<=0.3) [RHS<=1.1]` | #5362, #5365 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5464 `Al <- (ID<=10, K<=0.5, Na<=0.1) [RHS<=1.1]` | #5288, #5358, #5450, #5468, #5514, #5517 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1.1 | #5289 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #5522 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5291 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #5495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5462 `Al <- (Ba<=0, K<=0.5, Si<=0.6, Type<=0) [RHS<=1.1]` | #5293, #5377 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5340 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #5296, #5487 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5301 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=1.1]` | #5430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5520 `Al <- (Ca<=2, ID<=13, Na<=0.1) [RHS<=1.1]` | #5303, #5375, #5415, #5416, #5448, #5473, #5476, #5501 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Al, soglia 1.1 | #5310 `Al <- (Ba<=0, Ca<=2, ID<=15, Na<=0.1) [RHS<=1.1]` | #5411, #5509 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5314 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #5315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5316 `Al <- (Ca<=1, K<=0, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5359, #5445 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5327 `Al <- (Ca<=1, ID<=15, Na<=0.8, Si<=0.4) [RHS<=1.1]` | #5320, #5330, #5331, #5356, #5372, #5373, #5440, #5471 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Al, soglia 1.1 | #5322 `Al <- (Ca<=1, ID<=15, K<=0.7, Si<=0.2) [RHS<=1.1]` | #5328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5496 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #5332, #5334, #5524 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5437 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #5337, #5500 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5344 `Al <- (Ca<=2, ID<=15, Na<=0.2, Type<=0) [RHS<=1.1]` | #5374, #5425, #5447, #5505 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5345 `Al <- (Ba<=0, ID<=8, K<=0.7, Si<=0.6) [RHS<=1.1]` | #5507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5461 `Al <- (Ba<=0, K<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #5346, #5379, #5422 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5376 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #5418, #5480 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5381 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.6, Type<=3) [RHS<=1.1]` | #5392 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5383 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3, Type<=4) [RHS<=1.1]` | #5521, #5528 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5386 `Al <- (Ba<=0, Ca<=1, K<=0.2, Na<=0.5, Si<=0.6, Type<=4) [RHS<=1.1]` | #5391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5400 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #5512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5404 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.4, Si<=0.6) [RHS<=1.1]` | #5438 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5427 `Al <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5408, #5431 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5410 `Al <- (Ba<=0, ID<=11, K<=0.5, Na<=0.3) [RHS<=1.1]` | #5442, #5456, #5459, #5508 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5530 `Al <- (Ba<=1, ID<=6, Mg<=1.5, Si<=0.3) [RHS<=1]` | #5684, #5800, #5808, #5819, #5842 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5714 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #5531, #5532, #5556, #5600, #5653, #5685, #5723, #5750, #5812, #5818, #5841, #5843, #5862 | condizione ridondante × 13 |
| RHS=Al, soglia 1 | #5547 `Al <- (ID<=15, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #5534, #5652, #5696, #5770, #5790 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5559 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.8) [RHS<=1]` | #5535, #5587, #5850 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5603 `Al <- (Ca<=1, ID<=15, Na<=0.3, Si<=0.7) [RHS<=1]` | #5536, #5609, #5650, #5683, #5692, #5710, #5857 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5698 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #5537, #5613, #5656, #5742, #5773, #5778, #5784, #5828, #5851, #5891, #5893 | condizione ridondante × 11 |
| RHS=Al, soglia 1 | #5803 `Al <- (Ca<=1, Na<=0.1, Type<=0) [RHS<=1]` | #5538, #5604, #5712, #5718, #5779, #5853, #5854, #5869, #5885, #5889, #5892 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5540 `Al <- (Mg<=1.5, Si<=0, Type<=0) [RHS<=1]` | #5553, #5566, #5733, #5763, #5806, #5821, #5839, #5848, #5852 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1 | #5825 `Al <- (Ba<=2, ID<=12, K<=0.5, Si<=0.3, Type<=0) [RHS<=1]` | #5541, #5665, #5674, #5680, #5681, #5682, #5690, #5760, #5798, #5801 | sbilanciata × 8; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5543 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.7) [RHS<=1]` | #5581, #5636, #5641, #5642, #5643, #5657, #5662, #5721, #5783 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 1 | #5548 `Al <- (ID<=15, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #5608, #5730 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5794 `Al <- (ID<=4, K<=1.3, Na<=0.2) [RHS<=1]` | #5549, #5584, #5585, #5732, #5795, #5858, #5868, #5884, #5888 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1 | #5887 `Al <- (ID<=7, Na<=0.8, Si<=0.2) [RHS<=1]` | #5550, #5555, #5557, #5633, #5711, #5713, #5782 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5551 `Al <- (ID<=8, Na<=1, Si<=0.2, Type<=0) [RHS<=1]` | #5753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5552 `Al <- (ID<=12, Na<=1, Si<=0.2, Type<=0) [RHS<=1]` | #5593, #5610, #5679, #5754, #5759 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5781 `Al <- (ID<=8, Mg<=1.5, Si<=0.1) [RHS<=1]` | #5554, #5717, #5755, #5823, #5890 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5560 `Al <- (Ca<=1, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=1]` | #5588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5565 `Al <- (Ca<=1, Mg<=0.3, Na<=0.2, Si<=0.2) [RHS<=1]` | #5830 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5571 `Al <- (Ba<=1, ID<=2, Si<=0.4) [RHS<=1]` | #5622, #5634, #5716 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5573 `Al <- (Ba<=1, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5615, #5724, #5826 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1 | #5574 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #5627, #5628, #5829 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5577 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.5, Type<=2) [RHS<=1]` | #5705 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5580 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.2, Si<=0.7) [RHS<=1]` | #5748, #5749 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5734 `Al <- (K<=0.4, Na<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #5591, #5626 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #5594 `Al <- (Ca<=1, ID<=15, K<=0.3, Si<=0.3) [RHS<=1]` | #5691, #5751, #5761 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5598 `Al <- (Ca<=1, ID<=13, K<=0, Si<=0.6) [RHS<=1]` | #5595, #5625, #5631, #5693, #5694, #5752, #5762 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5624 `Al <- (Ca<=0, ID<=13, Si<=0.6) [RHS<=1]` | #5596, #5607, #5611, #5820, #5846 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5715 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #5597 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5602 `Al <- (Ca<=1, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #5599, #5675, #5678, #5722, #5726, #5757, #5799, #5811, #5824, #5861 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Al, soglia 1 | #5605 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.6) [RHS<=1]` | #5606, #5616, #5676, #5727 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5612 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #5649, #5651, #5660, #5695, #5719, #5720, #5731, #5769, #5789, #5791, #5817, #5865 | condizione ridondante × 8; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5796 `Al <- (Ca<=2, ID<=15, Na<=0.6, Si<=0.4, Type<=0) [RHS<=1]` | #5617, #5619, #5673, #5677, #5689, #5797 | sbilanciata × 6 |
| RHS=Al, soglia 1 | #5618 `Al <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5864 `Al <- (Ba<=0, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #5635, #5664 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5867 `Al <- (Ba<=0, ID<=15, Na<=0.1, Si<=0.7) [RHS<=1]` | #5637, #5640, #5655, #5780, #5786 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5871 `Al <- (Ba<=1, ID<=6, Na<=0.7, Si<=0.4) [RHS<=1]` | #5646, #5647, #5648, #5658, #5813, #5815, #5816, #5872 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Al, soglia 1 | #5659 `Al <- (Ba<=0, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=1]` | #5661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5699 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #5855 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5701 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1, Type<=2) [RHS<=1]` | #5849 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5728 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #5725, #5758 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5863 `Al <- (Ba<=0, ID<=8, Na<=0.7, Si<=0.4) [RHS<=1]` | #5764 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5874 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.4) [RHS<=1]` | #5765, #5766, #5767, #5787 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #5873 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #5768, #5788 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5822 `Al <- (Ca<=6, ID<=12, Si<=0.1, Type<=0) [RHS<=1]` | #5844, #5876 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5845 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Si<=0.1) [RHS<=1]` | #5856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5894 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #5934, #6053, #6075, #6149, #6326 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5895 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #5935, #6055, #6061, #6077, #6151, #6327 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6249 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #5896, #5939, #6130, #6133, #6310, #6338 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #5899 `Al <- (ID<=9, K<=0.5, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=0.9]` | #5900, #5901, #6067, #6071 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6363 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #5902, #5908, #6005, #6088, #6118, #6123, #6132, #6139, #6140, #6141, #6237, #6257, #6273, #6282, #6352, #6376 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6243 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #5903, #5967, #5988, #6019, #6020, #6069, #6070, #6096, #6201, #6239, #6300, #6318 | condizione ridondante × 12 |
| RHS=Al, soglia 0.9 | #6385 `Al <- (ID<=9, Na<=0.1, Si<=1) [RHS<=0.9]` | #5906, #5907, #5911, #6072, #6080, #6126, #6131, #6138, #6170, #6200, #6241, #6255, #6343, #6368, #6371 | condizione ridondante × 15 |
| RHS=Al, soglia 0.9 | #6270 `Al <- (ID<=4, K<=1.5, Na<=0.1) [RHS<=0.9]` | #5909, #6125, #6364, #6375 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5912 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #5926, #5927, #5938, #5942, #5948, #5954, #5955, #5994, #6011, #6038, #6043, #6046, #6102, #6108, #6127, #6128, #6146, #6191, #6204, #6207, #6210, #6228, #6247, #6248, #6263, #6278, #6296, #6305, #6307, #6308, #6322, #6323, #6336, #6339, #6340, #6346, #6378 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=Al, soglia 0.9 | #5913 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #6163, #6350 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6205 `Al <- (ID<=10, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #5914, #5915, #5987, #5997, #6021, #6104, #6187, #6216, #6225 | condizione ridondante × 9 |
| RHS=Al, soglia 0.9 | #6164 `Al <- (Ca<=1, ID<=11, Mg<=0.1, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #5916, #5989, #6231 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6176 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #5917, #5929, #5931, #5990, #6184, #6232, #6233 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5919 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #5964, #5976, #5978, #5986, #6041, #6045, #6048, #6076, #6082, #6112, #6121, #6244, #6256, #6260, #6309, #6389 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5921 `Al <- (ID<=2, Na<=0.1) [RHS<=0.9]` | #6261, #6262, #6266, #6267, #6269, #6365, #6374 | condizione ridondante × 7 |
| RHS=Al, soglia 0.9 | #6008 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #5924, #6022, #6090, #6274 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6111 `Al <- (Na<=0.2, Si<=0.2, Type<=0) [RHS<=0.9]` | #5925 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6328 `Al <- (Ca<=0, ID<=12, Mg<=0.2, Si<=0.6) [RHS<=0.9]` | #5928, #6040, #6042, #6049, #6051, #6156, #6158, #6215, #6331, #6332, #6333 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #6183 `Al <- (Ca<=1, ID<=9, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #5930, #6168 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5933 `Al <- (ID<=9, K<=0.4, Mg<=1.5, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #5932, #6234, #6235 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #5936 `Al <- (ID<=7, K<=0, Mg<=1.5, Si<=0.6) [RHS<=0.9]` | #5941, #6058, #6174 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6145 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #5937, #6060, #6180, #6185, #6203, #6208, #6224 | condizione ridondante × 7 |
| RHS=Al, soglia 0.9 | #6147 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #5940 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6344 `Al <- (Mg<=0, Na<=0.2, Si<=0.5, Type<=0) [RHS<=0.9]` | #5944, #6347, #6369 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6110 `Al <- (Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.9]` | #5951, #6292, #6294 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #5953 `Al <- (Ca<=1, K<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #6192, #6295 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5958 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #6383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6166 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #5962, #5963, #5983, #5984, #5985, #6014, #6015, #6150, #6181, #6312, #6313 | sbilanciata × 7; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6029 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #5965, #5972, #6016, #6017, #6018, #6122, #6162, #6182, #6189, #6217, #6317 | condizione ridondante × 11 |
| RHS=Al, soglia 0.9 | #6335 `Al <- (Ca<=1, ID<=15, Mg<=0, Si<=0.1) [RHS<=0.9]` | #5968, #5975, #6314, #6319, #6348 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6030 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #5971, #6320, #6349 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5992 `Al <- (Ca<=0, K<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #5993, #6280 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5995 `Al <- (ID<=12, K<=0, Mg<=0.1, Si<=0.6, Type<=0) [RHS<=0.9]` | #5999, #6212, #6222 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #6028 `Al <- (K<=0, Mg<=0, Si<=0.4, Type<=0) [RHS<=0.9]` | #5996, #6000, #6037, #6223 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6002 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #6342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6010 `Al <- (Ca<=2, ID<=7, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #6062, #6285, #6354 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6242 `Al <- (K<=0.7, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #6013, #6068, #6073, #6074, #6089, #6165, #6171, #6258, #6367 | condizione ridondante × 9 |
| RHS=Al, soglia 0.9 | #6206 `Al <- (ID<=15, K<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #6023, #6105 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6202 `Al <- (ID<=15, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #6024, #6106, #6219 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6025 `Al <- (Ca<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #6144 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6229 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #6031, #6039, #6193 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6054 `Al <- (ID<=7, K<=0.1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6083 `Al <- (Ba<=1, ID<=6, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6056, #6059, #6063, #6064, #6172, #6173, #6175 | sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6134 `Al <- (ID<=7, K<=0.4, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6065, #6137, #6143, #6259 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6353 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.3) [RHS<=0.9]` | #6078, #6230, #6252 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #6079 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #6081, #6253, #6254 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #6085 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #6302 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6086 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #6311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6091 `Al <- (Ba<=1, ID<=10, Na<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #6186, #6236 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6380 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #6119, #6135, #6283, #6382 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6136 `Al <- (ID<=6, K<=0.5, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6120, #6250 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6246 `Al <- (ID<=8, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #6124, #6167, #6284, #6286, #6334, #6372, #6387, #6388 | condizione ridondante × 8 |
| RHS=Al, soglia 0.9 | #6129 `Al <- (ID<=10, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.9]` | #6287 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6161 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=1.1, Si<=0.2) [RHS<=0.9]` | #6226, #6370 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6188 `Al <- (Ca<=1, ID<=15, Mg<=0.3, Na<=0.6, Si<=0.1) [RHS<=0.9]` | #6373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6218 `Al <- (Ca<=1, ID<=15, K<=0.4, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #6221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6265 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #6341, #6386 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6301 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #6303 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6481 `Al <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0.8]` | #6390, #6430, #6431, #6480, #6483, #6531, #6631, #6669, #6684, #6688, #6706, #6733, #6743 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6516 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #6391, #6432, #6433, #6434, #6441, #6458, #6459, #6461, #6494, #6495, #6496, #6497, #6498, #6507, #6508, #6509, #6510, #6514, #6515, #6523, #6557, #6594, #6595, #6618, #6621, #6633, #6635, #6665, #6667, #6675, #6695, #6696, #6697, #6702, #6715, #6717, #6718, #6719, #6723, #6726, #6727 | condizione ridondante × 41 |
| RHS=Al, soglia 0.8 | #6592 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6393, #6406, #6419, #6464, #6537, #6587, #6611 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6397 `Al <- (Ca<=1, ID<=15, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6394, #6400, #6455, #6536, #6540, #6576, #6579, #6582, #6583, #6624, #6629, #6647, #6659, #6679 | condizione ridondante × 6; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6584 `Al <- (ID<=7, K<=0, Mg<=1.5, Na<=0.3) [RHS<=0.8]` | #6395, #6396, #6538 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6399 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6402, #6581 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6608 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #6404, #6409, #6411, #6420, #6426, #6428, #6429, #6465, #6468, #6470, #6599, #6603, #6644 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6600 `Al <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=0.8]` | #6405, #6408, #6421, #6466, #6467, #6602, #6642 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6554 `Al <- (Ba<=1, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #6407, #6422, #6589, #6610, #6612, #6613, #6615 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6609 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #6410, #6427, #6469, #6601 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6414 `Al <- (Ba<=1, K<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6448, #6451, #6491, #6566, #6620, #6623, #6694, #6698 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6416 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.6) [RHS<=0.8]` | #6545, #6586, #6636, #6707, #6729 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.8 | #6488 `Al <- (Ca<=2, ID<=13, Na<=0.1, Si<=0.3) [RHS<=0.8]` | #6417, #6604, #6605, #6607 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #6598 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6418, #6541, #6606, #6643 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6423 `Al <- (ID<=15, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #6641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6479 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.8]` | #6424, #6525, #6543, #6544, #6588, #6630, #6682, #6683, #6721, #6728 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #6436 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.8]` | #6709 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6437 `Al <- (Ca<=2, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6454, #6492, #6511, #6561, #6710 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6456 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #6446, #6460, #6542, #6552, #6553, #6571, #6572, #6574, #6627, #6628, #6651, #6652, #6653, #6654, #6655, #6656, #6658, #6661, #6662, #6663, #6664 | a parità di distanza, si tiene la prima nell'ordine del file × 14; condizione ridondante × 7 |
| RHS=Al, soglia 0.8 | #6453 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.4, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.8]` | #6519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6471 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.6, Si<=0.1, Type<=0) [RHS<=0.8]` | #6520, #6521 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6484 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #6687, #6732 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6485 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6487, #6680, #6686, #6690, #6735, #6738 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6486 `Al <- (Ca<=1, ID<=15, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6489, #6500, #6501, #6556, #6569, #6640, #6673, #6739 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6490 `Al <- (Ca<=2, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6691, #6692, #6740 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #6499 `Al <- (ID<=15, K<=0, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.8]` | #6568 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6527 `Al <- (ID<=7, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #6528, #6530, #6533, #6534, #6535, #6555, #6614 | a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6685 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #6529, #6548, #6597 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6577 `Al <- (Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.8]` | #6539, #6578, #6580, #6660, #6681 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6546 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6705 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6670 `Al <- (ID<=4, K<=0.3, Na<=0.1) [RHS<=0.8]` | #6619, #6648 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6637 `Al <- (Ba<=0, ID<=15, K<=0.4, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6638, #6704 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6747 `Al <- (Ba<=1, ID<=7, Mg<=0.2, Si<=0) [RHS<=0.7]` | #6778, #6781, #6895, #6923, #7116 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6830 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #6749, #6774, #6779, #6824, #6827, #6843, #6868, #6869, #6900, #6913, #6916, #6929, #6965, #7018, #7055, #7076, #7080, #7095, #7102, #7114, #7119, #7124, #7129, #7138 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #7054 `Al <- (ID<=3, K<=0.3, Na<=0.1) [RHS<=0.7]` | #6753, #6757, #6835, #6983, #7085, #7131 | condizione ridondante × 6 |
| RHS=Al, soglia 0.7 | #6838 `Al <- (Ca<=2, ID<=10, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #6758, #6769, #6805, #6810, #6844, #6848, #6850, #6893, #6906, #6907, #6944, #6987, #7082, #7086, #7090, #7107, #7132 | condizione ridondante × 12; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6990 `Al <- (Ca<=1, ID<=13, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.7]` | #6759, #6760, #6767, #6773, #6811, #6812, #6991 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6897 `Al <- (ID<=15, K<=1.3, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6761, #6768, #6770, #6813, #6930, #6992, #6994 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #6765 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #6984, #7023, #7103, #7121, #7143 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6766 `Al <- (ID<=13, K<=0, Mg<=0, Na<=0.3, Si<=0.7, Type<=0) [RHS<=0.7]` | #6777, #7034 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7094 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #6771, #6909, #6917 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #7004 `Al <- (Ca<=2, ID<=13, Mg<=0, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6772, #6775, #6921 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6782 `Al <- (ID<=1, K<=1.3, Mg<=0, Si<=0.2) [RHS<=0.7]` | #6825 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7010 `Al <- (Ba<=0, ID<=2, K<=0.3, Na<=0.2) [RHS<=0.7]` | #6788, #6806, #6815, #6867, #6874, #6875, #6879, #6886, #6887, #6922, #6937, #6938, #6941, #6946, #6951, #6970, #6971, #6972, #6973, #6975, #7016, #7017, #7026, #7031, #7038, #7042, #7046, #7048, #7049, #7051, #7134 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6790 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.3, Mg<=1.1, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #6789, #6791, #6792, #6873, #7061 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6793 `Al <- (Ba<=0, Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #6871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6817 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.5, Type<=0) [RHS<=0.7]` | #6794, #6795, #6831, #6872, #6884, #6885 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #7098 `Al <- (Ba<=0, ID<=8, K<=0.3, Mg<=1.5, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #6796, #6797, #6878 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6933 `Al <- (Ba<=0, ID<=11, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6814, #6945, #7047, #7100, #7101 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6816 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.5, Type<=0) [RHS<=0.7]` | #6883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6925 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #6819, #6832, #6876, #6880, #6888 | condizione ridondante × 5 |
| RHS=Al, soglia 0.7 | #6820 `Al <- (Ba<=0, ID<=13, Mg<=0.2, Na<=0.6, Si<=0.1, Type<=0) [RHS<=0.7]` | #6877, #6889 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6836 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #6896, #6910, #6912, #6924, #6947, #7001, #7005, #7088, #7091, #7133 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #6837 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #6854, #6908, #6932, #6963, #6999, #7077, #7089, #7093, #7130 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.7 | #6849 `Al <- (K<=0, Mg<=0, Na<=0.1, Si<=0.7, Type<=0) [RHS<=0.7]` | #6894, #7033 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7073 `Al <- (ID<=9, K<=0.1, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6853, #6855, #6901, #6902, #6961, #7081, #7083, #7084 | condizione ridondante × 5; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6980 `Al <- (Ca<=3, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #6892, #6920, #6982, #6986, #7071, #7075 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #7074 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #6898, #6915, #7036, #7096 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #7079 `Al <- (ID<=1, K<=0.3, Na<=0.5, Si<=0.6) [RHS<=0.7]` | #6899, #6928, #6993 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6903 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6904, #6905, #6926, #7006 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6927 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #6934, #6935 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6939 `Al <- (Ba<=1, ID<=10, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7021 `Al <- (Ba<=0, ID<=9, K<=0.1, Na<=0.2, Si<=1) [RHS<=0.7]` | #6979, #7027, #7029, #7037, #7050, #7099 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #7135 `Al <- (Ba<=0, ID<=13, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #7028, #7030 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7159 `Al <- (Ba<=0, ID<=1, Mg<=0, Si<=0.6) [RHS<=0.6]` | #7151, #7154, #7160, #7161, #7180, #7206, #7209, #7214, #7235, #7241, #7245, #7252, #7254, #7255, #7256, #7257, #7258, #7260, #7261, #7274, #7276, #7277, #7279, #7292, #7293, #7295, #7296, #7297, #7298, #7299, #7302, #7303, #7304, #7306, #7307, #7308, #7309, #7310, #7312, #7313, #7316, #7330, #7331, #7333, #7370, #7372, #7373, #7374, #7375, #7378, #7379, #7380, #7381, #7389, #7401, #7403, #7407, #7408, #7412, #7413, #7414, #7415, #7416, #7417, #7421, #7422, #7423, #7426, #7427, #7430, #7432, #7434, #7442, #7443, #7476, #7482, #7495, #7496, #7498, #7499, #7503, #7505, #7509, #7510, #7511, #7512, #7513, #7516, #7517, #7522, #7532, #7537, #7540, #7542, #7543, #7544 | condizione ridondante × 94; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7177 `Al <- (ID<=4, K<=0.3, Si<=0) [RHS<=0.6]` | #7155, #7191, #7230, #7231, #7319, #7344, #7357, #7363, #7393, #7456, #7457, #7458, #7468, #7474, #7487, #7488, #7491, #7518, #7531 | condizione ridondante × 19 |
| RHS=Al, soglia 0.6 | #7320 `Al <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.6]` | #7171, #7174, #7176, #7202, #7208, #7322, #7362, #7462, #7483, #7519 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7321 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #7173, #7175, #7210, #7228, #7324, #7327, #7360, #7361, #7461, #7465 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7179 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #7220, #7249, #7383, #7388, #7473, #7506, #7550, #7554 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #7354 `Al <- (ID<=4, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #7185, #7187, #7224, #7263, #7270, #7356, #7368, #7452, #7479, #7481 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7355 `Al <- (ID<=3, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #7192, #7364, #7454, #7466, #7490 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7193 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #7453, #7464 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7369 `Al <- (Ba<=0, ID<=15, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #7237, #7377, #7382, #7406, #7419, #7539, #7541 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7239 `Al <- (Ba<=0, Ca<=1, ID<=10, K<=0.4, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #7402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7240 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #7410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7243 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=0.6]` | #7404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7492 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #7294, #7301, #7431, #7440, #7497 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7502 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #7300, #7329, #7411, #7435, #7436 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #7340 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #7526 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7341 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #7359, #7528 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7494 `Al <- (Ba<=0, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #7371 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7520 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0.6]` | #7441 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #7639 `Al <- (Ba<=0, ID<=4, K<=0, Na<=0.1) [RHS<=0.5]` | #7569, #7576, #7577, #7665, #7670, #7683, #7687, #7702, #7706, #7707, #7708, #7710, #7711, #7712, #7720, #7763, #7765, #7766, #7772, #7773, #7775, #7776, #7777, #7782, #7784, #7786, #7787, #7833, #7846, #7867, #7876, #7877, #7878, #7880, #7882, #7888 | condizione ridondante × 36 |
| RHS=Al, soglia 0.5 | #7715 `Al <- (ID<=1, K<=0, Na<=0.3) [RHS<=0.5]` | #7589, #7594, #7595, #7615, #7641, #7654, #7662, #7714, #7744, #7759, #7803, #7822, #7823, #7844 | condizione ridondante × 14 |
| RHS=Al, soglia 0.5 | #7716 `Al <- (ID<=2, K<=0, Na<=0.1) [RHS<=0.5]` | #7590, #7592, #7593, #7597, #7618, #7629, #7642, #7806, #7807, #7812, #7839, #7841, #7860 | condizione ridondante × 13 |
| RHS=Al, soglia 0.5 | #7729 `Al <- (Ca<=2, ID<=6, Na<=0.2, Si<=0) [RHS<=0.5]` | #7608, #7609, #7624, #7626, #7630, #7633, #7749, #7752, #7758, #7760, #7802, #7804, #7805, #7815, #7817, #7827, #7834, #7855, #7863, #7864, #7868, #7872 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.5 | #7754 `Al <- (ID<=4, K<=0, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #7617, #7628, #7645, #7651, #7652, #7673, #7742, #7743, #7756, #7762, #7811, #7814, #7818, #7820, #7828, #7857, #7859 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7747 `Al <- (ID<=10, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7631, #7751, #7809, #7819, #7824, #7862, #7865 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7646 `Al <- (ID<=15, K<=0, Mg<=0, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.5]` | #7674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7838 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=1, Si<=0.4) [RHS<=0.5]` | #7779, #7783, #7887 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #7813 `Al <- (ID<=15, K<=0, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7825 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #7978 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0) [RHS<=0.4]` | #7906, #7907, #7920, #7921, #7922, #7960, #7990, #7992, #7993, #7994, #7996, #7997, #7999, #8032, #8034, #8036, #8037, #8039, #8040, #8044, #8045, #8047, #8050, #8052, #8056, #8058, #8061, #8064, #8076, #8077 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Al, soglia 0.4 | #7908 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #8035, #8059 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #7913 `Al <- (Ca<=2, ID<=5, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.4]` | #7926, #7946, #7947, #8015, #8041, #8043, #8053, #8054 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.4 | #7924 `Al <- (Ba<=0, ID<=2, Mg<=0, Na<=0.2) [RHS<=0.4]` | #7962, #7966, #7967, #7970, #7971, #7972, #7976, #8002, #8004, #8010, #8011, #8013, #8014, #8018, #8020, #8022, #8055, #8074, #8075, #8082, #8084, #8085, #8089 | condizione ridondante × 23 |
| RHS=Al, soglia 0.4 | #7929 `Al <- (ID<=1, K<=0, Mg<=0, Si<=0.2) [RHS<=0.4]` | #7932, #7974 | condizione ridondante × 2 |
| RHS=Al, soglia 0.3 | #8102 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #8132, #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #8121 `Al <- (Ba<=0, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.3]` | #8112, #8113, #8115, #8120, #8142, #8161, #8163 | condizione ridondante × 7 |
| RHS=Al, soglia 0.2 | #8206 `Al <- (Ba<=0, ID<=1, Mg<=0, Na<=0.1, Si<=0.4) [RHS<=0.2]` | #8225, #8226, #8229, #8230, #8237 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8353 `Si <- (Al<=0, ID<=15, Mg<=0.6, Na<=1.5) [RHS<=1.5]` | #8253, #8264, #8267, #8274, #8276, #8280, #8283, #8296, #8297, #8304, #8305, #8307, #8344, #8346, #8370, #8371, #8387, #8447, #8454, #8478, #8479, #8483, #8484, #8488, #8497, #8526, #8559, #8590, #8600, #8621, #8629, #8632, #8641, #8647 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Si, soglia 1.5 | #8254 `Si <- (Al<=0.1, Ca<=1, Mg<=1.5, Na<=0.8, Type<=0) [RHS<=1.5]` | #8530 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8475 `Si <- (Ca<=1, Mg<=0.4, Na<=0.3, Type<=2) [RHS<=1.5]` | #8255, #8257, #8356, #8474, #8507, #8607 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Si, soglia 1.5 | #8476 `Si <- (Ca<=1, Mg<=0.9, Na<=0.4, Type<=0) [RHS<=1.5]` | #8256, #8260, #8500 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8379 `Si <- (Al<=0, Ca<=4, K<=0.1, Mg<=0.4) [RHS<=1.5]` | #8261, #8262, #8298, #8299, #8300, #8303, #8363, #8364, #8383, #8426, #8428, #8469, #8529, #8553, #8596, #8610 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1.5 | #8613 `Si <- (Al<=0.3, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.5]` | #8263 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8532 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=1, Type<=1) [RHS<=1.5]` | #8265, #8366 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8273 `Si <- (Ca<=1, ID<=9, Mg<=1.3, Na<=0.4) [RHS<=1.5]` | #8521 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8640 `Si <- (Ca<=2, K<=0, Mg<=0.4, Type<=0) [RHS<=1.5]` | #8279, #8301, #8302, #8516, #8642 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8348 `Si <- (Ca<=1, ID<=15, K<=0, Mg<=0.5) [RHS<=1.5]` | #8281, #8282, #8414, #8452, #8494 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8618 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=2) [RHS<=1.5]` | #8284, #8460, #8461, #8491, #8601, #8634 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8453 `Si <- (ID<=10, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #8287 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8291 `Si <- (Al<=1.4, Ba<=0, Ca<=4, K<=0, Mg<=0.2) [RHS<=1.5]` | #8409, #8635 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8646 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=1.3, Na<=0.6) [RHS<=1.5]` | #8293, #8449, #8574, #8575 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8650 `Si <- (Al<=0.3, Ca<=1, ID<=15, Mg<=1.3, Na<=0.4) [RHS<=1.5]` | #8294 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8376 `Si <- (Al<=1.1, Ca<=4, K<=0, Mg<=0.2) [RHS<=1.5]` | #8295, #8337, #8377, #8424, #8518, #8527, #8639 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8374 `Si <- (Al<=0.8, Ca<=4, K<=0, Mg<=0.4) [RHS<=1.5]` | #8317, #8318, #8319, #8324, #8327, #8328, #8333, #8338, #8375, #8423, #8427, #8503, #8513, #8519, #8525 | condizione ridondante × 11; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8430 `Si <- (Al<=0.1, K<=0.3, Mg<=0.1, Na<=1) [RHS<=1.5]` | #8320, #8334, #8335, #8341, #8614 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8321 `Si <- (Al<=1.4, Ca<=1, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8322 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8509 `Si <- (Ca<=1, K<=0.7, Mg<=0.4, Na<=0.4, Type<=2) [RHS<=1.5]` | #8331, #8508 | sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8354 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.6) [RHS<=1.5]` | #8448, #8459, #8582, #8588 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8355 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8645, #8651, #8652, #8657 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8358 `Si <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=0.5, Na<=1.2, Type<=0) [RHS<=1.5]` | #8359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8533 `Si <- (Al<=0.2, K<=0.1, Mg<=0.3, Na<=1, Type<=1) [RHS<=1.5]` | #8365, #8367, #8368 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8528 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=1, Type<=0) [RHS<=1.5]` | #8369 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8386 `Si <- (Al<=0.2, Ba<=2, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.5]` | #8404 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8534 `Si <- (Al<=0.2, K<=0.4, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.5]` | #8395, #8396, #8402 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8397 `Si <- (Al<=0.2, Ba<=2, Ca<=1, K<=0.5, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=1.5]` | #8403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8415 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=1.5, Na<=0.4) [RHS<=1.5]` | #8417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8429 `Si <- (Al<=0.2, K<=0.3, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8432, #8472, #8570, #8571, #8636 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8445 `Si <- (Al<=0.7, Mg<=0.2, Na<=0.2) [RHS<=1.5]` | #8431, #8592, #8609 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8434 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=1.2) [RHS<=1.5]` | #8539 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8538 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=2, Na<=0.9) [RHS<=1.5]` | #8444, #8567, #8568, #8623 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8458 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.3, Na<=1.5) [RHS<=1.5]` | #8537, #8573, #8622 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8466 `Si <- (Al<=0.1, Ba<=0, Ca<=1, Mg<=0.1, Na<=1.2) [RHS<=1.5]` | #8549, #8563 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8482 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.7, Na<=1.2) [RHS<=1.5]` | #8653, #8654, #8655, #8656 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.5 | #8536 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5, Na<=1.2) [RHS<=1.5]` | #8485, #8542, #8625 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8493 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8566 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8605 `Si <- (Al<=0.3, Ca<=1, Mg<=0, Na<=0.6) [RHS<=1.5]` | #8498, #8558, #8572 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8504 `Si <- (Ca<=1, K<=0.1, Mg<=1.5, Na<=0.4, Type<=1) [RHS<=1.5]` | #8512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8593 `Si <- (Al<=0.1, Mg<=0.2, Na<=0.8, Type<=0) [RHS<=1.5]` | #8531 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8535 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=4, Na<=1.2) [RHS<=1.5]` | #8624, #8626 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8585 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=9, Mg<=0.5, Na<=1.2) [RHS<=1.5]` | #8587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8878 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8660, #8729, #8789 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8794 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.3) [RHS<=1.4]` | #8661, #8670, #8891 | condizione ridondante × 3 |
| RHS=Si, soglia 1.4 | #8869 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.4]` | #8662, #8664 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8888 `Si <- (Al<=0.7, Ca<=2, Mg<=0.4, Na<=0.2) [RHS<=1.4]` | #8665 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8667 `Si <- (Al<=0.1, Ca<=1, Mg<=0.7, Na<=0.5, Type<=1) [RHS<=1.4]` | #8843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8808 `Si <- (Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.4]` | #8671, #8826 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8675 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.9, Type<=0) [RHS<=1.4]` | #8692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8739 `Si <- (Al<=0, ID<=15, Mg<=0.3, Na<=1.5) [RHS<=1.4]` | #8682, #8686, #8687, #8694, #8725, #8758, #8759, #8760, #8765, #8785, #8811, #8815, #8820, #8842, #8849, #8856, #8868, #8876, #8895, #8899 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Si, soglia 1.4 | #8683 `Si <- (Al<=0.3, Ca<=4, ID<=2, K<=0.1, Mg<=0.2) [RHS<=1.4]` | #8793, #8877 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8689 `Si <- (Al<=0.2, Ca<=1, K<=0, Mg<=0.5, Type<=0) [RHS<=1.4]` | #8693, #8745, #8838, #8839 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8813 `Si <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.5, Type<=3) [RHS<=1.4]` | #8696, #8857, #8858, #8861, #8871, #8901, #8903, #8905 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.4 | #8780 `Si <- (Al<=1.1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8707, #8708, #8726, #8730, #8822, #8836, #8845 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8788 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=1.3) [RHS<=1.4]` | #8709, #8710, #8715, #8733, #8734, #8735, #8736 | condizione ridondante × 7 |
| RHS=Si, soglia 1.4 | #8740 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.3) [RHS<=1.4]` | #8742, #8837 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8890 `Si <- (Al<=0.9, Ca<=1, Mg<=0.2, Na<=0.3) [RHS<=1.4]` | #8741, #8809 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8867 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.4]` | #8744 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8784 `Si <- (Al<=0, K<=0.4, Mg<=0.3, Na<=1.2) [RHS<=1.4]` | #8751, #8807, #8881 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8764 `Si <- (Al<=0.2, Ba<=2, Mg<=0.2, Na<=0.7, Type<=0) [RHS<=1.4]` | #8851 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8873 `Si <- (Al<=0.1, Ba<=0, K<=0.3, Mg<=0.3, Na<=0.7, Type<=1) [RHS<=1.4]` | #8772 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8786 `Si <- (Al<=0.1, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1.4]` | #8886 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8795 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.1) [RHS<=1.4]` | #8791, #8887 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8802 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.7) [RHS<=1.4]` | #8902, #8906 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8812 `Si <- (Ba<=0, K<=0, Mg<=0.2, Na<=0.6, Type<=3) [RHS<=1.4]` | #8870, #8904 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8919 `Si <- (Al<=0.1, Ca<=1, Mg<=0.8, Na<=0.4, Type<=1) [RHS<=1.3]` | #9199 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9263 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.3, Type<=1) [RHS<=1.3]` | #8920, #8922 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8921 `Si <- (Al<=0.1, Ca<=1, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=1.3]` | #9196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9262 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.3]` | #8923, #8930, #9268 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9285 `Si <- (Al<=0.4, Ca<=2, Mg<=0.4, Na<=0.2) [RHS<=1.3]` | #8924 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9136 `Si <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=1) [RHS<=1.3]` | #8925 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9074 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.8) [RHS<=1.3]` | #8926, #9033, #9040, #9041, #9043, #9044, #9283 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9016 `Si <- (Al<=0, ID<=15, Mg<=0.6, Na<=0.8) [RHS<=1.3]` | #8927, #8928, #8943, #8949, #8950, #8952, #8973, #8995, #8996, #9007, #9008, #9088, #9117, #9146, #9147, #9149, #9163, #9188, #9197, #9234, #9264, #9315 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.3 | #9132 `Si <- (Ca<=1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #8929, #8975, #9027, #9078, #9107, #9134, #9284, #9286 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #8935 `Si <- (Ca<=1, ID<=11, Mg<=1.3, Na<=0.3) [RHS<=1.3]` | #9064, #9143 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9113 `Si <- (ID<=4, K<=0.5, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #8937, #9020, #9115, #9170, #9202, #9208, #9316 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Si, soglia 1.3 | #9320 `Si <- (Ca<=1, ID<=2, Na<=0.5) [RHS<=1.3]` | #8938, #9022 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8939 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #9116 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8940 `Si <- (Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.3]` | #9061, #9207 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9204 `Si <- (Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.3]` | #8951, #8955, #9174 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9221 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.2) [RHS<=1.3]` | #8954, #9002 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9190 `Si <- (K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.3]` | #8956, #9030, #9195, #9200 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #8961 `Si <- (Al<=0.3, Ca<=3, ID<=2, K<=0.1, Mg<=0.2) [RHS<=1.3]` | #9096, #9236, #9237, #9257, #9277 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8964 `Si <- (Al<=0.3, Ca<=1, ID<=14, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=1.3]` | #8965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9018 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.4) [RHS<=1.3]` | #8966 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9314 `Si <- (Al<=0.1, Ca<=1, ID<=15, Mg<=1.5, Na<=0.4) [RHS<=1.3]` | #8967, #9122, #9123, #9133, #9252, #9308 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Si, soglia 1.3 | #9309 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=0.8, Na<=0.6) [RHS<=1.3]` | #8968, #8969 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9017 `Si <- (Al<=0.2, ID<=9, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9310 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9024 `Si <- (Ca<=3, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #9073, #9184, #9191 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9028 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.5) [RHS<=1.3]` | #9079, #9212 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9192 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.3]` | #9029 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9198 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.8, Type<=1) [RHS<=1.3]` | #9034, #9042 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9046 `Si <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=1.3]` | #9225, #9227, #9271 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9055 `Si <- (Ca<=1, ID<=15, K<=0.2, Mg<=1.3, Na<=0.4) [RHS<=1.3]` | #9059, #9063, #9258 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9067 `Si <- (Ca<=1, ID<=5, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9077 `Si <- (Al<=0.7, K<=1.5, Mg<=0.3, Na<=0.1) [RHS<=1.3]` | #9267, #9291 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9085 `Si <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.5) [RHS<=1.3]` | #9169, #9171, #9235 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9228 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.3]` | #9097 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9100 `Si <- (Ca<=1, ID<=3, K<=0.2, Na<=0.6) [RHS<=1.3]` | #9103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9105 `Si <- (Ca<=1, ID<=4, K<=0.5, Na<=0.5) [RHS<=1.3]` | #9104, #9114, #9153, #9165 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9106 `Si <- (Al<=0.7, Mg<=0.4, Na<=0) [RHS<=1.3]` | #9261 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9209 `Si <- (Al<=0.1, Ba<=1, Ca<=1, ID<=5, Na<=0.7) [RHS<=1.3]` | #9121, #9148, #9168, #9251, #9313 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9124 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.2, Na<=1.5) [RHS<=1.3]` | #9276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9126 `Si <- (Al<=0.3, Ba<=0, Ca<=1, Mg<=0, Na<=0.6) [RHS<=1.3]` | #9243, #9246 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9137 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=1.3]` | #9172, #9181 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9140 `Si <- (Ba<=0, K<=0, Mg<=0.2, Na<=0.6, Type<=1) [RHS<=1.3]` | #9273 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9141 `Si <- (Ba<=0, K<=0, Mg<=0.3, Na<=0.5, Type<=1) [RHS<=1.3]` | #9270, #9272, #9274 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9142 `Si <- (Ca<=1, ID<=15, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.3]` | #9259 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9189 `Si <- (K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1.3]` | #9178 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9326 `Si <- (Al<=1.5, ID<=1, Na<=0.2) [RHS<=1.2]` | #9437, #9643, #9730, #9770 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #9703 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #9328, #9426, #9624 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9329 `Si <- (Al<=0.7, Ca<=1, Mg<=1.5, Na<=0.1, Type<=0) [RHS<=1.2]` | #9428 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9721 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9330, #9465 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9496 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #9331, #9575, #9608, #9700 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9472 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9334, #9342, #9348, #9394, #9441, #9478, #9514, #9560, #9563, #9576, #9587, #9613, #9615, #9688, #9696, #9737, #9747 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9337 `Si <- (Ca<=2, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9335, #9403, #9458, #9512 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9641 `Si <- (ID<=15, Mg<=0.2, Na<=0) [RHS<=1.2]` | #9336, #9409, #9515 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9410 `Si <- (Al<=1.1, ID<=4, Mg<=0.1, Na<=0.5) [RHS<=1.2]` | #9338, #9513, #9516, #9590, #9614, #9636, #9763 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #9339 `Si <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9461, #9635 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9645 `Si <- (Al<=0.5, Ca<=1, K<=0, Na<=0.1) [RHS<=1.2]` | #9340 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9345 `Si <- (Al<=0.2, Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #9621 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9407 `Si <- (Al<=0.1, ID<=2, Mg<=0.4, Na<=1.5) [RHS<=1.2]` | #9356, #9491, #9495, #9677, #9679, #9692, #9712, #9738, #9742, #9744, #9745 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1.2 | #9402 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #9359, #9753, #9757 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9413 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.2) [RHS<=1.2]` | #9364, #9412, #9467, #9468, #9480, #9607, #9646 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9479 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9382, #9424 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9471 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9383, #9598 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9401 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9530, #9689, #9756, #9761 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9404 `Si <- (Al<=0.2, ID<=15, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9660, #9755 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9417 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #9418, #9487, #9578, #9631, #9759 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9473 `Si <- (Al<=0, K<=0.4, Mg<=0.2, Na<=0.5) [RHS<=1.2]` | #9427, #9431, #9432, #9433, #9474, #9620 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9627 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.5, Type<=1) [RHS<=1.2]` | #9429 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9630 `Si <- (Ba<=0, Ca<=1, ID<=5, Mg<=1.5, Na<=0.3) [RHS<=1.2]` | #9442, #9640 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9445 `Si <- (Ba<=0, Ca<=1, ID<=15, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9704 `Si <- (Al<=0.2, Ba<=0, K<=0.4, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.2]` | #9449, #9659 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9450 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9748 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9451 `Si <- (Ca<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #9452, #9454 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9453 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9723 `Si <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9470, #9542 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9574 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #9476 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9486 `Si <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.2) [RHS<=1.2]` | #9577 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9497 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #9699 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9500 `Si <- (Al<=0.7, Mg<=0.2, Na<=0) [RHS<=1.2]` | #9702 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9501 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9720 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9505 `Si <- (Ca<=1, ID<=4, K<=0.4, Na<=0.4) [RHS<=1.2]` | #9508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9526 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9527, #9528, #9685 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9529 `Si <- (Al<=0.2, Ba<=0, ID<=13, Mg<=0.1, Na<=0.7) [RHS<=1.2]` | #9543 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9642 `Si <- (Al<=0.1, Ca<=1, ID<=1) [RHS<=1.2]` | #9531, #9711 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9546 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #9541, #9599 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9555 `Si <- (Al<=0.2, Ca<=1, ID<=5, K<=0.7, Na<=0.2) [RHS<=1.2]` | #9556, #9638, #9639 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9580 `Si <- (Al<=0.2, ID<=9, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1.2]` | #9558, #9591 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9584 `Si <- (Al<=0.2, ID<=15, K<=0.4, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9579, #9583 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9589 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #9676 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9605 `Si <- (K<=0.1, Mg<=0.1, Na<=0.2, Type<=1) [RHS<=1.2]` | #9618 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9616 `Si <- (Al<=0.2, K<=0.2, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #9617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9658 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #9708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9662 `Si <- (Ba<=0, Ca<=1, ID<=15, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #9686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10078 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9776, #9876 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9859 `Si <- (Al<=0, ID<=15, Mg<=0.4, Na<=0.8) [RHS<=1.1]` | #9777, #9816, #9854, #9855, #9881, #9883, #9907, #9908, #9909, #9913, #9914, #10033, #10049, #10080 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Si, soglia 1.1 | #9783 `Si <- (Al<=0.3, Ca<=1, Mg<=1.5, Na<=0.1, Type<=0) [RHS<=1.1]` | #9875 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9954 `Si <- (Ca<=1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9784, #9792, #9870, #9911, #9960, #9964, #9986, #10002, #10008, #10028, #10029 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9963 `Si <- (Ca<=1, Mg<=0.8, Na<=0.1, Type<=0) [RHS<=1.1]` | #9785, #9884, #10037 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9787 `Si <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #9878, #10034 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9788 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #9877 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9961 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #9789, #10038 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9794 `Si <- (Ca<=1, ID<=4, Mg<=0.1, Na<=0.4) [RHS<=1.1]` | #9935, #9940, #10016 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9808 `Si <- (Ca<=3, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9796, #9869 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9801 `Si <- (Ca<=1, ID<=2, Mg<=0.8, Na<=0.4) [RHS<=1.1]` | #9806, #9867, #9936, #9938 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9807 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #9937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9813 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.2, Type<=1) [RHS<=1.1]` | #9885, #10027 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9858 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #9830, #9948, #9973, #10093 | condizione ridondante × 4 |
| RHS=Si, soglia 1.1 | #9834 `Si <- (Ba<=0, Ca<=1, K<=0.4, Mg<=0.8, Na<=0.1, Type<=1) [RHS<=1.1]` | #9835, #10052 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9860 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.5) [RHS<=1.1]` | #10087, #10090 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9861 `Si <- (Al<=0.1, ID<=2, Mg<=0.3, Na<=1.3) [RHS<=1.1]` | #9918, #9947 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9863 `Si <- (Al<=1.1, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #9931 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9865 `Si <- (Al<=0.2, ID<=4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #9949 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10025 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9874 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10035 `Si <- (Al<=0.3, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #9879 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10011 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #9880, #9998, #10030 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #10082 `Si <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9893 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9896 `Si <- (Ba<=0, K<=0.1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9966, #10081 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9926 `Si <- (Al<=0.2, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9915, #9967 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9917 `Si <- (Al<=0.1, Ca<=1, ID<=3, Na<=0.7) [RHS<=1.1]` | #9979, #10044 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9923 `Si <- (Ca<=1, ID<=4, K<=0.2, Na<=0.4) [RHS<=1.1]` | #9934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10004 `Si <- (Ca<=1, K<=0.2, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=1.1]` | #10032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10102 `Si <- (Al<=0.1, Ca<=1, ID<=5, Mg<=1.5, Na<=0.3) [RHS<=1.1]` | #10071 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10084 `Si <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #10085, #10086 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10109 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #10124, #10157, #10178, #10248, #10389, #10437 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10362 `Si <- (K<=0.1, Na<=0, Type<=0) [RHS<=1]` | #10110, #10116, #10134, #10147, #10179, #10194, #10198, #10254, #10257, #10275, #10392, #10403, #10409, #10422, #10440, #10496, #10564 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10111 `Si <- (Al<=0.3, Ca<=1, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1]` | #10404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10494 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #10117 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10129 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=1]` | #10165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10376 `Si <- (Al<=0.6, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=1]` | #10139 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10163 `Si <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10141 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10439 `Si <- (ID<=1, K<=0.5, Na<=0.2) [RHS<=1]` | #10151, #10169, #10390 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10434 `Si <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #10153, #10181, #10391 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10155 `Si <- (Ca<=1, ID<=2, Mg<=0.8, Na<=0.3) [RHS<=1]` | #10158, #10170, #10383 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #10160 `Si <- (Al<=0.3, Ba<=1, Ca<=1, K<=0, Na<=0.1, Type<=1) [RHS<=1]` | #10428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10566 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #10162, #10379 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10164 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #10516 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10171 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10366 `Si <- (Al<=0, ID<=15, Mg<=0.4, Na<=0.7) [RHS<=1]` | #10189, #10278, #10323, #10367, #10382, #10400, #10401, #10541, #10544, #10552, #10553 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1 | #10371 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10202, #10542 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10203 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #10207, #10211, #10321, #10354, #10484 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10204 `Si <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.1, Na<=0.5) [RHS<=1]` | #10361, #10532 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10563 `Si <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.3) [RHS<=1]` | #10205, #10210, #10212, #10348, #10358 | condizione ridondante × 5 |
| RHS=Si, soglia 1 | #10370 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.1) [RHS<=1]` | #10209, #10375, #10380, #10565 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10384 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10239, #10534, #10559 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10349 `Si <- (K<=0.1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #10259, #10398 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10325 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.1, Na<=0.7) [RHS<=1]` | #10334, #10462 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10399 `Si <- (Al<=0.3, K<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #10415 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10527 `Si <- (Ca<=1, ID<=15, K<=0.4, Mg<=0.8, Na<=0.3) [RHS<=1]` | #10513, #10515 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #10580 `Si <- (Ca<=1, ID<=2, K<=0.2, Na<=0.3) [RHS<=0.9]` | #10593, #10604, #10605, #10769 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.9 | #10814 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10587, #10592, #10609 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #10631 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10674 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #10638, #10718 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10667 `Si <- (Al<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #10754, #10791, #10830 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #10762 `Si <- (Al<=0.4, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10672, #10715, #10727, #10874 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10673 `Si <- (Al<=0.3, Ca<=1, ID<=5, K<=0.1, Na<=0.3) [RHS<=0.9]` | #10716 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10710 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #10781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10717 `Si <- (Al<=0.2, ID<=4, K<=0.1, Mg<=0.3, Na<=0.4) [RHS<=0.9]` | #10735 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10865 `Si <- (Al<=0, K<=0, Mg<=0.1, Na<=0.4) [RHS<=0.9]` | #10730, #10789 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10764 `Si <- (Al<=0.2, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=0.9]` | #10777, #10872 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #11095 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #10889, #10910, #10947, #10958, #11057, #11123, #11216 | condizione ridondante × 7 |
| RHS=Si, soglia 0.8 | #11093 `Si <- (ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #10890, #11014, #11054, #11063, #11115, #11124, #11125, #11165 | condizione ridondante × 8 |
| RHS=Si, soglia 0.8 | #11103 `Si <- (ID<=12, K<=0.1, Na<=0) [RHS<=0.8]` | #10905, #10912, #10915, #10921, #11080, #11202 | condizione ridondante × 6 |
| RHS=Si, soglia 0.8 | #10909 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #10916, #10919, #11181 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11086 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #10944, #10988, #11022, #11030, #11209, #11211 | condizione ridondante × 6 |
| RHS=Si, soglia 0.8 | #11071 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #10946, #11214 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10948 `Si <- (Al<=0.7, Ba<=0, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #10949, #10951, #10955, #11016, #11099, #11168 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10950 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.5) [RHS<=0.8]` | #10989, #11024, #11031, #11131 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #10978 `Si <- (Al<=0, Ca<=1, ID<=15, K<=0, Na<=0.6) [RHS<=0.8]` | #11021, #11023 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #11078 `Si <- (Al<=0.2, ID<=8, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #10990, #11064, #11116, #11127, #11201, #11206 | condizione ridondante × 6 |
| RHS=Si, soglia 0.8 | #11081 `Si <- (Al<=0.1, ID<=8, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #11117, #11169 | condizione ridondante × 2 |
| RHS=Si, soglia 0.7 | #11225 `Si <- (Al<=0.1, ID<=15, Na<=0) [RHS<=0.7]` | #11248, #11250, #11275, #11289, #11304, #11305, #11309, #11311, #11317 | condizione ridondante × 9 |
| RHS=Si, soglia 0.6 | #11341 `Si <- (Al<=0.1, ID<=15, K<=1.3, Na<=0) [RHS<=0.6]` | #11333, #11335, #11340, #11343, #11345, #11346, #11347, #11350, #11354, #11355, #11356, #11363, #11365, #11367, #11376, #11387, #11388, #11390, #11392, #11393, #11396, #11398, #11402, #11407, #11409, #11410 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.6 | #11374 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.6]` | #11403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #11427 `Si <- (Al<=0.2, Ba<=0, ID<=13, Mg<=0.1, Na<=0) [RHS<=0.5]` | #11415, #11429, #11445, #11460, #11461, #11469, #11470, #11481, #11488, #11492, #11493, #11495 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 3 |
| RHS=K, soglia 1.5 | #11634 `K <- (Al<=0.5, ID<=4, Type<=0) [RHS<=1.5]` | #11606, #11646, #11673 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11622 `K <- (Ba<=0, Ca<=2, Na<=1, Type<=1) [RHS<=1.5]` | #11608, #11617, #11618, #11678, #11679 | condizione ridondante × 5 |
| RHS=K, soglia 1.5 | #11655 `K <- (Al<=1.5, Ca<=2, Na<=0.6, Type<=1) [RHS<=1.5]` | #11609, #11611, #11621, #11677, #11682 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11669 `K <- (Al<=0.8, Ca<=2, Na<=0.1) [RHS<=1.5]` | #11610, #11628, #11642, #11658 | condizione ridondante × 4 |
| RHS=K, soglia 1.5 | #11612 `K <- (Ca<=2, ID<=15, Mg<=1.5, Na<=0.6) [RHS<=1.5]` | #11647, #11648, #11651 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11614 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=1.4, Type<=1) [RHS<=1.5]` | #11615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11659 `K <- (Al<=0.2, Ca<=2, Na<=1, Type<=3) [RHS<=1.5]` | #11616, #11656 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11675 `K <- (Ca<=2, Na<=0.9, Type<=0) [RHS<=1.5]` | #11619, #11620, #11657, #11663 | condizione ridondante × 4 |
| RHS=K, soglia 1.5 | #11625 `K <- (Al<=0.5, Na<=0.1, Type<=4) [RHS<=1.5]` | #11629, #11664, #11665, #11667 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1.5 | #11641 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4) [RHS<=1.5]` | #11630, #11636, #11637, #11639, #11640, #11653 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11645 `K <- (Al<=0.8, Ba<=0, ID<=4) [RHS<=1.5]` | #11631, #11632, #11635, #11644 | condizione ridondante × 4 |
| RHS=K, soglia 1.5 | #11638 `K <- (Ca<=3, ID<=15, Na<=0.1, Si<=1.5) [RHS<=1.5]` | #11649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11686 `K <- (Ca<=2, ID<=9, Na<=0.6) [RHS<=1.5]` | #11650, #11652, #11688 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11671 `K <- (Ca<=2, Mg<=1.5, Na<=0.3) [RHS<=1.5]` | #11660, #11676 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11681 `K <- (Ca<=3, ID<=15, Mg<=1.3, Si<=1.4) [RHS<=1.5]` | #11683 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11690 `K <- (Al<=0.5, ID<=15, Na<=0.1) [RHS<=1.4]` | #11808, #11837, #11959, #11998, #12032 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11901 `K <- (Al<=0.7, ID<=2) [RHS<=1.4]` | #11694, #11717, #11794, #11861, #11870, #11961, #11972, #11980, #11983, #11993, #12171, #12177, #12187 | condizione ridondante × 13 |
| RHS=K, soglia 1.4 | #11711 `K <- (ID<=1, Si<=1.4) [RHS<=1.4]` | #11695, #11841, #11900, #11905, #11981, #12184 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11696 `K <- (Al<=1.4, ID<=3, Na<=0.1) [RHS<=1.4]` | #11849, #11996, #12185 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11970 `K <- (Ca<=2, Mg<=0.8, Na<=1.5, Type<=1) [RHS<=1.4]` | #11697, #11698, #11772, #11773, #11830, #11954, #12010, #12023, #12044, #12046, #12057, #12063, #12064, #12116 | condizione ridondante × 9; sbilanciata × 5 |
| RHS=K, soglia 1.4 | #11719 `K <- (Mg<=1.3, Si<=1.4, Type<=0) [RHS<=1.4]` | #11699, #11714, #11754, #11761, #11829, #11853, #11969, #11971, #11973, #12016, #12017, #12047, #12055, #12074, #12134 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12068 `K <- (Al<=0.6, Mg<=0.7, Na<=0.6, Type<=4) [RHS<=1.4]` | #11700, #11701, #11817 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12117 `K <- (Mg<=0.7, Na<=0.6, Si<=1.4, Type<=2) [RHS<=1.4]` | #11702, #11732, #11760, #11826, #12029, #12048, #12065, #12067, #12090, #12119 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #12103 `K <- (Al<=1, Ca<=4, Mg<=0.3, Na<=0.4) [RHS<=1.4]` | #11703 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12140 `K <- (Ca<=2, Na<=0.5, Si<=1.1) [RHS<=1.4]` | #11704, #11835 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12062 `K <- (Al<=0.2, Mg<=0.7, Na<=1, Type<=4) [RHS<=1.4]` | #11705, #11975, #12092 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11956 `K <- (Al<=0.6, Ca<=2, Na<=0.1) [RHS<=1.4]` | #11706, #11708, #11771, #11823, #11866, #11920, #11958, #12024, #12031, #12121, #12166 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=K, soglia 1.4 | #11707 `K <- (Al<=0.1, Na<=1.2, Si<=0.2) [RHS<=1.4]` | #11762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11988 `K <- (ID<=15, Mg<=0.7, Si<=1.4) [RHS<=1.4]` | #11715, #11731, #11786, #11791, #11793, #11827, #11846, #11881, #11960, #12005, #12084, #12086, #12127, #12172 | condizione ridondante × 14 |
| RHS=K, soglia 1.4 | #11716 `K <- (Ca<=3, ID<=2, Mg<=1.5, Na<=0.3) [RHS<=1.4]` | #12186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11720 `K <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1.4]` | #11864, #11865 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12015 `K <- (Mg<=0.4, Si<=0.1) [RHS<=1.4]` | #11721, #11756, #11758, #11919, #12019, #12022, #12088, #12110, #12135 | condizione ridondante × 9 |
| RHS=K, soglia 1.4 | #11854 `K <- (Al<=0.5, Mg<=0.7, Type<=1) [RHS<=1.4]` | #11722, #11751, #11753, #11814, #11832, #11833, #11885, #11974, #11976, #12075, #12076, #12077, #12078, #12080, #12167 | condizione ridondante × 15 |
| RHS=K, soglia 1.4 | #11867 `K <- (Al<=1.1, Fe<=0, ID<=4, Si<=1.5, Type<=0) [RHS<=1.4]` | #11723, #11836, #11938, #11967, #12030 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12174 `K <- (ID<=4, Na<=0.4, Si<=1.4) [RHS<=1.4]` | #11724 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11878 `K <- (Ca<=2, ID<=15, Na<=0.9, Type<=0) [RHS<=1.4]` | #11725, #11888, #11889, #12009 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11965 `K <- (Ca<=2, Mg<=1.4, Na<=0.3) [RHS<=1.4]` | #11728, #11948, #12059, #12113 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11839 `K <- (Ca<=3, ID<=15, Na<=1, Si<=0.2) [RHS<=1.4]` | #11729, #12087 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12139 `K <- (Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11730, #11812, #11942 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11966 `K <- (Ca<=2, Mg<=0.8, Na<=0.7) [RHS<=1.4]` | #11733, #11739, #11742, #11745, #11774, #11815, #11816, #11834, #11887, #12028, #12049, #12053, #12054, #12089, #12114, #12115 | condizione ridondante × 16 |
| RHS=K, soglia 1.4 | #11807 `K <- (Al<=0.8, ID<=4, Na<=0.3, Type<=0) [RHS<=1.4]` | #11734, #11779, #11780, #11805, #11848, #11868, #11906, #11932 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11801 `K <- (Al<=0.3, ID<=4, Type<=0) [RHS<=1.4]` | #11736, #11872, #11873, #11904, #12001, #12002, #12132 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #12175 `K <- (ID<=7, Na<=0.1, Si<=1.5) [RHS<=1.4]` | #11737, #11782 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11738 `K <- (Al<=0.8, Si<=0.1, Type<=0) [RHS<=1.4]` | #11917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12039 `K <- (Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=1.4]` | #11740, #11741, #12096, #12101, #12147, #12148 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #11769 `K <- (Al<=0.5, Mg<=0.1, Si<=1.3) [RHS<=1.4]` | #11743, #11747, #12149, #12150 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #12040 `K <- (Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #11744, #12153 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11770 `K <- (Al<=0.7, Mg<=0.1, Si<=0.6) [RHS<=1.4]` | #11746 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12042 `K <- (Mg<=0.2, Na<=0.5, Si<=1.2) [RHS<=1.4]` | #11748, #12098, #12104, #12155 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #11894 `K <- (Al<=0.5, Ca<=2, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #11749, #11896 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11750 `K <- (Ca<=2, Mg<=0.4, Na<=1.5, Si<=1.2) [RHS<=1.4]` | #11893 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12142 `K <- (Ca<=2, Na<=0.9, Si<=0.9) [RHS<=1.4]` | #11752, #11824, #12027, #12045, #12072, #12141 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11994 `K <- (Al<=0, Mg<=1.3) [RHS<=1.4]` | #11755, #11943, #11985 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #12136 `K <- (Ca<=2, Na<=1.2, Si<=0.5) [RHS<=1.4]` | #11757, #12026, #12137 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11763 `K <- (Al<=0.1, Mg<=1.3, Si<=0.8) [RHS<=1.4]` | #12160 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11766 `K <- (Al<=0.6, Mg<=0.7, Si<=0.4) [RHS<=1.4]` | #11764, #11892, #12050, #12082, #12152, #12157 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11923 `K <- (Al<=0.1, Mg<=1.3, Na<=1) [RHS<=1.4]` | #11767, #11855, #11940, #11944, #11951, #12081, #12158, #12159 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11768 `K <- (Al<=0.4, Mg<=0.1, Si<=1.5) [RHS<=1.4]` | #12097, #12102, #12151 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11859 `K <- (Ca<=2, ID<=15, Si<=0.4) [RHS<=1.4]` | #11775, #12043 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11863 `K <- (Ca<=2, ID<=13, Si<=0.5) [RHS<=1.4]` | #11776, #12034 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11777 `K <- (Al<=1.1, Fe<=0, ID<=4, Na<=0.2, Type<=0) [RHS<=1.4]` | #11929 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11850 `K <- (Al<=1.2, Fe<=0, ID<=2, Na<=0.8) [RHS<=1.4]` | #11778, #11806, #11851, #11890, #11903, #11930, #11931 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11860 `K <- (Ca<=4, ID<=4, Si<=1.4) [RHS<=1.4]` | #11781, #11796, #11810, #11882, #11911, #11989, #12124, #12126, #12183 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11784 `K <- (Al<=1.1, ID<=7, Mg<=1, Na<=0.3) [RHS<=1.4]` | #11783, #11902, #11933, #11934, #11935, #11962 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11802 `K <- (Ba<=1, Ca<=2, ID<=15, Na<=0.2) [RHS<=1.4]` | #11785, #11842 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11990 `K <- (ID<=5, Mg<=1.3, Si<=1.4) [RHS<=1.4]` | #11787 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11992 `K <- (ID<=7, Mg<=0.9, Si<=1.4) [RHS<=1.4]` | #11789, #11856, #11912, #12036, #12083, #12170 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11790 `K <- (Al<=1.1, ID<=9, Mg<=0.7, Na<=1.5) [RHS<=1.4]` | #11792, #11963, #12035 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11800 `K <- (Al<=0.7, ID<=3, Type<=0) [RHS<=1.4]` | #11795, #11869, #11871, #12000, #12123 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11875 `K <- (Al<=0.5, ID<=15, Mg<=0.7) [RHS<=1.4]` | #11797, #11914, #12073, #12129, #12130 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #11874 `K <- (Al<=0.5, ID<=5, Mg<=1.3) [RHS<=1.4]` | #11798 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11876 `K <- (Al<=0.5, ID<=8, Mg<=0.9) [RHS<=1.4]` | #11799, #11987 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11803 `K <- (Ba<=1, Ca<=2, ID<=9, Na<=0.6) [RHS<=1.4]` | #11804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11852 `K <- (Al<=1.1, Fe<=0, ID<=3, Na<=0.4) [RHS<=1.4]` | #11809, #11847 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11984 `K <- (Al<=0.2, ID<=5, Si<=0.2) [RHS<=1.4]` | #11811, #11913, #11977 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11897 `K <- (Al<=0.6, Ca<=3, Mg<=1.5, Si<=0.2) [RHS<=1.4]` | #11813, #12025, #12118 | sbilanciata × 3 |
| RHS=K, soglia 1.4 | #12060 `K <- (Al<=0.4, Mg<=0.7, Na<=0.9, Type<=4) [RHS<=1.4]` | #11818, #11819, #11822, #11886, #11941, #12021, #12079, #12091 | sbilanciata × 7; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11843 `K <- (Ca<=2, ID<=12, Na<=0.9, Si<=1.3) [RHS<=1.4]` | #11828, #11840, #11845, #12006, #12007, #12008, #12033 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12112 `K <- (Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.4]` | #11831 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11857 `K <- (Ca<=3, ID<=7, Si<=0.2) [RHS<=1.4]` | #11838, #11884 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11844 `K <- (Ca<=2, ID<=15, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11997, #11999 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11858 `K <- (Ca<=3, ID<=15, Si<=0.1) [RHS<=1.4]` | #11883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11862 `K <- (Ca<=4, ID<=5, Si<=0.2) [RHS<=1.4]` | #11991, #12178 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11879 `K <- (Ca<=2, ID<=7, Na<=1.5, Type<=0) [RHS<=1.4]` | #11880, #11978 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11895 `K <- (Al<=0.7, Ca<=2, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #12071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12133 `K <- (Al<=0.2, Ca<=2, ID<=15, Mg<=1.5) [RHS<=1.4]` | #11909, #12125 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11927 `K <- (Al<=1, Mg<=0.2, Na<=0.3) [RHS<=1.4]` | #11910, #11928, #12146, #12165 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11921 `K <- (Al<=0.4, Mg<=1.3, Na<=0.2) [RHS<=1.4]` | #12058, #12138, #12143 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11922 `K <- (Al<=0.4, Mg<=0.7, Na<=0.3) [RHS<=1.4]` | #12069 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11924 `K <- (Al<=1.1, Mg<=0, Na<=0.3) [RHS<=1.4]` | #12107 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11986 `K <- (Al<=0.4, Ca<=2, ID<=11, Type<=0) [RHS<=1.4]` | #11936 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12012 `K <- (Ca<=1, Na<=0.9, Type<=1) [RHS<=1.4]` | #11946, #11947, #11949, #11953 | condizione ridondante × 4 |
| RHS=K, soglia 1.4 | #12111 `K <- (Ca<=2, Si<=0.5, Type<=0) [RHS<=1.4]` | #12020 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12051 `K <- (Ca<=6, Mg<=0.7, Na<=1.5, Si<=0.6, Type<=3) [RHS<=1.4]` | #12052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12061 `K <- (Al<=0.4, Mg<=0.2, Na<=1, Type<=4) [RHS<=1.4]` | #12095 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12099 `K <- (Al<=1, Ca<=3, Mg<=0.3, Na<=0.5) [RHS<=1.4]` | #12066, #12122, #12154 | sbilanciata × 3 |
| RHS=K, soglia 1.4 | #12163 `K <- (Al<=0.4, Mg<=0.7, Na<=0.5, Si<=1.5) [RHS<=1.4]` | #12093, #12094, #12164, #12169 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12106 `K <- (Al<=0.6, Ca<=4, Mg<=0.3, Na<=0.5) [RHS<=1.4]` | #12105, #12161 | sbilanciata × 2 |
| RHS=K, soglia 1.4 | #12108 `K <- (Al<=1, Ca<=6, Mg<=0.2, Na<=0.4) [RHS<=1.4]` | #12109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12156 `K <- (Al<=0.6, Mg<=0.7, Na<=0.5, Si<=0.6) [RHS<=1.4]` | #12120, #12168 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12190 `K <- (Al<=0.8, Mg<=0.4, Si<=0) [RHS<=1.3]` | #12198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.3 | #12205 `K <- (Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.3]` | #12191, #12196, #12204 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12207 `K <- (Ba<=0, Ca<=4, Fe<=0, ID<=4, Si<=1.5) [RHS<=1.2]` | #12227, #12238 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12208 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #12277 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12251 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #12209, #12235, #12278 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12211 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #12215 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12212 `K <- (Al<=0.5, Na<=1.5, Si<=0) [RHS<=1.2]` | #12216, #12217, #12221, #12244 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12260 `K <- (Al<=1.2, Ba<=1, ID<=2, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #12214, #12241, #12263 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12218 `K <- (Al<=0.3, Ca<=1, Si<=1.4) [RHS<=1.2]` | #12228, #12234, #12265 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12220 `K <- (Ba<=1, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1.2]` | #12240, #12242 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12222 `K <- (Al<=0.8, Mg<=0.2, Si<=0) [RHS<=1.2]` | #12223, #12250, #12261, #12266, #12267, #12274, #12275 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.2 | #12246 `K <- (Ba<=1, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #12224 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #12226 `K <- (Al<=1.2, Ba<=1, Fe<=0, ID<=2, Na<=0.4) [RHS<=1.2]` | #12249 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12268 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #12229, #12230, #12231 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12269 `K <- (Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.2]` | #12232, #12233, #12243, #12264, #12270 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12245 `K <- (Ba<=1, ID<=5, Mg<=1.3, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #12248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12252 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #12256, #12258, #12272 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12253 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #12254, #12257, #12271, #12273 | condizione ridondante × 4 |
| RHS=K, soglia 1.1 | #12279 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=1.1]` | #12298, #12339, #12370, #12411 | condizione ridondante × 4 |
| RHS=K, soglia 1.1 | #12349 `K <- (Al<=0.5, Ca<=3, Na<=0.2, Si<=0.2, Type<=5) [RHS<=1.1]` | #12280, #12346, #12380, #12381 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12364 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Si<=1.5) [RHS<=1.1]` | #12281, #12311, #12312, #12329, #12337, #12367, #12375, #12377, #12384, #12414, #12415 | condizione ridondante × 11 |
| RHS=K, soglia 1.1 | #12290 `K <- (Ba<=0, Ca<=2, Mg<=1.5, Na<=0.8) [RHS<=1.1]` | #12282, #12299, #12300, #12301, #12305, #12306, #12307, #12334, #12335, #12358, #12374, #12385, #12392, #12393, #12395, #12410, #12416 | condizione ridondante × 17 |
| RHS=K, soglia 1.1 | #12283 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12340 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12454 `K <- (Al<=0.1, Si<=0) [RHS<=1.1]` | #12284, #12292, #12310, #12348 | condizione ridondante × 4 |
| RHS=K, soglia 1.1 | #12285 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #12319, #12326 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12435 `K <- (Ba<=0, Ca<=4, Si<=0.1) [RHS<=1.1]` | #12287, #12379, #12387 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #12438 `K <- (Ca<=1, Na<=0.4, Si<=1.5) [RHS<=1.1]` | #12288, #12332, #12389, #12390, #12399, #12412, #12413, #12431 | condizione ridondante × 8 |
| RHS=K, soglia 1.1 | #12396 `K <- (Al<=0.5, Ca<=1, Mg<=1.5) [RHS<=1.1]` | #12289, #12328, #12330, #12378, #12437 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12447 `K <- (Al<=0.5, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12291, #12317, #12421, #12452 | sbilanciata × 4 |
| RHS=K, soglia 1.1 | #12293 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #12320 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12446 `K <- (Al<=0.5, Mg<=0.4, Na<=0.4, Si<=0) [RHS<=1.1]` | #12294, #12295, #12296, #12323, #12324, #12440 | condizione ridondante × 6 |
| RHS=K, soglia 1.1 | #12427 `K <- (Ba<=0, Ca<=2, Na<=0.2, Si<=1.5) [RHS<=1.1]` | #12297 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12354 `K <- (Ba<=0, Mg<=1.3, Na<=0.6, Si<=1) [RHS<=1.1]` | #12302, #12303, #12309, #12336, #12338, #12391, #12394, #12397, #12398, #12417, #12433 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #12304, #12308, #12350, #12351, #12383, #12405, #12406, #12424 | condizione ridondante × 8 |
| RHS=K, soglia 1.1 | #12363 `K <- (Al<=0.7, Ba<=0, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #12313, #12419, #12420 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12314 `K <- (Al<=0.2, Ca<=3, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #12450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12316 `K <- (Al<=0.3, Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #12341, #12441 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12448 `K <- (Al<=0.2, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #12318, #12443, #12451 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12439 `K <- (Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #12321, #12426 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12357 `K <- (Al<=0, Mg<=1.3, Na<=0.5) [RHS<=1.1]` | #12327, #12436 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #12430 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #12331, #12361, #12365, #12369 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12434 `K <- (Ba<=2, Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.1]` | #12333, #12432 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12409 `K <- (Al<=0.5, Ba<=2, Mg<=1.3, Na<=0.2, Si<=0.3, Type<=4) [RHS<=1.1]` | #12342, #12343, #12344, #12407, #12408 | sbilanciata × 5 |
| RHS=K, soglia 1.1 | #12347 `K <- (Al<=0.5, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #12382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12429 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2) [RHS<=1.1]` | #12355, #12362, #12423 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #12428 `K <- (Ba<=0, Ca<=2, Na<=1.5, Si<=0.6) [RHS<=1.1]` | #12360 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12422 `K <- (Al<=0.2, Ba<=2, Na<=0.3, Si<=0.2) [RHS<=1.1]` | #12449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12444 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #12442, #12445 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12462 `K <- (Ba<=0, ID<=15, Mg<=0.7, Si<=1.4) [RHS<=1]` | #12456, #12463, #12478, #12479, #12480, #12522, #12559, #12608, #12609, #12639, #12640, #12646, #12650, #12676, #12682, #12689, #12698, #12699 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 1 | #12636 `K <- (Al<=0.5, Ca<=1, Mg<=1.2) [RHS<=1]` | #12457, #12469, #12470, #12471, #12474, #12476, #12484, #12485, #12508, #12513, #12516, #12535, #12537, #12538, #12539, #12540, #12551, #12552, #12553, #12554, #12555, #12563, #12576, #12614, #12615, #12616, #12637, #12673, #12675 | condizione ridondante × 27; sbilanciata × 2 |
| RHS=K, soglia 1 | #12599 `K <- (Ba<=0, Ca<=6, Mg<=0.6, Na<=1.5, Si<=0.6) [RHS<=1]` | #12458, #12494, #12589, #12605, #12683 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1 | #12482 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=1]` | #12459, #12460, #12461, #12500, #12501, #12526, #12600, #12619, #12623, #12624, #12625, #12632, #12635, #12687, #12688 | condizione ridondante × 15 |
| RHS=K, soglia 1 | #12714 `K <- (Ba<=0, Ca<=2, Si<=1.5, Type<=0) [RHS<=1]` | #12464, #12467, #12475, #12505, #12506, #12514, #12533, #12534, #12596, #12622, #12664, #12665, #12666, #12667, #12713, #12715 | condizione ridondante × 12; sbilanciata × 4 |
| RHS=K, soglia 1 | #12465 `K <- (Al<=0.5, Ba<=0, Mg<=1.3, Type<=1) [RHS<=1]` | #12493, #12507, #12545, #12546, #12547, #12597, #12620, #12633, #12651, #12652, #12653, #12654, #12655, #12684 | condizione ridondante × 14 |
| RHS=K, soglia 1 | #12722 `K <- (Ca<=1, ID<=15, Na<=0.9) [RHS<=1]` | #12466, #12518, #12519, #12523, #12560, #12643, #12701 | condizione ridondante × 7 |
| RHS=K, soglia 1 | #12595 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.4, Type<=3) [RHS<=1]` | #12468, #12657 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12472 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.3, Type<=2) [RHS<=1]` | #12548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12574 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #12477, #12491, #12575, #12580, #12659, #12660, #12670, #12674, #12693, #12705, #12720 | condizione ridondante × 11 |
| RHS=K, soglia 1 | #12481 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.2) [RHS<=1]` | #12611 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12486 `K <- (Ba<=0, Ca<=2, ID<=8, Mg<=1.5) [RHS<=1]` | #12520, #12562, #12679 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12488 `K <- (Al<=1.5, Ca<=2, Si<=0) [RHS<=1]` | #12718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12719 `K <- (Ca<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #12489, #12529, #12703, #12716 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12566 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.8) [RHS<=1]` | #12492 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12495 `K <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.6, Type<=3) [RHS<=1]` | #12510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12570 `K <- (Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.2) [RHS<=1]` | #12496, #12511, #12515, #12617, #12628 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #12557 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #12497, #12618 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12498 `K <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #12512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12717 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #12499 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12571 `K <- (Ba<=0, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=1]` | #12502, #12504, #12543, #12544, #12568, #12590, #12591, #12601, #12602, #12613, #12631, #12634, #12656, #12658 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=K, soglia 1 | #12672 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #12503 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12567 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.6) [RHS<=1]` | #12509 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12521 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=1.3) [RHS<=1]` | #12524, #12607, #12610, #12644, #12681 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1 | #12584 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Si<=1.5) [RHS<=1]` | #12525, #12663, #12668, #12692 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1 | #12550 `K <- (Al<=0.1, Ba<=0, Mg<=1.3) [RHS<=1]` | #12536, #12662, #12690, #12695 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12565 `K <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=0.7) [RHS<=1]` | #12556, #12697 | sbilanciata × 2 |
| RHS=K, soglia 1 | #12709 `K <- (Al<=1.4, Ba<=0, Ca<=1, ID<=12) [RHS<=1]` | #12561, #12577, #12578, #12641 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12564 `K <- (Al<=0.4, Ca<=1, ID<=15, Na<=1.4) [RHS<=1]` | #12572, #12710, #12712 | sbilanciata × 3 |
| RHS=K, soglia 1 | #12573 `K <- (Ca<=1, Si<=0.4) [RHS<=1]` | #12604, #12704 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12583 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1.5) [RHS<=1]` | #12594, #12621 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12696 `K <- (Ba<=1, Ca<=1, Na<=1.5, Si<=1) [RHS<=1]` | #12585, #12587, #12588, #12598, #12671 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1 | #12586 `K <- (Al<=0.5, Ba<=0, Mg<=0.3, Si<=1.3) [RHS<=1]` | #12592, #12593, #12603, #12606 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12629 `K <- (Ba<=0, Ca<=6, Mg<=1.3, Na<=0.4, Si<=1.4, Type<=0) [RHS<=1]` | #12630, #12685, #12686 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1 | #12680 `K <- (Ba<=0, Ca<=2, ID<=12, Na<=1.1, Si<=1.3) [RHS<=1]` | #12642, #12647, #12648, #12649, #12677 | sbilanciata × 5 |
| RHS=K, soglia 1 | #12645 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #12700, #12707 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12706 `K <- (Al<=0.8, Ba<=0, Ca<=2, ID<=13) [RHS<=1]` | #12711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12725 `K <- (Ba<=0, ID<=14, Mg<=1.3, Si<=0.9) [RHS<=0.9]` | #12735, #12736, #12754, #12791, #12928, #12930, #12965, #12970 | condizione ridondante × 8 |
| RHS=K, soglia 0.9 | #12906 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #12727, #12728, #12743, #12748, #12749, #12750, #12751, #12752, #12755, #12759, #12801, #12834, #12844, #12845, #12903, #12904, #12905, #12908, #12945, #12950, #12990, #13001, #13002, #13015, #13016 | condizione ridondante × 24; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12895 `K <- (Al<=0.8, Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=0.9]` | #12729, #12817, #12899, #12932, #12933, #12975 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12821 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Na<=0.9, Type<=3) [RHS<=0.9]` | #12731, #12805, #12816, #12818, #12819, #12820, #12865, #12871, #12897, #12898, #12901, #12931, #12974 | sbilanciata × 9; condizione ridondante × 4 |
| RHS=K, soglia 0.9 | #12744 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.2, Type<=2) [RHS<=0.9]` | #12732, #12877, #12894, #12934, #12972, #12973 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12874 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.9) [RHS<=0.9]` | #12733, #12767, #12867, #12870, #12872, #12873, #12918, #12919 | sbilanciata × 7; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12806 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.1, Si<=1.1) [RHS<=0.9]` | #12734, #12814, #12876, #12896, #12914 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12856 `K <- (Al<=0.4, Ca<=1, ID<=15, Si<=1) [RHS<=0.9]` | #12737, #12789, #12925, #12926 | condizione ridondante × 4 |
| RHS=K, soglia 0.9 | #12738 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Type<=0) [RHS<=0.9]` | #12769, #12884, #12910, #12941, #12957 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #13021 `K <- (Ca<=1, ID<=15, Na<=0.8) [RHS<=0.9]` | #12739, #12847 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12853 `K <- (Al<=0.4, Ca<=1, ID<=15, Na<=1) [RHS<=0.9]` | #12741, #12790, #12854, #12889, #12922, #12923, #12971 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12781 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #12742, #12909, #13006, #13010 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12940 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #12753, #12775, #12885, #12886 | condizione ridondante × 4 |
| RHS=K, soglia 0.9 | #12862 `K <- (Ca<=0, Si<=1) [RHS<=0.9]` | #12756, #12758, #12770, #12863, #12864, #12902, #12907, #12939, #12985, #13000, #13004 | condizione ridondante × 11 |
| RHS=K, soglia 0.9 | #12947 `K <- (Ca<=1, Na<=1.2, Si<=0.5, Type<=4) [RHS<=0.9]` | #12757, #12803, #12807, #12808, #12836, #12838, #12839, #12841, #12849, #12943, #12944, #12955, #12958, #12961, #12977, #12982, #12992, #12996 | sbilanciata × 10; condizione ridondante × 8 |
| RHS=K, soglia 0.9 | #12880 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #12760, #12762, #12917 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12987 `K <- (Ca<=1, Mg<=0.2, Na<=1.4, Si<=1, Type<=2) [RHS<=0.9]` | #12761, #12779, #12989, #13012, #13013 | sbilanciata × 5 |
| RHS=K, soglia 0.9 | #12764 `K <- (Ba<=0, Mg<=0.2, Na<=1.5, Si<=1, Type<=2) [RHS<=0.9]` | #12869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #13005 `K <- (Ba<=0, Ca<=2, Si<=0.9, Type<=0) [RHS<=0.9]` | #12765, #12766, #12773, #12774, #12912, #12942, #13008, #13009 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 0.9 | #12948 `K <- (Ca<=1, Na<=0.9, Si<=1, Type<=2) [RHS<=0.9]` | #12772, #12778, #12802, #12804, #12809, #12813, #12835, #12837, #12843, #12946, #12952, #12988, #12991, #12993, #13014 | condizione ridondante × 12; sbilanciata × 3 |
| RHS=K, soglia 0.9 | #12776 `K <- (Ba<=1, Ca<=1, ID<=14, Si<=0.9) [RHS<=0.9]` | #12826, #12887, #12888, #12927, #12963, #12968, #12998 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12777 `K <- (Ba<=0, Ca<=2, ID<=14, Si<=0.6) [RHS<=0.9]` | #12966, #12967 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12881 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=1) [RHS<=0.9]` | #12780, #12799, #12829, #12879, #12916, #13017 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12995 `K <- (Ba<=2, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #12783, #12810, #12882 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12786 `K <- (Al<=0.4, Ca<=1, ID<=13, Na<=1.5, Si<=1.1) [RHS<=0.9]` | #12787 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12846 `K <- (Ba<=0, Ca<=2, ID<=15, Na<=0.8, Type<=1) [RHS<=0.9]` | #12792, #12850, #12851, #12890, #12921, #12924, #12969 | sbilanciata × 5; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12815 `K <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=0.9]` | #12793, #12796, #12855, #12859, #12984 | condizione ridondante × 5 |
| RHS=K, soglia 0.9 | #12794 `K <- (Ca<=1, ID<=15, Na<=0.9, Si<=1) [RHS<=0.9]` | #12964 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12795 `K <- (Ca<=1, ID<=13, Na<=1.5, Si<=0.5) [RHS<=0.9]` | #12858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12999 `K <- (Al<=0.4, Ca<=1, Mg<=1.5, Na<=1.2) [RHS<=0.9]` | #12797, #12800, #12827, #12830, #12831, #12832 | condizione ridondante × 6 |
| RHS=K, soglia 0.9 | #12978 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=1.1) [RHS<=0.9]` | #12798, #12828 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12949 `K <- (Ca<=1, Na<=0.6, Si<=1.2, Type<=4) [RHS<=0.9]` | #12812, #12822, #12823, #12842, #12935, #12936, #12937, #12976, #12994 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12824 `K <- (Ba<=0, Si<=0) [RHS<=0.9]` | #12960, #13007 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12951 `K <- (Ca<=1, Na<=1.5, Si<=0.4, Type<=4) [RHS<=0.9]` | #12840, #12868, #12892, #12893, #12962, #12983, #12997 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.9 | #12848 `K <- (Al<=0.3, Ca<=1, Mg<=1.5, Si<=1) [RHS<=0.9]` | #12866, #12878, #12956, #12979, #12981 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12959 `K <- (Al<=0.3, Ca<=1, Si<=0.6, Type<=5) [RHS<=0.9]` | #12980 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13022 `K <- (Al<=0.8, ID<=3, Na<=0.2) [RHS<=0.8]` | #13094, #13162 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13024 `K <- (Ba<=0, ID<=13, Mg<=1.3, Si<=0.9) [RHS<=0.8]` | #13087, #13452, #13453, #13485, #13495 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13025 `K <- (Ba<=0, ID<=14, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13048, #13049, #13230, #13253, #13259 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13199 `K <- (Ca<=1, ID<=15, Si<=0.3) [RHS<=0.8]` | #13026, #13027, #13050, #13051, #13052, #13086, #13144, #13260 | condizione ridondante × 8 |
| RHS=K, soglia 0.8 | #13152 `K <- (Al<=0.8, Ba<=0, ID<=13, Mg<=0.2) [RHS<=0.8]` | #13028, #13053, #13085, #13254, #13423, #13493, #13524, #13525 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13029 `K <- (Ba<=0, ID<=14, Mg<=0.2, Si<=1) [RHS<=0.8]` | #13256 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13106 `K <- (Ba<=0, Ca<=2, ID<=7, Mg<=1.5) [RHS<=0.8]` | #13030, #13146, #13151, #13157, #13257, #13337, #13425, #13437, #13483, #13545 | condizione ridondante × 5; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13395 `K <- (Ca<=1, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13033, #13045, #13075, #13186, #13188, #13191, #13192, #13212, #13371, #13400, #13409, #13481, #13482 | condizione ridondante × 13 |
| RHS=K, soglia 0.8 | #13034 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #13316 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13035 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=0.8]` | #13072, #13324 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13036 `K <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #13272, #13365 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13300 `K <- (Al<=1.4, Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.8) [RHS<=0.8]` | #13037, #13039, #13042, #13383, #13497, #13499, #13500 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13572 `K <- (Ca<=1, Na<=0.2, Si<=1) [RHS<=0.8]` | #13038, #13070, #13073, #13091, #13128, #13210, #13215, #13276, #13299, #13313, #13315, #13363 | condizione ridondante × 12 |
| RHS=K, soglia 0.8 | #13271 `K <- (Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.2) [RHS<=0.8]` | #13040, #13356, #13404, #13498 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13470 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #13041, #13518 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13333 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #13043, #13115, #13298, #13355, #13469 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13089 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #13044, #13202, #13203, #13216, #13367, #13370, #13419, #13458, #13463, #13464, #13504 | condizione ridondante × 11 |
| RHS=K, soglia 0.8 | #13149 `K <- (Al<=0.4, Ba<=0, ID<=13, Mg<=0.7) [RHS<=0.8]` | #13046, #13064, #13150, #13269, #13270, #13286, #13289, #13336, #13433, #13434, #13451, #13550, #13552 | condizione ridondante × 7; sbilanciata × 6 |
| RHS=K, soglia 0.8 | #13047 `K <- (Al<=0.4, Ba<=0, ID<=14, Mg<=0.5, Si<=1) [RHS<=0.8]` | #13229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13054 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #13349, #13397 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13055 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.8]` | #13068, #13193, #13414, #13416, #13556 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13061 `K <- (Ca<=1, ID<=15, Mg<=0.2, Na<=1.2) [RHS<=0.8]` | #13056, #13232, #13255, #13339, #13342, #13424, #13494 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13057 `K <- (Al<=1.3, Ba<=0, ID<=2, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=0.8]` | #13231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13060 `K <- (Ca<=1, ID<=13, Mg<=0.2, Na<=1.5) [RHS<=0.8]` | #13527, #13553 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13062 `K <- (Ca<=1, ID<=15, Mg<=0.5, Na<=1) [RHS<=0.8]` | #13252, #13258, #13338, #13426 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13578 `K <- (Ca<=1, ID<=13, Na<=0.8) [RHS<=0.8]` | #13063, #13226, #13244 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13066 `K <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.2, Type<=0) [RHS<=0.8]` | #13065, #13335, #13559 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13237 `K <- (Ba<=0, Na<=1, Si<=0.1, Type<=2) [RHS<=0.8]` | #13067, #13142, #13196, #13239, #13402, #13411, #13415 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13069 `K <- (Al<=1.1, Ba<=0, Si<=0) [RHS<=0.8]` | #13109, #13418, #13478 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13475 `K <- (Al<=0.1, Ca<=1, Si<=1.3, Type<=4) [RHS<=0.8]` | #13071, #13078, #13234, #13293, #13294, #13376, #13505 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13074 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.4, Type<=1) [RHS<=0.8]` | #13465 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13211 `K <- (Al<=1.1, Ba<=0, Mg<=0.5, Na<=0.3, Type<=5) [RHS<=0.8]` | #13076, #13134, #13222 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13396 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #13077, #13080, #13081, #13082, #13097, #13139, #13387, #13471, #13517 | condizione ridondante × 9 |
| RHS=K, soglia 0.8 | #13108 `K <- (Al<=0, Ca<=1, Si<=1.5) [RHS<=0.8]` | #13079, #13295 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13083 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #13124 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13287 `K <- (Ca<=0, Si<=0.3) [RHS<=0.8]` | #13088, #13388, #13393, #13509, #13537 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13090 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #13207, #13350, #13368, #13369, #13374, #13377, #13386, #13420, #13457, #13503 | condizione ridondante × 10 |
| RHS=K, soglia 0.8 | #13092 `K <- (Al<=1.1, Ba<=0, ID<=15, Na<=0.1) [RHS<=0.8]` | #13573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13093 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=1.5) [RHS<=0.8]` | #13340, #13413, #13574 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13095 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #13248, #13296, #13357 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13168 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13096, #13174, #13236, #13408 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13332 `K <- (Al<=0.5, Ba<=0, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13099, #13102, #13116, #13165, #13417, #13496, #13511, #13512, #13563, #13564 | condizione ridondante × 10 |
| RHS=K, soglia 0.8 | #13100 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Si<=1, Type<=1) [RHS<=0.8]` | #13514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13329 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #13101, #13304, #13567 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13399 `K <- (Ca<=1, Mg<=0.2, Si<=1.4, Type<=0) [RHS<=0.8]` | #13103, #13104, #13135, #13136, #13137, #13194, #13195, #13348, #13390 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13156 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.8]` | #13105, #13341, #13343 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13111 `K <- (Ba<=0, ID<=2, Si<=1.4) [RHS<=0.8]` | #13107, #13153, #13412 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13110 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #13169, #13506 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13113 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #13575 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13353 `K <- (Ba<=0, Ca<=5, Mg<=0.4, Na<=0.8, Si<=1) [RHS<=0.8]` | #13114, #13297, #13305, #13306, #13309, #13311 | sbilanciata × 6 |
| RHS=K, soglia 0.8 | #13117 `K <- (Ba<=0, Mg<=1.3, Na<=0.5, Si<=1, Type<=0) [RHS<=0.8]` | #13118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13560 `K <- (Ba<=0, Ca<=2, Si<=0.3, Type<=0) [RHS<=0.8]` | #13119, #13555 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13221 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Na<=1, Type<=1) [RHS<=0.8]` | #13120, #13131, #13132, #13219, #13308, #13323, #13352, #13459, #13462, #13501 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13331 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=1) [RHS<=0.8]` | #13121, #13126, #13310, #13566 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13122 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=0.8]` | #13205, #13502 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13273 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #13123, #13133, #13206, #13319, #13320, #13358, #13359 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13554 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #13125, #13127, #13398 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13466 `K <- (Ca<=1, Na<=0.5, Type<=0) [RHS<=0.8]` | #13140, #13141, #13351 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13143 `K <- (Ba<=1, Ca<=1, ID<=13, Si<=0.9) [RHS<=0.8]` | #13182, #13532 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13145 `K <- (Ba<=0, Ca<=2, ID<=9, Si<=0.8) [RHS<=0.8]` | #13148, #13488, #13489 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13201 `K <- (Ca<=1, ID<=13, Si<=0.5) [RHS<=0.8]` | #13147 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13225 `K <- (Al<=0.8, Ba<=0, ID<=3) [RHS<=0.8]` | #13154, #13448 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13546 `K <- (Al<=1, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #13155, #13522 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13456 `K <- (Ba<=0, Ca<=2, ID<=5) [RHS<=0.8]` | #13160, #13161, #13436, #13548 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13455 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #13163, #13200, #13243, #13247, #13285, #13290, #13582, #13583 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13164 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=0.8) [RHS<=0.8]` | #13177, #13178, #13438, #13440, #13490, #13492 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #13330 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=1.5) [RHS<=0.8]` | #13166, #13233, #13292, #13327 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13167 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #13242 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13280 `K <- (Al<=0.4, Ca<=1, ID<=10, Si<=1.4) [RHS<=0.8]` | #13175, #13429, #13450 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13181 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13176, #13261, #13263, #13486 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13245 `K <- (Ba<=0, Ca<=2, ID<=15, Na<=0.5, Type<=1) [RHS<=0.8]` | #13179, #13180, #13251, #13334, #13344, #13427, #13435, #13439, #13487, #13491 | sbilanciata × 6; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13317 `K <- (Al<=1.2, Ba<=0, Mg<=1.5, Na<=0.1, Si<=0.8) [RHS<=0.8]` | #13187, #13190, #13307, #13401, #13406 | sbilanciata × 5 |
| RHS=K, soglia 0.8 | #13533 `K <- (Al<=0.4, Ca<=1, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #13204, #13209, #13217, #13303, #13382 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #13220 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #13208, #13347, #13384, #13421, #13460, #13461 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13536 `K <- (Al<=0.4, Ca<=1, Mg<=1.5, Na<=0.5) [RHS<=0.8]` | #13213, #13314, #13372, #13379 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13301 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.5, Si<=1.5) [RHS<=0.8]` | #13214, #13373 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13218 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Na<=1.1, Type<=4) [RHS<=0.8]` | #13378, #13380 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13223 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #13240, #13472 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13224 `K <- (Al<=0.8, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #13241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13526 `K <- (Ca<=1, ID<=14, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #13227, #13345 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13528 `K <- (Ca<=1, ID<=14, Mg<=0.2, Si<=1) [RHS<=0.8]` | #13228, #13346 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13476 `K <- (Al<=0.2, Ca<=1, Si<=1.1, Type<=4) [RHS<=0.8]` | #13235, #13468, #13507 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13238 `K <- (Ba<=0, Na<=0.1, Si<=1.5, Type<=0) [RHS<=0.8]` | #13407 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13250 `K <- (Ba<=0, ID<=13, Mg<=1.3, Na<=1, Si<=1.4) [RHS<=0.8]` | #13246, #13428 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13264 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13266 `K <- (Al<=0.2, Ca<=1, ID<=10, Na<=1.5) [RHS<=0.8]` | #13430 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13267 `K <- (Al<=0.2, Ca<=1, ID<=15, Na<=1.1) [RHS<=0.8]` | #13431 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13268 `K <- (Al<=0.1, Ca<=1, ID<=15, Na<=1.4) [RHS<=0.8]` | #13281, #13432 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13275 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=1) [RHS<=0.8]` | #13274, #13302, #13312 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13277 `K <- (Ba<=1, Mg<=0.1, Na<=1.1, Si<=0) [RHS<=0.8]` | #13474, #13479 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13282 `K <- (Al<=0.2, Ca<=1, ID<=15, Si<=1.1) [RHS<=0.8]` | #13449 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13442 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #13283, #13543 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13539 `K <- (Ca<=1, Si<=0.3, Type<=4) [RHS<=0.8]` | #13288, #13477, #13538 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13561 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13318, #13568 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13321 `K <- (Al<=0.8, Ba<=0, Mg<=0.3, Na<=0.8, Si<=1.3) [RHS<=0.8]` | #13325, #13354, #13385 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13366 `K <- (Al<=1.1, Ba<=0, Ca<=3, Mg<=0.3, Na<=0.6) [RHS<=0.8]` | #13322, #13360, #13381 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #13326 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.6) [RHS<=0.8]` | #13362 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13328 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Si<=0.3) [RHS<=0.8]` | #13508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13535 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Na<=1.2) [RHS<=0.8]` | #13375, #13389, #13513, #13569 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13394 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #13391, #13515, #13534, #13565 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13558 `K <- (Ba<=0, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=0.8]` | #13405 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13441 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #13542 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13444 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #13523, #13544 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13445 `K <- (Al<=0, Ca<=1, ID<=13) [RHS<=0.8]` | #13541 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13571 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #13519 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13817 `K <- (Ba<=0, ID<=4, Si<=0.7, Type<=0) [RHS<=0.7]` | #13585, #13806, #13967, #14003, #14076, #14198, #14280, #14318 | condizione ridondante × 6; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13636 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #13586, #13592, #14004, #14218 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13742 `K <- (Ba<=0, Ca<=1, Fe<=0, ID<=4) [RHS<=0.7]` | #13587, #13588, #13594, #13637, #13681, #13682, #13684, #13685, #13740, #13968, #14005, #14086, #14089, #14119, #14221, #14279, #14281 | condizione ridondante × 16; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13744 `K <- (Ba<=0, Ca<=3, Fe<=0, ID<=2) [RHS<=0.7]` | #13589, #13683, #13748, #14075, #14090, #14120 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13590 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=15, Si<=1.1) [RHS<=0.7]` | #14197 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13593 `K <- (Al<=1.1, Ca<=1, Fe<=0, ID<=15, Si<=0.3) [RHS<=0.7]` | #13591, #13779 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13739 `K <- (Al<=1, Ba<=0, Fe<=0, ID<=6, Mg<=1.3) [RHS<=0.7]` | #13595, #14199 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13597 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=10, Si<=1.4) [RHS<=0.7]` | #13599, #13990, #14200, #14201 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13600 `K <- (Al<=0.1, Ca<=1, Fe<=0, ID<=12, Si<=1.5) [RHS<=0.7]` | #13598, #14202 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13722 `K <- (Ca<=2, ID<=13, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #13606, #13804, #13891, #14127, #14129, #14132 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13607 `K <- (Al<=0.5, ID<=13, Mg<=0.9, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #13701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13702 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #13608, #14130, #14133 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13721 `K <- (Ca<=2, ID<=15, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #13609, #13610, #13700, #13703, #13803, #13849, #13892, #14128, #14131 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #14283 `K <- (Al<=0.2, Ba<=2, Ca<=1, Si<=0.5) [RHS<=0.7]` | #13611, #13725, #13731, #13875, #14059, #14269 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13856 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #13612, #13667, #13737, #13835, #13839, #13879, #13886, #13937, #13943, #13947, #13989, #13994, #14041, #14243, #14270, #14286 | condizione ridondante × 12; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #13868 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #13613, #13616, #13618, #13728, #13729, #13749, #13752, #13753, #13770, #13939, #13972, #14112, #14157, #14168, #14208, #14209, #14210, #14240, #14245 | condizione ridondante × 19 |
| RHS=K, soglia 0.7 | #14103 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #13614, #13617, #13726, #13730, #13771, #13963 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #13772 `K <- (Al<=0.2, Ca<=1, Na<=1.2, Si<=1.1, Type<=4) [RHS<=0.7]` | #13615, #13727 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14140 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #13619, #13910, #13933, #14022, #14136, #14167, #14176, #14276 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=K, soglia 0.7 | #13620 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=1.4) [RHS<=0.7]` | #13676, #13782, #13980, #14025, #14098, #14153, #14298 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13621 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #13629, #13789, #13790, #13889, #14256 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13622 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #13631, #13900, #13949, #14007, #14077 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #14050 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.8) [RHS<=0.7]` | #13623, #13634, #13641, #13650, #13651, #13654, #13656, #13678, #13755, #13763, #13781, #13785, #13851, #13854, #13897, #13902, #13903, #13923, #13945, #13951, #13975, #14026, #14110, #14124, #14126, #14151, #14186, #14230, #14249, #14255, #14258, #14299, #14303 | condizione ridondante × 25; sbilanciata × 8 |
| RHS=K, soglia 0.7 | #13664 `K <- (Ba<=0, ID<=15, Si<=0.1) [RHS<=0.7]` | #13624, #13745, #14232 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13625 `K <- (Al<=1, Ba<=0, ID<=13, Mg<=0.2, Si<=1.5) [RHS<=0.7]` | #13767 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13830 `K <- (Al<=0.3, Ca<=1, ID<=15, Si<=0.3) [RHS<=0.7]` | #13626 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13765 `K <- (Al<=1.1, Ca<=1, ID<=15, Mg<=0.2, Si<=0.9) [RHS<=0.7]` | #13627, #13848 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13677 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.7) [RHS<=0.7]` | #13628, #13694, #13696, #13895, #13978, #13995, #14080, #14192 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #13800 `K <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.8, Si<=0.3) [RHS<=0.7]` | #13630, #13799, #13801, #13893, #13984, #13985, #13986 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13632 `K <- (Al<=1, Ba<=0, ID<=15, Mg<=0.2, Si<=1) [RHS<=0.7]` | #13982, #13983 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13827 `K <- (Al<=0.3, Ca<=1, ID<=13, Si<=0.4) [RHS<=0.7]` | #13633, #14260 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14239 `K <- (Al<=1.1, Ba<=0, Mg<=0.2, Si<=0.8, Type<=0) [RHS<=0.7]` | #13647 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14231 `K <- (Al<=0.4, Ba<=0, ID<=7, Si<=0.2) [RHS<=0.7]` | #13648 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14325 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #13649, #13680, #13712, #13788, #13816, #13953, #13979, #14027, #14049, #14123, #14187, #14317 | condizione ridondante × 12 |
| RHS=K, soglia 0.7 | #13652 `K <- (Al<=0.2, Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #13653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14016 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13657, #13956, #13957, #14174, #14203 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #14017 `K <- (Ca<=1, Mg<=0.5, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13658, #13837, #13909, #13958, #13959, #14036, #14117, #14159, #14163, #14164, #14183, #14205 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13969 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #13659, #14044, #14045, #14247 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #14020 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #13660, #13954, #14053, #14156, #14212, #14248, #14292, #14293 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #13689 `K <- (Ba<=0, Si<=0, Type<=0) [RHS<=0.7]` | #13661, #13662, #13775, #13836, #13842, #13881, #13884, #13914, #13935, #13936, #13988, #13993, #14012, #14013, #14066, #14096, #14138, #14271, #14273, #14278, #14290, #14291, #14314 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.7 | #13663 `K <- (Ba<=0, ID<=1, Si<=1.4) [RHS<=0.7]` | #13670, #13746, #13754, #13831, #13872, #14234, #14257, #14326 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13870 `K <- (Al<=0.7, Ba<=0, Fe<=0, Mg<=0.6, Si<=0.3) [RHS<=0.7]` | #13665, #14011, #14144, #14265, #14266 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13666 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #14038, #14039, #14241 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #14040 `K <- (Ba<=0, Mg<=1.3, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.7]` | #13668, #14237, #14268 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #14037 `K <- (Ba<=0, Mg<=1.5, Na<=1.1, Si<=0.2, Type<=0) [RHS<=0.7]` | #13669, #14238 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13820 `K <- (Al<=0.4, Ca<=1, ID<=6, Si<=1.5) [RHS<=0.7]` | #13671, #13674, #13675, #13974, #14259, #14297 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13672 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.7]` | #13976 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13673 `K <- (Al<=1, Ba<=0, ID<=8, Mg<=0) [RHS<=0.7]` | #13822, #14262 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13679 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.3) [RHS<=0.7]` | #14148, #14193, #14304 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13743 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=3) [RHS<=0.7]` | #13687, #13747, #13783, #14217 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13691 `K <- (Al<=0.5, Ca<=1, ID<=13, Na<=1.5, Si<=0.4) [RHS<=0.7]` | #13981 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13692 `K <- (Al<=1, Ca<=1, ID<=6, Na<=0.8, Si<=1.5) [RHS<=0.7]` | #13898 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13693 `K <- (Al<=0.2, Ca<=1, ID<=10, Na<=1.2, Si<=1.5) [RHS<=0.7]` | #14081, #14082, #14084, #14145 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13695 `K <- (Al<=0.1, Ca<=1, ID<=15, Na<=1.2, Si<=1.5) [RHS<=0.7]` | #14146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14095 `K <- (Al<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #13706, #13708, #13711, #14094, #14109 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14073 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13707 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13718 `K <- (Ca<=1, ID<=6, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #13715, #13921, #14302 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13716 `K <- (Ca<=1, ID<=13, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13762, #13797, #13896, #14006 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #13719 `K <- (Ca<=1, ID<=15, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #13766 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13720 `K <- (Ca<=1, ID<=15, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #13798, #13894 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14071 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #13724, #14000 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13732 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #14166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13841 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #13733, #14069, #14113, #14158, #14169 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14028 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #13735, #14063, #14064 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14315 `K <- (Al<=0.1, Mg<=1.5, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #13736, #13863 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13751 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=0.7]` | #14242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14277 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #13768, #13773, #13774, #13912, #14042, #14295 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #14015 `K <- (Ca<=1, Mg<=1.3, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #13769, #13905, #13907, #13932, #13960, #14019, #14023, #14118, #14155, #14165, #14177, #14275 | condizione ridondante × 7; sbilanciata × 5 |
| RHS=K, soglia 0.7 | #13777 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #13911 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13786 `K <- (Ba<=0, ID<=6, Mg<=1.3, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13887, #13901, #13950 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #13792 `K <- (Ba<=0, ID<=7, Mg<=1.3, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #13787, #14229 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13793 `K <- (Ba<=0, ID<=5, Mg<=1.3, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #13795 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13888 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #13794, #14078 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14321 `K <- (Ba<=0, ID<=15, Na<=1, Si<=0.2) [RHS<=0.7]` | #13802 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13805 `K <- (Ba<=1, ID<=15, Mg<=0.7, Na<=0.1, Si<=0.4) [RHS<=0.7]` | #13890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13807 `K <- (Ba<=1, ID<=5, Mg<=1.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #13809, #14134 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13813 `K <- (Al<=0.1, ID<=15, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #14233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13815 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #14074, #14085, #14088, #14122, #14125 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13866 `K <- (Ba<=0, Na<=0.8, Si<=0) [RHS<=0.7]` | #13818, #13883, #13913, #13934, #13938, #13964, #13966, #14034, #14142, #14316 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.7 | #13826 `K <- (Al<=0.2, Ca<=1, ID<=15, Si<=0.5) [RHS<=0.7]` | #13823, #14261 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13832 `K <- (Ca<=0, Si<=0.1) [RHS<=0.7]` | #13834, #13944, #13992, #14014, #14043, #14216, #14223 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #13833 `K <- (Al<=0.2, Ba<=1, Ca<=1, Fe<=0, Na<=1.5, Si<=1.1) [RHS<=0.7]` | #14328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14285 `K <- (Al<=0.4, Ba<=0, Ca<=2, Si<=0.2) [RHS<=0.7]` | #13838, #13858, #13862, #13878, #13916, #14115 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13840 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #14289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14185 `K <- (Al<=0.9, Ba<=0, ID<=6, Mg<=1.3, Na<=1.1) [RHS<=0.7]` | #13855, #13973, #14079, #14149, #14188, #14189 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #14141 `K <- (Ba<=0, Mg<=0.5, Na<=1, Si<=0.2) [RHS<=0.7]` | #13857, #13859, #13906, #13908, #14137, #14160, #14206 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #14107 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #13860, #13918 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13869 `K <- (Al<=0, Ca<=1, Mg<=1.5) [RHS<=0.7]` | #13874, #14104, #14282, #14287, #14296 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13970 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Type<=0) [RHS<=0.7]` | #13876, #13997, #14046, #14226, #14272 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13877 `K <- (Al<=0.3, Ca<=1, Si<=0.3, Type<=4) [RHS<=0.7]` | #14114, #14236, #14284 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13880 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #13882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13885 `K <- (Al<=0.1, Ca<=1, Si<=1.5, Type<=0) [RHS<=0.7]` | #13996, #14001 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14179 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.8, Si<=1.3) [RHS<=0.7]` | #13904, #14170, #14211, #14213 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13924 `K <- (Al<=0.1, Ba<=1, Ca<=1, Fe<=0, Si<=1.3) [RHS<=0.7]` | #13927, #14008 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13925 `K <- (Al<=0.2, Ba<=1, Ca<=1, Fe<=0, Si<=0.7) [RHS<=0.7]` | #13930, #14009 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13926 `K <- (Al<=0.2, Ba<=0, Ca<=1, Fe<=0, Si<=1) [RHS<=0.7]` | #14010, #14263, #14264 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13987 `K <- (Al<=1.1, Ca<=1, Fe<=0, Mg<=1.5, Si<=0.3) [RHS<=0.7]` | #13928, #13929 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13948 `K <- (Ba<=0, Ca<=3, Si<=0.1, Type<=0) [RHS<=0.7]` | #13952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14135 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #13955, #14035, #14162, #14172, #14173, #14204, #14207 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #14180 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1.3) [RHS<=0.7]` | #13961, #14102, #14182, #14214 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13971 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #14246 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13977 `K <- (Al<=1, Ba<=0, ID<=15, Mg<=0.2, Type<=0) [RHS<=0.7]` | #14052 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14029 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #14054, #14055, #14288 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14060 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #14178 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14312 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #14070 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14072 `K <- (Al<=0.1, Ca<=5, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #14097 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14319 `K <- (Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #14087, #14121 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14092 `K <- (Al<=0.5, Ca<=1, Fe<=0, Mg<=0.2, Na<=1.2, Si<=1.5) [RHS<=0.7]` | #14093 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14294 `K <- (Ca<=2, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #14099, #14101 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14139 `K <- (Ba<=0, Mg<=0.6, Na<=1, Si<=0.1) [RHS<=0.7]` | #14143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14161 `K <- (Al<=1, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1) [RHS<=0.7]` | #14171, #14181, #14215, #14244 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14194 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=1.5, Na<=0.4) [RHS<=0.7]` | #14250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14196 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=1.3, Na<=0.4) [RHS<=0.7]` | #14254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14698 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14329 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15332 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14330, #14900, #14955, #14956, #14961, #15193 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14331 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #14858, #15383 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14332 `K <- (Al<=0.2, ID<=3, Na<=0.4) [RHS<=0.6]` | #14574, #14872 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14334 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #14475, #15369 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14336 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #14381, #14387, #14491, #14493, #14504, #14520, #14530, #14537, #14544, #14547, #14555, #14562, #14563, #14567, #14572, #14612, #14627, #14782, #14793, #14797, #14807, #14853, #14855, #14887, #14902, #14905, #14907, #14914, #15051, #15052, #15066, #15077, #15080, #15096, #15099, #15141, #15143, #15147, #15149, #15151, #15154, #15223, #15235, #15239, #15240, #15241, #15265, #15266, #15283, #15284, #15285, #15286, #15289, #15329, #15336, #15337, #15345, #15346, #15350, #15351, #15362 | condizione ridondante × 51; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=K, soglia 0.6 | #14337 `K <- (Al<=0, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14345, #14374, #14438, #14450, #14451, #14617, #14620, #14692, #14741, #14742, #14800, #14803, #14916, #14924, #14932, #15034, #15078, #15079, #15093, #15188, #15201, #15208, #15256, #15299, #15323, #15342, #15355 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15100 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14340, #14500, #14626, #14729, #14787, #15155, #15202 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14342 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #15347 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14419 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #14346, #14716, #14717, #14719, #15056, #15086, #15133, #15137 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15087 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Si<=1.5, Type<=0) [RHS<=0.6]` | #14347, #14515, #14558, #14715, #15134, #15135, #15182 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14685 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14349, #14351, #14368, #14656, #14844, #14854, #14867, #15174 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #14878 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14350, #14650, #14868, #15371 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14885 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14353, #15377 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14355 `K <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14433 `K <- (Ca<=1, ID<=6, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #14356, #14434, #14593, #14639, #14642, #14645, #14669, #14676, #14680, #14705, #14876, #14877, #14997, #15110, #15120, #15170, #15292, #15370 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=K, soglia 0.6 | #14357 `K <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14480, #14646 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14358 `K <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14366, #14414, #14481, #14599, #14647, #15002 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14359 `K <- (Al<=0.7, ID<=13, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #14836, #14869, #15003 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14687 `K <- (Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14361 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14362 `K <- (Al<=0.8, ID<=15, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14831, #15000 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14363 `K <- (Al<=0.5, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14482, #14653, #15004 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14681 `K <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14364, #14483, #14654, #14770, #14829, #15005 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14677 `K <- (Ca<=2, ID<=15, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14370, #14673, #14840, #14843, #15172 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14772 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #14371, #14417, #14560, #15053, #15102, #15145, #15146, #15257 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14773 `K <- (Al<=0.1, Ba<=0, Mg<=0.2) [RHS<=0.6]` | #14372, #14418 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15255 `K <- (Al<=0.2, Ca<=1, Mg<=1.5, Na<=0.3) [RHS<=0.6]` | #14373, #14454, #14458, #14624, #14695, #14777, #15033 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14897 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #14376, #14945, #15261 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15043 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #14377, #14465, #14898 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14378 `K <- (Al<=0.2, Ba<=0, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #14702, #15065, #15163 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14385 `K <- (Ba<=0, ID<=2, Mg<=0.3, Si<=1.4) [RHS<=0.6]` | #14379, #14389, #14392, #14463, #14521, #15224 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14380 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14402, #14827 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14382 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #14826, #15175, #15180, #15287 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14383 `K <- (Ba<=0, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #15250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15129 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #14384, #14403, #14425, #14448, #14464, #14478, #14523, #14581, #14594, #15107, #15177, #15244, #15272 | condizione ridondante × 13 |
| RHS=K, soglia 0.6 | #14386 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=0.3) [RHS<=0.6]` | #14883, #15374 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14390 `K <- (Al<=0.8, Ba<=0, ID<=15, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #14817, #14819 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14391 `K <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14768, #14841, #15007 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #15009 `K <- (Al<=1, Ba<=0, ID<=8, Mg<=0.2, Na<=0.8) [RHS<=0.6]` | #14394, #14404, #15010, #15012 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14396 `K <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.2, Si<=1) [RHS<=0.6]` | #14759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14582 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | #14397, #15017 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14589 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.4) [RHS<=0.6]` | #14398, #14761, #14762, #14765, #15018, #15227, #15228, #15275, #15293 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14399 `K <- (Al<=0.7, Ba<=0, ID<=6, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #14825 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14822 `K <- (Ba<=0, ID<=5, Mg<=0.4, Na<=1.1, Si<=0.9) [RHS<=0.6]` | #14400, #14823, #15116, #15119, #15169 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15247 `K <- (Ca<=1, ID<=6, Mg<=0.4, Si<=0.5) [RHS<=0.6]` | #14401, #14814 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14848 `K <- (Al<=1, Ca<=1, ID<=9, Mg<=0.1, Na<=1.5, Type<=0) [RHS<=0.6]` | #14405, #14597, #15045 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14586 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #14406, #14596, #14598, #14847, #15044, #15046, #15225, #15295 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #14407 `K <- (Al<=1, Ba<=0, ID<=12, Mg<=0.2, Na<=0.9, Si<=1.5) [RHS<=0.6]` | #14409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14408 `K <- (Al<=1, Ba<=0, ID<=13, Mg<=0.2, Na<=0.6, Si<=1.5) [RHS<=0.6]` | #14410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14641 `K <- (Al<=0.5, Ca<=1, ID<=5, Na<=1.5, Si<=0.4) [RHS<=0.6]` | #14412 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14591 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.6) [RHS<=0.6]` | #14415, #14468, #14771, #14835, #15126 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14416 `K <- (Al<=1, Ba<=0, ID<=15, Mg<=0.1, Na<=1.2, Si<=1.5) [RHS<=0.6]` | #14600 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14420 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #14721, #14722, #14723, #14942, #15036, #15057, #15091, #15260 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14637 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.3) [RHS<=0.6]` | #14422, #14460, #14667, #14842, #14889, #15206, #15248, #15366, #15386 | sbilanciata × 4; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #15365 `K <- (Ba<=0, ID<=4, Na<=0.8, Si<=1.4) [RHS<=0.6]` | #14426, #14429, #14446, #14638, #14675, #14820, #15008, #15105, #15109, #15167, #15291 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14522 `K <- (Ba<=0, Ca<=1, ID<=4, Mg<=0.3) [RHS<=0.6]` | #14427, #14766, #14821, #15106, #15229, #15232, #15245 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14430 `K <- (Ca<=1, ID<=3, Mg<=1.5, Na<=0.8) [RHS<=0.6]` | #14467, #14590, #14671 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14436 `K <- (Ca<=2, ID<=3, Mg<=1.5, Na<=0.4) [RHS<=0.6]` | #14682 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14585 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #14437, #14587, #14851, #14918, #15011, #15023, #15117, #15267 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14486 `K <- (Al<=0.1, Si<=0, Type<=3) [RHS<=0.6]` | #14439, #14440, #14487, #14488, #14492, #14494, #14518, #14543, #14566, #14568, #14573, #14621, #14709, #14725, #14732, #14791, #14795, #14806, #14852, #14892, #14913, #14926, #15059, #15063, #15064, #15067, #15068, #15069, #15070, #15092, #15140, #15142, #15144, #15148, #15150, #15153, #15179, #15233, #15234, #15236, #15237, #15238, #15264, #15281, #15288, #15290, #15330 | condizione ridondante × 41; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.6 | #15084 `K <- (Al<=1.1, Ba<=0, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #14441, #14514, #14541, #15221 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15081 `K <- (Al<=0.4, Ba<=0, ID<=5, Si<=0.2) [RHS<=0.6]` | #14447 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14452 `K <- (Al<=0, Ba<=1, Ca<=1, Na<=1.4, Type<=0) [RHS<=0.6]` | #14455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14457 `K <- (Al<=0.1, Ba<=0, Ca<=2, Na<=0.3, Type<=4) [RHS<=0.6]` | #14453, #14697 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14629 `K <- (Al<=0.2, Ca<=1, Na<=0.2, Si<=1) [RHS<=0.6]` | #14456, #14696 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14740 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #14469, #14472, #14812, #15024, #15130, #15268, #15274 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14473 `K <- (Al<=1.1, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #14824, #15020, #15025, #15368 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14474 `K <- (Al<=0.2, Ba<=0, ID<=15, Na<=0.1) [RHS<=0.6]` | #15122 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14476 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #14577, #14608, #14649, #14864, #14879 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14477 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #14706, #14846 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14479 `K <- (Al<=1.4, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.6]` | #14575, #14595, #14704, #15372 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14912 `K <- (Ca<=0, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14489, #14557, #15048, #15058 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14495 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #14891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14496 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #14505, #14517, #15038, #15039, #15101, #15212, #15213, #15310 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14497 `K <- (Ca<=1, Mg<=0.2, Na<=0.5, Si<=0.9) [RHS<=0.6]` | #14895 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14498 `K <- (Ca<=1, Mg<=0, Na<=1.1, Si<=0.5) [RHS<=0.6]` | #14808, #14809, #14896, #14944, #14951, #14983, #14985, #15307, #15308, #15309 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #14502 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14549, #14751, #15220 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14503 `K <- (Ca<=2, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #14906, #15338 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14903 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #14506, #14964, #14975, #15312 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14804 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #14508, #14927, #14928, #15094, #15296, #15297 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15210 `K <- (Ca<=1, Mg<=0.1, Na<=1.1, Si<=0.9, Type<=0) [RHS<=0.6]` | #14509, #14539 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14510 `K <- (Al<=1.1, Ca<=1, Mg<=0.2, Si<=0.7, Type<=0) [RHS<=0.6]` | #14513, #15211 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15301 `K <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=1.5, Si<=1) [RHS<=0.6]` | #14511, #14605 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14606 `K <- (Al<=0.5, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #14512, #14933, #14935, #15090, #15300, #15302 | sbilanciata × 6 |
| RHS=K, soglia 0.6 | #14810 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #14516, #14604, #14929, #15303, #15305, #15306 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14532 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #14711, #15082 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14789 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #14535, #14564, #14785, #15061, #15062, #15071 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14540 `K <- (Ba<=0, Mg<=0.2, Na<=1.1, Si<=0.7, Type<=0) [RHS<=0.6]` | #14538, #15083, #15181 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15282 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #14542, #15060 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14788 `K <- (Ba<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #14545, #14786, #14890, #15158, #15216, #15219 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14546 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #14570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14966 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #14548, #14754, #15198, #15318 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14893 `K <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.8) [RHS<=0.6]` | #14550, #14943, #14947, #14950, #14984, #14986, #15189 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #15152 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #14551, #14663, #15217 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14728 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #14552, #14794 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14733 `K <- (Al<=0.7, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #14553, #14571, #14792, #15073 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15215 `K <- (Ca<=2, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #14556, #14746, #14749, #15222 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14899 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14569, #14954, #14957, #14960 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14769 `K <- (Al<=1, Ca<=1, ID<=13, Mg<=0.1, Si<=1.5) [RHS<=0.6]` | #14579 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14583 `K <- (Al<=0, Ba<=0, ID<=15, Mg<=1.3) [RHS<=0.6]` | #14849, #14917, #15095, #15113, #15226, #15269 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14584 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4) [RHS<=0.6]` | #15276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14588 `K <- (Al<=0.3, Ba<=0, ID<=13, Mg<=0.2) [RHS<=0.6]` | #15029, #15278 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14602 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #15160, #15161, #15378, #15385 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14603 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.8) [RHS<=0.6]` | #14813 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14607 `K <- (Al<=0.9, Ba<=0, Ca<=1, Mg<=0, Si<=1) [RHS<=0.6]` | #14948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14609 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #14703, #14707 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14622 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14660 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15357 `K <- (Al<=0.5, Mg<=1.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #14628, #14665, #14970, #15320, #15340, #15359 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14630 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #14730, #15349 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14632 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #14968, #15204, #15322 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15339 `K <- (Al<=0.2, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #14633, #14701, #15076 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14634 `K <- (Al<=0.2, Ca<=2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #15324, #15353 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14636 `K <- (Ba<=0, Fe<=0, ID<=5, Si<=0.2) [RHS<=0.6]` | #14684, #14881, #14888, #15363, #15367 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14670 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14640 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14643 `K <- (Al<=0.2, Ca<=1, ID<=15, Na<=0.3, Si<=1.5) [RHS<=0.6]` | #15125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14875 `K <- (Al<=0.5, ID<=15, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14644 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15364 `K <- (Ba<=0, ID<=15, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14651 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14724 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #14657 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15341 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #14659, #15311 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15348 `K <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14662 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14666 `K <- (Ca<=1, ID<=5, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #14764, #14995, #15246 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14679 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #15001, #15171 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14683 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #14880, #15375 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14688 `K <- (Ca<=2, ID<=15, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14874, #15006, #15176 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15014 `K <- (Al<=0.7, Ba<=0, ID<=6, Mg<=1.3, Na<=0.3) [RHS<=0.6]` | #14689, #15121 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14699 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14958 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14700 `K <- (Al<=0.4, Ba<=0, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14780, #14783, #14959, #15192 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14714 `K <- (Al<=1, Ba<=0, Mg<=0.1, Na<=0.8, Type<=0) [RHS<=0.6]` | #15136, #15190 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15259 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=1.2) [RHS<=0.6]` | #14720, #14949 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14971 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=0.8, Si<=1.3) [RHS<=0.6]` | #14735, #14737, #14738, #14939, #14972, #14974, #15040, #15184, #15185, #15187 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #14946 `K <- (Al<=1, Ba<=0, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #14736, #15186 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14739 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #14850, #15280 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15325 `K <- (Al<=0.5, Ca<=1, Mg<=0.1, Na<=1.2, Si<=1.5) [RHS<=0.6]` | #14743, #14755, #15326 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15203 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14744, #15074 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15157 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #14745, #14747, #14778, #15194, #15214, #15218 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #15321 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14748, #14752, #15195, #15196 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #15072 `K <- (Al<=0.8, Ba<=0, Na<=0.3, Si<=0.2, Type<=3) [RHS<=0.6]` | #14750, #15075 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14753 `K <- (Al<=0.3, Ca<=3, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.6]` | #15197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15249 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #14757, #14763, #14991 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14758 `K <- (Al<=1.1, Ca<=1, ID<=15, Mg<=0.1, Si<=0.9) [RHS<=0.6]` | #14767, #14993 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14760 `K <- (Al<=1.1, Ca<=1, ID<=15, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #14992, #14994 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14779 `K <- (Al<=0.8, Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #14781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14805 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14923, #14930, #15298 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14811 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.6]` | #14941, #15089 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14838 `K <- (Ba<=1, ID<=13, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #15173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14871 `K <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14904 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14965, #15317 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14908 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14969, #15313 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14909 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #15352 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14925 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #15085 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14934 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.5, Si<=1) [RHS<=0.6]` | #14973, #15088 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14936 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.6, Si<=1.1) [RHS<=0.6]` | #14937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14938 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.5, Si<=1.5) [RHS<=0.6]` | #14953, #15037 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14940 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Na<=0.8, Si<=1.5) [RHS<=0.6]` | #15304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14962 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #15314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14963 `K <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #14967, #15315, #15319 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #15013 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=1.3, Na<=0.4) [RHS<=0.6]` | #15015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15016 `K <- (Al<=0.7, Ba<=0, ID<=6, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #15294 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15028 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=1.3, Na<=0.8) [RHS<=0.6]` | #15019, #15178 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15022 `K <- (Al<=0.3, Ba<=0, ID<=15, Mg<=0.2, Na<=1.2) [RHS<=0.6]` | #15047 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15381 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #15030, #15108 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15162 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #15166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15209 `K <- (Ca<=1, Mg<=0.2, Na<=0.9, Si<=0.9, Type<=0) [RHS<=0.6]` | #15183 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15388 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #15391, #15392, #15414, #15415, #15420, #15435, #15441, #15443, #15453, #15488, #15489, #15495, #15497, #15499, #15503, #15520, #15526, #15530, #15537, #15538, #15595, #15621, #15647, #15648, #15658 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15389 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #15455, #15491, #15510, #15638, #15657 | condizione ridondante × 5 |
| RHS=K, soglia 0.5 | #15390 `K <- (Al<=0.1, ID<=1, Na<=0.4) [RHS<=0.5]` | #15506, #15569 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15457 `K <- (Al<=0.4, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.5]` | #15394, #15428, #15429, #15522, #15545, #15591, #15599, #15615, #15624, #15654 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #15637 `K <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.1) [RHS<=0.5]` | #15396, #15434, #15612, #15656 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15622 `K <- (Ba<=0, ID<=15, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #15397, #15532, #15539, #15619, #15630, #15649 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15398 `K <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #15533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15403 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=0.5]` | #15425, #15467, #15471, #15553, #15554, #15578 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.5 | #15404 `K <- (Al<=0.3, Ba<=0, Mg<=0, Na<=0.1) [RHS<=0.5]` | #15462, #15465, #15570, #15606, #15632 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.5 | #15412 `K <- (Al<=0, Ba<=0, Mg<=0, Type<=0) [RHS<=0.5]` | #15436, #15440, #15451, #15473, #15527, #15593, #15594, #15596 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15486 `K <- (Al<=0.1, Ba<=0, ID<=13, Mg<=0) [RHS<=0.5]` | #15422, #15431, #15560, #15581 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15433 `K <- (Al<=1.1, Ba<=0, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #15611 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15454 `K <- (Al<=0.2, Ba<=0, ID<=8, Na<=0.1) [RHS<=0.5]` | #15528, #15600 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #15463 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #15603, #15635 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15516 `K <- (Ca<=2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.5]` | #15540, #15549, #15556, #15579, #15617, #15623, #15651 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #15547 `K <- (Ca<=2, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #15531, #15618, #15625, #15629, #15653 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #15675 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.4]` | #15805, #15809, #15810, #15811, #15824 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #15875 `K <- (Al<=0.1, ID<=1, Na<=0.4, Si<=0.7) [RHS<=0.4]` | #15721, #15797, #15803, #15872 | condizione ridondante × 4 |
| RHS=K, soglia 0.3 | #15891 `K <- (Al<=0.8, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #16022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #15893 `K <- (Al<=0.1, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.3]` | #15895, #15929, #15976, #15977, #16029 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #15899 `K <- (Al<=0.1, ID<=15, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15928, #16026 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #15983 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15900, #15917, #16009, #16016, #16031, #16032 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #15905 `K <- (Al<=0, Ba<=0, ID<=15, Mg<=0, Type<=0) [RHS<=0.3]` | #15924, #16038 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #15918 `K <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15958, #16007, #16020 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 11 | #16481 `Ca <- (RI<=1.5) [RHS<=11]` | #16479, #16482, #16483, #16484 | sbilanciata × 4 |
| RHS=Ca, soglia 10 | #16486 `Ca <- (Al<=0.7) [RHS<=10]` | #16489, #16490 | sbilanciata × 2 |
| RHS=Ca, soglia 10 | #16487 `Ca <- (Si<=1.5) [RHS<=10]` | #16488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #16500 `Ca <- (Type<=2) [RHS<=9]` | #16493, #16494, #16503, #16507 | condizione ridondante × 4 |
| RHS=Ca, soglia 9 | #16497 `Ca <- (Mg<=1.5, Si<=1.5) [RHS<=9]` | #16496, #16499 | sbilanciata × 2 |
| RHS=Ca, soglia 9 | #16498 `Ca <- (Ba<=0, Na<=1.5) [RHS<=9]` | #16505 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #16502 `Ca <- (Na<=1.5, Si<=1.5) [RHS<=9]` | #16504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #16519 `Ca <- (Al<=1.5, Si<=1.5, Type<=4) [RHS<=8]` | #16510, #16514, #16524 | sbilanciata × 3 |
| RHS=Ca, soglia 8 | #16536 `Ca <- (K<=1.2, Si<=1.5) [RHS<=8]` | #16512, #16513, #16515, #16528, #16535 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 8 | #16533 `Ca <- (Al<=0.7, Na<=1.5) [RHS<=8]` | #16516, #16520, #16532 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #16517 `Ca <- (K<=0, Mg<=1.5) [RHS<=8]` | #16522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #16526 `Ca <- (Si<=1.5, Type<=2) [RHS<=8]` | #16521, #16527, #16530, #16537, #16538 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #16539 `Ca <- (Al<=0.4, ID<=15, Na<=0.7) [RHS<=7]` | #16558, #16559 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #16582 `Ca <- (Na<=0.5, Si<=1.2) [RHS<=7]` | #16541, #16546, #16585, #16610, #16627 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16613 `Ca <- (K<=1.2, Mg<=1.5, Si<=1.5) [RHS<=7]` | #16542, #16544, #16548, #16573, #16574, #16577, #16584, #16586, #16602, #16608, #16614, #16628 | sbilanciata × 8; condizione ridondante × 4 |
| RHS=Ca, soglia 7 | #16592 `Ca <- (Al<=0.2, Mg<=1.5) [RHS<=7]` | #16545 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16611 `Ca <- (K<=1.2, Na<=1.5, Si<=1.5) [RHS<=7]` | #16549, #16561 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16550 `Ca <- (Ba<=1, K<=1.5, Si<=0.5) [RHS<=7]` | #16555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16557 `Ca <- (Al<=1.2, Ba<=0, Si<=1.1) [RHS<=7]` | #16551, #16554, #16600 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16588 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #16552, #16556, #16572, #16578, #16603, #16612 | condizione ridondante × 6 |
| RHS=Ca, soglia 7 | #16619 `Ca <- (Al<=0.2, ID<=15, K<=0.4) [RHS<=7]` | #16560 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16604 `Ca <- (ID<=5) [RHS<=7]` | #16563 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16587 `Ca <- (Si<=0.2, Type<=4) [RHS<=7]` | #16565 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16566 `Ca <- (Al<=0.4, Na<=0.4, Type<=0) [RHS<=7]` | #16569 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16621 `Ca <- (Al<=0.5, K<=0.2, Type<=0) [RHS<=7]` | #16571 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16575 `Ca <- (ID<=13, K<=0.3) [RHS<=7]` | #16576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16579 `Ca <- (K<=1.5, Na<=0) [RHS<=7]` | #16589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16593 `Ca <- (ID<=15, K<=0.4, Na<=0.7) [RHS<=7]` | #16594, #16597 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16596 `Ca <- (ID<=8, K<=0.4, Na<=1) [RHS<=7]` | #16598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16606 `Ca <- (Al<=0.4, K<=0.3, Na<=1.2) [RHS<=7]` | #16607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16625 `Ca <- (K<=1.2, Si<=0.2) [RHS<=7]` | #16609, #16617 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #16618 `Ca <- (Al<=0.5, ID<=15, K<=0.2) [RHS<=7]` | #16620 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16630 `Ca <- (Al<=0.1, Na<=1.5, Si<=1.5) [RHS<=6]` | #16683 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16696 `Ca <- (Na<=0.1, Si<=1.2) [RHS<=6]` | #16631 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16719 `Ca <- (Al<=0.9, Mg<=1.5, Si<=0.6) [RHS<=6]` | #16632, #16633, #16660, #16665, #16666, #16736, #16742, #16763, #16774 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16635 `Ca <- (Mg<=1.5, Na<=0.3) [RHS<=6]` | #16715, #16771, #16810 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16636 `Ca <- (Al<=1.1, K<=0, Si<=1.1) [RHS<=6]` | #16686, #16765 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16792 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #16637 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16643 `Ca <- (Al<=1.1, K<=0.3, Si<=0) [RHS<=6]` | #16638, #16670 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16639 `Ca <- (Al<=0.2, K<=0.5, Si<=1.1) [RHS<=6]` | #16671, #16684, #16766, #16793 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16640 `Ca <- (Al<=0.7, K<=0.1, Si<=1.1) [RHS<=6]` | #16757 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16642 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #16641, #16647, #16718 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16644 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #16646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16648 `Ca <- (Mg<=1.5, Si<=0.2, Type<=4) [RHS<=6]` | #16645, #16678, #16716, #16720, #16812 | sbilanciata × 5 |
| RHS=Ca, soglia 6 | #16650 `Ca <- (ID<=15, K<=0.4, Si<=1.5) [RHS<=6]` | #16709, #16711, #16712, #16786 | condizione ridondante × 4 |
| RHS=Ca, soglia 6 | #16727 `Ca <- (Mg<=1.5, Type<=2) [RHS<=6]` | #16651, #16653, #16654, #16695, #16721, #16722, #16726, #16732, #16734, #16744, #16762, #16764, #16780, #16782, #16788 | condizione ridondante × 15 |
| RHS=Ca, soglia 6 | #16652 `Ca <- (Al<=1.5, Ba<=1, Mg<=1.5, Si<=0.3) [RHS<=6]` | #16779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16772 `Ca <- (K<=0.5, Na<=0.8, Si<=1.5) [RHS<=6]` | #16656 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16659 `Ca <- (Al<=0.8, K<=1, Na<=1.2, Si<=1.1) [RHS<=6]` | #16657, #16661, #16663, #16723 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16777 `Ca <- (K<=0.5, Na<=1.2, Si<=0.9) [RHS<=6]` | #16658, #16664, #16773 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16770 `Ca <- (K<=1.3, Na<=0.5, Si<=1) [RHS<=6]` | #16662, #16714, #16737 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16775 `Ca <- (K<=0.2, Na<=1.5, Si<=1.5) [RHS<=6]` | #16667, #16750, #16789 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16673 `Ca <- (K<=0.5, Na<=1.5, Si<=1.5, Type<=0) [RHS<=6]` | #16748, #16749, #16794, #16796 | sbilanciata × 4 |
| RHS=Ca, soglia 6 | #16808 `Ca <- (Na<=1, Si<=0.5, Type<=2) [RHS<=6]` | #16674, #16754 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16735 `Ca <- (Al<=1.5, Ba<=0, Na<=1, Si<=0.8) [RHS<=6]` | #16675, #16740, #16781 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16676 `Ca <- (ID<=4, Na<=1.5) [RHS<=6]` | #16689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16677 `Ca <- (ID<=15, Na<=1, Si<=1.5, Type<=1) [RHS<=6]` | #16693, #16729, #16731 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16681 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #16679 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16692 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #16680, #16698, #16758 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16700 `Ca <- (Al<=0.3, ID<=14, Si<=1.5) [RHS<=6]` | #16682, #16725, #16783 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16687 `Ca <- (K<=0, Si<=1.5, Type<=0) [RHS<=6]` | #16797 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16761 `Ca <- (Mg<=1.5, Na<=0.6, Si<=1.2) [RHS<=6]` | #16694, #16776 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16697 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #16713, #16813 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16733 `Ca <- (Al<=0.2, Mg<=1.5, Type<=4) [RHS<=6]` | #16699 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16701 `Ca <- (Al<=0.1, ID<=15, Si<=1.5) [RHS<=6]` | #16791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16703 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #16706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16807 `Ca <- (ID<=15, Na<=1, Si<=0.5) [RHS<=6]` | #16704, #16707, #16803 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16802 `Ca <- (Al<=1, ID<=11, Na<=1.5, Si<=1.5) [RHS<=6]` | #16708 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16730 `Ca <- (ID<=15, K<=1.3, Na<=1, Si<=0.9) [RHS<=6]` | #16710 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16804 `Ca <- (ID<=11, Na<=1, Si<=1.5) [RHS<=6]` | #16728 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16738 `Ca <- (Al<=0.7, Ba<=0, Na<=1.2, Si<=1.5) [RHS<=6]` | #16739, #16741 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16811 `Ca <- (Na<=0.6, Si<=1, Type<=1) [RHS<=6]` | #16746, #16747 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16809 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #16751, #16752, #16753 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16778 `Ca <- (K<=0.3, Na<=1.5, Si<=0.9) [RHS<=6]` | #16767, #16800 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16769 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=1.1) [RHS<=6]` | #16768, #16798, #16799 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #16854 `Ca <- (ID<=4, Na<=0.3) [RHS<=5]` | #16814, #17113 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17059 `Ca <- (Na<=0, Si<=0.7) [RHS<=5]` | #16815, #16816, #17114, #17194 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #16953 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #16817, #16960 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16818 `Ca <- (Al<=1.5, ID<=1, Na<=0.7) [RHS<=5]` | #17116 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16952 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #16819 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16820 `Ca <- (Al<=0.5, ID<=9, Na<=0.2) [RHS<=5]` | #17119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16821 `Ca <- (Al<=0.1, ID<=15, Na<=0.6) [RHS<=5]` | #17091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17079 `Ca <- (Ba<=0, Na<=0.8, Si<=0.1) [RHS<=5]` | #16822, #17137 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17057 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #16824 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16841 `Ca <- (Mg<=1.5, Na<=0) [RHS<=5]` | #16825, #16863, #17072, #17147, #17184 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #16826 `Ca <- (Al<=0.8, Na<=0.8, Si<=0) [RHS<=5]` | #16933, #17020, #17081 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17004 `Ca <- (Al<=0.9, K<=0.3, Si<=0) [RHS<=5]` | #16827, #17065 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17110 `Ca <- (Al<=0, Mg<=1.5) [RHS<=5]` | #16828, #17148 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17058 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #16829, #17076 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16830 `Ca <- (Al<=0.7, Na<=0.9, Si<=0.1) [RHS<=5]` | #16831, #16832, #16853, #16917, #16932, #16943, #16992, #17019, #17041 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #16901 `Ca <- (Al<=1, Mg<=1.2, Type<=1) [RHS<=5]` | #16836, #16838, #16842, #16871, #16872, #16883, #16884, #16905, #16907, #16908, #16910, #16911, #16926, #16955, #16999, #17000, #17001, #17002, #17013, #17014, #17015, #17016, #17017, #17056, #17068, #17075, #17092, #17094, #17098, #17107, #17143, #17160, #17168, #17175, #17197, #17198, #17199 | condizione ridondante × 35; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16904 `Ca <- (Al<=0.5, Mg<=1.5, Type<=1) [RHS<=5]` | #16837, #17096, #17097, #17120, #17196 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17111 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.5) [RHS<=5]` | #16839, #16879, #16880, #16881, #16882, #17200 | condizione ridondante × 6 |
| RHS=Ca, soglia 5 | #16886 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.5) [RHS<=5]` | #16843, #16870, #16906, #16909, #16924, #17106, #17161, #17162, #17164, #17166, #17177 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16844 `Ca <- (Mg<=1.2, Si<=0.2, Type<=4) [RHS<=5]` | #17154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16897 `Ca <- (Mg<=1.5, Na<=0.3, Type<=2) [RHS<=5]` | #16845, #16898, #16997, #17125, #17159 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17178 `Ca <- (Ba<=0, ID<=12, Na<=0.4, Si<=0.8) [RHS<=5]` | #16849, #16850, #16851, #16852 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #17190 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #16856, #16874, #16877, #16974, #16976, #16977, #16981, #17128, #17131, #17132 | condizione ridondante × 10 |
| RHS=Ca, soglia 5 | #17195 `Ca <- (ID<=14, Na<=0.2, Si<=0.7) [RHS<=5]` | #16857, #17127 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16859 `Ca <- (Al<=0.5, K<=0.1, Na<=1.1, Type<=0) [RHS<=5]` | #16860 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16894 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #16861, #17047 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16965 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #16862, #16972 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16867 `Ca <- (Al<=0, Si<=1.5, Type<=0) [RHS<=5]` | #16864, #16964, #16996 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16866 `Ca <- (Al<=0.2, Si<=0, Type<=1) [RHS<=5]` | #16893, #16918, #16922, #17003, #17046 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16925 `Ca <- (Al<=0.9, K<=1, Mg<=1.5, Si<=0.6) [RHS<=5]` | #16869 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16873 `Ca <- (Al<=0.4, ID<=15, K<=0.5, Na<=1.5, Si<=1.5) [RHS<=5]` | #16978 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16875 `Ca <- (Al<=0.8, ID<=15, K<=1.3, Na<=0.4, Si<=0.6) [RHS<=5]` | #16975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17089 `Ca <- (Al<=0.6, ID<=15, Si<=0.2) [RHS<=5]` | #16876, #16982, #16983, #17010, #17187 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17012 `Ca <- (ID<=15, K<=0.3, Si<=1.5) [RHS<=5]` | #16878, #17100, #17172 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17050 `Ca <- (K<=0.3, Na<=1.1, Si<=1, Type<=0) [RHS<=5]` | #16888, #17051 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17049 `Ca <- (K<=0.3, Na<=1.5, Si<=0.5, Type<=0) [RHS<=5]` | #16890, #16892, #16967, #16970, #16971, #17052 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17048 `Ca <- (K<=0.4, Na<=1.5, Si<=0.3, Type<=0) [RHS<=5]` | #16891 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16928 `Ca <- (Al<=1, ID<=15, Mg<=1.5) [RHS<=5]` | #16895, #17009, #17124, #17126, #17170, #17181, #17182 | condizione ridondante × 7 |
| RHS=Ca, soglia 5 | #17084 `Ca <- (Al<=0.3, ID<=15, Si<=0.5) [RHS<=5]` | #16896, #17071, #17083, #17171, #17173 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17074 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #16899, #16946, #17156 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17121 `Ca <- (K<=1, Mg<=1.2, Type<=0) [RHS<=5]` | #16900, #16902, #17122, #17123 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16947 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.5) [RHS<=5]` | #16903, #16998 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17024 `Ca <- (Al<=0.4, K<=1.2, Na<=0.5, Si<=0.9) [RHS<=5]` | #16912, #17133 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16913 `Ca <- (Al<=0.5, Na<=0.4, Si<=0.7, Type<=1) [RHS<=5]` | #17021, #17022, #17029, #17134 | sbilanciata × 4 |
| RHS=Ca, soglia 5 | #17026 `Ca <- (Al<=0.4, K<=1.2, Na<=0.9, Si<=0.7) [RHS<=5]` | #16914, #17135 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17018 `Ca <- (Al<=0.3, K<=1.2, Na<=1.5, Si<=0.5) [RHS<=5]` | #16915, #17136 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16937 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3) [RHS<=5]` | #16920, #17030, #17140 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17031 `Ca <- (Al<=0.7, K<=1.2, Na<=0.9, Si<=0.2) [RHS<=5]` | #16921, #17141 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16929 `Ca <- (K<=1.2, Na<=0.6, Si<=0.2) [RHS<=5]` | #16923, #16993, #17033, #17077, #17142 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17099 `Ca <- (ID<=10, K<=1, Mg<=1.5) [RHS<=5]` | #16927, #16958, #17101, #17103 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16930 `Ca <- (K<=1.3, Na<=0.1, Si<=0.7) [RHS<=5]` | #16994, #17078 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16931 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #16939, #17034, #17037, #17038 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16935 `Ca <- (K<=0.4, Na<=0.7, Si<=0.6) [RHS<=5]` | #17032, #17155 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16936 `Ca <- (K<=1.2, Na<=0.4, Si<=0.4) [RHS<=5]` | #16995, #17080 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16941 `Ca <- (K<=0.2, Na<=0.9, Si<=1.1) [RHS<=5]` | #16938, #16940, #17027, #17035, #17036, #17039, #17042 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17073 `Ca <- (K<=0.1, Na<=0.4) [RHS<=5]` | #16944, #16945 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17069 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.5) [RHS<=5]` | #16948, #16956, #16957, #16991, #17095, #17145 | condizione ridondante × 6 |
| RHS=Ca, soglia 5 | #16949 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #17104 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17093 `Ca <- (K<=1.5, Mg<=1.5, Na<=0.9, Type<=2) [RHS<=5]` | #16954, #17105, #17144, #17146, #17163, #17165, #17169, #17176 | sbilanciata × 8 |
| RHS=Ca, soglia 5 | #17063 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #16959 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16961 `Ca <- (Al<=0.1, ID<=15, K<=0.3) [RHS<=5]` | #16990, #17054 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17064 `Ca <- (ID<=14, K<=0.1) [RHS<=5]` | #16962, #17055 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17066 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #16968 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17082 `Ca <- (Al<=0.3, ID<=9, Si<=0.6) [RHS<=5]` | #16979 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16980 `Ca <- (Al<=0.3, ID<=14, Na<=0.6, Si<=1.5) [RHS<=5]` | #16989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17189 `Ca <- (ID<=13, Na<=0.2, Si<=1.2) [RHS<=5]` | #16985, #17118 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17087 `Ca <- (Al<=1, ID<=9, Si<=0.2) [RHS<=5]` | #16986 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17011 `Ca <- (ID<=15, K<=0.4, Si<=0.3) [RHS<=5]` | #16988, #17086 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17006 `Ca <- (Al<=0.4, K<=0.5, Si<=0) [RHS<=5]` | #17007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17008 `Ca <- (Al<=0.3, K<=0, Si<=1.1) [RHS<=5]` | #17040, #17043, #17112 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17023 `Ca <- (Al<=0.6, K<=0.4, Na<=0.9, Si<=0.7) [RHS<=5]` | #17109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17025 `Ca <- (Al<=0.3, K<=1.2, Na<=0.9, Si<=1.4) [RHS<=5]` | #17138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17028 `Ca <- (Al<=0.4, K<=1.3, Na<=0.3, Si<=1.4) [RHS<=5]` | #17044, #17139 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17062 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #17102 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17067 `Ca <- (K<=1.5, Mg<=0, Na<=0.5) [RHS<=5]` | #17158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17085 `Ca <- (Al<=0.8, ID<=15, Si<=0) [RHS<=5]` | #17174 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17117 `Ca <- (ID<=15, K<=0.1, Na<=0.7) [RHS<=5]` | #17129 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17186 `Ca <- (ID<=8, Na<=0.4, Si<=1.4) [RHS<=5]` | #17130 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17437 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #17204, #17205, #17439 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17364 `Ca <- (K<=0.2, Na<=0, Si<=1.4) [RHS<=4]` | #17206, #17220, #17442, #17499, #17577, #17607 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #17518 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #17208, #17370, #17429, #17533 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17209 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #17346, #17476, #17592, #17596 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17526 `Ca <- (K<=0, Na<=0) [RHS<=4]` | #17210, #17365, #17431, #17535, #17661 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17212 `Ca <- (Al<=0.7, Na<=0.1, Si<=0.2) [RHS<=4]` | #17366, #17432, #17536 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #17214 `Ca <- (Mg<=1.5, Si<=0.5, Type<=1) [RHS<=4]` | #17273, #17275, #17336, #17448, #17449, #17457, #17460, #17528, #17558, #17667 | condizione ridondante × 10 |
| RHS=Ca, soglia 4 | #17215 `Ca <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=4]` | #17331, #17599, #17612 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17284 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.1) [RHS<=4]` | #17216, #17332, #17356, #17512, #17557, #17560, #17614, #17618, #17648, #17650, #17651 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17440 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.3) [RHS<=4]` | #17217, #17254, #17417, #17421, #17422, #17471, #17548 | condizione ridondante × 7 |
| RHS=Ca, soglia 4 | #17525 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2) [RHS<=4]` | #17218, #17343, #17377, #17378, #17390, #17547, #17575, #17606, #17645 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17349 `Ca <- (Al<=0.1, Na<=1.3, Si<=0.2, Type<=1) [RHS<=4]` | #17221, #17287, #17477, #17516 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17312 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #17224 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17514 `Ca <- (Al<=0, Ba<=0, Na<=1, Si<=0.5, Type<=3) [RHS<=4]` | #17225 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17657 `Ca <- (Ba<=0, ID<=15, Na<=0.5, Si<=0.3) [RHS<=4]` | #17226 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17404 `Ca <- (Al<=0.2, ID<=15, Na<=1.2, Si<=0.5) [RHS<=4]` | #17227, #17228 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17229 `Ca <- (Al<=0.3, Ba<=0, ID<=15, Na<=1.5, Si<=0.3) [RHS<=4]` | #17237 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17317 `Ca <- (Al<=0.1, ID<=7, Si<=1, Type<=0) [RHS<=4]` | #17230, #17259, #17394, #17395, #17520, #17626 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17407 `Ca <- (Al<=0.1, ID<=15, Na<=1.2, Si<=1) [RHS<=4]` | #17231, #17260, #17396 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17658 `Ca <- (Ba<=0, ID<=15, Na<=1, Si<=0.2) [RHS<=4]` | #17232, #17233, #17234, #17236 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17369 `Ca <- (K<=1.2, Na<=0.6, Si<=0.1) [RHS<=4]` | #17238, #17478, #17486, #17534, #17591 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17239 `Ca <- (ID<=15, Na<=1, Si<=0.2, Type<=0) [RHS<=4]` | #17240, #17262, #17263, #17265, #17266, #17267, #17268, #17397, #17398, #17399, #17400, #17583 | condizione ridondante × 10; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17241 `Ca <- (Al<=0.1, Ba<=1, ID<=11, Na<=0.3) [RHS<=4]` | #17316, #17403, #17502 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17552 `Ca <- (ID<=15, Mg<=1.5, Si<=1.4) [RHS<=4]` | #17244, #17310, #17453, #17625 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17245 `Ca <- (Al<=0.2, Si<=0, Type<=0) [RHS<=4]` | #17393, #17435, #17519 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17335 `Ca <- (K<=0.8, Mg<=0.7, Si<=1.5, Type<=4) [RHS<=4]` | #17246, #17447, #17461, #17666 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17456 `Ca <- (Al<=0.9, Ba<=2, Mg<=1.2, Si<=0.7) [RHS<=4]` | #17247, #17249, #17357, #17463 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17339 `Ca <- (K<=0.8, Mg<=1.5, Si<=1.1, Type<=3) [RHS<=4]` | #17248, #17276, #17280, #17283, #17321, #17326, #17330, #17333, #17337, #17338, #17358, #17360, #17362, #17443, #17444, #17446, #17450, #17451, #17469, #17501, #17510, #17530, #17544, #17545, #17561, #17564, #17598, #17611, #17615, #17636, #17637, #17668, #17669, #17671, #17672 | condizione ridondante × 19; sbilanciata × 16 |
| RHS=Ca, soglia 4 | #17466 `Ca <- (Al<=1, Ba<=1, Mg<=0.7, Si<=0.7) [RHS<=4]` | #17250, #17532 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17251 `Ca <- (Al<=0, Ba<=0, Na<=0.1, Type<=2) [RHS<=4]` | #17595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17601 `Ca <- (Al<=1.2, Mg<=1.5, Na<=0.9, Type<=2) [RHS<=4]` | #17252, #17274, #17277, #17322, #17324, #17325, #17543, #17555, #17556 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17423 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=4]` | #17253 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17389 `Ca <- (Al<=0.5, K<=1, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17255, #17388, #17416, #17603, #17644 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17420 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.4, Si<=1.2) [RHS<=4]` | #17256, #17425, #17472 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17424 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.6, Si<=0.7) [RHS<=4]` | #17257, #17621 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17654 `Ca <- (Al<=0.7, Mg<=0.9, Na<=0.9, Si<=1.5) [RHS<=4]` | #17258, #17563 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17589 `Ca <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=4]` | #17261 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17585 `Ca <- (ID<=15, K<=0.4, Na<=1, Si<=0.3) [RHS<=4]` | #17269, #17270, #17271, #17272, #17401, #17402, #17582, #17584 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17638 `Ca <- (Ba<=0, Mg<=1.5, Si<=1.4, Type<=2) [RHS<=4]` | #17278, #17342, #17445, #17459, #17464, #17467, #17468, #17529, #17531 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17279 `Ca <- (Ba<=2, K<=1.5, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=4]` | #17473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17551 `Ca <- (K<=1, Mg<=0, Na<=1, Type<=2) [RHS<=4]` | #17281, #17511, #17550 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17465 `Ca <- (Al<=1, Ba<=1, Mg<=0.3, Si<=0.8) [RHS<=4]` | #17282 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17285 `Ca <- (Al<=1, Mg<=1.2, Si<=0) [RHS<=4]` | #17334, #17363, #17610 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17485 `Ca <- (Al<=0.1, K<=0.2, Na<=1, Si<=0.4) [RHS<=4]` | #17286, #17299, #17352, #17484 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17490 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #17288, #17292, #17301, #17302, #17492 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17345 `Ca <- (Al<=0.5, Na<=1.5, Si<=0.2, Type<=0) [RHS<=4]` | #17289, #17355, #17493 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17491 `Ca <- (K<=0.3, Na<=1.3, Si<=0.5, Type<=0) [RHS<=4]` | #17290, #17303, #17304, #17306, #17487 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17347 `Ca <- (Al<=0.3, Na<=1.3, Si<=0.5, Type<=0) [RHS<=4]` | #17291, #17305, #17350 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17392 `Ca <- (Al<=0.6, K<=0.1, Si<=0.3, Type<=0) [RHS<=4]` | #17293 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17294 `Ca <- (Al<=0.3, K<=0.3, Na<=1.3, Si<=0.9, Type<=0) [RHS<=4]` | #17298 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17496 `Ca <- (K<=0.1, Na<=1.1, Si<=1.1, Type<=0) [RHS<=4]` | #17297, #17488, #17495 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17307 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #17498, #17500 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17573 `Ca <- (ID<=14, K<=0.2, Na<=0.2) [RHS<=4]` | #17308 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17309 `Ca <- (ID<=15, K<=0.1, Na<=0.7, Type<=0) [RHS<=4]` | #17656 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17313 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #17315, #17675 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17597 `Ca <- (Al<=0, Ba<=0, Na<=0.4, Si<=0.5) [RHS<=4]` | #17314 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17318 `Ca <- (Mg<=1.5, Na<=0.1, Type<=2) [RHS<=4]` | #17320, #17419, #17427, #17602, #17620 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17565 `Ca <- (K<=1.1, Mg<=1.5, Na<=1, Si<=0.5) [RHS<=4]` | #17323, #17327, #17328, #17559, #17617, #17619, #17649, #17652 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17580 `Ca <- (ID<=14, K<=0.2, Na<=1.1, Si<=1.5) [RHS<=4]` | #17329, #17579, #17581 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17383 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17340, #17391, #17604, #17640 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17361 `Ca <- (Al<=0.4, K<=0.5, Mg<=1.5, Si<=1.5) [RHS<=4]` | #17341, #17462, #17553, #17641, #17646, #17670 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17381 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17344, #17600, #17643, #17647 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17436 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #17354 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17438 `Ca <- (Al<=0, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17359, #17613 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17367 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #17489 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17368 `Ca <- (K<=0.4, Na<=0.7, Si<=0.1) [RHS<=4]` | #17475 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17517 `Ca <- (Na<=0.4, Si<=0.1) [RHS<=4]` | #17371, #17480 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17373 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #17483 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17375 `Ca <- (Ba<=1, K<=0.2, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17379, #17546 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17523 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17376, #17549 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17380 `Ca <- (Al<=0.4, K<=1, Mg<=1.5, Na<=1) [RHS<=4]` | #17382, #17384, #17605, #17642, #17655 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17522 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17385 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17524 `Ca <- (K<=0, Mg<=0.2, Na<=1.4) [RHS<=4]` | #17386 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17653 `Ca <- (Al<=0.7, Mg<=1.5, Na<=0.5, Si<=1.5) [RHS<=4]` | #17387, #17562 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17540 `Ca <- (Al<=0, ID<=14, Si<=1.1) [RHS<=4]` | #17409, #17628 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17538 `Ca <- (Al<=0.7, ID<=15, Si<=0) [RHS<=4]` | #17410, #17412, #17413, #17541, #17542, #17665 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #17663 `Ca <- (ID<=15, Na<=0.4, Si<=0.4) [RHS<=4]` | #17411, #17664 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17623 `Ca <- (Mg<=1.2, Na<=1, Si<=0.2, Type<=4) [RHS<=4]` | #17414, #17415, #17622, #17639 | sbilanciata × 4 |
| RHS=Ca, soglia 4 | #17521 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=4]` | #17428, #17474 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17433 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #17616 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17454 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #17588 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17458 `Ca <- (Al<=1.5, Ba<=0, Mg<=0.7, Si<=0.6) [RHS<=4]` | #17527 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17503 `Ca <- (Al<=0.1, ID<=15, K<=0.2, Na<=1.5) [RHS<=4]` | #17632 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17507 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=1.1) [RHS<=4]` | #17633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17571 `Ca <- (ID<=6, K<=0.1, Na<=1.3) [RHS<=4]` | #17586 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17572 `Ca <- (ID<=14, K<=0, Na<=1.4) [RHS<=4]` | #17574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17593 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #17673 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17627 `Ca <- (Al<=0.1, ID<=11, K<=0.3, Si<=1.4) [RHS<=4]` | #17629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17678 `Ca <- (Al<=0, ID<=15, Na<=0.3) [RHS<=3]` | #17680, #18000, #18398, #18401, #18634, #18639, #18724, #19011, #19014 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19016 `Ca <- (Al<=0.1, ID<=11, K<=0.2, Si<=1.1) [RHS<=3]` | #17681, #18632 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19009 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Si<=1.1) [RHS<=3]` | #17682, #18630 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18754 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #17683, #17705, #17965, #18581, #18930 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18758 `Ca <- (ID<=15, Mg<=0.7, Si<=1) [RHS<=3]` | #17684, #17685, #17686, #17777, #18292, #18300, #18303, #18473 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #18480 `Ca <- (ID<=1, K<=0.4, Si<=1.1) [RHS<=3]` | #17687, #18753 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18330 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3) [RHS<=3]` | #17688, #17691, #18334, #18338, #18339, #18773 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18346 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.5, Na<=0.2) [RHS<=3]` | #17689, #17696, #17701, #18209, #18790 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18241 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.3, Si<=1.5) [RHS<=3]` | #17690, #17692, #17693, #17781, #17782, #17788, #18012, #18029, #18213, #18242, #18316, #18329, #18514, #18687, #19042 | condizione ridondante × 8; sbilanciata × 7 |
| RHS=Ca, soglia 3 | #18866 `Ca <- (Ba<=0, Mg<=0.2, Na<=0.1) [RHS<=3]` | #17694 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18452 `Ca <- (Al<=0, Mg<=1.5, Na<=1.3) [RHS<=3]` | #17695, #18453, #18688, #19080 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18742 `Ca <- (K<=0.8, Mg<=0.3, Na<=0.2, Type<=4) [RHS<=3]` | #17697, #17703, #17721, #18216, #18276, #18344, #18780 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18816 `Ca <- (K<=1.2, Mg<=0.2, Na<=0.3, Si<=1.5) [RHS<=3]` | #17699, #17702, #17957, #18210, #18349, #18406, #18417, #18567, #18793 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18853 `Ca <- (ID<=13, K<=0.2, Na<=0) [RHS<=3]` | #17700, #17752, #17881, #17991, #18231, #18399, #18474, #18633, #18868, #18877, #19109 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #17706 `Ca <- (Ba<=0, ID<=15, Mg<=1.5, Si<=1) [RHS<=3]` | #18307, #18308, #18309, #18585, #18592 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17707 `Ca <- (Ba<=0, ID<=13, Mg<=1.5, Si<=1.1) [RHS<=3]` | #18588, #18591, #18650, #18764 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18491 `Ca <- (ID<=13, K<=1.4, Mg<=1.5, Na<=0.4) [RHS<=3]` | #17711, #18502, #18701, #18858 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17990 `Ca <- (Al<=1.2, ID<=13, Mg<=0.7, Na<=1) [RHS<=3]` | #17712, #17713, #17986, #18863 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18476 `Ca <- (ID<=2, K<=0.3, Si<=1.1) [RHS<=3]` | #17714, #18887 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17715 `Ca <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=3]` | #18997 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17716 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #18595, #18613, #18978, #18982, #18993, #18998 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17717 `Ca <- (Mg<=1.2, Si<=0.8, Type<=0) [RHS<=3]` | #18976, #18980, #18984, #18990, #18991 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17718 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #17793, #17794, #18077, #18173, #18184, #18983, #18989 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #17719 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #18082, #18145, #18186, #18786, #18941, #18987, #18999 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #17778 `Ca <- (Al<=0, Si<=0.1, Type<=2) [RHS<=3]` | #17720, #17779, #18228, #18356, #18573 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19137 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.5, Type<=2) [RHS<=3]` | #17722 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17918 `Ca <- (Al<=0, Mg<=1.5, Si<=0.8) [RHS<=3]` | #17723, #18257, #18981, #19081, #19135 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18666 `Ca <- (Al<=0.2, Ba<=0, ID<=11, Si<=0.5) [RHS<=3]` | #17726, #17739 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19095 `Ca <- (Ba<=0, ID<=10, Na<=0.4, Si<=0.5) [RHS<=3]` | #17727, #17728 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18663 `Ca <- (Al<=0.3, Ba<=0, ID<=11, Si<=0.3) [RHS<=3]` | #17729, #17731, #17732, #17733, #19097 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19098 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=0.1) [RHS<=3]` | #17734, #17744, #17745, #17746 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18668 `Ca <- (Al<=1, Ba<=0, ID<=8, Si<=0.2) [RHS<=3]` | #17737 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18671 `Ca <- (Al<=0.4, Ba<=0, ID<=3, Si<=0.5) [RHS<=3]` | #17738 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18001 `Ca <- (Al<=0.1, ID<=7, Si<=0.7, Type<=0) [RHS<=3]` | #17740, #17846, #18377, #18378, #18665, #19019 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18396 `Ca <- (Al<=0.1, ID<=12, Na<=1.2, Si<=0.7) [RHS<=3]` | #17741, #17847, #19015 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19100 `Ca <- (Ba<=0, ID<=10, Na<=1, Si<=0.2) [RHS<=3]` | #17742, #17743, #19101 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17750 `Ca <- (ID<=15, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #18155, #18284, #18371, #18372, #18385, #18386, #18387, #18389 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #17751 `Ca <- (ID<=10, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #18364 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17753 `Ca <- (ID<=10, Na<=1, Si<=0.2, Type<=0) [RHS<=3]` | #17850, #17851, #17853, #18383, #18384, #18879, #18880 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17754 `Ca <- (ID<=15, Na<=0.8, Si<=0.2, Type<=0) [RHS<=3]` | #18370 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17755 `Ca <- (ID<=15, Na<=0.5, Si<=0.3, Type<=0) [RHS<=3]` | #18890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18263 `Ca <- (ID<=3, Si<=0.3, Type<=0) [RHS<=3]` | #17756, #18488, #18889 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17974 `Ca <- (Al<=1.2, ID<=7, Mg<=0.9, Na<=1.3) [RHS<=3]` | #17757, #18501, #18703 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17759 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Type<=0) [RHS<=3]` | #17907 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17760 `Ca <- (Al<=0.1, K<=0, Na<=0.9, Type<=2) [RHS<=3]` | #17899, #17901, #18243 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18604 `Ca <- (K<=0.2, Na<=0.3, Si<=1, Type<=0) [RHS<=3]` | #17761, #17877 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17763 `Ca <- (Al<=0.8, K<=0, Na<=0.7, Type<=0) [RHS<=3]` | #17768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17764 `Ca <- (Al<=0, K<=0.2, Na<=1, Type<=0) [RHS<=3]` | #18234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17767 `Ca <- (Al<=0.1, K<=0.1, Na<=1.3, Type<=0) [RHS<=3]` | #17866, #17898, #17900 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #19111 `Ca <- (ID<=15, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #17769, #17770, #17771, #17995, #19032, #19112 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17772 `Ca <- (ID<=9, K<=1.5, Mg<=1, Si<=1.1) [RHS<=3]` | #18291 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18759 `Ca <- (ID<=13, Mg<=0.7, Si<=1.1) [RHS<=3]` | #17773, #17774, #17775, #17994, #18957 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18512 `Ca <- (ID<=14, K<=0.5, Mg<=1.5, Na<=1.3) [RHS<=3]` | #17776, #17959, #18293, #18298, #18301, #18302, #18304, #18508, #18716, #18718, #19104 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17780 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #18238, #18239 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18451 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #17783, #17787, #18028, #18244, #18258, #18336, #18515, #18521, #18942, #18948, #19122 | condizione ridondante × 11 |
| RHS=Ca, soglia 3 | #18177 `Ca <- (K<=0.8, Mg<=1.5, Si<=0.2, Type<=2) [RHS<=3]` | #17785, #17950, #18167, #18174, #18248, #18404, #18440, #18463, #18464, #18519, #18830, #19035 | sbilanciata × 7; condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18245 `Ca <- (Al<=0.9, K<=0, Mg<=1.5, Si<=0.3) [RHS<=3]` | #17789, #19124 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17792 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #19102 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18813 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #17795, #17799, #17800, #17929, #17958, #18031, #18113, #18114, #18819 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19037 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.7, Type<=2) [RHS<=3]` | #17796, #17806, #17807, #18683, #18684, #18896, #18897, #18898, #18910, #18913 | condizione ridondante × 10 |
| RHS=Ca, soglia 3 | #19034 `Ca <- (Ba<=2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #17797, #17798, #18682, #18893, #18894, #18895, #18899, #18903, #18907, #18911, #18912 | condizione ridondante × 11 |
| RHS=Ca, soglia 3 | #18839 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.3) [RHS<=3]` | #17801, #17823, #18062 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17803 `Ca <- (Ba<=2, Mg<=0.1, Na<=1.5, Si<=1.4, Type<=1) [RHS<=3]` | #17802, #18192, #18194, #18900, #18961 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17804 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.7, Si<=1, Type<=2) [RHS<=3]` | #17810, #18052, #18130, #18195, #18901, #18928 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19040 `Ca <- (Ba<=2, Mg<=0.7, Si<=0.3, Type<=2) [RHS<=3]` | #17805 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18831 `Ca <- (K<=1.1, Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=3]` | #17808, #17818, #18405, #18555 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17822 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.6, Si<=0.6, Type<=3) [RHS<=3]` | #17809, #18920 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19039 `Ca <- (Ba<=0, Mg<=0.9, Si<=1, Type<=2) [RHS<=3]` | #17811, #17930, #18551, #18552, #18554, #18919 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18402 `Ca <- (Ba<=2, Mg<=0.2, Na<=1.5, Si<=0.2) [RHS<=3]` | #17812, #17814 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17813 `Ca <- (Ba<=2, Mg<=0.7, Na<=1.5, Si<=0.1, Type<=4) [RHS<=3]` | #17815 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18250 `Ca <- (Al<=0.9, K<=1.1, Mg<=0.4, Si<=0.1) [RHS<=3]` | #17816, #18137, #18240, #18254, #18256, #18807, #18834 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18596 `Ca <- (K<=1.3, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #17817, #18266, #18599, #18648 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18832 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.3, Si<=1.4) [RHS<=3]` | #17819, #17820, #18061, #18110, #18144, #18411, #18426, #18427, #18428, #18438, #18556, #18820, #18924 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18347 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.5, Na<=0.6) [RHS<=3]` | #17821, #18214, #19063 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17824 `Ca <- (Ba<=0, Mg<=0.1, Na<=1.5, Si<=1.4, Type<=2) [RHS<=3]` | #17952, #18549, #18557, #18566 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #17919 `Ca <- (Ba<=1, K<=0.8, Mg<=1.5, Na<=1.2, Si<=1.1) [RHS<=3]` | #17825, #17829, #17832, #17924, #17945, #17956, #18083, #18084, #18086, #18087, #18091, #18092, #18093, #18095, #18098, #18103, #18104, #18127, #18185, #18429, #18527, #18541, #18543 | condizione ridondante × 14; sbilanciata × 9 |
| RHS=Ca, soglia 3 | #18314 `Ca <- (Al<=0.4, K<=0.9, Mg<=1.5, Na<=0.4) [RHS<=3]` | #17826, #17827, #17828, #18039, #18043, #18102, #18335, #18350, #18779, #18802, #18827, #19041 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18115 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.2, Si<=1.4, Type<=4) [RHS<=3]` | #17830, #18424, #18425, #18432 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18172 `Ca <- (K<=0.5, Mg<=0.9, Si<=1.1, Type<=1) [RHS<=3]` | #17831, #17833, #18171, #18181, #18441 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18811 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.4, Si<=0.7) [RHS<=3]` | #17834, #17939, #18026, #18049, #18089, #18090, #18097, #18101, #18108, #18147, #18151, #18170, #18430, #18431, #18457, #18458, #18459, #18621, #18623, #18624, #18625, #18627, #18678, #18693, #19038, #19121 | condizione ridondante × 24; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18002 `Ca <- (Al<=0.2, ID<=11, Si<=0.5, Type<=0) [RHS<=3]` | #17835, #19020, #19021 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18873 `Ca <- (ID<=11, K<=0.3, Na<=1.4, Si<=0.6) [RHS<=3]` | #17836, #17837, #17848, #18165, #18892 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18875 `Ca <- (ID<=12, K<=0.4, Na<=1.5, Si<=0.3) [RHS<=3]` | #17838, #17839, #17840, #18368, #18390 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #19113 `Ca <- (ID<=7, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=3]` | #17841 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17843 `Ca <- (Al<=0.6, ID<=11, K<=0.2, Na<=0.8, Si<=1.5) [RHS<=3]` | #17842, #17844, #17860 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18884 `Ca <- (ID<=15, K<=0.1, Na<=0.8, Si<=1) [RHS<=3]` | #17845, #18282, #18635, #19067, #19068 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18489 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #17849, #18004, #18373 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18871 `Ca <- (ID<=12, K<=1.5, Na<=1, Si<=0.1) [RHS<=3]` | #17852, #17854, #17855, #17856, #18388, #18881 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18260 `Ca <- (K<=0, Na<=1.5, Si<=0) [RHS<=3]` | #17857, #17858, #17859, #17998, #18003, #18008, #18465, #18482, #18483, #18721, #18722, #18757, #18808, #18872, #18886, #18973, #19007, #19022, #19030, #19031, #19091, #19107 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ca, soglia 3 | #18236 `Ca <- (Al<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #17861, #17903, #18219, #18619 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17862 `Ca <- (Al<=0.2, K<=1.5, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #18661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17863 `Ca <- (Al<=0.3, K<=1.3, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #18654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17864 `Ca <- (Al<=0.2, K<=1.5, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #18660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18232 `Ca <- (Al<=0.1, Na<=1.3, Si<=0.6, Type<=0) [RHS<=3]` | #17865, #17896, #18235, #18362 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18233 `Ca <- (Al<=0.2, Na<=1.3, Si<=0.5, Type<=0) [RHS<=3]` | #17868 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18607 `Ca <- (K<=0.2, Na<=1.4, Si<=0.2, Type<=0) [RHS<=3]` | #17869, #17870, #17876 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18359 `Ca <- (Al<=0.7, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #17871, #18608 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18237 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17872 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18611 `Ca <- (K<=0.2, Na<=1, Si<=0.6, Type<=0) [RHS<=3]` | #17874, #17888 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18227 `Ca <- (Al<=0.2, Na<=1.5, Si<=0.4, Type<=0) [RHS<=3]` | #17875 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18605 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #17878, #17879, #17897 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18598 `Ca <- (K<=0, Na<=1.1, Si<=1, Type<=0) [RHS<=3]` | #17880, #17908, #17909 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18574 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=0.9) [RHS<=3]` | #17883 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18601 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #17885, #17934, #18655 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18600 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #17886, #17887 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18615 `Ca <- (K<=0.4, Na<=1, Si<=0.1, Type<=0) [RHS<=3]` | #17890, #17891, #17910, #18223, #18230, #18609, #18610 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17913 `Ca <- (Al<=0.4, Mg<=1.2, Si<=0) [RHS<=3]` | #17892, #18218, #18225, #18255, #18593, #18985, #19074 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #18360 `Ca <- (Al<=0.2, K<=0, Si<=0.9, Type<=0) [RHS<=3]` | #17893, #17895 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18358 `Ca <- (Al<=0.1, K<=0, Si<=1.5, Type<=0) [RHS<=3]` | #17894 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18614 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17902, #17904, #17905, #17906, #18616 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18617 `Ca <- (K<=0.1, Na<=1.3, Si<=0.5, Type<=0) [RHS<=3]` | #17911, #18606, #18618 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17912 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #19084 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17914 `Ca <- (Al<=0.9, Mg<=0.2, Si<=0) [RHS<=3]` | #18971 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17915 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #18251, #19085, #19092 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17917 `Ca <- (Al<=0.5, Mg<=0.3, Si<=0) [RHS<=3]` | #18222, #18418, #19089 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18809 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.4, Si<=1.1) [RHS<=3]` | #17920, #17921, #18016, #18017, #18020, #18025, #18050, #18051, #18065, #18105, #18106, #18131, #18133, #18152, #18169, #18751, #18769, #18788, #18841, #18842, #19119, #19127 | condizione ridondante × 18; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #18273 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.5) [RHS<=3]` | #17922 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18804 `Ca <- (K<=0.8, Mg<=1.5, Na<=1.2, Si<=0.9) [RHS<=3]` | #17923, #17938, #18018, #18019, #18048, #18085, #18096, #18437, #18803, #18805 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #19036 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #17925, #18112, #18116, #18433, #18460, #18545, #18680, #18921, #18922, #18926 | condizione ridondante × 10 |
| RHS=Ca, soglia 3 | #18814 `Ca <- (K<=1.1, Mg<=1.5, Na<=1, Si<=0.3) [RHS<=3]` | #17926, #18148, #18149, #18247, #18447, #18461, #18517 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18815 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.5, Si<=0.5) [RHS<=3]` | #17927, #18690, #19130 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18731 `Ca <- (K<=1.3, Mg<=0, Na<=1.3, Type<=1) [RHS<=3]` | #17928, #18524, #18525, #18526, #18528, #18529, #18530, #18536, #18539, #18540, #18542, #18544, #18548, #18918 | condizione ridondante × 14 |
| RHS=Ca, soglia 3 | #18825 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=3]` | #17931, #18100, #18442 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18824 `Ca <- (K<=1.2, Mg<=1, Na<=0.2, Si<=0.8) [RHS<=3]` | #17932, #17942, #17943, #18410, #18546, #18547, #18559, #18560 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17933 `Ca <- (Ba<=2, K<=1.5, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=3]` | #18119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18143 `Ca <- (K<=0.9, Mg<=0.4, Na<=1.5, Si<=1.3, Type<=1) [RHS<=3]` | #17935, #17936, #18134 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18840 `Ca <- (K<=0.9, Mg<=1, Na<=0.7, Si<=1.3) [RHS<=3]` | #17937, #18021, #18030, #18053, #18054, #18055, #18063, #18094, #18109, #18126, #18153, #18436, #18810, #18812, #18828 | condizione ridondante × 12; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18409 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.6, Si<=1) [RHS<=3]` | #17940, #18073 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18168 `Ca <- (K<=0.8, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=3]` | #17941, #18046, #18435, #18553, #19128, #19131, #19132 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #18823 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.5, Si<=0.5) [RHS<=3]` | #17944, #18047, #18128 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18135 `Ca <- (K<=0.6, Mg<=1.5, Na<=1, Si<=1.4, Type<=1) [RHS<=3]` | #17946, #17947, #18136, #18142 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #17948 `Ca <- (Ba<=1, K<=1.1, Mg<=1.5, Na<=1.2, Si<=0.4) [RHS<=3]` | #18060 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18838 `Ca <- (K<=1.1, Mg<=0.4, Na<=1, Si<=0.4) [RHS<=3]` | #17949, #17951, #18058, #18140, #18141, #18444, #18445, #18446, #18837, #18846, #18923, #18927 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18843 `Ca <- (K<=1.2, Mg<=0, Na<=1, Si<=0.5) [RHS<=3]` | #17953, #18068, #18732 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18844 `Ca <- (K<=1.2, Mg<=0.2, Na<=1, Si<=0.4) [RHS<=3]` | #17954, #18069, #18564 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18454 `Ca <- (Al<=0.6, Mg<=1.5, Na<=0) [RHS<=3]` | #17955, #18270, #18271, #18272, #18337, #18550, #18602, #18674, #18738, #18739, #18740, #18750, #18775, #18776, #18777, #18778, #18944, #18945, #18950, #18994, #19052, #19053, #19054, #19082 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17960 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #18597 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18854 `Ca <- (ID<=14, K<=0.1, Na<=0.1) [RHS<=3]` | #17961, #17962 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18857 `Ca <- (ID<=1, K<=0.3, Na<=1.5) [RHS<=3]` | #17963, #18490 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17964 `Ca <- (Al<=1.2, ID<=5, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17985 `Ca <- (Al<=0.1, ID<=15, Mg<=1.5, Na<=1.3) [RHS<=3]` | #17966, #19069, #19070 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17968 `Ca <- (Al<=0.3, ID<=15, Mg<=0.7, Na<=1.5) [RHS<=3]` | #17977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17969 `Ca <- (Al<=1.2, ID<=6, Mg<=1.5, Na<=0.3) [RHS<=3]` | #18468 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18470 `Ca <- (ID<=7, Mg<=1, Na<=0.3, Si<=1.5) [RHS<=3]` | #17971, #17973, #18294, #18305, #18471, #18584 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17972 `Ca <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.2) [RHS<=3]` | #17976, #18500 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17975 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=1.3) [RHS<=3]` | #17992, #18696, #18700, #18705, #18706, #18707, #18708, #18711, #18712, #18859, #18861 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17979 `Ca <- (Al<=1.2, ID<=9, Mg<=0.7, Na<=1.3) [RHS<=3]` | #17983, #18709 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17984 `Ca <- (Al<=1.2, ID<=15, Mg<=0.3, Na<=1) [RHS<=3]` | #17980, #17988, #18506, #18509, #18864 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17981 `Ca <- (Al<=0.8, ID<=15, Mg<=0.3, Na<=1.3) [RHS<=3]` | #18507, #18511, #18713, #18860, #18865 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18848 `Ca <- (ID<=15, Mg<=0.2, Na<=0.2) [RHS<=3]` | #17982, #18288, #18289, #18710 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #17987 `Ca <- (Al<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=3]` | #18290, #18295, #18296, #18702, #18704 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18510 `Ca <- (ID<=15, K<=0.5, Mg<=1.5, Na<=0.7) [RHS<=3]` | #17989, #18717, #18862 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17997 `Ca <- (Al<=0.3, ID<=11, Si<=0.3, Type<=0) [RHS<=3]` | #18376, #19006 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18486 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #18005, #19023, #19024, #19026, #19028 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18487 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #18006, #18484 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18007 `Ca <- (Al<=0.4, ID<=3, Si<=0.5, Type<=0) [RHS<=3]` | #18374, #19025 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18675 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #18009, #18269, #18353, #18415, #18456, #18730, #18943, #18996, #19086 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18010 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #18734, #18940 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18011 `Ca <- (Al<=0.2, K<=0.8, Mg<=1, Na<=1.4, Si<=1.5) [RHS<=3]` | #18088, #18620, #18964 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18799 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=1, Type<=3) [RHS<=3]` | #18013, #18774, #19117 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18322 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.3, Na<=1.5) [RHS<=3]` | #18014, #18024, #18191, #18206, #18765, #18771, #18772, #18800, #18958, #18963, #18965, #18968 | condizione ridondante × 12 |
| RHS=Ca, soglia 3 | #18986 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.1, Type<=4) [RHS<=3]` | #18015, #18056, #19075, #19133 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18328 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.5, Na<=1) [RHS<=3]` | #18022, #18023, #18035, #18207, #18768 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18770 `Ca <- (Al<=0.5, K<=0.4, Mg<=1.5, Na<=1.3, Type<=1) [RHS<=3]` | #18027, #18792, #18962, #19120, #19134 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18040 `Ca <- (Al<=1.3, K<=0.9, Mg<=1.1, Na<=1, Si<=0.9) [RHS<=3]` | #18032, #18041, #18044, #18045, #18064, #18071, #18183, #18187 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18075 `Ca <- (Al<=0.2, K<=1.1, Mg<=1.5, Na<=0.9, Si<=0.9) [RHS<=3]` | #18033, #19115 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18034 `Ca <- (Al<=0.4, K<=1.3, Mg<=1, Na<=0.9, Si<=0.6) [RHS<=3]` | #18042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18736 `Ca <- (K<=0.2, Mg<=0.4, Na<=1.3, Type<=2) [RHS<=3]` | #18036, #18037, #18066, #18072, #18123, #18132, #18789, #18821 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18175 `Ca <- (K<=0, Mg<=1.5, Si<=1.1, Type<=3) [RHS<=3]` | #18038, #18129, #18332, #18741, #18822, #19126 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18826 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.6, Si<=0.6) [RHS<=3]` | #18057, #18118, #18124, #18125, #18182, #18829 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18074 `Ca <- (Al<=0.6, K<=1.1, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=3]` | #18059, #19118, #19129 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18563 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=0.4, Si<=0.6) [RHS<=3]` | #18067, #18925 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18070 `Ca <- (Al<=0.5, K<=1.2, Mg<=1, Na<=0.3, Si<=0.8) [RHS<=3]` | #18099, #18439, #18565, #18915 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18355 `Ca <- (Al<=0.4, K<=1.3, Mg<=0, Na<=0.8) [RHS<=3]` | #18076, #18531, #18532, #18533, #18801, #19066 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18939 `Ca <- (Al<=0.1, Mg<=1.5, Na<=1.3, Type<=1) [RHS<=3]` | #18078, #18938, #18977, #19116, #19123 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18455 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #18079, #18120, #18121, #18122, #18348, #18673, #18845, #18935, #18992, #19087 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18995 `Ca <- (Mg<=0.4, Na<=0.3, Si<=1.5, Type<=0) [RHS<=3]` | #18080, #18081, #19000 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18974 `Ca <- (Al<=0.5, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #18107, #18676, #18692, #19114 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18817 `Ca <- (K<=1.2, Mg<=0, Na<=0.9, Si<=1) [RHS<=3]` | #18111 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18117 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.7, Si<=0.4, Type<=4) [RHS<=3]` | #18434 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18166 `Ca <- (K<=1.5, Mg<=1.5, Si<=0, Type<=1) [RHS<=3]` | #18138, #18150, #18180, #18249, #18252, #18835 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18833 `Ca <- (K<=1.1, Mg<=1.5, Na<=1.2, Si<=0.1) [RHS<=3]` | #18139, #18146, #18178, #18179, #18253, #18836, #19001 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18154 `Ca <- (ID<=15, K<=1.5, Na<=0.4, Si<=0.4, Type<=1) [RHS<=3]` | #18162, #18164, #18382 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18876 `Ca <- (ID<=15, K<=0.1, Na<=1.4, Si<=0.6) [RHS<=3]` | #18156, #18158 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19003 `Ca <- (Al<=0.5, ID<=15, Mg<=0.9, Si<=0.3) [RHS<=3]` | #18157, #18159, #18283, #18285, #18369 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18160 `Ca <- (ID<=15, K<=0.2, Na<=0.8, Si<=1, Type<=1) [RHS<=3]` | #18280, #18281 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18395 `Ca <- (Al<=0.5, ID<=12, Na<=0.2, Si<=0.5) [RHS<=3]` | #18161, #18163 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18176 `Ca <- (K<=0.2, Mg<=0.2, Si<=1.1, Type<=3) [RHS<=3]` | #18462, #19125 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18956 `Ca <- (Al<=0.5, Mg<=0.9, Na<=1.3, Type<=0) [RHS<=3]` | #18188, #18208, #18787, #18932 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18934 `Ca <- (Al<=0.3, Mg<=0.9, Na<=1.5, Type<=0) [RHS<=3]` | #18189, #18766 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18694 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.5, Si<=1, Type<=3) [RHS<=3]` | #18190, #18622, #18626, #18686 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18737 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.3, Type<=1) [RHS<=3]` | #18193, #18212, #18217, #18651, #18784, #18795, #18796, #18959 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #18325 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #18196, #18331, #18354, #18902, #18905, #19046, #19064 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18198 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=1.3, Type<=1) [RHS<=3]` | #18197, #18200, #18201, #18791, #18904 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18327 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.4) [RHS<=3]` | #18199, #18204, #18906, #18967, #19045, #19048, #19051, #19062 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #18202 `Ca <- (Al<=0.3, Ba<=2, Mg<=0, Na<=1.3, Type<=4) [RHS<=3]` | #18534, #19049 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18936 `Ca <- (Al<=0.2, Mg<=0.7, Na<=1.5, Type<=1) [RHS<=3]` | #18203, #18535, #18537, #18908, #18966, #19047, #19050 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #18317 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18205, #18315, #19043 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18794 `Ca <- (Al<=0.7, K<=1.3, Mg<=0.3, Na<=0.8, Type<=1) [RHS<=3]` | #18211, #18798 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #19044 `Ca <- (Al<=0.5, Ba<=1, K<=1.1, Mg<=0.2, Na<=1) [RHS<=3]` | #18215, #19065 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18220 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #18594 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18221 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #18656, #19073 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18224 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #18571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18518 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.2, Si<=0.3) [RHS<=3]` | #18246, #18513, #18520 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18261 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #18578 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18262 `Ca <- (ID<=4, Si<=0.2, Type<=0) [RHS<=3]` | #18479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18612 `Ca <- (K<=1.3, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #18268, #18653 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18274 `Ca <- (Ba<=0, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=3]` | #19058 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18351 `Ca <- (Al<=1, K<=0.1, Mg<=0.2, Na<=1.3) [RHS<=3]` | #18275, #18352, #18744 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18277 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=0.5) [RHS<=3]` | #18278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18496 `Ca <- (ID<=13, K<=1, Mg<=0.9, Na<=1.3) [RHS<=3]` | #18286, #18299, #18492, #18493, #18495, #18503, #18504, #18715, #18760, #18762, #18763 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #18499 `Ca <- (ID<=13, K<=1.5, Mg<=1.5, Na<=0.1) [RHS<=3]` | #18287, #18699 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18297 `Ca <- (ID<=4, K<=0.6, Mg<=1.5, Na<=1.5, Si<=1.5) [RHS<=3]` | #18306, #18929 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18311 `Ca <- (Ba<=0, ID<=15, Na<=1, Si<=0.1, Type<=1) [RHS<=3]` | #18728 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19096 `Ca <- (Ba<=0, ID<=12, Na<=0.1, Si<=0.5) [RHS<=3]` | #18312 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18318 `Ca <- (Al<=0.2, K<=1.5, Mg<=0.6, Na<=0.9) [RHS<=3]` | #18947, #18949, #19094 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18320 `Ca <- (Al<=0.2, K<=1.5, Mg<=1, Na<=0.6) [RHS<=3]` | #18946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18323 `Ca <- (Al<=0.4, K<=0, Mg<=1.5, Na<=1.5) [RHS<=3]` | #18733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18324 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=3]` | #18735, #18797 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18743 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=4) [RHS<=3]` | #18326, #19055, #19056, #19057 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18345 `Ca <- (Al<=0.6, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18333, #18746, #18748, #18767, #18782, #18783, #19060, #19061 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18745 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.5, Type<=4) [RHS<=3]` | #18340, #18341, #18342, #18781, #19059 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18343 `Ca <- (Al<=1.1, K<=0, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18357 `Ca <- (Al<=0.3, K<=0, Si<=0.1, Type<=3) [RHS<=3]` | #18569, #18577 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18361 `Ca <- (Al<=0.3, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #18363 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18392 `Ca <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.3) [RHS<=3]` | #18365 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18720 `Ca <- (Al<=0.1, ID<=11, Si<=0.2) [RHS<=3]` | #18366, #18393 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18375 `Ca <- (Al<=0.3, ID<=15, Na<=1.4, Si<=0.5, Type<=0) [RHS<=3]` | #18380, #18391 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #19002 `Ca <- (Al<=0.1, ID<=15, Mg<=1.5, Si<=1) [RHS<=3]` | #18381, #19005 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19106 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #18394 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18725 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #18400, #19013 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18403 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #18413, #18561, #18562 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18408 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #18818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18450 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #18937 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18475 `Ca <- (ID<=13, Mg<=0.7, Na<=0.3, Si<=1.5) [RHS<=3]` | #19103 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18477 `Ca <- (ID<=3, K<=0.3, Si<=0.8) [RHS<=3]` | #18478, #18888, #19029 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18481 `Ca <- (ID<=2, K<=0.4, Si<=0.5) [RHS<=3]` | #18891 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18485 `Ca <- (ID<=15, K<=0.1, Si<=0.3) [RHS<=3]` | #19027 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18855 `Ca <- (ID<=2, K<=0.3, Na<=1.3) [RHS<=3]` | #18494, #18761 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18641 `Ca <- (Al<=0.5, ID<=15, K<=0, Na<=1.1) [RHS<=3]` | #18497, #18642 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19078 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1, Si<=0.5) [RHS<=3]` | #18516, #19093 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18523 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.9, Na<=1.2, Si<=0.3) [RHS<=3]` | #18677 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19077 `Ca <- (Al<=0.2, Mg<=0.7, Na<=1, Si<=0.5) [RHS<=3]` | #18538, #18916 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19088 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.1, Si<=0.8) [RHS<=3]` | #18558, #19083 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18568 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5) [RHS<=3]` | #18570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18636 `Ca <- (Al<=0.3, ID<=2, K<=0.3, Na<=1.5) [RHS<=3]` | #18582, #18695 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18698 `Ca <- (Al<=0.3, ID<=15, K<=0.9, Mg<=1, Na<=1.5) [RHS<=3]` | #18583, #18697, #18714, #18869 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18586 `Ca <- (Al<=1.2, Ba<=0, ID<=9, Mg<=1.5, Na<=1.3) [RHS<=3]` | #18587, #18649 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18628 `Ca <- (Al<=0.9, ID<=15, K<=0, Na<=0.7) [RHS<=3]` | #18647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18629 `Ca <- (Al<=0.1, ID<=4, K<=0.2, Na<=1.5) [RHS<=3]` | #19008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18874 `Ca <- (ID<=12, K<=0.2, Na<=0.2, Si<=1) [RHS<=3]` | #18638, #18878 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18644 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=0.8) [RHS<=3]` | #19017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18652 `Ca <- (Ba<=0, K<=0.9, Mg<=0.2, Na<=1.3, Type<=2) [RHS<=3]` | #18691, #18960 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18679 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #18909 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18689 `Ca <- (Al<=1.3, Ba<=2, Mg<=0.7, Si<=0.6, Type<=2) [RHS<=3]` | #18681, #18914, #18917 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18979 `Ca <- (Al<=0.2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #18685 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18726 `Ca <- (Al<=0.4, ID<=2, Si<=0.5) [RHS<=3]` | #19012 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18749 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #18785 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18951 `Ca <- (Al<=1.2, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=3]` | #18752, #18952 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18756 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #19004, #19033 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18970 `Ca <- (Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=3]` | #18806 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18870 `Ca <- (ID<=15, K<=0, Na<=1.1, Si<=1) [RHS<=3]` | #18883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18931 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=3]` | #18988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18933 `Ca <- (Al<=0.1, Mg<=1.5, Na<=1.5, Type<=0) [RHS<=3]` | #18975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18954 `Ca <- (Al<=0.8, Mg<=0.2, Na<=1.3, Type<=0) [RHS<=3]` | #18955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19138 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #19914, #21154 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19141 `Ca <- (Al<=0.1, ID<=15, Na<=0) [RHS<=2]` | #19192, #19263, #19279, #19322, #19329, #19425, #19574, #19591, #19648, #20473, #20569, #20620, #20764, #20787, #20839, #20889, #20954, #20958, #21042, #21086, #21353 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #20931 `Ca <- (ID<=4, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #19144, #19746, #20168, #21268, #21398 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21401 `Ca <- (Al<=0.1, ID<=15, K<=0, Si<=1.2) [RHS<=2]` | #19145, #19415 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21405 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Si<=0.7) [RHS<=2]` | #19146, #19150, #19419, #19430, #21461 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20932 `Ca <- (ID<=15, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #19147, #19154, #19403, #19709, #19710, #20606, #20957 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #21411 `Ca <- (Al<=0.2, ID<=15, K<=0, Si<=0.7) [RHS<=2]` | #19148, #19429, #19720, #21410 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21385 `Ca <- (Al<=0.1, ID<=8, Mg<=1.3, Si<=1.5) [RHS<=2]` | #19155, #19156, #19416, #19437, #19721 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19619 `Ca <- (Al<=0.7, ID<=10, Mg<=0, Na<=1) [RHS<=2]` | #19157, #19336, #19659, #19660, #20417, #20419, #20631, #20782, #20989, #21329 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19621 `Ca <- (Al<=0.6, ID<=15, Mg<=0, Na<=1) [RHS<=2]` | #19158, #19238, #19675, #20449, #20783, #20987, #20990, #21072, #21284 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #21160 `Ca <- (Al<=0.5, ID<=14, Mg<=1.3, Na<=0.3, Type<=0) [RHS<=2]` | #19159, #19218, #19219, #19226, #19227, #19305, #21041 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19160 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #19181, #21283 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21371 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Si<=0.3) [RHS<=2]` | #19161, #19200, #19653, #19705, #20450, #21420, #21522, #21561 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #21374 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Si<=1) [RHS<=2]` | #19164, #19166, #19717, #19727, #19730, #19732, #19735, #21521 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #19165 `Ca <- (Al<=0.5, ID<=15, Mg<=0.7, Na<=1.5, Si<=1.2) [RHS<=2]` | #19288, #19289, #19291, #19292, #19293, #19307, #19308, #19309, #19311, #19315, #19664, #19681 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #19167 `Ca <- (Al<=0.5, ID<=14, Mg<=0.7, Na<=1.5, Si<=1.3) [RHS<=2]` | #19168, #19170, #19294, #19313, #19678, #19684, #19699 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19169 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Na<=1.5, Si<=1.5) [RHS<=2]` | #19171, #19314, #19680, #19690 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19172 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=1.3) [RHS<=2]` | #19180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19643 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #19173, #20815 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19644 `Ca <- (Al<=0.8, ID<=6, Mg<=1.3, Na<=0.2) [RHS<=2]` | #19175, #19646, #19663, #20630, #20816, #21040 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19177 `Ca <- (Al<=0.8, ID<=7, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=2]` | #20471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21378 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #19178, #19712, #19715, #20472, #21370 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19635 `Ca <- (Al<=0.5, ID<=14, Mg<=0.7, Na<=0.4) [RHS<=2]` | #19179, #19295, #21016, #21164 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19182 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.2) [RHS<=2]` | #19183, #20332, #20523, #20528, #20570, #20665, #20675, #21181, #21430 | condizione ridondante × 5; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19184 `Ca <- (Al<=0.1, Ba<=1, Mg<=0.2, Na<=1) [RHS<=2]` | #19189, #20330, #21348, #21444 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19185 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #20524, #20560 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20564 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=1.3) [RHS<=2]` | #19186, #20728, #20762, #20925 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20612 `Ca <- (Al<=0, Mg<=0.2, Na<=1.3) [RHS<=2]` | #19187, #20345, #20504, #20507, #20761, #21134, #21321, #21325, #21495 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #19188 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.5, Na<=0) [RHS<=2]` | #20342, #20415, #20561, #20928 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19190 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.1) [RHS<=2]` | #19560, #20340, #20413, #21448 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20525 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #19191, #19466, #20349, #20577, #21141, #21142, #21143 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20618 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #19193, #19465, #19492, #19515, #19996, #20341, #20351, #20352, #20513, #20571, #20582, #20927, #21098, #21133, #21144, #21327, #21328 | condizione ridondante × 17 |
| RHS=Ca, soglia 2 | #19195 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #19262, #21376 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19196 `Ca <- (Ba<=1, ID<=15, Mg<=0, Si<=0.3) [RHS<=2]` | #19726, #19728, #21173 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19197 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=1.1) [RHS<=2]` | #19261, #20794, #21083 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20392 `Ca <- (K<=0, Na<=0.3, Si<=0) [RHS<=2]` | #19198, #19199, #19334, #19504, #19567, #19573, #19584, #19745, #19764, #19776, #19807, #19876, #20376, #20489, #20493, #20540, #20541, #20545, #20546, #20557, #20654, #20655, #20828, #20831, #20843, #20930, #21051, #21053, #21149, #21270, #21331, #21382, #21383, #21488, #21489, #21491, #21516, #21531 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #19201 `Ca <- (Al<=0.8, Ba<=0, ID<=2, Mg<=1.5, Si<=0.4) [RHS<=2]` | #21423 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21509 `Ca <- (Ba<=0, ID<=9, Na<=0.4, Si<=0.2) [RHS<=2]` | #19202, #19203, #19233, #19269, #19276, #19277, #20111, #20394, #20443 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #19205 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=1.3, Si<=0.4) [RHS<=2]` | #21304, #21305, #21307 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21165 `Ca <- (Al<=0.7, ID<=12, Mg<=1.3, Na<=0.2, Type<=0) [RHS<=2]` | #19207, #19215, #19317, #19665, #20780, #20913, #20985, #20997, #20999, #21017, #21085, #21179 | sbilanciata × 7; condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19649 `Ca <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=2]` | #19208 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21009 `Ca <- (Al<=0.8, ID<=15, K<=1.1, Mg<=0.1, Na<=1) [RHS<=2]` | #19210, #19214, #20992, #21010, #21075, #21084 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21156 `Ca <- (ID<=1, K<=0.3, Na<=1.4) [RHS<=2]` | #19211, #19617, #19623, #20547, #20633, #20814, #20879, #20912, #20993, #21073 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #20640 `Ca <- (ID<=7, K<=1, Mg<=1, Na<=0.7) [RHS<=2]` | #19212, #20639, #20652, #21006, #21078 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20899 `Ca <- (Al<=0.4, ID<=8, K<=0, Na<=1.4) [RHS<=2]` | #19213, #19223 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19628 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.2) [RHS<=2]` | #19216, #19217, #19290, #20998, #21087 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21023 `Ca <- (Al<=0.7, ID<=11, K<=0.4, Mg<=0.9, Na<=0.5) [RHS<=2]` | #19220, #19224 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20646 `Ca <- (ID<=9, K<=0.6, Mg<=0.1, Na<=1) [RHS<=2]` | #19221, #20632 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20643 `Ca <- (ID<=9, K<=0.3, Mg<=1.3, Na<=1) [RHS<=2]` | #19222, #21027, #21032, #21034 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19632 `Ca <- (Al<=0.5, ID<=15, Mg<=0.6, Na<=0.5) [RHS<=2]` | #19228, #21012, #21014, #21025, #21026, #21033, #21093 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #20466 `Ca <- (Ba<=0, ID<=15, Mg<=0.4, Na<=1.4, Si<=1.4) [RHS<=2]` | #19232, #19255, #19258, #19259, #19260, #19603, #19604, #19605, #20454, #21306 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20468 `Ca <- (Ba<=0, ID<=15, Mg<=1.5, Na<=1.4, Si<=0.2) [RHS<=2]` | #19234 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20792 `Ca <- (Al<=0.2, Ba<=1, ID<=4, Mg<=1.5, Na<=1) [RHS<=2]` | #19235 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20444 `Ca <- (Ba<=0, ID<=4, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=2]` | #19236, #19602 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19237 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=1.3, Na<=1.5, Si<=1.1) [RHS<=2]` | #19241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19239 `Ca <- (Al<=0.3, Ba<=0, ID<=14, Mg<=0.9, Na<=1.5, Si<=1.3) [RHS<=2]` | #19240, #19243, #19256 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #20458 `Ca <- (Ba<=0, ID<=13, Mg<=0.7, Na<=1.4, Si<=1.4) [RHS<=2]` | #19242, #19244, #19246, #19257, #19606, #19613, #20390, #21295 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #20460 `Ca <- (Ba<=0, ID<=12, Mg<=1.3, Na<=1.4, Si<=1.1) [RHS<=2]` | #19245, #19247, #19607 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20467 `Ca <- (Ba<=0, ID<=14, Mg<=1.3, Na<=1.4, Si<=0.8) [RHS<=2]` | #19248, #19250, #19252, #19253, #19254, #19608, #20453 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20464 `Ca <- (Ba<=0, ID<=8, Mg<=1.3, Na<=1.4, Si<=1.4) [RHS<=2]` | #19249, #19611, #21301 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20459 `Ca <- (Ba<=0, ID<=14, Mg<=0.7, Na<=0.4, Si<=1.4) [RHS<=2]` | #19251 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19264 `Ca <- (Ba<=0, Fe<=0, Na<=0.9, Si<=0, Type<=0) [RHS<=2]` | #19265, #19916, #19917, #19918, #21158, #21159, #21458 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19266 `Ca <- (Ba<=0, Fe<=0, ID<=12, Na<=0.5, Si<=0.1, Type<=1) [RHS<=2]` | #19268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19564 `Ca <- (Al<=1.3, K<=0, Na<=0.3, Si<=0.4, Type<=2) [RHS<=2]` | #19271 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19566 `Ca <- (Al<=1.3, K<=0, Na<=0.4, Si<=0.3, Type<=2) [RHS<=2]` | #19272, #19565 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19568 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.4, Type<=2) [RHS<=2]` | #19273, #19761 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20823 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #19274, #19657, #19824, #20824 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20480 `Ca <- (Al<=0.1, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #19275, #19589 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21157 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #19280 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19282 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #20821, #20905 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21391 `Ca <- (Al<=0.8, ID<=1, Mg<=1.5, Si<=1.1) [RHS<=2]` | #19284, #19614, #19655, #19740, #19741, #19742, #20422, #20448, #21422, #21558, #21560, #21562 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #19285 `Ca <- (ID<=2, K<=1.2, Mg<=1.5, Na<=1.5, Si<=0.3, Type<=0) [RHS<=2]` | #21559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19286 `Ca <- (ID<=15, K<=0.1, Mg<=1.5, Na<=1.5, Si<=1.5, Type<=0) [RHS<=2]` | #21286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19682 `Ca <- (Al<=0.8, ID<=15, K<=0.5, Mg<=0.9, Na<=1.5, Si<=1.3) [RHS<=2]` | #19287, #19676, #19677, #19679, #19689, #19691, #19700, #19701, #19702, #19703, #21285, #21288, #21292, #21293, #21294, #21296, #21299, #21300 | sbilanciata × 18 |
| RHS=Ca, soglia 2 | #19320 `Ca <- (Al<=0.5, ID<=12, Mg<=1, Na<=1.5, Si<=1.1, Type<=0) [RHS<=2]` | #19296, #19302, #19303, #19319, #19683 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #19297 `Ca <- (ID<=13, K<=1.1, Mg<=0.7, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #19310, #19696 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19693 `Ca <- (Al<=0.8, ID<=15, K<=1.1, Mg<=1.3, Na<=1.5, Si<=0.8) [RHS<=2]` | #19298, #19312, #19316, #19670, #19686, #19697, #19698 | sbilanciata × 7 |
| RHS=Ca, soglia 2 | #19687 `Ca <- (Al<=0.8, ID<=13, K<=0.5, Mg<=1.3, Na<=1.5, Si<=1.1) [RHS<=2]` | #19299, #19685, #21297 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20431 `Ca <- (ID<=9, K<=0.6, Mg<=1.3, Na<=1.4, Si<=1.3) [RHS<=2]` | #19300, #19301, #19304, #19318, #19688, #20421, #20427, #20429, #20430, #21298 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #19306 `Ca <- (ID<=15, K<=1.1, Mg<=1.5, Na<=1.5, Si<=0.4, Type<=0) [RHS<=2]` | #19694, #19695, #20628, #20629 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19321 `Ca <- (Al<=0, Na<=0.1, Type<=0) [RHS<=2]` | #20365, #20619 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19323 `Ca <- (Al<=0, K<=1.5, Na<=0.2, Type<=0) [RHS<=2]` | #19586 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19324 `Ca <- (Al<=0, K<=0.1, Na<=1.1, Type<=0) [RHS<=2]` | #19577, #19578, #19594, #21117, #21312, #21324, #21365, #21496, #21497 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19325 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #19585 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19615 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #19328, #19473, #19493, #19514, #19544, #19545, #19790, #19846, #19879, #19910, #19993, #20294, #20335, #20508, #20590, #20616, #20617, #20751, #20929, #21071, #21322, #21323, #21490, #21493, #21499 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19330 `Ca <- (Al<=0.1, Si<=0, Type<=0) [RHS<=2]` | #19787, #19933, #20968 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19333 `Ca <- (ID<=9, K<=0, Mg<=0, Si<=0.6) [RHS<=2]` | #19331, #20635 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19335 `Ca <- (ID<=3, K<=0, Mg<=0, Si<=1.1) [RHS<=2]` | #19656 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19339 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=1.5) [RHS<=2]` | #20854 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19769 `Ca <- (Al<=0.5, K<=0.8, Mg<=1.4, Na<=1.3, Si<=0.2) [RHS<=2]` | #19340, #19380, #19382, #19384, #19819, #19820, #19821, #19823, #19863, #20009, #20077, #20089, #20200, #20204, #20222, #20223, #20224, #20226, #20286, #20857, #21189 | condizione ridondante × 15; sbilanciata × 6 |
| RHS=Ca, soglia 2 | #19341 `Ca <- (Al<=1, Ba<=1, K<=0.3, Mg<=1.5, Si<=0) [RHS<=2]` | #19343, #19767, #19877, #19883, #20288, #20861, #20865, #20875, #20876, #21525, #21553, #21554 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20381 `Ca <- (Al<=0, K<=0.3, Mg<=1.5, Si<=0.7) [RHS<=2]` | #19342, #19356, #19870, #19936, #20320, #20386, #20387, #20836, #21537 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20373 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #19344, #19377, #19772, #19788, #20233, #20234, #20860, #20982, #21192, #21529 | condizione ridondante × 10 |
| RHS=Ca, soglia 2 | #20380 `Ca <- (Al<=0, K<=0.3, Mg<=1.4, Si<=1.1) [RHS<=2]` | #19345, #19349, #19354, #19355, #19357, #19796, #19834, #19858, #20715, #20766, #20978, #21358, #21538, #21556 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20389 `Ca <- (Al<=0, K<=0.3, Mg<=1.3, Si<=1.5) [RHS<=2]` | #19346, #19350, #19835, #19836, #19862, #19906, #19924, #19991, #19992, #20716, #21555 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #19347 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.9, Si<=1.4) [RHS<=2]` | #19348, #19352, #20100, #20724, #20866, #20873, #20963, #21257 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20775 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1) [RHS<=2]` | #19351, #20708, #20723 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20379 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.2, Si<=0) [RHS<=2]` | #19353, #19485, #19774, #19789, #19929, #20158, #20227, #20556, #20669, #20773, #20980, #21145, #21151, #21152, #21474, #21498 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 2 | #20567 `Ca <- (Ba<=0, Mg<=1.5, Na<=1.1, Si<=0) [RHS<=2]` | #19358, #19550, #20622, #20732, #20746, #20747, #20774, #20970, #21392 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19359 `Ca <- (Al<=1, Ba<=1, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #19729 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19360 `Ca <- (Al<=1.5, Ba<=0, K<=0.4, Mg<=0, Si<=0.2) [RHS<=2]` | #20623 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19546 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=0.9, Si<=1.1) [RHS<=2]` | #19362, #20081, #20095, #20596 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20664 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.9, Na<=1.5, Si<=0.6) [RHS<=2]` | #19363, #19373, #19507, #20026, #20044, #20052, #20060, #20067, #20713, #21180, #21231 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19526 `Ca <- (Ba<=0, K<=0.4, Mg<=1.3, Na<=0.9, Si<=0.7) [RHS<=2]` | #19364, #19525, #20742 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20681 `Ca <- (Al<=0.5, Ba<=1, Mg<=0, Na<=1.5, Si<=0.7) [RHS<=2]` | #19365, #19367, #20068, #20069, #21182, #21194, #21195, #21197, #21198, #21199, #21200, #21249 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #20099 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.5, Na<=0.9, Si<=1.1) [RHS<=2]` | #19368, #19369, #19370, #19372 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21183 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.5, Na<=0.9, Si<=0.8, Type<=3) [RHS<=2]` | #19371 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19509 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=1, Si<=0.6) [RHS<=2]` | #19374, #19375, #19379, #20059 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19556 `Ca <- (Ba<=0, K<=0, Mg<=1.4, Na<=1.3, Si<=1.1) [RHS<=2]` | #19378, #19519, #19537, #19538, #19561, #20051, #20062, #20084, #20088, #20096, #20101, #20102, #20109, #20587, #20588, #20592, #21335, #21432 | condizione ridondante × 13; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #20071 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.5, Si<=0.7) [RHS<=2]` | #19381 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20770 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #19383, #19387, #19822, #20079, #20225, #20235, #20290, #20730, #20733, #20734, #20745, #20966, #21536 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #20377 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=2]` | #19385, #20219, #21215 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20372 `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #19386, #19771, #19780, #19782, #20012, #20025, #20212, #20729, #21191, #21221, #21528 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #20677 `Ca <- (Al<=1, Ba<=0, Mg<=0.5, Na<=1.3, Si<=1) [RHS<=2]` | #19388, #20028, #20033, #20036, #20091, #20094, #20673, #20686, #20687, #21209, #21210, #21240, #21241 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20750 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=1.3, Si<=1.3) [RHS<=2]` | #19389, #20021, #20034, #20092, #20105, #20710 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20159 `Ca <- (K<=0.8, Mg<=0.6, Na<=1.3, Si<=1.2, Type<=0) [RHS<=2]` | #19390, #19950, #19952, #20124, #20125, #20138, #20140, #20189, #20190, #20191, #20243, #20244, #20252, #20263, #20278, #20279, #20309, #20314, #20315, #20317, #20318, #20574, #20589, #20594 | condizione ridondante × 18; sbilanciata × 6 |
| RHS=Ca, soglia 2 | #21349 `Ca <- (Al<=0.4, Ba<=1, K<=1.1, Mg<=0.2, Na<=0.9, Type<=5) [RHS<=2]` | #19391 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20065 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.5, Si<=0.4) [RHS<=2]` | #19392, #20030 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20711 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=1.5, Si<=0.7) [RHS<=2]` | #19393, #20725 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21184 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.7, Na<=1.5, Si<=0.7, Type<=3) [RHS<=2]` | #19394 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19847 `Ca <- (Al<=0.8, K<=0.8, Mg<=0.7, Na<=0.3, Si<=1.1) [RHS<=2]` | #19395, #19839, #19840, #19841, #19843, #19848, #19849, #19850, #20015, #20206, #20295, #20296, #20297, #20298, #20312, #21246 | condizione ridondante × 9; sbilanciata × 7 |
| RHS=Ca, soglia 2 | #19472 `Ca <- (Ba<=0, Mg<=0.1, Na<=1.3, Si<=1.4, Type<=0) [RHS<=2]` | #19396, #20597, #21255, #21256 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21269 `Ca <- (ID<=9, K<=1.3, Na<=0.4, Si<=0.2) [RHS<=2]` | #19397, #19406, #19407, #19408, #20529, #20532, #20960, #21267 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20176 `Ca <- (ID<=15, K<=0, Na<=1.4, Si<=0.8, Type<=0) [RHS<=2]` | #19399, #20179 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21408 `Ca <- (Al<=0.8, ID<=15, K<=0, Si<=0.3) [RHS<=2]` | #19401, #19448, #20942 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19446 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #19404, #19422, #19433, #21470 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #19405 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Na<=1.2, Si<=0.2) [RHS<=2]` | #19708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20893 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #19409 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19412 `Ca <- (Al<=1.1, ID<=11, K<=0.1, Na<=0.8, Si<=0.8) [RHS<=2]` | #19410, #19424 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21262 `Ca <- (ID<=9, K<=0.1, Na<=0.6, Si<=1) [RHS<=2]` | #19411 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19413 `Ca <- (Al<=1.1, ID<=15, K<=0, Na<=1.1, Si<=1) [RHS<=2]` | #19440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19414 `Ca <- (Al<=1.1, ID<=7, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #20944 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20890 `Ca <- (Al<=0.4, ID<=14, K<=0.1, Na<=0.1) [RHS<=2]` | #19417 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19622 `Ca <- (Al<=0, ID<=15, Mg<=1.3, Na<=1.5) [RHS<=2]` | #19418, #19442, #19443, #19731, #20442, #20884, #21005, #21464, #21473 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19423 `Ca <- (Al<=0.4, ID<=15, K<=0, Na<=1.4, Si<=1.4) [RHS<=2]` | #19724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19426 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Na<=0.3, Si<=0.9) [RHS<=2]` | #20952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19427 `Ca <- (Al<=1.3, ID<=15, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=2]` | #20949 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21260 `Ca <- (ID<=10, K<=0.1, Na<=1.4, Si<=0.3) [RHS<=2]` | #19428, #21406 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21274 `Ca <- (ID<=13, K<=0.1, Na<=1.4, Si<=0.1) [RHS<=2]` | #19431, #21400, #21409 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19432 `Ca <- (Al<=0.1, ID<=9, K<=1.5, Na<=0.5, Si<=0.5) [RHS<=2]` | #20441 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21276 `Ca <- (ID<=9, K<=1.3, Na<=0.2, Si<=0.3) [RHS<=2]` | #19435, #20940 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21278 `Ca <- (ID<=3, K<=0.1, Na<=1.4, Si<=1) [RHS<=2]` | #19438, #19447, #20175 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21407 `Ca <- (Al<=0.2, ID<=10, K<=0.1, Si<=0.4) [RHS<=2]` | #19439 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21416 `Ca <- (Al<=0.1, ID<=4, K<=0.1, Si<=1.5) [RHS<=2]` | #19441 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21265 `Ca <- (ID<=2, K<=0.1, Na<=1.4, Si<=1.5) [RHS<=2]` | #19444, #19673, #20177 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21264 `Ca <- (ID<=6, K<=0, Na<=1.4, Si<=1) [RHS<=2]` | #19445, #20178 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19941 `Ca <- (Al<=0.7, Mg<=1.5, Na<=0.1, Si<=0.6, Type<=0) [RHS<=2]` | #19449, #20120 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19450 `Ca <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.6, Type<=0) [RHS<=2]` | #20157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21355 `Ca <- (Al<=0.7, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #19451, #19470, #19942, #19943, #19944, #20325, #21357, #21427, #21546 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20130 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2, Si<=0.6, Type<=0) [RHS<=2]` | #19452, #19921, #20118 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20121 `Ca <- (K<=1.2, Mg<=0, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #19453, #19920, #19967, #20123, #20188 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19454 `Ca <- (Ba<=0, Mg<=0.7, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #21225, #21226, #21227, #21242, #21253 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19512 `Ca <- (Ba<=1, K<=1, Mg<=1.5, Na<=0.2, Si<=0.4) [RHS<=2]` | #19455, #20184, #20581 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19456 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #20267, #21230 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20572 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.2) [RHS<=2]` | #19457, #19462, #19534, #20334, #20336, #20575, #20701, #20727, #20765, #20920, #21201, #21222, #21339, #21437 | condizione ridondante × 14 |
| RHS=Ca, soglia 2 | #19469 `Ca <- (Ba<=0, Mg<=0, Na<=1.5, Si<=1, Type<=2) [RHS<=2]` | #19458, #19459, #19521, #20709, #21203, #21204 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19484 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.5, Si<=0.2, Type<=0) [RHS<=2]` | #19460, #19976 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19476 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=1.4, Type<=0) [RHS<=2]` | #19461, #19477, #19479, #21251, #21252, #21254 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20552 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #19463, #19757, #20695 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19501 `Ca <- (Ba<=1, K<=1.3, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=2]` | #19464, #19792 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19881 `Ca <- (Al<=0.6, K<=1, Mg<=0.6, Na<=0.2, Si<=1.4) [RHS<=2]` | #19467, #19495, #19837, #19900, #20579, #21237, #21238 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20840 `Ca <- (K<=1.3, Na<=0.5, Si<=0, Type<=1) [RHS<=2]` | #19468, #19590, #19884, #19928, #19939, #20128, #20289, #20907, #20962, #20969, #20971, #20972, #21147, #21361, #21552 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21425 `Ca <- (Ba<=1, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=2]` | #19471, #19489, #19945, #20136, #20322, #21354 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19474 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #20153 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19960 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.2, Si<=1.3, Type<=0) [RHS<=2]` | #19475, #19478, #19956, #19961, #19980, #20146, #20150 | sbilanciata × 7 |
| RHS=Ca, soglia 2 | #20563 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.2, Si<=1.4) [RHS<=2]` | #19480, #19510, #19554, #19890, #20259, #20726, #21236 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19481 `Ca <- (Ba<=0, Mg<=0.1, Na<=1, Si<=1.4, Type<=1) [RHS<=2]` | #20337, #20593, #20922, #21340, #21342, #21343, #21345, #21439 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20566 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #19482, #19487, #19542, #19547, #20273, #20739 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19483 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.5, Si<=1, Type<=0) [RHS<=2]` | #20328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19979 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.1, Si<=1.5, Type<=0) [RHS<=2]` | #19486, #20160 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19488 `Ca <- (Ba<=0, Mg<=0.4, Na<=1, Si<=1, Type<=2) [RHS<=2]` | #19491, #19513, #19557, #20591, #20595, #20704, #20743, #20756, #21233 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20749 `Ca <- (Al<=1.3, Ba<=0, Mg<=0.6, Na<=0.3, Si<=1) [RHS<=2]` | #19490, #19527, #19528, #19529, #19530, #19553, #19563, #20056, #20057, #20058, #20720, #20721, #20722 | sbilanciata × 10; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20550 `Ca <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.4) [RHS<=2]` | #19494, #19872, #20046, #20276 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19496 `Ca <- (Ba<=1, K<=1, Mg<=1.5, Na<=0.5, Si<=0.1) [RHS<=2]` | #19806 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19816 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.5, Na<=0.6, Si<=1.1) [RHS<=2]` | #19497, #19885, #20196, #20209 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19498 `Ca <- (Ba<=0, K<=0.3, Mg<=0.5, Na<=0.7, Si<=1.3) [RHS<=2]` | #19531, #20020, #20584 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19522 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=1.4, Si<=1) [RHS<=2]` | #19499, #19500, #20019, #20022, #20023, #20045, #20103, #20583 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21500 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=0.3) [RHS<=2]` | #19502, #19886, #19887, #19983, #21477 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19800 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #19503, #20694 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20516 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #19505, #20408, #20509, #21434, #21435 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19508 `Ca <- (Ba<=0, K<=0.5, Mg<=1.5, Na<=1, Si<=0.4) [RHS<=2]` | #20040 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19793 `Ca <- (Al<=1.3, K<=1.1, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=2]` | #19511, #19555, #19791, #19797, #19875, #20299, #20580, #20691 | sbilanciata × 5; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20717 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.2, Si<=1.5) [RHS<=2]` | #19516, #19533, #19842, #20037 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20409 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #19517, #20921, #21341, #21436, #21440, #21451 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19518 `Ca <- (Ba<=0, K<=0.1, Mg<=0.7, Na<=1, Si<=1.3) [RHS<=2]` | #20035, #20082, #20106, #20107, #20585 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20558 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=1) [RHS<=2]` | #19520, #19535, #20703 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21429 `Ca <- (Ba<=0, Mg<=0, Si<=0.3, Type<=2) [RHS<=2]` | #19523, #20668, #20753 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19524 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=1.5, Si<=0.6) [RHS<=2]` | #20104 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19532 `Ca <- (Ba<=0, K<=0.8, Mg<=0.7, Na<=1, Si<=0.7) [RHS<=2]` | #19548, #20078, #20085, #20087, #20706, #20707, #20741, #20744, #21223, #21235 | sbilanciata × 5; condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21449 `Ca <- (Al<=0.5, Ba<=0, K<=1.5, Mg<=0.2, Na<=0.5) [RHS<=2]` | #19536, #19895 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19539 `Ca <- (Ba<=0, K<=0, Mg<=1.4, Na<=1.4, Si<=0.2) [RHS<=2]` | #19549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19825 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.5, Na<=0.4, Si<=1.1) [RHS<=2]` | #19540, #19826, #20018 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20565 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #19541, #20736, #20740 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20559 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #19543, #20086, #20738, #20757, #21234 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20568 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=2]` | #19551, #20055, #20080, #20755 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20514 `Ca <- (Al<=0.5, K<=1, Mg<=0.5, Na<=0.1) [RHS<=2]` | #19552, #19880, #19905, #19978, #19981, #19982, #20576, #21318 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19558 `Ca <- (Ba<=0, K<=1.5, Mg<=0.1, Na<=0.4, Si<=1.5) [RHS<=2]` | #20700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20414 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.4) [RHS<=2]` | #19559, #20008, #20856, #20867, #21445, #21447 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #20515 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #19562, #20919, #20923, #21112, #21114, #21450 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19828 `Ca <- (Al<=0.8, K<=0, Mg<=0.9, Na<=1.5, Si<=0.3) [RHS<=2]` | #19569, #19766, #19865, #19866, #20302, #21530, #21540 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20938 `Ca <- (K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #19571, #19572, #19576, #19768, #19775, #19930, #19931, #20364, #20481, #20984, #21258, #21367 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #20355 `Ca <- (Al<=0.8, Na<=0.5, Si<=0, Type<=0) [RHS<=2]` | #19579, #19817, #19878, #19940, #19994, #20361, #20362, #20403, #20973 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #19580 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #19583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20829 `Ca <- (Al<=0.4, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #19581, #20830 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19588 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5, Type<=2) [RHS<=2]` | #19593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20479 `Ca <- (Al<=0, K<=0.1, Si<=0.6, Type<=0) [RHS<=2]` | #19595 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20382 `Ca <- (Al<=0, K<=0, Mg<=1.5, Si<=1.5) [RHS<=2]` | #19596, #19907, #20478, #20826, #20833 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20832 `Ca <- (Al<=0.2, K<=0, Na<=0.1, Si<=0.9) [RHS<=2]` | #19597 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20476 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #19598 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19599 `Ca <- (Al<=0.4, K<=0, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #19601 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20477 `Ca <- (Al<=0.2, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #19600, #21541 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20463 `Ca <- (Ba<=0, ID<=12, Mg<=0.9, Na<=1.4, Si<=1.3) [RHS<=2]` | #19609, #19610, #19612, #20461, #20465 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19620 `Ca <- (Al<=0.7, ID<=15, Mg<=0, Na<=0.4) [RHS<=2]` | #19707, #20988, #20996 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19624 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=2]` | #20455, #20784, #20994, #21007, #21074, #21081 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #19625 `Ca <- (Al<=0.5, ID<=15, Mg<=0.3, Na<=1) [RHS<=2]` | #20995, #21008, #21080 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21386 `Ca <- (Al<=0.1, ID<=13, Mg<=0.8, Si<=1.5) [RHS<=2]` | #19626, #19725, #19734, #21021, #21388 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19627 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Na<=1) [RHS<=2]` | #20798, #21003, #21013, #21020, #21162 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19629 `Ca <- (Al<=0.8, ID<=4, Mg<=1.5, Na<=0.2) [RHS<=2]` | #20452, #20790 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19630 `Ca <- (Al<=0.5, ID<=8, Mg<=1.3, Na<=0.3) [RHS<=2]` | #20651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19634 `Ca <- (Al<=0.5, ID<=13, Mg<=0.7, Na<=0.5) [RHS<=2]` | #19633, #21011, #21015, #21161, #21163, #21170 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19636 `Ca <- (Al<=0.1, ID<=8, Mg<=1.3, Na<=1) [RHS<=2]` | #20885, #21039 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19637 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.3) [RHS<=2]` | #21463 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19638 `Ca <- (Al<=0.5, ID<=6, Mg<=0.9, Na<=1) [RHS<=2]` | #20650, #21028, #21167 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19639 `Ca <- (Al<=0.5, ID<=10, Mg<=0.7, Na<=0.7) [RHS<=2]` | #21029, #21168 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19640 `Ca <- (Al<=0.5, ID<=10, Mg<=0.4, Na<=1) [RHS<=2]` | #21030 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19641 `Ca <- (Al<=0.3, ID<=10, Mg<=0.7, Na<=1) [RHS<=2]` | #21018, #21031, #21169 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19645 `Ca <- (Al<=0.8, ID<=7, Mg<=1.5, Na<=0.1) [RHS<=2]` | #20642 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19647 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #21022, #21038, #21172 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19651 `Ca <- (Al<=0.5, ID<=2, Mg<=1, Na<=1.3) [RHS<=2]` | #20637, #20645 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19652 `Ca <- (Al<=0.3, ID<=2, Mg<=1, Na<=1.5) [RHS<=2]` | #20820, #20894, #20898 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19747 `Ca <- (Al<=0.7, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #19654 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20835 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #19658 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20474 `Ca <- (Ba<=1, ID<=15, Mg<=0.7, Na<=0.1, Si<=1.4) [RHS<=2]` | #19661, #20991 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20170 `Ca <- (ID<=15, K<=0.1, Na<=0.8, Si<=1, Type<=0) [RHS<=2]` | #19666, #19667, #20437, #21287 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21000 `Ca <- (Al<=0.8, ID<=14, K<=0.1, Mg<=1.5, Na<=1) [RHS<=2]` | #19668, #20781, #21001, #21002 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21421 `Ca <- (Ba<=1, ID<=15, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=2]` | #19669, #19672, #19674, #20451, #21289, #21520 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20644 `Ca <- (ID<=9, K<=0.1, Mg<=1.5, Na<=1) [RHS<=2]` | #19671, #20428, #20435 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21036 `Ca <- (Al<=1.3, ID<=15, K<=0, Mg<=0.2, Na<=1.4) [RHS<=2]` | #19692, #21308 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21380 `Ca <- (Al<=0.5, ID<=15, Mg<=0.9, Si<=0.1) [RHS<=2]` | #19704, #20425, #21372 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21377 `Ca <- (Al<=0.5, ID<=2, Mg<=1.5, Si<=0.4) [RHS<=2]` | #19706, #21414, #21563 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21384 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Si<=0.4) [RHS<=2]` | #19711, #21379 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21389 `Ca <- (Al<=0.2, ID<=8, Mg<=0.9, Si<=0.4) [RHS<=2]` | #19713 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19714 `Ca <- (Al<=0.8, ID<=9, K<=1.5, Mg<=1.5, Si<=0.1) [RHS<=2]` | #21519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21402 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Si<=1.1) [RHS<=2]` | #19716 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19719 `Ca <- (Al<=0.1, ID<=6, K<=1.5, Mg<=1.5, Si<=0.8) [RHS<=2]` | #19722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19738 `Ca <- (Al<=0.4, Ba<=0, ID<=15, K<=0.1, Na<=1.2, Si<=0.3) [RHS<=2]` | #21174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19743 `Ca <- (Al<=0.1, ID<=4, Si<=0.5, Type<=0) [RHS<=2]` | #20494, #20939, #21397 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19752 `Ca <- (Al<=0.7, K<=1.3, Mg<=0, Na<=0.4, Si<=1.5) [RHS<=2]` | #19999, #20659, #20666, #20676, #21097 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20527 `Ca <- (Al<=0.5, K<=1.3, Mg<=0, Na<=0.6) [RHS<=2]` | #19753, #19755, #20326, #20333, #20346, #20660, #20662, #21455 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #19754 `Ca <- (Al<=0.7, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #19758, #20001 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21478 `Ca <- (Al<=0, Mg<=1.3, Na<=0.6, Si<=1.2) [RHS<=2]` | #19756, #21111 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19759 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.2, Na<=0.6, Si<=1.4) [RHS<=2]` | #19891, #20075, #20260, #20261 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19908 `Ca <- (Al<=1.3, K<=0, Mg<=0.3, Na<=0.3, Si<=1.5) [RHS<=2]` | #19760, #20003, #21135 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19762 `Ca <- (Al<=1.3, K<=0, Mg<=0, Na<=1.5, Si<=0.3) [RHS<=2]` | #19765 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19763 `Ca <- (Al<=1.1, K<=0, Mg<=1.5, Na<=0.6, Si<=1.1) [RHS<=2]` | #20006, #20858, #20869 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19770 `Ca <- (Al<=1.1, K<=0.8, Mg<=0.2, Na<=1.4, Si<=0.2) [RHS<=2]` | #19803, #20221, #20236, #21190 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20374 `Ca <- (Al<=0.8, K<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #19773, #19882 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19783 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.3, Na<=0.9, Si<=0.3) [RHS<=2]` | #19777, #19861, #19874, #20010, #20066, #20201, #20202, #20205, #20300, #21193, #21205 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19778 `Ca <- (Al<=0.5, K<=0.2, Mg<=1.3, Na<=1.3, Si<=0.3) [RHS<=2]` | #20011, #20301, #20859, #20868, #21526 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21368 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #19779, #19784, #19860, #19864, #20024, #20203, #20211, #21206, #21533, #21535, #21549 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #19781 `Ca <- (Al<=0.3, K<=0, Mg<=1.5, Na<=1.3, Si<=0.3) [RHS<=2]` | #19867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21550 `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Si<=0.3, Type<=3) [RHS<=2]` | #19785, #20014, #20061, #20213, #21532 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20384 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.9, Si<=0.3) [RHS<=2]` | #19786, #19925, #19938, #20027, #20214, #20370, #21207, #21359 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21487 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #19794, #19971 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19795 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #20690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19809 `Ca <- (Al<=1.3, K<=1.1, Mg<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #19798, #20218, #20692 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19799 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #20063 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20371 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #19801, #20776 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20657 `Ca <- (Al<=0.8, Ba<=2, Mg<=0.1, Na<=1.4, Si<=0.1) [RHS<=2]` | #19802, #19893, #20696, #20698 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #19804 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=2]` | #20230, #21220 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20656 `Ca <- (Al<=0.7, Ba<=2, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #19808, #20658, #20758 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19854 `Ca <- (Al<=0.7, K<=1, Mg<=0.5, Na<=0.6, Si<=1.1) [RHS<=2]` | #19810, #19838, #19888, #20207, #20208, #20210, #20216, #20271, #20272, #20274, #20275, #20303, #21208 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20510 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #19811, #20262, #20522, #21101, #21102, #21106, #21119 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19812 `Ca <- (Al<=1.3, K<=1, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=2]` | #20217, #21245 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19832 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.3, Na<=0.6, Si<=0.6) [RHS<=2]` | #19813, #19830 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19923 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.6, Si<=0.7, Type<=3) [RHS<=2]` | #19814, #20198, #20258 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19815 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.5, Na<=0.6, Si<=0.4) [RHS<=2]` | #20197, #20199 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19902 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #19818, #20016, #20017, #20305 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19827 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.2, Na<=1.5, Si<=0.3) [RHS<=2]` | #20031, #20863, #20975, #21527 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20388 `Ca <- (Al<=0.9, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #19829, #21557 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19831 `Ca <- (Al<=0.3, K<=1, Mg<=1.3, Na<=0.6, Si<=0.7) [RHS<=2]` | #19855 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19964 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.3, Si<=1.5, Type<=3) [RHS<=2]` | #19833, #20053, #20255, #20714 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19845 `Ca <- (Al<=0.3, K<=0.5, Mg<=1.3, Na<=0.3, Si<=1.5) [RHS<=2]` | #19844, #20718, #20719 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19851 `Ca <- (Al<=0.1, K<=1, Mg<=0.8, Na<=0.6, Si<=1.4) [RHS<=2]` | #19852, #19853, #19903, #19904, #19927, #19966, #20306, #21186 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20383 `Ca <- (Al<=0.3, K<=0, Mg<=1.5, Si<=0.1) [RHS<=2]` | #19856, #19859, #20385 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19857 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=1.4, Si<=0.1) [RHS<=2]` | #19892, #20220, #20228, #20229, #20231, #21188, #21216 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19868 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=2]` | #20073, #20268 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19869 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #20074, #20269 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21503 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #19871 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21534 `Ca <- (Al<=0.8, K<=1.3, Mg<=0.7, Si<=0.3, Type<=1) [RHS<=2]` | #19873, #20283, #20284, #20285, #20287, #20291, #20292, #20293, #20964 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20526 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #19889, #20098, #20350, #21118 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19894 `Ca <- (Al<=0.9, K<=1, Mg<=1.3, Na<=0.3, Si<=0.6) [RHS<=2]` | #21248 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19898 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.3, Na<=0.4, Si<=0.6) [RHS<=2]` | #19896, #19897, #19901, #20093, #20270, #20304 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20613 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #19909, #21485 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19968 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1.3, Si<=0.1, Type<=4) [RHS<=2]` | #19912, #19969, #19970, #20321 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21369 `Ca <- (Al<=0.1, Mg<=1.5, Si<=0.2, Type<=1) [RHS<=2]` | #19913, #19937, #19995, #21479 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20135 `Ca <- (K<=0.5, Mg<=0.9, Na<=1.3, Si<=0.6, Type<=0) [RHS<=2]` | #19922, #20142, #20144 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20549 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=0.6) [RHS<=2]` | #19932, #20562 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20767 `Ca <- (Al<=0, Ba<=0, Mg<=1.5, Si<=0.2) [RHS<=2]` | #19934, #20731, #20825, #20967 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19955 `Ca <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=1.3, Type<=4) [RHS<=2]` | #19935, #20054, #20760 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19946 `Ca <- (Al<=0.5, Mg<=0.9, Na<=1.3, Si<=1.1, Type<=0) [RHS<=2]` | #19948, #20245, #20247, #20248, #20249, #20277 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19947 `Ca <- (Al<=0.3, Mg<=1, Na<=1.5, Si<=1.1, Type<=0) [RHS<=2]` | #19959, #20246, #20251, #21185 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19958 `Ca <- (Al<=0.2, Mg<=0.9, Na<=1.5, Si<=1.3, Type<=0) [RHS<=2]` | #19953, #20237, #20256, #20257, #20308 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19954 `Ca <- (Al<=0.2, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=2]` | #19962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21062 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=2]` | #19957, #20250, #21108 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19963 `Ca <- (Al<=0.2, Mg<=0.8, Na<=0.4, Si<=1.5, Type<=0) [RHS<=2]` | #19984, #20307 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21315 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #19965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19977 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #19972, #20152, #20154 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19974 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #19973, #19975 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20555 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #19988, #20129, #21146, #21150, #21476 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21310 `Ca <- (Al<=0.7, Mg<=0, Na<=0.4, Type<=0) [RHS<=2]` | #19997, #20186 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21475 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.6) [RHS<=2]` | #19998, #20688 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20002 `Ca <- (Al<=0.8, Ba<=1, K<=1.1, Mg<=0.1, Na<=1.5, Si<=0.4) [RHS<=2]` | #20000, #21214 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20004 `Ca <- (Al<=1.2, Ba<=1, K<=0, Mg<=0, Na<=1.5, Si<=0.7) [RHS<=2]` | #20853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21524 `Ca <- (Al<=1.3, K<=0.4, Mg<=0, Si<=0.3, Type<=1) [RHS<=2]` | #20005, #20239, #20852, #20981 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20007 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=1.5, Na<=1.5, Si<=0.7) [RHS<=2]` | #20013, #20855 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21250 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.2, Na<=1.5, Si<=0.7, Type<=4) [RHS<=2]` | #20029, #20076, #21211 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20712 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=1, Si<=0.7) [RHS<=2]` | #20038, #20042, #21229 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20050 `Ca <- (Al<=0.4, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.5, Si<=1) [RHS<=2]` | #20041, #20043, #20049, #20072, #20083 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #20048 `Ca <- (Al<=1.5, Ba<=1, K<=0.1, Mg<=1.5, Na<=0.3, Si<=0.5) [RHS<=2]` | #20195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20979 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.3, Si<=0.4, Type<=2) [RHS<=2]` | #20064, #20862, #20864, #20870, #20874, #20974 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20070 `Ca <- (Al<=0.8, Ba<=1, K<=1.1, Mg<=0, Na<=1.5, Si<=0.6) [RHS<=2]` | #21196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20090 `Ca <- (Al<=0.9, Ba<=0, K<=0.9, Mg<=0.2, Na<=1.3, Si<=1.4) [RHS<=2]` | #21239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20097 `Ca <- (Al<=0.8, Ba<=1, K<=1.1, Mg<=0.2, Na<=0.7, Si<=0.6) [RHS<=2]` | #21232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21453 `Ca <- (Al<=0.4, Ba<=1, K<=1.1, Mg<=0.1, Na<=0.9) [RHS<=2]` | #20108, #21344 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20110 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Na<=0.7, Si<=1.1) [RHS<=2]` | #20116, #20395, #20396, #20602, #21505 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #20400 `Ca <- (Al<=0.8, Fe<=0, ID<=2, Si<=0.2) [RHS<=2]` | #20112, #20393 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20402 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #20114, #20779 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21366 `Ca <- (Al<=0.7, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #20119, #20185, #20621, #20626, #20851, #21428, #21551 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20162 `Ca <- (K<=0.8, Mg<=0.5, Na<=1, Si<=1.4, Type<=0) [RHS<=2]` | #20122, #20147, #20148, #20151, #20187, #20310, #20311 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20126 `Ca <- (K<=1.2, Mg<=0, Na<=1.5, Si<=0.4, Type<=0) [RHS<=2]` | #21224 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20133 `Ca <- (K<=0.1, Mg<=1.5, Na<=1.5, Si<=0.6, Type<=0) [RHS<=2]` | #20131, #20282 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20134 `Ca <- (K<=0.5, Mg<=1.5, Na<=1, Si<=0.4, Type<=0) [RHS<=2]` | #20132, #20137, #20192, #20193 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20848 `Ca <- (K<=0, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #20139, #20141, #20319, #20849, #21129 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20155 `Ca <- (K<=0.4, Mg<=0.9, Na<=0.9, Si<=1.5, Type<=0) [RHS<=2]` | #20143, #20145, #20156, #20253, #20254, #20264, #20265, #20266 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20149 `Ca <- (K<=0.4, Mg<=0.7, Na<=1, Si<=1.5, Type<=0) [RHS<=2]` | #20316, #21127 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20161 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.9, Si<=1.5, Type<=0) [RHS<=2]` | #20280, #20281, #21110, #21130 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21066 `Ca <- (K<=0.9, Mg<=0.1, Na<=0.7, Type<=0) [RHS<=2]` | #20163, #21067, #21126, #21139 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20167 `Ca <- (ID<=15, K<=0.2, Na<=0.4, Si<=0.1, Type<=1) [RHS<=2]` | #20164, #20169 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20531 `Ca <- (Al<=0.8, ID<=12, Na<=0.4, Si<=0.1, Type<=0) [RHS<=2]` | #20165, #20535 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20166 `Ca <- (ID<=12, K<=1.3, Na<=0.4, Si<=0.2, Type<=0) [RHS<=2]` | #20172, #20530, #20533, #20543 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20173 `Ca <- (ID<=10, K<=1.3, Na<=0.2, Si<=0.3, Type<=1) [RHS<=2]` | #20416, #20609 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20174 `Ca <- (ID<=12, K<=1.3, Na<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #20542 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20180 `Ca <- (ID<=15, K<=0.1, Na<=1.4, Si<=0.6, Type<=0) [RHS<=2]` | #20436, #20438 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20215 `Ca <- (Al<=0.3, K<=1.3, Mg<=1.3, Na<=0.3, Si<=0.7, Type<=4) [RHS<=2]` | #21212 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20232 `Ca <- (Al<=0.3, K<=1.3, Mg<=1, Na<=1.4, Si<=0.1, Type<=4) [RHS<=2]` | #21187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20520 `Ca <- (Al<=0.5, K<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #20238, #20343, #21100, #21115, #21131, #21332, #21336, #21433 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #20242 `Ca <- (Al<=0.4, K<=0.1, Mg<=1.5, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #20240, #20241 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20323 `Ca <- (K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=2]` | #20324, #20625, #21356, #21523, #21539, #21545, #21547 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21060 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #20327, #20917, #21136, #21313 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20329 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=0.9, Type<=3) [RHS<=2]` | #21213, #21350, #21443 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20331 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.3, Na<=1, Type<=4) [RHS<=2]` | #20586, #21346, #21347, #21438 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20348 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #20338, #20918 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20521 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #20344, #21125, #21132 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21319 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Type<=4) [RHS<=2]` | #20347, #20505, #20670, #20672, #21456, #21486 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20358 `Ca <- (Al<=0.5, Na<=0.9, Si<=0, Type<=0) [RHS<=2]` | #20375, #20841, #21492 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #20769 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #20378, #20965 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20405 `Ca <- (Ba<=0, Na<=0.5, Si<=0, Type<=1) [RHS<=2]` | #20554, #20627, #20748, #21426 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20407 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=2]` | #21457 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20418 `Ca <- (ID<=9, K<=1.1, Mg<=1, Na<=0.8, Si<=1.3) [RHS<=2]` | #20420, #20426, #20433 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20423 `Ca <- (ID<=10, K<=1.2, Mg<=1.5, Na<=1.4, Si<=0.3) [RHS<=2]` | #20424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21381 `Ca <- (Al<=0.8, ID<=5, Mg<=1.5, Si<=0.2) [RHS<=2]` | #20447 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20456 `Ca <- (Ba<=0, ID<=15, Mg<=0.6, Na<=0.8, Si<=1.4) [RHS<=2]` | #20457, #20785 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20817 `Ca <- (Al<=1.1, Ba<=0, ID<=13, Mg<=0.6, Na<=0.3) [RHS<=2]` | #20462, #20475, #21096 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20818 `Ca <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.4, Na<=0.3) [RHS<=2]` | #20469, #20812, #21095 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20483 `Ca <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #21507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21049 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #20486, #21266, #21396 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20488 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #20487, #21514 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20496 `Ca <- (Al<=0.8, ID<=2, Na<=0.2, Si<=0.5) [RHS<=2]` | #21282, #21512 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20497 `Ca <- (Al<=0.8, ID<=1, Na<=0.4, Si<=1.1) [RHS<=2]` | #21281, #21513 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20498 `Ca <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=2]` | #21515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21055 `Ca <- (Al<=0.1, ID<=3, Si<=1.4) [RHS<=2]` | #20500, #20891, #21412 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21054 `Ca <- (Al<=0.7, ID<=1, Si<=0.4) [RHS<=2]` | #20501, #21056 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20503 `Ca <- (Al<=0.6, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #20517, #21334, #21431, #21442 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20512 `Ca <- (Al<=0.4, K<=1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #20506, #21104, #21105, #21452 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20511 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #21103, #21113 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20518 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.5, Na<=0.1) [RHS<=2]` | #20519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20534 `Ca <- (Al<=0.4, ID<=13, Na<=0.5, Si<=0.1, Type<=0) [RHS<=2]` | #20537 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20544 `Ca <- (Ba<=0, ID<=12, Na<=0.4, Si<=0.2, Type<=1) [RHS<=2]` | #21394 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20551 `Ca <- (Ba<=0, Mg<=1.5, Na<=1, Si<=0.2) [RHS<=2]` | #20674, #20689, #20705, #20752, #21217, #21218, #21219 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #20553 `Ca <- (Ba<=0, Mg<=0, Na<=1.5, Si<=0.2) [RHS<=2]` | #20777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20607 `Ca <- (Ba<=0, ID<=15, K<=0.1, Na<=0.8, Si<=1, Type<=1) [RHS<=2]` | #20608 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20610 `Ca <- (Al<=0.7, Mg<=0, Na<=0.1) [RHS<=2]` | #20845 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20611 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #21320 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20636 `Ca <- (ID<=9, K<=0, Mg<=1.5, Na<=1.4) [RHS<=2]` | #21035, #21094 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20641 `Ca <- (ID<=7, K<=1.1, Mg<=1.3, Na<=0.4) [RHS<=2]` | #21037, #21171 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20648 `Ca <- (ID<=9, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=2]` | #20649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20661 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.6, Si<=0.3) [RHS<=2]` | #20667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21482 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #20679, #20684, #21480 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20682 `Ca <- (Al<=0.3, Ba<=1, Mg<=0.2, Na<=1.5, Si<=0.2) [RHS<=2]` | #20680, #20693, #20699, #20759 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20754 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=0.6, Si<=1.5) [RHS<=2]` | #20685, #20702 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20735 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=2]` | #21247 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20763 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=1.3, Si<=1.3) [RHS<=2]` | #21202 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20771 `Ca <- (Al<=0, Ba<=1, Mg<=0.2, Si<=0.8) [RHS<=2]` | #21481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20778 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #21504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20788 `Ca <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.1, Na<=0.8) [RHS<=2]` | #20795, #21076 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20789 `Ca <- (Al<=1.2, Ba<=0, ID<=2, Mg<=1.3, Na<=0.8) [RHS<=2]` | #20819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21166 `Ca <- (Al<=0.2, ID<=15, Mg<=1.3, Na<=0.3, Type<=0) [RHS<=2]` | #20791, #20803, #21019 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20796 `Ca <- (Al<=0.3, Ba<=0, ID<=14, Mg<=0.8, Na<=0.5) [RHS<=2]` | #20799, #20800 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20813 `Ca <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.2, Na<=0.5) [RHS<=2]` | #20797, #21092 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20802 `Ca <- (Al<=0.3, Ba<=0, ID<=8, Mg<=1.3, Na<=1) [RHS<=2]` | #20810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20808 `Ca <- (Al<=0.5, Ba<=0, ID<=10, Mg<=0.8, Na<=0.7) [RHS<=2]` | #20804, #20809 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20806 `Ca <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2, Na<=0.7) [RHS<=2]` | #21091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20807 `Ca <- (Al<=0.7, Ba<=0, ID<=6, Mg<=1.3, Na<=1) [RHS<=2]` | #20811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20837 `Ca <- (Ba<=1, ID<=15, K<=0, Na<=0.1) [RHS<=2]` | #20878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20838 `Ca <- (Ba<=1, ID<=12, K<=0.1, Na<=0.1) [RHS<=2]` | #20888 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20937 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #20850 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21243 `Ca <- (Al<=0.1, Ba<=1, Mg<=0.7, Na<=1.5, Si<=1.5, Type<=3) [RHS<=2]` | #20871, #20872, #21244 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20881 `Ca <- (Al<=0.4, ID<=15, K<=0, Na<=1.1) [RHS<=2]` | #21004 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21059 `Ca <- (K<=1.2, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #20916, #21311 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20924 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.6, Type<=2) [RHS<=2]` | #20926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20933 `Ca <- (ID<=1, K<=0.3, Si<=1.1, Type<=0) [RHS<=2]` | #21413, #21418 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20934 `Ca <- (ID<=3, K<=0, Si<=0.9, Type<=0) [RHS<=2]` | #21415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20935 `Ca <- (ID<=2, K<=0, Si<=1.1, Type<=0) [RHS<=2]` | #21417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21373 `Ca <- (Al<=0.8, ID<=4, Mg<=1.5, Si<=0.3) [RHS<=2]` | #20936, #21419 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20941 `Ca <- (Ba<=1, ID<=15, K<=0, Na<=0.6, Si<=1) [RHS<=2]` | #20959 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20943 `Ca <- (Ba<=0, ID<=15, K<=0, Na<=1.4, Si<=0.8) [RHS<=2]` | #20947, #20961 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20946 `Ca <- (Ba<=0, ID<=11, K<=0.1, Na<=0.8, Si<=0.8) [RHS<=2]` | #20945, #20950, #20955, #20956 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20976 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.3, Type<=3) [RHS<=2]` | #20977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21045 `Ca <- (Al<=1.3, ID<=15, K<=0.5, Mg<=0.6, Na<=0.3) [RHS<=2]` | #21024, #21043, #21044, #21089, #21090, #21302 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21061 `Ca <- (K<=1.1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #21068, #21122, #21138 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21064 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.6, Type<=0) [RHS<=2]` | #21063, #21128 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21069 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #21070, #21123, #21137 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21077 `Ca <- (Ba<=1, ID<=15, K<=0, Mg<=0, Na<=1.5) [RHS<=2]` | #21330 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21079 `Ca <- (Ba<=1, ID<=15, K<=0.1, Mg<=1.5, Na<=0.6) [RHS<=2]` | #21082 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21314 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #21099, #21120, #21121, #21140 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21109 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.3, Na<=1, Type<=0) [RHS<=2]` | #21124 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21290 `Ca <- (Ba<=0, ID<=15, K<=0.1, Mg<=1.5, Na<=1.4, Si<=1.1) [RHS<=2]` | #21178, #21309 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21259 `Ca <- (ID<=15, K<=0, Na<=1.4, Si<=0.1) [RHS<=2]` | #21277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21279 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #21280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21441 `Ca <- (Al<=0.8, Ba<=1, K<=0.1, Mg<=0.2, Na<=0.9) [RHS<=2]` | #21333, #21337, #21338, #21454 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21360 `Ca <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=2]` | #21542, #21543 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21362 `Ca <- (Al<=0.1, Mg<=1.3, Si<=1.2, Type<=0) [RHS<=2]` | #21363, #21364, #21544, #21548 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21465 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Na<=0.8, Type<=0) [RHS<=2]` | #21471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21517 `Ca <- (Al<=0.8, ID<=8, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=2]` | #21518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21567 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #22916 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21568 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #23207, #23633, #23759, #23760 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21570 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #23758 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21571 `Ca <- (Al<=0, Ba<=0, Mg<=0.7, Na<=0.1) [RHS<=1]` | #22059, #22060, #22573, #22919, #22922, #22924, #23205, #23561, #23768, #23779, #23780, #23783 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #23182 `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #21573, #21839 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21575 `Ca <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #21574, #21708, #21840, #21841, #22130, #22131 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22096 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #21577, #21596 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21578 `Ca <- (Al<=0.2, ID<=4, Mg<=1.5, Na<=0.3, Si<=0.5) [RHS<=1]` | #21716 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23122 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #21579, #21790, #21791, #22065, #23038, #23048, #23384 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21581 `Ca <- (Al<=0.4, ID<=13, Mg<=0.9, Na<=0.4, Si<=0.2) [RHS<=1]` | #21580, #21842, #22066, #22132 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21582 `Ca <- (Al<=0.5, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=1]` | #21627, #21843 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21583 `Ca <- (Al<=0.5, ID<=12, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #21844, #22093, #22187 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21584 `Ca <- (Al<=0.5, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #21845, #22068, #22242, #22955 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21585 `Ca <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #21820, #21848, #22188, #22223 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21586 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=0.4) [RHS<=1]` | #23494 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21587 `Ca <- (Al<=0.2, ID<=13, Mg<=1.3, Na<=0.3, Si<=0.3) [RHS<=1]` | #21629, #21853, #22255 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21660 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=1.5, Si<=0.1) [RHS<=1]` | #21590, #21616, #21664, #21675, #21685, #21715, #21766, #22070, #22254 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21591 `Ca <- (Al<=0.8, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #22991, #23059 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23135 `Ca <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.2) [RHS<=1]` | #21595, #21744, #22072, #22075, #23063, #23075 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #22097 `Ca <- (Al<=0, ID<=15, Mg<=0.6, Na<=0.5) [RHS<=1]` | #21597, #21688, #21714, #22102, #22141, #22156, #22282, #22340, #22356, #23270, #23369, #23417 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21604 `Ca <- (Al<=0.5, ID<=8, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #22184, #22996 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23166 `Ca <- (ID<=7, K<=0, Mg<=0, Na<=1.5) [RHS<=1]` | #21608, #21620, #22241, #23043, #23440 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22095 `Ca <- (K<=0, Na<=0, Type<=0) [RHS<=1]` | #21609, #21817, #21854, #21943, #22022, #22032, #22058, #22061, #22172, #22179, #22192, #22201, #22202, #22203, #22204, #22372, #22377, #22388, #22390, #22412, #22413, #22494, #22496, #22582, #22757, #22759, #22849, #22855, #22860, #22920, #23046, #23099, #23100, #23102, #23104, #23121, #23301, #23350, #23352, #23386, #23468, #23476, #23588, #23603, #23634, #23763, #23781 | condizione ridondante × 46; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23774 `Ca <- (Al<=0.7, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=1]` | #21610, #22010, #22580, #22736, #22755, #22758, #22859 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #21799 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #21611, #21691, #21700, #21861, #21912, #22103, #22104, #22315, #22987, #22993, #23033, #23065, #23129, #23178, #23186, #23281, #23436, #23442, #23456, #23457, #23462, #23582, #23585, #23800 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ca, soglia 1 | #22105 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #21612, #21693, #22111, #22129, #22285, #23041, #23045, #23095, #23097, #23429, #23444, #23488 | condizione ridondante × 12 |
| RHS=Ca, soglia 1 | #21615 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #21613, #21835, #22174, #22190 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21614 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #21849, #21850, #23049 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21617 `Ca <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #21851, #22194, #23050, #23060 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21618 `Ca <- (Al<=0.6, ID<=11, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=1]` | #21628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21619 `Ca <- (Al<=0.8, ID<=8, Mg<=0.4, Na<=0.2, Si<=0.3) [RHS<=1]` | #21625, #21626 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21621 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #23055 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21622 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=1]` | #22554, #22990, #23092 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21624 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Na<=0.2, Si<=0.3) [RHS<=1]` | #23088, #23091 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23701 `Ca <- (Al<=0.3, ID<=13, K<=0, Si<=0.2) [RHS<=1]` | #21630, #21907, #21911, #21929, #23703 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23706 `Ca <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.6) [RHS<=1]` | #21631, #21670, #21916, #22267 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21632 `Ca <- (Al<=0.2, ID<=11, K<=0, Si<=0.7, Type<=0) [RHS<=1]` | #22344, #22352, #23490, #23511 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23165 `Ca <- (ID<=8, K<=0.1, Si<=0) [RHS<=1]` | #21633, #21645, #21650, #21859, #21860, #21924, #21925, #21926, #21939, #21951, #21952, #22034, #22049, #22050, #22051, #22268, #22288, #22289, #22306, #22342, #22376, #22395, #22399, #22400, #22483, #22490, #22500, #22504, #22524, #22562, #22569, #22571, #22746, #22775, #22781, #22913, #22921, #22939, #22940, #22941, #23133, #23145, #23195, #23242, #23249, #23257, #23266, #23291, #23294, #23305, #23361, #23378, #23390, #23481, #23569, #23570, #23579, #23638, #23639, #23681, #23682, #23683, #23699, #23704, #23712, #23727, #23732, #23775, #23777, #23778, #23787, #23792, #23795, #23807, #23808, #23815, #23824 | condizione ridondante × 76; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21634 `Ca <- (Al<=0.1, ID<=11, K<=0, Si<=1.4, Type<=0) [RHS<=1]` | #22345, #22371, #23512 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23700 `Ca <- (Al<=0.3, ID<=10, K<=0, Si<=0.3) [RHS<=1]` | #21635, #21905, #22335 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21637 `Ca <- (Al<=0.3, ID<=13, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #21906, #21927, #22343 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23711 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #21639, #21946 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23715 `Ca <- (Al<=0.1, ID<=10, K<=0, Si<=1.2) [RHS<=1]` | #21642, #21955, #21962 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21643 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #21863, #22332, #22724, #22965, #23053, #23169, #23267, #23623, #23679, #23684, #23690, #23799 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #21647 `Ca <- (Ba<=0, ID<=7, Mg<=0, Si<=0.2) [RHS<=1]` | #21676, #21872, #23056, #23236, #23612, #23617, #23622, #23643, #23645, #23658, #23663, #23668 | condizione ridondante × 12 |
| RHS=Ca, soglia 1 | #21651 `Ca <- (Al<=0.2, Ba<=0, ID<=10, Mg<=1.3, Si<=0.4) [RHS<=1]` | #22082, #22083 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21683 `Ca <- (Al<=0.3, Ba<=0, ID<=15, Mg<=0.2, Si<=0.3) [RHS<=1]` | #21652, #23371, #23376, #23691 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21658 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.2, Si<=0.2) [RHS<=1]` | #21654, #21764, #21768, #23374 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21657 `Ca <- (Al<=0.1, Ba<=0, ID<=10, Mg<=0.9, Si<=1) [RHS<=1]` | #21655, #21656, #21665, #21673 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #21662 `Ca <- (Al<=0.1, Ba<=0, ID<=13, Mg<=0.3, Si<=1.5) [RHS<=1]` | #21661, #23367 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21667 `Ca <- (Al<=0.1, Ba<=0, ID<=15, Mg<=0.2, Si<=1) [RHS<=1]` | #23366, #23368, #23370 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22299 `Ca <- (Al<=0.1, ID<=7, K<=1.3, Mg<=1.3, Si<=0.8) [RHS<=1]` | #21672, #22298, #22300, #22302 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #21678 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=1, Si<=0.4) [RHS<=1]` | #23696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21679 `Ca <- (Al<=0.8, Ba<=0, ID<=1, Mg<=1.5, Si<=0.9) [RHS<=1]` | #21794, #23089, #23694 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21680 `Ca <- (Al<=0.7, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #21748, #21762, #21765, #23084 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21682 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=0.1, Si<=0.3) [RHS<=1]` | #21761, #21763, #21770 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21684 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Si<=0.3) [RHS<=1]` | #23052, #23085 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21686 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.2, Si<=0.4) [RHS<=1]` | #21741, #21746, #21747, #21760 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23273 `Ca <- (Al<=0.8, Ba<=0, ID<=1, Mg<=0.3, Na<=1.5) [RHS<=1]` | #21689, #23286, #23356, #23463, #23688, #23693 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21690 `Ca <- (ID<=10, K<=0, Mg<=0.4, Na<=1.5, Type<=0) [RHS<=1]` | #22139, #22244, #23418, #23425 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23180 `Ca <- (ID<=1, K<=0.8, Mg<=0.3, Na<=1.4) [RHS<=1]` | #21692, #21706, #22110, #22284, #22366, #22367, #22368, #23428, #23443, #23447, #23465, #23879, #23880, #23881 | condizione ridondante × 14 |
| RHS=Ca, soglia 1 | #21694 `Ca <- (ID<=4, K<=0.5, Mg<=0, Na<=1, Type<=0) [RHS<=1]` | #21828, #22236, #22995, #23431 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21695 `Ca <- (ID<=15, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #21822, #21830, #22237, #22239, #23421 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23174 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #21696, #23183 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23168 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=1.3) [RHS<=1]` | #21697, #22117, #22138, #22249, #22265, #22287, #22321, #22967, #22979, #23426, #23439 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #23175 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=1.1) [RHS<=1]` | #21698, #21699, #22983, #23025, #23171, #23176, #23177 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23179 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #21701, #23435 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22107 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #21702, #23181, #23489 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23445 `Ca <- (Al<=0.5, ID<=3, K<=1.3, Mg<=0.2, Na<=0.5) [RHS<=1]` | #21703, #23446 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21704 `Ca <- (ID<=15, K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #21705, #21809, #22135, #22136, #23514 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22963 `Ca <- (Fe<=0, ID<=1, K<=1.3, Na<=1.4, Si<=0.4) [RHS<=1]` | #21707, #22932, #22966, #23149 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23057 `Ca <- (Ba<=1, ID<=13, Mg<=0.7, Na<=0.2, Si<=0.2) [RHS<=1]` | #21709, #22186 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21712 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=1.3, Na<=1.5, Si<=0.4) [RHS<=1]` | #21740, #22091, #23375 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21717 `Ca <- (Al<=0.2, Ba<=0, ID<=7, Mg<=1.3, Na<=0.4, Si<=0.9) [RHS<=1]` | #21719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22069 `Ca <- (Ba<=0, ID<=15, Mg<=0.2, Na<=1.5, Si<=0.4, Type<=0) [RHS<=1]` | #21718, #23642, #23675, #23676 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23079 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #21720, #21754 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23066 `Ca <- (Ba<=0, ID<=15, Mg<=1.3, Na<=0.1, Si<=0.3) [RHS<=1]` | #21721, #21750, #23598 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21722 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.6, Na<=1.5, Si<=1.5) [RHS<=1]` | #23646, #23647, #23677 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21779 `Ca <- (Al<=0.2, Ba<=0, ID<=8, Mg<=0.9, Na<=0.7, Si<=1.5) [RHS<=1]` | #21723, #21773, #23607, #23611, #23670 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23269 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=1) [RHS<=1]` | #21724, #21725, #21726, #21781 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21728 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.7, Na<=1.5, Si<=1.1) [RHS<=1]` | #21727, #21729, #21730 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #21739 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=1, Na<=0.2, Si<=0.7) [RHS<=1]` | #21731, #22063 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21737 `Ca <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.2, Na<=1.5, Si<=1.5) [RHS<=1]` | #21759, #21777, #22235 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23082 `Ca <- (Ba<=0, ID<=3, Mg<=0.2, Na<=1.4, Si<=1) [RHS<=1]` | #21738 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21771 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #21742, #22086 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23081 `Ca <- (Ba<=0, ID<=4, Mg<=0.1, Na<=1.4, Si<=0.8) [RHS<=1]` | #21743, #21756 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23283 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.4, Na<=0.5) [RHS<=1]` | #21745, #23093 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23077 `Ca <- (Ba<=0, ID<=12, Mg<=1, Na<=0.2, Si<=0.3) [RHS<=1]` | #21749, #21752, #21769 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21751 `Ca <- (Al<=1.5, Ba<=1, ID<=15, Mg<=0, Na<=0.2, Si<=0.3) [RHS<=1]` | #22959 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23078 `Ca <- (Ba<=0, ID<=5, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #21753 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23080 `Ca <- (Ba<=0, ID<=6, Mg<=0.1, Na<=1.1, Si<=0.5) [RHS<=1]` | #21755, #21778 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22087 `Ca <- (Ba<=0, ID<=7, Mg<=0.6, Na<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #21772, #21774, #23608, #23669 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22080 `Ca <- (Ba<=0, ID<=6, Mg<=0.6, Na<=1.5, Si<=0.8, Type<=0) [RHS<=1]` | #21775, #23687 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21776 `Ca <- (Al<=0.3, Ba<=0, ID<=5, Mg<=0.9, Na<=1.5, Si<=1.1) [RHS<=1]` | #22232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23415 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=0.4, Na<=0.3) [RHS<=1]` | #21780, #22226, #22233 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23313 `Ca <- (Al<=0.3, Ba<=1, K<=0, Mg<=1.5, Si<=0.3, Type<=2) [RHS<=1]` | #21785, #22594 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22024 `Ca <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.3, Si<=0.6) [RHS<=1]` | #21786 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21787 `Ca <- (Al<=0.2, Ba<=0, K<=0, Na<=0.1, Si<=0.6, Type<=3) [RHS<=1]` | #21789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21855 `Ca <- (Al<=0, K<=0, Na<=0.3, Type<=0) [RHS<=1]` | #21788, #21868, #21896, #22035, #22046, #22054, #22056, #22933, #23108, #23831 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21795 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #22100, #23173, #23577 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21796 `Ca <- (Ba<=1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #23064 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21798 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #23185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22970 `Ca <- (ID<=3, K<=0.1, Mg<=1.5, Na<=1.4, Si<=0.9) [RHS<=1]` | #21800, #21802, #22972 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22994 `Ca <- (ID<=10, K<=0.3, Mg<=1.3, Na<=0.1, Si<=0.6) [RHS<=1]` | #21803, #22151 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21825 `Ca <- (ID<=5, K<=1.1, Mg<=0.9, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #21805, #21829, #22958, #23164 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21806 `Ca <- (ID<=6, K<=1.1, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #22182, #22243 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23019 `Ca <- (ID<=6, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #21807, #21808, #21816, #22216, #22221, #22977, #23152 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21813 `Ca <- (ID<=15, K<=0.4, Mg<=1, Na<=1.3, Si<=0.4, Type<=0) [RHS<=1]` | #21811, #21812, #21818, #21823 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21814 `Ca <- (ID<=15, K<=0.1, Mg<=1.3, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #22144 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21815 `Ca <- (ID<=15, K<=1.2, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #22163, #22957, #23162, #23163 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22997 `Ca <- (ID<=9, K<=0.3, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #21819, #21831, #22178, #22222, #22238 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22219 `Ca <- (Al<=0.9, ID<=8, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #21821, #22165 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22228 `Ca <- (Al<=0.3, ID<=7, K<=1.3, Mg<=1, Na<=1.5, Si<=0.5) [RHS<=1]` | #21824, #23154 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23504 `Ca <- (Al<=0.8, Ba<=1, ID<=15, K<=0.3, Mg<=0, Si<=0.3) [RHS<=1]` | #21826, #22956, #23160, #23644 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23011 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1.4, Si<=1.5) [RHS<=1]` | #21827, #22205, #23024 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21832 `Ca <- (ID<=15, K<=1.2, Mg<=0, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #22173, #22189, #22193 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21833 `Ca <- (ID<=15, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #21836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21834 `Ca <- (ID<=11, K<=1.3, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #22215, #23161 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23131 `Ca <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=1]` | #21846, #21847 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23054 `Ca <- (Ba<=0, ID<=8, Mg<=0.2, Na<=1.1, Si<=0.1) [RHS<=1]` | #21852 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21858 `Ca <- (ID<=7, K<=1.3, Mg<=0, Si<=0.2) [RHS<=1]` | #22171, #22259, #22982, #22984, #23021, #23022, #23587, #23589 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #21862 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #22319, #22988, #22989, #23621, #23624 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #21864 `Ca <- (ID<=2, K<=0.4, Mg<=0, Si<=0.4) [RHS<=1]` | #22323, #22971 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21866 `Ca <- (Al<=0, Ba<=1, K<=1.3, Mg<=0.2, Si<=0.7) [RHS<=1]` | #21877, #21878, #23321 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22264 `Ca <- (Al<=1.3, ID<=13, K<=0.3, Mg<=0, Si<=0.2) [RHS<=1]` | #21869, #22307, #23503 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21870 `Ca <- (Al<=1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0) [RHS<=1]` | #22392, #22394, #22604, #23316, #23810, #23859 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21871 `Ca <- (Al<=1, Ba<=1, K<=0, Mg<=0, Si<=0.2) [RHS<=1]` | #22592, #23340 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21873 `Ca <- (Al<=0.7, Ba<=1, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1]` | #21971, #22380, #22389, #22425, #22602, #22722, #23315 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #21885 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.3, Si<=1.5) [RHS<=1]` | #21874, #23737 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21875 `Ca <- (Al<=1, Ba<=1, K<=0.3, Mg<=0.7, Si<=0) [RHS<=1]` | #22396, #22397, #22430, #22513 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #22943 `Ca <- (Al<=0, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1]` | #21879, #21888, #22401, #22431, #22451, #22783, #22905, #23107, #23299, #23338, #23341, #23393, #23817, #23830 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23261 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=1) [RHS<=1]` | #21880, #21902, #23209, #23322, #23631, #23743, #23754 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22945 `Ca <- (Al<=0, K<=0.4, Mg<=1.3, Si<=0.4) [RHS<=1]` | #21881, #21894, #21900, #22443, #22458, #22824, #22833, #23343 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #21882 `Ca <- (Al<=0.1, Ba<=1, K<=0.2, Mg<=0.1, Si<=1.4) [RHS<=1]` | #23344 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22942 `Ca <- (Al<=0, K<=0.1, Mg<=1.3, Si<=0.5) [RHS<=1]` | #21883, #21886, #21895, #21897, #22441, #22442, #22444, #22459, #22605, #22635, #22708, #22714, #22780, #22822, #22823, #22944, #23339 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21884 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #22609, #22610, #23319, #23327, #23540, #23549 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #21889 `Ca <- (Al<=0.4, Ba<=1, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #22467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22462 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #21890, #22005 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22421 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.7, Na<=0.7, Si<=0.2) [RHS<=1]` | #21891, #21892 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #21893 `Ca <- (Al<=1.5, Ba<=0, K<=0.1, Mg<=0.9, Si<=0) [RHS<=1]` | #23317 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22914 `Ca <- (K<=0.5, Mg<=0.6, Si<=0, Type<=0) [RHS<=1]` | #21898, #22402, #22440, #22465, #22519, #22525, #22529, #22539, #22561, #22572, #22588, #22749, #22782, #22951, #23402, #23784, #23785, #23849 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22946 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #21899, #22009, #22456, #22466, #22474, #22481, #22512, #22514, #22706, #22889, #22890, #22891 | condizione ridondante × 12 |
| RHS=Ca, soglia 1 | #21901 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=1, Si<=0.3) [RHS<=1]` | #22710 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23123 `Ca <- (Al<=0.2, ID<=3, Na<=0.4, Si<=0.2) [RHS<=1]` | #21904, #23124 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23714 `Ca <- (Al<=0.2, ID<=6, K<=0, Si<=0.9) [RHS<=1]` | #21908, #21961, #21963, #23035 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21910 `Ca <- (Al<=0.2, ID<=15, K<=0, Na<=0.3, Si<=1.5) [RHS<=1]` | #23037 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21915 `Ca <- (Al<=0.2, ID<=3, K<=0.1, Na<=1.4, Si<=0.9) [RHS<=1]` | #21920, #21922, #21959, #22143, #23036 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23728 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Si<=0.4) [RHS<=1]` | #21918, #21921, #21938, #21960 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23707 `Ca <- (Al<=0.2, ID<=10, K<=0, Si<=0.7) [RHS<=1]` | #21919, #21964, #22286, #22291, #23424 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #21931 `Ca <- (Al<=0.1, ID<=11, K<=0, Na<=0.4, Si<=1.5) [RHS<=1]` | #22137, #23753 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21932 `Ca <- (Al<=0.2, ID<=11, K<=0, Na<=0.4, Si<=0.7) [RHS<=1]` | #21940 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21935 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.1, Si<=0.9) [RHS<=1]` | #22074, #23068 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23365 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #21941, #23576, #23720 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23722 `Ca <- (Al<=0.2, ID<=2, K<=1.3, Si<=0.2) [RHS<=1]` | #21944 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23697 `Ca <- (Al<=0.1, ID<=3, K<=1.3, Si<=0.9) [RHS<=1]` | #21945 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23140 `Ca <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=1]` | #21953 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23120 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1]` | #21957 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23362 `Ca <- (ID<=2, K<=0, Si<=0.6, Type<=0) [RHS<=1]` | #21958, #22774, #23572, #23702 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23187 `Ca <- (ID<=1, K<=1.3, Mg<=0.4, Na<=0.8) [RHS<=1]` | #21965, #22112, #22341, #23026, #23876 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #23730 `Ca <- (Al<=0.5, ID<=1, K<=1.3, Si<=0.9) [RHS<=1]` | #21966 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23364 `Ca <- (ID<=1, K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #21967, #21968, #23574, #23713, #23723, #23731 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22385 `Ca <- (Al<=1.3, K<=0, Mg<=1.5, Na<=0.5, Si<=0.3) [RHS<=1]` | #21969, #22596, #22600 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21970 `Ca <- (Al<=1.2, Ba<=0, K<=0, Mg<=1.5, Na<=0.8, Si<=0.4, Type<=1) [RHS<=1]` | #21972, #22004 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23539 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=1.4, Si<=0.6, Type<=2) [RHS<=1]` | #21973, #21975, #22679 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22711 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #21974, #23553 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22700 `Ca <- (Al<=1.5, Ba<=0, K<=0, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=1]` | #21976 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22697 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #21977, #22628, #22678, #22704, #22713 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22643 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #21978, #22002, #22691 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22650 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #21979, #22625, #22661 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23328 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Si<=0.3, Type<=2) [RHS<=1]` | #21980, #22651 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21996 `Ca <- (Al<=0.5, Ba<=0, K<=0.1, Mg<=0.5, Na<=0.7, Si<=1, Type<=1) [RHS<=1]` | #21983, #21984, #21995 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22668 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.9) [RHS<=1]` | #21985, #21986, #22657, #22664, #22689 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23314 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=1.5, Si<=0.6, Type<=1) [RHS<=1]` | #21987 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22680 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #21988, #21989, #22642, #22660 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22682 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.5, Si<=0.5) [RHS<=1]` | #21990, #22676 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21991 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=1) [RHS<=1]` | #21993 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23626 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=1.5, Type<=1) [RHS<=1]` | #21997, #22001, #23628 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23752 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #21998, #23523 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23208 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1.5, Si<=1.5) [RHS<=1]` | #21999, #22000, #22719, #23210 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22617 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.1, Si<=0.2) [RHS<=1]` | #22003 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22952 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #22006, #22540, #22886, #23198 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23200 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=1.5, Si<=0.7) [RHS<=1]` | #22007, #22008, #22688, #22718, #22720, #23206, #23337 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22012 `Ca <- (Ba<=1, Mg<=1, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #22547, #22550, #22581 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22013 `Ca <- (Ba<=0, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #23408, #23534, #23554, #23555 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22014 `Ca <- (Ba<=1, Mg<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #22549, #22584 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22915 `Ca <- (K<=0.4, Mg<=1, Si<=0, Type<=0) [RHS<=1]` | #22017, #22410, #22432, #22521, #22523, #22568, #22745, #22748, #22950, #23348, #23833, #23839, #23864 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22579 `Ca <- (Al<=0.7, Mg<=1.3, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #22020, #22765 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23290 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1]` | #22023 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22025 `Ca <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=1]` | #22028, #22029, #23241, #23751 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #22040 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #22055 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22938 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #22041, #22048, #22382, #22391, #22450, #22487, #22489, #22505, #22536, #22853, #22854, #22894, #23813, #23825, #23858, #23871 | condizione ridondante × 16 |
| RHS=Ca, soglia 1 | #23292 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1]` | #22047 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23051 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=1]` | #22067 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22980 `Ca <- (ID<=9, K<=1.3, Mg<=1.5, Na<=0.1, Si<=0.2) [RHS<=1]` | #22073 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22078 `Ca <- (Ba<=0, ID<=5, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22081, #22084, #22088, #23685 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22079 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #23686 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22098 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #22108, #23487 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22106 `Ca <- (Al<=0.8, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #23285 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22113 `Ca <- (ID<=2, K<=0.4, Mg<=1, Si<=0.4, Type<=0) [RHS<=1]` | #22324, #22325, #22369, #22370, #23882 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22312 `Ca <- (Al<=0.7, ID<=4, K<=1.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #22114, #22210, #22293, #23014 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22115 `Ca <- (ID<=5, K<=0.1, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1]` | #22294, #23875 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22116 `Ca <- (ID<=5, K<=0.1, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1]` | #22123, #22295 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22118 `Ca <- (ID<=11, K<=0.5, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #22121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22274 `Ca <- (Al<=0.5, ID<=15, K<=1.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #22119, #22122, #22213 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22120 `Ca <- (ID<=15, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22359, #22361, #22362, #22363, #23874, #23877, #23878 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #22328 `Ca <- (Al<=0.5, ID<=8, K<=0.1, Mg<=1.5, Si<=0.2) [RHS<=1]` | #22124, #22247, #23015 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23028 `Ca <- (ID<=7, K<=1.2, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #22125, #22326, #23616 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22126 `Ca <- (ID<=15, K<=0.1, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1]` | #22152, #22248, #22310, #22329, #22365, #23649 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23184 `Ca <- (ID<=5, K<=0, Mg<=0.4, Na<=1.4) [RHS<=1]` | #22127, #22296, #23018, #23438 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22133 `Ca <- (Al<=0.5, ID<=15, K<=1.3, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #22177, #22206 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22134 `Ca <- (Al<=1.3, ID<=15, K<=0, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #23159 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22266 `Ca <- (Al<=0.7, ID<=10, K<=0, Mg<=1.5, Si<=0.4) [RHS<=1]` | #22140, #23423 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22276 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=1.5, Si<=0.1) [RHS<=1]` | #22142, #22278, #22279, #22280, #22322 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22176 `Ca <- (Al<=1.3, ID<=15, K<=0.3, Mg<=1, Na<=0.4, Si<=0.5) [RHS<=1]` | #22145, #22146 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22147 `Ca <- (Al<=0.2, ID<=11, K<=0.1, Mg<=1.3, Na<=0.4, Si<=0.9) [RHS<=1]` | #22150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23416 `Ca <- (Al<=0.2, ID<=11, K<=1.3, Mg<=0.4, Na<=0.5) [RHS<=1]` | #22148, #22251, #22252, #22253 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23007 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.6, Si<=1.5) [RHS<=1]` | #22153, #22168, #23020 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23430 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0.4, Na<=1) [RHS<=1]` | #22154, #22155, #22157, #22158 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22160 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=1.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #22175, #23495 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22164 `Ca <- (Al<=0.5, ID<=15, K<=0.5, Mg<=0, Na<=0.2, Si<=0.9) [RHS<=1]` | #22234, #23156 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22169 `Ca <- (Al<=0.6, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.8) [RHS<=1]` | #22166, #22170, #22217 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22167 `Ca <- (Al<=0.6, ID<=10, K<=0.3, Mg<=0, Na<=0.6, Si<=1.5) [RHS<=1]` | #22185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23420 `Ca <- (Al<=0.6, ID<=12, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #22180, #22225 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22760 `Ca <- (K<=0.3, Mg<=0, Na<=0.3, Si<=0.8, Type<=0) [RHS<=1]` | #22181 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23008 `Ca <- (ID<=4, K<=1.1, Mg<=0.1, Na<=1.4, Si<=0.8) [RHS<=1]` | #22183, #22200 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23167 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #22191, #22196, #22992, #23004, #23027 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #23005 `Ca <- (ID<=5, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #22195 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23013 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=1.1, Si<=0.4) [RHS<=1]` | #22197, #22198, #23029 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22316 `Ca <- (Al<=0.5, ID<=10, K<=1.3, Mg<=0.1, Si<=0.3) [RHS<=1]` | #22207, #22211 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22331 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0.9, Si<=0.4) [RHS<=1]` | #22208, #22212 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22209 `Ca <- (Al<=0.5, ID<=10, K<=0.3, Mg<=0.2, Na<=1.5, Si<=0.4) [RHS<=1]` | #22214, #22220 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22311 `Ca <- (Al<=0.8, ID<=10, K<=0.3, Mg<=0, Si<=0.3) [RHS<=1]` | #22218, #22245, #23158 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22224 `Ca <- (Al<=0.3, ID<=8, K<=0.3, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #22229, #23155 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22301 `Ca <- (Al<=0.2, ID<=8, K<=1.3, Mg<=1.3, Si<=0.4) [RHS<=1]` | #22230, #22317 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22471 `Ca <- (Al<=0.7, K<=0.4, Mg<=0, Na<=0.6, Si<=0.1) [RHS<=1]` | #22240, #22476, #22482, #23196 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22292 `Ca <- (Al<=0.2, ID<=15, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1]` | #22246, #22273, #22309, #22348 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23000 `Ca <- (ID<=7, K<=0.3, Mg<=1, Na<=0.4, Si<=0.9) [RHS<=1]` | #22250 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23437 `Ca <- (Al<=0.3, ID<=4, K<=0.3, Mg<=0.4, Na<=1) [RHS<=1]` | #22256 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23288 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #22257, #22633 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22934 `Ca <- (Al<=0.7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #22260, #22314, #22485 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22270 `Ca <- (Al<=0.1, ID<=10, K<=1.3, Mg<=0.6, Si<=1.5) [RHS<=1]` | #22269, #22271, #22272, #22281, #22304, #22333, #22336, #22337, #22349 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22277 `Ca <- (Al<=0.4, ID<=11, K<=1.3, Mg<=1, Si<=0.1) [RHS<=1]` | #23002 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22290 `Ca <- (Al<=0.5, ID<=11, K<=0, Mg<=1.5, Si<=0.2) [RHS<=1]` | #23017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22313 `Ca <- (Al<=0.8, ID<=4, K<=1.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #22320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22318 `Ca <- (Al<=0.5, ID<=10, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #22360, #23873 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22330 `Ca <- (Al<=0.2, ID<=4, K<=1.3, Mg<=1.5, Si<=0.4) [RHS<=1]` | #23441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22334 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0, Si<=0.4) [RHS<=1]` | #23153 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23460 `Ca <- (Ba<=0, ID<=9, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1]` | #22346, #22347, #23591, #23592 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23501 `Ca <- (Al<=0.1, Ba<=1, ID<=15, K<=0.4, Mg<=1.2, Si<=0.9) [RHS<=1]` | #22350, #22354, #23496, #23508 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #22351 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Mg<=1.3, Si<=0.8, Type<=0) [RHS<=1]` | #23502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22353 `Ca <- (Al<=0.1, ID<=15, K<=0.5, Mg<=0.8, Si<=1.5, Type<=0) [RHS<=1]` | #22355, #22357, #22358, #23497, #23498, #23499 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22364 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1]` | #23678 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22373 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #22461 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22375 `Ca <- (Al<=0.2, K<=1.3, Mg<=0.2, Na<=1, Si<=0.2) [RHS<=1]` | #22454, #23816 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22378 `Ca <- (Al<=1.3, K<=0, Mg<=1.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #22383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22381 `Ca <- (Al<=0.2, K<=0, Mg<=1.5, Na<=0.8, Si<=0.2) [RHS<=1]` | #22398, #22638, #23812 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22384 `Ca <- (Al<=0.5, K<=0, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #22593 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22935 `Ca <- (Al<=1, K<=0.3, Mg<=0.2, Si<=0) [RHS<=1]` | #22393, #22502, #22522, #23477, #23480, #23791, #23814 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23770 `Ca <- (Al<=0.2, Mg<=1, Na<=0.1, Si<=0.4) [RHS<=1]` | #22403 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22404 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.3, Na<=0.2, Si<=0.4) [RHS<=1]` | #22832, #23522 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22406 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1]` | #22555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23788 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22407 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22408 `Ca <- (Al<=0.3, K<=0.3, Mg<=1.5, Na<=0.1, Si<=0.1) [RHS<=1]` | #22559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22409 `Ca <- (Al<=0.4, K<=0.5, Mg<=1, Na<=0.7, Si<=0.1) [RHS<=1]` | #22429, #22437, #22438, #22439, #22850, #23861 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22411 `Ca <- (Al<=0.7, K<=0.2, Mg<=1.3, Na<=0.1, Si<=0.4) [RHS<=1]` | #22611 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23786 `Ca <- (Al<=0.1, Mg<=1, Na<=0.1, Si<=0.5) [RHS<=1]` | #22414, #23197, #23221, #23244, #23551 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22415 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.2, Na<=0.2, Si<=0.5) [RHS<=1]` | #22416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22419 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.2) [RHS<=1]` | #22418, #22480, #22717, #22790 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22503 `Ca <- (Al<=0.4, K<=0.4, Mg<=0.1, Na<=1.5, Si<=0.1) [RHS<=1]` | #22420, #22532, #23860 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22422 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #22463 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22423 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #22427, #22618, #22789, #22791 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22509 `Ca <- (Al<=0.4, K<=0.1, Mg<=1, Na<=1.5, Si<=0.1) [RHS<=1]` | #22424, #22486, #22510, #22535, #22699, #23857, #23869, #23870 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22937 `Ca <- (Al<=0.2, K<=0.1, Mg<=1, Si<=0.2) [RHS<=1]` | #22428, #22779, #22904, #23541, #23819 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22447 `Ca <- (Al<=0.1, K<=1, Mg<=1, Na<=0.5, Si<=0.5) [RHS<=1]` | #22434, #22566, #22587, #22702, #22827 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22446 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #22435, #22448, #22449, #22826, #22828, #22829 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22445 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #22825, #23215 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22452 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.4, Na<=0.2, Si<=0.2) [RHS<=1]` | #22637 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22453 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22517, #22880, #23233, #23547 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23767 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #22455, #22526, #22574, #22723 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23766 `Ca <- (Al<=0, Mg<=1.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #22457, #22528, #22707, #23559 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22479 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #22464, #22665, #23234 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22468 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #22614 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22475 `Ca <- (Al<=0.6, K<=1.3, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22469, #23235 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22472 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #22839, #23231, #23546 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23259 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #22473 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22484 `Ca <- (Al<=0.6, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #22478, #23238 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22936 `Ca <- (Al<=0.9, K<=0, Mg<=0, Si<=0.1) [RHS<=1]` | #22488, #22507, #22511, #23811 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23228 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #22491, #23544 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22492 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #23533 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23101 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #22495, #22497, #22762, #22848, #22862, #22867, #22869, #23454 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22498 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #23240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23254 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #22501, #22516, #22537, #23243, #23251, #23563 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22506 `Ca <- (Al<=1.2, K<=0, Mg<=0.1, Na<=1.3, Si<=0.1) [RHS<=1]` | #23147 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22530 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #23229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22948 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | #22531, #22533 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23260 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #22534, #22888, #23211, #23232, #23246 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #22543 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.1, Si<=0.5, Type<=2) [RHS<=1]` | #22565, #23227, #23543 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22546 `Ca <- (Al<=0.1, Mg<=1.4, Na<=0.5, Si<=0.2, Type<=0) [RHS<=1]` | #23851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22548 `Ca <- (Al<=0.2, Mg<=1.3, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #22583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23619 `Ca <- (Al<=0, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=1]` | #22551, #22798, #22803, #23836 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22552 `Ca <- (Al<=0, Mg<=1.2, Na<=0.5, Si<=0.9, Type<=0) [RHS<=1]` | #22810, #23827, #23847 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22947 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.5, Si<=0) [RHS<=1]` | #22560, #22570, #22585, #22747, #22750, #23342, #23413, #23568, #23635, #23636, #23637, #23838, #23850, #23866 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #23106 `Ca <- (Al<=0.1, K<=0.1, Si<=0, Type<=0) [RHS<=1]` | #22564, #23414 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23790 `Ca <- (Al<=0.4, Mg<=1, Na<=0.1, Si<=0.3) [RHS<=1]` | #22567, #22577, #22589 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22576 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1]` | #22898 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23771 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #22591, #23193 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22716 `Ca <- (Al<=0.3, Ba<=0, K<=0, Mg<=1.5, Na<=1.3, Si<=0.6) [RHS<=1]` | #22595, #22598, #22703, #22721, #23347, #23349 | sbilanciata × 6 |
| RHS=Ca, soglia 1 | #22597 `Ca <- (Al<=0.3, Ba<=1, K<=0.1, Mg<=0.9, Na<=1.5, Si<=0.3) [RHS<=1]` | #23329 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23733 `Ca <- (Al<=0.6, Ba<=1, K<=0, Mg<=0.3, Na<=0.1) [RHS<=1]` | #22599 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22603 `Ca <- (Al<=1.2, Ba<=0, K<=0, Mg<=1.4, Na<=1, Si<=0.4) [RHS<=1]` | #22693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22607 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.2, Na<=1.5, Si<=0.9) [RHS<=1]` | #22634, #22654, #22655 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22608 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=1]` | #22629, #22639 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22666 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=1.5, Si<=0.3) [RHS<=1]` | #22613, #23335 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22698 `Ca <- (Al<=1.3, Ba<=0, K<=0.1, Mg<=1.2, Na<=0.4, Si<=0.4) [RHS<=1]` | #22616, #22648 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22619 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.1) [RHS<=1]` | #22627, #22646 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22622 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=1.3, Si<=1.3) [RHS<=1]` | #22653, #22673 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23331 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.5, Si<=1.4, Type<=2) [RHS<=1]` | #22623, #22630, #22631, #23330, #23332 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22626 `Ca <- (Al<=0.2, Ba<=1, K<=0.3, Mg<=1.2, Na<=0.7, Si<=0.4) [RHS<=1]` | #22636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23250 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.4, Na<=0, Si<=0.9) [RHS<=1]` | #22632, #22662, #23630, #23744, #23745 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23223 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=1.4, Si<=0.6) [RHS<=1]` | #22645, #23213, #23248 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23265 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #22647, #23245 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22652 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=1.2, Na<=0.2, Si<=0.8) [RHS<=1]` | #22675, #22685 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22656 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0, Na<=1.5, Si<=0.8) [RHS<=1]` | #22681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23226 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #22658 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22663 `Ca <- (Al<=0.5, Ba<=0, K<=0.3, Mg<=0, Na<=0.7, Si<=0.8) [RHS<=1]` | #22670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22672 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.2, Si<=0.8) [RHS<=1]` | #22669, #22671 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22674 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.5, Na<=0.2, Si<=1.3) [RHS<=1]` | #22684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22686 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.6, Na<=1.5, Si<=0.9) [RHS<=1]` | #22701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23736 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #22687 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23399 `Ca <- (Al<=0, Ba<=0, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #22690 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23392 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #22709, #23194, #23334 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23345 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.9, Si<=0.4, Type<=3) [RHS<=1]` | #22712, #23318, #23320 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22715 `Ca <- (Al<=0.2, Ba<=1, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=1]` | #23346 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22725 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=1.4, Si<=0.4) [RHS<=1]` | #22778, #23268 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23452 `Ca <- (K<=0, Mg<=0.2, Na<=1.5, Type<=0) [RHS<=1]` | #22727, #22730, #22743, #22770, #22795, #22897, #22903, #22908, #23453, #23467 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22729 `Ca <- (K<=0.1, Mg<=1.1, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #22728, #22845, #22882, #22895 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22732 `Ca <- (K<=0.2, Mg<=1, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #22737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22734 `Ca <- (K<=0.2, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22788 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22738 `Ca <- (K<=0.1, Mg<=1.1, Na<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22896 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22764 `Ca <- (K<=0.2, Mg<=1, Na<=1.5, Si<=0.4, Type<=0) [RHS<=1]` | #22739, #22754, #22881 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22740 `Ca <- (K<=0.2, Mg<=0.1, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #22878 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22768 `Ca <- (K<=0.2, Mg<=1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #22741, #22792, #22871, #22872, #22876 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22771 `Ca <- (K<=0.1, Mg<=0.7, Na<=1.3, Si<=1.2, Type<=0) [RHS<=1]` | #22742, #22766, #22772, #22873, #22877, #22899, #22900, #22901, #22902 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22752 `Ca <- (K<=1.3, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #22856 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22909 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22753, #22858, #22884, #22911, #23863, #23865 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22761 `Ca <- (K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #22870 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22763 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #22842, #22875, #22883 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22767 `Ca <- (K<=0.2, Mg<=1, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #22874 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23575 `Ca <- (ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #22773, #22999 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22846 `Ca <- (Al<=0.3, K<=1.3, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #22784, #22836, #22841 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22866 `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #22785, #22830 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22811 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.2, Na<=0.8, Si<=0.8, Type<=0) [RHS<=1]` | #22786, #22831 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23854 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1]` | #22787, #23868 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22892 `Ca <- (Al<=0.4, K<=0.2, Mg<=0.9, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #22793, #22794 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22808 `Ca <- (Al<=0.1, K<=0.5, Mg<=0.9, Na<=0.9, Si<=1.3, Type<=0) [RHS<=1]` | #22796, #22797, #22799, #22800, #22806, #22807 | sbilanciata × 6 |
| RHS=Ca, soglia 1 | #22801 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.9, Na<=0.7, Si<=1.3, Type<=0) [RHS<=1]` | #22804, #22805, #22809 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23474 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.2, Na<=1, Type<=0) [RHS<=1]` | #22802, #23473, #23475 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22814 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.2, Na<=0.4, Si<=0.6, Type<=0) [RHS<=1]` | #22813, #22815, #23532 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22816 `Ca <- (Al<=0.1, K<=0, Mg<=1.5, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #22817, #22818 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23834 `Ca <- (Al<=0.4, K<=0.5, Mg<=1, Si<=0.2, Type<=0) [RHS<=1]` | #22819, #22821, #22852, #22857, #23848 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23852 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #22820, #22844, #22847 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22834 `Ca <- (Al<=0.3, K<=1.3, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22863, #22864 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22835 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.9, Na<=0.2, Si<=1.5, Type<=0) [RHS<=1]` | #22837, #23538 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23826 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.9, Si<=1.5, Type<=0) [RHS<=1]` | #22838, #23837, #23844, #23845, #23855 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23862 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1, Type<=2) [RHS<=1]` | #22840, #22851 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22843 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.2, Na<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23793 `Ca <- (Al<=0.4, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #22868 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22887 `Ca <- (Al<=0.4, K<=1.3, Mg<=1, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1]` | #23562 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22893 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.9, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #23566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22910 `Ca <- (K<=0.1, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #23829 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22917 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #22918, #23525 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22949 `Ca <- (Al<=0.2, K<=0, Mg<=1.5, Si<=0.1) [RHS<=1]` | #23293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22961 `Ca <- (Fe<=0, ID<=1, K<=0.4, Na<=1.4, Si<=0.9) [RHS<=1]` | #22962, #23148, #23798 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22968 `Ca <- (ID<=10, K<=0, Mg<=1.5, Na<=0.2, Si<=0.4) [RHS<=1]` | #23032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23003 `Ca <- (ID<=7, K<=0.2, Mg<=1, Na<=1.1, Si<=0.4) [RHS<=1]` | #22978, #23001, #23012 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #22981 `Ca <- (ID<=15, K<=1.3, Mg<=1.3, Na<=0.1, Si<=0.1) [RHS<=1]` | #23111 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22986 `Ca <- (ID<=10, K<=0.4, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #22985, #23030 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23718 `Ca <- (Al<=0.3, ID<=10, K<=0.1, Si<=0.1) [RHS<=1]` | #23016 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23086 `Ca <- (Ba<=0, ID<=7, Mg<=0.2, Na<=1.1, Si<=0.2) [RHS<=1]` | #23609 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23110 `Ca <- (Al<=0.1, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #23302 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23134 `Ca <- (Al<=0.8, ID<=1, Na<=0.4, Si<=0.9) [RHS<=1]` | #23581, #23803 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23304 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=0.4, Na<=1, Type<=0) [RHS<=1]` | #23157 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23170 `Ca <- (ID<=2, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=1]` | #23280, #23359, #23360, #23458 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23765 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #23190 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23192 `Ca <- (Al<=0, Ba<=0, Mg<=1.1, Na<=0.6, Si<=0.9) [RHS<=1]` | #23252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23199 `Ca <- (Al<=0, Ba<=0, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #23212, #23536 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23264 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0) [RHS<=1]` | #23202, #23247 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23216 `Ca <- (Al<=0.4, Ba<=0, Mg<=1, Na<=0.6, Si<=0.1) [RHS<=1]` | #23217, #23218 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23219 `Ca <- (Al<=0.2, Ba<=0, Mg<=1, Na<=0.7, Si<=0.3) [RHS<=1]` | #23537 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23222 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.3, Si<=0.8) [RHS<=1]` | #23560 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23256 `Ca <- (Al<=0, Ba<=0, Mg<=1.1, Si<=0.4) [RHS<=1]` | #23396 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23271 `Ca <- (Al<=0.1, Ba<=0, ID<=2, Mg<=0.4, Na<=1.5) [RHS<=1]` | #23433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23278 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=1.1) [RHS<=1]` | #23279 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23282 `Ca <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.2, Na<=0.5) [RHS<=1]` | #23284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23296 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #23478 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23738 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=1.5) [RHS<=1]` | #23324, #23325, #23326, #23333 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23363 `Ca <- (ID<=1, K<=0, Si<=1.1, Type<=0) [RHS<=1]` | #23708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23692 `Ca <- (Ba<=0, ID<=10, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #23372, #23373 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23382 `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.9) [RHS<=1]` | #23385 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23389 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #23809 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23394 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.1, Type<=2) [RHS<=1]` | #23818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23395 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.4, Si<=0.2, Type<=0) [RHS<=1]` | #23820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23397 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #23407 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23398 `Ca <- (Al<=0, Ba<=0, Mg<=0.9, Si<=1.5, Type<=0) [RHS<=1]` | #23526, #23529 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23755 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=0.2, Na<=1) [RHS<=1]` | #23400, #23632 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23401 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1]` | #23409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23404 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Si<=1.5, Type<=0) [RHS<=1]` | #23405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23411 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #23406, #23530, #23542 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23410 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #23535, #23550 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23412 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Si<=0.1, Type<=2) [RHS<=1]` | #23548 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23422 `Ca <- (Al<=0.6, ID<=15, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1]` | #23510, #23640 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23432 `Ca <- (Al<=0.3, ID<=2, K<=0.5, Mg<=0.3, Na<=1.5) [RHS<=1]` | #23434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23455 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #23471 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23464 `Ca <- (Ba<=0, ID<=8, K<=0, Mg<=0.4, Na<=1.3) [RHS<=1]` | #23492, #23500, #23513, #23610, #23660, #23671, #23674 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #23618 `Ca <- (Al<=0, Mg<=0.6, Na<=0.5, Type<=0) [RHS<=1]` | #23466 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23469 `Ca <- (Al<=0.1, K<=0, Mg<=0.4, Na<=1.5, Type<=0) [RHS<=1]` | #23872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23491 `Ca <- (Al<=0.5, Ba<=1, ID<=15, K<=0, Mg<=1.5, Si<=0.4) [RHS<=1]` | #23586, #23641 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23506 `Ca <- (Al<=0.5, Ba<=1, ID<=15, K<=0.2, Mg<=1, Si<=0.3) [RHS<=1]` | #23505, #23507 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23516 `Ca <- (Al<=0.6, Ba<=0, ID<=15, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #23615, #23672 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23517 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #23552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23518 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #23519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23520 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #23557 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23521 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #23545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23524 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.7, Si<=1.3, Type<=0) [RHS<=1]` | #23527, #23528, #23567 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23564 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1]` | #23565 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23593 `Ca <- (Ba<=0, ID<=15, K<=0.1, Mg<=1.3, Na<=0.3, Si<=0.4) [RHS<=1]` | #23596 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23602 `Ca <- (Ba<=0, ID<=15, K<=0.2, Mg<=1, Na<=0.3, Si<=0.6) [RHS<=1]` | #23606, #23655 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23614 `Ca <- (Ba<=0, ID<=8, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #23656, #23657, #23659, #23666 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23625 `Ca <- (Al<=0.5, Ba<=1, K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1]` | #23627 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23742 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.2, Na<=1) [RHS<=1]` | #23629 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23654 `Ca <- (Al<=0.6, Ba<=0, ID<=15, K<=0.1, Mg<=1.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #23648, #23653 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23650 `Ca <- (Al<=1.5, Ba<=1, ID<=15, K<=0.2, Mg<=1, Na<=1.1, Si<=0.4) [RHS<=1]` | #23673 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23651 `Ca <- (Al<=0.6, Ba<=0, ID<=15, K<=0.2, Mg<=0.1, Na<=0.5, Si<=1.5) [RHS<=1]` | #23652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23661 `Ca <- (Al<=0.5, Ba<=0, ID<=10, K<=0.2, Mg<=1, Na<=1.5, Si<=0.6) [RHS<=1]` | #23662, #23664, #23665 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23739 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #23749 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23747 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #23761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23823 `Ca <- (Al<=0.1, K<=1.3, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #23832, #23846, #23856 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #23828 `Ca <- (Al<=0.3, K<=1.3, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #23853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23835 `Ca <- (Al<=0.1, K<=0.5, Mg<=0.7, Si<=1.5, Type<=0) [RHS<=1]` | #23840, #23841 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23842 `Ca <- (Al<=0.2, K<=0, Mg<=1.1, Si<=1.1, Type<=0) [RHS<=1]` | #23843, #23867 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #23891 `Ca <- (Al<=0.1, ID<=15, Mg<=0, Na<=0.1, Si<=0.6) [RHS<=0]` | #23911, #24021, #24032, #24115, #24265 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 0 | #24285 `Ca <- (ID<=6, K<=0, Na<=0.3, Si<=0) [RHS<=0]` | #23893, #23898, #23899, #23902, #23903, #23905, #23906, #23907, #23927, #23942, #24064, #24074, #24126, #24127, #24128, #24145, #24146, #24153, #24154, #24159, #24160, #24161, #24162, #24170, #24171, #24173, #24181, #24183, #24191, #24223, #24224, #24287, #24291, #24297, #24306, #24311, #24312, #24315, #24318, #24395, #24406, #24414, #24416, #24418, #24419, #24440, #24442, #24460, #24461, #24463, #24496, #24497 | condizione ridondante × 51; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #23894 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.4, Si<=0.2) [RHS<=0]` | #23901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #23925 `Ca <- (Al<=0.1, ID<=15, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #24006, #24169, #24379, #24383 | condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #24486 `Ca <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0]` | #23940, #24352, #24353, #24392, #24443, #24473 | condizione ridondante × 6 |
| RHS=Ca, soglia 0 | #23951 `Ca <- (Al<=0.1, Ba<=0, ID<=5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #23959, #24222 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24489 `Ca <- (Al<=0.1, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0]` | #23953, #24228, #24492 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24067 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Na<=0.1, Si<=0.2) [RHS<=0]` | #23958, #24075, #24464 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #24175 `Ca <- (Al<=0.4, ID<=6, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #23969, #24177 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24176 `Ca <- (Al<=0.3, ID<=14, K<=0.4, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0]` | #23970, #24179 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #23971 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #23973, #23976, #23986, #24016, #24027, #24039, #24057, #24058, #24080, #24102, #24103, #24123, #24143, #24207, #24277, #24432 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 0 | #24260 `Ca <- (Al<=0.1, Mg<=0.1, Na<=0.1, Si<=0.2, Type<=1) [RHS<=0]` | #24004, #24178 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #24029 `Ca <- (Al<=0.6, ID<=3, K<=0, Mg<=0.1, Na<=0.4) [RHS<=0]` | #24148, #24151, #24430 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24405 `Ca <- (ID<=15, K<=0.4, Mg<=0, Na<=0.1, Si<=0.1) [RHS<=0]` | #24118, #24201, #24290 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #24209 `Ca <- (Al<=0.2, ID<=15, K<=0, Mg<=0, Si<=0.1) [RHS<=0]` | #24119, #24124, #24125, #24130, #24174, #24197, #24200, #24289, #24317, #24407 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24204 `Ca <- (Al<=0.8, ID<=3, K<=0, Mg<=0.1, Si<=0.1) [RHS<=0]` | #24134, #24135, #24136, #24142, #24212, #24403, #24410, #24433, #24437 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #24221 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #24141, #24322 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #24404 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #24149, #24150, #24431 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24155 `Ca <- (Al<=0.4, ID<=15, K<=0.4, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0]` | #24304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24423 `Ca <- (ID<=10, K<=0, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0]` | #24189, #24441 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24310 `Ca <- (Al<=0.2, K<=0, Mg<=0.2, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0]` | #24316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24343 `Ca <- (Ba<=0, ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #24345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #24377 `Ca <- (Al<=0.3, Ba<=0, ID<=14, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #24384 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #24501 `Ba <- (Mg<=1.5) [RHS<=3]` | #24506 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #24508 `Ba <- (Fe<=15) [RHS<=3]` | #24502, #24503, #24504, #24505, #24507, #24510 | sbilanciata × 6 |
| RHS=Ba, soglia 2 | #24512 `Ba <- (Al<=1.3, ID<=15, Na<=0.4) [RHS<=2]` | #24923 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24513 `Ba <- (Al<=0.2, Na<=1, Si<=0.1) [RHS<=2]` | #24564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24815 `Ba <- (Si<=0, Type<=1) [RHS<=2]` | #24514, #24559, #24658, #24723, #24917 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #24951 `Ba <- (Al<=0.1, Na<=0.4) [RHS<=2]` | #24515, #24541, #24730 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24516 `Ba <- (Al<=0, Na<=1.3, Si<=0.7) [RHS<=2]` | #24542, #24543, #24547, #24636, #24643, #24704, #24739, #24857, #24888, #24930, #24933 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #24548 `Ba <- (Al<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #24517, #24598, #24642, #24856 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24518 `Ba <- (Al<=0.7, Na<=0, Si<=1.5) [RHS<=2]` | #24624, #24941 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24519 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #24618 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24837 `Ba <- (Al<=0.1, K<=0.3, Mg<=1.5) [RHS<=2]` | #24523, #24524, #24529, #24562, #24573, #24623, #24627, #24635, #24648, #24706, #24789, #24790, #24819, #24868, #24870, #24885, #24886, #24887, #24897, #24899, #24931, #24934, #24958 | condizione ridondante × 14; sbilanciata × 9 |
| RHS=Ba, soglia 2 | #24893 `Ba <- (Al<=0.1, K<=0.6, Na<=1.4) [RHS<=2]` | #24525, #24530, #24531, #24533, #24534, #24678, #24690, #24691, #24712, #24731, #24740, #24752, #24843, #24848, #24898, #24908, #24910, #24911 | condizione ridondante × 16; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24601 `Ba <- (K<=1.3, Na<=0.2, Type<=3) [RHS<=2]` | #24532, #24603, #24606, #24787, #24808, #24817, #24820 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24788 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.4) [RHS<=2]` | #24535, #24697, #24824, #24940 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24956 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #24536, #24537, #24604, #24625, #24809, #24822, #24823, #24850, #24890, #24891, #24900, #24954 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24901 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #24538, #24660 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24539 `Ba <- (Al<=1.3, Na<=0.4, Type<=0) [RHS<=2]` | #24851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24540 `Ba <- (Al<=0.1, Na<=1.5, Type<=0) [RHS<=2]` | #24637, #24932 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24719 `Ba <- (Na<=0.9, Si<=1.5, Type<=0) [RHS<=2]` | #24544, #24640, #24641 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24545 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #24720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24549 `Ba <- (Ca<=3, Mg<=1.5, Na<=0.5, Si<=1.5) [RHS<=2]` | #24613, #24692, #24833, #24906, #24907 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24550 `Ba <- (Ca<=3, Mg<=0.7, Na<=1.5, Si<=1.5) [RHS<=2]` | #24614, #24679, #24834, #24873, #24875, #24881 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24551 `Ba <- (Ca<=3, Mg<=1.5, Na<=1.5, Si<=0.3) [RHS<=2]` | #24681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24726 `Ba <- (Ca<=2, Mg<=1.5, Si<=1.3) [RHS<=2]` | #24552, #24588, #24629, #24630, #24631, #24675, #24677, #24698, #24711, #24714, #24716, #24765, #24766, #24767, #24776, #24784, #24829, #24830, #24836, #24864, #24880 | condizione ridondante × 21 |
| RHS=Ba, soglia 2 | #24810 `Ba <- (K<=0.5, Mg<=1.5, Na<=0.6) [RHS<=2]` | #24553, #24574, #24587, #24595, #24605, #24669, #24688, #24694, #24717, #24775, #24780, #24825, #24865, #24913 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24554 `Ba <- (Ca<=0, Na<=0.6) [RHS<=2]` | #24563, #24724, #24942, #24946 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24655 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #24555, #24756 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24653 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #24556, #24620, #24650, #24672, #24718, #24781 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #24654 `Ba <- (K<=0.7, Na<=0.9, Si<=0.5) [RHS<=2]` | #24557, #24558, #24568, #24571, #24578, #24580, #24589, #24621, #24628, #24652, #24663, #24664, #24670, #24755, #24783, #24793, #24795, #24796, #24947 | condizione ridondante × 17; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24839 `Ba <- (Fe<=0, K<=0.7, Na<=1.5, Si<=0.9, Type<=4) [RHS<=2]` | #24560, #24914 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24696 `Ba <- (Al<=0.7, K<=1.3, Mg<=0.9, Na<=0.6) [RHS<=2]` | #24561, #24693 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24952 `Ba <- (Al<=0, Na<=0.6) [RHS<=2]` | #24565, #24680, #24732, #24909 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24699 `Ba <- (Al<=0.3, K<=1.3, Si<=1.5, Type<=1) [RHS<=2]` | #24566, #24582, #24583 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24745 `Ba <- (Al<=0.2, K<=0.6, Na<=1.5, Si<=0.9) [RHS<=2]` | #24567, #24579, #24674, #24701, #24705, #24741, #24746, #24748, #24846 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24710 `Ba <- (Al<=0.6, K<=0.7, Si<=1.5, Type<=1) [RHS<=2]` | #24569, #24570, #24572, #24581, #24584, #24585, #24647, #24661, #24683, #24703, #24769, #24791, #24794, #24828, #24831, #24860, #24882, #24959 | condizione ridondante × 11; sbilanciata × 7 |
| RHS=Ba, soglia 2 | #24778 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #24575, #24576, #24590, #24607, #24646, #24702, #24708, #24768 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24953 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #24577, #24592, #24593, #24666, #24700, #24715, #24735, #24770, #24772, #24855, #24915 | condizione ridondante × 11 |
| RHS=Ba, soglia 2 | #24695 `Ba <- (Al<=1.3, K<=1.2, Mg<=1.5, Na<=0.3) [RHS<=2]` | #24586, #24779, #24835, #24877 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24802 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #24591, #24596, #24597, #24600, #24609, #24665, #24668, #24707, #24709, #24757, #24759, #24762, #24771, #24777, #24854, #24859, #24949 | condizione ridondante × 16; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24858 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #24594, #24667, #24676 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24602 `Ba <- (K<=1.3, Na<=0.1, Type<=4) [RHS<=2]` | #24611, #24774 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24945 `Ba <- (Ca<=3, K<=0.2, Si<=1.5) [RHS<=2]` | #24608, #24639, #24645, #24656, #24773, #24799, #24800, #24801, #24832, #24853, #24862, #24916, #24921, #24922 | condizione ridondante × 7; sbilanciata × 7 |
| RHS=Ba, soglia 2 | #24955 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #24610, #24638, #24673, #24760, #24782, #24798, #24803, #24920 | condizione ridondante × 8 |
| RHS=Ba, soglia 2 | #24929 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=1.5) [RHS<=2]` | #24612, #24935 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24689 `Ba <- (Al<=0.4, K<=1.3, Mg<=1.3, Na<=0.6) [RHS<=2]` | #24615 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24847 `Ba <- (Al<=0.2, Ca<=1, K<=0.7, Si<=1.5) [RHS<=2]` | #24616, #24622, #24662, #24751, #24753, #24754, #24792, #24861, #24903 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24617 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #24649, #24671 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24747 `Ba <- (Al<=0.2, K<=0.7, Na<=1.3, Si<=0.2) [RHS<=2]` | #24619, #24743 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24764 `Ba <- (K<=0, Mg<=1.5) [RHS<=2]` | #24626, #24872 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24818 `Ba <- (ID<=15, K<=0.1, Mg<=1.5) [RHS<=2]` | #24632, #24633, #24713, #24785, #24840, #24852, #24924, #24957 | sbilanciata × 4; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24651 `Ba <- (K<=1.3, Na<=0.4, Si<=0.1) [RHS<=2]` | #24937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24948 `Ba <- (Ca<=2, K<=0.6, Si<=0.5) [RHS<=2]` | #24657, #24849 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24682 `Ba <- (Al<=0.2, Ca<=4, Mg<=1.5, Si<=0.3) [RHS<=2]` | #24904, #24928 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24686 `Ba <- (Al<=0.6, ID<=15, K<=0) [RHS<=2]` | #24925 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24721 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #24936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24728 `Ba <- (Al<=0.7, Mg<=1.5, Na<=0.1) [RHS<=2]` | #24786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24894 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #24729, #24734, #24738, #24749, #24750, #24844, #24884, #24926 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24733 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.3) [RHS<=2]` | #24896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24736 `Ba <- (ID<=15, K<=0.4, Si<=1.5) [RHS<=2]` | #24841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24918 `Ba <- (Mg<=1.5, Na<=1.5, Si<=1.5, Type<=0) [RHS<=2]` | #24737, #24883, #24902, #24905 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #24763 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #24842, #24892 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24805 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #24867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24811 `Ba <- (Al<=1, ID<=15, Si<=1.2) [RHS<=2]` | #24812, #24943 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24827 `Ba <- (K<=1.2, Mg<=1.5, Na<=1, Si<=0.5) [RHS<=2]` | #24826, #24874 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24838 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.5) [RHS<=2]` | #24871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24879 `Ba <- (Ca<=4, K<=1.3, Mg<=1.5, Na<=1.4, Si<=1) [RHS<=2]` | #24876, #24878 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #24962 `Ba <- (Al<=0.8, ID<=4, Na<=0.1) [RHS<=1]` | #24995, #25741 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24963 `Ba <- (Al<=0.1, ID<=3, Na<=1.5) [RHS<=1]` | #25712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24964 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #25713, #25740, #25802 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25745 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #24965, #25098, #25467, #25537, #25539, #25556, #25705, #25849, #25922, #25923 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25788 `Ba <- (Ca<=1, Na<=0.6, Si<=1.5, Type<=0) [RHS<=1]` | #24966, #24967, #25039, #25041, #25084, #25226, #25232, #25725, #25726, #25816 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25632 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #24968, #25011, #25012, #25048, #25269 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25626 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.4, Type<=2) [RHS<=1]` | #24969, #25119, #25627, #25702 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25102 `Ba <- (Al<=0.7, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=1]` | #24970, #25470 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25483 `Ba <- (Al<=0.4, ID<=11, Na<=0.5, Si<=0.9) [RHS<=1]` | #24971, #25471, #25473 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #24991 `Ba <- (Ca<=1, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #24972, #24996, #25069, #25111, #25118, #25245, #25264, #25292, #25423, #25479, #25487, #25538, #25617, #25694, #25699, #25887 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 6; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #24994 `Ba <- (Ca<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=1]` | #24973, #25135, #25141, #25146, #25801 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25115 `Ba <- (Al<=0.6, ID<=6, Mg<=1.5, Na<=0.4) [RHS<=1]` | #24974, #25248, #25488, #25491 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25744 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #24975, #25113, #25114, #25489, #25555, #25806 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25630 `Ba <- (ID<=15, K<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #24976, #24978, #24979, #24980, #25145, #25294, #25715 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25260 `Ba <- (Ca<=2, ID<=15, Na<=0.5, Si<=0.3) [RHS<=1]` | #24977, #25062 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #24981 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #25374, #25734, #25911 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24986 `Ba <- (Al<=0.5, Na<=0.6, Si<=0) [RHS<=1]` | #25275, #25288, #25289, #25314, #25322, #25331, #25375, #25376, #25576, #25577, #25606, #25607, #25683, #25836, #25913, #25914 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #24988 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #25018, #25194, #25298, #25328, #25445, #25446, #25463, #25549, #25553, #25572, #25588, #25591, #25631, #25721, #25761, #25762, #25763, #25781, #25819, #25821, #25834, #25845, #25906 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ba, soglia 1 | #25262 `Ba <- (Ca<=2, ID<=11, Na<=0.2, Si<=1.5) [RHS<=1]` | #24990, #25068, #25117, #25244, #25249, #25291, #25490, #25493, #25544, #25700, #25776 | condizione ridondante × 8; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24992 `Ba <- (Ca<=2, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=1]` | #25104, #25696 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25254 `Ba <- (Ca<=2, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #24993, #25099, #25233, #25234, #25258, #25424, #25543, #25569, #25614, #25877, #25879 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=Ba, soglia 1 | #25682 `Ba <- (K<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #24997, #25023, #25076, #25077, #25082, #25085, #25097, #25125, #25126, #25127, #25142, #25143, #25144, #25274, #25279, #25282, #25284, #25285, #25290, #25302, #25309, #25466, #25516, #25517, #25600, #25603, #25604, #25609, #25636, #25720, #25728, #25927, #25929, #25931, #25932, #25933, #25941, #25943 | condizione ridondante × 37; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25535 `Ba <- (Ca<=0, Mg<=1.5, Si<=1.3) [RHS<=1]` | #24999, #25000, #25033, #25036, #25057, #25123, #25196, #25197, #25198, #25199, #25200, #25201, #25203, #25205, #25208, #25209, #25210, #25212, #25213, #25214, #25215, #25216, #25218, #25219, #25220, #25221, #25222, #25223, #25224, #25317, #25318, #25319, #25332, #25333, #25334, #25338, #25339, #25340, #25341, #25342, #25343, #25345, #25346, #25347, #25348, #25349, #25350, #25351, #25352, #25353, #25355, #25356, #25359, #25360, #25361, #25362, #25363, #25364, #25380, #25381, #25382, #25383, #25384, #25385, #25386, #25387, #25388, #25389, #25390, #25391, #25392, #25393, #25394, #25395, #25396, #25397, #25398, #25399, #25400, #25401, #25402, #25403, #25404, #25405, #25406, #25408, #25410, #25411, #25412, #25413, #25414, #25415, #25416, #25429, #25430, #25431, #25434, #25436, #25437, #25438, #25439, #25441, #25449, #25451, #25518, #25519, #25520, #25521, #25522, #25526, #25562, #25563, #25564, #25594, #25595, #25597, #25623, #25637, #25638, #25639, #25640, #25641, #25642, #25643, #25644, #25645, #25646, #25647, #25648, #25649, #25650, #25651, #25652, #25653, #25654, #25655, #25656, #25657, #25658, #25659, #25660, #25663, #25665, #25666, #25667, #25668, #25669, #25670, #25671, #25673, #25674, #25731, #25732, #25765, #25766, #25770, #25771, #25772, #25778, #25779, #25780, #25783, #25785, #25789, #25790, #25791, #25794, #25813, #25848, #25892, #25893, #25894, #25895 | condizione ridondante × 161; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=Ba, soglia 1 | #25797 `Ba <- (Ca<=1, ID<=11, K<=0.1) [RHS<=1]` | #25003, #25060, #25071, #25100, #25108, #25134, #25136, #25235, #25252, #25259, #25371, #25373, #25421, #25422, #25457, #25504, #25545, #25565, #25566, #25570, #25629, #25688, #25690, #25693, #25698, #25865, #25885 | condizione ridondante × 27 |
| RHS=Ba, soglia 1 | #25513 `Ba <- (Al<=0.1, Ca<=1, ID<=15, Si<=1.5) [RHS<=1]` | #25004, #25109, #25242, #25369, #25482, #25615, #25680, #25857, #25858, #25863, #25884 | condizione ridondante × 5; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25512 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Si<=1.5) [RHS<=1]` | #25005, #25241, #25368, #25679, #25864, #25882 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25460 `Ba <- (Al<=0.4, ID<=10, K<=0.1) [RHS<=1]` | #25006, #25128, #25154, #25455, #25456, #25503, #25540, #25541, #25557, #25619, #25620, #25681, #25717, #25746, #25749, #25796, #25860, #25861, #25862, #25878 | condizione ridondante × 16; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25542 `Ba <- (Ca<=2, ID<=11, K<=0.5, Na<=0.5) [RHS<=1]` | #25007, #25008, #25009, #25107, #25239, #25481, #25530, #25616, #25618, #25678, #25697, #25881 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25105 `Ba <- (Al<=0.4, ID<=15, Mg<=0.7, Na<=0.3) [RHS<=1]` | #25010, #25420, #25687, #25691, #25695 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25628 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #25015, #25701 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25179 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.7, Na<=0.4, Si<=0.5) [RHS<=1]` | #25016, #25174 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25299 `Ba <- (Al<=0.1, Mg<=1.4, Type<=0) [RHS<=1]` | #25019, #25020, #25083, #25817, #25820, #25832, #25926 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25021 `Ba <- (Al<=1.3, K<=0.7, Na<=0.4, Type<=0) [RHS<=1]` | #25080, #25228, #25283, #25313, #25602, #25625, #25724, #25730, #25818, #25829 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25096 `Ba <- (K<=0.1, Na<=1.4, Type<=0) [RHS<=1]` | #25022, #25024, #25185, #25733, #25774, #25825, #25827 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25025 `Ba <- (ID<=10, K<=1.3, Mg<=0.3, Si<=0.2) [RHS<=1]` | #25255, #25568, #25804, #25838, #25851 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25676 `Ba <- (ID<=4, K<=0.1) [RHS<=1]` | #25026, #25257, #25428, #25494, #25495, #25496, #25886, #25924 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #25027 `Ba <- (ID<=9, K<=0.4, Mg<=0.3, Si<=1.5) [RHS<=1]` | #25130, #25131, #25132, #25138, #25139, #25140, #25236, #25426, #25427, #25506, #25685, #25839, #25850 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25050 `Ba <- (Ca<=1, K<=0.8, Na<=0.6, Si<=0.3) [RHS<=1]` | #25028, #25301, #25527, #25795 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25792 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #25030, #25054, #25086, #25091, #25092, #25193, #25315, #25357, #25358, #25365, #25419, #25444, #25524, #25583, #25675, #25793 | condizione ridondante × 9; sbilanciata × 7 |
| RHS=Ba, soglia 1 | #25534 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #25031, #25035, #25042, #25043, #25122, #25320, #25321, #25448, #25635, #25703, #25814 | condizione ridondante × 11 |
| RHS=Ba, soglia 1 | #25533 `Ba <- (Ca<=2, Mg<=1.5, Si<=0.1) [RHS<=1]` | #25032, #25044, #25417, #25786, #25939, #25940 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25890 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #25034, #25073, #25178, #25188, #25190, #25584 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25536 `Ba <- (Ca<=1, Mg<=0.1, Si<=1.3) [RHS<=1]` | #25038, #25121, #25812, #25847 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25831 `Ba <- (Al<=0.3, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #25040, #25227, #25461, #25833 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25891 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #25049, #25078, #25081, #25191, #25225, #25300, #25889 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25574 `Ba <- (Al<=1.3, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=1]` | #25051, #25052, #25075, #25087, #25093, #25166, #25176, #25335, #25432, #25523, #25571, #25590, #25810 | condizione ridondante × 9; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25053 `Ba <- (Ca<=1, K<=0, Na<=1.1, Si<=0.2) [RHS<=1]` | #25163, #25754 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25055 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #25164, #25165, #25177, #25575 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25677 `Ba <- (ID<=5, K<=0) [RHS<=1]` | #25056, #25324, #25452, #25459, #25465, #25551, #25573, #25752, #25753, #25799, #25867, #25918, #25938 | condizione ridondante × 13 |
| RHS=Ba, soglia 1 | #25807 `Ba <- (ID<=9, K<=1.2, Na<=0.4, Si<=1.5) [RHS<=1]` | #25059, #25492, #25689, #25692, #25775 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25256 `Ba <- (Ca<=1, ID<=15, Na<=0.6, Si<=0.4) [RHS<=1]` | #25061, #25063, #25840 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25502 `Ba <- (Al<=0.4, Ca<=3, ID<=6, Si<=1.5) [RHS<=1]` | #25064, #25871 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25560 `Ba <- (ID<=9, K<=0.4, Si<=1.5) [RHS<=1]` | #25065, #25066, #25067, #25748, #25808, #25809, #25868, #25872, #25873, #25875, #25876 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25152 `Ba <- (Ca<=2, ID<=15, K<=0.4, Si<=0.2) [RHS<=1]` | #25070, #25261, #25505, #25531, #25869, #25870 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25286 `Ba <- (K<=1.2, Mg<=0.3, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #25072, #25280, #25287, #25304, #25305, #25306, #25930, #25935, #25936, #25937 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25310 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #25074, #25229, #25230, #25231, #25830, #25928 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25601 `Ba <- (K<=1.3, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #25079, #25718, #25727 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25548 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #25088, #25089, #25090, #25124, #25172, #25326, #25433, #25462, #25464, #25525, #25581, #25585, #25661 | condizione ridondante × 13 |
| RHS=Ba, soglia 1 | #25095 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #25312, #25624, #25719, #25787, #25815 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25742 `Ba <- (ID<=4, K<=1.2, Na<=0.4) [RHS<=1]` | #25101, #25112, #25151, #25469, #25498, #25610 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #25106 `Ba <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.3) [RHS<=1]` | #25240, #25484, #25613 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25714 `Ba <- (Al<=0.1, ID<=10, Si<=1.4) [RHS<=1]` | #25110, #25510, #25854 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25515 `Ba <- (Al<=0.7, Ca<=1, ID<=7, Si<=0.8) [RHS<=1]` | #25116, #25250, #25251, #25888 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25129 `Ba <- (Al<=1, ID<=10, K<=1.3, Mg<=0, Si<=1.5) [RHS<=1]` | #25137, #25159, #25425 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25133 `Ba <- (Al<=1.3, ID<=15, K<=1.3, Mg<=0.3, Si<=0.2) [RHS<=1]` | #25686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25150 `Ba <- (Al<=0.1, ID<=4, Na<=1.5, Type<=0) [RHS<=1]` | #25497, #25612 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25559 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #25155, #25246, #25268, #25501, #25805 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25156 `Ba <- (Ca<=1, ID<=11, K<=0.4, Si<=0.5) [RHS<=1]` | #25514, #25567, #25880 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25800 `Ba <- (Al<=0.4, Ca<=1, ID<=15, Si<=1.5, Type<=0) [RHS<=1]` | #25157, #25716, #25739, #25883 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25161 `Ba <- (Al<=0.7, K<=1.3, Mg<=1.5, Na<=0.5, Si<=0.3) [RHS<=1]` | #25160, #25162, #25897 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25903 `Ba <- (Al<=0.5, Ca<=3, Mg<=1.5, Na<=1.3, Si<=0.1) [RHS<=1]` | #25168, #25169, #25180, #25904 | sbilanciata × 4 |
| RHS=Ba, soglia 1 | #25550 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #25170, #25323, #25447, #25835 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25171 `Ba <- (Al<=0.1, K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1]` | #25905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25175 `Ba <- (Al<=0.7, K<=1.2, Mg<=0.7, Na<=0.5, Si<=0.5) [RHS<=1]` | #25308 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25181 `Ba <- (Al<=0.7, K<=1.3, Mg<=0.7, Na<=0.7, Si<=0.2) [RHS<=1]` | #25183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25327 `Ba <- (Al<=0.9, K<=0.3, Mg<=0.2, Si<=0.1) [RHS<=1]` | #25182, #25900 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25187 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #25366, #25528, #25826 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25189 `Ba <- (Al<=0.8, Ca<=3, Na<=0.4, Si<=0.1) [RHS<=1]` | #25586 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25192 `Ba <- (Al<=0.4, Ca<=3, Na<=0.6, Si<=0.1) [RHS<=1]` | #25418 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25511 `Ba <- (Al<=0.2, Ca<=1, ID<=15, Si<=0.7) [RHS<=1]` | #25243, #25247, #25370, #25372 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25921 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #25253, #25500, #25837 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25853 `Ba <- (Al<=0.6, ID<=10, Mg<=0.3, Si<=0.3) [RHS<=1]` | #25263, #25532 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25828 `Ba <- (Al<=0.8, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #25272, #25281, #25311 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25273 `Ba <- (K<=1.3, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #25599, #25942 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25598 `Ba <- (K<=1.3, Na<=0.2, Si<=0.4, Type<=0) [RHS<=1]` | #25277 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25278 `Ba <- (K<=1.2, Mg<=0, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #25303, #25934 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25295 `Ba <- (Ca<=2, ID<=15, Si<=0.1) [RHS<=1]` | #25558 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25579 `Ba <- (Al<=1.2, K<=1.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #25329, #25580 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25908 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #25330 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25587 `Ba <- (Al<=0.7, K<=1.3, Na<=0.4, Si<=0.4) [RHS<=1]` | #25354, #25582, #25589 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25367 `Ba <- (Al<=0.1, ID<=10, Mg<=1.4) [RHS<=1]` | #25458, #25874 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25377 `Ba <- (K<=1.1, Na<=0.1, Si<=0.1) [RHS<=1]` | #25605 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25468 `Ba <- (Al<=0.7, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #25476 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25708 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #25472 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25710 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #25474, #25480 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25707 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #25486 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25747 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #25554 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25622 `Ba <- (Ca<=1, Mg<=0.1, Na<=0.4) [RHS<=1]` | #25899 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25706 `Ba <- (Al<=0.4, ID<=10, Si<=0.5) [RHS<=1]` | #25709 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25898 `Ba <- (Al<=0.6, Ca<=3, Mg<=1.5, Na<=0.7, Si<=0.2) [RHS<=1]` | #25901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26237 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #25948, #25952, #26028, #26029, #26034, #26054, #26057, #26060, #26102, #26103, #26105, #26158, #26232, #26250 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #26240 `Ba <- (Al<=0.3, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0]` | #25949 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26114 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #25950, #25951, #25967, #26055, #26058, #26061, #26121, #26159, #26178, #26246, #26254 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #25969 `Ba <- (Al<=0, K<=0.3, Na<=1, Si<=0.4) [RHS<=0]` | #25966, #26004, #26010, #26071, #26115, #26117, #26118, #26126, #26130, #26146, #26147, #26260, #26269 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #25968 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #26083 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25970 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #26148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25976 `Ba <- (Al<=0.3, K<=0.2, Na<=0.3, Si<=0) [RHS<=0]` | #26091, #26211 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #25981 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #26084 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25994 `Ba <- (Al<=0.1, ID<=15, K<=0.7, Na<=0.1) [RHS<=0]` | #26018, #26041, #26107, #26167, #26233 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #26279 `Fe <- (Ba<=15) [RHS<=1]` | #26273, #26277, #26278, #26281 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #26421 `Fe <- (Al<=0.2, ID<=11, K<=0.7) [RHS<=0]` | #26283, #26308, #26309, #26310, #26381, #26422, #26469, #26470, #26615 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26411 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #26284, #26304, #26305, #26341, #26391, #26423, #26460, #26461, #26462, #26496, #26512, #26536 | condizione ridondante × 12 |
| RHS=Fe, soglia 0 | #26410 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #26285, #26342, #26424 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26419 `Fe <- (Al<=0.2, K<=0.6, Si<=1.5, Type<=2) [RHS<=0]` | #26302, #26577 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26306 `Fe <- (ID<=1, Na<=0.4) [RHS<=0]` | #26493 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26307 `Fe <- (ID<=5, Na<=0.1) [RHS<=0]` | #26484 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26444 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #26336 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26395 `Fe <- (Al<=0.3, ID<=9, Mg<=1.5) [RHS<=0]` | #26337, #26426 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26515 `Fe <- (ID<=9, Mg<=1.5, Na<=0.8) [RHS<=0]` | #26338 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26408 `Fe <- (Al<=0.2, ID<=7) [RHS<=0]` | #26339, #26392, #26417, #26558 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26566 `Fe <- (K<=0, Mg<=1.2, Si<=1.5) [RHS<=0]` | #26387, #26388, #26389, #26390, #26567 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26413 `Fe <- (Al<=0.3, ID<=5) [RHS<=0]` | #26393 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26394 `Fe <- (Al<=0.4, ID<=9, Mg<=0.7) [RHS<=0]` | #26511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26601 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #26401 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26412 `Fe <- (Al<=0.7, ID<=1) [RHS<=0]` | #26495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26481 `Fe <- (K<=0, Mg<=1.2, Na<=1.5) [RHS<=0]` | #26416, #26483 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26418 `Fe <- (Al<=0.2, K<=0.7, Si<=0.8, Type<=2) [RHS<=0]` | #26576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26446 `Fe <- (Al<=0.2, Mg<=1.4, Na<=1.5) [RHS<=0]` | #26447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26457 `Fe <- (ID<=9, K<=0.2, Si<=1.2) [RHS<=0]` | #26458 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26475 `Fe <- (ID<=13, K<=0.1) [RHS<=0]` | #26521 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26476 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #26477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26485 `Fe <- (Al<=0.3, ID<=7, Si<=1.5) [RHS<=0]` | #26579, #26580, #26583 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26513 `Fe <- (ID<=9, Mg<=0.5, Na<=1.2) [RHS<=0]` | #26516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26607 `Fe <- (ID<=9, Na<=0.3, Si<=1.4) [RHS<=0]` | #26550, #26552, #26554, #26609 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #26625 `Type <- (Fe<=15) [RHS<=6]` | #26619, #26620, #26621, #26622, #26623, #26624, #26626 | sbilanciata × 7 |
| RHS=Type, soglia 5 | #26628 `Type <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=5]` | #26630, #26637, #26639, #26640, #26642, #26643, #26645 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #26631 `Type <- (Al<=1.2, Na<=0.1, Si<=0.1) [RHS<=5]` | #26636, #26646 | sbilanciata × 2 |
| RHS=Type, soglia 2 | #26675 `Type <- (ID<=15, Mg<=1.3, Na<=0.3) [RHS<=2]` | #26674, #26768 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #26710 `Type <- (ID<=13) [RHS<=2]` | #26680, #26745, #26749, #26750 | condizione ridondante × 4 |
| RHS=Type, soglia 2 | #26743 `Type <- (Al<=0, Mg<=0.2, Si<=0.1) [RHS<=2]` | #26689, #26692, #26698, #26702, #26705, #26717, #26718, #26720, #26737, #26754, #26755, #26756, #26758, #26759 | condizione ridondante × 14 |
| RHS=Type, soglia 2 | #26765 `Type <- (ID<=15, Mg<=1.1) [RHS<=2]` | #26726, #26734, #26764 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26884 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #26774, #26775, #26780, #26838, #26845, #26898, #26899, #26921, #26939, #26943, #26957, #26961, #26963, #26968, #26971, #26983, #26995, #27006, #27018, #27033, #27049, #27075, #27098 | condizione ridondante × 22; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27072 `Type <- (Ca<=2, ID<=7, Na<=0.5) [RHS<=1]` | #26776, #26965, #26972, #26981, #27007, #27099 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26777 `Type <- (Al<=1.5, ID<=8, Na<=0.3) [RHS<=1]` | #26966, #26982, #27073, #27089 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 1 | #26967 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #26778, #26806, #26820, #26830, #26853, #26859, #26924, #27085 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26798 `Type <- (ID<=2, Si<=1.2) [RHS<=1]` | #26779, #26883, #26913, #26922, #26923, #26964, #26980, #27048, #27071, #27088 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26782 `Type <- (Al<=0.2, ID<=15, Na<=0) [RHS<=1]` | #26788, #26801, #26969, #26973, #26984, #26999, #27059, #27077, #27097 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26783 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #26861, #27060, #27082 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26784 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #26864, #27083 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #27051 `Type <- (Al<=0.2, ID<=4) [RHS<=1]` | #26787 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26909 `Type <- (ID<=14, Mg<=0.5) [RHS<=1]` | #26789, #26790, #26795, #26802, #26813, #26815, #26832, #26837, #26843, #26844, #26855, #26858, #26880, #26881, #26911, #26919, #26920, #26929, #26933, #26935, #26941, #26942, #26945, #26947, #26948, #26949, #26954, #27012, #27015, #27016, #27026 | condizione ridondante × 30; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27020 `Type <- (Al<=0.5, Ca<=2, ID<=15, Mg<=1.5, Si<=0.4) [RHS<=1]` | #26791, #26792, #26805 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26928 `Type <- (Al<=0.2, ID<=15, Mg<=1.4, Na<=1.5) [RHS<=1]` | #26793, #26871, #26926, #26987, #27027, #27105 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Type, soglia 1 | #26946 `Type <- (ID<=15, Mg<=1.4, Si<=0.2) [RHS<=1]` | #26794, #26819 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26877 `Type <- (ID<=15, K<=0.1, Mg<=1.3, Si<=1.5) [RHS<=1]` | #26796, #26803, #26826, #26827, #26828, #26876, #26882, #26932, #26950, #27011, #27021, #27030, #27045 | condizione ridondante × 7; sbilanciata × 6 |
| RHS=Type, soglia 1 | #26797 `Type <- (ID<=1, Si<=1.4) [RHS<=1]` | #26804, #26850, #26885, #26912, #27050 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 1 | #27074 `Type <- (Ca<=1, ID<=9, Na<=0.4) [RHS<=1]` | #26800, #27000, #27086 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26807 `Type <- (Ca<=3, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #26823, #26834, #26854, #26934 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 1 | #26956 `Type <- (ID<=15, Mg<=0.8, Na<=0.4) [RHS<=1]` | #26808, #26809, #26811, #26825, #26833, #27046 | condizione ridondante × 6 |
| RHS=Type, soglia 1 | #26810 `Type <- (Ca<=2, ID<=13, Mg<=1.5, Na<=0.2) [RHS<=1]` | #26817, #26822, #26831, #26856, #26931 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Type, soglia 1 | #26940 `Type <- (Ca<=2, ID<=9, Mg<=1.4) [RHS<=1]` | #26812 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26955 `Type <- (ID<=15, Mg<=1, Na<=0.3) [RHS<=1]` | #26816, #26821, #26824, #26836, #26847, #26857, #26930, #26936 | condizione ridondante × 8 |
| RHS=Type, soglia 1 | #26818 `Type <- (ID<=8, Mg<=1.5, Na<=0.6, Si<=0.4) [RHS<=1]` | #26997, #27003, #27079 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26829 `Type <- (ID<=15, K<=0, Mg<=1.4, Na<=1.5) [RHS<=1]` | #26878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26839 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #26901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26840 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #26900, #26944, #26975, #27005, #27040, #27081, #27092, #27102 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Type, soglia 1 | #26903 `Type <- (Al<=0.4, ID<=15, Si<=0) [RHS<=1]` | #26867, #26906, #26998, #27100, #27107, #27112 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #26927 `Type <- (Al<=0.5, ID<=14, Mg<=1.5, Na<=0.5) [RHS<=1]` | #26872, #26873, #26887, #26992, #26993 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #27002 `Type <- (Fe<=0, ID<=15, Mg<=0.6) [RHS<=1]` | #26874, #26907, #26908, #26914, #26915, #26917, #26918, #27019, #27023, #27025, #27067, #27069, #27070 | condizione ridondante × 13 |
| RHS=Type, soglia 1 | #27058 `Type <- (Al<=0.1, Ca<=2, ID<=15, Na<=0.3) [RHS<=1]` | #26888 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27062 `Type <- (Al<=0.4, Ca<=1, ID<=14, Na<=0.4) [RHS<=1]` | #26889, #26892, #26988, #26991 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #27065 `Type <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.3) [RHS<=1]` | #26890, #26989 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #27061 `Type <- (Al<=0.2, Ca<=1, ID<=15, Na<=0.5) [RHS<=1]` | #26891 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27106 `Type <- (Al<=0.4, Ca<=2, ID<=13, Si<=0.4) [RHS<=1]` | #26894, #27109 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26962 `Type <- (Al<=0.1, Ca<=1, ID<=13) [RHS<=1]` | #26895, #26925, #27042, #27063, #27064, #27104 | condizione ridondante × 6 |
| RHS=Type, soglia 1 | #27028 `Type <- (Al<=0.5, ID<=15, Mg<=1.5, Si<=0.1) [RHS<=1]` | #26897, #27034, #27103 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26904 `Type <- (Al<=0.2, ID<=9, Si<=0.6) [RHS<=1]` | #27084 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26905 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #27029, #27087, #27108 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26996 `Type <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #27004, #27080 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27113 `Type <- (Al<=1.5, ID<=1, Na<=0.7) [RHS<=0]` | #27152, #27253, #27278, #27313, #27316, #27321, #27325, #27336, #27346, #27392, #27402, #27410, #27423, #27436 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Type, soglia 0 | #27116 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #27317, #27412, #27438 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #27117 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #27274, #27318, #27413, #27416, #27439 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27119 `Type <- (Al<=1.5, ID<=2, Na<=0.2) [RHS<=0]` | #27281, #27320, #27326, #27415, #27441 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #27162 `Type <- (ID<=3, K<=0.3, Si<=0) [RHS<=0]` | #27120, #27123, #27143, #27144, #27183, #27188, #27202, #27210, #27212, #27242, #27262, #27263, #27339, #27340, #27354, #27367, #27371, #27372, #27398, #27400, #27434, #27443, #27444 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #27319 `Type <- (ID<=6, K<=0.3, Na<=0) [RHS<=0]` | #27130, #27135, #27145, #27180, #27264, #27275, #27352 | condizione ridondante × 7 |
| RHS=Type, soglia 0 | #27131 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27139, #27156, #27273 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #27134 `Type <- (Ca<=1, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #27142, #27160 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27267 `Type <- (Al<=0.2, ID<=6, Mg<=0.2, Na<=0.3) [RHS<=0]` | #27272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27315 `Type <- (ID<=2, K<=0.3, Na<=0.4) [RHS<=0]` | #27437 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27338 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #27349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ca, soglia RHS=11) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 16480 | `Ca <- (Na<=1.5) [RHS<=11]` | 966 |
| 16483 | `Ca <- (Ba<=15) [RHS<=11]` | 1236 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 78.02%; il minimo è 78.02%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 27445 a 14326 regole riduce il termine quadratico di circa **3.7 volte** ((27445/14326)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 9830 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_22_4/soglia_15/rfd_potate_glass_22_4_soglia_15.csv`
