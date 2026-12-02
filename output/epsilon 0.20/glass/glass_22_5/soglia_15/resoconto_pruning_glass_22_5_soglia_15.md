# Potatura semantica delle RFD — glass_22_5, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_glass.csv`
- Dataset: `glass_22_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 27445 |
| RFD dopo il pruning | 15459 |
| RFD rimosse | 11986 |
| Riduzione | 43.7% |
| Gruppi (RHS, soglia RHS) | 106 |
| Cluster totali | 15459 |
| Cluster con più di una RFD | 2569 |
| Cluster da una sola RFD | 12890 |
| RFD con donor set vuoto (non fuse) | 11566 |
| Stima del fattore quadratico (iniziali/finali)^2 | 3.15x |

## Lettura del risultato

La riduzione è 43.7% (11986 regole su 27445). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 2569 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=4. Cluster di 10 regole; rappresentante scelta: #17384 `Ca <- (Al<=0.4, K<=0.8, Mg<=1.5, Na<=1.1) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 17358 | `Ca <- (Al<=0.9, K<=0.4, Mg<=1.5, Si<=1.5) [RHS<=4]` | 4 | 237 | 1.2140 | 0.1186 | sbilanciata (somma distanze 1.2140 contro 0.4430) |
| 17384 | `Ca <- (Al<=0.4, K<=0.8, Mg<=1.5, Na<=1.1) [RHS<=4]` | 4 | 237 | 0.4430 | 0.0000 | **rappresentante** |
| 17642 | `Ca <- (Al<=0.4, Ba<=2, K<=1.1, Mg<=1.5, Na<=1.1) [RHS<=4]` | 5 | 235 | 0.4381 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #17642 ha 5 attributi LHS contro 4 di #17384, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=K, soglia RHS=0.6. Cluster di 48 regole; rappresentante scelta: #14585 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 14582 | `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | 4 | 9 | 5.7929 | 0.1000 | sbilanciata (somma distanze 5.7929 contro 2.2909) |
| 14585 | `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | 4 | 10 | 2.2909 | 0.0000 | **rappresentante** |
| 14587 | `K <- (Al<=0.4, Ba<=0, ID<=5, Mg<=1.3) [RHS<=0.6]` | 4 | 10 | 2.2909 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 15249 | `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | 4 | 10 | 3.8909 | 0.1000 | sbilanciata (somma distanze 3.8909 contro 2.2909) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #14585 ha la somma di distanze minima (2.2909). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #14582 (5.7929). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.5 | #14 `Na <- (Ba<=2, ID<=1, Mg<=1.5, Si<=0.6) [RHS<=1.5]` | #12, #349 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #15 `Na <- (Ba<=2, ID<=1, Mg<=0.1, Si<=0.7) [RHS<=1.5]` | #53, #310 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #328 `Na <- (Ca<=1, ID<=14, Mg<=0.2, Si<=0.6) [RHS<=1.5]` | #39, #163, #167, #170, #177, #204, #245, #247, #249, #250, #269, #270, #278 | condizione ridondante × 13 |
| RHS=Na, soglia 1.5 | #358 `Na <- (Ba<=2, ID<=15, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1.5]` | #40, #103, #131, #370 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #201 `Na <- (Ca<=2, ID<=15, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=1.5]` | #41, #42, #136, #137 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #164 `Na <- (Al<=0.7, Ca<=2, ID<=12, Mg<=0.4, Si<=0.6) [RHS<=1.5]` | #43, #44 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #244 `Na <- (Ca<=1, ID<=5, K<=0.4, Mg<=1.5, Si<=1) [RHS<=1.5]` | #46 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #138 `Na <- (Al<=0.9, Ca<=1, ID<=15, Mg<=1.3, Si<=0.7, Type<=0) [RHS<=1.5]` | #51, #140, #141 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #294 `Na <- (ID<=7, Mg<=0.5, Si<=0.2) [RHS<=1.5]` | #52, #99, #339, #372, #373 | condizione ridondante × 5 |
| RHS=Na, soglia 1.5 | #318 `Na <- (Al<=0.3, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=1.5]` | #68, #115 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #322 `Na <- (Al<=0.4, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=1.5]` | #71, #114 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #100 `Na <- (Al<=0.9, ID<=15, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1.5]` | #265, #267 | condizione ridondante × 2 |
| RHS=Na, soglia 1.5 | #357 `Na <- (Al<=0.9, ID<=9, K<=0.4, Si<=0.1) [RHS<=1.5]` | #101, #166, #214, #241, #242, #291, #334 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #293 `Na <- (ID<=15, Mg<=0.2, Si<=0.2) [RHS<=1.5]` | #102, #104, #157, #158, #160, #161, #337, #338, #341 | condizione ridondante × 9 |
| RHS=Na, soglia 1.5 | #352 `Na <- (Al<=0.9, ID<=1, Mg<=1.5, Si<=1) [RHS<=1.5]` | #105 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #112 `Na <- (Al<=0.3, Ca<=2, K<=0.3, Mg<=0.8, Si<=0.6, Type<=0) [RHS<=1.5]` | #113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #185 `Na <- (ID<=8, Si<=0.1, Type<=0) [RHS<=1.5]` | #132, #218, #292, #295, #340 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.5 | #153 `Na <- (Al<=0.3, Ca<=1, ID<=13, Mg<=0.7, Si<=0.8) [RHS<=1.5]` | #133, #135, #152, #159, #162, #174, #276, #277, #286 | condizione ridondante × 5; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.5 | #169 `Na <- (Al<=0.2, Ca<=2, ID<=15, Mg<=0.2, Si<=0.9) [RHS<=1.5]` | #134 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #139 `Na <- (Al<=0.8, Ca<=1, ID<=4, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.5]` | #272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #149 `Na <- (Ca<=1, Fe<=0, ID<=7, Mg<=1.5, Si<=0.5) [RHS<=1.5]` | #227 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #173 `Na <- (Al<=0.8, Ca<=1, ID<=6, Mg<=0.3, Si<=1) [RHS<=1.5]` | #151, #172, #256, #273, #284, #285 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #331 `Na <- (Ca<=1, ID<=4, Mg<=0.5, Si<=0.6) [RHS<=1.5]` | #176, #203, #257 | condizione ridondante × 3 |
| RHS=Na, soglia 1.5 | #332 `Na <- (Ca<=1, ID<=7, Mg<=0.5, Si<=0.5) [RHS<=1.5]` | #178, #199, #258, #259, #264, #266 | condizione ridondante × 6 |
| RHS=Na, soglia 1.5 | #183 `Na <- (Al<=1.2, Ca<=1, ID<=15, Mg<=0.1, Si<=0.7) [RHS<=1.5]` | #200, #248, #254, #268 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #226 `Na <- (Al<=0.9, Ca<=1, Fe<=0, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=1.5]` | #230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.5 | #290 `Na <- (Al<=0.4, ID<=8, Si<=0.1) [RHS<=1.5]` | #243, #343, #353, #356 | condizione ridondante × 4 |
| RHS=Na, soglia 1.5 | #346 `Na <- (Al<=0.1, ID<=10, Mg<=0.5, Si<=1) [RHS<=1.5]` | #261 | condizione ridondante × 1 |
| RHS=Na, soglia 1.5 | #329 `Na <- (Ca<=1, ID<=15, Mg<=0.2, Si<=0.3) [RHS<=1.5]` | #336, #348 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.5 | #342 `Na <- (Al<=0.2, ID<=13, Mg<=1.3, Si<=0.2) [RHS<=1.5]` | #344, #345, #347 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.4 | #446 `Na <- (Ca<=1, ID<=14, K<=0.3, Mg<=0.2, Si<=1) [RHS<=1.4]` | #407, #409, #410, #414, #440, #448, #449, #451, #453, #476, #477, #487, #488, #492, #495, #496 | condizione ridondante × 12; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #456 `Na <- (Ca<=1, ID<=7, K<=0.4, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #411, #486 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #558 `Na <- (Ca<=2, ID<=7, K<=0.4, Si<=0.1) [RHS<=1.4]` | #433, #434, #436, #470, #490, #544, #645 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #643 `Na <- (Al<=0.8, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.4]` | #437, #644 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #540 `Na <- (Al<=0.1, ID<=15, K<=0.4, Mg<=1.4, Si<=1) [RHS<=1.4]` | #439, #475, #479, #480, #481, #568, #618, #680 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.4 | #493 `Na <- (Al<=0.4, Ca<=1, ID<=14, K<=0.4, Mg<=0.1, Si<=0.9) [RHS<=1.4]` | #441 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #474 `Na <- (Al<=0.3, Ca<=1, ID<=14, K<=0.4, Mg<=1.5, Si<=0.8) [RHS<=1.4]` | #442, #494 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #444 `Na <- (Ca<=2, ID<=11, K<=0.4, Mg<=0.2, Si<=0.2) [RHS<=1.4]` | #454, #455, #460, #485, #543, #545, #554, #555, #569 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #461 `Na <- (Ca<=2, ID<=7, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.4]` | #542 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #527 `Na <- (Al<=0.2, Ca<=2, K<=0.3, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.4]` | #535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #534 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Mg<=1.5, Si<=1, Type<=0) [RHS<=1.4]` | #530, #537, #538 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.4 | #632 `Na <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=1.4]` | #546, #619 | condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #631 `Na <- (Al<=0.1, ID<=8, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #547, #617, #633, #634, #635 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Na, soglia 1.4 | #566 `Na <- (Al<=0.4, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.4]` | #701 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #596 `Na <- (Al<=0.1, Mg<=1.3, Si<=0.6, Type<=0) [RHS<=1.4]` | #700 | condizione ridondante × 1 |
| RHS=Na, soglia 1.4 | #691 `Na <- (Al<=0.1, K<=0.1, Mg<=1.5, Si<=0.8, Type<=1) [RHS<=1.4]` | #667, #695 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #741 `Na <- (Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Si<=0.7) [RHS<=1.3]` | #718, #723, #743, #770, #784, #787 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Na, soglia 1.3 | #742 `Na <- (Ca<=1, ID<=11, K<=0.4, Mg<=0.2, Si<=0.3) [RHS<=1.3]` | #719, #726, #783, #785, #800, #837, #839, #848, #870 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 1.3 | #737 `Na <- (Ca<=1, ID<=7, K<=0.4, Mg<=0.3, Si<=0.9) [RHS<=1.3]` | #720, #721, #722, #739, #749, #750, #752, #845 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Na, soglia 1.3 | #738 `Na <- (Ca<=1, ID<=7, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.3]` | #836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #755 `Na <- (Ca<=2, ID<=5, K<=0.4, Mg<=1.5, Si<=0.2) [RHS<=1.3]` | #849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #824 `Na <- (Al<=0.1, ID<=9, K<=0.3, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #775, #776, #778, #780, #827, #834, #867, #868 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.3 | #953 `Na <- (Al<=0.1, ID<=15, Mg<=0.2, Si<=1) [RHS<=1.3]` | #779, #786, #825, #835, #869, #939, #1004 | condizione ridondante × 7 |
| RHS=Na, soglia 1.3 | #788 `Na <- (Al<=0.1, ID<=8, Si<=0.2) [RHS<=1.3]` | #826, #838, #840, #841, #946, #951, #952, #978 | condizione ridondante × 8 |
| RHS=Na, soglia 1.3 | #808 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Mg<=1.5, Si<=0.7, Type<=0) [RHS<=1.3]` | #819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #813 `Na <- (Al<=0.4, Ca<=2, K<=0.2, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.3]` | #817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #820 `Na <- (Al<=0.2, Ca<=2, K<=0.4, Mg<=0.3, Si<=0.5, Type<=0) [RHS<=1.3]` | #821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #1040 `Na <- (Al<=0.4, K<=0.1, Mg<=0.1, Si<=0.3, Type<=1) [RHS<=1.3]` | #823 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #855 `Na <- (Al<=0.2, Ca<=2, K<=0.1, Si<=0.1) [RHS<=1.3]` | #926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #862 `Na <- (Al<=0.3, Ca<=1, K<=0.1, Si<=0.1) [RHS<=1.3]` | #903, #904, #959, #967, #969, #970, #1002, #1016, #1019 | condizione ridondante × 9 |
| RHS=Na, soglia 1.3 | #911 `Na <- (Al<=0.1, Mg<=0.3, Si<=0.5, Type<=0) [RHS<=1.3]` | #1009, #1011, #1020 | condizione ridondante × 3 |
| RHS=Na, soglia 1.3 | #912 `Na <- (Al<=0.1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=1.3]` | #917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.3 | #927 `Na <- (Al<=0.2, K<=0.1, Mg<=1.5, Si<=0) [RHS<=1.3]` | #936, #991, #1017 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #992 `Na <- (Al<=0.1, K<=0.1, Si<=0.5, Type<=0) [RHS<=1.3]` | #1028 | condizione ridondante × 1 |
| RHS=Na, soglia 1.3 | #1031 `Na <- (Al<=0.4, K<=0.2, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.3]` | #1014, #1036 | sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #1229 `Na <- (Ca<=1, ID<=2, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1064, #1099, #1100, #1254, #1261 | condizione ridondante × 5 |
| RHS=Na, soglia 1.2 | #1231 `Na <- (Ca<=2, ID<=1, Mg<=1.5, Si<=0.6) [RHS<=1.2]` | #1069, #1244, #1257, #1344 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #1073 `Na <- (ID<=5, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #1098, #1156, #1183, #1298 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1074 `Na <- (ID<=9, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #1085, #1088, #1104, #1118, #1119, #1148, #1157, #1168, #1184, #1312, #1330, #1331 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1075 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #1076, #1091, #1182, #1185, #1306, #1307, #1332 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1077 `Na <- (ID<=3, K<=0.4, Si<=0.2, Type<=0) [RHS<=1.2]` | #1180, #1308 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1228 `Na <- (Ca<=1, ID<=2, Mg<=0.1, Si<=0.7) [RHS<=1.2]` | #1101, #1107 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1294 `Na <- (Al<=0.7, ID<=15, K<=0.1, Si<=0.1) [RHS<=1.2]` | #1105, #1311 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1268 `Na <- (Al<=0.1, ID<=3, Mg<=1.5, Si<=1) [RHS<=1.2]` | #1106, #1127, #1128, #1245, #1259, #1356 | condizione ridondante × 6 |
| RHS=Na, soglia 1.2 | #1123 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #1197, #1246, #1273 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #1144 `Na <- (ID<=3, K<=0.4, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1.2]` | #1169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1213 `Na <- (Ca<=2, ID<=2, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.2]` | #1173, #1260 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #1276 `Na <- (Al<=0.8, ID<=1, Mg<=1.5, Si<=1) [RHS<=1.2]` | #1191, #1345 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #1241 `Na <- (Al<=0.4, K<=0.1, Mg<=0.5, Si<=0) [RHS<=1.2]` | #1315, #1322, #1335, #1337 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #1275 `Na <- (Al<=0.7, ID<=2, Mg<=1.5, Si<=0.4) [RHS<=1.2]` | #1243, #1343 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #1408 `Na <- (ID<=5, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1357, #1360, #1414 | condizione ridondante × 3 |
| RHS=Na, soglia 1.1 | #1369 `Na <- (Ca<=1, ID<=7, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1358, #1361, #1363, #1406, #1409, #1410, #1421, #1422, #1423, #1442, #1446, #1447, #1449, #1451, #1459, #1460, #1461, #1462, #1475, #1477 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Na, soglia 1.1 | #1373 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #1359, #1413, #1448 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #1366 `Na <- (Al<=0.1, Ca<=2, K<=0.1, Si<=0) [RHS<=1.1]` | #1390, #1391, #1393, #1403, #1434, #1435, #1439, #1470, #1473, #1474 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 3 |
| RHS=Na, soglia 1.1 | #1436 `Na <- (Al<=0.3, Ca<=3, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #1437, #1484 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.1 | #1471 `Na <- (Al<=0.4, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #1440, #1485, #1486 | condizione ridondante × 3 |
| RHS=Na, soglia 1 | #1503 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #1499, #1513, #1521, #1534 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #1563 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #1568, #1590, #1591, #1593 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.5 | #1939 `Mg <- (Ca<=1, ID<=4, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1826, #1940, #2071, #2103, #2113 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.5 | #1829 `Mg <- (Al<=0.5, ID<=2, K<=0.1, Si<=0.8, Type<=0) [RHS<=1.5]` | #1915, #2052 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1963 `Mg <- (Al<=0.8, Ca<=0, K<=0.2, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1830, #1976, #1983, #1991 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1989 `Mg <- (Al<=0.5, Ca<=2, Na<=0, Si<=0.8, Type<=2) [RHS<=1.5]` | #1831, #1833, #1834, #2027, #2028, #2029, #2059, #2106 | condizione ridondante × 8 |
| RHS=Mg, soglia 1.5 | #1898 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.9) [RHS<=1.5]` | #1832, #1952, #1965, #1972, #1994, #2030, #2082, #2088, #2095, #2109, #2137 | condizione ridondante × 11 |
| RHS=Mg, soglia 1.5 | #1973 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1835, #1999 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1896 `Mg <- (Al<=0.6, Ca<=0, Na<=0.2, Si<=0.9) [RHS<=1.5]` | #1837, #1977, #1981, #2057, #2079, #2080, #2081, #2093, #2134 | condizione ridondante × 9 |
| RHS=Mg, soglia 1.5 | #1872 `Mg <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1.5]` | #1840, #1967, #2084 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1937 `Mg <- (Ca<=1, ID<=4, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1843, #1855, #1859, #1885, #1887, #1890, #1893, #1914, #1916, #2009, #2012, #2024, #2025, #2100, #2101, #2102, #2116 | condizione ridondante × 17 |
| RHS=Mg, soglia 1.5 | #1845 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.5) [RHS<=1.5]` | #1946, #1957, #2022, #2031, #2077, #2078, #2085, #2089, #2090, #2091, #2096 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #2013 `Mg <- (Al<=0.5, Ca<=1, ID<=2, Na<=1) [RHS<=1.5]` | #1860, #2014, #2016, #2039, #2069, #2070, #2127 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.5 | #1906 `Mg <- (Al<=0.4, Ca<=2, Na<=0, Si<=0.3) [RHS<=1.5]` | #1862, #1871, #1881, #1920, #1921, #1922, #1961, #1971, #1982, #1992, #2007, #2037, #2049, #2065, #2066, #2067, #2097, #2105, #2111, #2112 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #2040 `Mg <- (Al<=0, ID<=10, K<=0.1, Na<=1.1) [RHS<=1.5]` | #1863, #2003, #2010, #2041, #2042, #2060, #2128, #2129, #2131 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1905 `Mg <- (Al<=0.2, Ca<=2, Na<=0, Si<=0.4) [RHS<=1.5]` | #1865, #1877, #1880, #1883, #1960, #1962, #1969, #1996, #2015, #2035, #2038, #2044, #2061, #2140, #2141, #2142, #2143, #2144, #2145 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Mg, soglia 1.5 | #1866 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.5, Si<=0.3) [RHS<=1.5]` | #1867, #1868, #1894, #1895, #2050 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #1869 `Mg <- (Al<=0.3, ID<=10, K<=0.1, Na<=0.2, Si<=0.1) [RHS<=1.5]` | #1924, #1934 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1873 `Mg <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.2, Type<=1) [RHS<=1.5]` | #1879, #2075 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1899 `Mg <- (Al<=0.1, Ca<=1, Na<=0.6, Si<=0.2) [RHS<=1.5]` | #1958, #1966, #2118, #2136 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Mg, soglia 1.5 | #1900 `Mg <- (Al<=0.8, Ca<=1, Na<=0.4, Si<=0) [RHS<=1.5]` | #1901, #1955, #1968, #1995, #2000, #2087 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1903 `Mg <- (Al<=0.4, Ca<=1, Na<=0.2, Si<=0.1) [RHS<=1.5]` | #1985 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1908 `Mg <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.3) [RHS<=1.5]` | #1951, #1993 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #2046 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.5) [RHS<=1.5]` | #1918, #2063 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.5 | #2005 `Mg <- (Al<=0.6, ID<=12, Na<=0, Si<=0.3) [RHS<=1.5]` | #1923, #1990, #2076, #2114 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.5 | #1929 `Mg <- (Al<=0.5, Ca<=1, ID<=3, Na<=0.5, Si<=1) [RHS<=1.5]` | #1926, #2064 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1930 `Mg <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.5, Si<=1.1) [RHS<=1.5]` | #2062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1932 `Mg <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.8, Si<=0.1) [RHS<=1.5]` | #1936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1984 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0.2, Type<=4) [RHS<=1.5]` | #1954, #1956, #1974, #2058 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #1964 `Mg <- (Al<=0.8, Ca<=1, K<=0, Na<=0.8, Si<=0) [RHS<=1.5]` | #1979 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.5 | #1988 `Mg <- (Al<=0.3, Ca<=2, Na<=0, Si<=1.5, Type<=2) [RHS<=1.5]` | #2054, #2055, #2056, #2107, #2108 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.5 | #2068 `Mg <- (Al<=0.1, ID<=3, Si<=0.2) [RHS<=1.5]` | #2006 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.5 | #2008 `Mg <- (Al<=0.1, ID<=3, Na<=0.5, Si<=1.4) [RHS<=1.5]` | #2017, #2045 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.5 | #2021 `Mg <- (Al<=0.6, Ba<=2, Ca<=1, Fe<=0, Na<=0.5, Si<=0) [RHS<=1.5]` | #2139, #2146 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.4 | #2147 `Mg <- (Al<=0.1, ID<=2, Na<=0.9) [RHS<=1.4]` | #2173, #2218, #2221 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.4 | #2229 `Mg <- (Al<=0.2, Ca<=2, ID<=2, Na<=0.9) [RHS<=1.4]` | #2148, #2166, #2167, #2168, #2177, #2178, #2188, #2244, #2252, #2279, #2280 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.4 | #2207 `Mg <- (Al<=0.5, Ca<=1, K<=0.2, Na<=0.5, Si<=0) [RHS<=1.4]` | #2150, #2208, #2263, #2265 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2194 `Mg <- (Al<=0.4, Ba<=0, Ca<=1, Na<=0, Si<=1.5) [RHS<=1.4]` | #2151, #2210, #2212 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2160 `Mg <- (Al<=0, K<=0.3, Na<=0.2, Type<=0) [RHS<=1.4]` | #2152, #2154, #2201, #2202, #2213, #2214 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.4 | #2161 `Mg <- (Al<=0, K<=0.1, Na<=0.4, Type<=0) [RHS<=1.4]` | #2155, #2170, #2172, #2190, #2191, #2193, #2226, #2227, #2247, #2257, #2285, #2286 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2159 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.4]` | #2196, #2200 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.4 | #2222 `Mg <- (Al<=0.3, ID<=5, Na<=0.2, Si<=0.3) [RHS<=1.4]` | #2169 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.4 | #2223 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2189, #2249, #2256 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2192 `Mg <- (Ca<=2, ID<=2, Na<=0.9, Si<=0.3) [RHS<=1.4]` | #2273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2195 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, Na<=0.6, Si<=0.2) [RHS<=1.4]` | #2204, #2206, #2293 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.4 | #2275 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.2) [RHS<=1.4]` | #2198, #2199, #2266, #2289, #2292 | condizione ridondante × 5 |
| RHS=Mg, soglia 1.4 | #2209 `Mg <- (Al<=0.2, Ca<=1, K<=0.3, Na<=0.1, Si<=0.7) [RHS<=1.4]` | #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.4 | #2228 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=1) [RHS<=1.4]` | #2261, #2284 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2298 `Mg <- (Al<=0.1, ID<=15, Na<=0) [RHS<=1.3]` | #2327, #2335, #2337, #2348, #2355, #2356, #2359, #2366, #2411, #2420, #2421, #2422, #2424, #2439, #2448, #2452, #2463, #2475, #2478, #2484, #2491, #2523, #2524, #2544, #2629, #2630 | condizione ridondante × 26 |
| RHS=Mg, soglia 1.3 | #2299 `Mg <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=1.3]` | #2481, #2494, #2534 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2322 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0) [RHS<=1.3]` | #2300, #2302, #2358, #2372, #2434, #2435, #2444, #2465, #2514, #2516, #2538, #2540, #2541, #2626 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2407 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, Na<=0.9, Si<=0.9) [RHS<=1.3]` | #2303, #2306, #2414, #2508, #2515, #2582 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2350 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1.3]` | #2304, #2367, #2405, #2415, #2431, #2560, #2562, #2563, #2564, #2567, #2571, #2573, #2600, #2627 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2449 `Mg <- (Al<=0.4, Ca<=1, K<=0.2, Na<=0, Si<=0.8) [RHS<=1.3]` | #2307, #2308, #2309, #2459, #2517, #2518, #2519, #2547, #2588 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2310 `Mg <- (Al<=0, Ba<=0, K<=0.1, Si<=0.2, Type<=2) [RHS<=1.3]` | #2333, #2561 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2313 `Mg <- (ID<=1, Na<=0.2) [RHS<=1.3]` | #2486, #2610 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2326 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.4, Si<=0.3) [RHS<=1.3]` | #2329 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2593 `Mg <- (ID<=1, K<=0.3, Na<=0.9) [RHS<=1.3]` | #2330, #2396, #2479, #2485, #2493, #2503, #2611, #2621, #2623 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2531 `Mg <- (Al<=0.1, K<=0, Na<=0.3, Si<=0.3) [RHS<=1.3]` | #2334, #2338, #2433 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2528 `Mg <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1.3]` | #2336, #2339, #2340, #2446, #2530, #2545, #2597 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.3 | #2371 `Mg <- (Al<=0.1, Ca<=2, Na<=0.1, Si<=0.1) [RHS<=1.3]` | #2343, #2425 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2347 `Mg <- (Al<=0.1, Ca<=1, Na<=0.1, Si<=0.7) [RHS<=1.3]` | #2427, #2466 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2353 `Mg <- (Al<=0, Ca<=1, Na<=0.2, Si<=0.9) [RHS<=1.3]` | #2354, #2370, #2410, #2419, #2437, #2438, #2445, #2461, #2462, #2477, #2598 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 1.3 | #2357 `Mg <- (Al<=0.4, Ca<=1, Na<=0, Si<=0.3) [RHS<=1.3]` | #2380, #2381, #2382, #2406, #2447, #2457, #2458, #2470, #2532, #2537, #2548, #2554, #2555, #2556, #2589, #2602, #2603 | condizione ridondante × 17 |
| RHS=Mg, soglia 1.3 | #2360 `Mg <- (Al<=0.4, Ca<=0, Na<=0.5, Si<=0.2) [RHS<=1.3]` | #2412, #2467, #2474, #2583 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.3 | #2364 `Mg <- (Al<=0.4, Ca<=0, Na<=0.2, Si<=0.9) [RHS<=1.3]` | #2539, #2543 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2490 `Mg <- (Al<=0.6, ID<=8, Na<=0, Si<=0.3) [RHS<=1.3]` | #2376, #2473, #2566, #2604 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.3 | #2397 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #2378, #2489 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2383 `Mg <- (Al<=0.3, Ca<=2, ID<=3, Na<=0.4, Si<=1) [RHS<=1.3]` | #2389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2398 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=1.3]` | #2384, #2495 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2488 `Mg <- (Al<=0.3, ID<=4, Na<=0.2, Si<=0.3) [RHS<=1.3]` | #2386 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2390 `Mg <- (Al<=0.4, Ca<=1, ID<=12, Na<=0.2, Si<=0.3) [RHS<=1.3]` | #2590 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2392 `Mg <- (Al<=0, Ca<=2, ID<=15, Na<=1, Si<=0.2) [RHS<=1.3]` | #2403, #2592 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2496 `Mg <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1.3]` | #2393, #2535, #2551, #2552 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.3 | #2622 `Mg <- (Ca<=2, ID<=2, Na<=0.2) [RHS<=1.3]` | #2400, #2487, #2507 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.3 | #2429 `Mg <- (Al<=0.2, Ca<=1, K<=0.2, Na<=0.1, Si<=0.9) [RHS<=1.3]` | #2428, #2546 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2441 `Mg <- (Al<=0.4, Ca<=1, K<=0.3, Na<=0.2, Si<=0.1) [RHS<=1.3]` | #2542 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2453 `Mg <- (Al<=0.3, Ca<=1, K<=0.2, Na<=0, Si<=1.5) [RHS<=1.3]` | #2472, #2549 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2480 `Mg <- (Al<=0.5, Ca<=1, ID<=1, Na<=1.5) [RHS<=1.3]` | #2557, #2612 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.3 | #2527 `Mg <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1.3]` | #2500 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.3 | #2624 `Mg <- (Ca<=4, ID<=2, Na<=0.1) [RHS<=1.3]` | #2616 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #2666 `Mg <- (Al<=0.9, Ca<=0, K<=0.1, Na<=0.4, Si<=0.2) [RHS<=1.2]` | #2634, #2667, #2668, #2683, #2711, #2728, #2732, #2742 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.2 | #2639 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Type<=0) [RHS<=1.2]` | #2635, #2684, #2716 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.2 | #2656 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.9) [RHS<=1.2]` | #2642, #2645, #2660, #2661, #2665, #2725, #2729, #2737, #2738 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #2643 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.1, Na<=0.5) [RHS<=1.2]` | #2686, #2687, #2688, #2689, #2690, #2691, #2722, #2723, #2726, #2730, #2731, #2733 | condizione ridondante × 12 |
| RHS=Mg, soglia 1.2 | #2647 `Mg <- (Ca<=1, K<=0, Na<=0.3, Si<=0) [RHS<=1.2]` | #2649, #2651, #2652, #2653, #2669, #2670, #2672, #2673, #2695, #2696, #2699, #2704, #2718, #2743, #2745 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #2680 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=1.1, Type<=0) [RHS<=1.2]` | #2685, #2741 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #2681 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0, Type<=2) [RHS<=1.2]` | #2700, #2701, #2702, #2703, #2706, #2710, #2713 | condizione ridondante × 7 |
| RHS=Mg, soglia 1.2 | #2715 `Mg <- (Al<=0, Ba<=0, Ca<=2, K<=0.1, Si<=0.2, Type<=0) [RHS<=1.2]` | #2717 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2749 `Mg <- (Al<=0.8, Ba<=0, Ca<=0, Na<=0.4, Si<=0.5, Type<=0) [RHS<=1.1]` | #2751, #2753, #2820 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.1 | #2764 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.5) [RHS<=1.1]` | #2783, #2784, #2786, #2798, #2817, #2822, #2827, #2828, #2830 | condizione ridondante × 9 |
| RHS=Mg, soglia 1.1 | #2772 `Mg <- (Al<=0.3, Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #2804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2867 `Mg <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=1.1]` | #2775, #2812, #2815, #2883 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #2818 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.1, Na<=0.5, Type<=4) [RHS<=1.1]` | #2826, #2835 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #2884 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #2885, #2886, #2980, #2989, #3015, #3091 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #3099 `Mg <- (Ca<=0, Na<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #2890, #2892, #2970, #2971, #3040 | condizione ridondante × 5 |
| RHS=Mg, soglia 1 | #2944 `Mg <- (Al<=0, Ca<=2, K<=0.4, Na<=0.6, Si<=0.1) [RHS<=1]` | #2893, #2947, #2960, #2965, #3062, #3097, #3098, #3111 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #3012 `Mg <- (Al<=0, K<=0.1, Na<=1, Si<=0.1) [RHS<=1]` | #2895, #2912 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #2896 `Mg <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.4, Type<=4) [RHS<=1]` | #2902, #2904, #2946, #2956, #2958, #2990, #2991, #2997, #3001, #3006, #3007, #3008, #3033, #3034, #3039, #3043, #3044, #3049, #3050, #3070 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 1 | #3021 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.5) [RHS<=1]` | #2910, #3054 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #2916 `Mg <- (Al<=0, Ca<=2, Na<=0.3, Si<=0.1) [RHS<=1]` | #2942, #2967, #2968, #3035 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3090 `Mg <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=1]` | #2933, #2994 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #3089 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #2977, #2981, #2993, #2995, #3055, #3114 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3069 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.3, Na<=0.6, Si<=0.6) [RHS<=1]` | #3005, #3071 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #3016 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.2) [RHS<=1]` | #3018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3293 `Mg <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=0.9]` | #3125, #3304, #3393, #3396, #3466 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #3334 `Mg <- (Al<=0, Ca<=1, ID<=14, Si<=0.5) [RHS<=0.9]` | #3129, #3170, #3179, #3241, #3309, #3310, #3312, #3335, #3360, #3464, #3483 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.9 | #3196 `Mg <- (Al<=0, Ca<=2, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #3131, #3263, #3264, #3266, #3294, #3297, #3303 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.9 | #3149 `Mg <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #3408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3150 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #3151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3153 `Mg <- (Al<=0.2, ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=0.9]` | #3154, #3221 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #3242 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #3155, #3222, #3235, #3473 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3496 `Mg <- (Ca<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #3168, #3234, #3322 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #3243 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3169, #3236 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #3171 `Mg <- (Al<=0.3, ID<=15, K<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #3240, #3311, #3314 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #3367 `Mg <- (Al<=0.3, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #3172, #3173, #3174, #3176, #3342, #3344, #3345, #3383, #3409, #3469, #3470, #3471 | condizione ridondante × 12 |
| RHS=Mg, soglia 0.9 | #3175 `Mg <- (Al<=0.3, ID<=10, K<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3183 `Mg <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #3329 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3210 `Mg <- (Al<=0, Ca<=1, ID<=15, Na<=1, Si<=1.1) [RHS<=0.9]` | #3230, #3403, #3406, #3407, #3480 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3244 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #3228, #3340 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #3233 `Mg <- (Al<=0.4, Ca<=1, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #3459 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3237 `Mg <- (Al<=0.4, Ca<=1, ID<=11, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #3239, #3313, #3460 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #3269 `Mg <- (Al<=0.2, Ca<=0, K<=0.3, Na<=0.4, Si<=0.4) [RHS<=0.9]` | #3282, #3356, #3398, #3433, #3448, #3450, #3498 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #3275 `Mg <- (Al<=0.3, Ca<=0, K<=0.3, Na<=0.6, Si<=0.2) [RHS<=0.9]` | #3327, #3351, #3352, #3353, #3354, #3389, #3434 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #3432 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.3, Na<=0.6, Si<=0.4) [RHS<=0.9]` | #3355, #3435 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #3527 `Mg <- (Al<=0.1, ID<=15, K<=0.1, Na<=0) [RHS<=0.8]` | #3563, #3585 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #3528 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.4) [RHS<=0.8]` | #3552, #3566 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #3577 `Mg <- (Al<=0.1, ID<=5, K<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #3537 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #3651 `Mg <- (Ca<=2, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #3591, #3647, #3656, #3674, #3680, #3717, #3737, #3738, #3741, #3742, #3743, #3745 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #3763 `Mg <- (Ca<=1, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #3794, #3803 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #3852 `Mg <- (Ca<=1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #3811 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3911 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #3849, #3869, #3885, #3887, #3888, #3895, #3897, #3898, #3906 | condizione ridondante × 9 |
| RHS=Mg, soglia 0.7 | #3857 `Mg <- (Ca<=1, ID<=3, Na<=0.4, Si<=0.1) [RHS<=0.7]` | #3916 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #3901 `Mg <- (Al<=0.2, ID<=3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.6 | #3926 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.3) [RHS<=0.6]` | #3974, #4052 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.5 | #4225 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #4061, #4218, #4220, #4229 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.5 | #4227 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #4063, #4174, #4180, #4193 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.5 | #4067 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.3) [RHS<=0.5]` | #4070, #4072, #4091, #4125 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Mg, soglia 0.5 | #4112 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #4123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #4175 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #4124, #4234 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #4288 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #4280, #4289, #4305, #4306 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4332 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #4354 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #4397 `Mg <- (Al<=0.1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.3]` | #4351, #4373, #4386, #4387 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.3 | #4398 `Mg <- (Al<=0.3, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #4415 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #4478 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.2]` | #4461, #4462, #4463, #4499, #4500 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.1 | #4539 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.1, Si<=0.2) [RHS<=0.1]` | #4514 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.1 | #4565 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.1]` | #4567 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4593 `Al <- (ID<=4, Si<=1.4) [RHS<=1.5]` | #4638, #4692, #4709, #4737, #4791 | condizione ridondante × 5 |
| RHS=Al, soglia 1.5 | #4594 `Al <- (ID<=7, Si<=1) [RHS<=1.5]` | #4627 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4754 `Al <- (ID<=7, Mg<=1.5, Si<=1.4) [RHS<=1.5]` | #4595, #4597, #4598, #4621, #4622, #4626, #4695, #4711, #4716, #4740, #4753, #4756, #4798 | condizione ridondante × 13 |
| RHS=Al, soglia 1.5 | #4783 `Al <- (Ca<=1, ID<=14, K<=0.5) [RHS<=1.5]` | #4596, #4675, #4739, #4824 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4599 `Al <- (Ca<=1, ID<=15, Mg<=1.5, Na<=1.5) [RHS<=1.5]` | #4628, #4642, #4661, #4735, #4778, #4799 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4655 `Al <- (Ca<=3, ID<=2, Mg<=0.8) [RHS<=1.5]` | #4600, #4601, #4604, #4630, #4715 | condizione ridondante × 5 |
| RHS=Al, soglia 1.5 | #4718 `Al <- (Ca<=2, ID<=1) [RHS<=1.5]` | #4602, #4656, #4712, #4789 | condizione ridondante × 4 |
| RHS=Al, soglia 1.5 | #4762 `Al <- (ID<=7, Mg<=1, Na<=0.3) [RHS<=1.5]` | #4603, #4615, #4667, #4713, #4714 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4606 `Al <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=1.5]` | #4640, #4677, #4680, #4719, #4729, #4731, #4732, #4734, #4736, #4747, #4748, #4749, #4807, #4813 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4775 `Al <- (Ca<=1, Na<=0.3, Type<=1) [RHS<=1.5]` | #4608, #4613, #4636, #4637, #4679, #4728, #4780, #4792 | condizione ridondante × 8 |
| RHS=Al, soglia 1.5 | #4699 `Al <- (Na<=0.6, Si<=1.4, Type<=0) [RHS<=1.5]` | #4610, #4639, #4641, #4676, #4678, #4694, #4727, #4759, #4774 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Al, soglia 1.5 | #4669 `Al <- (Ca<=0, K<=0.4, Type<=0) [RHS<=1.5]` | #4611, #4619, #4632, #4633, #4635, #4670, #4671, #4704, #4706, #4725, #4745, #4776, #4779, #4794, #4800, #4808, #4809, #4815, #4828 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1.5 | #4777 `Al <- (Ba<=0, Mg<=0.6, Na<=0.1) [RHS<=1.5]` | #4612, #4817 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4683 `Al <- (Ca<=1, K<=0.5, Mg<=1.5, Si<=1.5) [RHS<=1.5]` | #4614, #4620, #4623, #4682, #4720, #4726, #4730, #4814 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Al, soglia 1.5 | #4664 `Al <- (Ba<=1, ID<=13, Na<=0.2) [RHS<=1.5]` | #4616, #4617, #4688, #4763 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4658 `Al <- (Ba<=0, Ca<=5, ID<=8, Na<=0.7) [RHS<=1.5]` | #4618, #4722, #4752, #4755 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4624 `Al <- (Ba<=0, Ca<=1, ID<=8, Mg<=1.5) [RHS<=1.5]` | #4697, #4797, #4816 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4654 `Al <- (Ca<=3, ID<=6, Mg<=0.6) [RHS<=1.5]` | #4625, #4629, #4652, #4738 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4707 `Al <- (Ca<=1, Mg<=1.5, Si<=0.5) [RHS<=1.5]` | #4631, #4702, #4703, #4705, #4793, #4812, #4829 | condizione ridondante × 7 |
| RHS=Al, soglia 1.5 | #4811 `Al <- (Ba<=0, Ca<=1, Si<=0.3, Type<=3) [RHS<=1.5]` | #4634 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4685 `Al <- (Ca<=4, ID<=15, Na<=0.7, Type<=0) [RHS<=1.5]` | #4643, #4647, #4672, #4684, #4696, #4770 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4767 `Al <- (ID<=2, K<=1.3, Na<=1.2) [RHS<=1.5]` | #4644, #4687, #4787 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4649 `Al <- (ID<=5, K<=1.5, Na<=0.7, Type<=0) [RHS<=1.5]` | #4648, #4689 | sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4825 `Al <- (ID<=7, Na<=0.7, Si<=1.4) [RHS<=1.5]` | #4650, #4659, #4686, #4724, #4765, #4790, #4823 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4742 `Al <- (ID<=1, K<=1) [RHS<=1.5]` | #4653, #4701, #4751, #4773 | condizione ridondante × 4 |
| RHS=Al, soglia 1.5 | #4764 `Al <- (ID<=4, K<=1, Na<=1.5) [RHS<=1.5]` | #4657, #4690, #4721, #4785, #4788 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.5 | #4801 `Al <- (Ca<=1, K<=0, Mg<=1.5) [RHS<=1.5]` | #4660 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4772 `Al <- (Ba<=1, Ca<=3, ID<=3) [RHS<=1.5]` | #4662, #4768, #4784 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4771 `Al <- (Ba<=1, Ca<=2, ID<=4) [RHS<=1.5]` | #4674, #4786, #4821 | sbilanciata × 3 |
| RHS=Al, soglia 1.5 | #4802 `Al <- (Ca<=1, K<=0.6, Mg<=0.2) [RHS<=1.5]` | #4681 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4710 `Al <- (ID<=7, K<=0.5, Si<=1.5) [RHS<=1.5]` | #4691, #4723, #4766 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.5 | #4708 `Al <- (Ca<=1, Mg<=0.1, Si<=1.5) [RHS<=1.5]` | #4804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4733 `Al <- (Ca<=1, Mg<=0.4, Na<=1.5) [RHS<=1.5]` | #4803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.5 | #4741 `Al <- (K<=0.4, Si<=1.5, Type<=0) [RHS<=1.5]` | #4761 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4758 `Al <- (Ca<=1, K<=0.9, Na<=0.2, Type<=3) [RHS<=1.5]` | #4760, #4796, #4830 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4782 `Al <- (Ca<=3, ID<=6, K<=0.5) [RHS<=1.5]` | #4819 | condizione ridondante × 1 |
| RHS=Al, soglia 1.5 | #4818 `Al <- (Ca<=1, Na<=0.4, Si<=0.1) [RHS<=1.5]` | #4795, #4810 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4910 `Al <- (Ca<=1, K<=0.5, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #4831, #4833 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4866 `Al <- (Ca<=0, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=1.4]` | #4832, #4876, #4911, #4916, #4930 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4865 `Al <- (Ca<=1, Mg<=1.5, Na<=0.9, Si<=0.2) [RHS<=1.4]` | #4834, #4874 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4893 `Al <- (ID<=13, K<=1.3, Na<=0.2) [RHS<=1.4]` | #4836, #4885, #4920, #4929, #4938 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4889 `Al <- (ID<=7, Mg<=0.2, Na<=0.3) [RHS<=1.4]` | #4837, #4839 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4906 `Al <- (Ba<=0, K<=0.5, Na<=0.3, Type<=2) [RHS<=1.4]` | #4840, #4845, #4847, #4859, #4860, #4905, #4934 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4855 `Al <- (Ba<=0, K<=0.2, Na<=0.3, Si<=0.7) [RHS<=1.4]` | #4841, #4853, #4877, #4941 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.4 | #4883 `Al <- (K<=0.9, Na<=0, Type<=3) [RHS<=1.4]` | #4842, #4880, #4946, #4955 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4843 `Al <- (K<=0.1, Na<=0, Si<=1.2, Type<=4) [RHS<=1.4]` | #4917, #4947 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4856 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.8) [RHS<=1.4]` | #4846 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4858 `Al <- (Ca<=1, Mg<=1.4, Na<=0.2) [RHS<=1.4]` | #4848, #4854, #4882, #4912, #4942, #4943 | condizione ridondante × 6 |
| RHS=Al, soglia 1.4 | #4899 `Al <- (Mg<=0.2, Na<=0, Type<=4) [RHS<=1.4]` | #4849, #4881, #4919 | condizione ridondante × 3 |
| RHS=Al, soglia 1.4 | #4850 `Al <- (Ba<=1, K<=0.3, Na<=0.2, Si<=0.1) [RHS<=1.4]` | #4864, #4867, #4902, #4924, #4931 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 1.4 | #4927 `Al <- (Ba<=0, K<=0.9, Mg<=1.4, Na<=0.1) [RHS<=1.4]` | #4851, #4861, #4862, #4878, #4907, #4925, #4926, #4932 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4869 `Al <- (Na<=0, Si<=0.3) [RHS<=1.4]` | #4890, #4895, #4935, #4937 | condizione ridondante × 4 |
| RHS=Al, soglia 1.4 | #4870 `Al <- (Ba<=0, Ca<=1, K<=0.5, Si<=0.1) [RHS<=1.4]` | #4915, #4949, #4953 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4873 `Al <- (Ba<=0, Na<=0.3, Si<=0.1) [RHS<=1.4]` | #4903, #4922 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4914 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.5) [RHS<=1.4]` | #4875, #4944, #4945 | condizione ridondante × 3 |
| RHS=Al, soglia 1.4 | #4900 `Al <- (Ca<=3, Na<=0.3, Type<=0) [RHS<=1.4]` | #4879, #4888 | condizione ridondante × 2 |
| RHS=Al, soglia 1.4 | #4887 `Al <- (Ca<=1, K<=0.5, Si<=0, Type<=3) [RHS<=1.4]` | #4901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.4 | #4892 `Al <- (Ba<=0, Fe<=0, Na<=0.3, Si<=0.4) [RHS<=1.4]` | #4928 | condizione ridondante × 1 |
| RHS=Al, soglia 1.4 | #4896 `Al <- (ID<=13, K<=1.5, Na<=0.1) [RHS<=1.4]` | #4936, #4939 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.4 | #4933 `Al <- (Ba<=0, Mg<=1.5, Na<=0.3, Si<=0.4) [RHS<=1.4]` | #4913, #4923 | sbilanciata × 2 |
| RHS=Al, soglia 1.4 | #4918 `Al <- (Ba<=0, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #4948, #4950 | condizione ridondante × 2 |
| RHS=Al, soglia 1.3 | #4960 `Al <- (Ca<=0, Mg<=1.5, Si<=0.6) [RHS<=1.3]` | #4956, #4957, #4958, #4959, #4962, #4968, #4970, #4985, #4992, #5003, #5004, #5005, #5009, #5026, #5034, #5037, #5044, #5053, #5066, #5068, #5075, #5076, #5077, #5081 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5006 `Al <- (Ba<=0, Ca<=1, Na<=0.5, Si<=0.6, Type<=3) [RHS<=1.3]` | #4961 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5001 `Al <- (Ba<=1, Na<=0, Si<=0.3) [RHS<=1.3]` | #4963, #4967, #4977, #4988, #4990, #5065, #5074 | condizione ridondante × 7 |
| RHS=Al, soglia 1.3 | #5031 `Al <- (Ca<=1, Na<=0.3, Si<=1.5, Type<=2) [RHS<=1.3]` | #4966, #4978, #4991, #4993, #5007, #5016, #5033, #5042, #5089 | condizione ridondante × 4; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #4969 `Al <- (Ba<=0, Ca<=1, Fe<=0, Na<=0.6, Si<=0.4) [RHS<=1.3]` | #5043 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #4972 `Al <- (Ba<=0, ID<=15, Mg<=0.2, Na<=0.3) [RHS<=1.3]` | #4973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5012 `Al <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.3) [RHS<=1.3]` | #4974, #5017, #5041, #5046, #5064, #5090 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1.3 | #5002 `Al <- (Ba<=0, Na<=0, Si<=0.4) [RHS<=1.3]` | #4975, #4976, #4983, #4987, #5013, #5038, #5045, #5047, #5055, #5062, #5063, #5078, #5088, #5092 | condizione ridondante × 14 |
| RHS=Al, soglia 1.3 | #5025 `Al <- (Ca<=1, Na<=0.2, Type<=1) [RHS<=1.3]` | #4979, #4980, #5015, #5018, #5020 | condizione ridondante × 5 |
| RHS=Al, soglia 1.3 | #4982 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.4) [RHS<=1.3]` | #4998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5011 `Al <- (K<=0.5, Na<=0.3, Type<=0) [RHS<=1.3]` | #4984, #4989, #5024, #5030, #5032, #5061 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #4994 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=1.3]` | #5008, #5050 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #4995 `Al <- (Na<=0, Si<=0.1) [RHS<=1.3]` | #5039, #5069, #5086 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5028 `Al <- (Ca<=1, Na<=0.1, Type<=2) [RHS<=1.3]` | #4997, #5035, #5070 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.3 | #5000 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4) [RHS<=1.3]` | #5082 | condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5023 `Al <- (Ca<=3, Na<=0.2, Type<=0) [RHS<=1.3]` | #5010, #5014, #5019 | condizione ridondante × 3 |
| RHS=Al, soglia 1.3 | #5029 `Al <- (Ba<=1, ID<=2, Na<=0.3) [RHS<=1.3]` | #5022, #5058 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.3 | #5051 `Al <- (Ba<=0, Ca<=1, Na<=0.7, Si<=0.1) [RHS<=1.3]` | #5036, #5091 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.3 | #5049 `Al <- (Ca<=1, ID<=15, Si<=0.6, Type<=1) [RHS<=1.3]` | #5057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5093 `Al <- (ID<=7, Si<=0.6) [RHS<=1.2]` | #5117 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5131 `Al <- (Ba<=1, Ca<=3, ID<=4, Na<=0.3) [RHS<=1.2]` | #5094, #5155 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5216 `Al <- (ID<=9, K<=1.3, Na<=0.2) [RHS<=1.2]` | #5095, #5128, #5156, #5235 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #5096 `Al <- (Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1.2]` | #5231 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5213 `Al <- (ID<=9, Mg<=0.2, Na<=0.2) [RHS<=1.2]` | #5097, #5098 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5178 `Al <- (Ca<=0, Mg<=0.3, Si<=0.4) [RHS<=1.2]` | #5099, #5104, #5110, #5111, #5121, #5122, #5123, #5126, #5142, #5146, #5176, #5181, #5184, #5187, #5224, #5226, #5232 | condizione ridondante × 17 |
| RHS=Al, soglia 1.2 | #5197 `Al <- (Ca<=1, Mg<=1.4, Na<=0.1) [RHS<=1.2]` | #5100, #5106, #5120, #5130, #5144, #5198 | condizione ridondante × 6 |
| RHS=Al, soglia 1.2 | #5102 `Al <- (Ba<=0, Ca<=1, Mg<=0.7, Na<=0.3) [RHS<=1.2]` | #5101, #5107, #5108, #5124, #5125, #5143, #5200 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Al, soglia 1.2 | #5103 `Al <- (Ba<=1, Ca<=1, Mg<=0.4, Na<=0.3) [RHS<=1.2]` | #5105, #5202 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5109 `Al <- (Ca<=1, Mg<=1.5, Na<=0.7, Si<=0.3) [RHS<=1.2]` | #5223, #5247 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5205 `Al <- (Ba<=1, Na<=0, Si<=0.2) [RHS<=1.2]` | #5112, #5132, #5172, #5189 | condizione ridondante × 4 |
| RHS=Al, soglia 1.2 | #5219 `Al <- (Ca<=1, Na<=0.5, Si<=0.1, Type<=3) [RHS<=1.2]` | #5115, #5119, #5170, #5248 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5116 `Al <- (Ca<=1, K<=0.4, Na<=0.4, Si<=0) [RHS<=1.2]` | #5135, #5221 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #5118 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #5249 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5127 `Al <- (K<=1.5, Na<=0.1, Type<=0) [RHS<=1.2]` | #5174, #5199, #5217 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5241 `Al <- (Ca<=1, ID<=15, Na<=0.2) [RHS<=1.2]` | #5129, #5157 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #5243 `Al <- (Ca<=2, ID<=13, Na<=0.2) [RHS<=1.2]` | #5133, #5134, #5190, #5191, #5238, #5239 | condizione ridondante × 6 |
| RHS=Al, soglia 1.2 | #5150 `Al <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=1.2]` | #5136, #5140, #5151 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5225 `Al <- (Ca<=1, ID<=14, Si<=0.6, Type<=1) [RHS<=1.2]` | #5137, #5229 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5141 `Al <- (Ca<=1, ID<=15, Na<=0.3, Si<=1.5) [RHS<=1.2]` | #5154, #5162, #5185 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5148 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #5147, #5166, #5192, #5193, #5210 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5149 `Al <- (Ba<=1, K<=0.4, Na<=0, Type<=3) [RHS<=1.2]` | #5194, #5195, #5209 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5161 `Al <- (Ba<=0, Na<=1.5, Si<=0.5, Type<=0) [RHS<=1.2]` | #5233, #5234 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #5237 `Al <- (Ba<=0, ID<=15, Na<=0.3, Si<=1.3) [RHS<=1.2]` | #5163, #5164, #5188, #5203, #5206, #5208 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #5171 `Al <- (Ca<=1, K<=0, Na<=0.5, Si<=0.3, Type<=3) [RHS<=1.2]` | #5183 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5222 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Na<=1.2, Si<=0.6) [RHS<=1.2]` | #5175, #5227 | sbilanciata × 2 |
| RHS=Al, soglia 1.2 | #5207 `Al <- (Ba<=1, Ca<=3, ID<=7, Mg<=1.5, Na<=0.3) [RHS<=1.2]` | #5218 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #5215 `Al <- (ID<=10, K<=1.5, Na<=0.1) [RHS<=1.2]` | #5240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5251 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #5318, #5323, #5511 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5513 `Al <- (ID<=9, Na<=0.2, Si<=1.4) [RHS<=1.1]` | #5253, #5267, #5398, #5401, #5403, #5413, #5465 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5325 `Al <- (Ca<=1, ID<=15, Na<=0.3, Si<=1) [RHS<=1.1]` | #5254, #5266, #5307, #5342, #5349, #5441 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5343 `Al <- (Ca<=3, ID<=2, Na<=0.3, Type<=1) [RHS<=1.1]` | #5256, #5308 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5516 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #5257, #5329, #5350, #5454, #5510 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5258 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=1.3) [RHS<=1.1]` | #5288, #5336, #5358, #5423, #5450 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5259 `Al <- (Ba<=0, K<=0, Na<=0.2, Si<=0.4) [RHS<=1.1]` | #5286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5260 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #5287, #5299, #5365 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5274 `Al <- (Ca<=1, Mg<=1.3, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #5261, #5262, #5275, #5283, #5387, #5389, #5405, #5443, #5444, #5482, #5483, #5485, #5490 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5384 `Al <- (Ca<=0, Mg<=0.2, Si<=0.4) [RHS<=1.1]` | #5263, #5269, #5271, #5272, #5276, #5281, #5282, #5290, #5294, #5295, #5338, #5380, #5385, #5388, #5393, #5395, #5396, #5406, #5424, #5428, #5435, #5436, #5474, #5492, #5494, #5503, #5504, #5523, #5527 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5265 `Al <- (ID<=15, Na<=1.1, Si<=0.6, Type<=0) [RHS<=1.1]` | #5434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5515 `Al <- (ID<=7, Na<=0.3, Si<=1.4) [RHS<=1.1]` | #5268, #5341, #5412, #5467, #5489 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5270 `Al <- (ID<=7, K<=0.7, Mg<=1.5, Si<=0.6) [RHS<=1.1]` | #5397 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5496 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #5273, #5313, #5332, #5334, #5524 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5339 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=1.1]` | #5277, #5488, #5528 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5289 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #5279, #5522 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5291 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #5495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5376 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #5293 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5340 `Al <- (Ca<=1, K<=0.4, Mg<=1.3, Si<=0.6) [RHS<=1.1]` | #5296, #5486, #5487, #5491, #5493 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5347 `Al <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.2) [RHS<=1.1]` | #5297 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5316 `Al <- (Ca<=1, K<=0, Mg<=1.4, Na<=0.3) [RHS<=1.1]` | #5298, #5348, #5359, #5420, #5429, #5445 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5368 `Al <- (Ba<=1, Mg<=0.3, Na<=0, Si<=0.2) [RHS<=1.1]` | #5300, #5433, #5497 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5369 `Al <- (Ba<=0, Mg<=0, Na<=0.3, Si<=0.2) [RHS<=1.1]` | #5301, #5430 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5302 `Al <- (K<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5409, #5417, #5426, #5432, #5449, #5478, #5481, #5499, #5502 | condizione ridondante × 9 |
| RHS=Al, soglia 1.1 | #5473 `Al <- (Ca<=2, Na<=0.1, Type<=0) [RHS<=1.1]` | #5303, #5375, #5416, #5448, #5476, #5501 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5305 `Al <- (ID<=10, K<=0.5, Na<=0.3, Type<=0) [RHS<=1.1]` | #5324, #5410 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #5466 `Al <- (ID<=4, K<=1.3, Na<=0.3) [RHS<=1.1]` | #5306 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5463 `Al <- (ID<=7, K<=1.3, Na<=0.2) [RHS<=1.1]` | #5309, #5414, #5506 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5514 `Al <- (ID<=10, Na<=0.1, Si<=1.5) [RHS<=1.1]` | #5310, #5509, #5520 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5314 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #5315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5319 `Al <- (Ca<=1, ID<=13, K<=0.4, Si<=0.6) [RHS<=1.1]` | #5321, #5326, #5330, #5355, #5370, #5469 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #5320 `Al <- (Ca<=1, ID<=15, K<=0.4, Si<=0.4) [RHS<=1.1]` | #5327, #5356, #5372, #5440, #5471 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5322 `Al <- (Ca<=1, ID<=15, K<=0.7, Si<=0.2) [RHS<=1.1]` | #5328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5331 `Al <- (Ca<=1, ID<=15, Na<=0.7, Si<=0.6) [RHS<=1.1]` | #5371, #5373, #5404, #5407, #5438, #5439, #5470 | condizione ridondante × 7 |
| RHS=Al, soglia 1.1 | #5437 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #5337, #5377, #5418, #5462, #5480, #5500 | condizione ridondante × 6 |
| RHS=Al, soglia 1.1 | #5344 `Al <- (Ca<=2, ID<=15, Na<=0.2, Type<=0) [RHS<=1.1]` | #5374, #5505 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5345 `Al <- (Ba<=0, ID<=8, K<=0.7, Si<=0.6) [RHS<=1.1]` | #5507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5346 `Al <- (Ba<=0, Na<=1.1, Si<=0.5, Type<=0) [RHS<=1.1]` | #5379, #5422, #5461 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #5399 `Al <- (ID<=7, Mg<=1, Na<=0.3, Si<=1.5) [RHS<=1.1]` | #5351, #5460 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5353 `Al <- (Ba<=0, ID<=15, Mg<=0, Na<=0.3, Si<=1.5) [RHS<=1.1]` | #5455, #5458 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.1 | #5472 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #5357, #5419, #5452, #5453, #5475 | condizione ridondante × 5 |
| RHS=Al, soglia 1.1 | #5362 `Al <- (Ca<=1, K<=0, Na<=0.5, Si<=0.4, Type<=3) [RHS<=1.1]` | #5378, #5394 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5363 `Al <- (Ca<=2, K<=0.1, Na<=0, Si<=1.5, Type<=3) [RHS<=1.1]` | #5421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5381 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.6, Type<=3) [RHS<=1.1]` | #5386, #5392 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5383 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3, Type<=4) [RHS<=1.1]` | #5521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5400 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #5512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5427 `Al <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #5408, #5431 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #5517 `Al <- (Ca<=1, ID<=15, Na<=0.1) [RHS<=1.1]` | #5411 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5464 `Al <- (ID<=10, K<=0.5, Na<=0.1) [RHS<=1.1]` | #5415 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #5425 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #5508 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=1.5) [RHS<=1.1]` | #5442, #5456, #5459 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5819 `Al <- (Ca<=2, ID<=6, Si<=0.3, Type<=1) [RHS<=1]` | #5530, #5800, #5808, #5842, #5871 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5531 `Al <- (Ba<=1, ID<=3, Mg<=1.5, Si<=0.4) [RHS<=1]` | #5532, #5556, #5600, #5653, #5723, #5818, #5841, #5843 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5547 `Al <- (ID<=15, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #5534, #5652, #5696, #5770, #5790 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5603 `Al <- (Ca<=1, ID<=15, Na<=0.3, Si<=0.7) [RHS<=1]` | #5536, #5650, #5767, #5787, #5857 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5889 `Al <- (ID<=10, Na<=0.1, Si<=1) [RHS<=1]` | #5537, #5604, #5637, #5640, #5655, #5656, #5712, #5718, #5719, #5780, #5784, #5869 | condizione ridondante × 12 |
| RHS=Al, soglia 1 | #5538 `Al <- (Ca<=1, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #5786, #5867 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5680 `Al <- (Ca<=1, ID<=12, K<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #5541, #5674, #5681, #5682, #5690, #5760, #5798, #5801, #5825 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5745 `Al <- (Ca<=1, Mg<=1.5, Na<=0) [RHS<=1]` | #5542, #5546, #5578, #5614, #5666, #5668, #5670, #5735, #5737, #5739, #5805, #5838 | condizione ridondante × 12 |
| RHS=Al, soglia 1 | #5543 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.7) [RHS<=1]` | #5641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5583 `Al <- (K<=0.5, Na<=0, Type<=0) [RHS<=1]` | #5544, #5545, #5570, #5582, #5639, #5645, #5686, #5687, #5697, #5700, #5776, #5777, #5840, #5866 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 1 | #5608 `Al <- (Ca<=1, ID<=15, Na<=0.6, Si<=0.2) [RHS<=1]` | #5548, #5730 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5794 `Al <- (ID<=4, K<=1.3, Na<=0.2) [RHS<=1]` | #5549, #5584, #5585, #5858, #5888 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5633 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #5550, #5713, #5782 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5887 `Al <- (ID<=7, Na<=0.8, Si<=0.2) [RHS<=1]` | #5551, #5555, #5557, #5711, #5753 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5552 `Al <- (ID<=12, Na<=1, Si<=0.2, Type<=0) [RHS<=1]` | #5593, #5610, #5679, #5754, #5759 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5717 `Al <- (ID<=8, K<=0.3, Si<=0.1) [RHS<=1]` | #5554, #5755, #5781, #5823, #5890 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5559 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.8) [RHS<=1]` | #5580, #5587, #5748 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5560 `Al <- (Ca<=1, Mg<=1.5, Na<=0.1, Si<=0.5) [RHS<=1]` | #5577, #5588, #5705 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5571 `Al <- (Ba<=1, ID<=2, Si<=0.4) [RHS<=1]` | #5634, #5716 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5573 `Al <- (Ba<=1, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5615, #5826 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5574 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #5627, #5628, #5701, #5829, #5849 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #5575 `Al <- (Ca<=1, K<=0.4, Mg<=0, Si<=0.2, Type<=3) [RHS<=1]` | #5827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5715 `Al <- (ID<=6, K<=0, Si<=0.6) [RHS<=1]` | #5581, #5589, #5625, #5631, #5642, #5724 | condizione ridondante × 6 |
| RHS=Al, soglia 1 | #5622 `Al <- (Ca<=2, ID<=2, Si<=0.4) [RHS<=1]` | #5586 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5699 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #5591, #5626, #5734 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5751 `Al <- (ID<=15, K<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #5594, #5691, #5761 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5597 `Al <- (Ca<=2, ID<=7, K<=0, Si<=0.6) [RHS<=1]` | #5636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5598 `Al <- (Ca<=1, ID<=13, K<=0, Si<=0.6) [RHS<=1]` | #5693, #5694, #5721, #5752, #5762 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5811 `Al <- (ID<=7, K<=1.2, Na<=0.8, Si<=0.3) [RHS<=1]` | #5599, #5647, #5658, #5675, #5722, #5815, #5861, #5872 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5635 `Al <- (Ba<=0, ID<=8, K<=0.3, Si<=0.3) [RHS<=1]` | #5601, #5602, #5664, #5678, #5726, #5757, #5799, #5824, #5863, #5864 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5605 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.6) [RHS<=1]` | #5616, #5676 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5606 `Al <- (Ca<=1, ID<=15, Na<=0.5, Si<=0.4) [RHS<=1]` | #5617, #5677, #5689, #5727, #5796 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5609 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.9) [RHS<=1]` | #5683, #5692, #5710, #5765, #5766 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5612 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #5651, #5695, #5731, #5769, #5789, #5865 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5885 `Al <- (Ca<=1, ID<=12, Na<=0.1) [RHS<=1]` | #5613, #5891, #5893 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #5618 `Al <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #5688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5619 `Al <- (ID<=12, K<=1.2, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #5665, #5673, #5797 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5620 `Al <- (Ba<=0, K<=0.4, Na<=0, Type<=2) [RHS<=1]` | #5621, #5644, #5667, #5671, #5672, #5736, #5738, #5740, #5747, #5836, #5881 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1 | #5646 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=1]` | #5654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5817 `Al <- (ID<=7, K<=0.7, Na<=0.3, Si<=1) [RHS<=1]` | #5649, #5720, #5791 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5657 `Al <- (Ba<=0, ID<=15, Mg<=0.4, Na<=0.1, Si<=1.5) [RHS<=1]` | #5662, #5783 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #5714 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #5684, #5685, #5750, #5812, #5862 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #5698 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #5742, #5773, #5778, #5803, #5828, #5851 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5728 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=1.1, Si<=0.3) [RHS<=1]` | #5725, #5758 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5795 `Al <- (ID<=4, K<=1.2, Na<=0.3) [RHS<=1]` | #5732, #5868, #5884 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #5749 `Al <- (Ba<=0, K<=0.4, Mg<=0, Na<=0.3, Type<=3) [RHS<=1]` | #5772 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5873 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #5768, #5788 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5859 `Al <- (Ca<=1, Na<=0, Si<=0.9) [RHS<=1]` | #5775, #5807 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #5779 `Al <- (K<=1.5, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #5853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5860 `Al <- (Ca<=2, Na<=0, Si<=0.2) [RHS<=1]` | #5785 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #5813 `Al <- (ID<=6, K<=0.4, Na<=0.7, Si<=0.6) [RHS<=1]` | #5816 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5814 `Al <- (ID<=7, K<=1.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #5870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #5844 `Al <- (Ca<=1, ID<=12, Mg<=1.5, Si<=0.1) [RHS<=1]` | #5822, #5876 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6148 `Al <- (ID<=2, K<=0.4, Si<=0.3) [RHS<=0.9]` | #5894, #5934, #6053, #6075, #6149, #6326 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #5895 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #5908, #5935, #6055, #6061, #6077, #6088, #6140, #6151, #6257, #6327 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5896 `Al <- (Ba<=1, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #6310, #6338 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5903 `Al <- (ID<=15, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #5899, #5901, #5988, #6067, #6070, #6071, #6079, #6096, #6253, #6300 | sbilanciata × 5; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5900 `Al <- (ID<=9, K<=0.4, Mg<=1.5, Na<=0.3, Type<=0) [RHS<=0.9]` | #6078, #6252 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6267 `Al <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #5902, #6123, #6132, #6139, #6141, #6270, #6364, #6365, #6375 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.9 | #5906 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #5911, #6082, #6126, #6131, #6138, #6256, #6260 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #5907 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.1) [RHS<=0.9]` | #6129, #6368 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5909 `Al <- (Ca<=2, ID<=6, Mg<=1.5, Na<=0.1) [RHS<=0.9]` | #6125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6047 `Al <- (K<=0.2, Na<=0, Si<=0.1) [RHS<=0.9]` | #5910, #5920, #5922, #5923, #5945, #5956, #5977, #5982, #6097, #6142, #6264, #6268, #6271, #6277, #6345, #6366 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #5913 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #6348, #6350 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6168 `Al <- (Ca<=1, ID<=9, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=0.9]` | #5914, #5915, #5932, #5987, #5997, #6085, #6086, #6185, #6186, #6187, #6216, #6224, #6225, #6234, #6236, #6311 | sbilanciata × 9; condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5916 `Al <- (Ca<=2, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.6, Type<=0) [RHS<=0.9]` | #5989, #6231, #6232 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6176 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #5917, #5929, #5931, #5990, #6164, #6184, #6233 | condizione ridondante × 5; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #5918 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #5946, #5957, #5980, #6100, #6194 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #5921 `Al <- (ID<=2, Na<=0.1) [RHS<=0.9]` | #6002, #6163, #6221, #6266, #6269, #6342, #6374 | condizione ridondante × 7 |
| RHS=Al, soglia 0.9 | #5924 `Al <- (ID<=15, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.9]` | #6355 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6183 `Al <- (Ca<=1, ID<=9, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #5930, #6091 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5933 `Al <- (ID<=9, K<=0.4, Mg<=1.5, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #6235, #6301 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #5936 `Al <- (ID<=7, K<=0, Mg<=1.5, Si<=0.6) [RHS<=0.9]` | #5999, #6045, #6222, #6309 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6010 `Al <- (Ca<=2, ID<=7, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #5937, #6060, #6064, #6175, #6180, #6285, #6354 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #6384 `Al <- (ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #5939, #6130, #6133, #6161, #6226, #6249, #6370 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6147 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #5940 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5941 `Al <- (ID<=7, K<=0, Mg<=0.3, Si<=0.6) [RHS<=0.9]` | #5976, #5979, #5983, #5984, #5985, #5986, #5995, #5996, #6028, #6031, #6037, #6041, #6048, #6058, #6069, #6076, #6121, #6150, #6162, #6166, #6174, #6181, #6182, #6189, #6212, #6217, #6223, #6389 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #5944 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #5968, #6319 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5952 `Al <- (Ca<=1, K<=0, Na<=0.5, Si<=0.1) [RHS<=0.9]` | #5961, #6360 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5954 `Al <- (Ca<=1, K<=0.2, Na<=0.4, Si<=0) [RHS<=0.9]` | #5960, #5994, #6038, #6102, #6296 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #5958 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #6025, #6144, #6383 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #6029 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #5962, #5963, #5964, #5965, #5967, #5971, #5972, #6014, #6015, #6016, #6017, #6018, #6019, #6020, #6030, #6112, #6122, #6201, #6239, #6243, #6244, #6312, #6313, #6317, #6318, #6349 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #5975 `Al <- (Ca<=1, K<=0.4, Mg<=0, Si<=0.1, Type<=3) [RHS<=0.9]` | #6314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6192 `Al <- (K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.9]` | #5981 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #5991 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #6001, #6109, #6113, #6190, #6199, #6240, #6276, #6297, #6299, #6324, #6381 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.9 | #5998 `Al <- (ID<=15, K<=0.3, Mg<=0.1, Si<=0.3, Type<=0) [RHS<=0.9]` | #6219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6229 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #6000, #6039, #6114, #6193, #6359 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #6363 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #6005, #6118, #6237, #6273, #6282, #6352, #6376 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6008 `Al <- (Ca<=1, ID<=15, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #6022, #6090, #6230, #6274 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6242 `Al <- (K<=0.7, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #6013, #6344 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6205 `Al <- (ID<=10, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #6021, #6104, #6208 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #6206 `Al <- (ID<=15, K<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #6023, #6105 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6202 `Al <- (ID<=15, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #6024, #6106 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6054 `Al <- (ID<=7, K<=0.1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6303 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6056 `Al <- (ID<=6, K<=0.4, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #6057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6145 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #6059, #6203 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6063 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #6062, #6083, #6084, #6172, #6173 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #6065 `Al <- (ID<=7, K<=0.7, Mg<=0.2, Na<=0.3, Si<=1.5) [RHS<=0.9]` | #6251, #6254, #6259 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6068 `Al <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #6074, #6165, #6258, #6367, #6369, #6371 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #6137 `Al <- (ID<=9, K<=0.7, Mg<=0.2, Na<=0.2) [RHS<=0.9]` | #6072, #6080, #6170, #6255 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6087 `Al <- (Ba<=0, ID<=8, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #6302 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6291 `Al <- (Ca<=1, K<=0.4, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #6115 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6382 `Al <- (ID<=10, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #6119, #6135 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6245 `Al <- (ID<=7, Mg<=0.3, Si<=0.1) [RHS<=0.9]` | #6124, #6218, #6246, #6334, #6388 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6143 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #6134, #6136, #6250 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6387 `Al <- (ID<=12, Mg<=0.3, Si<=0.1, Type<=0) [RHS<=0.9]` | #6167, #6188, #6372, #6373 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #6200 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #6241, #6343 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #6261 `Al <- (Ba<=1, Ca<=3, ID<=2, Mg<=1.5, Na<=0.3) [RHS<=0.9]` | #6262 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #6380 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #6283 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #6377 `Al <- (ID<=8, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #6284, #6286 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #6341 `Al <- (ID<=1, Na<=0.3, Type<=1) [RHS<=0.9]` | #6386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6390 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #6393, #6395, #6396, #6406, #6419, #6425, #6430, #6431, #6463, #6464, #6480, #6531, #6537, #6538, #6542, #6552, #6573, #6584, #6587, #6592, #6611, #6631, #6654, #6662, #6663, #6684, #6706 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 0.8 | #6579 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6394, #6536, #6605, #6659 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #6670 `Al <- (ID<=4, K<=0.3, Na<=0.1) [RHS<=0.8]` | #6399, #6402, #6484, #6581, #6687, #6732 | condizione ridondante × 6 |
| RHS=Al, soglia 0.8 | #6671 `Al <- (ID<=7, K<=1.3, Na<=0) [RHS<=0.8]` | #6403, #6473, #6477, #6502, #6503, #6504, #6549, #6562, #6585, #6616, #6617, #6632, #6639, #6657, #6672, #6677, #6678, #6689, #6693, #6731, #6734, #6737, #6742 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6599 `Al <- (Ca<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #6404, #6409, #6410, #6411, #6420, #6426, #6427, #6428, #6429, #6465, #6468, #6469, #6470, #6551, #6601, #6603, #6608, #6609, #6644, #6705 | condizione ridondante × 15; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6600 `Al <- (Ca<=1, ID<=15, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=0.8]` | #6405, #6421, #6466, #6602 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6554 `Al <- (Ba<=1, ID<=15, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #6407, #6422, #6453, #6471, #6519, #6520, #6521, #6522, #6589, #6610, #6612, #6613, #6615 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.8 | #6408 `Al <- (Ca<=2, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.5, Type<=0) [RHS<=0.8]` | #6467, #6642 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6412 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2) [RHS<=0.8]` | #6499, #6568 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6414 `Al <- (Ba<=1, K<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6448, #6451, #6566, #6620, #6623 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6479 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.8]` | #6416, #6424, #6483, #6525, #6543, #6544, #6545, #6586, #6588, #6630, #6636, #6682, #6683, #6688, #6707, #6721, #6728, #6729, #6733 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Al, soglia 0.8 | #6604 `Al <- (Ca<=2, ID<=11, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6417, #6607, #6643 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6598 `Al <- (Ca<=1, ID<=15, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6418 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6423 `Al <- (ID<=15, K<=0.3, Mg<=1.5, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #6641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6437 `Al <- (Ca<=2, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6558, #6561 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #6456 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #6446, #6572, #6574, #6627, #6652, #6653 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6454 `Al <- (Ba<=1, Mg<=0, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #6460, #6492, #6571, #6628, #6651, #6710 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6725 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #6478, #6526 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #6481 `Al <- (Ba<=1, ID<=1, Na<=0.3) [RHS<=0.8]` | #6669 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6485 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #6487, #6569, #6638, #6640, #6680, #6690, #6735, #6738 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6486 `Al <- (Ca<=1, ID<=15, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #6500, #6556, #6637, #6673 | condizione ridondante × 4 |
| RHS=Al, soglia 0.8 | #6488 `Al <- (Ca<=2, ID<=13, Na<=0.1, Si<=0.3) [RHS<=0.8]` | #6576, #6582, #6679, #6686 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #6489 `Al <- (Ca<=2, ID<=13, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #6691, #6692, #6739 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6490 `Al <- (Ca<=2, ID<=15, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #6736, #6740 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6491 `Al <- (K<=0, Mg<=1.5, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #6698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6702 `Al <- (Ca<=1, K<=0.2, Mg<=1.3, Na<=0.5, Si<=0) [RHS<=0.8]` | #6515 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #6528 `Al <- (ID<=7, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #6546, #6555, #6614 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #6685 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #6529, #6548, #6597 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #6533 `Al <- (ID<=7, K<=1.2, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #6530, #6534, #6535 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6532 `Al <- (ID<=7, K<=1.3, Mg<=0.2, Na<=0.5, Si<=0.2) [RHS<=0.8]` | #6547 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #6655 `Al <- (Ba<=0, Ca<=2, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #6661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6749 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #6759, #6760, #6766, #6767, #6773, #6776, #6777, #6779, #6782, #6811, #6812, #6815, #6854, #6879, #6892, #6898, #6916, #6920, #6922, #6946, #6963, #6974, #6982, #6986, #6990, #6991, #7034, #7049, #7077, #7102 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.7 | #6830 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #6755, #6756, #6818, #6821, #6822, #6826, #6833, #6845, #6852, #6858, #6865, #6866, #6870, #6890, #6891, #6914, #6931, #6936, #6940, #6949, #6950, #6952, #6976, #6977, #6978, #6985, #7008, #7009, #7020, #7032, #7055, #7056, #7057, #7072, #7087, #7120, #7125, #7126, #7127, #7128, #7136, #7138 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.7 | #6827 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #6765, #6774, #6824, #6843, #6868, #6869, #6899, #6900, #6913, #6928, #6929, #6965, #6984, #6993, #7018, #7023, #7076, #7079, #7080, #7103, #7114, #7119, #7121, #7124, #7129, #7143 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Al, soglia 0.7 | #6806 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #6788, #6970, #6971, #6975, #7016, #7042 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #6790 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.3, Mg<=1.1, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #6789, #6873, #7061 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7030 `Al <- (Ba<=0, ID<=15, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #6791 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6927 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #6793, #6816, #6871, #6883, #6885 | condizione ridondante × 5 |
| RHS=Al, soglia 0.7 | #6817 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.4, Si<=0.5, Type<=0) [RHS<=0.7]` | #6794, #6795, #6831, #6872, #6884 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #6910 `Al <- (ID<=10, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6796, #6797, #6819, #6820, #6832, #6876, #6877, #6878, #6880, #6888, #6889, #6912, #6924, #6925, #6942, #6947, #7001, #7005 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Al, soglia 0.7 | #6808 `Al <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #7013, #7142 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6945 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #6814, #7100, #7101 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #7095 `Al <- (ID<=1, K<=1.3, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #6825 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6829 `Al <- (Ca<=2, ID<=2, K<=0.3, Si<=0.1) [RHS<=0.7]` | #6911, #6943, #7019, #7024, #7078, #7092, #7122 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #6835 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #6939, #6998, #7010, #7085, #7117, #7131 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6836 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #7091, #7133 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6837 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #7089, #7130 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #6838 `Al <- (Ca<=2, ID<=10, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #6844, #7026, #7082, #7083, #7086, #7090, #7132 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #7037 `Al <- (Ba<=0, Ca<=1, ID<=9, K<=0.3, Na<=0.2) [RHS<=0.7]` | #6853, #6855, #6901, #6902, #6961, #6979 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #6893 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1, Si<=0.6) [RHS<=0.7]` | #6907, #6909, #6937, #6941, #6944 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #7088 `Al <- (ID<=10, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #6896, #7098 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #6903 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #6926, #6933, #7000, #7006 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #6904 `Al <- (ID<=7, K<=0.4, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #6905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7093 `Al <- (ID<=4, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #6908, #6999 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #7094 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #6917 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7054 `Al <- (ID<=3, K<=0.3, Na<=0.1) [RHS<=0.7]` | #6932, #7038, #7071 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #6934 `Al <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #7022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7073 `Al <- (ID<=9, K<=0.1, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #7021 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7081 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #7025, #7084 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7027 `Al <- (Ba<=0, ID<=15, K<=0.3, Na<=0.2, Si<=0.3) [RHS<=0.7]` | #7029 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #7135 `Al <- (Ba<=0, ID<=13, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #7028 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #7050 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=1.5, Na<=0.3) [RHS<=0.7]` | #7099 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #7212 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #7145, #7153, #7161, #7248 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7159 `Al <- (Ba<=0, ID<=1, Mg<=0, Si<=0.6) [RHS<=0.6]` | #7146, #7174, #7180, #7228, #7235, #7241, #7252, #7254, #7255, #7260, #7292, #7293, #7298, #7308, #7309, #7327, #7355, #7360, #7370, #7375, #7378, #7379, #7389, #7401, #7403, #7412, #7413, #7422, #7426, #7427, #7434, #7461, #7482, #7496, #7499, #7510, #7511, #7513, #7522, #7537, #7540 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.6 | #7278 `Al <- (Ba<=0, Mg<=0, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #7148, #7287 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7322 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7171, #7176, #7193, #7208, #7209, #7218, #7242, #7300, #7329, #7362, #7435, #7441, #7502, #7519, #7521, #7551 | condizione ridondante × 16 |
| RHS=Al, soglia 0.6 | #7323 `Al <- (ID<=2, K<=1.3, Na<=0) [RHS<=0.6]` | #7173, #7175, #7184, #7195, #7198, #7205, #7207, #7210, #7222, #7225, #7227, #7284, #7311, #7315, #7317, #7318, #7324, #7328, #7338, #7349, #7358, #7391, #7420, #7424, #7445, #7459, #7460, #7472, #7484, #7504, #7514, #7515, #7524, #7525, #7530, #7533, #7536, #7538, #7545, #7553 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #7179 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #7220, #7249, #7256, #7383, #7388, #7423, #7473, #7506, #7532, #7550, #7554 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #7206 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #7185, #7187, #7257, #7258, #7261, #7274, #7307, #7310, #7354, #7356, #7373, #7432, #7452, #7466, #7479, #7481, #7503, #7509 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7192 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #7454, #7490, #7494, #7495 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7202 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.6]` | #7462, #7483, #7516 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #7236 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0, Mg<=1.5, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #7409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7306 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #7237, #7377, #7381, #7406, #7539 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #7371 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #7239, #7402 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7240 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #7243, #7404, #7410 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #7340 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #7253, #7361, #7465, #7526, #7527 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #7467 `Al <- (ID<=3, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #7294, #7301, #7431, #7440, #7485, #7492, #7497 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #7498 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #7295, #7297, #7303, #7430 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #7505 `Al <- (Ba<=0, ID<=15, Mg<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #7296, #7302, #7330, #7331 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #7341 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #7359, #7411, #7436, #7470, #7507, #7520, #7528 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #7419 `Al <- (Ba<=0, Ca<=1, ID<=15, K<=0.1, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #7369, #7541 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #7374 `Al <- (Ba<=0, ID<=7, K<=0, Mg<=1.5, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #7376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7688 `Al <- (Ba<=0, Mg<=0, Na<=0.2, Si<=0.1, Type<=0) [RHS<=0.5]` | #7564, #7703 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #7668 `Al <- (Ba<=0, ID<=15, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #7568, #7790 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #7588 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Na<=0) [RHS<=0.5]` | #7589, #7594, #7596, #7598, #7599, #7603, #7616, #7623, #7634, #7641, #7647, #7649, #7650, #7671, #7672, #7709, #7713, #7731, #7733, #7734, #7757, #7774, #7778, #7780, #7788, #7808, #7810, #7821, #7831, #7843, #7845, #7852, #7854, #7866, #7873, #7874, #7875, #7879, #7889 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Al, soglia 0.5 | #7715 `Al <- (ID<=1, K<=0, Na<=0.3) [RHS<=0.5]` | #7592, #7629, #7654, #7662, #7665, #7714, #7744, #7759, #7766, #7782, #7784, #7803, #7807, #7822, #7860, #7867, #7888 | condizione ridondante × 17 |
| RHS=Al, soglia 0.5 | #7593 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #7618, #7705, #7708, #7748, #7770, #7771, #7793, #7806, #7809, #7812, #7839, #7841, #7842, #7849, #7850, #7862, #7869, #7871, #7890 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #7595 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #7615, #7823, #7844 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #7614 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #7840 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #7838 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=1, Si<=0.4) [RHS<=0.5]` | #7765, #7779, #7783, #7887 | condizione ridondante × 4 |
| RHS=Al, soglia 0.4 | #7907 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #7908, #8007, #8034, #8035, #8058, #8059, #8062, #8068 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #7915 `Al <- (Ca<=2, ID<=15, Mg<=1.5, Na<=0, Si<=0.1) [RHS<=0.4]` | #7918, #7923, #7968, #7973, #8012, #8042, #8048, #8065, #8067, #8071 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #7929 `Al <- (ID<=1, K<=0, Mg<=0, Si<=0.2) [RHS<=0.4]` | #7932, #7970, #7971, #7974, #8002, #8010, #8014, #8018, #8074, #8075, #8089 | condizione ridondante × 11 |
| RHS=Al, soglia 0.4 | #8049 `Al <- (ID<=2, K<=1.3, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #8066 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #8097 `Al <- (Ca<=2, ID<=5, Na<=0, Si<=0.1) [RHS<=0.3]` | #8100, #8102, #8107, #8111, #8122, #8132, #8137, #8140, #8144, #8153, #8155, #8165, #8168 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.3 | #8106 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #8134, #8145 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.2 | #8187 `Al <- (ID<=1, K<=1.3, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #8203, #8216 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.1 | #8241 `Al <- (Ca<=2, ID<=1, Na<=0, Si<=0.1) [RHS<=0.1]` | #8246, #8247 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8431 `Si <- (Al<=0.7, K<=1.5, Mg<=0.3, Na<=0.2) [RHS<=1.5]` | #8252, #8592, #8609 | sbilanciata × 3 |
| RHS=Si, soglia 1.5 | #8593 `Si <- (Al<=0.1, Mg<=0.2, Na<=0.8, Type<=0) [RHS<=1.5]` | #8254, #8530, #8531 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8607 `Si <- (Al<=0.9, Ca<=1, Mg<=0.4, Na<=0.3) [RHS<=1.5]` | #8255, #8257, #8356, #8474, #8475, #8507 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Si, soglia 1.5 | #8476 `Si <- (Ca<=1, Mg<=0.9, Na<=0.4, Type<=0) [RHS<=1.5]` | #8256, #8260, #8500 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8258 `Si <- (Al<=0.3, Ca<=1, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=1.5]` | #8358, #8359 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8613 `Si <- (Al<=0.3, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.5]` | #8263 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8265 `Si <- (Al<=0.1, Ca<=1, Mg<=0.7, Na<=0.8, Type<=1) [RHS<=1.5]` | #8561 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8273 `Si <- (Ca<=1, ID<=9, Mg<=1.3, Na<=0.4) [RHS<=1.5]` | #8521, #8522 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8347 `Si <- (Ca<=3, ID<=6, K<=0, Mg<=0.4) [RHS<=1.5]` | #8279, #8281, #8287, #8288, #8348, #8408, #8414, #8447, #8453, #8454, #8479, #8484, #8488, #8494, #8516, #8523 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1.5 | #8452 `Si <- (ID<=15, K<=0, Mg<=0.2, Na<=1.5) [RHS<=1.5]` | #8282, #8302, #8514 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8634 `Si <- (Al<=0.3, Ca<=1, ID<=2, K<=0.1) [RHS<=1.5]` | #8284, #8444, #8491, #8492, #8568, #8623 | condizione ridondante × 6 |
| RHS=Si, soglia 1.5 | #8518 `Si <- (K<=0, Mg<=0.2, Na<=1.5, Type<=3) [RHS<=1.5]` | #8291, #8295, #8319, #8328, #8337, #8374, #8376, #8377, #8409, #8424, #8503, #8525, #8527, #8635 | condizione ridondante × 10; sbilanciata × 4 |
| RHS=Si, soglia 1.5 | #8646 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=1.3, Na<=0.6) [RHS<=1.5]` | #8293, #8648 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8496 `Si <- (Al<=0.2, ID<=15, K<=0.1, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8294 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8640 `Si <- (Ca<=2, K<=0, Mg<=0.4, Type<=0) [RHS<=1.5]` | #8296, #8301, #8641 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8504 `Si <- (Ca<=1, K<=0.1, Mg<=1.5, Na<=0.4, Type<=1) [RHS<=1.5]` | #8310 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8375 `Si <- (Al<=0.8, Ca<=1, K<=0, Mg<=0.5) [RHS<=1.5]` | #8317, #8318, #8324, #8333, #8338, #8423, #8513, #8639 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.5 | #8430 `Si <- (Al<=0.1, K<=0.3, Mg<=0.1, Na<=1) [RHS<=1.5]` | #8320, #8334, #8335, #8341 | condizione ridondante × 4 |
| RHS=Si, soglia 1.5 | #8510 `Si <- (Ca<=1, K<=0.1, Mg<=0.1, Na<=0.6, Type<=3) [RHS<=1.5]` | #8321, #8322, #8326 | sbilanciata × 3 |
| RHS=Si, soglia 1.5 | #8427 `Si <- (Al<=1.1, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.5]` | #8327, #8519, #8637 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8509 `Si <- (Ca<=1, K<=0.7, Mg<=0.4, Na<=0.4, Type<=2) [RHS<=1.5]` | #8331, #8508 | sbilanciata × 2 |
| RHS=Si, soglia 1.5 | #8355 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8585, #8587, #8645, #8651, #8652, #8654, #8655, #8656, #8657 | condizione ridondante × 9 |
| RHS=Si, soglia 1.5 | #8532 `Si <- (Al<=0.1, K<=0.3, Mg<=0.3, Na<=1, Type<=1) [RHS<=1.5]` | #8366 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8533 `Si <- (Al<=0.2, K<=0.1, Mg<=0.3, Na<=1, Type<=1) [RHS<=1.5]` | #8367, #8368, #8395, #8402, #8534 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8528 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=1, Type<=0) [RHS<=1.5]` | #8369, #8386, #8404 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.5 | #8388 `Si <- (Al<=0.2, Ba<=0, Mg<=0.2, Na<=1, Type<=0) [RHS<=1.5]` | #8390 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8560 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.7, Na<=1, Type<=1) [RHS<=1.5]` | #8396 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8397 `Si <- (Al<=0.2, Ba<=2, Ca<=1, K<=0.5, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=1.5]` | #8403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8415 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=1.5, Na<=0.4) [RHS<=1.5]` | #8480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8425 `Si <- (Al<=0.2, K<=0.1, Mg<=0.1, Na<=1) [RHS<=1.5]` | #8571, #8636 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8429 `Si <- (Al<=0.2, K<=0.3, Mg<=0.1, Na<=0.6) [RHS<=1.5]` | #8432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8434 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=1.2) [RHS<=1.5]` | #8535 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8459 `Si <- (Al<=0.2, Ba<=2, ID<=15, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8448, #8582, #8588 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8574 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=9, Mg<=0.4, Na<=0.9) [RHS<=1.5]` | #8449, #8577 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8458 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.3, Na<=1.5) [RHS<=1.5]` | #8584 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8618 `Si <- (Al<=0.2, Ba<=1, Ca<=1, ID<=2) [RHS<=1.5]` | #8460 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8461 `Si <- (Al<=0.2, Ba<=2, ID<=2, Mg<=0.3, Na<=1.5) [RHS<=1.5]` | #8601 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8465 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=1.1) [RHS<=1.5]` | #8472, #8570 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8614 `Si <- (Al<=0.1, Ca<=1, Mg<=0.1, Na<=0.8) [RHS<=1.5]` | #8466 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8595 `Si <- (Al<=0.1, Ba<=0, Ca<=1, Mg<=0) [RHS<=1.5]` | #8473, #8615 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8642 `Si <- (Ca<=1, K<=0, Mg<=0.5, Type<=0) [RHS<=1.5]` | #8477, #8575 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8478 `Si <- (Ca<=3, ID<=15, K<=0, Mg<=0.2, Type<=0) [RHS<=1.5]` | #8650 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.5 | #8482 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.7, Na<=1.2) [RHS<=1.5]` | #8485, #8536, #8542, #8625, #8653 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8493 `Si <- (Al<=0.3, ID<=4, K<=0.1, Mg<=0.4, Na<=1) [RHS<=1.5]` | #8626 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8605 `Si <- (Al<=0.3, Ca<=1, Mg<=0, Na<=0.6) [RHS<=1.5]` | #8498, #8558 | condizione ridondante × 2 |
| RHS=Si, soglia 1.5 | #8617 `Si <- (Al<=0.2, Ba<=2, Ca<=1, ID<=1) [RHS<=1.5]` | #8537, #8573, #8622 | condizione ridondante × 3 |
| RHS=Si, soglia 1.5 | #8538 `Si <- (Al<=0.3, Ba<=2, Ca<=1, ID<=2, Na<=0.9) [RHS<=1.5]` | #8567 | condizione ridondante × 1 |
| RHS=Si, soglia 1.5 | #8539 `Si <- (Al<=0.3, Ba<=0, Ca<=1, ID<=4, Na<=1.1) [RHS<=1.5]` | #8566, #8624 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8878 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.4) [RHS<=1.4]` | #8660 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8794 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.3) [RHS<=1.4]` | #8661, #8670, #8891 | condizione ridondante × 3 |
| RHS=Si, soglia 1.4 | #8869 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.4]` | #8662, #8664 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8667 `Si <- (Al<=0.1, Ca<=1, Mg<=0.7, Na<=0.5, Type<=1) [RHS<=1.4]` | #8772, #8843, #8844, #8873 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.4 | #8808 `Si <- (Ca<=1, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.4]` | #8671, #8826 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8675 `Si <- (Al<=0.1, Ca<=1, K<=0, Na<=0.9, Type<=0) [RHS<=1.4]` | #8682, #8684, #8689, #8692, #8693, #8745, #8815, #8820, #8838, #8856 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8683 `Si <- (Al<=0.3, Ca<=4, ID<=2, K<=0.1, Mg<=0.2) [RHS<=1.4]` | #8793 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8707 `Si <- (Al<=1.1, Ca<=1, K<=0, Mg<=1.5, Na<=0.4) [RHS<=1.4]` | #8696, #8708, #8709, #8726, #8822, #8857, #8861 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Si, soglia 1.4 | #8827 `Si <- (Ca<=1, K<=0.1, Mg<=0.2, Na<=0.4, Type<=3) [RHS<=1.4]` | #8706, #8731 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.4 | #8788 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=1.3) [RHS<=1.4]` | #8710, #8715, #8733, #8734, #8735, #8736, #8858, #8871, #8905 | condizione ridondante × 9 |
| RHS=Si, soglia 1.4 | #8789 `Si <- (Al<=0.2, K<=0.4, Mg<=0.3, Na<=0.4) [RHS<=1.4]` | #8729, #8872 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8836 `Si <- (K<=0, Mg<=0.4, Na<=0.4, Type<=3) [RHS<=1.4]` | #8730, #8742, #8773, #8780, #8813, #8837, #8845, #8903 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8740 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.3) [RHS<=1.4]` | #8870 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8890 `Si <- (Al<=0.9, Ca<=1, Mg<=0.2, Na<=0.3) [RHS<=1.4]` | #8741, #8809 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8867 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1.4]` | #8744, #8750 | condizione ridondante × 2 |
| RHS=Si, soglia 1.4 | #8764 `Si <- (Al<=0.2, Ba<=2, Mg<=0.2, Na<=0.7, Type<=0) [RHS<=1.4]` | #8841, #8851 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8776 `Si <- (Ca<=1, ID<=15, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=1.4]` | #8814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8786 `Si <- (Al<=0.1, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1.4]` | #8782, #8886 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8819 `Si <- (K<=0.1, Mg<=0.4, Na<=0.1) [RHS<=1.4]` | #8791 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8795 `Si <- (Al<=0.5, Mg<=0.4, Na<=0.1) [RHS<=1.4]` | #8887 | condizione ridondante × 1 |
| RHS=Si, soglia 1.4 | #8812 `Si <- (Ba<=0, K<=0, Mg<=0.2, Na<=0.6, Type<=3) [RHS<=1.4]` | #8901, #8904 | sbilanciata × 2 |
| RHS=Si, soglia 1.4 | #8902 `Si <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.1, Na<=0.7) [RHS<=1.4]` | #8906 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.4 | #8910 `Si <- (Al<=0.3, Ca<=1, ID<=11, Mg<=0.8, Na<=0.4) [RHS<=1.4]` | #8913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8919 `Si <- (Al<=0.1, Ca<=1, Mg<=0.8, Na<=0.4, Type<=1) [RHS<=1.3]` | #9032, #9199, #9227, #9271 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9263 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.3, Type<=1) [RHS<=1.3]` | #8920, #8922 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8921 `Si <- (Al<=0.1, Ca<=1, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=1.3]` | #9194, #9196 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.3 | #9285 `Si <- (Al<=0.4, Ca<=2, Mg<=0.4, Na<=0.2) [RHS<=1.3]` | #8924 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9136 `Si <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=1) [RHS<=1.3]` | #8925 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9132 `Si <- (Ca<=1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #8929, #8975, #9027, #9134, #9184, #9286 | condizione ridondante × 6 |
| RHS=Si, soglia 1.3 | #9268 `Si <- (Al<=0.7, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=1.3]` | #8930 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9110 `Si <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=1.3]` | #8931, #9077, #9267, #9291 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #8935 `Si <- (Ca<=1, ID<=11, Mg<=1.3, Na<=0.3) [RHS<=1.3]` | #8933, #9064, #9143 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.3 | #9020 `Si <- (Al<=1.1, ID<=4, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #8937, #9113, #9115, #9170, #9202, #9208, #9316 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Si, soglia 1.3 | #9320 `Si <- (Ca<=1, ID<=2, Na<=0.5) [RHS<=1.3]` | #8938, #9022 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #8939 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.5) [RHS<=1.3]` | #9116 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #8940 `Si <- (Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.3]` | #9061, #9207 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9099 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.4) [RHS<=1.3]` | #8946, #8951, #8954, #8955, #8956, #8957, #8958, #8959, #8970, #8971, #8972, #9093, #9094, #9146, #9147, #9163, #9167, #9234 | condizione ridondante × 18 |
| RHS=Si, soglia 1.3 | #9084 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.6) [RHS<=1.3]` | #8961, #9096, #9171, #9237 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #9174 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.6, Type<=0) [RHS<=1.3]` | #8964, #8965, #8969 | condizione ridondante × 3 |
| RHS=Si, soglia 1.3 | #9195 `Si <- (Al<=0.2, K<=0, Mg<=0.4, Na<=0.8, Type<=0) [RHS<=1.3]` | #8966, #8974, #9314 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9204 `Si <- (Ca<=1, K<=0, Na<=0.5, Type<=0) [RHS<=1.3]` | #8967, #9030, #9308, #9313 | condizione ridondante × 4 |
| RHS=Si, soglia 1.3 | #9309 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=0.8, Na<=0.6) [RHS<=1.3]` | #8968, #9097 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9025 `Si <- (Ca<=1, K<=0.2, Mg<=0, Na<=0.3) [RHS<=1.3]` | #9001, #9003, #9135, #9243, #9246, #9288, #9292 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.3 | #9098 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.2) [RHS<=1.3]` | #9002, #9221 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9017 `Si <- (Al<=0.2, ID<=9, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9200, #9252 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9018 `Si <- (Al<=0.2, ID<=15, Mg<=0.4, Na<=0.4) [RHS<=1.3]` | #9118, #9228 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9024 `Si <- (Ca<=3, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #9054, #9073, #9191 | sbilanciata × 3 |
| RHS=Si, soglia 1.3 | #9265 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.3]` | #9029, #9192 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9178 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.4, Type<=1) [RHS<=1.3]` | #9034, #9042, #9198, #9270, #9272, #9274 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9046 `Si <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=1.3]` | #9225 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9055 `Si <- (Ca<=1, ID<=15, K<=0.2, Mg<=1.3, Na<=0.4) [RHS<=1.3]` | #9258 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9063 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.8, Na<=0.4) [RHS<=1.3]` | #9142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9067 `Si <- (Ca<=1, ID<=5, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=1.3]` | #9206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9109 `Si <- (Al<=0.2, Mg<=0, Na<=0.3) [RHS<=1.3]` | #9076, #9304 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9107 `Si <- (Al<=0.5, Mg<=0.3, Na<=0.2) [RHS<=1.3]` | #9078, #9284 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9124 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.2, Na<=1.5) [RHS<=1.3]` | #9095, #9276 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9100 `Si <- (Ca<=1, ID<=3, K<=0.2, Na<=0.6) [RHS<=1.3]` | #9103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9104 `Si <- (Ca<=1, ID<=4, K<=0.7, Na<=0.4) [RHS<=1.3]` | #9105, #9153, #9165 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9106 `Si <- (Al<=0.7, Mg<=0.4, Na<=0) [RHS<=1.3]` | #9261 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9123 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9133 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9137 `Si <- (Ca<=1, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=1.3]` | #9181 | condizione ridondante × 1 |
| RHS=Si, soglia 1.3 | #9189 `Si <- (K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1.3]` | #9140, #9141 | condizione ridondante × 2 |
| RHS=Si, soglia 1.3 | #9148 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.7, Na<=0.7) [RHS<=1.3]` | #9209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9169 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.4, Na<=0.6) [RHS<=1.3]` | #9310 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.3 | #9277 `Si <- (Al<=0.2, Ba<=2, Ca<=3, ID<=2, Mg<=0.2) [RHS<=1.3]` | #9236, #9251, #9257 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9703 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #9328, #9426, #9624, #9626 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9721 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9330 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9497 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #9333, #9699 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9503 `Si <- (Ca<=1, ID<=10, K<=0, Na<=0.4) [RHS<=1.2]` | #9334, #9340, #9345, #9350, #9351, #9438, #9441, #9456, #9506, #9509, #9514, #9550, #9552, #9553, #9560, #9561, #9562, #9563, #9576, #9581, #9587, #9588, #9613, #9675, #9737 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #9335 `Si <- (Ca<=1, ID<=15, Mg<=1.3, Na<=0.2) [RHS<=1.2]` | #9458, #9548 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9337 `Si <- (Ca<=2, ID<=15, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9403, #9512 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9747 `Si <- (Ca<=1, ID<=15, K<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #9358, #9533, #9685, #9686 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9402 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #9359, #9621, #9694, #9696, #9753, #9756, #9757 | condizione ridondante × 7 |
| RHS=Si, soglia 1.2 | #9383 `Si <- (Al<=0.6, Ca<=1, K<=0.2, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #9361, #9598 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #9413 `Si <- (Ca<=1, K<=0, Mg<=1.5, Na<=0.2) [RHS<=1.2]` | #9364, #9480, #9551, #9645, #9646 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9542 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=1) [RHS<=1.2]` | #9367, #9723 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9479 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9382, #9424 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9415 `Si <- (Ca<=1, K<=0.1, Mg<=0, Na<=0.3) [RHS<=1.2]` | #9390, #9600 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9404 `Si <- (Al<=0.2, ID<=15, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9527, #9660 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9407 `Si <- (Al<=0.1, ID<=2, Mg<=0.4, Na<=1.5) [RHS<=1.2]` | #9491, #9738, #9742, #9744 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #9412 `Si <- (Ca<=3, K<=0, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9467, #9607 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #9416 `Si <- (Ca<=3, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #9469, #9475, #9606 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #9417 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #9577, #9631 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9418 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #9442, #9578, #9630, #9640 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9629 `Si <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.2]` | #9428 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9627 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.5, Type<=1) [RHS<=1.2]` | #9429, #9628, #9705 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9632 `Si <- (Ba<=0, Ca<=1, ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1.2]` | #9440, #9662, #9664 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #9659 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1.2]` | #9449, #9704 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9450 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #9605, #9618, #9748 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9452 `Si <- (Ca<=1, ID<=14, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #9454 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9453 `Si <- (Ca<=1, ID<=15, K<=0.7, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #9549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9471 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9619 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9574 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #9476 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9481 `Si <- (Al<=0.2, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #9750 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9486 `Si <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.2) [RHS<=1.2]` | #9487, #9555, #9556, #9638, #9639 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #9496 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #9700, #9702 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #9500 `Si <- (Al<=0.7, Mg<=0.2, Na<=0) [RHS<=1.2]` | #9575, #9608 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9501 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #9720 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9505 `Si <- (Ca<=1, ID<=4, K<=0.4, Na<=0.4) [RHS<=1.2]` | #9557 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9508 `Si <- (ID<=4, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #9612 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9526 `Si <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.3, Na<=0.4) [RHS<=1.2]` | #9528, #9579, #9583, #9584 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #9529 `Si <- (Al<=0.2, Ba<=0, ID<=13, Mg<=0.1, Na<=0.7) [RHS<=1.2]` | #9530, #9531, #9676, #9677, #9689, #9692, #9711, #9712 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #9546 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #9541 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #9616 `Si <- (Al<=0.2, K<=0.2, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.2]` | #9617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10078 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9776, #9876 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9783 `Si <- (Al<=0.3, Ca<=1, Mg<=1.5, Na<=0.1, Type<=0) [RHS<=1.1]` | #9785, #9875 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9787 `Si <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #9874, #9878, #9879 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9788 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #9877 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9961 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #9789 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9954 `Si <- (Ca<=1, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9792, #9960, #9964, #10002 | condizione ridondante × 4 |
| RHS=Si, soglia 1.1 | #9799 `Si <- (Ca<=1, ID<=15, Mg<=0.8, Na<=0.2) [RHS<=1.1]` | #10017 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9806 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #9801, #9867, #9936 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #9807 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #9937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9921 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.3) [RHS<=1.1]` | #9811, #9813, #9817, #9886, #9924, #9929, #9976, #9981, #9982, #9987, #10043 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #9858 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #9830, #9973, #10093 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9998 `Si <- (Ca<=1, K<=0.1, Mg<=1.5, Na<=0.1, Type<=1) [RHS<=1.1]` | #9834, #9835, #9880 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9860 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.5) [RHS<=1.1]` | #9947, #9949, #10087, #10090 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9861 `Si <- (Al<=0.1, ID<=2, Mg<=0.3, Na<=1.3) [RHS<=1.1]` | #9917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #9986 `Si <- (K<=0.1, Mg<=0.3, Na<=0) [RHS<=1.1]` | #9870, #9896, #9915, #9967, #10008 | condizione ridondante × 5 |
| RHS=Si, soglia 1.1 | #10037 `Si <- (Al<=0.5, K<=0.3, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1.1]` | #9884, #10041 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #10027 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.3, Type<=1) [RHS<=1.1]` | #9885 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10082 `Si <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #9893 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9911 `Si <- (Al<=0.6, K<=0.3, Mg<=0.4, Na<=0) [RHS<=1.1]` | #9966, #10028, #10029 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #9919 `Si <- (Al<=0.2, Ca<=1, ID<=3, Na<=0.2) [RHS<=1.1]` | #9948, #10102 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #9938 `Si <- (ID<=3, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #9934, #10023 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #9979 `Si <- (Al<=0.3, Ca<=1, ID<=3, K<=0.7, Na<=0.2) [RHS<=1.1]` | #9980, #10044, #10071 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10011 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #10084, #10086 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #10025 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #10034, #10035 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #10030 `Si <- (Al<=0.4, K<=0.1, Mg<=0.4, Na<=0.1, Type<=1) [RHS<=1.1]` | #10085 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #10031 `Si <- (Al<=0.7, K<=0.2, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #10032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10111 `Si <- (Al<=0.3, Ca<=1, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1]` | #10404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10494 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #10117, #10399, #10415 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10125 `Si <- (Ca<=1, ID<=11, K<=0, Na<=0.3) [RHS<=1]` | #10126, #10160, #10173, #10190, #10276, #10285, #10289, #10290, #10292, #10510 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10433 `Si <- (ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #10153, #10155, #10158, #10170, #10181, #10383, #10391, #10563 | condizione ridondante × 8 |
| RHS=Si, soglia 1 | #10154 `Si <- (Ca<=1, ID<=6, Mg<=0.8, Na<=0.2) [RHS<=1]` | #10353 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10566 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #10162, #10379, #10532 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #10164 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #10354, #10516 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10186 `Si <- (Al<=0.3, Ca<=1, K<=0, Na<=0.1, Type<=0) [RHS<=1]` | #10239, #10428 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10371 `Si <- (Al<=0.1, ID<=15, Mg<=0.4, Na<=0.3) [RHS<=1]` | #10202, #10320, #10384, #10531, #10534, #10542, #10559 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #10203 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #10212, #10321 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10370 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.1) [RHS<=1]` | #10207, #10209, #10210, #10375, #10462, #10484, #10565 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #10434 `Si <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #10211 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10349 `Si <- (K<=0.1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #10398 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10350 `Si <- (K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #10406 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #10362 `Si <- (K<=0.1, Na<=0, Type<=0) [RHS<=1]` | #10403, #10409 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #10513 `Si <- (Ca<=1, ID<=15, K<=0.2, Mg<=1.5, Na<=0.3) [RHS<=1]` | #10527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10580 `Si <- (Ca<=1, ID<=2, K<=0.2, Na<=0.3) [RHS<=0.9]` | #10605, #10673, #10710, #10762 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10584 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #10589, #10590, #10601, #10603, #10617, #10663, #10683, #10684, #10687, #10693, #10720, #10725 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10813 `Si <- (ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.9]` | #10593, #10604, #10672, #10715, #10717, #10727, #10769, #10874 | condizione ridondante × 8 |
| RHS=Si, soglia 0.9 | #10785 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=0.9]` | #10631, #10658 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #10674 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #10638, #10718 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #10666 `Si <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #10782, #10794 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #10716 `Si <- (Al<=0.2, ID<=8, K<=0.3, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #10786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10887 `Si <- (Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.8]` | #10917, #10918, #10980, #10993, #11027, #11055, #11110, #11113, #11160, #11171 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #11095 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #10889, #10910, #10947, #11014, #11016, #11057, #11165, #11216 | condizione ridondante × 8 |
| RHS=Si, soglia 0.8 | #10890 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.1) [RHS<=0.8]` | #10990 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11181 `Si <- (Ca<=1, ID<=8, K<=0.2, Mg<=0.5, Na<=0.1) [RHS<=0.8]` | #10925 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11030 `Si <- (Al<=0.1, ID<=8, K<=0.4, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #10944, #11127 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #10958 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #10948, #10949, #10950, #10955, #10988, #11031, #11054, #11099, #11115, #11123, #11124, #11168, #11169, #11212 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #10989 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.5) [RHS<=0.8]` | #11024 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11078 `Si <- (Al<=0.2, ID<=8, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #11022, #11086, #11117, #11158, #11201, #11206, #11209, #11211 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #11063 `Si <- (Ba<=0, ID<=3, K<=0.2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #11125 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #11116 `Si <- (Al<=0.3, Ba<=0, ID<=8, K<=0.2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #11221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #11266 `Si <- (Al<=0.3, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.7]` | #11237, #11238, #11241, #11245, #11279 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #11352 `Si <- (Al<=0.2, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.6]` | #11337, #11360, #11364 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.5 | #11457 `Si <- (Al<=0.1, Ca<=1, ID<=8, K<=0, Na<=0.1) [RHS<=0.5]` | #11471, #11473, #11479 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1.5 | #11634 `K <- (Al<=0.5, ID<=4, Type<=0) [RHS<=1.5]` | #11605, #11631, #11632, #11635, #11644, #11645, #11646, #11673 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11607 `K <- (Al<=1.1, ID<=7, Na<=0.1) [RHS<=1.5]` | #11638, #11649 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11622 `K <- (Ba<=0, Ca<=2, Na<=1, Type<=1) [RHS<=1.5]` | #11608, #11617, #11618, #11678, #11679 | condizione ridondante × 5 |
| RHS=K, soglia 1.5 | #11670 `K <- (Ca<=1, Mg<=1.5, Na<=0.8) [RHS<=1.5]` | #11609, #11621, #11655, #11677, #11682 | condizione ridondante × 5 |
| RHS=K, soglia 1.5 | #11665 `K <- (Al<=0.4, Ba<=0, Na<=0.1) [RHS<=1.5]` | #11610, #11625, #11628, #11629, #11642, #11658, #11664, #11667, #11669 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11688 `K <- (Ca<=2, ID<=10, Na<=0.5) [RHS<=1.5]` | #11612, #11647, #11648, #11650, #11651, #11652, #11681, #11683, #11686 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11661 `K <- (Al<=0.3, Ca<=2, Na<=0.6, Type<=3) [RHS<=1.5]` | #11614, #11615 | condizione ridondante × 2 |
| RHS=K, soglia 1.5 | #11659 `K <- (Al<=0.2, Ca<=2, Na<=1, Type<=3) [RHS<=1.5]` | #11616, #11656 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.5 | #11675 `K <- (Ca<=2, Na<=0.9, Type<=0) [RHS<=1.5]` | #11619, #11620, #11657, #11663 | condizione ridondante × 4 |
| RHS=K, soglia 1.5 | #11624 `K <- (Al<=1.4, Na<=0, Type<=2) [RHS<=1.5]` | #11626, #11627, #11662, #11666, #11668, #11674 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=K, soglia 1.5 | #11633 `K <- (Al<=1.1, ID<=5, Mg<=1.3, Na<=1.2) [RHS<=1.5]` | #11654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.5 | #11676 `K <- (Ca<=2, Na<=0.3, Type<=1) [RHS<=1.5]` | #11660, #11671 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11690 `K <- (Al<=0.5, ID<=15, Na<=0.1) [RHS<=1.4]` | #11691, #11693, #11737, #11782, #11808, #11837, #11959, #11998, #12032, #12175 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1.4 | #11712 `K <- (ID<=2, Si<=0.6) [RHS<=1.4]` | #11694, #11717, #11794, #11861, #11870, #11901, #11961, #11972, #11980, #11983, #11993, #12171, #12177, #12187 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11711 `K <- (ID<=1, Si<=1.4) [RHS<=1.4]` | #11695, #11841, #11900, #11905, #11981, #12184 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11726 `K <- (ID<=2, Na<=0.1) [RHS<=1.4]` | #11696, #11995, #12185 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #12142 `K <- (Ca<=2, Na<=0.9, Si<=0.9) [RHS<=1.4]` | #11697, #11698, #11722, #11733, #11739, #11742, #11745, #11749, #11750, #11751, #11752, #11753, #11772, #11773, #11774, #11815, #11816, #11824, #11830, #11834, #11887, #11954, #11970, #12010, #12023, #12027, #12028, #12044, #12045, #12046, #12049, #12053, #12054, #12057, #12063, #12064, #12072, #12076, #12078, #12089, #12114, #12115, #12116, #12141 | condizione ridondante × 43; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11719 `K <- (Mg<=1.3, Si<=1.4, Type<=0) [RHS<=1.4]` | #11699, #11714, #11754, #11761, #11829, #11853, #11969, #11971, #11973, #12016, #12017, #12018, #12047, #12055, #12074, #12134 | condizione ridondante × 15; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11966 `K <- (Ca<=2, Mg<=0.8, Na<=0.7) [RHS<=1.4]` | #11700, #11701, #11702, #11732, #11760, #11826, #12029, #12048, #12065, #12067, #12068, #12090, #12117, #12119 | condizione ridondante × 14 |
| RHS=K, soglia 1.4 | #12139 `K <- (Ca<=2, Na<=0.4, Si<=1.3) [RHS<=1.4]` | #11703, #11730, #11812, #11942, #12103 | condizione ridondante × 5 |
| RHS=K, soglia 1.4 | #12140 `K <- (Ca<=2, Na<=0.5, Si<=1.1) [RHS<=1.4]` | #11704, #12169 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11975 `K <- (Al<=0.2, Ca<=2, Mg<=1.5, Type<=1) [RHS<=1.4]` | #11705, #12062, #12092 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11956 `K <- (Al<=0.6, Ca<=2, Na<=0.1) [RHS<=1.4]` | #11706, #11708, #11771, #11823, #11866, #11920, #11958, #12024, #12031, #12121, #12166 | condizione ridondante × 7; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11707 `K <- (Al<=0.1, Na<=1.2, Si<=0.2) [RHS<=1.4]` | #11762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11718 `K <- (Mg<=0.2, Na<=0) [RHS<=1.4]` | #11710, #11918, #11925, #11926, #11950, #11957, #11964, #11968, #12013, #12014, #12056, #12070, #12100, #12162 | condizione ridondante × 14 |
| RHS=K, soglia 1.4 | #11988 `K <- (ID<=15, Mg<=0.7, Si<=1.4) [RHS<=1.4]` | #11715, #11725, #11731, #11775, #11786, #11791, #11793, #11797, #11804, #11827, #11828, #11840, #11843, #11845, #11846, #11875, #11878, #11881, #11888, #11889, #11907, #11914, #11936, #11937, #11960, #11986, #11997, #12005, #12006, #12007, #12008, #12009, #12033, #12035, #12073, #12084, #12085, #12086, #12127, #12129, #12130, #12172 | condizione ridondante × 41; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11720 `K <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=1.4]` | #11864, #11865, #11916 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12015 `K <- (Mg<=0.4, Si<=0.1) [RHS<=1.4]` | #11721, #11756, #11758, #11919, #12019, #12022, #12088, #12110, #12135 | condizione ridondante × 9 |
| RHS=K, soglia 1.4 | #12174 `K <- (ID<=4, Na<=0.4, Si<=1.4) [RHS<=1.4]` | #11724, #11734, #11735, #11780, #11807, #11906 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #11965 `K <- (Ca<=2, Mg<=1.4, Na<=0.3) [RHS<=1.4]` | #11728, #11922, #11928, #11948, #12059, #12069, #12113, #12144, #12165 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 1.4 | #11857 `K <- (Ca<=3, ID<=7, Si<=0.2) [RHS<=1.4]` | #11729, #11838, #11839, #11884, #12087 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11898 `K <- (Al<=0.2, ID<=3) [RHS<=1.4]` | #11736, #11904 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11738 `K <- (Al<=0.8, Si<=0.1, Type<=0) [RHS<=1.4]` | #11917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12039 `K <- (Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=1.4]` | #11740, #11741, #11743, #11746, #11747, #12096, #12147, #12148, #12149, #12150 | condizione ridondante × 10 |
| RHS=K, soglia 1.4 | #12040 `K <- (Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=1.4]` | #11744, #12153 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12042 `K <- (Mg<=0.2, Na<=0.5, Si<=1.2) [RHS<=1.4]` | #11748, #12066, #12098, #12104, #12122, #12155 | condizione ridondante × 6 |
| RHS=K, soglia 1.4 | #12136 `K <- (Ca<=2, Na<=1.2, Si<=0.5) [RHS<=1.4]` | #11757, #12026 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11759 `K <- (Al<=0.3, Ca<=2, Si<=0.8) [RHS<=1.4]` | #11818, #12021 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11855 `K <- (Al<=0.1, Mg<=1.3, Type<=1) [RHS<=1.4]` | #11763, #11767, #11923, #11940, #11944, #11951, #12081, #12158, #12159, #12160 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11766 `K <- (Al<=0.6, Mg<=0.7, Si<=0.4) [RHS<=1.4]` | #11764, #12050, #12082, #12152, #12157 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11768 `K <- (Al<=0.4, Mg<=0.1, Si<=1.5) [RHS<=1.4]` | #12097, #12102, #12151 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11769 `K <- (Al<=0.5, Mg<=0.1, Si<=1.3) [RHS<=1.4]` | #11770, #12101 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11856 `K <- (Ca<=2, ID<=7, Si<=1.4) [RHS<=1.4]` | #11776, #11789, #11790, #11792, #11799, #11803, #11876, #11879, #11880, #11908, #11912, #11963, #11978, #11987, #11992, #12034, #12036, #12083, #12170 | condizione ridondante × 17; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11860 `K <- (Ca<=4, ID<=4, Si<=1.4) [RHS<=1.4]` | #11781, #11796, #11801, #11810, #11872, #11873, #11882, #11911, #11989, #12001, #12002, #12124, #12126, #12132, #12183 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11783 `K <- (Al<=1.1, ID<=6, Mg<=1.3, Na<=0.3) [RHS<=1.4]` | #11784, #11788, #11902, #11933, #11934, #11935, #11962, #12128 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11785 `K <- (Al<=0.5, ID<=15, Mg<=1.3, Na<=0.2) [RHS<=1.4]` | #11802, #11842 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11874 `K <- (Al<=0.5, ID<=5, Mg<=1.3) [RHS<=1.4]` | #11787, #11798, #11990, #12181 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11800 `K <- (Al<=0.7, ID<=3, Type<=0) [RHS<=1.4]` | #11795, #11869, #11871, #12000, #12123 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11811 `K <- (Al<=0.2, ID<=7, Si<=0.2, Type<=0) [RHS<=1.4]` | #11913, #11977 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.4 | #11813 `K <- (Al<=0.6, Ca<=3, Na<=1, Si<=0.2) [RHS<=1.4]` | #11897, #12025, #12118 | sbilanciata × 3 |
| RHS=K, soglia 1.4 | #11854 `K <- (Al<=0.5, Mg<=0.7, Type<=1) [RHS<=1.4]` | #11814, #11819, #11821, #11832, #11833, #11885, #11886, #11893, #11894, #11896, #11946, #11947, #11949, #11953, #11974, #11976, #12012, #12075, #12077, #12080, #12167 | condizione ridondante × 20; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11941 `K <- (Al<=0.4, Ca<=1, Na<=1.4, Type<=3) [RHS<=1.4]` | #11817, #11822, #12060, #12079, #12091 | sbilanciata × 5 |
| RHS=K, soglia 1.4 | #12112 `K <- (Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1.4]` | #11831 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12161 `K <- (Al<=0.6, Mg<=0.4, Na<=0.5, Si<=1) [RHS<=1.4]` | #11835, #12093, #12094, #12099, #12105, #12106, #12154, #12156, #12163, #12164, #12168 | sbilanciata × 9; condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #11863 `K <- (Ca<=2, ID<=13, Si<=0.5) [RHS<=1.4]` | #11844, #11859, #11999, #12043 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11858 `K <- (Ca<=3, ID<=15, Si<=0.1) [RHS<=1.4]` | #11883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #11862 `K <- (Ca<=4, ID<=5, Si<=0.2) [RHS<=1.4]` | #11991, #12176, #12178 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 1.4 | #12120 `K <- (Mg<=0.7, Na<=0.6, Si<=0.6, Type<=3) [RHS<=1.4]` | #11891, #12051, #12052 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #12137 `K <- (Ca<=2, Na<=1.5, Si<=0.4) [RHS<=1.4]` | #11892 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #11895 `K <- (Al<=0.7, Ca<=2, Mg<=1.5, Si<=0.6) [RHS<=1.4]` | #12071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12004 `K <- (Al<=0.2, Ca<=2, ID<=11) [RHS<=1.4]` | #11909, #12125, #12133 | condizione ridondante × 3 |
| RHS=K, soglia 1.4 | #11927 `K <- (Al<=1, Mg<=0.2, Na<=0.3) [RHS<=1.4]` | #11910, #12146 | condizione ridondante × 2 |
| RHS=K, soglia 1.4 | #12138 `K <- (Ca<=2, Na<=0.2, Si<=1.5) [RHS<=1.4]` | #11921, #12058, #12143 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.4 | #11945 `K <- (Al<=1.2, Ca<=0, Na<=1.3, Type<=2) [RHS<=1.4]` | #11952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12111 `K <- (Ca<=2, Si<=0.5, Type<=0) [RHS<=1.4]` | #12020 | condizione ridondante × 1 |
| RHS=K, soglia 1.4 | #12061 `K <- (Al<=0.4, Mg<=0.2, Na<=1, Type<=4) [RHS<=1.4]` | #12095 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.4 | #12108 `K <- (Al<=1, Ca<=6, Mg<=0.2, Na<=0.4) [RHS<=1.4]` | #12109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.3 | #12188 `K <- (Al<=0.1, Na<=0.4, Si<=0.2) [RHS<=1.3]` | #12200 | condizione ridondante × 1 |
| RHS=K, soglia 1.3 | #12205 `K <- (Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.3]` | #12189, #12191, #12196, #12197, #12204 | condizione ridondante × 5 |
| RHS=K, soglia 1.2 | #12208 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #12225, #12277 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12211 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #12209, #12215, #12224, #12235, #12245, #12246, #12248 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.2 | #12260 `K <- (Al<=1.2, Ba<=1, ID<=2, Mg<=1.5, Na<=0.4) [RHS<=1.2]` | #12214, #12241, #12263 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12218 `K <- (Al<=0.3, Ca<=1, Si<=1.4) [RHS<=1.2]` | #12234, #12265 | condizione ridondante × 2 |
| RHS=K, soglia 1.2 | #12253 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #12220, #12240, #12242, #12254, #12257, #12271, #12273 | condizione ridondante × 7 |
| RHS=K, soglia 1.2 | #12269 `K <- (Ca<=1, Na<=0.6, Si<=1.2) [RHS<=1.2]` | #12228, #12229, #12230, #12231, #12232, #12233, #12243, #12268 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #12251 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #12278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #12252 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #12256, #12258, #12272 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #12270 `K <- (Ca<=1, Na<=0.5, Si<=1.4) [RHS<=1.2]` | #12264 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12279 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=1.1]` | #12298, #12339, #12370, #12411 | condizione ridondante × 4 |
| RHS=K, soglia 1.1 | #12346 `K <- (Al<=0.6, Ca<=3, Na<=0.2, Si<=0.2, Type<=4) [RHS<=1.1]` | #12280, #12349, #12380, #12381 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12430 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #12281, #12282, #12290, #12299, #12300, #12301, #12305, #12306, #12307, #12311, #12312, #12329, #12331, #12334, #12335, #12358, #12361, #12365, #12369, #12374, #12375, #12384, #12385, #12392, #12393, #12395, #12410, #12414, #12415, #12416 | condizione ridondante × 28; sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12283 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #12340 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12285 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #12291, #12317, #12319, #12326, #12421, #12447, #12452 | condizione ridondante × 7 |
| RHS=K, soglia 1.1 | #12379 `K <- (Ba<=0, Mg<=1.5, Si<=0.1) [RHS<=1.1]` | #12287, #12316, #12341, #12387, #12400, #12435, #12441 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12438 `K <- (Ca<=1, Na<=0.4, Si<=1.5) [RHS<=1.1]` | #12288, #12332, #12389, #12390, #12399, #12412, #12413, #12431 | condizione ridondante × 8 |
| RHS=K, soglia 1.1 | #12439 `K <- (Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #12289, #12321, #12328, #12330, #12333, #12378, #12396, #12426, #12434, #12437 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12293 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #12418 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12427 `K <- (Ba<=0, Ca<=2, Na<=0.2, Si<=1.5) [RHS<=1.1]` | #12297 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12354 `K <- (Ba<=0, Mg<=1.3, Na<=0.6, Si<=1) [RHS<=1.1]` | #12302, #12303, #12309, #12313, #12336, #12338, #12360, #12363, #12368, #12391, #12394, #12397, #12398, #12417, #12428 | condizione ridondante × 13; sbilanciata × 2 |
| RHS=K, soglia 1.1 | #12388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #12304, #12308, #12350, #12351, #12383, #12405, #12406, #12424 | condizione ridondante × 8 |
| RHS=K, soglia 1.1 | #12314 `K <- (Al<=0.2, Ca<=3, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #12450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12444 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #12315, #12442 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12318 `K <- (Al<=0.2, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #12443, #12448, #12451 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12364 `K <- (Al<=0.4, Ba<=0, Mg<=1.3, Si<=1.5) [RHS<=1.1]` | #12320, #12337, #12367, #12377 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12401 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=5) [RHS<=1.1]` | #12342, #12343, #12344, #12407, #12408, #12409 | condizione ridondante × 6 |
| RHS=K, soglia 1.1 | #12366 `K <- (Al<=0.3, Ba<=2, Mg<=1, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #12345 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #12347 `K <- (Al<=0.5, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #12382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12355 `K <- (Ba<=0, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1.1]` | #12362, #12423, #12429 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12356 `K <- (Ba<=0, Mg<=0.4, Na<=0, Si<=1.5) [RHS<=1.1]` | #12425 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12432 `K <- (Ba<=2, Ca<=1, Na<=0.5, Si<=1.4) [RHS<=1.1]` | #12376, #12433 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #12402 `K <- (Ba<=0, Ca<=2, ID<=10, Na<=1.1, Si<=1.5) [RHS<=1.1]` | #12403, #12404 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12419 `K <- (Al<=0.7, Ba<=0, Ca<=2, Si<=0.5) [RHS<=1.1]` | #12420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #12422 `K <- (Al<=0.2, Ba<=2, Na<=0.3, Si<=0.2) [RHS<=1.1]` | #12449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12722 `K <- (Ca<=1, ID<=15, Na<=0.9) [RHS<=1]` | #12456, #12462, #12463, #12466, #12478, #12479, #12480, #12486, #12517, #12518, #12519, #12520, #12521, #12522, #12523, #12524, #12531, #12532, #12559, #12560, #12561, #12562, #12564, #12572, #12577, #12578, #12607, #12608, #12609, #12610, #12639, #12640, #12641, #12642, #12643, #12644, #12645, #12646, #12647, #12648, #12649, #12650, #12676, #12677, #12678, #12679, #12680, #12681, #12682, #12689, #12698, #12699, #12700, #12701, #12706, #12707, #12709, #12710, #12711, #12712 | condizione ridondante × 59; sbilanciata × 1 |
| RHS=K, soglia 1 | #12636 `K <- (Al<=0.5, Ca<=1, Mg<=1.2) [RHS<=1]` | #12457, #12459, #12460, #12465, #12469, #12470, #12471, #12474, #12476, #12484, #12485, #12507, #12513, #12516, #12537, #12551, #12552, #12553, #12554, #12555, #12563, #12576, #12614, #12615, #12616, #12619, #12620, #12623, #12625, #12671, #12673, #12675, #12688, #12696 | condizione ridondante × 33; sbilanciata × 1 |
| RHS=K, soglia 1 | #12568 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1) [RHS<=1]` | #12458, #12494, #12502, #12504, #12543, #12544, #12569, #12571, #12589, #12590, #12591, #12599, #12601, #12602, #12605, #12613, #12631, #12634, #12656, #12658, #12683 | condizione ridondante × 19; sbilanciata × 2 |
| RHS=K, soglia 1 | #12482 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=1]` | #12461, #12493, #12500, #12501, #12545, #12546, #12547, #12587, #12588, #12592, #12593, #12597, #12598, #12600, #12603, #12606, #12632, #12633, #12635, #12651, #12652, #12653, #12654, #12655, #12684 | condizione ridondante × 25 |
| RHS=K, soglia 1 | #12714 `K <- (Ba<=0, Ca<=2, Si<=1.5, Type<=0) [RHS<=1]` | #12464, #12467, #12475, #12505, #12506, #12514, #12533, #12534, #12596, #12622, #12664, #12665, #12666, #12667, #12713, #12715 | condizione ridondante × 12; sbilanciata × 4 |
| RHS=K, soglia 1 | #12595 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.4, Type<=3) [RHS<=1]` | #12468, #12495, #12510, #12612, #12657 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12567 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.6) [RHS<=1]` | #12472, #12509, #12548 | condizione ridondante × 3 |
| RHS=K, soglia 1 | #12626 `K <- (Ba<=0, Na<=0, Si<=1.5) [RHS<=1]` | #12473, #12483 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12574 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #12477, #12491, #12575, #12580, #12581, #12582, #12638, #12659, #12660, #12661, #12670, #12674, #12693, #12694, #12705, #12720 | condizione ridondante × 16 |
| RHS=K, soglia 1 | #12481 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.2) [RHS<=1]` | #12492, #12566, #12611, #12702 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1 | #12703 `K <- (Ba<=1, Ca<=1, Si<=0.5) [RHS<=1]` | #12489, #12528, #12529, #12704, #12716, #12719 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 1 | #12490 `K <- (Al<=0.3, Ca<=0, Si<=1.4) [RHS<=1]` | #12530, #12669 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12570 `K <- (Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.2) [RHS<=1]` | #12496, #12497, #12511, #12515, #12557, #12617, #12618, #12628 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 1 | #12498 `K <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #12512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #12717 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #12499 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12672 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #12503, #12627 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #12637 `K <- (Al<=0.4, Ca<=1, Mg<=1.5) [RHS<=1]` | #12508, #12526, #12535, #12538, #12539, #12540, #12583, #12585, #12586, #12594, #12621, #12624, #12687 | condizione ridondante × 13 |
| RHS=K, soglia 1 | #12584 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Si<=1.5) [RHS<=1]` | #12525, #12663, #12668, #12691, #12692 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 1 | #12550 `K <- (Al<=0.1, Ba<=0, Mg<=1.3) [RHS<=1]` | #12536, #12662, #12690, #12695 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #12542 `K <- (Ca<=0, ID<=15, Si<=1.5) [RHS<=1]` | #12708, #12723, #12724 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #12697 `K <- (Ba<=0, Ca<=3, Na<=0.1, Si<=0.7) [RHS<=1]` | #12556, #12565 | sbilanciata × 2 |
| RHS=K, soglia 1 | #12573 `K <- (Ca<=1, Si<=0.4) [RHS<=1]` | #12604 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #12629 `K <- (Ba<=0, Ca<=6, Mg<=1.3, Na<=0.4, Si<=1.4, Type<=0) [RHS<=1]` | #12630, #12685, #12686 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.9 | #13021 `K <- (Ca<=1, ID<=15, Na<=0.8) [RHS<=0.9]` | #12725, #12735, #12736, #12737, #12739, #12741, #12754, #12776, #12777, #12786, #12787, #12789, #12790, #12791, #12792, #12794, #12795, #12796, #12826, #12846, #12847, #12850, #12851, #12853, #12854, #12856, #12858, #12859, #12887, #12888, #12889, #12890, #12921, #12922, #12923, #12924, #12925, #12926, #12927, #12928, #12930, #12963, #12964, #12965, #12966, #12967, #12968, #12969, #12970, #12971, #12984, #12998 | condizione ridondante × 52 |
| RHS=K, soglia 0.9 | #12726 `K <- (Ba<=0, ID<=15, Mg<=0.7, Si<=0.2) [RHS<=0.9]` | #13020 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12906 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #12727, #12728, #12733, #12743, #12748, #12749, #12750, #12751, #12752, #12755, #12759, #12760, #12762, #12767, #12772, #12801, #12802, #12804, #12809, #12813, #12817, #12834, #12835, #12837, #12843, #12844, #12845, #12867, #12870, #12872, #12873, #12874, #12895, #12903, #12904, #12905, #12908, #12918, #12919, #12932, #12945, #12946, #12948, #12950, #12952, #12988, #12990, #12991, #12993, #13001, #13002, #13014, #13015, #13016 | condizione ridondante × 53; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12879 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1) [RHS<=0.9]` | #12729, #12731, #12778, #12780, #12797, #12799, #12800, #12816, #12818, #12819, #12821, #12827, #12829, #12830, #12831, #12832, #12871, #12880, #12881, #12897, #12899, #12916, #12917, #12931, #12933, #12974, #12975, #12999, #13017 | condizione ridondante × 26; sbilanciata × 3 |
| RHS=K, soglia 0.9 | #12978 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=1.1) [RHS<=0.9]` | #12730, #12798, #12828 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #12744 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.2, Type<=2) [RHS<=0.9]` | #12732, #12877, #12894, #12934, #12972, #12973 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #12814 `K <- (Al<=1.2, Ba<=0, Ca<=3, Na<=0.1, Si<=1) [RHS<=0.9]` | #12734, #12806, #12876, #12896, #12914 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12940 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #12738, #12753, #12765, #12766, #12769, #12773, #12774, #12775, #12884, #12885, #12886, #12910, #12912, #12941, #12942, #12957, #13005, #13008, #13009 | condizione ridondante × 19 |
| RHS=K, soglia 0.9 | #12740 `K <- (Ca<=0, ID<=15, Mg<=1.5, Na<=1.5) [RHS<=0.9]` | #12825, #12852, #12857 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.9 | #12781 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #12742, #12909, #13006, #13010 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12862 `K <- (Ca<=0, Si<=1) [RHS<=0.9]` | #12756, #12758, #12763, #12785, #12833, #12863, #12864, #12883, #12902, #12907, #12920, #12938, #12953, #12954, #12985, #12986, #13000, #13018, #13019 | condizione ridondante × 19 |
| RHS=K, soglia 0.9 | #12944 `K <- (Ca<=1, Na<=1.5, Si<=0.5, Type<=1) [RHS<=0.9]` | #12757, #12803, #12807, #12808, #12836, #12838, #12839, #12841, #12849, #12868, #12892, #12943, #12947, #12955, #12958, #12961, #12977, #12982, #12992, #12996 | condizione ridondante × 10; sbilanciata × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #13012 `K <- (Al<=1.2, Ca<=1, Mg<=0.2, Na<=1.4, Si<=1) [RHS<=0.9]` | #12761, #12764, #12779, #12869, #12987, #12989, #13013 | sbilanciata × 7 |
| RHS=K, soglia 0.9 | #12939 `K <- (Ca<=0, Na<=1.4, Type<=0) [RHS<=0.9]` | #12770, #12771, #12782, #12911, #13004 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #12995 `K <- (Ba<=2, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #12783, #12810, #12882 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12784 `K <- (Al<=0.5, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=0.9]` | #12811 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #12815 `K <- (Ca<=1, ID<=14, Si<=0.4) [RHS<=0.9]` | #12793, #12855 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12878 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Si<=1) [RHS<=0.9]` | #12805, #12820, #12848, #12865, #12866, #12898, #12901, #12956, #12979, #12981 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=K, soglia 0.9 | #12949 `K <- (Ca<=1, Na<=0.6, Si<=1.2, Type<=4) [RHS<=0.9]` | #12812, #12822, #12823, #12842, #12900, #12935, #12936, #12937, #12976, #12994 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #12997 `K <- (Ba<=2, Ca<=1, Na<=1.5, Si<=0.4) [RHS<=0.9]` | #12840, #12893, #12951, #12962, #12983 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #12959 `K <- (Al<=0.3, Ca<=1, Si<=0.6, Type<=5) [RHS<=0.9]` | #12980 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13225 `K <- (Al<=0.8, Ba<=0, ID<=3) [RHS<=0.8]` | #13023, #13154, #13448, #13581 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13201 `K <- (Ca<=1, ID<=13, Si<=0.5) [RHS<=0.8]` | #13024, #13025, #13046, #13047, #13048, #13049, #13062, #13063, #13064, #13065, #13087, #13143, #13145, #13147, #13148, #13149, #13150, #13157, #13159, #13163, #13164, #13175, #13177, #13178, #13179, #13180, #13182, #13226, #13227, #13229, #13230, #13244, #13245, #13246, #13250, #13251, #13252, #13253, #13258, #13259, #13269, #13270, #13280, #13286, #13289, #13334, #13335, #13336, #13338, #13344, #13345, #13426, #13427, #13428, #13429, #13433, #13434, #13435, #13437, #13438, #13439, #13440, #13450, #13451, #13452, #13453, #13484, #13485, #13487, #13488, #13489, #13490, #13491, #13492, #13495, #13526, #13532, #13550, #13552, #13578, #13579, #13583 | condizione ridondante × 79; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13199 `K <- (Ca<=1, ID<=15, Si<=0.3) [RHS<=0.8]` | #13026, #13027, #13050, #13051, #13052, #13086, #13144, #13260 | condizione ridondante × 8 |
| RHS=K, soglia 0.8 | #13028 `K <- (Ba<=0, ID<=13, Mg<=0.2, Si<=1.4) [RHS<=0.8]` | #13029, #13053, #13056, #13060, #13061, #13066, #13085, #13105, #13152, #13156, #13228, #13232, #13254, #13255, #13256, #13339, #13341, #13342, #13343, #13346, #13423, #13424, #13493, #13494, #13524, #13525, #13527, #13528, #13553, #13559 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=K, soglia 0.8 | #13200 `K <- (Ca<=1, ID<=7, Si<=1.4) [RHS<=0.8]` | #13030, #13106, #13146, #13151, #13160, #13161, #13243, #13247, #13257, #13285, #13290, #13337, #13425, #13436, #13444, #13455, #13456, #13483, #13523, #13544, #13545, #13548, #13582 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13113 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #13031, #13575 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13395 `K <- (Ca<=1, Mg<=1.5, Na<=0.1) [RHS<=0.8]` | #13033, #13045, #13075, #13186, #13187, #13188, #13190, #13191, #13192, #13212, #13307, #13317, #13371, #13400, #13401, #13406, #13409, #13481, #13482 | condizione ridondante × 19 |
| RHS=K, soglia 0.8 | #13272 `K <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=1.5) [RHS<=0.8]` | #13034, #13036, #13076, #13134, #13211, #13222, #13316 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13035 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=0.8]` | #13072, #13324 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13572 `K <- (Ca<=1, Na<=0.2, Si<=1) [RHS<=0.8]` | #13037, #13038, #13039, #13042, #13070, #13073, #13091, #13128, #13210, #13215, #13276, #13299, #13300, #13313, #13315, #13363, #13383, #13497, #13499, #13500 | condizione ridondante × 20 |
| RHS=K, soglia 0.8 | #13271 `K <- (Ba<=0, Mg<=0.4, Na<=1.5, Si<=0.2) [RHS<=0.8]` | #13040, #13356, #13404, #13498 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13470 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #13041 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13538 `K <- (Ba<=2, Ca<=1, Si<=0.3) [RHS<=0.8]` | #13043, #13115, #13288, #13298, #13328, #13333, #13355, #13469, #13477, #13508, #13539 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13396 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #13044, #13077, #13080, #13081, #13082, #13089, #13097, #13139, #13202, #13216, #13275, #13312, #13367, #13370, #13379, #13381, #13387, #13458, #13464, #13471, #13504, #13517 | condizione ridondante × 22 |
| RHS=K, soglia 0.8 | #13466 `K <- (Ca<=1, Na<=0.5, Type<=0) [RHS<=0.8]` | #13054, #13117, #13118, #13125, #13127, #13140, #13141, #13349, #13351, #13397, #13398, #13554 | condizione ridondante × 12 |
| RHS=K, soglia 0.8 | #13055 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.8]` | #13068, #13193, #13414, #13416, #13556 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13057 `K <- (Al<=1.3, Ba<=0, ID<=2, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=0.8]` | #13231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13197 `K <- (Ca<=0, ID<=13, Si<=1) [RHS<=0.8]` | #13058, #13059, #13198, #13265, #13278, #13279, #13284, #13443, #13446, #13454, #13520, #13521, #13529, #13530, #13531, #13540, #13547, #13549, #13551, #13580 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.8 | #13067 `K <- (Al<=1.1, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.8]` | #13142, #13196, #13237, #13239, #13402, #13411, #13415, #13516 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13293 `K <- (Al<=0.1, Ca<=1, Na<=1.4, Type<=3) [RHS<=0.8]` | #13071, #13078, #13234, #13294, #13376, #13475, #13505 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13571 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #13074, #13365, #13465, #13519 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #13083 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #13124 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13084 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #13480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13392 `K <- (Ca<=0, Mg<=1.5, Na<=0.5) [RHS<=0.8]` | #13088, #13388, #13393, #13422, #13467, #13473, #13509, #13510, #13537, #13570 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.8 | #13394 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #13090, #13099, #13102, #13114, #13116, #13207, #13297, #13305, #13306, #13309, #13311, #13350, #13353, #13354, #13368, #13369, #13385, #13386, #13391, #13417, #13420, #13457, #13496, #13511, #13512, #13515, #13534, #13563, #13564, #13565 | condizione ridondante × 30 |
| RHS=K, soglia 0.8 | #13092 `K <- (Al<=1.1, Ba<=0, ID<=15, Na<=0.1) [RHS<=0.8]` | #13176, #13181, #13261, #13263, #13264, #13486, #13573, #13577 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13112 `K <- (Ba<=0, ID<=4, Si<=0.7) [RHS<=0.8]` | #13093, #13155, #13340, #13413, #13522, #13546, #13574 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13094 `K <- (Al<=1.4, Ba<=1, ID<=3, Na<=0.1) [RHS<=0.8]` | #13162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13095 `K <- (Ca<=1, Mg<=0.5, Na<=1.2, Si<=0.5) [RHS<=0.8]` | #13248, #13296, #13357 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13096 `K <- (Ca<=2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #13168, #13174, #13236, #13318, #13408, #13561, #13568 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13389 `K <- (Ca<=1, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #13100, #13121, #13126, #13208, #13220, #13310, #13331, #13347, #13375, #13384, #13421, #13460, #13461, #13513, #13514, #13535, #13566, #13569 | condizione ridondante × 16; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13329 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #13101, #13165, #13204, #13209, #13217, #13303, #13304, #13321, #13325, #13332, #13374, #13377, #13382, #13503, #13533, #13567 | condizione ridondante × 14; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13557 `K <- (Ba<=0, Mg<=0.2, Si<=1, Type<=0) [RHS<=0.8]` | #13103, #13104, #13135, #13136, #13137, #13194, #13195, #13348, #13390, #13399 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13111 `K <- (Ba<=0, ID<=2, Si<=1.4) [RHS<=0.8]` | #13107, #13153, #13412 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13110 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #13169, #13506 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #13555 `K <- (Ba<=0, Mg<=1.3, Si<=0.3, Type<=0) [RHS<=0.8]` | #13119, #13560 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13221 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Na<=1, Type<=1) [RHS<=0.8]` | #13120, #13131, #13132, #13219, #13308, #13323, #13352, #13459, #13462, #13501 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13122 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=0.8]` | #13205, #13502 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13273 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #13123, #13133, #13206, #13319, #13320, #13358, #13359 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #13558 `K <- (Ba<=0, Mg<=1.5, Si<=0.2, Type<=0) [RHS<=0.8]` | #13129, #13405, #13410 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13507 `K <- (Al<=0.2, Ba<=1, Ca<=1, Si<=1.1) [RHS<=0.8]` | #13166, #13233, #13235, #13292, #13327, #13330, #13468, #13476 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=K, soglia 0.8 | #13167 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #13224, #13241, #13242 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13536 `K <- (Al<=0.4, Ca<=1, Mg<=1.5, Na<=0.5) [RHS<=0.8]` | #13172, #13213, #13314, #13372, #13518 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13274 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=1) [RHS<=0.8]` | #13203, #13302, #13322, #13326, #13360, #13362, #13366, #13419, #13463 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #13301 `K <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=0.5, Si<=1.5) [RHS<=0.8]` | #13214, #13373 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13378 `K <- (Al<=0.4, Ba<=0, Ca<=5, Mg<=0.2, Na<=1.1) [RHS<=0.8]` | #13218, #13380 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #13223 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #13240, #13472 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #13238 `K <- (Ba<=0, Na<=0.1, Si<=1.5, Type<=0) [RHS<=0.8]` | #13407 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #13441 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #13266, #13430, #13542 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #13267 `K <- (Al<=0.2, Ca<=1, ID<=15, Na<=1.1) [RHS<=0.8]` | #13282, #13431, #13449 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #13442 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #13268, #13281, #13283, #13432, #13543 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #13867 `K <- (Al<=0.3, Ca<=0, Mg<=0.5) [RHS<=0.7]` | #13584, #13778, #13843, #13844, #13845, #13940, #13941, #13942, #14002, #14030, #14043, #14047, #14056, #14065, #14067, #14068, #14222, #14223, #14225, #14267 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13605 `K <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13695, #13704, #14083, #14146, #14253 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #13825 `K <- (Al<=0.4, Ca<=1, ID<=15, Si<=0.2) [RHS<=0.7]` | #13606, #13607, #13608, #13648, #13702, #13722, #13802, #13804, #13891, #14121, #14127, #14132, #14133, #14231, #14319, #14321 | condizione ridondante × 12; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13664 `K <- (Ba<=0, ID<=15, Si<=0.1) [RHS<=0.7]` | #13609, #13610, #13624, #13700, #13703, #13721, #13745, #13803, #13809, #13849, #13892, #14128, #14131, #14232 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14059 `K <- (Al<=0.2, Ca<=1, Na<=1, Si<=0.6) [RHS<=0.7]` | #13611, #13731, #13998 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13835 `K <- (Ca<=1, Mg<=1.5, Si<=0.1) [RHS<=0.7]` | #13612, #13667, #13737, #13768, #13773, #13774, #13777, #13839, #13856, #13879, #13886, #13911, #13912, #13937, #13943, #13947, #13989, #13994, #14041, #14042, #14099, #14101, #14139, #14143, #14243, #14270, #14277, #14286, #14294, #14295 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13868 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #13613, #13615, #13616, #13618, #13727, #13728, #13729, #13749, #13752, #13753, #13770, #13772, #13939, #13972, #14112, #14157, #14168, #14208, #14209, #14210, #14240, #14245 | condizione ridondante × 22 |
| RHS=K, soglia 0.7 | #14103 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #13614, #13617, #13726, #13730, #13771, #13963, #13999 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #14136 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4) [RHS<=0.7]` | #13619, #13658, #13837, #13909, #13910, #13933, #13958, #13959, #14017, #14022, #14036, #14117, #14140, #14159, #14163, #14164, #14167, #14176, #14183, #14205, #14276 | condizione ridondante × 14; sbilanciata × 7 |
| RHS=K, soglia 0.7 | #13620 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=1.4) [RHS<=0.7]` | #13676, #13782, #13980, #14025, #14098, #14153, #14298 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13621 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #13622, #13629, #13631, #13672, #13674, #13675, #13692, #13715, #13718, #13786, #13787, #13789, #13790, #13792, #13793, #13794, #13795, #13820, #13855, #13887, #13888, #13889, #13898, #13900, #13901, #13921, #13949, #13950, #13973, #13976, #14007, #14077, #14078, #14079, #14149, #14185, #14188, #14189, #14229, #14256, #14259, #14297, #14302 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 7; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13623 `K <- (Ba<=0, ID<=4, Mg<=0.5, Si<=1.4) [RHS<=0.7]` | #13634, #13641, #13650, #13651, #13654, #13656, #13678, #13755, #13763, #13781, #13785, #13806, #13817, #13851, #13854, #13897, #13902, #13903, #13923, #13945, #13951, #13975, #14026, #14050, #14110, #14124, #14126, #14151, #14186, #14195, #14230, #14249, #14255, #14258, #14299, #14303, #14318 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=K, soglia 0.7 | #13671 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #13625, #13627, #13632, #13764, #13765, #13767, #13791, #13848, #13974, #13977, #13982, #13983, #14052, #14184 | condizione ridondante × 14 |
| RHS=K, soglia 0.7 | #13827 `K <- (Al<=0.3, Ca<=1, ID<=13, Si<=0.4) [RHS<=0.7]` | #13626, #13633, #13830, #14260 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13677 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.7) [RHS<=0.7]` | #13628, #13694, #13696, #13895, #13978, #13995, #14080, #14081, #14082, #14084, #14148, #14192, #14254 | condizione ridondante × 13 |
| RHS=K, soglia 0.7 | #13720 `K <- (Ca<=1, ID<=15, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #13630, #13691, #13716, #13719, #13762, #13766, #13797, #13798, #13799, #13800, #13801, #13893, #13894, #13896, #13981, #13984, #13985, #13986, #14006 | condizione ridondante × 17; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13871 `K <- (Al<=0.2, Ca<=0, ID<=11) [RHS<=0.7]` | #13642, #13643, #13644, #13645, #13646, #13690, #13697, #13698, #13699, #13705, #13713, #13714, #13717, #13759, #13760, #13761, #13780, #13810, #13811, #13812, #13821, #13824, #13828, #13829, #13864, #13865, #13873, #13899, #13920, #13922, #13946, #13962, #14024, #14048, #14051, #14147, #14150, #14152, #14154, #14224, #14227, #14228, #14251, #14300, #14301, #14305, #14306, #14307, #14308, #14309, #14327 | condizione ridondante × 49; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13969 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #13647, #13659, #13751, #14044, #14045, #14239, #14242, #14247 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #14325 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #13649, #13680, #13712, #13788, #13816, #13953, #13979, #14027, #14049, #14123, #14187, #14317 | condizione ridondante × 12 |
| RHS=K, soglia 0.7 | #13652 `K <- (Al<=0.2, Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #13653, #13701 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #14016 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #13657, #13956, #13957, #14174, #14203 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #14020 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #13660, #13904, #13954, #13955, #13961, #14035, #14053, #14102, #14161, #14162, #14170, #14171, #14172, #14173, #14179, #14180, #14204, #14211, #14212, #14213, #14214, #14244, #14248, #14292, #14293 | condizione ridondante × 25 |
| RHS=K, soglia 0.7 | #13663 `K <- (Ba<=0, ID<=1, Si<=1.4) [RHS<=0.7]` | #13670, #13746, #13754, #13831, #13872, #14234, #14257, #14326 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14039 `K <- (Ba<=0, Mg<=0.5, Na<=1.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #13666, #14038, #14241 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #13880 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #13668, #13882, #14040, #14237, #14268 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14106 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.7]` | #13669, #14037, #14238 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #13679 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.3) [RHS<=0.7]` | #13693, #13819, #13823, #13826, #14145, #14193, #14196, #14252, #14261, #14304 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.7 | #13948 `K <- (Ba<=0, Ca<=3, Si<=0.1, Type<=0) [RHS<=0.7]` | #13706, #13708, #13711, #13952, #14094, #14095, #14109 | condizione ridondante × 3; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14073 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #13707 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #14071 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #13724, #14000 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14283 `K <- (Al<=0.2, Ba<=2, Ca<=1, Si<=0.5) [RHS<=0.7]` | #13725, #13875, #14269 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13732 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #14166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14023 `K <- (Ca<=1, Mg<=1.5, Na<=0.8, Si<=0.3) [RHS<=0.7]` | #13733, #13769, #13841, #13905, #13907, #13932, #13960, #14015, #14019, #14069, #14113, #14118, #14155, #14158, #14165, #14169, #14177, #14275 | condizione ridondante × 10; sbilanciata × 8 |
| RHS=K, soglia 0.7 | #14072 `K <- (Al<=0.1, Ca<=5, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #13736, #13863, #14097, #14315 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13971 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #13750, #14246 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14108 `K <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=3) [RHS<=0.7]` | #13776, #14100 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13796 `K <- (Ba<=0, ID<=5, Mg<=1.3, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #13808 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13807 `K <- (Ba<=1, ID<=5, Mg<=1.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #14134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13813 `K <- (Al<=0.1, ID<=15, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #13814, #14233 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #13815 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #14122, #14125, #14129, #14130, #14322 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13834 `K <- (Ca<=0, Mg<=0.5, Si<=1.5) [RHS<=0.7]` | #14018, #14021, #14061, #14062, #14116, #14274, #14310, #14313 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #14137 `K <- (Ba<=0, Mg<=0.4, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #13838, #13857, #13859, #13906, #13908, #14141, #14160, #14206, #14285 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #13840 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #14289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14115 `K <- (Al<=0.4, Ca<=1, Mg<=1.5, Si<=0.2) [RHS<=0.7]` | #13858, #13861, #13862, #13878, #13916 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #14107 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #13860, #13918 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13970 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Type<=0) [RHS<=0.7]` | #13876, #13997, #14046, #14226, #14272 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #13877 `K <- (Al<=0.3, Ca<=1, Si<=0.3, Type<=4) [RHS<=0.7]` | #14114, #14236, #14284 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #13885 `K <- (Al<=0.1, Ca<=1, Si<=1.5, Type<=0) [RHS<=0.7]` | #13996, #14001 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #13944 `K <- (Ca<=0, Si<=0.3, Type<=0) [RHS<=0.7]` | #14014, #14031, #14032, #14057, #14058, #14311 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #14029 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #14055, #14288 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #14312 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #14060, #14070, #14178 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14135 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #14181, #14207, #14215 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #14156 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Na<=1.5, Si<=1) [RHS<=0.7]` | #14182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #14194 `K <- (Al<=1.2, Ba<=0, ID<=2, Mg<=1.5, Na<=0.4) [RHS<=0.7]` | #14250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14373 `K <- (Al<=0.2, Ba<=0, Mg<=1.3, Na<=0.3) [RHS<=0.6]` | #14329, #14454, #14458, #14624, #14695, #14777, #15033, #15255 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #15332 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14330, #14900, #14955, #14956, #14957, #14961, #15193 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14331 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #15383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14334 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #14388, #14475, #14532, #14534, #14614, #14686, #14711, #14712, #14882, #15082, #15098, #15252, #15369, #15376 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.6 | #14335 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #14449, #14479, #14595, #14613 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14339 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14633, #14701, #15076, #15339 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14340 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #14628, #14665, #15357, #15359 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14342 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #14664, #15347, #15353, #15354 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14343 `K <- (Al<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #15335 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15056 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #14346, #14419, #14510, #14538, #14540, #14716, #14717, #14719, #15083, #15086, #15133, #15137, #15181, #15183, #15191, #15209, #15211 | condizione ridondante × 16; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14539 `K <- (Ba<=0, Mg<=0.1, Na<=1.1, Si<=0.8, Type<=0) [RHS<=0.6]` | #14347, #14509, #14515, #14558, #14714, #14715, #15087, #15134, #15135, #15136, #15182, #15190, #15210 | sbilanciata × 8; condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #15103 `K <- (Al<=0.3, Ca<=0, Mg<=0.2) [RHS<=0.6]` | #14348, #14557, #14559, #15048, #15054, #15055, #15254, #15258 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #14531 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #14349, #14351, #14368, #14652, #14656, #14685, #14710, #14844, #14854, #14867, #14870, #15174 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14677 `K <- (Ca<=2, ID<=15, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14350, #14365, #14366, #14370, #14644, #14838, #14840 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #14352 `K <- (Al<=0.2, ID<=8, Mg<=1.3, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #14357, #14480, #14643, #14646, #15123, #15125 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14380 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14353, #14356, #14358, #14363, #14369, #14402, #14412, #14414, #14481, #14482, #14599, #14640, #14641, #14645, #14647, #14653, #14670, #14673, #14679, #14687, #14689, #14827, #14828, #14843, #14996, #14998, #15001, #15014, #15121, #15171, #15172, #15173 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14355 `K <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14655, #15124 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14875 `K <- (Al<=0.5, ID<=15, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #14359, #14361, #14382, #14447, #14650, #14651, #14667, #14684, #14826, #14836, #14868, #14869, #14881, #14888, #15003, #15081, #15175, #15180, #15206, #15248, #15287, #15363, #15364, #15367 | condizione ridondante × 13; sbilanciata × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14383 `K <- (Ba<=0, ID<=15, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #14362, #14657, #14724, #14831, #15000, #15250 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14669 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #14364, #14483, #14639, #14642, #14654, #14681, #14770, #14824, #14997, #15020, #15120, #15170, #15292 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14372 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.5) [RHS<=0.6]` | #14418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15041 `K <- (Ca<=1, Mg<=1.5, Na<=0) [RHS<=0.6]` | #14375, #14459, #14462, #14466, #14623, #14691, #14894, #14931, #15035, #15159, #15164, #15199, #15200, #15331 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14897 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #14376, #14945, #15261 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #15043 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #14377, #14465, #14898 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14378 `K <- (Al<=0.2, Ba<=0, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #14702, #15065, #15163 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15381 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #14379, #14385, #14389, #14392, #14463, #14521, #14858, #15030, #15108, #15224 | condizione ridondante × 10 |
| RHS=K, soglia 0.6 | #15129 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #14384, #14403, #14425, #14448, #14464, #14478, #14523, #14581, #14594, #15107, #15177, #15244, #15272 | condizione ridondante × 13 |
| RHS=K, soglia 0.6 | #14878 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14386, #14842, #14883, #14889, #15366, #15371, #15374 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14586 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #14390, #14393, #14394, #14396, #14404, #14406, #14407, #14408, #14409, #14410, #14411, #14413, #14588, #14596, #14598, #14757, #14759, #14760, #14816, #14817, #14819, #14847, #14991, #14992, #14994, #15009, #15010, #15012, #15021, #15022, #15029, #15044, #15046, #15047, #15225, #15278, #15295 | condizione ridondante × 35; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #14391 `K <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14768, #14839, #14841, #15007 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14395 `K <- (Al<=0.8, Ba<=0, ID<=15, Mg<=0.1, Si<=1) [RHS<=0.6]` | #14405, #14416, #14579, #14597, #14600, #14758, #14767, #14769, #14818, #14848, #14993, #15045 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.6 | #14585 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #14397, #14398, #14399, #14400, #14401, #14437, #14582, #14587, #14589, #14638, #14666, #14761, #14762, #14763, #14764, #14765, #14814, #14822, #14823, #14825, #14851, #14918, #14995, #15011, #15013, #15015, #15016, #15017, #15018, #15019, #15023, #15028, #15116, #15117, #15119, #15169, #15178, #15227, #15228, #15246, #15247, #15249, #15267, #15275, #15291, #15293, #15294 | condizione ridondante × 37; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.6 | #14477 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #14415, #14771, #14846, #14877 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14420 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #14721, #14722, #14723, #14942, #15036, #15057, #15091, #15260 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #15127 `K <- (Al<=0.4, Ca<=0, ID<=5) [RHS<=0.6]` | #14423, #14424, #14428, #14431, #14432, #14435, #14524, #14525, #14526, #14580, #14668, #14756, #14799, #14859, #14863, #14919, #14920, #15049, #15112, #15114, #15132, #15205, #15230, #15231, #15242, #15243, #15251, #15270, #15271, #15273, #15277, #15379 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14740 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #14426, #14427, #14429, #14446, #14468, #14469, #14472, #14522, #14591, #14675, #14766, #14812, #14820, #14821, #14835, #15008, #15024, #15105, #15106, #15109, #15126, #15167, #15229, #15232, #15245, #15365 | condizione ridondante × 26 |
| RHS=K, soglia 0.6 | #14739 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #14430, #14436, #14467, #14574, #14590, #14671, #14682, #14850, #14872, #15280 | condizione ridondante × 10 |
| RHS=K, soglia 0.6 | #14433 `K <- (Ca<=1, ID<=6, Mg<=1.5, Na<=0.1) [RHS<=0.6]` | #14473, #14593, #14676, #14680, #14688, #14837, #14874, #14885, #15025, #15176, #15368, #15377 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14434 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #15006, #15027, #15110 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14541 `K <- (Ba<=0, Mg<=0.4, Na<=1.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #14441, #14513, #14514, #15084, #15221 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14622 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #14453, #14457, #14659, #14660, #14697, #15311 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #14629 `K <- (Al<=0.2, Ca<=1, Na<=0.2, Si<=1) [RHS<=0.6]` | #14456, #14696 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14474 `K <- (Al<=0.2, Ba<=0, ID<=15, Na<=0.1) [RHS<=0.6]` | #14873 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14476 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #14577, #14608, #14649, #14864, #14879 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14911 `K <- (Ca<=0, Mg<=0.2, Si<=1.5) [RHS<=0.6]` | #14489, #14490, #14519, #15058 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #14891 `K <- (Ba<=0, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #14495, #14508, #14928, #15094, #15296 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14895 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=0.6]` | #14497, #14936, #14938, #14953, #15037 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15100 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #14500, #14626, #14729, #14787, #14970, #15155, #15202, #15320, #15340 | condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #14925 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #14502, #14549, #14748, #14751, #14752, #14753, #15085, #15195, #15196, #15197, #15220, #15321 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14503 `K <- (Ca<=2, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #14906, #15338 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14903 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #14506, #14962, #14964, #14975, #15312, #15314 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14972 `K <- (Al<=0.5, Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.3) [RHS<=0.6]` | #14511, #14605, #14735, #14737, #14738, #14743, #14755, #14934, #14939, #14971, #14974, #15040, #15088, #15184, #15185, #15187, #15301, #15325, #15326 | sbilanciata × 10; condizione ridondante × 9 |
| RHS=K, soglia 0.6 | #14606 `K <- (Al<=0.5, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #14512, #14516, #14604, #14929, #14933, #14935, #14937, #14940, #15090, #15300, #15302, #15303, #15304 | sbilanciata × 13 |
| RHS=K, soglia 0.6 | #14789 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #14535, #14564, #14744, #14750, #14785, #15061, #15062, #15071, #15072, #15074, #15075, #15203 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #15060 `K <- (Ca<=1, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #14542, #14658, #15282 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14788 `K <- (Ba<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #14545, #14754, #14786, #14890, #14963, #14966, #14967, #15158, #15198, #15216, #15219, #15315, #15318, #15319 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14546 `K <- (Ba<=0, Mg<=1.3, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #14570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14632 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #14548, #14968, #15204, #15316, #15322 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15152 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #14551, #14663, #15217 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14728 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #14552, #14794 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14733 `K <- (Al<=0.7, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #14553, #14571, #14792, #15073 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15157 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #14556, #14700, #14745, #14746, #14747, #14749, #14778, #14779, #14780, #14781, #14783, #14959, #15192, #15194, #15214, #15215, #15218, #15222 | condizione ridondante × 18 |
| RHS=K, soglia 0.6 | #14899 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #14569, #14954, #14960 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #14575 `K <- (Al<=0.8, ID<=3, Mg<=1.5, Na<=0.2) [RHS<=0.6]` | #15372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14584 `K <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4) [RHS<=0.6]` | #15031, #15276 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14989 `K <- (Al<=0.1, Ca<=0, Na<=0.2) [RHS<=0.6]` | #14619, #14977, #14982, #15138 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14630 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #14730, #15349 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14634 `K <- (Al<=0.2, Ca<=2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #14784, #15324 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14683 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #14880, #15375 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14699 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #14958 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15259 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=1.2) [RHS<=0.6]` | #14720, #14811, #14941, #14949, #15089 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #14804 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #14927, #15297 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #14805 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #14923, #14930, #15298 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14810 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #15305, #15306 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14829 `K <- (Ba<=1, ID<=12, Mg<=0.2, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #15004, #15005 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14876 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #15370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #14904 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #14965, #15317 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14908 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #14969, #15313 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #14909 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #15352, #15356 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #14952 `K <- (Al<=1, Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.5) [RHS<=0.6]` | #14973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15042 `K <- (Ca<=0, Mg<=1.3, Na<=0.3) [RHS<=0.6]` | #15328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #15130 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #15268, #15274 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #15162 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #15166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15387 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #15397, #15414, #15415, #15441, #15442, #15453, #15488, #15489, #15497, #15499, #15520, #15532, #15537, #15538, #15539, #15619, #15621, #15622, #15630, #15647, #15648, #15649, #15663 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #15389 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #15390, #15479, #15506, #15569, #15650 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15391 `K <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0.5]` | #15392, #15435, #15503, #15526, #15530, #15595, #15658 | condizione ridondante × 7 |
| RHS=K, soglia 0.5 | #15455 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.3) [RHS<=0.5]` | #15393, #15491, #15510, #15638, #15657 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #15457 `K <- (Al<=0.4, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.5]` | #15394, #15429, #15522, #15531, #15545, #15547, #15599, #15615, #15618, #15624, #15625, #15629, #15653, #15654 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.5 | #15396 `K <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #15428, #15434, #15591, #15612 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #15454 `K <- (Al<=0.2, Ba<=0, ID<=8, Na<=0.1) [RHS<=0.5]` | #15528, #15600, #15637, #15656 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #15463 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #15603, #15635 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #15670 `K <- (Al<=0.1, ID<=1, Na<=0.3) [RHS<=0.4]` | #15682, #15721, #15735, #15772, #15797, #15803, #15872, #15873, #15875, #15876, #15879 | condizione ridondante × 11 |
| RHS=K, soglia 0.3 | #15893 `K <- (Al<=0.1, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.3]` | #15895, #15927, #15929, #16025 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #15983 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #15900, #15917, #15918, #15958, #16007, #16009, #16016, #16020, #16031, #16032 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #16265 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.2]` | #16277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 11 | #16483 `Ca <- (Ba<=15) [RHS<=11]` | #16479, #16480, #16481, #16482, #16484 | sbilanciata × 5 |
| RHS=Ca, soglia 10 | #16486 `Ca <- (Al<=0.7) [RHS<=10]` | #16485, #16489 | sbilanciata × 2 |
| RHS=Ca, soglia 10 | #16487 `Ca <- (Si<=1.5) [RHS<=10]` | #16488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #16491 `Ca <- (Al<=0.6) [RHS<=9]` | #16496, #16497, #16498, #16501 | condizione ridondante × 4 |
| RHS=Ca, soglia 9 | #16492 `Ca <- (Na<=1.3) [RHS<=9]` | #16502, #16504 | condizione ridondante × 2 |
| RHS=Ca, soglia 9 | #16500 `Ca <- (Type<=2) [RHS<=9]` | #16493, #16494, #16503, #16505, #16507 | condizione ridondante × 5 |
| RHS=Ca, soglia 8 | #16508 `Ca <- (Al<=0.4) [RHS<=8]` | #16521, #16527, #16537 | condizione ridondante × 3 |
| RHS=Ca, soglia 8 | #16528 `Ca <- (Al<=0.9, Si<=1.5) [RHS<=8]` | #16510, #16513, #16515, #16525, #16532, #16536 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 8 | #16534 `Ca <- (K<=1.5, Si<=0.7) [RHS<=8]` | #16511 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #16535 `Ca <- (K<=1.3, Si<=1) [RHS<=8]` | #16512 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #16533 `Ca <- (Al<=0.7, Na<=1.5) [RHS<=8]` | #16514, #16516, #16531 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #16517 `Ca <- (K<=0, Mg<=1.5) [RHS<=8]` | #16522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #16526 `Ca <- (Si<=1.5, Type<=2) [RHS<=8]` | #16519, #16520, #16524, #16530 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16539 `Ca <- (Al<=0.4, ID<=15, Na<=0.7) [RHS<=7]` | #16558 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16582 `Ca <- (Na<=0.5, Si<=1.2) [RHS<=7]` | #16541, #16610 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #16542 `Ca <- (Al<=0.8, Na<=1.5, Si<=1.5) [RHS<=7]` | #16561, #16602, #16611 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16613 `Ca <- (K<=1.2, Mg<=1.5, Si<=1.5) [RHS<=7]` | #16544, #16548, #16554, #16584, #16586, #16600, #16601, #16608, #16614 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 7 | #16592 `Ca <- (Al<=0.2, Mg<=1.5) [RHS<=7]` | #16545 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16546 `Ca <- (Mg<=1.5, Na<=0.6) [RHS<=7]` | #16585 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16547 `Ca <- (Ba<=0, Na<=0) [RHS<=7]` | #16579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16551 `Ca <- (Ba<=0, K<=1, Si<=1.1) [RHS<=7]` | #16549, #16557 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #16550 `Ca <- (Ba<=1, K<=1.5, Si<=0.5) [RHS<=7]` | #16555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16552 `Ca <- (Ba<=0, K<=1.5, Si<=0.7) [RHS<=7]` | #16556, #16603, #16612 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16593 `Ca <- (ID<=15, K<=0.4, Na<=0.7) [RHS<=7]` | #16559, #16597 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16620 `Ca <- (Al<=0.4, ID<=15, K<=0.3) [RHS<=7]` | #16560, #16618 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #16609 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #16565, #16617, #16625 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16566 `Ca <- (Al<=0.4, Na<=0.4, Type<=0) [RHS<=7]` | #16569 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16621 `Ca <- (Al<=0.5, K<=0.2, Type<=0) [RHS<=7]` | #16571 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #16572 `Ca <- (Al<=1.5, Si<=0.7, Type<=4) [RHS<=7]` | #16578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16574 `Ca <- (Al<=1.2, Si<=1.1, Type<=4) [RHS<=7]` | #16573, #16577 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #16575 `Ca <- (ID<=13, K<=0.3) [RHS<=7]` | #16576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16596 `Ca <- (ID<=8, K<=0.4, Na<=1) [RHS<=7]` | #16598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #16626 `Ca <- (K<=0.1, Si<=1.5) [RHS<=7]` | #16606, #16607 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16630 `Ca <- (Al<=0.1, Na<=1.5, Si<=1.5) [RHS<=6]` | #16756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16696 `Ca <- (Na<=0.1, Si<=1.2) [RHS<=6]` | #16631 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16632 `Ca <- (Al<=0.7, Na<=1.5, Si<=0.5) [RHS<=6]` | #16633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16635 `Ca <- (Mg<=1.5, Na<=0.3) [RHS<=6]` | #16715, #16771 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16636 `Ca <- (Al<=1.1, K<=0, Si<=1.1) [RHS<=6]` | #16669, #16760, #16765 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16792 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #16637 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16639 `Ca <- (Al<=0.2, K<=0.5, Si<=1.1) [RHS<=6]` | #16671, #16766 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16640 `Ca <- (Al<=0.7, K<=0.1, Si<=1.1) [RHS<=6]` | #16757 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16642 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #16641, #16647 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16643 `Ca <- (Al<=1.1, K<=0.3, Si<=0) [RHS<=6]` | #16670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16644 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #16645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16695 `Ca <- (K<=1.1, Mg<=1.5, Na<=1.5) [RHS<=6]` | #16651, #16653, #16654, #16657, #16661, #16663, #16722, #16738, #16741, #16764, #16780, #16782, #16788 | condizione ridondante × 13 |
| RHS=Ca, soglia 6 | #16652 `Ca <- (Al<=1.5, Ba<=1, Mg<=1.5, Si<=0.3) [RHS<=6]` | #16779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16655 `Ca <- (Al<=0.5, Ba<=0, Na<=0) [RHS<=6]` | #16758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16772 `Ca <- (K<=0.5, Na<=0.8, Si<=1.5) [RHS<=6]` | #16656, #16659, #16723, #16739 | condizione ridondante × 4 |
| RHS=Ca, soglia 6 | #16773 `Ca <- (K<=1.2, Na<=1, Si<=0.8) [RHS<=6]` | #16658, #16664, #16675, #16735, #16740, #16777 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16719 `Ca <- (Al<=0.9, Mg<=1.5, Si<=0.6) [RHS<=6]` | #16660, #16665, #16666, #16736, #16742, #16763, #16774 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #16770 `Ca <- (K<=1.3, Na<=0.5, Si<=1) [RHS<=6]` | #16662, #16737 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16775 `Ca <- (K<=0.2, Na<=1.5, Si<=1.5) [RHS<=6]` | #16667, #16789 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16717 `Ca <- (ID<=15, Mg<=1.5) [RHS<=6]` | #16672, #16709, #16784 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16673 `Ca <- (K<=0.5, Na<=1.5, Si<=1.5, Type<=0) [RHS<=6]` | #16748, #16794, #16796 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16813 `Ca <- (Na<=0.6, Si<=0.5, Type<=4) [RHS<=6]` | #16674, #16754 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16731 `Ca <- (ID<=15, K<=1, Na<=1, Si<=1.5) [RHS<=6]` | #16677, #16693, #16729 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16678 `Ca <- (Ba<=1, Mg<=1.5, Si<=0.2) [RHS<=6]` | #16716, #16720 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16681 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #16679 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16700 `Ca <- (Al<=0.3, ID<=14, Si<=1.5) [RHS<=6]` | #16682, #16725, #16783 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #16684 `Ca <- (Al<=0.2, Si<=1.1, Type<=1) [RHS<=6]` | #16793 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16687 `Ca <- (K<=0, Si<=1.5, Type<=0) [RHS<=6]` | #16797 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16689 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #16790 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16692 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #16698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16761 `Ca <- (Mg<=1.5, Na<=0.6, Si<=1.2) [RHS<=6]` | #16694, #16714, #16776 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #16697 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #16713 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16703 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #16704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16802 `Ca <- (Al<=1, ID<=11, Na<=1.5, Si<=1.5) [RHS<=6]` | #16708 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16730 `Ca <- (ID<=15, K<=1.3, Na<=1, Si<=0.9) [RHS<=6]` | #16710 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16712 `Ca <- (Al<=1, ID<=15, K<=1, Na<=1.5, Si<=1.5) [RHS<=6]` | #16711, #16786 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #16727 `Ca <- (Mg<=1.5, Type<=2) [RHS<=6]` | #16721, #16726, #16732, #16734, #16744, #16762 | condizione ridondante × 6 |
| RHS=Ca, soglia 6 | #16804 `Ca <- (ID<=11, Na<=1, Si<=1.5) [RHS<=6]` | #16728 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #16811 `Ca <- (Na<=0.6, Si<=1, Type<=1) [RHS<=6]` | #16746, #16747 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16751 `Ca <- (Al<=1, Na<=1.4, Si<=0.6, Type<=1) [RHS<=6]` | #16752 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16809 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #16753, #16781 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #16767 `Ca <- (Al<=0.7, Ba<=1, K<=0.3, Si<=1.1) [RHS<=6]` | #16768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16799 `Ca <- (Al<=0.4, K<=0.4, Si<=1.1, Type<=4) [RHS<=6]` | #16800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #16807 `Ca <- (ID<=15, Na<=1, Si<=0.5) [RHS<=6]` | #16803 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16814 `Ca <- (Al<=1.5, ID<=4, Na<=0.4) [RHS<=5]` | #17113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16817 `Ca <- (Al<=0.4, ID<=4, Na<=1.5) [RHS<=5]` | #17115 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16818 `Ca <- (Al<=1.5, ID<=1, Na<=0.7) [RHS<=5]` | #17116, #17192 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #16820 `Ca <- (Al<=0.5, ID<=9, Na<=0.2) [RHS<=5]` | #17119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16821 `Ca <- (Al<=0.1, ID<=15, Na<=0.6) [RHS<=5]` | #16990 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16824 `Ca <- (Al<=0.5, Na<=0.3, Si<=0.5) [RHS<=5]` | #17044 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16825 `Ca <- (Al<=0.4, Na<=0, Si<=1.5) [RHS<=5]` | #17045, #17147 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #16826 `Ca <- (Al<=0.8, Na<=0.8, Si<=0) [RHS<=5]` | #16847, #17003, #17006, #17020, #17081 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17061 `Ca <- (Al<=0, K<=0.1) [RHS<=5]` | #16828, #17110, #17148 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17058 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #16829, #16830, #16831, #16832, #16853, #16932, #17019, #17041, #17076, #17079, #17137 | condizione ridondante × 11 |
| RHS=Ca, soglia 5 | #16901 `Ca <- (Al<=1, Mg<=1.2, Type<=1) [RHS<=5]` | #16836, #16837, #16838, #16842, #16904, #16905, #16910, #17056, #17075, #17092, #17094, #17096, #17097, #17098, #17143, #17160, #17168, #17196, #17197, #17198, #17199 | condizione ridondante × 19; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16839 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.5, Type<=4) [RHS<=5]` | #17200 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16840 `Ca <- (Mg<=0, Na<=0.3) [RHS<=5]` | #17067, #17108, #17158 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16843 `Ca <- (Mg<=1.2, Si<=0.5, Type<=2) [RHS<=5]` | #17164, #17166 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16846 `Ca <- (Ba<=0, K<=0.3, Si<=0) [RHS<=5]` | #16933, #17004, #17007 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #16848 `Ca <- (Al<=0.4, Ba<=0, ID<=15, Na<=0.9, Si<=1.5) [RHS<=5]` | #16873, #16973 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17178 `Ca <- (Ba<=0, ID<=12, Na<=0.4, Si<=0.8) [RHS<=5]` | #16849, #16850 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17128 `Ca <- (ID<=12, K<=0.5, Na<=0.4, Si<=1.2) [RHS<=5]` | #16851, #16976, #17132 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16981 `Ca <- (Al<=0.8, ID<=11, Na<=0.4, Si<=1.5) [RHS<=5]` | #16852, #16877, #16977 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17190 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #16856, #16874, #16875, #16974, #16975, #17131 | condizione ridondante × 6 |
| RHS=Ca, soglia 5 | #17189 `Ca <- (ID<=13, Na<=0.2, Si<=1.2) [RHS<=5]` | #16857, #16985, #17193 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16965 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #16859, #16860, #16862 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16886 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.5) [RHS<=5]` | #16869, #16870, #16924, #16925, #17106, #17109, #17155, #17177 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17068 `Ca <- (K<=0.7, Mg<=1.5, Na<=1.5) [RHS<=5]` | #16871, #16872, #16883, #16884, #16926, #16954, #16955, #17013, #17014, #17015, #17016, #17017, #17105, #17107, #17175, #17176 | condizione ridondante × 16 |
| RHS=Ca, soglia 5 | #17089 `Ca <- (Al<=0.6, ID<=15, Si<=0.2) [RHS<=5]` | #16876, #16982 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17129 `Ca <- (ID<=15, K<=0.4, Na<=0.7, Si<=1.5) [RHS<=5]` | #16878 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17111 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.5) [RHS<=5]` | #16879, #16880, #16881, #16882 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #17049 `Ca <- (K<=0.3, Na<=1.5, Si<=0.5, Type<=0) [RHS<=5]` | #16890, #16892, #16967, #16970, #16971, #17052 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17048 `Ca <- (K<=0.4, Na<=1.5, Si<=0.3, Type<=0) [RHS<=5]` | #16891 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16894 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #17047 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16928 `Ca <- (Al<=1, ID<=15, Mg<=1.5) [RHS<=5]` | #16895, #17009, #17170 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17084 `Ca <- (Al<=0.3, ID<=15, Si<=0.5) [RHS<=5]` | #16896, #17171, #17173 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #16899 `Ca <- (Mg<=1.5, Na<=0.1, Type<=4) [RHS<=5]` | #16994 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17121 `Ca <- (K<=1, Mg<=1.2, Type<=0) [RHS<=5]` | #16900, #16902, #17122, #17123 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16909 `Ca <- (K<=1.5, Mg<=1.2, Si<=0.5, Type<=4) [RHS<=5]` | #16906, #17161, #17162 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16908 `Ca <- (K<=1, Mg<=1.2, Si<=1.5, Type<=4) [RHS<=5]` | #16907, #16911, #16999, #17000, #17001, #17002, #17146 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #16916 `Ca <- (Al<=0.3, Na<=1.5, Si<=1.5, Type<=0) [RHS<=5]` | #16972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16992 `Ca <- (Na<=0.8, Si<=0.1, Type<=4) [RHS<=5]` | #16917 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16993 `Ca <- (Na<=0.6, Si<=0.2, Type<=1) [RHS<=5]` | #16921, #16923 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17099 `Ca <- (ID<=10, K<=1, Mg<=1.5) [RHS<=5]` | #16927, #16958, #17101, #17103 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17077 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #16929, #17031, #17033, #17141, #17142, #17154 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #17060 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #16930, #16946, #17074, #17078 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #16931 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #17037, #17038 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16936 `Ca <- (K<=1.2, Na<=0.4, Si<=0.4) [RHS<=5]` | #17080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16940 `Ca <- (K<=0.3, Na<=0.8, Si<=1) [RHS<=5]` | #16938, #17036 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16939 `Ca <- (K<=0.3, Na<=0.5, Si<=1.1) [RHS<=5]` | #17034 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16941 `Ca <- (K<=0.2, Na<=0.9, Si<=1.1) [RHS<=5]` | #17027, #17035, #17039, #17042 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #17073 `Ca <- (K<=0.1, Na<=0.4) [RHS<=5]` | #16944, #16945 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #16947 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.5) [RHS<=5]` | #16998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17069 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.5) [RHS<=5]` | #16948, #16956, #16957, #16991 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #16959 `Ca <- (Al<=0.6, ID<=4, K<=0.4) [RHS<=5]` | #16960 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #16961 `Ca <- (Al<=0.1, ID<=15, K<=0.3) [RHS<=5]` | #17054 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17064 `Ca <- (ID<=14, K<=0.1) [RHS<=5]` | #16962, #17055, #17117 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17066 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #16968 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #16980 `Ca <- (Al<=0.3, ID<=14, Na<=0.6, Si<=1.5) [RHS<=5]` | #16978 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17187 `Ca <- (ID<=15, Na<=1, Si<=0.2) [RHS<=5]` | #16983 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17087 `Ca <- (Al<=1, ID<=9, Si<=0.2) [RHS<=5]` | #16984, #16986, #16987 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #17125 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.3) [RHS<=5]` | #16997, #17028, #17139 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17112 `Ca <- (Al<=0.3, K<=0, Mg<=1.5) [RHS<=5]` | #17008, #17040, #17043, #17151 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #17012 `Ca <- (ID<=15, K<=0.3, Si<=1.5) [RHS<=5]` | #17100, #17172 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17018 `Ca <- (Al<=0.3, K<=1.2, Na<=1.5, Si<=0.5) [RHS<=5]` | #17136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17022 `Ca <- (Al<=0.8, K<=0.5, Na<=0.4, Si<=0.5) [RHS<=5]` | #17021, #17029, #17134 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17023 `Ca <- (Al<=0.6, K<=0.4, Na<=0.9, Si<=0.7) [RHS<=5]` | #17026, #17032, #17135 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #17024 `Ca <- (Al<=0.4, K<=1.2, Na<=0.5, Si<=0.9) [RHS<=5]` | #17133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17025 `Ca <- (Al<=0.3, K<=1.2, Na<=0.9, Si<=1.4) [RHS<=5]` | #17138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17030 `Ca <- (Al<=0.5, K<=1.2, Na<=0.9, Si<=0.3) [RHS<=5]` | #17140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17050 `Ca <- (K<=0.3, Na<=1.1, Si<=1, Type<=0) [RHS<=5]` | #17051 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17085 `Ca <- (Al<=0.8, ID<=15, Si<=0) [RHS<=5]` | #17174 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17163 `Ca <- (Mg<=1.5, Na<=0.9, Si<=1.4, Type<=2) [RHS<=5]` | #17093, #17144, #17165, #17169 | sbilanciata × 4 |
| RHS=Ca, soglia 5 | #17095 `Ca <- (K<=1.5, Mg<=1.5, Na<=0.5, Type<=4) [RHS<=5]` | #17145 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #17182 `Ca <- (ID<=15, K<=1, Mg<=1.5, Type<=0) [RHS<=5]` | #17124, #17126, #17181 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #17195 `Ca <- (ID<=14, Na<=0.2, Si<=0.7) [RHS<=5]` | #17127, #17191 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #17186 `Ca <- (ID<=8, Na<=0.4, Si<=1.4) [RHS<=5]` | #17130 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17437 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #17204, #17205, #17439 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17442 `Ca <- (Al<=0.7, Mg<=1.5, Na<=0) [RHS<=4]` | #17206, #17220 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17518 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #17208, #17370, #17533 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17209 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #17476, #17592, #17596 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17210 `Ca <- (Al<=0.7, Na<=0, Si<=0.5) [RHS<=4]` | #17365, #17535 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #17212 `Ca <- (Al<=0.7, Na<=0.1, Si<=0.2) [RHS<=4]` | #17366, #17536 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #17213 `Ca <- (Al<=0, Na<=1, Si<=0.4) [RHS<=4]` | #17314, #17374, #17597 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17214 `Ca <- (Mg<=1.5, Si<=0.5, Type<=1) [RHS<=4]` | #17617, #17619 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17215 `Ca <- (Mg<=1.5, Si<=1.4, Type<=0) [RHS<=4]` | #17331, #17599, #17612 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17216 `Ca <- (Mg<=1.2, Si<=0.1, Type<=4) [RHS<=4]` | #17332, #17614, #17618 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17217 `Ca <- (Ba<=2, Mg<=1.5, Na<=0.3, Type<=2) [RHS<=4]` | #17548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17606 `Ca <- (Al<=1.2, Mg<=1.5, Na<=0.2, Type<=4) [RHS<=4]` | #17218, #17343, #17547 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17349 `Ca <- (Al<=0.1, Na<=1.3, Si<=0.2, Type<=1) [RHS<=4]` | #17221, #17287 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17226 `Ca <- (Al<=0.6, Ba<=0, ID<=12, Na<=1.5, Si<=0.3) [RHS<=4]` | #17269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17405 `Ca <- (Al<=0.2, ID<=15, Na<=1.5, Si<=0.2) [RHS<=4]` | #17229 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17317 `Ca <- (Al<=0.1, ID<=7, Si<=1, Type<=0) [RHS<=4]` | #17230, #17259, #17394, #17395, #17520, #17626 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #17407 `Ca <- (Al<=0.1, ID<=15, Na<=1.2, Si<=1) [RHS<=4]` | #17231, #17260, #17406 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17232 `Ca <- (Al<=0.6, Ba<=0, ID<=15, Na<=1.5, Si<=0.2) [RHS<=4]` | #17233, #17234, #17235, #17236, #17263, #17264, #17266, #17267 | a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17237 `Ca <- (Al<=0.6, Ba<=0, ID<=15, Na<=0.9, Si<=0.3) [RHS<=4]` | #17270 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17517 `Ca <- (Na<=0.4, Si<=0.1) [RHS<=4]` | #17238, #17369, #17371, #17475, #17478, #17480, #17534, #17591, #17648, #17651 | condizione ridondante × 10 |
| RHS=Ca, soglia 4 | #17241 `Ca <- (Al<=0.1, Ba<=1, ID<=11, Na<=0.3) [RHS<=4]` | #17403, #17502 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #17552 `Ca <- (ID<=15, Mg<=1.5, Si<=1.4) [RHS<=4]` | #17244, #17310, #17453, #17625 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #17464 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.3, Si<=1.5) [RHS<=4]` | #17246, #17274, #17277, #17278, #17321, #17360, #17461, #17467, #17468, #17469, #17556, #17561 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Ca, soglia 4 | #17456 `Ca <- (Al<=0.9, Ba<=2, Mg<=1.2, Si<=0.7) [RHS<=4]` | #17247, #17424, #17466 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17564 `Ca <- (K<=0.8, Mg<=1.5, Na<=1.4, Si<=1.1) [RHS<=4]` | #17248, #17276, #17280, #17283, #17362, #17459, #17563, #17654 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ca, soglia 4 | #17463 `Ca <- (Al<=0.9, Ba<=1, Mg<=1.2, Si<=0.8) [RHS<=4]` | #17249, #17250 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17330 `Ca <- (K<=1.3, Mg<=1.5, Si<=1.5, Type<=1) [RHS<=4]` | #17252, #17325, #17333, #17337, #17338, #17342, #17443, #17444, #17445, #17446, #17451, #17510, #17531, #17543, #17544, #17545, #17555, #17598, #17601, #17611, #17615, #17636, #17637, #17638, #17668, #17672 | condizione ridondante × 13; sbilanciata × 13 |
| RHS=Ca, soglia 4 | #17327 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.9, Si<=0.6, Type<=4) [RHS<=4]` | #17257, #17527 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17589 `Ca <- (ID<=15, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=4]` | #17261 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17262 `Ca <- (Al<=1, ID<=14, K<=1.5, Na<=1.2, Si<=0.2) [RHS<=4]` | #17265 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17657 `Ca <- (Ba<=0, ID<=15, Na<=0.5, Si<=0.3) [RHS<=4]` | #17268 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17457 `Ca <- (Al<=1, Ba<=1, Mg<=1.2, Si<=0.5) [RHS<=4]` | #17273, #17275, #17460, #17558, #17565, #17649 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17279 `Ca <- (Ba<=2, K<=1.5, Mg<=1.5, Na<=0.4, Si<=1.5) [RHS<=4]` | #17473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17576 `Ca <- (Ba<=2, Mg<=0, Na<=0.2) [RHS<=4]` | #17281 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17426 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.6, Si<=0.6) [RHS<=4]` | #17282 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17512 `Ca <- (Ba<=0, Mg<=1.5, Si<=0.1) [RHS<=4]` | #17284, #17356, #17557, #17560, #17650 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17285 `Ca <- (Al<=1, Mg<=1.2, Si<=0) [RHS<=4]` | #17363, #17610 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17352 `Ca <- (Al<=0.1, Na<=1, Si<=0.4, Type<=1) [RHS<=4]` | #17286, #17299 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17490 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #17288, #17292, #17301, #17302, #17492 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17345 `Ca <- (Al<=0.5, Na<=1.5, Si<=0.2, Type<=0) [RHS<=4]` | #17289 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17491 `Ca <- (K<=0.3, Na<=1.3, Si<=0.5, Type<=0) [RHS<=4]` | #17290, #17303, #17304, #17487 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17291 `Ca <- (Al<=0.5, K<=0.4, Na<=1.4, Si<=0.4, Type<=0) [RHS<=4]` | #17305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17496 `Ca <- (K<=0.1, Na<=1.1, Si<=1.1, Type<=0) [RHS<=4]` | #17297 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17309 `Ca <- (ID<=15, K<=0.1, Na<=0.7, Type<=0) [RHS<=4]` | #17656 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17313 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #17315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17316 `Ca <- (Al<=0.1, ID<=11, Na<=0.3, Type<=0) [RHS<=4]` | #17396, #17627, #17629 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17320 `Ca <- (Mg<=1.2, Na<=0.1, Type<=4) [RHS<=4]` | #17602, #17620 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17335 `Ca <- (K<=0.8, Mg<=0.7, Si<=1.5, Type<=4) [RHS<=4]` | #17322, #17324, #17326, #17447, #17530, #17666, #17669, #17671 | condizione ridondante × 8 |
| RHS=Ca, soglia 4 | #17336 `Ca <- (K<=0.8, Mg<=1.5, Si<=0.5, Type<=4) [RHS<=4]` | #17323, #17328, #17448, #17621, #17667 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17538 `Ca <- (Al<=0.7, ID<=15, Si<=0) [RHS<=4]` | #17334, #17410, #17412, #17413, #17541, #17542 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #17339 `Ca <- (K<=0.8, Mg<=1.5, Si<=1.1, Type<=3) [RHS<=4]` | #17450, #17501, #17529 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17604 `Ca <- (Al<=0.5, Mg<=0.2, Na<=0.9, Type<=4) [RHS<=4]` | #17340 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17605 `Ca <- (Al<=0.4, Mg<=1.5, Na<=0.9, Type<=4) [RHS<=4]` | #17341, #17553, #17670 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17600 `Ca <- (Al<=0.3, Mg<=1.5, Na<=1.5, Type<=1) [RHS<=4]` | #17344 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17436 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #17354, #17355, #17493 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17559 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=4]` | #17357, #17458, #17652 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #17384 `Ca <- (Al<=0.4, K<=0.8, Mg<=1.5, Na<=1.1) [RHS<=4]` | #17358, #17361, #17380, #17382, #17462, #17641, #17642, #17646, #17655 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17438 `Ca <- (Al<=0, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17359 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17373 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #17372, #17483 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17522 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17375, #17379, #17385 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17523 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17376 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17525 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2) [RHS<=4]` | #17377, #17378, #17390, #17575, #17645 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #17381 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.5, Na<=1.5) [RHS<=4]` | #17643, #17647 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #17383 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #17391, #17640 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17524 `Ca <- (K<=0, Mg<=0.2, Na<=1.4) [RHS<=4]` | #17386 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17653 `Ca <- (Al<=0.7, Mg<=1.5, Na<=0.5, Si<=1.5) [RHS<=4]` | #17387, #17562 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #17389 `Ca <- (Al<=0.5, K<=1, Mg<=1.5, Na<=0.6) [RHS<=4]` | #17388, #17416, #17644 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17398 `Ca <- (Al<=0.8, ID<=14, Na<=1.4, Si<=0.2, Type<=0) [RHS<=4]` | #17399, #17400, #17401 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 4 | #17664 `Ca <- (ID<=12, Na<=0.4, Si<=0.5) [RHS<=4]` | #17411 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17414 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.9, Si<=0.2) [RHS<=4]` | #17415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17440 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.3) [RHS<=4]` | #17417, #17422, #17471 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #17420 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.4, Si<=1.2) [RHS<=4]` | #17472 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17423 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=4]` | #17465 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17428 `Ca <- (Ba<=2, Mg<=1.5, Na<=0.4, Si<=0.6) [RHS<=4]` | #17474 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17429 `Ca <- (Na<=0.7, Si<=0, Type<=4) [RHS<=4]` | #17537, #17665 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #17433 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #17489 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17449 `Ca <- (Ba<=0, K<=1.5, Mg<=1.5, Si<=0.6, Type<=3) [RHS<=4]` | #17528 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17455 `Ca <- (ID<=2, K<=0.3, Si<=1.5) [RHS<=4]` | #17631 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17484 `Ca <- (Al<=0.1, K<=0.2, Na<=0.9, Si<=0.4) [RHS<=4]` | #17485 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17498 `Ca <- (K<=0.2, Na<=0.4, Si<=1.5, Type<=0) [RHS<=4]` | #17500 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17573 `Ca <- (ID<=14, K<=0.2, Na<=0.2) [RHS<=4]` | #17509 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17579 `Ca <- (ID<=15, K<=0.3, Na<=1.1, Si<=1.4) [RHS<=4]` | #17580 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17583 `Ca <- (ID<=15, K<=1.5, Na<=1, Si<=0.2) [RHS<=4]` | #17658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17584 `Ca <- (ID<=14, K<=0.4, Na<=1.1, Si<=0.3) [RHS<=4]` | #17585 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #17663 `Ca <- (ID<=15, Na<=0.4, Si<=0.4) [RHS<=4]` | #17590 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17613 `Ca <- (Al<=0, Mg<=1.5, Si<=1.5, Type<=4) [RHS<=4]` | #17674 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #17622 `Ca <- (Mg<=1.5, Na<=0.9, Si<=0.2, Type<=4) [RHS<=4]` | #17623, #17639 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19016 `Ca <- (Al<=0.1, ID<=11, K<=0.2, Si<=1.1) [RHS<=3]` | #17681, #19069 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17965 `Ca <- (Al<=1.2, ID<=5, Mg<=1, Na<=1.1) [RHS<=3]` | #17683 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17975 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=1.3) [RHS<=3]` | #17684, #17686, #18293, #18303, #18304, #18473, #18696, #18700, #18708, #18711, #18712 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18503 `Ca <- (ID<=13, K<=1.5, Mg<=0.7, Na<=1.3) [RHS<=3]` | #17685, #17986, #17990, #17992, #18292, #18300, #18496, #18504, #18705, #18706, #18707, #18715, #18763 | condizione ridondante × 8; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #18330 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3) [RHS<=3]` | #17688, #17691, #18334, #18338, #18339 | sbilanciata × 5 |
| RHS=Ca, soglia 3 | #18451 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #17690, #17692, #17693, #17781, #17782, #18012, #18029, #18241, #18242, #18316, #18329, #18336, #19042 | condizione ridondante × 13 |
| RHS=Ca, soglia 3 | #18675 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #17694, #18269, #18353, #18415, #19086 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #18452 `Ca <- (Al<=0, Mg<=1.5, Na<=1.3) [RHS<=3]` | #17695, #18453, #19080 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17701 `Ca <- (Al<=0.5, Ba<=0, Mg<=1.5, Na<=0.2) [RHS<=3]` | #17696, #18346 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18344 `Ca <- (Al<=1.1, K<=1.1, Mg<=0.3, Na<=0.2) [RHS<=3]` | #17697, #18276, #18410, #18546, #18559 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18405 `Ca <- (Ba<=0, Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=3]` | #17699, #18555, #18831 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18816 `Ca <- (K<=1.2, Mg<=0.2, Na<=0.3, Si<=1.5) [RHS<=3]` | #17702, #17957, #18349, #18406, #18417, #18567 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17704 `Ca <- (Al<=1.1, Ba<=2, Mg<=0, Na<=0.2) [RHS<=3]` | #17928, #18076, #18355, #18407, #18524, #18525, #18526, #18528, #18529, #18530, #18531, #18532, #18533, #18536, #18539, #18540, #18544, #18548, #18817, #19066 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #18754 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #17705, #18755 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17775 `Ca <- (ID<=13, K<=0.6, Mg<=1.5, Si<=1.1) [RHS<=3]` | #17706, #17707, #17769, #17771, #17774, #18309, #18957 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17708 `Ca <- (ID<=2, Si<=0.3) [RHS<=3]` | #17791, #18479 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17710 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #18004, #18005, #18006, #18262, #18263, #18368, #18372, #18373, #18384, #18385, #18386, #18387, #18388, #18389, #18480, #18481, #18753, #18891 | condizione ridondante × 18 |
| RHS=Ca, soglia 3 | #17711 `Ca <- (ID<=13, K<=1.5, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=3]` | #18858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18863 `Ca <- (Al<=1.2, ID<=13, Mg<=0.9, Na<=1.3, Type<=0) [RHS<=3]` | #17712, #17713, #17959, #18650, #18861, #19104 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18494 `Ca <- (ID<=2, K<=1, Mg<=1, Na<=1.3) [RHS<=3]` | #17714, #18761 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17715 `Ca <- (Mg<=1.5, Si<=0.2, Type<=0) [RHS<=3]` | #18997 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17716 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #17917, #17970, #18222, #18265, #18312, #18469, #18482, #18595, #18663, #18722, #18757, #18872, #18886, #19089, #19099, #19107 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 3 | #17717 `Ca <- (Mg<=1.2, Si<=0.8, Type<=0) [RHS<=3]` | #18980 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17718 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #17793, #17794, #18173, #18676, #18692, #18974, #18983, #18989, #19114 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #17719 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #18987 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19137 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.5, Type<=2) [RHS<=3]` | #17722 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18666 `Ca <- (Al<=0.2, Ba<=0, ID<=11, Si<=0.5) [RHS<=3]` | #17726 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19095 `Ca <- (Ba<=0, ID<=10, Na<=0.4, Si<=0.5) [RHS<=3]` | #17727, #17728, #18154, #18162, #18164, #18727 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17729 `Ca <- (Al<=0.6, Ba<=0, ID<=12, Na<=0.8, Si<=0.3) [RHS<=3]` | #17732, #17839 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17730 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Na<=1.5, Si<=0.5) [RHS<=3]` | #17741 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18669 `Ca <- (Al<=0.6, Ba<=0, ID<=9, Si<=0.3) [RHS<=3]` | #17731, #17838, #19026, #19028 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #17733 `Ca <- (Al<=0.4, Ba<=0, ID<=12, Na<=1.5, Si<=0.3) [RHS<=3]` | #17840 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18670 `Ca <- (Al<=1, Ba<=0, ID<=9, Si<=0.1) [RHS<=3]` | #17734, #17737, #17743, #17744, #17745, #17746, #17849, #17851, #17852, #17853, #17854, #17855, #17856, #18728 | condizione ridondante × 14 |
| RHS=Ca, soglia 3 | #18721 `Ca <- (Al<=0.5, ID<=15, Si<=0) [RHS<=3]` | #17735, #17736, #17747, #17748, #17857, #17858, #17859, #18166, #18180, #18664, #18667, #18672, #19007, #19022, #19030, #19031 | condizione ridondante × 16 |
| RHS=Ca, soglia 3 | #18671 `Ca <- (Al<=0.4, Ba<=0, ID<=3, Si<=0.5) [RHS<=3]` | #17738 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17742 `Ca <- (Al<=1, Ba<=0, ID<=10, Na<=1.2, Si<=0.2) [RHS<=3]` | #17850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17751 `Ca <- (ID<=10, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17836, #17837, #18156, #18158, #18364, #18375, #18379, #18382, #18391, #18873 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17841 `Ca <- (Al<=0.9, ID<=7, K<=0.2, Na<=0.8, Si<=1.5) [RHS<=3]` | #17757 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17759 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Type<=0) [RHS<=3]` | #17883, #17907, #18574 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18969 `Ca <- (Al<=0, K<=0, Na<=0.9) [RHS<=3]` | #17760, #17901 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17763 `Ca <- (Al<=0.8, K<=0, Na<=0.7, Type<=0) [RHS<=3]` | #17766, #17768, #17880, #17893, #17908, #17909, #18598 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #18933 `Ca <- (Al<=0.1, Mg<=1.5, Na<=1.5, Type<=0) [RHS<=3]` | #17767, #17866, #17898, #17900, #18975 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18756 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #17772, #19004 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18759 `Ca <- (ID<=13, Mg<=0.7, Si<=1.1) [RHS<=3]` | #17773, #17994 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18758 `Ca <- (ID<=15, Mg<=0.7, Si<=1) [RHS<=3]` | #17776, #17777 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18515 `Ca <- (Al<=0.1, Ba<=1, Mg<=1, Si<=0.8) [RHS<=3]` | #17783, #17787, #18521 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18259 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #17784, #17789, #18245 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18514 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.5, Si<=1) [RHS<=3]` | #17788, #18028, #18244 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17792 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #18488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19036 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #17795, #18460 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18170 `Ca <- (K<=1.3, Mg<=1.2, Si<=0.8, Type<=1) [RHS<=3]` | #17796, #18430, #18431, #18458, #18621, #18623, #18624, #18625, #18627, #18678, #18683, #18693, #19038, #19121 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19034 `Ca <- (Ba<=2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #17797, #17806, #17807, #17811, #18171, #18441, #18682, #18893, #18919, #19039 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18151 `Ca <- (K<=1.3, Mg<=1.5, Na<=1, Si<=0.9, Type<=1) [RHS<=3]` | #17798, #18109, #18147, #18436, #18895, #18898, #19134 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18114 `Ca <- (K<=1.3, Mg<=0.4, Na<=0.9, Si<=1, Type<=3) [RHS<=3]` | #17799, #17800 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17803 `Ca <- (Ba<=2, Mg<=0.1, Na<=1.5, Si<=1.4, Type<=1) [RHS<=3]` | #17801, #17802, #17824, #18192, #18194, #18900, #18961 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17804 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.7, Si<=1, Type<=2) [RHS<=3]` | #17810, #18928 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19040 `Ca <- (Ba<=2, Mg<=0.7, Si<=0.3, Type<=2) [RHS<=3]` | #17805, #18461 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18140 `Ca <- (K<=1.2, Mg<=0.3, Na<=1, Si<=0.5, Type<=5) [RHS<=3]` | #17809, #18444, #18921, #18926 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18167 `Ca <- (K<=1.3, Mg<=1.5, Si<=0.2, Type<=1) [RHS<=3]` | #17814, #18177, #18440, #18463, #18464, #19035 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17815 `Ca <- (Ba<=1, Mg<=0.7, Na<=1.2, Si<=0.1, Type<=5) [RHS<=3]` | #17817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17816 `Ca <- (Ba<=1, Mg<=0.4, Na<=1.5, Si<=0.1, Type<=5) [RHS<=3]` | #18137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17819 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.3, Si<=1.4, Type<=3) [RHS<=3]` | #17820, #18426, #18428 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18142 `Ca <- (K<=0.6, Mg<=1.5, Na<=1, Si<=1.3, Type<=1) [RHS<=3]` | #17825, #17829, #17831, #17832, #18103, #18104, #18127, #18135, #18136, #18185, #18894, #18899, #18903, #18904, #18907, #18911, #18912 | condizione ridondante × 12; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #18779 `Ca <- (Al<=0.4, K<=1.1, Mg<=1.5, Na<=0.4, Type<=4) [RHS<=3]` | #17826, #17827, #17828 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18115 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.2, Si<=1.4, Type<=4) [RHS<=3]` | #17830, #18209, #18432, #18790 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18172 `Ca <- (K<=0.5, Mg<=0.9, Si<=1.1, Type<=1) [RHS<=3]` | #17833, #18181 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18126 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.7, Si<=0.9, Type<=4) [RHS<=3]` | #17834, #18183, #18187, #18437 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #19020 `Ca <- (Al<=0.2, ID<=11, K<=1.5, Si<=0.5) [RHS<=3]` | #17835 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17842 `Ca <- (Al<=0.9, ID<=11, K<=0.2, Na<=0.7, Si<=1.5) [RHS<=3]` | #17843, #17844, #17860 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18635 `Ca <- (Al<=0.9, ID<=14, K<=0.1, Na<=0.8) [RHS<=3]` | #17845 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18396 `Ca <- (Al<=0.1, ID<=12, Na<=1.2, Si<=0.7) [RHS<=3]` | #17847 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18892 `Ca <- (ID<=11, K<=0.4, Na<=0.7, Si<=0.5) [RHS<=3]` | #17848, #18165 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18420 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #17861, #17871, #18219, #18359, #18608 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17862 `Ca <- (Al<=0.2, K<=1.5, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #18661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17863 `Ca <- (Al<=0.3, K<=1.3, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #18654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18221 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #17864 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18232 `Ca <- (Al<=0.1, Na<=1.3, Si<=0.6, Type<=0) [RHS<=3]` | #17865, #17896 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18233 `Ca <- (Al<=0.2, Na<=1.3, Si<=0.5, Type<=0) [RHS<=3]` | #17868 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18423 `Ca <- (Na<=0.4, Si<=0.2, Type<=0) [RHS<=3]` | #17869, #17870, #18607 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18237 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17872 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18361 `Ca <- (Al<=0.3, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #17873 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18606 `Ca <- (K<=0.1, Na<=1.1, Si<=0.6, Type<=0) [RHS<=3]` | #17874, #17911 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18227 `Ca <- (Al<=0.2, Na<=1.5, Si<=0.4, Type<=0) [RHS<=3]` | #17875, #18363 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18604 `Ca <- (K<=0.2, Na<=0.3, Si<=1, Type<=0) [RHS<=3]` | #17877 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18991 `Ca <- (Mg<=1.5, Na<=1.2, Si<=0.9, Type<=0) [RHS<=3]` | #17878, #18990 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18605 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #17879, #17888, #18611 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18601 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #17885, #18655 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18600 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #17887 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18599 `Ca <- (K<=0.1, Na<=0.4, Si<=0.1, Type<=3) [RHS<=3]` | #17889 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18223 `Ca <- (Al<=0.5, Na<=1.5, Si<=0.1, Type<=0) [RHS<=3]` | #17890, #17910 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18230 `Ca <- (Al<=0.6, Na<=0.9, Si<=0.1, Type<=0) [RHS<=3]` | #17891, #18609, #18610, #18615 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18360 `Ca <- (Al<=0.2, K<=0, Si<=0.9, Type<=0) [RHS<=3]` | #17895 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17897 `Ca <- (Al<=0.6, K<=0.2, Na<=0.8, Si<=1.5, Type<=0) [RHS<=3]` | #18107 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18614 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #17902, #17904, #17906 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18619 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #17903, #18236 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18616 `Ca <- (K<=0.5, Na<=0.4, Si<=0.4, Type<=0) [RHS<=3]` | #17905 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17912 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #19084 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17913 `Ca <- (Al<=0.4, Mg<=1.2, Si<=0) [RHS<=3]` | #18138, #18252, #18255, #18835, #18985, #19074 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #17915 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #18251, #19085, #19092 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #17919 `Ca <- (Ba<=1, K<=0.8, Mg<=1.5, Na<=1.2, Si<=1.1) [RHS<=3]` | #18022, #18084, #18086, #18096, #18098, #18543 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18842 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.1, Si<=1.2) [RHS<=3]` | #17920, #17921, #18016, #18017, #18020, #18025, #18050, #18051, #18065, #18809, #18841 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18822 `Ca <- (K<=0, Mg<=1.5, Na<=1.4, Si<=1.5) [RHS<=3]` | #17922, #18038, #18323 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18803 `Ca <- (K<=0.8, Mg<=1, Na<=1.1, Si<=1) [RHS<=3]` | #17923, #17930, #17938, #18018, #18019, #18040, #18044, #18048, #18064, #18071, #18085, #18527, #18551, #18552, #18554, #18804, #18805 | condizione ridondante × 15; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18541 `Ca <- (Al<=0.8, Ba<=0, Mg<=1.3, Na<=1.5, Si<=1.5) [RHS<=3]` | #17924, #17945, #17946, #17947, #17956, #18083, #18087, #18091, #18092, #18093, #18095 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=Ca, soglia 3 | #18247 `Ca <- (Al<=0.7, K<=0.8, Mg<=1.5, Si<=0.3) [RHS<=3]` | #17926, #18517, #18814 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18815 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.5, Si<=0.5) [RHS<=3]` | #17927, #18057, #18059, #18826 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18819 `Ca <- (K<=1.1, Mg<=0.3, Na<=0.9, Si<=1) [RHS<=3]` | #17929 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18825 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.2, Si<=0.5) [RHS<=3]` | #17931, #18100 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18824 `Ca <- (K<=1.2, Mg<=1, Na<=0.2, Si<=0.8) [RHS<=3]` | #17932, #17942, #17943, #18547, #18560 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17934 `Ca <- (Ba<=2, K<=1.4, Mg<=1.5, Na<=0.2, Si<=0.4) [RHS<=3]` | #18442 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17935 `Ca <- (Ba<=1, K<=0.9, Mg<=0.4, Na<=1.1, Si<=1.3) [RHS<=3]` | #17936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18810 `Ca <- (K<=0.6, Mg<=1.5, Na<=0.7, Si<=1.3) [RHS<=3]` | #17937, #18021, #18053, #18054, #18055, #18063, #18094, #18840 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18811 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.4, Si<=0.7) [RHS<=3]` | #17939, #18026, #18032, #18045, #18049, #18089, #18090, #18097, #18101 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #18812 `Ca <- (K<=0.9, Mg<=1.5, Na<=0.7, Si<=0.9) [RHS<=3]` | #17940, #18030, #18409, #18828 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18829 `Ca <- (K<=1, Mg<=1.5, Na<=0.7, Si<=0.6) [RHS<=3]` | #17941, #18046, #18074, #18553 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18823 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.5, Si<=0.5) [RHS<=3]` | #17944, #18047 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17948 `Ca <- (Ba<=1, K<=1.1, Mg<=1.5, Na<=1.2, Si<=0.4) [RHS<=3]` | #18060 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18838 `Ca <- (K<=1.1, Mg<=0.4, Na<=1, Si<=0.4) [RHS<=3]` | #17949 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18830 `Ca <- (K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=3]` | #17950, #18248, #18404, #18519 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18837 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #17951, #18058 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #17952 `Ca <- (Ba<=0, K<=1.5, Mg<=0.1, Na<=1.4, Si<=1.5) [RHS<=3]` | #18549, #18557, #18566 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #18843 `Ca <- (K<=1.2, Mg<=0, Na<=1, Si<=0.5) [RHS<=3]` | #17953, #18068, #18111, #18542, #18801, #18918 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18844 `Ca <- (K<=1.2, Mg<=0.2, Na<=1, Si<=0.4) [RHS<=3]` | #17954, #18414 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18674 `Ca <- (K<=1.2, Mg<=1.5, Na<=0) [RHS<=3]` | #17955, #18271, #18272, #18337, #18950, #19053, #19054 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #17960 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #18419, #18597 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17963 `Ca <- (Al<=1.4, ID<=1, Mg<=1.5, Na<=1.5) [RHS<=3]` | #18490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17964 `Ca <- (Al<=1.2, ID<=5, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18467, #18498 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17966 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=1.5) [RHS<=3]` | #17985, #19002, #19005 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17968 `Ca <- (Al<=0.3, ID<=15, Mg<=0.7, Na<=1.5) [RHS<=3]` | #18583, #18697, #18698, #18714, #18869 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #17969 `Ca <- (Al<=1.2, ID<=6, Mg<=1.5, Na<=0.3) [RHS<=3]` | #18468 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #17971 `Ca <- (Al<=1.2, ID<=7, Mg<=1, Na<=0.3) [RHS<=3]` | #17973, #18294, #18305, #18470, #18471, #18584 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17972 `Ca <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.2) [RHS<=3]` | #17976, #17982, #18288, #18289, #18500, #18710 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18501 `Ca <- (ID<=8, K<=1.5, Mg<=0.9, Na<=1.2) [RHS<=3]` | #17974, #18291, #18703 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17979 `Ca <- (Al<=1.2, ID<=9, Mg<=0.7, Na<=1.3) [RHS<=3]` | #17983, #18586, #18587, #18709 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #17981 `Ca <- (Al<=0.8, ID<=15, Mg<=0.3, Na<=1.3) [RHS<=3]` | #17980, #17984, #18506, #18511, #18713 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #17987 `Ca <- (Al<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=3]` | #18290, #18295, #18296, #18491, #18502, #18589, #18701, #18702, #18704 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #17989 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Na<=0.7) [RHS<=3]` | #17988, #18509, #18510, #18590, #18717 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19111 `Ca <- (ID<=15, Mg<=1, Si<=1.1, Type<=0) [RHS<=3]` | #17995, #19032 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18010 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #18734, #18940 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #19094 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=1.5) [RHS<=3]` | #18011, #18033, #18088, #18318, #19047 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18013 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.5, Na<=1.4, Si<=0.9) [RHS<=3]` | #18014 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19075 `Ca <- (Al<=0.2, Mg<=0.9, Na<=1.2, Si<=0.1) [RHS<=3]` | #18015, #18056 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18325 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #18023, #19046, #19064 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18322 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.3, Na<=1.5) [RHS<=3]` | #18024, #18328 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18035 `Ca <- (Al<=0.4, K<=1.1, Mg<=1.5, Na<=0.9, Si<=0.9) [RHS<=3]` | #18027, #18041 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18813 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #18031, #18052 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18034 `Ca <- (Al<=0.4, K<=1.3, Mg<=1, Na<=0.9, Si<=0.6) [RHS<=3]` | #18042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18821 `Ca <- (K<=0.2, Mg<=0.4, Na<=1.1, Si<=1.3) [RHS<=3]` | #18036, #18037, #18066, #18072 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18827 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.4, Si<=1) [RHS<=3]` | #18039, #18043, #18314, #18335, #18802, #19041 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #18832 `Ca <- (K<=1.1, Mg<=1.5, Na<=0.3, Si<=1.4) [RHS<=3]` | #18061, #18411, #18556, #18820 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18839 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.3) [RHS<=3]` | #18062, #18412 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18067 `Ca <- (Al<=0.5, K<=1.3, Mg<=1.5, Na<=0.4, Si<=0.5) [RHS<=3]` | #18563 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18069 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.3, Na<=1, Si<=0.4) [RHS<=3]` | #18564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18070 `Ca <- (Al<=0.5, K<=1.2, Mg<=1, Na<=0.3, Si<=0.8) [RHS<=3]` | #18099, #18565 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18320 `Ca <- (Al<=0.2, K<=1.5, Mg<=1, Na<=0.6) [RHS<=3]` | #18075 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18077 `Ca <- (Al<=0.8, Mg<=1, Na<=1.5, Si<=1.5, Type<=0) [RHS<=3]` | #18184 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18078 `Ca <- (Al<=0.1, Mg<=1.5, Na<=1.5, Si<=1.1, Type<=1) [RHS<=3]` | #19123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18079 `Ca <- (Al<=1.1, Mg<=0.7, Na<=0.1, Si<=1.4, Type<=4) [RHS<=3]` | #18120, #18121 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19000 `Ca <- (Mg<=1.5, Na<=0.3, Si<=1.4, Type<=0) [RHS<=3]` | #18080 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18995 `Ca <- (Mg<=0.4, Na<=0.3, Si<=1.5, Type<=0) [RHS<=3]` | #18081 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18941 `Ca <- (Al<=1.2, Mg<=0.1, Na<=1.3, Type<=0) [RHS<=3]` | #18082, #18145, #18186, #18786, #18999 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18751 `Ca <- (K<=0.2, Mg<=1.5, Na<=1, Type<=2) [RHS<=3]` | #18105, #18106, #18133, #18152, #18769, #18788 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #19037 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.7, Type<=2) [RHS<=3]` | #18108, #18457, #18684, #18910 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18110 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.3, Si<=1.4, Type<=4) [RHS<=3]` | #18427, #18773 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18112 `Ca <- (K<=1.3, Mg<=0.4, Na<=0.9, Si<=0.6, Type<=4) [RHS<=3]` | #18433 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18113 `Ca <- (K<=1.1, Mg<=0.4, Na<=0.9, Si<=1, Type<=4) [RHS<=3]` | #18130 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18117 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.7, Si<=0.4, Type<=4) [RHS<=3]` | #18434 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18118 `Ca <- (K<=1.2, Mg<=1.5, Na<=0.7, Si<=0.6, Type<=4) [RHS<=3]` | #18182, #18435, #18917 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18220 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #18119 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18992 `Ca <- (Mg<=0.7, Na<=0.1, Si<=1.4, Type<=3) [RHS<=3]` | #18122 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18736 `Ca <- (K<=0.2, Mg<=0.4, Na<=1.3, Type<=2) [RHS<=3]` | #18123, #18132, #18789 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18124 `Ca <- (K<=1.2, Mg<=1, Na<=0.6, Si<=0.6, Type<=5) [RHS<=3]` | #18125, #18920 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18733 `Ca <- (K<=0, Mg<=1.5, Na<=1.5, Type<=2) [RHS<=3]` | #18129 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18169 `Ca <- (K<=0.2, Mg<=1.5, Si<=1.1, Type<=2) [RHS<=3]` | #18131, #18622, #18902, #19119, #19120, #19127 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18134 `Ca <- (K<=0.9, Mg<=0.4, Na<=1.5, Si<=1.5, Type<=1) [RHS<=3]` | #18143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18178 `Ca <- (K<=1.1, Mg<=1.5, Si<=0.1, Type<=2) [RHS<=3]` | #18139, #18146, #18179 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18141 `Ca <- (K<=1.2, Mg<=0.4, Na<=1, Si<=0.4, Type<=5) [RHS<=3]` | #18445, #18446, #18923, #18927 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18144 `Ca <- (K<=1.2, Mg<=1, Na<=0.3, Si<=1.4, Type<=5) [RHS<=3]` | #18438, #18924 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18148 `Ca <- (K<=1.3, Mg<=1.5, Na<=0.9, Si<=0.3, Type<=4) [RHS<=3]` | #18149, #18447 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18973 `Ca <- (Mg<=0.7, Na<=0.2, Si<=0) [RHS<=3]` | #18150, #18808, #18978, #18982, #18993, #18998, #19090, #19091 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #18871 `Ca <- (ID<=12, K<=1.5, Na<=1, Si<=0.1) [RHS<=3]` | #18155, #18311, #18313, #18880, #19098, #19101 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #18486 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #18157, #18283, #18875, #19023 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18392 `Ca <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.3) [RHS<=3]` | #18161, #18163, #18365, #18395 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18168 `Ca <- (K<=0.8, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=3]` | #18689, #19128, #19132 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18175 `Ca <- (K<=0, Mg<=1.5, Si<=1.1, Type<=3) [RHS<=3]` | #19126 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18176 `Ca <- (K<=0.2, Mg<=0.2, Si<=1.1, Type<=3) [RHS<=3]` | #18954, #19125 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18932 `Ca <- (Al<=0.5, Mg<=1, Na<=1.1, Type<=0) [RHS<=3]` | #18188, #18208, #18787, #18956 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18934 `Ca <- (Al<=0.3, Mg<=0.9, Na<=1.5, Type<=0) [RHS<=3]` | #18189, #18766 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18200 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.7, Na<=1.3, Type<=2) [RHS<=3]` | #18190, #18197, #18198, #18201, #18207, #18770, #18791, #18792, #18962 | sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18800 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.9, Na<=1.5, Type<=1) [RHS<=3]` | #18191, #18199, #18204, #18206, #18765, #18771, #18772, #18774, #18799, #18906, #18958, #18963, #18965, #18967, #18968 | sbilanciata × 9; condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18737 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.3, Type<=1) [RHS<=3]` | #18193, #18651, #18652, #18691, #18735, #18784, #18959, #18960 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18195 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=0.7, Type<=2) [RHS<=3]` | #18767, #18901 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18196 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.8, Type<=3) [RHS<=3]` | #18768, #18905 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18936 `Ca <- (Al<=0.2, Mg<=0.7, Na<=1.5, Type<=1) [RHS<=3]` | #18203, #18908, #18964, #18966 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #18210 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=0.3, Type<=5) [RHS<=3]` | #18793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18212 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.3, Na<=1.3, Type<=1) [RHS<=3]` | #18211, #18217, #18794, #18795, #18796 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18938 `Ca <- (Al<=0.1, Mg<=1.3, Na<=1.5, Type<=1) [RHS<=3]` | #18213, #18939, #18942, #18948, #19116 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18215 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.2, Na<=1, Type<=3) [RHS<=3]` | #18797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18742 `Ca <- (K<=0.8, Mg<=0.3, Na<=0.2, Type<=4) [RHS<=3]` | #18216, #18780 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18421 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #18231 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18235 `Ca <- (Al<=0.1, Na<=1.5, Si<=0.5, Type<=0) [RHS<=3]` | #18362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18246 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.2, Si<=0.3) [RHS<=3]` | #18518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18250 `Ca <- (Al<=0.9, K<=1.1, Mg<=0.4, Si<=0.1) [RHS<=3]` | #18834 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18836 `Ca <- (K<=1, Mg<=1.5, Na<=1.5, Si<=0.1) [RHS<=3]` | #18253, #18833 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18257 `Ca <- (Al<=0, K<=0.7, Mg<=1.5, Si<=0.9) [RHS<=3]` | #19081 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19078 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1, Si<=0.5) [RHS<=3]` | #18258, #18516, #19093 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18261 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #18578 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18266 `Ca <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #18596, #18648 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18267 `Ca <- (Ba<=0, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #18594 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18612 `Ca <- (K<=1.3, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #18268, #18653 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18270 `Ca <- (Ba<=2, K<=1.5, Mg<=0.5, Na<=0) [RHS<=3]` | #19052 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18273 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.5) [RHS<=3]` | #18332 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18274 `Ca <- (Ba<=0, K<=0.2, Mg<=1.5, Na<=0.4) [RHS<=3]` | #18350, #19058 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18352 `Ca <- (Al<=1.1, K<=0.1, Mg<=0.2, Na<=1.2) [RHS<=3]` | #18275, #18326, #18351, #19055, #19056, #19057 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18342 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18277, #18278, #18340, #18341, #19059 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18279 `Ca <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18343 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18862 `Ca <- (Al<=0.8, ID<=15, Mg<=1, Na<=0.7, Type<=0) [RHS<=3]` | #18280, #18859 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #19067 `Ca <- (Al<=0.5, ID<=15, K<=0.1, Na<=0.8, Type<=0) [RHS<=3]` | #18282, #19068 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18487 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #18284, #18489, #18668, #18879, #18881 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18493 `Ca <- (ID<=13, K<=0.6, Mg<=1.5, Na<=1.3) [RHS<=3]` | #18286, #18299, #18492, #18495, #18591, #18760, #18762, #18764 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18499 `Ca <- (ID<=13, K<=1.5, Mg<=1.5, Na<=0.1) [RHS<=3]` | #18287, #18699 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18297 `Ca <- (ID<=4, K<=0.6, Mg<=1.5, Na<=1.5, Si<=1.5) [RHS<=3]` | #18306, #18929 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18512 `Ca <- (ID<=14, K<=0.5, Mg<=1.5, Na<=1.3) [RHS<=3]` | #18298, #18302, #18508 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18716 `Ca <- (Al<=1, ID<=14, K<=0.6, Mg<=1.5, Na<=1.3) [RHS<=3]` | #18301, #18307, #18308, #18585, #18588, #18592, #18718 | sbilanciata × 7 |
| RHS=Ca, soglia 3 | #18315 `Ca <- (Al<=0.4, K<=1.1, Mg<=1, Na<=0.6) [RHS<=3]` | #18317, #18347, #19043, #19063 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18319 `Ca <- (Al<=0.3, K<=1.3, Mg<=0, Na<=0.9) [RHS<=3]` | #18534, #19049 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18324 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=3]` | #19044, #19065 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18327 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.4) [RHS<=3]` | #18331, #18354, #19045, #19048, #19051, #19062 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18345 `Ca <- (Al<=0.6, K<=0.2, Mg<=1.5, Na<=0.6) [RHS<=3]` | #18333, #19060, #19061 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18455 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #18348, #18558, #18845, #19083, #19087, #19088 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #18403 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #18562 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18408 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #18818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18413 `Ca <- (Ba<=2, Mg<=0.5, Na<=0.2, Si<=0.1) [RHS<=3]` | #18561 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18424 `Ca <- (Ba<=2, K<=1.5, Mg<=1, Na<=0.2, Si<=1.4, Type<=3) [RHS<=3]` | #18425 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18439 `Ca <- (Ba<=1, K<=1.5, Mg<=1, Na<=0.3, Si<=0.7, Type<=5) [RHS<=3]` | #18915, #18925 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18454 `Ca <- (Al<=0.6, Mg<=1.5, Na<=0) [RHS<=3]` | #18550, #19082 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18456 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=3]` | #18866 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18459 `Ca <- (Ba<=1, K<=0.4, Mg<=1.2, Si<=0.7, Type<=2) [RHS<=3]` | #18914 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18466 `Ca <- (Al<=0.1, K<=0, Si<=0.1) [RHS<=3]` | #18569, #18576 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18472 `Ca <- (ID<=15, Mg<=0.4, Na<=0.3, Si<=1.5) [RHS<=3]` | #18475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18476 `Ca <- (ID<=2, K<=0.3, Si<=1.1) [RHS<=3]` | #19012 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18535 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.4, Na<=1.5, Si<=1.5) [RHS<=3]` | #18537, #19050 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18568 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5) [RHS<=3]` | #18570, #18575, #18580 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #18581 `Ca <- (Al<=1.2, Ba<=1, ID<=5, Mg<=1.5, Na<=1.1) [RHS<=3]` | #18930 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18636 `Ca <- (Al<=0.3, ID<=2, K<=0.3, Na<=1.5) [RHS<=3]` | #18582, #18643, #18695 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18694 `Ca <- (Al<=0.4, Ba<=0, Mg<=1.5, Si<=1, Type<=3) [RHS<=3]` | #18626, #18686 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #18630 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Na<=1.3) [RHS<=3]` | #19009 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18855 `Ca <- (ID<=2, K<=0.3, Na<=1.3) [RHS<=3]` | #18645, #18887 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18656 `Ca <- (Al<=0.3, Ba<=2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #18657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18673 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.1) [RHS<=3]` | #19072 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18679 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #19117 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18680 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Si<=0.6, Type<=3) [RHS<=3]` | #19129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18681 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.7, Si<=0.8, Type<=3) [RHS<=3]` | #18909 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18979 `Ca <- (Al<=0.2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #18685, #19115 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18977 `Ca <- (Al<=0.1, Mg<=1.5, Si<=1, Type<=1) [RHS<=3]` | #18687, #19122 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #18690 `Ca <- (Al<=0.7, Ba<=0, Mg<=1.5, Si<=0.5, Type<=3) [RHS<=3]` | #19130 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18730 `Ca <- (K<=1.5, Mg<=0.3, Na<=0.1, Type<=4) [RHS<=3]` | #18943, #18996 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #18738 `Ca <- (K<=1.5, Mg<=0.5, Na<=0, Type<=4) [RHS<=3]` | #18776 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18739 `Ca <- (K<=1.4, Mg<=1.2, Na<=0, Type<=4) [RHS<=3]` | #18740, #18750, #18775, #18777, #18778, #18944, #18945, #18994 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #18741 `Ca <- (K<=0, Mg<=0.2, Na<=1.5, Type<=4) [RHS<=3]` | #18747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18743 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=4) [RHS<=3]` | #18744 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18746 `Ca <- (K<=0.2, Mg<=1.3, Na<=0.6, Type<=4) [RHS<=3]` | #18745, #18748, #18781, #18782, #18783 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18752 `Ca <- (K<=1.5, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=3]` | #18951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18970 `Ca <- (Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=3]` | #18806 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #18860 `Ca <- (Al<=1.1, ID<=15, Mg<=0.3, Na<=1.3, Type<=0) [RHS<=3]` | #18864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18889 `Ca <- (ID<=3, K<=1.5, Na<=0.7, Si<=0.3) [RHS<=3]` | #19102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18897 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=1.2, Si<=1, Type<=3) [RHS<=3]` | #18896, #18913 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #18931 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.4, Type<=0) [RHS<=3]` | #18988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18947 `Ca <- (Al<=0.2, Mg<=0.6, Na<=0.9, Type<=4) [RHS<=3]` | #18949 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18976 `Ca <- (Al<=0.5, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=3]` | #18984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #18986 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.1, Type<=4) [RHS<=3]` | #19096, #19133 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #19097 `Ca <- (Ba<=0, ID<=12, Na<=0.5, Si<=0.3) [RHS<=3]` | #19100 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19118 `Ca <- (Al<=0.5, K<=0.8, Mg<=1.5, Si<=0.6, Type<=2) [RHS<=3]` | #19131 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #19135 `Ca <- (Al<=0, Ba<=0, K<=0.1, Na<=0.9, Type<=3) [RHS<=3]` | #19136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19146 `Ca <- (Al<=0.1, ID<=15, K<=0.1, Si<=1.1, Type<=1) [RHS<=2]` | #19419, #19430, #21461 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #20791 `Ca <- (Al<=0.5, Ba<=0, ID<=14, Mg<=1.3, Na<=0.3) [RHS<=2]` | #19159, #20469, #20475, #20812, #20817, #20818, #21024, #21041, #21043, #21044, #21045, #21089, #21090, #21095, #21096, #21302 | sbilanciata × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19160 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #19181, #20173, #20416, #20609, #21283 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21371 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Si<=0.3) [RHS<=2]` | #19161, #19200, #19705, #19712, #20450, #20472, #21370, #21378 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19163 `Ca <- (Al<=0.5, ID<=4, Mg<=1.5, Na<=1.5, Si<=0.4) [RHS<=2]` | #19236, #20444 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19626 `Ca <- (Al<=0.1, ID<=15, Mg<=0.8, Na<=1) [RHS<=2]` | #19164, #19166, #19717, #19730, #19732, #19735, #21374 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20466 `Ca <- (Ba<=0, ID<=15, Mg<=0.4, Na<=1.4, Si<=1.4) [RHS<=2]` | #19165, #19167, #19168, #19232, #19241, #19244, #19255, #19258, #19259, #19260, #19677, #19678, #19679, #19681, #19682, #19689, #19700, #19701, #19702, #19703, #20454, #20456, #20457, #21285, #21292, #21293, #21294, #21296, #21299, #21306 | condizione ridondante × 24; sbilanciata × 6 |
| RHS=Ca, soglia 2 | #19627 `Ca <- (Al<=0.2, ID<=15, Mg<=0.7, Na<=1) [RHS<=2]` | #19169, #19240, #19256, #19680, #19690, #20798, #21013 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #20458 `Ca <- (Ba<=0, ID<=13, Mg<=0.7, Na<=1.4, Si<=1.4) [RHS<=2]` | #19170, #19242, #19246, #19257, #19684, #19699, #20463, #20465, #21295 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19171 `Ca <- (Al<=0.3, ID<=14, Mg<=0.7, Na<=1.5, Si<=1.5) [RHS<=2]` | #19239, #19243 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21388 `Ca <- (Al<=0.1, ID<=13, Mg<=1.3, Si<=1.3) [RHS<=2]` | #19172, #19180, #19637, #19734, #21386 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19643 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #19173, #20446, #20815 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19646 `Ca <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.2) [RHS<=2]` | #19175, #19177, #19435, #19464, #19663, #20231, #20471, #20498, #20536, #20539, #20816, #20940, #21276 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20488 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #19176, #21514 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19635 `Ca <- (Al<=0.5, ID<=14, Mg<=0.7, Na<=0.4) [RHS<=2]` | #19179, #19251, #19632, #19634, #20459, #20797, #20799, #20800, #21012, #21014, #21015, #21016 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19182 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.2) [RHS<=2]` | #19183, #19499, #19521, #19522, #19752, #19753, #19755, #19999, #20019, #20022, #20045, #20103, #20523, #20527, #20528, #20570, #20659, #20660, #20662, #20666, #20675, #20676, #20709, #21430, #21455 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #20611 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #19184, #20671 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19185 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #19558, #19911, #20524, #20560, #20700 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20564 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.3, Si<=1.3) [RHS<=2]` | #19186, #20520, #20762 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19187 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Na<=1.3) [RHS<=2]` | #20715, #20716 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19188 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.5, Na<=0) [RHS<=2]` | #20561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19189 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1) [RHS<=2]` | #21444 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20514 `Ca <- (Al<=0.5, K<=1, Mg<=0.5, Na<=0.1) [RHS<=2]` | #19190, #21448 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19191 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.2) [RHS<=2]` | #19466, #20349, #20525, #20577, #21141, #21142 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20620 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0) [RHS<=2]` | #19192, #20764 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19193 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.3, Na<=0.1) [RHS<=2]` | #19515, #20513, #20571 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21051 `Ca <- (Al<=0.4, ID<=15, Si<=0) [RHS<=2]` | #19194, #19334, #19745, #19930, #19931, #20288, #20622, #20865, #20875, #20876, #20970, #20984, #21053, #21258, #21331, #21367, #21383, #21525, #21553, #21554 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19198 `Ca <- (Ba<=1, ID<=7, Mg<=1.5, Si<=0) [RHS<=2]` | #19199, #19203, #19406, #19468, #19590, #19644, #19645, #19713, #19817, #19884, #19928, #19939, #19940, #19988, #19994, #20128, #20129, #20289, #20360, #20361, #20362, #20404, #20405, #20445, #20484, #20489, #20493, #20541, #20554, #20557, #20627, #20642, #20748, #20840, #20842, #20907, #20962, #20969, #20971, #20972, #20973, #21040, #21270, #21361, #21382, #21389, #21426, #21488, #21508, #21510, #21516, #21552 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 25 |
| RHS=Ca, soglia 2 | #21049 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #19201, #19706, #20447, #20486, #21377, #21381 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #21372 `Ca <- (Al<=0.8, ID<=15, Mg<=0.7, Si<=0.1) [RHS<=2]` | #19202, #20451, #21380 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19206 `Ca <- (Al<=0.8, Ba<=0, ID<=15, Mg<=1.5, Si<=0.1) [RHS<=2]` | #19204, #19233, #19234, #19669, #19672, #19674, #19704, #19714, #20425, #20468, #21289, #21394 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19211 `Ca <- (ID<=1, K<=0.8, Mg<=1.5, Na<=1.5, Type<=0) [RHS<=2]` | #20547, #20912 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20639 `Ca <- (ID<=7, K<=1.1, Mg<=0.6, Na<=0.7) [RHS<=2]` | #19212, #19638, #20640, #20650, #20652, #20807, #20811, #21006, #21028, #21078 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19218 `Ca <- (ID<=15, K<=0.5, Mg<=0.6, Na<=0.3, Type<=0) [RHS<=2]` | #19219, #19227, #19305, #21160, #21161 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21163 `Ca <- (Al<=0.5, ID<=13, Mg<=0.8, Na<=0.5, Type<=0) [RHS<=2]` | #19220, #21170 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20643 `Ca <- (ID<=9, K<=0.3, Mg<=1.3, Na<=1) [RHS<=2]` | #19222, #19300, #19304, #19609, #19611 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #21164 `Ca <- (Al<=0.5, ID<=14, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=2]` | #19228, #19295 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20181 `Ca <- (Al<=1, Ba<=0, Fe<=0, ID<=11, Si<=0) [RHS<=2]` | #19229, #19230, #19231, #20183, #20598, #20599, #20600, #20601, #20603, #20604, #20605, #20901, #20902, #21175, #21176, #21177 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #19237 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=1.3, Na<=1.5, Si<=1.1) [RHS<=2]` | #19664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20460 `Ca <- (Ba<=0, ID<=12, Mg<=1.3, Na<=1.4, Si<=1.1) [RHS<=2]` | #19245, #19247, #19683, #19685 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19250 `Ca <- (Al<=0.8, Ba<=0, ID<=15, Mg<=1.3, Na<=1.5, Si<=0.8) [RHS<=2]` | #19248, #19686, #19693 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19641 `Ca <- (Al<=0.3, ID<=10, Mg<=0.7, Na<=1) [RHS<=2]` | #19249, #20810, #21031 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20467 `Ca <- (Ba<=0, ID<=14, Mg<=1.3, Na<=1.4, Si<=0.8) [RHS<=2]` | #19252, #19253, #19254, #19697, #19698, #20453 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20937 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #19271, #19272, #19273, #19274, #19326, #19564, #19565, #19566, #19568, #19569, #19581, #19588, #19592, #19593, #19597, #19599, #19600, #19601, #20302, #20502, #20845, #20848, #20849, #20850, #20869, #20904, #20906, #20911, #21530, #21540, #21543 | condizione ridondante × 31 |
| RHS=Ca, soglia 2 | #21269 `Ca <- (ID<=9, K<=1.3, Na<=0.4, Si<=0.2) [RHS<=2]` | #19276, #19277, #19397, #19407, #19408, #20544, #20960, #21509 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19282 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #19802, #19893, #20548, #20657, #20696, #20698, #20821, #21484, #21501 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #21054 `Ca <- (Al<=0.7, ID<=1, Si<=0.4) [RHS<=2]` | #19284, #19285, #19489, #19602, #19653, #19654, #19655, #19740, #19741, #19742, #19746, #19747, #20136, #20322, #20422, #21056, #21354, #21391, #21418, #21419, #21420, #21421, #21422, #21423, #21424, #21425, #21517, #21518, #21519, #21520, #21522, #21558, #21559, #21560, #21561, #21562, #21563 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21465 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Na<=0.8, Type<=0) [RHS<=2]` | #19286 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19297 `Ca <- (ID<=13, K<=1.1, Mg<=0.7, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #19287, #19299, #19302, #19607 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19289 `Ca <- (ID<=14, K<=0.8, Mg<=0.7, Na<=1.5, Si<=1.3, Type<=0) [RHS<=2]` | #19288, #19291, #19292, #19293, #19307, #19308, #19309, #19603, #19604, #19605, #19613 | sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #19294 `Ca <- (ID<=13, K<=0.8, Mg<=0.7, Na<=1.5, Si<=1.5, Type<=0) [RHS<=2]` | #19301, #19303, #19606, #19610, #19612, #20390 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19296 `Ca <- (ID<=12, K<=1.1, Mg<=1.3, Na<=1.5, Si<=0.9, Type<=0) [RHS<=2]` | #19312, #19316 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19298 `Ca <- (ID<=13, K<=1.1, Mg<=1.3, Na<=1.5, Si<=0.8, Type<=0) [RHS<=2]` | #19608 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19315 `Ca <- (Al<=0.5, ID<=15, Mg<=0.9, Na<=1.5, Si<=1.2, Type<=0) [RHS<=2]` | #19310, #19313, #19319 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19311 `Ca <- (Al<=0.5, ID<=15, Mg<=1, Na<=1.5, Si<=1.1, Type<=0) [RHS<=2]` | #19320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21162 `Ca <- (Al<=0.2, ID<=15, Mg<=0.8, Na<=1, Type<=0) [RHS<=2]` | #19314 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21168 `Ca <- (Al<=0.5, ID<=10, Mg<=0.8, Na<=0.7, Type<=0) [RHS<=2]` | #19318 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20387 `Ca <- (Al<=0, K<=0.4, Mg<=1.5, Si<=0.3) [RHS<=2]` | #19338, #19342, #20836, #21496 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19339 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=1.5) [RHS<=2]` | #20007 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19340 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #19823, #20009, #20089 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20375 `Ca <- (Al<=0.4, K<=0.4, Mg<=1.5, Si<=0) [RHS<=2]` | #19341, #19358, #20831, #21392 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20567 `Ca <- (Ba<=0, Mg<=1.5, Na<=1.1, Si<=0) [RHS<=2]` | #19343, #19550, #19767, #19768, #19775, #19877, #19883, #20732, #20746, #20747, #20774 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20373 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #19344, #19788 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20389 `Ca <- (Al<=0, K<=0.3, Mg<=1.3, Si<=1.5) [RHS<=2]` | #19345, #19346, #19349, #19350, #19354, #19796, #19834, #19835, #19836, #19858, #19862, #19906, #20380, #20504, #20507 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20708 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=1.5, Si<=1.5) [RHS<=2]` | #19347, #19351, #19352, #20100, #20723, #20724 | sbilanciata × 4; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20775 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1) [RHS<=2]` | #19348 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20766 `Ca <- (Al<=0, Ba<=0, Mg<=1.3, Si<=1) [RHS<=2]` | #19355 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20612 `Ca <- (Al<=0, Mg<=0.2, Na<=1.3) [RHS<=2]` | #19356, #19756, #20381, #20615, #20761, #20771, #21478, #21481, #21495, #21497 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20386 `Ca <- (Al<=0, K<=0.4, Mg<=1.4, Si<=0.9) [RHS<=2]` | #19357, #19870 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20596 `Ca <- (Ba<=0, K<=0.1, Mg<=1.2, Na<=0.9, Si<=1.5, Type<=2) [RHS<=2]` | #19362, #20585 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19379 `Ca <- (Al<=0.8, Ba<=1, K<=0.1, Mg<=1.5, Na<=1.5, Si<=0.6, Type<=1) [RHS<=2]` | #19363, #19374, #19375 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19364 `Ca <- (Al<=1.2, Ba<=1, K<=0.4, Mg<=1.3, Na<=0.8, Si<=0.7, Type<=4) [RHS<=2]` | #19393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19500 `Ca <- (Ba<=0, K<=0.2, Mg<=0, Na<=1.3, Si<=1.4) [RHS<=2]` | #19365, #19366, #19367, #19506, #19523, #19524, #19997, #20005, #20023, #20068, #20069, #20070, #20104, #20186, #20194, #20239, #20346, #20661, #20665, #20667, #20668, #20678, #20681, #20753, #21181, #21194, #21197, #21198, #21200, #21224, #21249 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=Ca, soglia 2 | #20208 `Ca <- (Al<=1.1, K<=1.1, Mg<=0.5, Na<=0.6, Si<=0.9, Type<=4) [RHS<=2]` | #19368, #19369, #19370, #20207 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20595 `Ca <- (Ba<=0, K<=0.8, Mg<=0.5, Na<=1, Si<=1.1, Type<=2) [RHS<=2]` | #19372 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21180 `Ca <- (Al<=0.6, Ba<=0, Mg<=1.3, Na<=1.5, Si<=0.6, Type<=2) [RHS<=2]` | #19373, #21231 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20860 `Ca <- (Al<=0.6, Ba<=1, K<=0.4, Mg<=1.5, Si<=0.1, Type<=2) [RHS<=2]` | #19377 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20588 `Ca <- (Ba<=0, K<=0, Mg<=1.5, Na<=1.4, Si<=1.1, Type<=2) [RHS<=2]` | #19378 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20204 `Ca <- (Al<=1.3, K<=1.3, Mg<=1.5, Na<=0.9, Si<=0.2, Type<=3) [RHS<=2]` | #19380, #20222, #20223, #20226, #20286 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20224 `Ca <- (Al<=0.4, K<=1.1, Mg<=1.5, Na<=1, Si<=0.2, Type<=4) [RHS<=2]` | #19382, #21189 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20966 `Ca <- (Al<=0.8, Ba<=0, Mg<=1.5, Si<=0.1, Type<=2) [RHS<=2]` | #19383, #19387, #20225, #20235, #21536 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21217 `Ca <- (Al<=0.6, Ba<=0, Mg<=1.5, Na<=1.4, Si<=0.2, Type<=2) [RHS<=2]` | #19384, #20200, #21218, #21219 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20219 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.3, Na<=1, Si<=0.2, Type<=4) [RHS<=2]` | #19385, #21215 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20212 `Ca <- (Al<=0.3, K<=0.8, Mg<=1.5, Na<=1.4, Si<=0.2, Type<=2) [RHS<=2]` | #19386, #21191, #21221 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20329 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=0.9, Type<=3) [RHS<=2]` | #19389, #20586, #21346 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20151 `Ca <- (K<=0.8, Mg<=0.6, Na<=1, Si<=1.3, Type<=0) [RHS<=2]` | #19390, #20138, #20140, #20147, #20148, #20149, #20155, #20156, #20159, #20162, #20243, #20244, #20254, #20263, #20264, #20266, #20278, #20309, #20310, #20311, #20316, #20317, #20318, #20589, #20594, #21127, #21225, #21226, #21242 | condizione ridondante × 19; sbilanciata × 10 |
| RHS=Ca, soglia 2 | #20272 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.7, Na<=0.6, Si<=0.7, Type<=4) [RHS<=2]` | #19394, #20271, #20274 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20296 `Ca <- (Al<=1.2, K<=1.1, Mg<=0.7, Na<=0.3, Si<=1.1, Type<=4) [RHS<=2]` | #19395, #20295, #20297, #20298, #20312 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21066 `Ca <- (K<=0.9, Mg<=0.1, Na<=0.7, Type<=0) [RHS<=2]` | #19396, #19472, #20163, #20313, #20597, #21067, #21126, #21139, #21255, #21256 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20644 `Ca <- (ID<=9, K<=0.1, Mg<=1.5, Na<=1) [RHS<=2]` | #19409, #19414, #19671, #20428, #20435, #20893, #20944, #20950, #21279 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19410 `Ca <- (Al<=1.1, ID<=11, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #19411, #20945 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19426 `Ca <- (Al<=0.4, ID<=15, K<=0.1, Na<=0.3, Si<=0.9) [RHS<=2]` | #19433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20645 `Ca <- (ID<=2, K<=0.1, Mg<=1.5, Na<=1.3) [RHS<=2]` | #19444, #19447, #20177, #20434, #20897, #20898, #21262, #21265, #21278 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19446 `Ca <- (Al<=0.2, ID<=15, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #20952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19449 `Ca <- (Ba<=1, Mg<=1.5, Na<=0.1, Si<=0.6, Type<=0) [RHS<=2]` | #19486, #19941, #19979, #20120, #20160 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #19474 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #19450, #20153 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20324 `Ca <- (K<=0.2, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=2]` | #19451, #19460, #19470, #19484, #19942, #19943, #19944, #19973, #19974, #19975, #19976, #20118, #20573, #21058, #21527 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21062 `Ca <- (K<=0.2, Mg<=1.5, Na<=0.2, Type<=0) [RHS<=2]` | #19452, #19475, #19478, #19921, #19956, #19960, #19961, #19980, #20130, #20146, #20150 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #20124 `Ca <- (K<=1.1, Mg<=0.7, Na<=1.5, Si<=1, Type<=0) [RHS<=2]` | #19454, #19946, #19948, #20122, #20125, #20143, #20145, #20187, #20189, #20190, #20191, #20252, #20265, #20314, #20315, #20574, #21227, #21253 | condizione ridondante × 11; sbilanciata × 7 |
| RHS=Ca, soglia 2 | #19455 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.4, Type<=3) [RHS<=2]` | #21247 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19456 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #20982, #21187 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19457 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.7, Si<=1.3, Type<=2) [RHS<=2]` | #19481, #20336, #20575, #20593, #20920, #21201, #21202, #21339 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19476 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=1.4, Type<=0) [RHS<=2]` | #19461, #19477, #19479, #19962, #19972, #19977, #20152, #20154, #21251, #21252, #21254 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19462 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.4, Type<=2) [RHS<=2]` | #20334, #21118, #21222 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20552 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #19463, #19757, #20695 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21328 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1, Type<=5) [RHS<=2]` | #19465, #20351 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19467 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.2, Si<=1.1, Type<=3) [RHS<=2]` | #21237, #21238 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19480 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.2, Si<=1.4, Type<=3) [RHS<=2]` | #20259, #21236 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19482 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.7, Si<=0.4, Type<=2) [RHS<=2]` | #19487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21326 `Ca <- (Al<=0.5, Mg<=0.5, Na<=0.5, Type<=0) [RHS<=2]` | #19483 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19488 `Ca <- (Ba<=0, Mg<=0.4, Na<=1, Si<=1, Type<=2) [RHS<=2]` | #19491, #20591, #21233 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19492 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.1, Si<=1.5, Type<=3) [RHS<=2]` | #20341, #20927, #21133 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #19493 `Ca <- (Ba<=1, Mg<=1.5, Na<=0, Si<=1.1, Type<=3) [RHS<=2]` | #20294, #20590 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20550 `Ca <- (Ba<=0, Mg<=1.3, Na<=0.4, Si<=0.4) [RHS<=2]` | #19494, #19872, #20046 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19516 `Ca <- (Ba<=0, K<=0.3, Mg<=1.2, Na<=0.2, Si<=1.4) [RHS<=2]` | #19495, #19533 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20770 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #19496, #19772, #19806, #20079, #20745 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19816 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.5, Na<=0.6, Si<=1.1) [RHS<=2]` | #19497, #19855, #19885 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19498 `Ca <- (Ba<=0, K<=0.3, Mg<=0.5, Na<=0.7, Si<=1.3) [RHS<=2]` | #19810, #20020 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19792 `Ca <- (Al<=1.2, K<=1.3, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=2]` | #19501, #19804 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21500 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=0.3) [RHS<=2]` | #19502, #19886, #19887, #21477 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19503 `Ca <- (Ba<=1, K<=1.1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=2]` | #19800, #19857, #20694 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #21147 `Ca <- (K<=1, Mg<=1.5, Na<=0.5, Si<=0) [RHS<=2]` | #19504, #19807, #19878, #21149, #21489, #21491, #21492 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19505 `Ca <- (Ba<=0, K<=0.4, Mg<=0.2, Na<=0.4, Si<=1.5) [RHS<=2]` | #19895, #20728 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19507 `Ca <- (Ba<=0, K<=0.5, Mg<=1.3, Na<=1, Si<=0.6) [RHS<=2]` | #19832, #20026, #20044, #20060, #20067, #20664, #20713, #20738 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20566 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #19508, #19542, #19547, #19815, #20047, #20737, #20739 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19509 `Ca <- (Ba<=0, K<=0.1, Mg<=1.5, Na<=1, Si<=0.6) [RHS<=2]` | #20059 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19793 `Ca <- (Al<=1.3, K<=1.1, Mg<=1.5, Na<=0.2, Si<=0.2) [RHS<=2]` | #19511, #19797, #19875, #20299, #20580, #20691 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19512 `Ca <- (Ba<=1, K<=1, Mg<=1.5, Na<=0.2, Si<=0.4) [RHS<=2]` | #19812 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20756 `Ca <- (Al<=1.5, Ba<=0, Mg<=0.5, Na<=0.8, Si<=0.9) [RHS<=2]` | #19513, #19557, #20704, #20743 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #19514 `Ca <- (Ba<=1, K<=1.1, Mg<=1.5, Na<=0, Si<=1.1) [RHS<=2]` | #19846 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20409 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #19517, #21436, #21440, #21441, #21451 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19518 `Ca <- (Ba<=0, K<=0.1, Mg<=0.7, Na<=1, Si<=1.3) [RHS<=2]` | #19546, #20035, #20049, #20072, #20081, #20095, #20106, #20107 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19537 `Ca <- (Ba<=0, K<=0, Mg<=0.5, Na<=1.4, Si<=1.5) [RHS<=2]` | #19519, #19559, #19561, #20051, #20062, #20084, #20088, #20096, #20101, #20102, #20109, #21431, #21432 | condizione ridondante × 8; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #20558 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=1) [RHS<=2]` | #19520, #20703 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20744 `Ca <- (Al<=1.2, Ba<=0, Mg<=0.6, Na<=1, Si<=0.7) [RHS<=2]` | #19525, #19532, #19543, #19548, #20078, #20085, #20086, #20087, #20706, #20707, #20741, #20757 | sbilanciata × 8; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20711 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=1.5, Si<=0.7) [RHS<=2]` | #19526, #20052, #20725, #20742 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20720 `Ca <- (Al<=1.2, Ba<=0, Mg<=0.7, Na<=0.3, Si<=1) [RHS<=2]` | #19527, #19528, #19529, #19553, #19563, #19840, #19843, #19847, #19848, #19849, #19850, #20056, #20057, #20722, #20749 | sbilanciata × 13; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20721 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.9, Na<=0.3, Si<=1) [RHS<=2]` | #19530, #19839, #19841, #20015, #20058, #20718 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19531 `Ca <- (Ba<=0, K<=0.2, Mg<=0.5, Na<=1, Si<=1.3) [RHS<=2]` | #20021, #20034, #20105 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20572 `Ca <- (Ba<=0, Mg<=0.1, Na<=0.5, Si<=1.2) [RHS<=2]` | #19534, #19868, #20073, #20765 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20521 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #19536, #21449 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19538 `Ca <- (Ba<=0, K<=0, Mg<=1.5, Na<=1.1, Si<=1.1) [RHS<=2]` | #19556, #20006 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20374 `Ca <- (Al<=0.8, K<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #19539, #19761, #19773, #19828, #19865, #19866, #19882 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #19825 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.5, Na<=0.4, Si<=1.1) [RHS<=2]` | #19540, #19826, #20018 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20565 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #19541, #19896, #19897, #19898, #19901, #20093, #20736, #20740 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #19544 `Ca <- (Ba<=1, K<=1.5, Mg<=0.6, Na<=0, Si<=1.1) [RHS<=2]` | #19879, #19910, #19993 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #20508 `Ca <- (Al<=0.6, K<=1.1, Mg<=1.5, Na<=0) [RHS<=2]` | #19545, #19790, #21493 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20383 `Ca <- (Al<=0.3, K<=0, Mg<=1.5, Si<=0.1) [RHS<=2]` | #19549, #19657, #19824, #20385, #20823, #20824 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #20568 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=2]` | #19551, #19837, #19881, #19900, #20055, #20080, #20755 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #20562 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=2]` | #19552, #19880 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20563 `Ca <- (Ba<=0, Mg<=0.3, Na<=0.2, Si<=1.4) [RHS<=2]` | #19554, #19562, #19890, #20515, #20726, #21450 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19555 `Ca <- (Ba<=1, K<=1.3, Mg<=0.4, Na<=0.2, Si<=0.2) [RHS<=2]` | #19791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20549 `Ca <- (Ba<=0, Mg<=1.5, Na<=0.1, Si<=0.6) [RHS<=2]` | #19560, #19905 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20476 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #19598 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19623 `Ca <- (Al<=0.8, ID<=1, Mg<=1.5, Na<=1.5) [RHS<=2]` | #19614, #20448, #20633, #20814, #20993, #21073 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19624 `Ca <- (Al<=0.7, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=2]` | #19628, #19665, #20455, #20784, #20985, #20994, #20997, #20998, #20999, #21007, #21017, #21074, #21081, #21085, #21087, #21179 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19625 `Ca <- (Al<=0.5, ID<=15, Mg<=0.3, Na<=1) [RHS<=2]` | #20785, #20995 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20651 `Ca <- (ID<=9, K<=1.1, Mg<=1.3, Na<=0.3) [RHS<=2]` | #19630, #21088 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19633 `Ca <- (Al<=0.3, ID<=14, Mg<=0.7, Na<=0.5) [RHS<=2]` | #20796, #21011 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19636 `Ca <- (Al<=0.1, ID<=8, Mg<=1.3, Na<=1) [RHS<=2]` | #19721, #20892, #21039, #21385 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19639 `Ca <- (Al<=0.5, ID<=10, Mg<=0.7, Na<=0.7) [RHS<=2]` | #19640, #21029, #21032 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19647 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #20802, #21038, #21169, #21172 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19649 `Ca <- (Al<=0.5, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=2]` | #19661, #20474, #20991 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19651 `Ca <- (Al<=0.5, ID<=2, Mg<=1, Na<=1.3) [RHS<=2]` | #19673, #20819, #21291 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21156 `Ca <- (ID<=1, K<=0.3, Na<=1.4) [RHS<=2]` | #19652, #20634, #20820, #20879 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20834 `Ca <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.6) [RHS<=2]` | #19658, #20835 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21001 `Ca <- (Al<=0.8, ID<=15, K<=0.1, Mg<=1.5, Na<=0.8) [RHS<=2]` | #19666, #19667, #20781, #21000, #21178, #21287, #21309, #21471 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21002 `Ca <- (Al<=0.8, ID<=15, K<=0.2, Mg<=1.3, Na<=1) [RHS<=2]` | #19668, #19691, #21288 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19676 `Ca <- (Al<=0.8, ID<=15, K<=0.5, Mg<=1.3, Na<=1.5, Si<=1.1) [RHS<=2]` | #19687, #19696, #21297, #21300 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #20427 `Ca <- (ID<=9, K<=0.4, Mg<=1.3, Na<=1.4, Si<=1.5) [RHS<=2]` | #19688, #21034, #21298 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20424 `Ca <- (ID<=10, K<=1.1, Mg<=1.5, Na<=1.4, Si<=0.4) [RHS<=2]` | #19694, #20628, #20629, #21304, #21307 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #19695 `Ca <- (Al<=1.3, ID<=15, K<=1.1, Mg<=1.5, Na<=0.8, Si<=0.4) [RHS<=2]` | #21305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19725 `Ca <- (Al<=0.1, ID<=15, K<=1.5, Mg<=1.5, Si<=0.7) [RHS<=2]` | #20441 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19727 `Ca <- (Al<=0.1, ID<=15, K<=0.4, Mg<=1.3, Si<=1.5) [RHS<=2]` | #21021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19754 `Ca <- (Al<=0.7, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #20663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19758 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=0.6, Si<=0.4) [RHS<=2]` | #20000, #20002 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19759 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.2, Na<=0.6, Si<=1.4) [RHS<=2]` | #20071, #20075, #20702 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19760 `Ca <- (Al<=1.3, K<=0, Mg<=1.5, Na<=0.3, Si<=1.1) [RHS<=2]` | #19766, #19908, #20003 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20503 `Ca <- (Al<=0.6, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #19763 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20551 `Ca <- (Ba<=0, Mg<=1.5, Na<=1, Si<=0.2) [RHS<=2]` | #19769, #19819, #19820, #19821, #19863, #20077, #20674, #20689, #20705, #20752, #20768 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20776 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=2]` | #19770, #19803, #20236 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20372 `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #19771, #19780, #19782, #20012, #20025, #20377, #20729 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19777 `Ca <- (Al<=0.7, K<=0.5, Mg<=1.5, Na<=0.8, Si<=0.3) [RHS<=2]` | #19783, #19873, #19874, #20010, #20066 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19778 `Ca <- (Al<=0.5, K<=0.2, Mg<=1.3, Na<=1.3, Si<=0.3) [RHS<=2]` | #19861, #20011 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19779 `Ca <- (Al<=0.2, K<=0.2, Mg<=1.5, Na<=1.3, Si<=0.3) [RHS<=2]` | #19864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19781 `Ca <- (Al<=0.3, K<=0, Mg<=1.5, Na<=1.3, Si<=0.3) [RHS<=2]` | #19856, #19859, #19867 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #19784 `Ca <- (Al<=0.2, K<=0.8, Mg<=0.9, Na<=1.2, Si<=0.3) [RHS<=2]` | #19860, #20024 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19785 `Ca <- (Al<=0.3, K<=0.4, Mg<=0.9, Na<=1.5, Si<=0.3) [RHS<=2]` | #20014, #20061 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20370 `Ca <- (Al<=0.1, K<=0.2, Mg<=1, Si<=0.3) [RHS<=2]` | #19786, #20027, #20384 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19794 `Ca <- (Al<=0.2, K<=1.5, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=2]` | #20029, #20076 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19795 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #20690, #20735 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19798 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #20656, #20692, #20758 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #19799 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #20030, #20063 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20693 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #19801, #20759 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19808 `Ca <- (Al<=1.3, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #19809, #20658 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20512 `Ca <- (Al<=0.4, K<=1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #19811, #19891, #20522, #20685, #20754 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19813 `Ca <- (Al<=0.7, K<=0.4, Mg<=1.3, Na<=0.6, Si<=0.7) [RHS<=2]` | #19830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19814 `Ca <- (Al<=0.2, K<=1, Mg<=1.5, Na<=0.6, Si<=0.7) [RHS<=2]` | #20039 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19822 `Ca <- (Al<=1.1, K<=1, Mg<=1.4, Na<=1.2, Si<=0.1) [RHS<=2]` | #20730, #20733, #20734 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20712 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.3, Na<=1, Si<=0.7) [RHS<=2]` | #19831, #20038, #20042 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20714 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.3, Na<=0.3, Si<=1.5) [RHS<=2]` | #19833, #20053 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20559 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #19838, #19854, #19888 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19842 `Ca <- (Al<=0.3, K<=1, Mg<=1.5, Na<=0.2, Si<=1.5) [RHS<=2]` | #20037, #20717 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19844 `Ca <- (Al<=0.3, K<=1, Mg<=1.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #19845, #20719 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #19851 `Ca <- (Al<=0.1, K<=1, Mg<=0.8, Na<=0.6, Si<=1.4) [RHS<=2]` | #19852, #19853, #19904 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19869 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #20074 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21503 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #19871, #20378, #20769 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20526 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #19889, #20701, #20727, #21437 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20415 `Ca <- (Ba<=0, K<=0.2, Mg<=1.5, Na<=0) [RHS<=2]` | #19899, #20127, #21148, #21153 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #19902 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #20016, #20017 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19903 `Ca <- (Al<=0.1, K<=1, Mg<=0.8, Na<=0.5, Si<=1.5) [RHS<=2]` | #20760 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20382 `Ca <- (Al<=0, K<=0, Mg<=1.5, Si<=1.5) [RHS<=2]` | #19907, #20826, #20854 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20613 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #19909, #21485 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21479 `Ca <- (Al<=0.1, Mg<=1.5, Na<=0.6, Si<=0.2) [RHS<=2]` | #19913 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20131 `Ca <- (K<=0.2, Mg<=1.3, Na<=1.5, Si<=0.6, Type<=0) [RHS<=2]` | #19922, #20133, #20135, #20142, #20144, #20282 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19923 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.6, Si<=0.7, Type<=3) [RHS<=2]` | #20198, #20258 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19924 `Ca <- (Al<=0, Mg<=1.3, Na<=1.3, Si<=1.2, Type<=4) [RHS<=2]` | #19991, #19992, #21538 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #21359 `Ca <- (Al<=0.1, Mg<=1.3, Si<=0.3, Type<=1) [RHS<=2]` | #19925, #19938, #20214, #21207 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19966 `Ca <- (Al<=0.1, Mg<=0.7, Na<=0.6, Si<=1.5, Type<=3) [RHS<=2]` | #19927, #20306, #21186 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #19932 `Ca <- (Al<=0.5, Mg<=1.5, Na<=0.1, Si<=0.6, Type<=4) [RHS<=2]` | #19978 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #19935 `Ca <- (Al<=0.1, Mg<=1.3, Na<=0.4, Si<=1.2, Type<=4) [RHS<=2]` | #19955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21369 `Ca <- (Al<=0.1, Mg<=1.5, Si<=0.2, Type<=1) [RHS<=2]` | #19937, #19995 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19947 `Ca <- (Al<=0.3, Mg<=1, Na<=1.5, Si<=1.1, Type<=0) [RHS<=2]` | #20246, #20247, #21185 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #19949 `Ca <- (Al<=0.4, Mg<=0.6, Na<=0.4, Si<=1.4, Type<=0) [RHS<=2]` | #19984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21109 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.3, Na<=1, Type<=0) [RHS<=2]` | #19950, #19952, #20245, #20248, #20249, #20277, #20279, #21124 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #19951 `Ca <- (Al<=0.3, Mg<=0.6, Na<=1.5, Si<=1.5, Type<=0) [RHS<=2]` | #19959, #20251 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19954 `Ca <- (Al<=0.2, Mg<=1.3, Na<=0.3, Si<=1.5, Type<=0) [RHS<=2]` | #20307 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #19957 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.2, Si<=1.5, Type<=0) [RHS<=2]` | #20250 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21317 `Ca <- (Al<=0.2, Mg<=0.5, Na<=1, Type<=0) [RHS<=2]` | #19958, #20237, #20256, #21107 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19964 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.3, Si<=1.5, Type<=3) [RHS<=2]` | #20255 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20359 `Ca <- (Al<=0.1, Na<=0.2, Si<=0.1, Type<=1) [RHS<=2]` | #19968, #19969, #19970, #20321 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #19971 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.8, Type<=4) [RHS<=2]` | #21211, #21250 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #19981 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=1.5, Type<=4) [RHS<=2]` | #20576 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20618 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #19996, #20340, #20582, #21144 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21475 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.6) [RHS<=2]` | #19998, #20407, #20688, #21457 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20686 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=1.3, Si<=1.5) [RHS<=2]` | #20028, #20033, #20036 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20041 `Ca <- (Al<=0.3, Ba<=0, K<=0.1, Mg<=1.5, Na<=1.1, Si<=1.5) [RHS<=2]` | #20043 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20083 `Ca <- (Al<=0.5, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.5, Si<=1) [RHS<=2]` | #20050, #20082 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20750 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=1.3, Si<=1.3) [RHS<=2]` | #20091, #20092, #20687, #21438, #21443 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20673 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.5, Na<=1.5, Si<=1) [RHS<=2]` | #20094, #20099, #20677 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21439 `Ca <- (Al<=0.5, Ba<=0, K<=0.7, Mg<=0.1, Na<=1) [RHS<=2]` | #20108, #20763, #21453 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20323 `Ca <- (K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=2]` | #20119, #20185, #20325, #20621, #20625, #20626, #20851, #21355, #21356, #21357, #21366, #21427, #21428, #21523, #21539, #21545, #21546, #21547, #21551 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 2 | #20132 `Ca <- (K<=0.2, Mg<=1.5, Na<=1.5, Si<=0.4, Type<=0) [RHS<=2]` | #20134, #20137, #20192, #20193 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20139 `Ca <- (K<=0, Mg<=1.5, Na<=1.5, Si<=0.8, Type<=0) [RHS<=2]` | #20141, #20319, #21116, #21129 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21130 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.5, Na<=0.9, Type<=0) [RHS<=2]` | #20161, #20240, #21110 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20184 `Ca <- (Al<=1.1, K<=1.3, Mg<=1.5, Na<=0.2, Si<=0.4, Type<=4) [RHS<=2]` | #20581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20197 `Ca <- (Al<=1.2, K<=0.5, Mg<=1.5, Na<=0.6, Si<=0.4, Type<=4) [RHS<=2]` | #20273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20201 `Ca <- (Al<=1.3, K<=0.5, Mg<=1.5, Na<=0.8, Si<=0.3, Type<=4) [RHS<=2]` | #20202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21368 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #20203, #20211, #21206, #21535 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21534 `Ca <- (Al<=0.8, K<=1.3, Mg<=0.7, Si<=0.3, Type<=1) [RHS<=2]` | #20205, #20283, #20285, #20287, #20291, #20292, #20293, #20300, #20964, #20977 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20216 `Ca <- (Al<=0.5, K<=1.3, Mg<=0.5, Na<=0.6, Si<=1.5, Type<=3) [RHS<=2]` | #20210, #21208 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #21528 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.4, Si<=0.2, Type<=2) [RHS<=2]` | #20213, #21532, #21550 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20215 `Ca <- (Al<=0.3, K<=1.3, Mg<=1.3, Na<=0.3, Si<=0.7, Type<=4) [RHS<=2]` | #21212, #21248 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20217 `Ca <- (Al<=1.2, K<=1.2, Mg<=1.5, Na<=0.2, Si<=0.6, Type<=4) [RHS<=2]` | #20578, #21245 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20649 `Ca <- (ID<=9, K<=0.4, Mg<=0.2, Na<=1) [RHS<=2]` | #20220, #20267, #21188, #21216, #21230 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #20228 `Ca <- (Al<=1.1, K<=1.1, Mg<=0.2, Na<=1.4, Si<=0.1, Type<=5) [RHS<=2]` | #20229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20230 `Ca <- (Al<=0.5, K<=1.3, Mg<=1.5, Na<=0.3, Si<=0.1, Type<=4) [RHS<=2]` | #20233, #20234, #21192, #21220 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #21115 `Ca <- (Al<=1.3, K<=0.2, Mg<=0.2, Na<=0.3, Type<=4) [RHS<=2]` | #20238 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20241 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.5, Na<=1.5, Si<=1.5, Type<=0) [RHS<=2]` | #20242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20253 `Ca <- (Al<=0.6, K<=1.1, Mg<=0.9, Na<=0.9, Si<=0.8, Type<=0) [RHS<=2]` | #21228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21105 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #20262 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20269 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.6, Type<=4) [RHS<=2]` | #21232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21223 `Ca <- (Al<=1.1, Ba<=0, Mg<=0.7, Na<=1.3, Si<=0.7, Type<=3) [RHS<=2]` | #20275, #21184, #21234, #21235 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20280 `Ca <- (Al<=0.6, K<=0.1, Mg<=1.5, Na<=0.9, Si<=0.8, Type<=0) [RHS<=2]` | #20281 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21526 `Ca <- (Al<=0.8, K<=0.2, Mg<=1.5, Si<=0.3, Type<=1) [RHS<=2]` | #20301, #20857, #20859, #20868 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #21060 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #20327, #20917, #21136, #21313 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21099 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.3, Na<=0.7, Type<=0) [RHS<=2]` | #20328, #21121 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20330 `Ca <- (Al<=0.1, Ba<=1, Mg<=0.3, Na<=1, Type<=3) [RHS<=2]` | #21348 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20331 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.3, Na<=1, Type<=4) [RHS<=2]` | #21350 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20337 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.1, Na<=1, Type<=1) [RHS<=2]` | #21343, #21344 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21068 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #20338, #21122, #21138 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #21069 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #20339, #21123, #21137 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20342 `Ca <- (Al<=1.4, Ba<=0, Mg<=1.5, Na<=0, Type<=2) [RHS<=2]` | #20928 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20343 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Type<=3) [RHS<=2]` | #21131 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20344 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.5, Type<=3) [RHS<=2]` | #21132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21316 `Ca <- (Al<=0, Mg<=0.4, Na<=1.5, Type<=1) [RHS<=2]` | #20345, #21134, #21321, #21325, #21555 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21319 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Type<=4) [RHS<=2]` | #20347 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21061 `Ca <- (K<=1.1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #20348, #20918 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21327 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Type<=4) [RHS<=2]` | #20352, #21098 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20617 `Ca <- (Al<=0.2, Mg<=1.5, Na<=0) [RHS<=2]` | #20356, #20357 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20408 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #20516, #21433, #21434, #21435 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20414 `Ca <- (Ba<=0, K<=0, Mg<=0.2, Na<=1.4) [RHS<=2]` | #20411, #20517, #21442, #21445, #21447 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20519 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #20413, #20518 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #20809 `Ca <- (Al<=0.7, Ba<=0, ID<=10, Mg<=0.4, Na<=1) [RHS<=2]` | #20418, #20421, #20426, #20429, #20430, #20464, #20804, #20808, #21027, #21030, #21301 | sbilanciata × 10; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20431 `Ca <- (ID<=9, K<=0.6, Mg<=1.3, Na<=1.4, Si<=1.3) [RHS<=2]` | #20461 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20641 `Ca <- (ID<=7, K<=1.1, Mg<=1.3, Na<=0.4) [RHS<=2]` | #20432 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20437 `Ca <- (Al<=1.1, ID<=15, K<=0.1, Na<=0.8, Si<=1, Type<=1) [RHS<=2]` | #20607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20505 `Ca <- (Al<=0.2, K<=1.5, Mg<=0.1, Na<=0.6) [RHS<=2]` | #20670, #20672, #21456, #21486 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20506 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #21452, #21454 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20510 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #20511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20555 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #21146, #21476 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21210 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=1.3, Si<=1.5, Type<=1) [RHS<=2]` | #20584, #21213, #21240 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #20592 `Ca <- (Ba<=0, K<=0, Mg<=1.2, Na<=1.4, Si<=1.4, Type<=3) [RHS<=2]` | #21334, #21335 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20616 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #20751, #21499 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20630 `Ca <- (ID<=9, K<=1.3, Mg<=1.5, Na<=0.2) [RHS<=2]` | #21515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20632 `Ca <- (ID<=9, K<=1.1, Mg<=0.1, Na<=0.8) [RHS<=2]` | #20646, #20788, #20795, #20992, #21009, #21010, #21075, #21076, #21084 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20637 `Ca <- (ID<=2, K<=1.1, Mg<=1, Na<=0.8) [RHS<=2]` | #20789 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20638 `Ca <- (ID<=3, K<=1.1, Mg<=1, Na<=0.6) [RHS<=2]` | #20647, #20805 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20648 `Ca <- (ID<=9, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=2]` | #20806, #21091 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21482 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #20679 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20680 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=1.4, Si<=0.2) [RHS<=2]` | #20682, #20699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21480 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #20684 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #20803 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=1.3, Na<=0.3) [RHS<=2]` | #21019 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20813 `Ca <- (Al<=1.1, Ba<=0, ID<=15, Mg<=0.2, Na<=0.5) [RHS<=2]` | #21033, #21092 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #20829 `Ca <- (Al<=0.4, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #20830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21541 `Ca <- (Al<=0.2, K<=0, Mg<=1.5, Si<=1.1, Type<=0) [RHS<=2]` | #20856, #20867 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #20862 `Ca <- (Al<=0.2, Ba<=1, K<=0.4, Mg<=1.5, Si<=0.4, Type<=2) [RHS<=2]` | #20870 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20979 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.3, Si<=0.4, Type<=2) [RHS<=2]` | #20864, #20974 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #20871 `Ca <- (Al<=0.1, Ba<=1, K<=0.5, Mg<=0.7, Si<=1.5, Type<=1) [RHS<=2]` | #20866, #20872, #20873, #21243, #21244, #21257 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #20983 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.7, Si<=0.4, Type<=1) [RHS<=2]` | #20874 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21065 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=0) [RHS<=2]` | #20921, #21333, #21337, #21341 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #20922 `Ca <- (Ba<=0, K<=0.4, Mg<=0.1, Na<=1, Type<=1) [RHS<=2]` | #21340, #21342, #21345 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #20923 `Ca <- (Ba<=1, K<=0.2, Mg<=0.3, Na<=0.2, Type<=4) [RHS<=2]` | #21112, #21114 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #21101 `Ca <- (Al<=1.1, K<=0.2, Mg<=0.3, Na<=0.6, Type<=1) [RHS<=2]` | #20924, #20926, #21102, #21103, #21106, #21119, #21125 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #20925 `Ca <- (Ba<=0, K<=0.4, Mg<=0.3, Na<=0.3, Type<=2) [RHS<=2]` | #21100, #21332, #21336 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #20976 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.3, Type<=3) [RHS<=2]` | #21193, #21205 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21003 `Ca <- (Al<=0.2, ID<=15, K<=0.3, Mg<=1.5, Na<=1) [RHS<=2]` | #21020 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21008 `Ca <- (Al<=1.3, ID<=15, K<=0.2, Mg<=0.2, Na<=1) [RHS<=2]` | #21080, #21462 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #21022 `Ca <- (Al<=0.2, ID<=8, K<=0.6, Mg<=1.5, Na<=1) [RHS<=2]` | #21037 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21026 `Ca <- (Al<=1.3, ID<=15, K<=0.3, Mg<=1.3, Na<=0.5) [RHS<=2]` | #21082, #21093 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21064 `Ca <- (K<=0.1, Mg<=1.5, Na<=0.6, Type<=0) [RHS<=2]` | #21128 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21113 `Ca <- (Al<=1.1, K<=0.1, Mg<=0.2, Na<=0.6, Type<=4) [RHS<=2]` | #21338 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21314 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #21120, #21140 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21166 `Ca <- (Al<=0.2, ID<=15, Mg<=1.3, Na<=0.3, Type<=0) [RHS<=2]` | #21521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21209 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=1.3, Si<=1.3, Type<=5) [RHS<=2]` | #21241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21286 `Ca <- (Ba<=1, ID<=14, K<=0.1, Mg<=1.5, Na<=1.4, Si<=1.1) [RHS<=2]` | #21290 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21360 `Ca <- (Al<=0.2, Mg<=1.3, Si<=0.4, Type<=0) [RHS<=2]` | #21542 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #21362 `Ca <- (Al<=0.1, Mg<=1.3, Si<=1.2, Type<=0) [RHS<=2]` | #21363, #21364, #21544, #21548 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #21379 `Ca <- (Al<=0.2, ID<=15, Mg<=0.9, Si<=0.3) [RHS<=2]` | #21384 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #21533 `Ca <- (Al<=0.2, K<=0.4, Mg<=1.5, Si<=0.3, Type<=2) [RHS<=2]` | #21549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21567 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #21881, #21894, #21900, #22441, #22442, #22443, #22444, #22457, #22458, #22459, #22528, #22690, #22942, #22944, #22945, #23252, #23256, #23766, #23779 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #21568 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #23760 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21570 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #23758 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21573 `Ca <- (Al<=0.4, ID<=5, Mg<=1, Na<=0.3, Si<=0.5) [RHS<=1]` | #21776, #21806, #21823, #21839, #22079, #22168, #22169, #22176, #22182, #22217, #22227, #22232, #23000, #23020, #23154, #23602, #23606, #23611, #23661, #23662, #23664, #23665, #23669, #23675, #23686 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21574 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #21587, #21628, #21629, #22130, #22255, #22317, #22331 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21575 `Ca <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #21583, #21613, #21615, #21618, #22131, #22187, #22190, #22215, #22985 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #21580 `Ca <- (Al<=0.5, ID<=13, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #21582, #21584, #21591, #21614, #21616, #21617, #21621, #21658, #21708, #21746, #21760, #21764, #21766, #21768, #22133, #22174, #22178, #22180, #22191, #22194, #22196, #22206, #22213, #22238, #22242, #22243, #22274, #22280, #22986, #22991, #22992, #23004, #23012, #23015, #23030, #23049, #23050, #23052, #23054, #23055, #23059, #23060, #23061, #23086, #23599 | a parità di distanza, si tiene la prima nell'ordine del file × 26; condizione ridondante × 19 |
| RHS=Ca, soglia 1 | #21581 `Ca <- (Al<=0.4, ID<=13, Mg<=0.9, Na<=0.4, Si<=0.2) [RHS<=1]` | #21590, #21619, #21622, #21624, #21625, #21626, #21664, #21709, #21742, #21749, #21752, #21769, #21771, #22186, #22222, #22278, #22888, #22990, #23057, #23067, #23077, #23091, #23092, #23563 | a parità di distanza, si tiene la prima nell'ordine del file × 14; condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #23131 `Ca <- (Al<=0.3, ID<=9, Na<=0.1, Si<=0.1) [RHS<=1]` | #21585, #21588, #21595, #21602, #21604, #21607, #21627, #21652, #21654, #21660, #21675, #21684, #21685, #21717, #21719, #21720, #21744, #21750, #21754, #21773, #21774, #21956, #22132, #22188, #22229, #22230, #22246, #22254, #22273, #22276, #22279, #22301, #22326, #22529, #22559, #22561, #22571, #22572, #22578, #22585, #22586, #22588, #22781, #22782, #22980, #22981, #23027, #23063, #23075, #23088, #23111, #23113, #23114, #23132, #23133, #23136, #23142, #23388, #23402, #23413, #23578, #23635, #23636, #23681, #23682, #23796, #23802, #23805 | condizione ridondante × 56; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=Ca, soglia 1 | #21586 `Ca <- (Al<=0.1, ID<=15, Mg<=1.3, Na<=0.4, Si<=0.4) [RHS<=1]` | #21592, #22281 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21651 `Ca <- (Al<=0.2, Ba<=0, ID<=10, Mg<=1.3, Si<=0.4) [RHS<=1]` | #21712, #21740, #21747 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21653 `Ca <- (Al<=0.1, Ba<=0, ID<=13, Mg<=1.3, Si<=0.4) [RHS<=1]` | #21665, #21666 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21655 `Ca <- (Al<=0.1, Ba<=0, ID<=9, Mg<=0.9, Si<=1.1) [RHS<=1]` | #21656, #21657, #21673, #22269, #22304, #22333, #22336 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 1 | #21661 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Mg<=0.4, Si<=1.5) [RHS<=1]` | #23496 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21663 `Ca <- (Al<=0.4, Ba<=0, ID<=11, Mg<=1, Si<=0.1) [RHS<=1]` | #21715, #22142, #22277 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23449 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #21679, #21689, #21812, #21813, #21818, #21966, #21967, #21968, #22064, #22083, #22110, #22112, #22113, #22118, #22119, #22120, #22121, #22123, #22124, #22125, #22284, #22341, #22359, #22360, #22361, #22362, #22363, #22366, #22367, #22368, #22369, #22370, #23026, #23053, #23089, #23371, #23372, #23373, #23376, #23382, #23385, #23679, #23684, #23690, #23692, #23693, #23694, #23695, #23696, #23723, #23730, #23731, #23873, #23874, #23875, #23876, #23879, #23880, #23881, #23882 | condizione ridondante × 60 |
| RHS=Ca, soglia 1 | #23180 `Ca <- (ID<=1, K<=0.8, Mg<=0.3, Na<=1.4) [RHS<=1]` | #21692, #21699, #23273, #23286, #23356, #23428, #23443, #23463, #23465, #23688 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #23174 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #21696 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23175 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=1.1) [RHS<=1]` | #21698, #22983, #23177 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22098 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #21703, #23182, #23283, #23359, #23360, #23487 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23176 `Ca <- (ID<=2, K<=0.3, Mg<=0.3, Na<=1.3) [RHS<=1]` | #21706, #21777, #22235, #23187, #23432, #23434, #23441, #23447 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21718 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=1.2, Na<=0.5, Si<=0.9) [RHS<=1]` | #21730, #22148, #22226 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21721 `Ca <- (Al<=0.5, Ba<=0, ID<=15, Mg<=1.3, Na<=0.1, Si<=0.7) [RHS<=1]` | #21731 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23269 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.4, Na<=1) [RHS<=1]` | #21722, #21724, #21725, #21781, #23646, #23647, #23677 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #21723 `Ca <- (Al<=0.2, Ba<=0, ID<=7, Mg<=0.9, Na<=1, Si<=1.5) [RHS<=1]` | #21779, #22153, #22250 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21726 `Ca <- (Al<=0.2, Ba<=0, ID<=15, Mg<=0.9, Na<=0.8, Si<=1.1) [RHS<=1]` | #21728 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23415 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=0.4, Na<=0.3) [RHS<=1]` | #21727, #21780, #22233 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #21772 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Na<=1.5, Si<=0.5) [RHS<=1]` | #22228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21775 `Ca <- (Al<=0.3, Ba<=0, ID<=6, Mg<=1, Na<=1.5, Si<=0.9) [RHS<=1]` | #22231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22908 `Ca <- (K<=0, Mg<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #21785, #21786, #21789, #21969, #21970, #21971, #21972, #21976, #22004, #22040, #22041, #22042, #22044, #22045, #22047, #22053, #22055, #22378, #22383, #22436, #22583, #22599, #22652, #22675, #22685, #22696, #22736, #22744, #22770, #22790, #22819, #22821, #22852, #22857, #22884, #23105, #23296, #23313, #23314, #23315, #23335, #23347, #23349, #23408, #23409, #23534, #23555, #23625, #23627, #23733, #23746, #23750, #23828, #23834, #23848, #23863, #23865, #23867, #23868 | condizione ridondante × 57; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #21805 `Ca <- (ID<=5, K<=1.1, Mg<=1, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #21807, #21824, #22078, #22080, #22081, #22087, #23685 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21808 `Ca <- (ID<=6, K<=0.7, Mg<=0.6, Na<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #21816, #23152, #23687 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23019 `Ca <- (ID<=6, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #21821, #22165, #22216, #22219, #22224, #23155, #23670 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #21825 `Ca <- (ID<=5, K<=1.1, Mg<=0.9, Na<=1.5, Si<=1, Type<=0) [RHS<=1]` | #21829, #22084, #22088 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21827 `Ca <- (ID<=3, K<=0.8, Mg<=0.9, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #22089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21866 `Ca <- (Al<=0, Ba<=1, K<=1.3, Mg<=0.2, Si<=0.7) [RHS<=1]` | #21877, #21878, #22707 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22947 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.5, Si<=0) [RHS<=1]` | #21870, #21875, #21887, #21893, #22392, #22394, #22396, #22397, #22402, #22408, #22410, #22430, #22432, #22465, #22477, #22502, #22513, #22521, #22523, #22604, #22950, #22951, #23477, #23479, #23480 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #21873 `Ca <- (Al<=0.7, Ba<=1, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1]` | #22385, #22389, #22425, #22600, #22602, #22603, #22693, #22694, #22722 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21874 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=1, Si<=0.8) [RHS<=1]` | #22595, #22703 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #21880 `Ca <- (Al<=0, Ba<=1, K<=0.5, Mg<=0.4, Si<=1.5) [RHS<=1]` | #21895, #23209, #23743, #23754 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23262 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.1, Si<=0.7) [RHS<=1]` | #21882 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21883 `Ca <- (Al<=0, Ba<=1, K<=0.1, Mg<=1.3, Si<=0.9) [RHS<=1]` | #21886, #21897, #21902, #22605, #22635, #22708, #22714 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #21884 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #22610 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23265 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #21889, #22418, #22419, #22467, #22480, #22498, #22647, #22717, #23240, #23245 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #21890 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1]` | #22462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22421 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.7, Na<=0.7, Si<=0.2) [RHS<=1]` | #21891, #21892, #22423, #22427, #22617, #22618 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23264 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0) [RHS<=1]` | #21898, #22440, #22519, #22525, #22527, #22539, #23201, #23202, #23247, #23776, #23777, #23778, #23784, #23785, #23797 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #22946 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #21899, #22424, #22429, #22439, #22456, #22466, #22474, #22486, #22509, #22510, #22514, #22535, #22619, #22627, #22646, #22695, #22699, #22706, #23218, #23246, #23260 | condizione ridondante × 20; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #21901 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=1, Si<=0.3) [RHS<=1]` | #22710 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #21978 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.4, Type<=3) [RHS<=1]` | #21979, #22002 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22789 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.2, Type<=3) [RHS<=1]` | #21980, #22003, #22791 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21981 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.1, Na<=0.5, Si<=1.5, Type<=1) [RHS<=1]` | #21982 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21984 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.6, Na<=0.7, Si<=0.9, Type<=1) [RHS<=1]` | #21996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21987 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=1.2, Na<=1.5, Si<=0.9, Type<=1) [RHS<=1]` | #21997 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #21989 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.8, Na<=1.5, Si<=0.6, Type<=2) [RHS<=1]` | #21988, #21990 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22879 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Na<=0.7, Si<=1.3, Type<=0) [RHS<=1]` | #21994 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23523 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.5, Si<=1.5, Type<=4) [RHS<=1]` | #21998 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23632 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=0.3, Na<=1, Type<=2) [RHS<=1]` | #21999 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23330 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.4, Si<=1.5, Type<=2) [RHS<=1]` | #22000 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23628 `Ca <- (Al<=0.4, Ba<=0, K<=0, Mg<=0.4, Na<=1.5, Type<=1) [RHS<=1]` | #22001 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23328 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Si<=0.3, Type<=2) [RHS<=1]` | #22005, #23329 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22591 `Ca <- (Al<=0.2, Mg<=1.2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #22006, #22779, #22886, #22904 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23327 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=1.1, Si<=0.7, Type<=2) [RHS<=1]` | #22008, #23549 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23412 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Si<=0.1, Type<=2) [RHS<=1]` | #22009, #22850, #22889, #23564, #23861 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22909 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #22013, #22014, #22015, #22020, #22579, #22584, #22735, #22752, #22753, #22765, #22856, #22858, #22911, #22912, #23554 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22024 `Ca <- (Ba<=0, K<=0, Mg<=1.5, Na<=0.3, Si<=0.6) [RHS<=1]` | #22601 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22025 `Ca <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=1]` | #22030, #22499, #22620, #22622, #22641, #22653, #22670, #22673, #22677, #22681, #22705, #23740, #23748 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #23101 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #22026, #22027, #22372, #22379, #22388, #22412, #22496, #22497, #22632, #22662, #23744, #23745 | condizione ridondante × 12 |
| RHS=Ca, soglia 1 | #22146 `Ca <- (Al<=0.2, ID<=15, K<=1.3, Mg<=1.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #22160, #22175, #22208, #22212, #23678 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22154 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0.9, Na<=0.7, Si<=1.3) [RHS<=1]` | #22155, #22158 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23430 `Ca <- (Al<=0.2, ID<=10, K<=1.3, Mg<=0.4, Na<=1) [RHS<=1]` | #22157 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22977 `Ca <- (ID<=7, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #22221, #23614, #23656, #23657 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #23421 `Ca <- (Al<=0.5, ID<=15, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #22237, #23516 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23416 `Ca <- (Al<=0.2, ID<=11, K<=1.3, Mg<=0.4, Na<=0.5) [RHS<=1]` | #22251, #22252 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22270 `Ca <- (Al<=0.1, ID<=10, K<=1.3, Mg<=0.6, Si<=1.5) [RHS<=1]` | #22271, #22272, #22337 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22349 `Ca <- (Al<=0.1, ID<=11, K<=1.3, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #22350, #23157, #23366 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22353 `Ca <- (Al<=0.1, ID<=15, K<=0.5, Mg<=0.8, Si<=1.5, Type<=0) [RHS<=1]` | #22354, #22355, #22357, #22358, #23367, #23368, #23370 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 1 | #22373 `Ca <- (Al<=0.3, K<=1.3, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #23194 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22948 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | #22374, #22420, #22478, #22484, #22503, #22506, #22532, #22533, #22615, #23238, #23292, #23302 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22380 `Ca <- (Al<=0.5, K<=0, Mg<=1.5, Na<=0.7, Si<=0.2) [RHS<=1]` | #22384, #22593, #22596, #22638 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22938 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #22381, #22382, #22391, #22398, #22450, #22487, #22489, #22505, #22536, #22594, #22949, #23293 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22386 `Ca <- (Al<=0.5, K<=0, Mg<=1.5, Na<=0.4, Si<=0.5) [RHS<=1]` | #22700 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22409 `Ca <- (Al<=0.4, K<=0.5, Mg<=1, Na<=0.7, Si<=0.1) [RHS<=1]` | #22437, #22438, #22481, #22501, #22512, #23211, #23216, #23217, #23232, #23243 | sbilanciata × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22411 `Ca <- (Al<=0.7, K<=0.2, Mg<=1.3, Na<=0.1, Si<=0.4) [RHS<=1]` | #22611 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23786 `Ca <- (Al<=0.1, Mg<=1, Na<=0.1, Si<=0.5) [RHS<=1]` | #22414, #23197, #23221, #23244 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #22415 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.2, Na<=0.2, Si<=0.5) [RHS<=1]` | #22416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22417 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.5, Na<=0.2, Si<=0.1) [RHS<=1]` | #22612 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22422 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #22426, #22463, #22508 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22937 `Ca <- (Al<=0.2, K<=0.1, Mg<=1, Si<=0.2) [RHS<=1]` | #22428, #22540, #22952, #23198 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22434 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #22447, #22702 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22435 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #22626, #22712 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22445 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #23215 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22446 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #22449, #22636 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22448 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.5, Si<=0.3) [RHS<=1]` | #23219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22453 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22452, #22637, #22880, #23233, #23547 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #23772 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=1]` | #22454 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23767 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #22455, #22526, #22723 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22464 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #22665 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22468 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #22613, #22614, #22666 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22469 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #22475, #23235 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22472 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #23231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23259 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #22473, #22479, #23234 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22491 `Ca <- (Al<=0.3, K<=1, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #23228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22515 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #22616 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22516 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=1]` | #22537, #23251 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22530 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.2, Si<=0.4) [RHS<=1]` | #23229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22531 `Ca <- (Al<=0.4, K<=1.3, Mg<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #22534, #23254 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22543 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.1, Si<=0.5, Type<=2) [RHS<=1]` | #23543, #23544 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22555 `Ca <- (Al<=0.2, Mg<=1.5, Na<=0.2, Si<=0.1, Type<=3) [RHS<=1]` | #22576, #22898, #23042, #23066, #23079, #23342, #23394, #23403, #23568, #23818 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22565 `Ca <- (Al<=0.3, Mg<=0.9, Na<=0.1, Si<=0.5, Type<=4) [RHS<=1]` | #22589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22567 `Ca <- (Al<=0.3, Mg<=1.3, Na<=0.1, Si<=0.4, Type<=3) [RHS<=1]` | #22577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22574 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.5, Si<=0.2, Type<=3) [RHS<=1]` | #22907 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22587 `Ca <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.5, Type<=4) [RHS<=1]` | #22827 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22597 `Ca <- (Al<=0.3, Ba<=1, K<=0.1, Mg<=0.9, Na<=1.5, Si<=0.3) [RHS<=1]` | #22715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22598 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=0.9, Na<=1.5, Si<=0.6) [RHS<=1]` | #22655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22607 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.2, Na<=1.5, Si<=0.9) [RHS<=1]` | #22634, #22654 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23222 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.3, Si<=0.8) [RHS<=1]` | #22608, #22629, #22639 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #23200 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=1.5, Si<=0.7) [RHS<=1]` | #22609, #22718, #22720, #23214 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22623 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.5, Na<=1.5, Si<=1.4) [RHS<=1]` | #22631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22648 `Ca <- (Al<=1.3, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.4, Si<=0.4) [RHS<=1]` | #22624, #22698 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22650 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #22625, #22643, #22661, #22691 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #22713 `Ca <- (Al<=0.5, Ba<=0, K<=0.1, Mg<=0.9, Na<=1.2, Si<=0.6) [RHS<=1]` | #22628, #22642, #22680, #22697 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #23210 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.5, Si<=1.1) [RHS<=1]` | #22630 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22640 `Ca <- (Al<=1.2, Ba<=0, K<=0.1, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=1]` | #22649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23248 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=1.4, Si<=0.7) [RHS<=1]` | #22645, #22679 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #22656 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0, Na<=1.5, Si<=0.8) [RHS<=1]` | #22663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23227 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.6) [RHS<=1]` | #22657 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23226 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #22658 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22682 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.5, Si<=0.5) [RHS<=1]` | #22660, #22676 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #22668 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.9) [RHS<=1]` | #22664, #22689 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22672 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.2, Si<=0.8) [RHS<=1]` | #22669, #22671, #22674, #22684 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #22678 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.7) [RHS<=1]` | #22704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22686 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.6, Na<=1.5, Si<=0.9) [RHS<=1]` | #22701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23736 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #22687 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23206 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Na<=1.5, Si<=0.8) [RHS<=1]` | #22688 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23193 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #22709 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22716 `Ca <- (Al<=0.3, Ba<=0, K<=0, Mg<=1.5, Na<=1.3, Si<=0.6) [RHS<=1]` | #22721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23755 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=0.2, Na<=1) [RHS<=1]` | #22719 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23452 `Ca <- (K<=0, Mg<=0.2, Na<=1.5, Type<=0) [RHS<=1]` | #22727, #22730, #22743, #22795, #22897, #22903, #23453, #23467, #23626 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22771 `Ca <- (K<=0.1, Mg<=0.7, Na<=1.3, Si<=1.2, Type<=0) [RHS<=1]` | #22728, #22742, #22766, #22772, #22873, #22877, #22899, #22900, #22901, #22902 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #22729 `Ca <- (K<=0.1, Mg<=1.1, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #22785, #22845, #22866, #22882, #22895 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #23455 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #22732, #22737, #23471 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22738 `Ca <- (K<=0.1, Mg<=1.1, Na<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22896 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22739 `Ca <- (K<=0.1, Mg<=1.3, Na<=1.5, Si<=0.4, Type<=0) [RHS<=1]` | #22754, #22764, #22787, #22847, #22881, #23550 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22740 `Ca <- (K<=0.2, Mg<=0.1, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #22878 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22761 `Ca <- (K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #22767, #22870, #22874 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22768 `Ca <- (K<=0.2, Mg<=1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #22871, #22872, #22876 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #22784 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.3, Na<=0.2, Si<=0.8, Type<=0) [RHS<=1]` | #22841, #22846, #23545 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22786 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.3, Na<=1.5, Si<=0.6, Type<=0) [RHS<=1]` | #22843, #22844, #22885, #23517, #23552 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22788 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #22834, #22864, #23520 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #22793 `Ca <- (Al<=0.3, K<=0.2, Mg<=0.9, Na<=1.5, Si<=1.5, Type<=0) [RHS<=1]` | #22794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23405 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1.1, Type<=0) [RHS<=1]` | #22796, #22797, #22799, #22800, #22802, #22804, #22805, #22806, #22807, #22808, #22838, #23404, #23406, #23475, #23525, #23527, #23528, #23530, #23542, #23826, #23835, #23837, #23840, #23841, #23844 | condizione ridondante × 16; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #22917 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #22801, #23473, #23524, #23567 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22918 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Na<=1, Type<=0) [RHS<=1]` | #22809, #23397, #23407, #23474, #23823, #23832, #23856 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22811 `Ca <- (Al<=0.2, K<=0.1, Mg<=1.2, Na<=0.8, Si<=0.8, Type<=0) [RHS<=1]` | #22830, #22831 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22812 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.8, Type<=0) [RHS<=1]` | #23531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22814 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.2, Na<=0.4, Si<=0.6, Type<=0) [RHS<=1]` | #22813, #22815, #23532 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #22820 `Ca <- (Al<=0.3, K<=1.3, Mg<=1, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #23535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22825 `Ca <- (Al<=0.2, K<=1.3, Mg<=1, Na<=0.4, Si<=0.4, Type<=4) [RHS<=1]` | #22826 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22829 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.2, Na<=0.5, Si<=0.4, Type<=3) [RHS<=1]` | #23537 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22835 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.9, Na<=0.2, Si<=1.5, Type<=0) [RHS<=1]` | #22837, #23538 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #22836 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.2, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #23521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22839 `Ca <- (Al<=0.3, K<=1.3, Mg<=1, Na<=0.3, Si<=0.2, Type<=4) [RHS<=1]` | #23546 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22840 `Ca <- (Al<=0.4, K<=0.5, Mg<=1, Na<=1.3, Si<=0.1, Type<=2) [RHS<=1]` | #22887, #22890, #22891, #23548, #23562, #23565 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #23857 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.2, Si<=0.1, Type<=1) [RHS<=1]` | #22851, #23862, #23869, #23870 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22863 `Ca <- (Al<=0.2, K<=1.3, Mg<=1.3, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #23557 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22893 `Ca <- (Al<=0.1, K<=1.3, Mg<=0.9, Na<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #23566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #22923 `Ca <- (Al<=0.4, Na<=0, Si<=0.2, Type<=1) [RHS<=1]` | #22928, #23250 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #22958 `Ca <- (Ba<=1, ID<=5, K<=1.1, Mg<=0.9, Na<=1, Si<=1.1, Type<=0) [RHS<=1]` | #23164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23765 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #23190, #23759 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23261 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=1) [RHS<=1]` | #23199, #23212 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #23781 `Ca <- (Al<=0.4, Mg<=1.4, Na<=0, Si<=0.5) [RHS<=1]` | #23204, #23782 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23213 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.9, Na<=0.7, Si<=0.6) [RHS<=1]` | #23223 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23318 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.7, Si<=0.4, Type<=3) [RHS<=1]` | #23320, #23345 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23842 `Ca <- (Al<=0.2, K<=0, Mg<=1.1, Si<=1.1, Type<=0) [RHS<=1]` | #23324, #23325, #23326, #23333, #23843 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23331 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.5, Si<=1.4, Type<=2) [RHS<=1]` | #23332 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23819 `Ca <- (Al<=0.2, K<=0.4, Mg<=1.2, Si<=0.2, Type<=2) [RHS<=1]` | #23346 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #23410 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #23852, #23854 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #23411 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #23845, #23846, #23855 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23497 `Ca <- (Al<=0.1, Ba<=1, ID<=15, K<=0.4, Mg<=0.7, Si<=1.5) [RHS<=1]` | #23498, #23499, #23508 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #23739 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #23749 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #23747 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #23761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #24507 `Ba <- (RI<=1.5) [RHS<=3]` | #24502, #24503, #24504, #24505, #24506, #24508, #24510 | sbilanciata × 7 |
| RHS=Ba, soglia 2 | #24841 `Ba <- (ID<=15, K<=0.5, Na<=0.6) [RHS<=2]` | #24511, #24512, #24957 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24513 `Ba <- (Al<=0.2, Na<=1, Si<=0.1) [RHS<=2]` | #24546, #24564 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24815 `Ba <- (Si<=0, Type<=1) [RHS<=2]` | #24514, #24658, #24867, #24917 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24951 `Ba <- (Al<=0.1, Na<=0.4) [RHS<=2]` | #24515 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24517 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #24598, #24642, #24856 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24806 `Ba <- (K<=1.2, Na<=0) [RHS<=2]` | #24518, #24624, #24659, #24722, #24821, #24845, #24866, #24895, #24938, #24941 | condizione ridondante × 10 |
| RHS=Ba, soglia 2 | #24519 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #24618, #24744 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24931 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #24523, #24524, #24525, #24530, #24531, #24533, #24534, #24627, #24678, #24690, #24691, #24731, #24740, #24789, #24790, #24819, #24837, #24843, #24848, #24868, #24870, #24886, #24887, #24893, #24897, #24898, #24908, #24910, #24911, #24934 | condizione ridondante × 21; sbilanciata × 9 |
| RHS=Ba, soglia 2 | #24635 `Ba <- (Al<=0.1, Mg<=0.7, Type<=1) [RHS<=2]` | #24529, #24706, #24885, #24958 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #24807 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #24532, #24601, #24603, #24606, #24787, #24808, #24817, #24820 | condizione ridondante × 8 |
| RHS=Ba, soglia 2 | #24625 `Ba <- (Ca<=2, K<=0.1, Type<=2) [RHS<=2]` | #24536, #24537, #24604, #24809, #24822, #24823, #24850, #24891 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24901 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #24538, #24689 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24539 `Ba <- (Al<=1.3, Na<=0.4, Type<=0) [RHS<=2]` | #24851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24540 `Ba <- (Al<=0.1, Na<=1.5, Type<=0) [RHS<=2]` | #24637, #24932 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #24541 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #24899 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24542 `Ba <- (Al<=0, Na<=1.5, Type<=1) [RHS<=2]` | #24547, #24636, #24930 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 2 | #24543 `Ba <- (Al<=0, Na<=1.4, Type<=4) [RHS<=2]` | #24680, #24732, #24739, #24857, #24888, #24909, #24933 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #24544 `Ba <- (Al<=0.5, Si<=1.5, Type<=0) [RHS<=2]` | #24640, #24641, #24905 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24545 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #24720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24810 `Ba <- (K<=0.5, Mg<=1.5, Na<=0.6) [RHS<=2]` | #24549, #24553, #24561, #24574, #24587, #24595, #24605, #24669, #24688, #24692, #24693, #24694, #24696, #24717, #24775, #24780, #24825, #24865, #24906, #24907, #24913 | condizione ridondante × 20; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24726 `Ba <- (Ca<=2, Mg<=1.5, Si<=1.3) [RHS<=2]` | #24550, #24552, #24588, #24629, #24630, #24631, #24677, #24765, #24766, #24829, #24830, #24834, #24836, #24864, #24873, #24875, #24878, #24880, #24881 | condizione ridondante × 19 |
| RHS=Ba, soglia 2 | #24551 `Ba <- (Ca<=3, Mg<=1.5, Na<=1.5, Si<=0.3) [RHS<=2]` | #24681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24554 `Ba <- (Ca<=0, Na<=0.6) [RHS<=2]` | #24946 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24655 `Ba <- (K<=1.2, Na<=0.4, Si<=0.5) [RHS<=2]` | #24555, #24756, #24940 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24653 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #24556, #24718, #24781 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24654 `Ba <- (K<=0.7, Na<=0.9, Si<=0.5) [RHS<=2]` | #24557, #24558 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24562 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #24623, #24752 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24699 `Ba <- (Al<=0.3, K<=1.3, Si<=1.5, Type<=1) [RHS<=2]` | #24566, #24582 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24701 `Ba <- (Al<=0.2, K<=0.7, Si<=0.9, Type<=4) [RHS<=2]` | #24567, #24612, #24745, #24749 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24571 `Ba <- (Al<=0.5, K<=1.3, Na<=1, Si<=0.5, Type<=3) [RHS<=2]` | #24568, #24670 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24921 `Ba <- (K<=0.4, Mg<=1.5, Si<=0.9) [RHS<=2]` | #24569, #24647, #24703, #24882, #24959 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #24710 `Ba <- (Al<=0.6, K<=0.7, Si<=1.5, Type<=1) [RHS<=2]` | #24570 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24922 `Ba <- (K<=0.3, Mg<=1.5, Si<=1.5) [RHS<=2]` | #24572, #24581, #24614, #24645, #24661, #24683, #24791, #24794, #24832, #24853, #24860 | condizione ridondante × 11 |
| RHS=Ba, soglia 2 | #24712 `Ba <- (Al<=0.1, K<=0.7, Si<=0.9, Type<=4) [RHS<=2]` | #24573 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24778 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #24575, #24576, #24607, #24768 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24915 `Ba <- (Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #24577, #24715, #24735, #24770, #24772 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24708 `Ba <- (Al<=0.6, K<=0.7, Si<=0.6, Type<=4) [RHS<=2]` | #24578, #24590, #24664 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24579 `Ba <- (Al<=0.2, K<=0.8, Na<=1.1, Si<=0.8, Type<=4) [RHS<=2]` | #24662, #24792 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24663 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #24580, #24589, #24793, #24795, #24796 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24584 `Ba <- (Al<=0.4, K<=0.7, Na<=1.4, Si<=1.5, Type<=4) [RHS<=2]` | #24585 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24835 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.3, Si<=1.5) [RHS<=2]` | #24586, #24695, #24779, #24877 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24591 `Ba <- (Al<=0.6, K<=1.3, Na<=1.5, Si<=0.1, Type<=4) [RHS<=2]` | #24596, #24597, #24665, #24668 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #24855 `Ba <- (Al<=0.6, Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #24592, #24700 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24593 `Ba <- (Al<=0.4, K<=0.8, Na<=1.1, Si<=0.4, Type<=4) [RHS<=2]` | #24666 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24858 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #24594, #24667, #24676 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24760 `Ba <- (Al<=0.6, K<=0.8, Na<=0.9, Si<=0.2) [RHS<=2]` | #24599, #24673 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24759 `Ba <- (Al<=0.5, K<=0.8, Na<=1, Si<=0.1) [RHS<=2]` | #24600, #24709, #24757, #24854 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24786 `Ba <- (Ca<=4, Mg<=1.5, Na<=0.1) [RHS<=2]` | #24602, #24611, #24728, #24774 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24800 `Ba <- (K<=0.3, Si<=1.5, Type<=4) [RHS<=2]` | #24608, #24656, #24773, #24945 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24802 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #24609, #24771, #24919 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24725 `Ba <- (Ca<=3, Mg<=1.5, Si<=0.2) [RHS<=2]` | #24610, #24644, #24920 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24833 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.5, Si<=1) [RHS<=2]` | #24613 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24929 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=1.5) [RHS<=2]` | #24616, #24674, #24847, #24861, #24903, #24935 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24617 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #24649, #24671, #24742 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24743 `Ba <- (Al<=0.2, K<=1.3, Na<=1, Si<=0.2) [RHS<=2]` | #24619, #24747 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24620 `Ba <- (Al<=0.4, Ca<=2, Na<=0.8, Si<=0.3) [RHS<=2]` | #24650, #24761 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24621 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #24755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24754 `Ba <- (Al<=0.2, K<=0.8, Na<=0.8, Si<=0.7) [RHS<=2]` | #24622, #24751, #24753 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #24764 `Ba <- (K<=0, Mg<=1.5) [RHS<=2]` | #24626 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24827 `Ba <- (K<=1.2, Mg<=1.5, Na<=1, Si<=0.5) [RHS<=2]` | #24628, #24849 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24943 `Ba <- (ID<=15, Na<=1.5, Si<=1.5) [RHS<=2]` | #24632, #24713, #24811, #24923 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24798 `Ba <- (K<=1.3, Si<=0.2, Type<=1) [RHS<=2]` | #24638 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24801 `Ba <- (K<=0.4, Si<=1.3, Type<=1) [RHS<=2]` | #24639, #24698, #24711 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24826 `Ba <- (K<=1.2, Mg<=1.5, Na<=0.9, Si<=0.6) [RHS<=2]` | #24646, #24702, #24874 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24651 `Ba <- (K<=1.3, Na<=0.4, Si<=0.1) [RHS<=2]` | #24863, #24937 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24652 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #24783, #24947 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24657 `Ba <- (K<=0.6, Na<=1.5, Si<=0.5) [RHS<=2]` | #24948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24916 `Ba <- (Ca<=1, Si<=1.3, Type<=4) [RHS<=2]` | #24675, #24679, #24862 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24928 `Ba <- (Al<=0.2, Mg<=1.5, Na<=1, Si<=0.3) [RHS<=2]` | #24682, #24904 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24685 `Ba <- (Al<=0.2, K<=0, Type<=2) [RHS<=2]` | #24872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24686 `Ba <- (Al<=0.6, ID<=15, K<=0) [RHS<=2]` | #24925 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24788 `Ba <- (Ca<=1, Mg<=1.5, Na<=0.4) [RHS<=2]` | #24697, #24824, #24912 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #24741 `Ba <- (Al<=0.2, K<=0.6, Na<=1.4, Si<=1.5) [RHS<=2]` | #24705, #24746, #24748, #24846 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #24707 `Ba <- (Al<=0.4, K<=0.8, Si<=0.1, Type<=4) [RHS<=2]` | #24762, #24859 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24784 `Ba <- (K<=0.7, Na<=1.3, Si<=1.5, Type<=4) [RHS<=2]` | #24714, #24716, #24767, #24776 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24719 `Ba <- (Na<=0.9, Si<=1.5, Type<=0) [RHS<=2]` | #24902, #24918 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #24721 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #24936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24724 `Ba <- (Ca<=0, Si<=1.3) [RHS<=2]` | #24942 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24729 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.6) [RHS<=2]` | #24734, #24738, #24750, #24844, #24884, #24894 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #24733 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.3) [RHS<=2]` | #24896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24840 `Ba <- (ID<=15, K<=0.1, Na<=1.4) [RHS<=2]` | #24736, #24785, #24812, #24818, #24852 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24737 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #24883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24763 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #24842, #24892, #24926 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24799 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #24769 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24949 `Ba <- (Ca<=1, K<=0.7, Si<=0.1) [RHS<=2]` | #24777 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24803 `Ba <- (K<=0.7, Si<=0.2, Type<=4) [RHS<=2]` | #24782 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24831 `Ba <- (K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.9) [RHS<=2]` | #24828, #24876, #24879 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #24838 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.5) [RHS<=2]` | #24871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #24900 `Ba <- (Al<=0.4, K<=0.1, Na<=1.5) [RHS<=2]` | #24890 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #24954 `Ba <- (K<=0.1, Si<=1.5) [RHS<=2]` | #24956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24961 `Ba <- (Al<=0.7, ID<=15, Na<=0) [RHS<=1]` | #25017, #25094, #25453, #25611, #25777, #25920 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #24963 `Ba <- (Al<=0.1, ID<=3, Na<=1.5) [RHS<=1]` | #25150, #25497, #25612, #25712 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24964 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #25740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25816 `Ba <- (Al<=0.4, Mg<=1, Na<=0.6, Type<=0) [RHS<=1]` | #24966 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25023 `Ba <- (Al<=0.7, K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #24967, #25077, #25085, #25125, #25636, #25725, #25788, #25927, #25929 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25632 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #24968, #25011, #25012, #25048, #25269 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25626 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.4, Type<=2) [RHS<=1]` | #24969, #25119, #25627, #25702 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25254 `Ba <- (Ca<=2, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #24970, #25468, #25569 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25483 `Ba <- (Al<=0.4, ID<=11, Na<=0.5, Si<=0.9) [RHS<=1]` | #24971, #25100, #25107, #25108, #25239, #25473, #25481, #25878, #25881 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25487 `Ba <- (Al<=0.7, ID<=15, Na<=0.1, Si<=1) [RHS<=1]` | #24972 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25146 `Ba <- (Al<=0.4, ID<=15, Si<=0.5, Type<=0) [RHS<=1]` | #24973 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25488 `Ba <- (Al<=0.8, ID<=6, Na<=0.4, Si<=1.4) [RHS<=1]` | #24974, #25115, #25248 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25113 `Ba <- (Al<=0.8, ID<=7, Mg<=1.4, Na<=0.1) [RHS<=1]` | #24975, #25489 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #24978 `Ba <- (Al<=0.7, ID<=15, K<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #24976, #25716 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25260 `Ba <- (Ca<=2, ID<=15, Na<=0.5, Si<=0.3) [RHS<=1]` | #24977, #25062, #25147, #25158, #25475 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25630 `Ba <- (ID<=15, K<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #24979, #24980, #25145, #25157, #25715, #25739, #25840 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #24983 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #25377, #25605, #25735, #25915 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #24985 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #25548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25747 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #24990, #25068, #25117, #25244, #25249, #25262, #25291, #25490, #25493, #25544, #25554, #25700, #25776 | condizione ridondante × 13 |
| RHS=Ba, soglia 1 | #24991 `Ba <- (Ca<=1, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #24996, #25069, #25111, #25118, #25245, #25264, #25292, #25423, #25479, #25538, #25617, #25694, #25699, #25887 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #24992 `Ba <- (Ca<=2, ID<=15, Mg<=0.7, Na<=0.2) [RHS<=1]` | #25104, #25696 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25748 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #24993, #25258, #25543, #25567, #25614, #25692, #25807, #25880 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #24994 `Ba <- (Ca<=1, ID<=15, Mg<=0.7, Na<=0.4) [RHS<=1]` | #25010, #25420, #25687, #25691, #25695 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25741 `Ba <- (ID<=4, K<=1.3, Na<=0.2) [RHS<=1]` | #24995 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25097 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #24997, #25076, #25082, #25126, #25127, #25285, #25516, #25517, #25600, #25603, #25720, #25726, #25728 | condizione ridondante × 13 |
| RHS=Ba, soglia 1 | #25184 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #24998, #24999, #25000, #25001, #25002, #25033, #25057, #25120, #25123, #25196, #25197, #25198, #25203, #25209, #25212, #25214, #25218, #25219, #25220, #25221, #25223, #25224, #25317, #25318, #25319, #25332, #25333, #25338, #25339, #25340, #25341, #25347, #25350, #25351, #25352, #25353, #25355, #25356, #25359, #25360, #25361, #25362, #25363, #25364, #25381, #25383, #25385, #25387, #25389, #25391, #25394, #25396, #25399, #25403, #25408, #25411, #25413, #25415, #25430, #25434, #25437, #25449, #25451, #25594, #25595, #25623, #25765, #25766, #25767, #25768, #25770, #25771, #25773, #25813, #25844, #25892 | condizione ridondante × 71; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 1 | #25797 `Ba <- (Ca<=1, ID<=11, K<=0.1) [RHS<=1]` | #25003, #25071, #25421, #25456, #25457, #25540, #25619, #25681, #25860, #25862 | condizione ridondante × 10 |
| RHS=Ba, soglia 1 | #25513 `Ba <- (Al<=0.1, Ca<=1, ID<=15, Si<=1.5) [RHS<=1]` | #25004, #25149, #25369, #25863, #25884 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25512 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Si<=1.5) [RHS<=1]` | #25005, #25368, #25864 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25616 `Ba <- (Al<=1.2, ID<=11, K<=0.6, Na<=0.5) [RHS<=1]` | #25006, #25008, #25009, #25134, #25422, #25530, #25542, #25545, #25566, #25618, #25678, #25688, #25693, #25697, #25698, #25885 | condizione ridondante × 13; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25875 `Ba <- (Al<=0.6, ID<=10, K<=1.3, Si<=0.9) [RHS<=1]` | #25007, #25060, #25565, #25690 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25179 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.7, Na<=0.4, Si<=0.5) [RHS<=1]` | #25016, #25174, #25175, #25308 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25019 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #25083 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25299 `Ba <- (Al<=0.1, Mg<=1.4, Type<=0) [RHS<=1]` | #25020, #25817, #25820, #25832, #25926 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25730 `Ba <- (Ca<=1, K<=0.7, Na<=0.4, Type<=0) [RHS<=1]` | #25021, #25080, #25283, #25602, #25625, #25724 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25022 `Ba <- (Al<=0.8, K<=0.1, Na<=1.5, Type<=0) [RHS<=1]` | #25825 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25682 `Ba <- (K<=0.3, Si<=1.5, Type<=0) [RHS<=1]` | #25024, #25096, #25185, #25274, #25282, #25290, #25466, #25604, #25609, #25733, #25774, #25827, #25932, #25943 | condizione ridondante × 11; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25711 `Ba <- (Al<=0.6, ID<=15, Si<=0.2) [RHS<=1]` | #25025, #25133, #25152, #25505, #25686, #25869, #25870 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #25559 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #25026 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25027 `Ba <- (ID<=9, K<=0.4, Mg<=0.3, Si<=1.5) [RHS<=1]` | #25426, #25427 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25889 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #25028, #25161, #25301, #25897 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25583 `Ba <- (Al<=0.7, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #25030, #25054, #25086, #25091, #25092, #25315, #25444, #25524, #25792, #25793 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25534 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #25031, #25035, #25320, #25448 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25533 `Ba <- (Ca<=2, Mg<=1.5, Si<=0.1) [RHS<=1]` | #25032, #25167, #25182, #25900, #25902 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25034 `Ba <- (Ca<=2, Mg<=0.7, Na<=0.2, Si<=0.5) [RHS<=1]` | #25178 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25535 `Ba <- (Ca<=0, Mg<=1.5, Si<=1.3) [RHS<=1]` | #25036, #25521, #25848 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25536 `Ba <- (Ca<=1, Mg<=0.1, Si<=1.3) [RHS<=1]` | #25038 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25931 `Ba <- (Al<=0.7, K<=0.6, Mg<=1.5, Si<=1.3, Type<=0) [RHS<=1]` | #25039, #25041, #25142, #25143, #25144, #25930, #25933, #25941 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25833 `Ba <- (Al<=0.3, Mg<=1, Si<=1.5, Type<=0) [RHS<=1]` | #25040, #25461, #25824 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25321 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=1.5) [RHS<=1]` | #25042, #25043, #25635, #25814 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25044 `Ba <- (Al<=0.8, Ca<=3, Mg<=1.5, Si<=0.1, Type<=1) [RHS<=1]` | #25939, #25940 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25546 `Ba <- (Al<=0.7, Mg<=0.7, Na<=0) [RHS<=1]` | #25047, #25173, #25454, #25621, #25729 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25891 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #25049, #25078, #25081, #25225, #25300, #25354, #25582, #25587, #25589 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #25795 `Ba <- (Ca<=1, Na<=0.6, Si<=0.3, Type<=4) [RHS<=1]` | #25050, #25527 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25051 `Ba <- (Ca<=1, K<=0.3, Na<=1, Si<=0.2) [RHS<=1]` | #25052, #25335, #25523, #25574 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25551 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #25053, #25056, #25165, #25324, #25465, #25573, #25752, #25753, #25918, #25938 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25055 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #25177, #25575 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25102 `Ba <- (Al<=0.7, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=1]` | #25059, #25103, #25233, #25470, #25492, #25689, #25775, #25879 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25256 `Ba <- (Ca<=1, ID<=15, Na<=0.6, Si<=0.4) [RHS<=1]` | #25061, #25063 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25506 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.5) [RHS<=1]` | #25064, #25236, #25251, #25871 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25873 `Ba <- (Al<=0.7, ID<=10, K<=0.5, Si<=1.5) [RHS<=1]` | #25065, #25066, #25067, #25128, #25872 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25261 `Ba <- (Ca<=1, ID<=15, Na<=0.8, Si<=0.2) [RHS<=1]` | #25070, #25531, #25804 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25937 `Ba <- (Al<=1, K<=0.8, Mg<=0.3, Si<=1.3, Type<=0) [RHS<=1]` | #25072, #25279, #25280, #25284, #25287, #25302, #25304, #25306, #25309, #25935 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25890 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #25073, #25188, #25190, #25584 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25830 `Ba <- (Al<=0.6, Mg<=1.5, Si<=0.3, Type<=0) [RHS<=1]` | #25074, #25229, #25230, #25928 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25590 `Ba <- (Al<=1.3, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #25075, #25087, #25093, #25166, #25176, #25181, #25183, #25329, #25579, #25580, #25810, #25898, #25901 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25601 `Ba <- (K<=1.3, Na<=0.1, Si<=1.5, Type<=0) [RHS<=1]` | #25079, #25718, #25727 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25084 `Ba <- (Al<=0.4, K<=1.3, Na<=0.6, Si<=0.9, Type<=0) [RHS<=1]` | #25226, #25232 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25124 `Ba <- (Ca<=2, K<=0.3, Si<=0.1, Type<=3) [RHS<=1]` | #25088, #25327, #25525, #25581, #25661 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25089 `Ba <- (Al<=0.5, K<=0.3, Na<=1.3, Si<=0.1, Type<=4) [RHS<=1]` | #25168, #25180, #25418, #25433, #25903 | sbilanciata × 5 |
| RHS=Ba, soglia 1 | #25585 `Ba <- (Al<=0.4, K<=0.3, Na<=1.3, Si<=0.1) [RHS<=1]` | #25090, #25172, #25192, #25326, #25464 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25095 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #25312, #25624, #25719, #25787, #25815 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25921 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #25098, #25467 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25099 `Ba <- (Al<=0.5, ID<=9, Mg<=1, Na<=0.5) [RHS<=1]` | #25234, #25471, #25877 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25101 `Ba <- (Al<=0.8, ID<=4, Mg<=1, Na<=0.5) [RHS<=1]` | #25112, #25151, #25469, #25498 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25106 `Ba <- (Al<=0.2, ID<=15, Mg<=1.5, Na<=0.3) [RHS<=1]` | #25240, #25484, #25613 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25714 `Ba <- (Al<=0.1, ID<=10, Si<=1.4) [RHS<=1]` | #25109, #25110, #25242, #25482, #25510, #25615, #25680, #25854, #25874 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #25116 `Ba <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.4) [RHS<=1]` | #25250, #25491, #25888 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25121 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #25847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25122 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #25703 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25129 `Ba <- (Al<=1, ID<=10, K<=1.3, Mg<=0, Si<=1.5) [RHS<=1]` | #25137, #25425 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25132 `Ba <- (Al<=1, ID<=10, K<=0.8, Mg<=0.3, Si<=1.5) [RHS<=1]` | #25130, #25131, #25138, #25139, #25140, #25685 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #25801 `Ba <- (Al<=0.7, Ca<=1, ID<=15, Si<=0.5, Type<=0) [RHS<=1]` | #25135, #25141 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25809 `Ba <- (ID<=9, K<=0.6, Na<=0.8, Si<=1.5) [RHS<=1]` | #25136, #25259, #25424, #25570 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25560 `Ba <- (ID<=9, K<=0.4, Si<=1.5) [RHS<=1]` | #25154, #25876 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25501 `Ba <- (Al<=0.7, Ca<=1, ID<=13, Si<=0.4) [RHS<=1]` | #25155, #25246, #25268 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25156 `Ba <- (Ca<=1, ID<=11, K<=0.4, Si<=0.5) [RHS<=1]` | #25514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25357 `Ba <- (Al<=0.6, Ca<=1, K<=0.8, Na<=0.6, Si<=0.4) [RHS<=1]` | #25160, #25162, #25358, #25365, #25419, #25675 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25163 `Ba <- (Al<=1.3, K<=0, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #25164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25169 `Ba <- (Al<=0.4, K<=1.3, Mg<=1.5, Na<=1.4, Si<=0.1) [RHS<=1]` | #25904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25550 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #25170, #25323, #25447, #25909 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25171 `Ba <- (Al<=0.1, K<=0.8, Mg<=1.5, Na<=1.5, Si<=0.2) [RHS<=1]` | #25905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25187 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #25366, #25452, #25528, #25826 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25189 `Ba <- (Al<=0.8, Ca<=3, Na<=0.4, Si<=0.1) [RHS<=1]` | #25417, #25586, #25786 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25191 `Ba <- (Al<=0.4, Ca<=2, Na<=0.4, Si<=0.4) [RHS<=1]` | #25193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25893 `Ba <- (Ca<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #25199, #25200, #25201, #25213, #25215, #25216, #25334, #25894, #25895 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25597 `Ba <- (Al<=0.6, Ca<=0, Na<=0.2) [RHS<=1]` | #25222, #25380, #25382, #25384, #25386, #25388, #25390, #25392, #25395, #25397, #25400, #25405, #25410, #25412, #25414, #25429, #25431, #25436, #25441, #25518, #25519, #25520, #25522, #25526, #25562, #25563, #25564, #25637, #25638, #25639, #25640, #25641, #25642, #25643, #25644, #25646, #25647, #25648, #25649, #25650, #25651, #25652, #25653, #25654, #25656, #25658, #25659, #25660, #25663, #25665, #25666, #25667, #25668, #25669, #25674, #25731, #25732, #25772, #25778, #25779, #25780, #25783, #25789, #25790, #25791, #25822, #25856 | condizione ridondante × 64; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #25831 `Ba <- (Al<=0.3, Mg<=1.5, Si<=0.9, Type<=0) [RHS<=1]` | #25227 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25829 `Ba <- (Al<=0.4, Mg<=1.5, Si<=0.5, Type<=0) [RHS<=1]` | #25228 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25310 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #25231 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25371 `Ba <- (Al<=0.7, Ca<=1, ID<=11, Mg<=1, Si<=1.5) [RHS<=1]` | #25235, #25373 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25241 `Ba <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.4, Si<=1.5) [RHS<=1]` | #25679, #25882 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25485 `Ba <- (Al<=0.2, ID<=15, Na<=0.5, Si<=0.5) [RHS<=1]` | #25243, #25247, #25370, #25372, #25511 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25504 `Ba <- (Al<=0.4, Ca<=1, ID<=11, Si<=1.5) [RHS<=1]` | #25252 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25742 `Ba <- (ID<=4, K<=1.2, Na<=0.4) [RHS<=1]` | #25257, #25494, #25496, #25610, #25886, #25924 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25707 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #25263, #25486, #25532, #25853 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #25828 `Ba <- (Al<=0.8, Mg<=1.5, Si<=0.1, Type<=0) [RHS<=1]` | #25272, #25281, #25311 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25273 `Ba <- (K<=1.3, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #25599, #25942 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25376 `Ba <- (K<=0.3, Na<=1, Si<=0) [RHS<=1]` | #25275, #25276, #25288, #25289, #25316, #25322, #25325, #25331, #25576, #25577, #25607, #25683, #25734, #25736, #25737, #25836, #25911, #25912, #25913, #25914 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25598 `Ba <- (K<=1.3, Na<=0.2, Si<=0.4, Type<=0) [RHS<=1]` | #25277 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25934 `Ba <- (Al<=1, K<=1.2, Mg<=0, Si<=1.3, Type<=0) [RHS<=1]` | #25278, #25303 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25936 `Ba <- (Al<=1, K<=1.2, Mg<=0.3, Si<=1, Type<=0) [RHS<=1]` | #25286, #25305 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25477 `Ba <- (Al<=0.7, ID<=15, Na<=0.2, Si<=0.4) [RHS<=1]` | #25293, #25803 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #25855 `Ba <- (Al<=1.2, ID<=15, K<=0.6, Na<=0.6, Type<=0) [RHS<=1]` | #25294, #25883 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #25295 `Ba <- (Ca<=2, ID<=15, Si<=0.1) [RHS<=1]` | #25558, #25704 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25298 `Ba <- (Al<=0, Mg<=1.5, Type<=0) [RHS<=1]` | #25819 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25313 `Ba <- (Al<=0.4, Na<=0.4, Si<=1.5, Type<=0) [RHS<=1]` | #25818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25908 `Ba <- (Al<=0.2, Mg<=1.5, Na<=0.5, Si<=0.4) [RHS<=1]` | #25330 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25367 `Ba <- (Al<=0.1, ID<=10, Mg<=1.4) [RHS<=1]` | #25458, #25857 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25805 `Ba <- (ID<=10, K<=1.2, Na<=0.8, Si<=0.4) [RHS<=1]` | #25428 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25721 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #25446, #25631, #25763, #25781, #25821, #25845 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25746 `Ba <- (ID<=9, K<=0.1, Na<=1.4) [RHS<=1]` | #25455, #25541, #25557, #25717, #25749, #25796, #25861 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #25459 `Ba <- (Al<=0.6, ID<=10, K<=0) [RHS<=1]` | #25799, #25867 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25708 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #25472 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25710 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #25474, #25480, #25568, #25838, #25851 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #25476 `Ba <- (Al<=0.8, ID<=8, Na<=0.5, Si<=0.8) [RHS<=1]` | #25515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25705 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #25500 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25502 `Ba <- (Al<=0.4, Ca<=3, ID<=6, Si<=1.5) [RHS<=1]` | #25850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25503 `Ba <- (Al<=0.3, Ca<=3, ID<=10, Si<=1.5) [RHS<=1]` | #25852 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25745 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #25537, #25539, #25556, #25922, #25923 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #25744 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #25555, #25806 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #25620 `Ba <- (Al<=0.8, ID<=10, K<=0.1, Na<=1.5) [RHS<=1]` | #25865 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #25628 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #25701 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25868 `Ba <- (Al<=0.7, ID<=10, K<=1.3, Si<=0.8) [RHS<=1]` | #25629 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25677 `Ba <- (ID<=5, K<=0) [RHS<=1]` | #25754 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #25713 `Ba <- (Al<=0.7, ID<=1, Si<=1.5) [RHS<=1]` | #25849 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26237 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #25948, #25949, #26029, #26103, #26232, #26240, #26242 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #25961 `Ba <- (ID<=2, K<=0, Si<=0.1) [RHS<=0]` | #25950, #25951, #25952, #25953, #25967, #25972, #25975, #26012, #26026, #26027, #26028, #26030, #26032, #26033, #26034, #26040, #26054, #26055, #26057, #26058, #26059, #26060, #26061, #26062, #26099, #26100, #26102, #26105, #26106, #26114, #26121, #26157, #26158, #26159, #26174, #26178, #26179, #26180, #26183, #26231, #26243, #26249, #26250, #26251, #26254, #26264 | condizione ridondante × 45; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25963 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #25988, #26003, #26255 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #26115 `Ba <- (Al<=0, Ca<=1, K<=0.1, Mg<=1.5) [RHS<=0]` | #25966, #26010, #26117, #26118, #26130 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #25968 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #26083, #26202, #26204 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25970 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #26148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #25974 `Ba <- (Al<=0.2, K<=0.3, Na<=0, Si<=0.4) [RHS<=0]` | #26074, #26208, #26216 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #25981 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #26084 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26224 `Ba <- (Al<=0, ID<=14, K<=0.3) [RHS<=0]` | #25990, #25991 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #26225 `Ba <- (Al<=0.1, ID<=8, K<=0) [RHS<=0]` | #25992, #25993, #26050, #26176, #26219, #26271 | condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #26004 `Ba <- (Al<=0, K<=0.3, Na<=1, Type<=0) [RHS<=0]` | #26071, #26260 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #26152 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0) [RHS<=0]` | #26052, #26154, #26228, #26229 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #26078 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #26085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #26279 `Fe <- (Ba<=15) [RHS<=1]` | #26273, #26274, #26275, #26276, #26277, #26278, #26281 | sbilanciata × 7 |
| RHS=Fe, soglia 0 | #26283 `Fe <- (Al<=0.2, ID<=15, Na<=1.2) [RHS<=0]` | #26339, #26453, #26469, #26470, #26521, #26577 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #26411 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #26284, #26287, #26341, #26410, #26423, #26476, #26605 | condizione ridondante × 5; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26494 `Fe <- (ID<=3, Mg<=0.7) [RHS<=0]` | #26285, #26342, #26424 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26286 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #26522, #26604, #26609 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Fe, soglia 0 | #26538 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #26290, #26291, #26295, #26314, #26326, #26330, #26331, #26343, #26353, #26356, #26373, #26376, #26377, #26386, #26404, #26420, #26436, #26449, #26474, #26505, #26506, #26507, #26531, #26539, #26560, #26564, #26565, #26568, #26572, #26589, #26590, #26591, #26592 | condizione ridondante × 33 |
| RHS=Fe, soglia 0 | #26327 `Fe <- (Al<=0.4, Ca<=1, Si<=0.2) [RHS<=0]` | #26292, #26315, #26332 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #26293 `Fe <- (Al<=1.4, Na<=0.3, Si<=0.2) [RHS<=0]` | #26400, #26588 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26439 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #26294, #26378, #26398, #26541 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26296 `Fe <- (Al<=1.4, Na<=0.2, Si<=0.3) [RHS<=0]` | #26397, #26587 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26298 `Fe <- (Mg<=0.1, Na<=1.5) [RHS<=0]` | #26510, #26537, #26574 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26299 `Fe <- (Mg<=1.5, Na<=0) [RHS<=0]` | #26359, #26360, #26379, #26405, #26437, #26441, #26497, #26527 | condizione ridondante × 8 |
| RHS=Fe, soglia 0 | #26300 `Fe <- (Mg<=1.5, Si<=0.1, Type<=2) [RHS<=0]` | #26317, #26328, #26333, #26415, #26593 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26301 `Fe <- (Mg<=1.5, Si<=0.4, Type<=0) [RHS<=0]` | #26316, #26563 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26508 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #26302, #26303, #26308, #26309, #26310, #26329, #26335, #26371, #26406, #26414, #26417, #26418, #26419, #26425, #26446, #26447, #26466, #26523, #26528, #26558, #26561, #26615 | condizione ridondante × 22 |
| RHS=Fe, soglia 0 | #26512 `Fe <- (ID<=9, Mg<=0.7, Na<=1.1) [RHS<=0]` | #26304, #26338, #26340, #26346, #26460, #26471, #26513, #26515, #26556 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26500 `Fe <- (ID<=8, Mg<=0.5, Si<=1.2) [RHS<=0]` | #26305, #26391, #26461, #26496, #26498, #26516, #26613 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26457 `Fe <- (ID<=9, K<=0.2, Si<=1.2) [RHS<=0]` | #26311, #26337, #26350, #26367, #26370, #26394, #26395, #26396, #26426, #26428, #26430, #26431, #26462, #26501, #26517, #26518, #26536, #26551, #26552, #26580, #26582, #26583 | condizione ridondante × 17; sbilanciata × 5 |
| RHS=Fe, soglia 0 | #26488 `Fe <- (Al<=0.3, ID<=15, Si<=0.4) [RHS<=0]` | #26312, #26351, #26427, #26452, #26486, #26578 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26313 `Fe <- (Al<=0.2, Si<=0.5, Type<=2) [RHS<=0]` | #26325, #26352 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26324 `Fe <- (Al<=0.2, Ca<=0, Si<=1.5) [RHS<=0]` | #26318, #26319, #26344, #26354, #26357, #26374, #26384, #26407, #26465, #26529, #26535, #26540, #26584, #26595 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Fe, soglia 0 | #26482 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #26320, #26385, #26503 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26596 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #26321, #26504, #26533, #26569 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26478 `Fe <- (K<=0, Na<=0.1) [RHS<=0]` | #26322 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26598 `Fe <- (Al<=0.5, Si<=0) [RHS<=0]` | #26334 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26468 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #26336, #26387, #26388, #26390, #26416, #26444, #26473, #26483, #26525, #26530, #26532, #26567 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #26454 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #26345, #26361, #26362, #26364, #26365, #26548, #26549, #26575 | condizione ridondante × 8 |
| RHS=Fe, soglia 0 | #26459 `Fe <- (ID<=9, K<=0.3, Si<=0.6) [RHS<=0]` | #26347, #26348, #26368, #26429, #26451, #26456, #26492, #26502, #26546, #26547, #26553, #26555, #26557, #26581, #26614 | condizione ridondante × 12; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26607 `Fe <- (ID<=9, Na<=0.3, Si<=1.4) [RHS<=0]` | #26369, #26550, #26554 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26372 `Fe <- (Ca<=2, ID<=13, Si<=0.1) [RHS<=0]` | #26455, #26490, #26499 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Fe, soglia 0 | #26475 `Fe <- (ID<=13, K<=0.1) [RHS<=0]` | #26381, #26392, #26422, #26573 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26484 `Fe <- (K<=0.1, Mg<=1.5, Na<=0.1) [RHS<=0]` | #26382, #26383, #26438, #26526 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #26601 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #26389, #26448, #26450, #26463, #26481, #26559, #26566, #26571, #26597 | condizione ridondante × 9 |
| RHS=Fe, soglia 0 | #26413 `Fe <- (Al<=0.3, ID<=5) [RHS<=0]` | #26393, #26435, #26477, #26520, #26603 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #26399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #26442, #26464 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #26479 `Fe <- (Na<=0.4, Si<=0.1) [RHS<=0]` | #26401, #26562 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26408 `Fe <- (Al<=0.2, ID<=7) [RHS<=0]` | #26458, #26485, #26579 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #26412 `Fe <- (Al<=0.7, ID<=1) [RHS<=0]` | #26467, #26495 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #26511 `Fe <- (ID<=4, Mg<=0.7, Na<=1.5) [RHS<=0]` | #26432, #26433, #26542, #26543, #26544, #26545 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #26445 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #26509, #26599, #26616 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Fe, soglia 0 | #26514 `Fe <- (ID<=2, Mg<=1.5, Na<=1.1) [RHS<=0]` | #26602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #26624 `Type <- (RI<=1.5) [RHS<=6]` | #26619, #26620, #26621, #26622, #26623, #26625, #26626 | sbilanciata × 7 |
| RHS=Type, soglia 5 | #26627 `Type <- (K<=1.2, Na<=0, Si<=0.3) [RHS<=5]` | #26629, #26635, #26638 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 5 | #26630 `Type <- (Al<=0.6, Na<=0.1, Si<=0.2) [RHS<=5]` | #26628, #26637, #26639, #26640, #26642 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Type, soglia 5 | #26631 `Type <- (Al<=1.2, Na<=0.1, Si<=0.1) [RHS<=5]` | #26636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #26645 `Type <- (Mg<=0.3, Na<=0.1, Si<=0.2) [RHS<=5]` | #26643 | condizione ridondante × 1 |
| RHS=Type, soglia 4 | #26656 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #26649, #26652, #26658, #26661 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #26768 `Type <- (ID<=15, Na<=0.3, Si<=0.9) [RHS<=2]` | #26674, #26675 | sbilanciata × 2 |
| RHS=Type, soglia 2 | #26676 `Type <- (Al<=0.5, Ca<=0, ID<=15) [RHS<=2]` | #26707, #26767 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #26745 `Type <- (Al<=0.5, ID<=14) [RHS<=2]` | #26680, #26749, #26750 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 2 | #26742 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #26689, #26692, #26698, #26705, #26717, #26718, #26720, #26737, #26743, #26754, #26755, #26756, #26758, #26759 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #26710 `Type <- (ID<=13) [RHS<=2]` | #26726, #26764, #26765 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #27049 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #26774, #26775, #26780, #26845, #26898, #26899, #26921, #26939, #26943, #27018, #27075, #27098 | condizione ridondante × 12 |
| RHS=Type, soglia 1 | #27072 `Type <- (Ca<=2, ID<=7, Na<=0.5) [RHS<=1]` | #26776, #26965, #26972, #26981, #27007, #27099 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #27073 `Type <- (Ca<=2, ID<=8, Na<=0.3) [RHS<=1]` | #26777, #26966, #26982, #27089 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #26967 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #26778, #26800, #26859, #27074 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26913 `Type <- (ID<=2, Mg<=0.8) [RHS<=1]` | #26779, #26798, #26883, #26922, #26923, #26964, #26980, #27048, #27071, #27088 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=Type, soglia 1 | #26781 `Type <- (Al<=0, ID<=9, Na<=0.8) [RHS<=1]` | #26786, #26860, #26870, #26960, #26986, #27017, #27057 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 1 | #26782 `Type <- (Al<=0.2, ID<=15, Na<=0) [RHS<=1]` | #26788, #26801, #26969, #26973, #26984, #26999, #27059, #27077, #27095, #27097 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 3 |
| RHS=Type, soglia 1 | #26783 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #26787, #27060, #27082, #27084 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26942 `Type <- (ID<=15, Mg<=1, Si<=1.5) [RHS<=1]` | #26789, #26790, #26832, #26837, #26844, #26855, #26858, #26880, #26881, #26920, #26929, #26933, #26935, #26947, #26948, #26949, #27012, #27016, #27026 | condizione ridondante × 13; sbilanciata × 6 |
| RHS=Type, soglia 1 | #27109 `Type <- (Al<=0.4, Ca<=1, ID<=15, Si<=0.4) [RHS<=1]` | #26791, #26792, #27020, #27106 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27027 `Type <- (Al<=0.2, ID<=15, Mg<=1.5, Si<=0.6) [RHS<=1]` | #26793, #27105 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27094 `Type <- (ID<=9, Na<=0.6, Si<=0.2) [RHS<=1]` | #26794 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26945 `Type <- (ID<=14, Mg<=1.4, Si<=0.9) [RHS<=1]` | #26795, #26796, #26932, #27021, #27030 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #26885 `Type <- (ID<=1, K<=1.3) [RHS<=1]` | #26797, #26804, #26850, #26912, #27050 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26937 `Type <- (Ca<=0, ID<=15, Mg<=0.5) [RHS<=1]` | #26799, #26814, #26938, #26959, #26974, #26977, #26994, #27001, #27010, #27013, #27014, #27022, #27056, #27076, #27078, #27101, #27111 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Type, soglia 1 | #26802 `Type <- (Al<=0.7, Ba<=0, ID<=15, Mg<=1.4, Si<=0.9) [RHS<=1]` | #26803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26924 `Type <- (Al<=1.5, ID<=8, Mg<=1.5, Na<=0.5) [RHS<=1]` | #26806, #26820, #26830, #26853, #27000, #27085, #27086 | sbilanciata × 7 |
| RHS=Type, soglia 1 | #26807 `Type <- (Ca<=3, ID<=15, Mg<=1.5, Na<=0.1) [RHS<=1]` | #26823, #26834, #26854, #26934 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26811 `Type <- (Ca<=2, ID<=13, Mg<=1.4, Na<=0.5) [RHS<=1]` | #26808, #26809, #26927 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #26931 `Type <- (Al<=1.5, ID<=13, Mg<=1.5, Na<=0.2) [RHS<=1]` | #26810, #26817, #26822, #26856 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #26941 `Type <- (Ca<=1, ID<=13, Mg<=1.4) [RHS<=1]` | #26813, #26815 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26955 `Type <- (ID<=15, Mg<=1, Na<=0.3) [RHS<=1]` | #26816, #26821, #26824, #26836, #26847, #26857, #26930, #26936, #26989, #27065 | condizione ridondante × 10 |
| RHS=Type, soglia 1 | #26944 `Type <- (ID<=7, Mg<=1.5, Si<=0.4) [RHS<=1]` | #26818, #26900, #26905, #27029, #27079, #27081, #27087, #27092, #27093, #27102, #27108 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Type, soglia 1 | #26946 `Type <- (ID<=15, Mg<=1.4, Si<=0.2) [RHS<=1]` | #26819 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26956 `Type <- (ID<=15, Mg<=0.8, Na<=0.4) [RHS<=1]` | #26825, #26833 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26877 `Type <- (ID<=15, K<=0.1, Mg<=1.3, Si<=1.5) [RHS<=1]` | #26826, #26827, #26828, #26876, #26882, #27045 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26829 `Type <- (ID<=15, K<=0, Mg<=1.4, Na<=1.5) [RHS<=1]` | #26878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26835 `Type <- (ID<=15, K<=0, Mg<=1.5, Na<=0.5) [RHS<=1]` | #26863 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26963 `Type <- (ID<=3, K<=0.3, Na<=1.5) [RHS<=1]` | #26838, #26961, #26968, #26983, #26995, #27006, #27033 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26901 `Type <- (Al<=1, ID<=7, Si<=0.1) [RHS<=1]` | #26839, #26902 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26840 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #26975, #26997, #27003, #27005, #27040 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #26841 `Type <- (ID<=9, K<=0, Si<=0.4) [RHS<=1]` | #26879, #27043 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26849 `Type <- (Al<=0.1, Ca<=1, Fe<=0, ID<=15) [RHS<=1]` | #26886 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26861 `Type <- (Al<=0.2, ID<=8, K<=0.1, Na<=0.7) [RHS<=1]` | #27038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26864 `Type <- (Al<=0.1, ID<=9, K<=0.1, Na<=1.5) [RHS<=1]` | #26895 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26865 `Type <- (Al<=0.2, ID<=13, K<=0, Na<=0.7) [RHS<=1]` | #27037 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26866 `Type <- (Al<=0.1, ID<=13, K<=0, Na<=1.5) [RHS<=1]` | #27036, #27054 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #27061 `Type <- (Al<=0.2, Ca<=1, ID<=15, Na<=0.5) [RHS<=1]` | #26871, #26926, #26987 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #26992 `Type <- (Al<=0.4, Ca<=1, ID<=14, Na<=0.5, Si<=1.5) [RHS<=1]` | #26872, #26993 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #26887 `Type <- (Al<=0.5, ID<=15, K<=0.1, Mg<=1.5, Na<=0.5) [RHS<=1]` | #26873, #26950, #27011, #27046 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #26914 `Type <- (Fe<=0, ID<=14, K<=0.1, Mg<=1.4) [RHS<=1]` | #26874, #26915 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27058 `Type <- (Al<=0.1, Ca<=2, ID<=15, Na<=0.3) [RHS<=1]` | #26888 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #26892 `Type <- (Al<=0.4, ID<=13, K<=0.1, Na<=0.5, Si<=0.6) [RHS<=1]` | #26890, #26891 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #27039 `Type <- (Al<=0.4, ID<=13, K<=0, Si<=0.4) [RHS<=1]` | #26896, #26958, #27031 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #27034 `Type <- (Al<=0.4, ID<=15, K<=0.1, Si<=0.1) [RHS<=1]` | #26897, #26990 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26903 `Type <- (Al<=0.4, ID<=15, Si<=0) [RHS<=1]` | #26906, #26998, #27100, #27107 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #26907 `Type <- (Ba<=1, Fe<=0, ID<=15, Mg<=1.1) [RHS<=1]` | #26908 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #26909 `Type <- (ID<=14, Mg<=0.5) [RHS<=1]` | #26911, #26919, #26954, #27015 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #27002 `Type <- (Fe<=0, ID<=15, Mg<=0.6) [RHS<=1]` | #26917, #26918, #27023, #27025 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #26962 `Type <- (Al<=0.1, Ca<=1, ID<=13) [RHS<=1]` | #26925, #27063, #27064, #27083, #27104 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #26957 `Type <- (ID<=3, Mg<=0.8, Na<=0.6) [RHS<=1]` | #26971 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27062 `Type <- (Al<=0.4, Ca<=1, ID<=14, Na<=0.4) [RHS<=1]` | #26988, #26991 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #27091 `Type <- (ID<=9, Na<=0.2, Si<=0.3) [RHS<=1]` | #26996, #27004, #27080 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #27028 `Type <- (Al<=0.5, ID<=15, Mg<=1.5, Si<=0.1) [RHS<=1]` | #27103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #27032 `Type <- (Al<=0, Ca<=2, ID<=15, K<=0) [RHS<=1]` | #27035, #27053 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #27069 `Type <- (Al<=1.5, Fe<=0, ID<=14, Mg<=1.3) [RHS<=1]` | #27067, #27070 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27113 `Type <- (Al<=1.5, ID<=1, Na<=0.7) [RHS<=0]` | #27278, #27316, #27325, #27410, #27436 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=Type, soglia 0 | #27315 `Type <- (ID<=2, K<=0.3, Na<=0.4) [RHS<=0]` | #27114, #27437 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27412 `Type <- (ID<=3, Na<=0.2, Si<=1) [RHS<=0]` | #27116, #27317, #27438 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #27413 `Type <- (ID<=5, Na<=0.1, Si<=0.7) [RHS<=0]` | #27117, #27318, #27439 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #27118 `Type <- (Al<=0, ID<=6, Na<=0.4) [RHS<=0]` | #27175, #27182, #27301, #27393, #27395 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #27119 `Type <- (Al<=1.5, ID<=2, Na<=0.2) [RHS<=0]` | #27281, #27320, #27326, #27415, #27441 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #27184 `Type <- (ID<=8, K<=0, Mg<=0, Si<=0.1) [RHS<=0]` | #27121, #27171, #27185, #27194, #27198, #27235, #27248, #27287, #27289, #27292, #27294, #27295, #27296, #27330, #27382, #27384 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27173 `Type <- (Al<=0, ID<=7, K<=0, Na<=1.5) [RHS<=0]` | #27122, #27178, #27179, #27214, #27215, #27217, #27225, #27226, #27231, #27232, #27233, #27236, #27240, #27246, #27286, #27288, #27298, #27302, #27305, #27308, #27397, #27401, #27418, #27422 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Type, soglia 0 | #27132 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #27127, #27140, #27149, #27157, #27268, #27383 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27394 `Type <- (Al<=0, ID<=7, K<=0.4, Si<=0.1) [RHS<=0]` | #27128, #27238, #27243, #27247, #27328, #27435 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27139 `Type <- (ID<=3, Mg<=0.2, Na<=0.3, Si<=1) [RHS<=0]` | #27131, #27156, #27273 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #27133 `Type <- (Ca<=1, ID<=4, Mg<=0, Na<=0.7) [RHS<=0]` | #27165, #27254, #27431 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27414 `Type <- (ID<=4, Na<=0.2, Si<=0.2) [RHS<=0]` | #27134, #27142, #27160, #27274 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #27141 `Type <- (ID<=4, Mg<=0, Na<=0.7, Si<=0.8) [RHS<=0]` | #27147, #27148, #27269 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #27419 `Type <- (Al<=0.8, ID<=8, K<=0, Mg<=0) [RHS<=0]` | #27150, #27213, #27219 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #27151 `Type <- (ID<=9, K<=0, Mg<=0, Na<=0.2) [RHS<=0]` | #27218, #27221, #27222, #27234, #27285, #27290, #27373, #27374, #27376 | condizione ridondante × 9 |
| RHS=Type, soglia 0 | #27336 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #27152, #27253, #27313, #27402, #27423 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Type, soglia 0 | #27153 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=1.4) [RHS<=0]` | #27155, #27425, #27426 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #27154 `Type <- (ID<=5, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0]` | #27176, #27196, #27199, #27228, #27241, #27293, #27303, #27304, #27348, #27350, #27385, #27386 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #27158 `Type <- (ID<=4, K<=0.3, Mg<=0, Na<=1.5) [RHS<=0]` | #27159, #27256, #27391 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27162 `Type <- (ID<=3, K<=0.3, Si<=0) [RHS<=0]` | #27183, #27202, #27210, #27212, #27339, #27340, #27354, #27398, #27400, #27443, #27444 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #27417 `Type <- (Al<=0.1, ID<=10, K<=0, Mg<=0) [RHS<=0]` | #27163, #27378 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #27404 `Type <- (Al<=0, ID<=4) [RHS<=0]` | #27164, #27172, #27174, #27190, #27191, #27192, #27223, #27224, #27237, #27300, #27403, #27421 | condizione ridondante × 12 |
| RHS=Type, soglia 0 | #27181 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #27416 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27186 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #27187, #27307, #27309, #27387, #27388, #27389, #27390 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #27251 `Type <- (Ca<=1, ID<=9, K<=0, Mg<=0) [RHS<=0]` | #27193, #27206, #27208, #27249, #27250 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #27322 `Type <- (Ca<=2, ID<=4, K<=0, Si<=0.2) [RHS<=0]` | #27195, #27306, #27347, #27399 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27381 `Type <- (ID<=10, K<=0, Mg<=0, Na<=0.2, Si<=0.4) [RHS<=0]` | #27203, #27205, #27207, #27283, #27291, #27312, #27355, #27365 | condizione ridondante × 8 |
| RHS=Type, soglia 0 | #27209 `Type <- (Al<=0.8, ID<=1, Si<=0.1) [RHS<=0]` | #27353, #27411 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #27420 `Type <- (Al<=0.2, ID<=9, K<=0, Mg<=0) [RHS<=0]` | #27220, #27227, #27255, #27299, #27424, #27427 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Type, soglia 0 | #27229 `Type <- (Al<=0.2, ID<=8, K<=0, Mg<=0.2, Na<=0.5) [RHS<=0]` | #27230, #27239, #27244 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #27297 `Type <- (Al<=0.8, ID<=10, K<=0, Mg<=0, Si<=0.4) [RHS<=0]` | #27284 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27428 `Type <- (Al<=0.8, ID<=4, K<=0.3, Mg<=0) [RHS<=0]` | #27311, #27430 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 0 | #27314 `Type <- (ID<=2, K<=0, Na<=1.4) [RHS<=0]` | #27335, #27409, #27429 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #27321 `Type <- (Ca<=2, ID<=1, K<=0.4, Si<=0.9) [RHS<=0]` | #27346, #27392 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 0 | #27338 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #27349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Type, soglia RHS=6) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 26618 | `Type <- (Mg<=1.5) [RHS<=6]` | 823 |
| 26621 | `Type <- (Ca<=15) [RHS<=6]` | 1236 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 66.42%; il minimo è 66.42%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 27445 a 15459 regole riduce il termine quadratico di circa **3.2 volte** ((27445/15459)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 11566 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_22_5/soglia_15/rfd_potate_glass_22_5_soglia_15.csv`
