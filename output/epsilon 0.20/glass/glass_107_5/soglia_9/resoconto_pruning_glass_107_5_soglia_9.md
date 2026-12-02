# Potatura semantica delle RFD — glass_107_5, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_glass.csv`
- Dataset: `glass_107_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 11648 |
| RFD dopo il pruning | 6954 |
| RFD rimosse | 4694 |
| Riduzione | 40.3% |
| Gruppi (RHS, soglia RHS) | 73 |
| Cluster totali | 6954 |
| Cluster con più di una RFD | 1752 |
| Cluster da una sola RFD | 5202 |
| RFD con donor set vuoto (non fuse) | 4145 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.81x |

## Lettura del risultato

La riduzione è 40.3% (4694 regole su 11648). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 1752 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=4. Cluster di 15 regole; rappresentante scelta: #6938 `Ca <- (K<=0.8, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6848 | `Ca <- (Ba<=2, K<=0.9, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=4]` | 5 | 673 | 0.9456 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 6858 | `Ca <- (Al<=0.9, Ba<=2, Mg<=0.9, Si<=0.7) [RHS<=4]` | 4 | 639 | 1.9270 | 0.1451 | sbilanciata (somma distanze 1.9270 contro 0.9410) |
| 6938 | `Ca <- (K<=0.8, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=4]` | 4 | 706 | 0.9410 | 0.0000 | **rappresentante** |

La regola #6848 ha 5 attributi LHS contro 4 di #6938, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=4. Cluster di 15 regole; rappresentante scelta: #6938 `Ca <- (K<=0.8, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6858 | `Ca <- (Al<=0.9, Ba<=2, Mg<=0.9, Si<=0.7) [RHS<=4]` | 4 | 639 | 1.9270 | 0.1451 | sbilanciata (somma distanze 1.9270 contro 0.9410) |
| 6938 | `Ca <- (K<=0.8, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=4]` | 4 | 706 | 0.9410 | 0.0000 | **rappresentante** |
| 6939 | `Ca <- (K<=0.8, Mg<=0.7, Si<=0.9, Type<=4) [RHS<=4]` | 4 | 685 | 0.9783 | 0.0297 | sbilanciata (somma distanze 0.9783 contro 0.9410) |
| 6987 | `Ca <- (Al<=0.7, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=4]` | 4 | 605 | 1.9738 | 0.1724 | sbilanciata (somma distanze 1.9738 contro 0.9410) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #6938 ha la somma di distanze minima (0.9410). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #6987 (1.9738). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 0.9 | #15 `Na <- (ID<=7, K<=0, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=0.9]` | #16, #17, #21, #37, #38 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #20 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #25, #42, #44, #45 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 0.9 | #22 `Na <- (ID<=4, K<=0.2, Si<=0) [RHS<=0.9]` | #30, #41, #49 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.9 | #50 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #32, #43 | condizione ridondante × 2 |
| RHS=Na, soglia 0.9 | #61 `Na <- (Al<=0.3, K<=0, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=0.9]` | #62 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #95 `Na <- (Al<=0.1, ID<=5, Si<=0.1) [RHS<=0.8]` | #66, #67 | condizione ridondante × 2 |
| RHS=Na, soglia 0.8 | #69 `Na <- (Ca<=2, ID<=2, K<=0.1, Si<=0.1) [RHS<=0.8]` | #79, #91 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.8 | #73 `Na <- (Al<=0, Ba<=0, K<=0.1, Si<=0.1, Type<=1) [RHS<=0.8]` | #101, #104 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #75 `Na <- (ID<=4, K<=0.1, Si<=0) [RHS<=0.8]` | #85, #96, #103 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #108 `Na <- (Al<=0.4, ID<=9, K<=0, Mg<=0, Si<=0.1) [RHS<=0.7]` | #132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #125 `Na <- (Al<=0.1, ID<=4, Si<=0.1) [RHS<=0.7]` | #110, #118 | condizione ridondante × 2 |
| RHS=Na, soglia 0.6 | #156 `Na <- (ID<=7, K<=0, Si<=0) [RHS<=0.6]` | #138, #139, #140, #151, #157, #162 | condizione ridondante × 6 |
| RHS=Na, soglia 0.6 | #141 `Na <- (Al<=0.8, ID<=4, K<=0, Mg<=0.9, Si<=0.1) [RHS<=0.6]` | #142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.6 | #143 `Na <- (ID<=2, K<=0, Si<=0.1, Type<=0) [RHS<=0.6]` | #144, #160 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.6 | #146 `Na <- (Ca<=2, ID<=2, K<=0, Si<=0.1) [RHS<=0.6]` | #145, #161 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #241 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.9]` | #315 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #274 `Mg <- (Al<=0.2, Ca<=1, ID<=9, K<=0.1, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #275, #276 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #456 `Mg <- (Al<=0.5, Ca<=1, ID<=8, Si<=0) [RHS<=0.9]` | #278, #288, #350, #372, #377, #378, #379, #398, #458 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #290 `Mg <- (Al<=0.4, Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=0.9]` | #293, #301, #314 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.9 | #302 `Mg <- (Al<=0.3, ID<=9, K<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #480 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #307, #380 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #308 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.9]` | #316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #310 `Mg <- (Al<=0.3, ID<=5, K<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #312 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #388 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #373, #383, #391 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #382 `Mg <- (Al<=0.3, Ca<=1, ID<=9, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #384 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #385 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #390 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #469 `Mg <- (Ca<=1, K<=0.2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.9]` | #473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #476 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #496 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #512, #513, #514, #523, #528, #529, #530, #545, #546, #547, #614, #650, #652 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Mg, soglia 0.8 | #542 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #516 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #668 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #524, #675 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #609 `Mg <- (ID<=1, K<=0.3, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #549, #588, #592, #594, #615, #672, #674 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #590 `Mg <- (Ca<=1, Na<=0.1, Si<=0, Type<=0) [RHS<=0.8]` | #645, #657, #660, #662 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.8 | #655 `Mg <- (ID<=9, Na<=0.1, Si<=0) [RHS<=0.8]` | #669 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #796 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #682, #758 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #686 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #721, #727, #785, #786, #788, #789 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #746 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #780, #783 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Mg, soglia 0.7 | #772 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #773, #793 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #1014 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #882 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #946 `Mg <- (ID<=1, K<=0, Na<=0.5) [RHS<=0.5]` | #883, #898, #917, #925, #926, #929, #931, #932, #984, #992, #995, #1002 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1017 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #884, #928, #971, #986, #1012 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #1009 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #916, #927, #1018 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #1078 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #1051, #1079 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.4 | #1058 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #1075 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1092 `Mg <- (Ca<=2, ID<=1, K<=0.4, Si<=0.1) [RHS<=0.3]` | #1148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1116 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #1153 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #1117 `Mg <- (ID<=1, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=0.3]` | #1128, #1175 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1119 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #1188 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #1179 `Mg <- (Al<=0.3, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.3]` | #1154 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #1189 `Mg <- (Al<=0.5, Ba<=0, ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #1190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #1251 `Mg <- (Ba<=0, ID<=1, Na<=0.3, Si<=0.1) [RHS<=0.2]` | #1213, #1239, #1240 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1583 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #1350, #1620, #1640 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1637 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #1351, #1479, #1527 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1638 `Al <- (Ca<=2, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #1352, #1379, #1467, #1468, #1481, #1529 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1525 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #1355, #1478, #1524, #1587 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1356 `Al <- (ID<=9, K<=0.4, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=0.9]` | #1477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1357 `Al <- (Ca<=2, ID<=4, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1358 `Al <- (Ca<=0, ID<=6, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1662 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #1360 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1593 `Al <- (ID<=9, Mg<=0.2, Na<=0) [RHS<=0.9]` | #1361, #1369, #1386, #1399, #1420, #1421, #1496, #1604, #1607 | condizione ridondante × 9 |
| RHS=Al, soglia 0.9 | #1362 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #1522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1363 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #1498, #1559, #1568, #1648, #1654 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1365 `Al <- (Ca<=2, ID<=9, Mg<=0.3, Na<=0.9, Si<=0.3, Type<=0) [RHS<=0.9]` | #1367, #1376, #1427 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #1528 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #1366, #1375, #1426, #1536 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1368 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #1393, #1400, #1424, #1493, #1547 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1667 `Al <- (ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #1372 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1517 `Al <- (ID<=8, K<=0.3, Si<=0) [RHS<=0.9]` | #1373, #1385, #1388, #1438, #1513, #1555, #1579, #1618, #1642, #1647, #1668 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1535 `Al <- (Ca<=1, ID<=9, Mg<=0.9, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #1374 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1377 `Al <- (ID<=9, K<=0.4, Mg<=0.9, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #1570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1378 `Al <- (ID<=2, K<=0.4, Mg<=0.9, Si<=0.6) [RHS<=0.9]` | #1465 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1380 `Al <- (ID<=7, K<=0, Mg<=0.9, Si<=0.6) [RHS<=0.9]` | #1382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1516 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #1381 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1515 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #1383, #1471, #1476, #1544, #1554 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #1384 `Al <- (ID<=7, K<=0.7, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #1511, #1540, #1566, #1659 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1634 `Al <- (Mg<=0.1, Na<=0.3, Si<=0) [RHS<=0.9]` | #1390 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1460 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #1397, #1430, #1455, #1491, #1589, #1609, #1635 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1401 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #1608 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1402 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #1445, #1514, #1665 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1448 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #1406, #1414, #1441, #1509, #1623 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #1407 `Al <- (Ba<=0, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #1501, #1578 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1408 `Al <- (Ba<=1, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #1409, #1442, #1443, #1624, #1625 | sbilanciata × 5 |
| RHS=Al, soglia 0.9 | #1410 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.9]` | #1626, #1629 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1574 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #1412, #1444, #1552, #1572, #1577, #1628, #1651 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1652 `Al <- (Mg<=0, Na<=0.9, Si<=0.2, Type<=0) [RHS<=0.9]` | #1417, #1450 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1459 `Al <- (Ba<=0, ID<=8, K<=0, Si<=0.3) [RHS<=0.9]` | #1422, #1621 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1423 `Al <- (Ba<=0, K<=0, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.9]` | #1425 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1428 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #1434, #1497, #1548, #1575 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1433 `Al <- (Ca<=1, ID<=9, K<=0, Si<=0.3) [RHS<=0.9]` | #1432, #1561 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1435 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #1592, #1595, #1650 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #1610 `Al <- (ID<=7, K<=0.9, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #1436, #1439, #1489, #1657 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1449 `Al <- (K<=0, Mg<=0, Si<=0.4, Type<=0) [RHS<=0.9]` | #1457 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1644 `Al <- (Ca<=0, ID<=2, Mg<=0.9, Si<=0.6) [RHS<=0.9]` | #1463, #1532 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1564 `Al <- (Ca<=1, ID<=8, K<=0.7, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #1464, #1526, #1538, #1562 | sbilanciata × 4 |
| RHS=Al, soglia 0.9 | #1520 `Al <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1469, #1473 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1542 `Al <- (Ca<=2, ID<=7, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #1470, #1487, #1541 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #1472 `Al <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #1474 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1475 `Al <- (ID<=7, K<=0.9, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #1543 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1483 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #1482, #1615, #1622 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1584 `Al <- (Ba<=0, ID<=9, K<=0.4, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1484, #1586 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1503 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.2, Type<=4) [RHS<=0.9]` | #1674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1666 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #1506, #1521 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1661 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #1507 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1523 `Al <- (ID<=6, K<=0.5, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1508, #1585 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1581 `Al <- (ID<=8, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #1512, #1580, #1646, #1677, #1678 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1641 `Al <- (Ca<=0, ID<=7, Mg<=0.9, Si<=0.5) [RHS<=0.9]` | #1530, #1533 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1531 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #1539, #1565 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1639 `Al <- (Ca<=0, ID<=9, Mg<=0.2, Si<=0.6) [RHS<=0.9]` | #1534, #1563, #1643, #1645 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1537 `Al <- (Ca<=1, ID<=9, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=0.9]` | #1569, #1571 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1567 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #1545 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1549 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #1576, #1653 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1553 `Al <- (ID<=9, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #1557 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1591 `Al <- (ID<=1, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1649, #1670 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1596 `Al <- (ID<=4, K<=0.9, Na<=0.1) [RHS<=0.9]` | #1664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1611 `Al <- (ID<=8, K<=0.4, Na<=0.8, Si<=0.1) [RHS<=0.9]` | #1613 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1669 `Al <- (ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1929 `Al <- (Ba<=0, Mg<=0, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #1679, #1680, #1682, #1737, #1738, #1760, #1777, #1787, #1789 | condizione ridondante × 9 |
| RHS=Al, soglia 0.8 | #1773 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #1681, #1788 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1849 `Al <- (ID<=1, K<=0, Na<=0.9, Si<=0.6) [RHS<=0.8]` | #1683 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1685 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #1745, #1815 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1686 `Al <- (Ba<=1, ID<=8, Mg<=0.2, Si<=0) [RHS<=0.8]` | #1709, #1747, #1748, #1749, #1754, #1802, #1829, #1872, #1875, #1878, #1928 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1687 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #1695, #1844 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1688 `Al <- (Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.8]` | #1690, #1696, #1699, #1846, #1899 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1692 `Al <- (Ca<=2, ID<=9, Mg<=0, Na<=0.1) [RHS<=0.8]` | #1698, #1902 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1694 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #1697, #1716 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1809 `Al <- (ID<=7, K<=0.9, Na<=0) [RHS<=0.8]` | #1700, #1717, #1770, #1801, #1810, #1926 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1702 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.6) [RHS<=0.8]` | #1732, #1763, #1870, #1887, #1907 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #1703 `Al <- (Ca<=1, ID<=9, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.8]` | #1893 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1820 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.6) [RHS<=0.8]` | #1704, #1852, #1888, #1905, #1915 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1715 `Al <- (Ca<=2, ID<=7, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #1705, #1722, #1735, #1790, #1891, #1912 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1710 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #1892, #1910 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1712 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #1724, #1734, #1792, #1896 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1714 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #1723, #1733, #1791, #1895 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1718 `Al <- (K<=0.9, Na<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #1721, #1775, #1776, #1816, #1838, #1839, #1866, #1867, #1885 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #1719 `Al <- (K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.8]` | #1784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1720 `Al <- (K<=0, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.8]` | #1834 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1728 `Al <- (Ba<=1, K<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #1725, #1766, #1769, #1831, #1925 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1793 `Al <- (K<=0, Na<=0, Type<=0) [RHS<=0.8]` | #1727, #1768, #1794, #1818, #1884 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #1729 `Al <- (Ca<=2, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.8]` | #1772, #1783 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1873 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.8]` | #1739, #1811, #1848, #1886, #1898, #1906 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1740 `Al <- (ID<=1, K<=0, Si<=0.6, Type<=0) [RHS<=0.8]` | #1812 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1741 `Al <- (ID<=1, K<=0.9, Si<=0.1, Type<=0) [RHS<=0.8]` | #1853, #1916, #1919 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #1742 `Al <- (Ca<=2, Mg<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #1778, #1842, #1843, #1900 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1882 `Al <- (Ba<=0, Ca<=1, ID<=9, Mg<=0.2, Na<=0.7, Si<=0.1) [RHS<=0.8]` | #1744 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1751 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.8]` | #1860 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1932 `Al <- (Ba<=1, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #1752, #1771, #1823, #1835, #1861 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1894 `Al <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #1762, #1890, #1897 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1764 `Al <- (Ba<=0, ID<=9, K<=0.3, Na<=0.2, Si<=0.9) [RHS<=0.8]` | #1857, #1909 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1881 `Al <- (K<=0.2, Na<=0.1, Si<=0) [RHS<=0.8]` | #1774, #1836, #1864 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1795 `Al <- (Ba<=0, ID<=3, K<=0.9, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #1799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1804 `Al <- (K<=0.2, Mg<=0.9, Na<=0.3, Si<=0) [RHS<=0.8]` | #1827, #1830, #1840, #1841, #1868 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #1877 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #1806, #1889 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1807 `Al <- (ID<=1, K<=0.9, Na<=0.3) [RHS<=0.8]` | #1814, #1847, #1927 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1821 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #1851, #1914 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1854 `Al <- (ID<=9, K<=0.9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #1822, #1845, #1917 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1879 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #1826, #1837, #1865 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1855 `Al <- (ID<=9, K<=0.9, Na<=0, Si<=0.9) [RHS<=0.8]` | #1913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1856 `Al <- (Ca<=0, ID<=1, Si<=0.6) [RHS<=0.8]` | #1876 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1908 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #1858 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2028 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #1934, #1935, #2034 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #1936 `Al <- (Ba<=0, K<=0, Mg<=0.9, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.7]` | #1939, #1940 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #1990 `Al <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.7]` | #1937, #2006 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1991 `Al <- (Ba<=0, K<=0, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.7]` | #1938, #2019 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1941 `Al <- (Ba<=1, ID<=7, Mg<=0.2, Si<=0) [RHS<=0.7]` | #1997, #2000, #2137, #2152, #2186 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1943 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #1998, #2001, #2123 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2023 `Al <- (Ba<=0, Ca<=1, ID<=9, K<=0.3, Na<=0.2) [RHS<=0.7]` | #1945, #2016, #2041 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #1946 `Al <- (Ca<=3, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #1952, #2096 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #1950 `Al <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #1953, #1977 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2056 `Al <- (ID<=1, K<=0.9, Na<=0.2) [RHS<=0.7]` | #1954, #2014, #2061, #2122, #2221 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #1955 `Al <- (Ba<=1, Fe<=0, ID<=1, Si<=0.1, Type<=0) [RHS<=0.7]` | #2081, #2142, #2206 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #1956 `Al <- (Ba<=0, ID<=9, K<=0.4, Na<=0) [RHS<=0.7]` | #2049, #2069, #2093, #2199, #2208, #2209 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2071 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #1957, #2106, #2212 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #1958 `Al <- (Ca<=2, ID<=3, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.7]` | #2151, #2183 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #1959 `Al <- (Ca<=1, ID<=9, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.7]` | #1980, #2036, #2162 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2059 `Al <- (Ca<=0, ID<=1, K<=0.3, Si<=0.6) [RHS<=0.7]` | #1961, #2171 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1971 `Al <- (Ca<=2, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #1962, #1981, #2037, #2153, #2167, #2187 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1963 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #1972, #1973, #1982, #2038, #2159, #2164, #2189, #2203 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2079 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #1964, #2101, #2114, #2191, #2210 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #2072 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #1965, #1992, #2108, #2110, #2165, #2193, #2214 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #2112 `Al <- (ID<=4, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #1969, #2163 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1978 `Al <- (K<=0, Na<=0, Si<=0.7, Type<=0) [RHS<=0.7]` | #2082, #2091 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #1983 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.1, Type<=2) [RHS<=0.7]` | #2032, #2175 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #1984 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0) [RHS<=0.7]` | #2215 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #1989 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #2149, #2223 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2161 `Al <- (ID<=7, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.6) [RHS<=0.7]` | #1993, #2020 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1994 `Al <- (ID<=9, K<=0.3, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #2022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2097 `Al <- (ID<=1, K<=0.3, Na<=0.9, Si<=0.3) [RHS<=0.7]` | #1995, #2052, #2058, #2156, #2227 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #1996 `Al <- (ID<=2, K<=0.3, Si<=0.1, Type<=0) [RHS<=0.7]` | #2060, #2111 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2002 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.1) [RHS<=0.7]` | #2050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2013 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #2197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2099 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #2015 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2074 `Al <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #2017, #2103, #2107, #2200, #2213 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2095 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #2021, #2084, #2098, #2154, #2170, #2225 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2073 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #2024, #2109, #2195, #2211 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2027 `Al <- (Ba<=1, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #2088, #2089, #2090, #2127 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.7 | #2190 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #2039, #2143 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2135 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.3) [RHS<=0.7]` | #2053, #2147, #2168, #2192 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #2118 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #2054, #2148, #2169, #2194 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #2102 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #2083, #2085, #2094, #2105, #2157, #2158, #2224, #2229 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #2113 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #2086 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2100 `Al <- (ID<=1, K<=0.3, Na<=0.5, Si<=0.6) [RHS<=0.7]` | #2155 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2104 `Al <- (ID<=9, K<=0.4, Na<=0.2, Si<=0.3) [RHS<=0.7]` | #2160 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2188 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #2121, #2144 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2133 `Al <- (Ba<=0, ID<=9, K<=0.5, Na<=0, Type<=0) [RHS<=0.7]` | #2134, #2145, #2146 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #2140 `Al <- (Fe<=0, ID<=1, K<=0.4, Na<=0.9, Si<=0.3) [RHS<=0.7]` | #2205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2150 `Al <- (Ba<=1, ID<=2, Mg<=0.2, Si<=0.1, Type<=0) [RHS<=0.7]` | #2166, #2201 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2290 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #2230, #2231, #2233, #2239, #2240, #2292 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2263 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0, Si<=0.6) [RHS<=0.6]` | #2232, #2236, #2237, #2246, #2305, #2306, #2308, #2309, #2311, #2313, #2317, #2318, #2329, #2330, #2355, #2392, #2393, #2394, #2421, #2433, #2434, #2458, #2466, #2468, #2469, #2526, #2528 | a parità di distanza, si tiene la prima nell'ordine del file × 14; condizione ridondante × 13 |
| RHS=Al, soglia 0.6 | #2331 `Al <- (Ba<=0, Mg<=0, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #2234, #2340 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2448 `Al <- (Ba<=0, Na<=0.2, Si<=0, Type<=0) [RHS<=0.6]` | #2235, #2291, #2294, #2333, #2335, #2341 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #2368 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #2254, #2259, #2286, #2409, #2512 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #2370 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #2256, #2258, #2288 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #2366 `Al <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.6]` | #2257, #2403, #2411 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #2381 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #2262, #2310, #2312, #2314, #2399, #2420, #2519, #2542 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2266 `Al <- (Ba<=0, Fe<=0, ID<=1, Si<=0.1, Type<=0) [RHS<=0.6]` | #2437, #2525 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2402 `Al <- (ID<=4, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #2267, #2268, #2404, #2456, #2481, #2482 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #2271 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #2460, #2489 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2274 `Al <- (Ca<=2, ID<=9, Mg<=0.9, Na<=0, Si<=0.2) [RHS<=0.6]` | #2357, #2457, #2485 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #2280 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.6]` | #2467, #2484 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2284 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #2315, #2316, #2328, #2354, #2391, #2504 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #2287 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Na<=0.2) [RHS<=0.6]` | #2510 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2296 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #2472, #2539 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2520 `Al <- (Ba<=0, ID<=1, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #2297, #2475, #2502, #2538 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #2298 `Al <- (ID<=1, K<=0, Si<=0.3, Type<=0) [RHS<=0.6]` | #2373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2388 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #2307 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2337 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #2474, #2541 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2495 `Al <- (Ba<=0, ID<=8, Mg<=0, Na<=0.5, Si<=0.3) [RHS<=0.6]` | #2345, #2395, #2396, #2439, #2445 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #2496 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #2346, #2440 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2353 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #2347, #2389, #2442 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #2348 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.6]` | #2529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2500 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #2350, #2446, #2513 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #2501 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #2356, #2443, #2492, #2503 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2382 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #2407, #2493, #2521 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2383 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0) [RHS<=0.6]` | #2405, #2410, #2522 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #2497 `Al <- (Ba<=0, ID<=9, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #2390, #2486, #2491 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2494 `Al <- (Ba<=0, ID<=4, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #2511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2630 `Al <- (Ba<=0, Mg<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.5]` | #2548, #2550, #2551, #2631, #2642 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2633 `Al <- (Ba<=0, Mg<=0, Na<=0.2, Si<=0.1, Type<=0) [RHS<=0.5]` | #2549, #2647 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #2670 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #2556, #2580, #2620, #2624, #2637, #2657, #2690, #2695, #2696, #2702, #2706, #2707, #2730, #2731, #2737, #2767, #2770, #2782, #2783, #2784 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #2563 `Al <- (Ca<=0, ID<=1, K<=0.3, Na<=0.3) [RHS<=0.5]` | #2618, #2671 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2572 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #2576, #2609 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #2573 `Al <- (Ca<=2, ID<=2, Mg<=0, Na<=0.1) [RHS<=0.5]` | #2579, #2589, #2599, #2600, #2610, #2718, #2721, #2723, #2754, #2756, #2757 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #2659 `Al <- (ID<=2, K<=0, Na<=0.1) [RHS<=0.5]` | #2574, #2575, #2676, #2687, #2689, #2727, #2729 | condizione ridondante × 7 |
| RHS=Al, soglia 0.5 | #2577 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #2587, #2732, #2744 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #2681 `Al <- (ID<=2, K<=0.9, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #2586, #2739 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #2588 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0, Si<=0.5) [RHS<=0.5]` | #2652, #2656, #2700, #2719, #2741, #2755 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2590 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #2722, #2738, #2740 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #2668 `Al <- (Ca<=2, ID<=6, Na<=0.2, Si<=0) [RHS<=0.5]` | #2596, #2598, #2682, #2685, #2693, #2724, #2726, #2733, #2735, #2753, #2766 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.5 | #2602 `Al <- (Ca<=2, ID<=5, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #2728, #2760 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #2658 `Al <- (ID<=1, K<=0, Na<=0.3) [RHS<=0.5]` | #2607, #2613, #2622, #2623, #2625, #2629, #2654, #2660, #2678, #2679, #2683, #2775 | condizione ridondante × 12 |
| RHS=Al, soglia 0.5 | #2749 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #2649, #2709 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #2768 `Al <- (Ba<=0, ID<=1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #2674, #2743, #2761 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #2684 `Al <- (ID<=4, K<=0, Na<=0.5, Si<=0.1) [RHS<=0.5]` | #2692, #2705, #2781 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2720 `Al <- (ID<=5, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #2758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2742 `Al <- (Ba<=0, ID<=9, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #2748 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2765 `Al <- (Ba<=1, ID<=2, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #2763 | condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #2859 `Al <- (ID<=8, K<=0.2, Na<=0.2, Si<=0) [RHS<=0.4]` | #2792, #2862, #2881, #2886, #2889, #2890, #2894, #2900, #2905 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #2882 `Al <- (ID<=3, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #2793, #2794, #2868, #2883, #2906, #2907, #2911, #2912 | sbilanciata × 6; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #2815 `Al <- (Ca<=2, ID<=1, K<=0, Mg<=0.1, Si<=0.2) [RHS<=0.4]` | #2834, #2838, #2842, #2867, #2872, #2874, #2893, #2895, #2935 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Al, soglia 0.4 | #2899 `Al <- (ID<=2, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #2915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #2937 `Al <- (ID<=2, K<=0, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.3]` | #2945, #2969, #2972, #2975, #2976, #2980, #3002 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Al, soglia 0.3 | #2949 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #2974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.2 | #3026 `Al <- (ID<=1, K<=0.9, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #3042, #3055 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3100 `Si <- (Ca<=1, ID<=2, K<=0.2, Na<=0.3) [RHS<=0.9]` | #3124 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3296 `Si <- (ID<=1, K<=0, Na<=0.2) [RHS<=0.9]` | #3101, #3115 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #3103 `Si <- (Ca<=1, ID<=9, K<=0, Na<=0.1) [RHS<=0.9]` | #3116, #3121 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3293 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #3106, #3107, #3125, #3294 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3108 `Si <- (Ca<=4, ID<=1, Mg<=0, Na<=0.6) [RHS<=0.9]` | #3119, #3122, #3137, #3161, #3192, #3221, #3226, #3261 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #3110 `Si <- (Ca<=2, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.9]` | #3118, #3260 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3111 `Si <- (Ca<=1, ID<=2, Mg<=0, Na<=0.6) [RHS<=0.9]` | #3183, #3262 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3112 `Si <- (Ca<=3, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #3123, #3267 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3113 `Si <- (ID<=2, K<=0.5, Mg<=0, Na<=0.6) [RHS<=0.9]` | #3120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3114 `Si <- (ID<=9, K<=0, Mg<=0, Na<=0.4) [RHS<=0.9]` | #3178, #3184, #3190, #3205, #3251, #3252 | condizione ridondante × 6 |
| RHS=Si, soglia 0.9 | #3135 `Si <- (Al<=0, Ca<=4, ID<=9, K<=0, Mg<=0) [RHS<=0.9]` | #3138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3136 `Si <- (Al<=0.1, Ca<=4, ID<=3, K<=0, Mg<=0.3) [RHS<=0.9]` | #3210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3145 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #3149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3213 `Si <- (Al<=0.2, ID<=4, K<=0, Mg<=0.4, Na<=0.6) [RHS<=0.9]` | #3148 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3172 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #3154, #3208 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3265 `Si <- (Al<=0, ID<=5, Mg<=0.5, Na<=0.7) [RHS<=0.9]` | #3162, #3207, #3219, #3266, #3268, #3323 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3165 `Si <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #3194, #3303, #3310, #3311 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3168 `Si <- (Al<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #3240 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3170 `Si <- (Al<=0.8, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #3204, #3270 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3179 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #3218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3214 `Si <- (Al<=0.3, ID<=9, K<=0, Mg<=0, Na<=0.6) [RHS<=0.9]` | #3216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3237 `Si <- (K<=0.1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #3217, #3229, #3241 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3235 `Si <- (Ca<=0, K<=0.3, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=0.9]` | #3281 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3239 `Si <- (K<=0, Mg<=0, Na<=0.2, Type<=4) [RHS<=0.9]` | #3244, #3248, #3274, #3291, #3330 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3307 `Si <- (Al<=0.1, Mg<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #3250 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3254 `Si <- (Al<=0.1, K<=0.3, Mg<=0, Na<=0.5, Type<=0) [RHS<=0.9]` | #3304 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3257 `Si <- (Al<=0.2, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=0.9]` | #3264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3263 `Si <- (Al<=0.2, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=0.9]` | #3340 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3292 `Si <- (ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.9]` | #3269, #3339 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3352 `Si <- (Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.8]` | #3372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3533 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #3354, #3366 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3362 `Si <- (ID<=5, K<=0.9, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.8]` | #3431, #3621 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #3363 `Si <- (Ca<=1, ID<=9, Mg<=0, Na<=0.1) [RHS<=0.8]` | #3370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3369 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3371 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #3607, #3610 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3532 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #3391, #3404, #3453, #3485, #3491, #3591, #3634 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3403 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #3392, #3393, #3394, #3400, #3530, #3563 | condizione ridondante × 6 |
| RHS=Si, soglia 0.8 | #3395 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.5) [RHS<=0.8]` | #3469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3396 `Si <- (Al<=0.2, Ba<=0, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=0.8]` | #3429 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3399 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0.8]` | #3555, #3559, #3596 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #3606 `Si <- (Ba<=0, K<=0, Mg<=0, Na<=0.2) [RHS<=0.8]` | #3415, #3440, #3511, #3611 | condizione ridondante × 4 |
| RHS=Si, soglia 0.8 | #3493 `Si <- (Al<=0.5, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.8]` | #3417, #3538 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3430 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.5) [RHS<=0.8]` | #3465 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3492 `Si <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.6) [RHS<=0.8]` | #3432, #3466, #3506 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3454 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.8]` | #3456, #3483, #3489, #3592 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3495 `Si <- (Al<=0.1, ID<=7, Mg<=0, Na<=0.7) [RHS<=0.8]` | #3457, #3470 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3494 `Si <- (Al<=0, ID<=8, Mg<=0.1, Na<=0.6) [RHS<=0.8]` | #3459, #3500, #3507, #3622 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #3508 `Si <- (Al<=0.1, ID<=8, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #3462, #3468 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3484 `Si <- (Ba<=0, ID<=4, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.8]` | #3584 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3490 `Si <- (Ba<=0, ID<=8, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #3549 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3496 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #3631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3499 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3618, #3629 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.8 | #3531 `Si <- (ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3632 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3550 `Si <- (Al<=0.2, Ba<=0, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3556 `Si <- (Al<=0.2, Ba<=0, ID<=4, K<=0.3, Mg<=0.1, Na<=0.5) [RHS<=0.8]` | #3597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #3638 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.1) [RHS<=0.7]` | #3642, #3658, #3666, #3667, #3680, #3681, #3702, #3703, #3704 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.7 | #3673 `Si <- (Al<=0.3, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.7]` | #3655, #3683, #3685, #3694 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #3671 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #3689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #3672 `Si <- (Al<=0.7, Ca<=1, ID<=5, K<=0, Na<=0.1) [RHS<=0.7]` | #3684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #3674 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0, Na<=0.7) [RHS<=0.7]` | #3686, #3690, #3692 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.7 | #3706 `Si <- (Al<=0.3, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.7]` | #3707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #3719 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #3755, #3756, #3758 | condizione ridondante × 3 |
| RHS=Si, soglia 0.6 | #3720 `Si <- (ID<=1, K<=0, Na<=0.1) [RHS<=0.6]` | #3723, #3729 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #3725 `Si <- (Ca<=1, ID<=1, K<=0.1, Na<=0.1) [RHS<=0.6]` | #3730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #3740 `Si <- (Al<=0.2, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.6]` | #3732, #3742 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #3782 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #3792, #3793, #3804, #3816, #3829 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3986 `K <- (Al<=0.7, Ba<=0, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=0.9]` | #3930, #3952, #3953, #3989, #3991 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #3985 `K <- (Al<=0.4, Ca<=1, Mg<=0.9, Type<=0) [RHS<=0.9]` | #3932, #4001 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #3980 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #3936, #3937, #3938, #3939, #3940, #3979, #4020 | condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #4004 `K <- (Al<=0.7, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.9]` | #3941, #3949, #3960, #3997, #4000, #4003, #4007, #4010, #4017 | sbilanciata × 8; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3998 `K <- (Ca<=1, Na<=0.9, Si<=0.9, Type<=2) [RHS<=0.9]` | #3942, #3946, #3950, #3958, #3999, #4018, #4029 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #3984 `K <- (Al<=0.5, Ca<=0, Mg<=0.9, Type<=0) [RHS<=0.9]` | #3944, #3945 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #3947 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #4025, #4028 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #3966 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=0.9) [RHS<=0.9]` | #3951, #3955, #3967, #3975, #3977, #3990 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #3959 `K <- (Al<=0.3, Ca<=1, Mg<=0.9, Si<=0.9) [RHS<=0.9]` | #3954, #3964, #3974, #4002, #4009, #4014 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #3965 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #3956, #3969, #3976, #3987, #3992, #3993 | condizione ridondante × 6 |
| RHS=K, soglia 0.9 | #3981 `K <- (Ca<=0, Mg<=0.9, Na<=0.9) [RHS<=0.9]` | #3968, #3988, #3996, #4015, #4016 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.9 | #4024 `K <- (Ba<=0, Ca<=2, Si<=0.9, Type<=0) [RHS<=0.9]` | #3971, #4026 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3978 `K <- (Al<=0.8, Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=0.9]` | #3994 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3995 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #3983, #4023 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #4005 `K <- (Al<=0.9, Ca<=1, Si<=0.4, Type<=4) [RHS<=0.9]` | #4012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #4008 `K <- (Al<=0.3, Ca<=1, Si<=0.6, Type<=5) [RHS<=0.9]` | #4013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #4011 `K <- (Al<=0.7, Ba<=2, Ca<=1, Si<=0.5) [RHS<=0.9]` | #4019 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #4022 `K <- (Ba<=1, Ca<=3, Si<=0, Type<=3) [RHS<=0.9]` | #4027 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4031 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #4282 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4036 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #4161 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4148 `K <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.9) [RHS<=0.8]` | #4037, #4160, #4162 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4150 `K <- (Ca<=1, Mg<=0.9, Si<=0.3) [RHS<=0.8]` | #4038, #4232, #4240, #4262 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4112 `K <- (Al<=0.8, Ba<=0, Mg<=0.9, Na<=0.5, Type<=3) [RHS<=0.8]` | #4039 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4041 `K <- (Ba<=0, ID<=9, Mg<=0.9, Si<=0.9) [RHS<=0.8]` | #4086, #4088, #4093, #4218, #4220, #4245, #4246 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.8 | #4043 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #4197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4283 `K <- (Ca<=1, ID<=9, Na<=0.8) [RHS<=0.8]` | #4044, #4087, #4103, #4129, #4259, #4284 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4134 `K <- (Ba<=0, Na<=0.9, Si<=0.1, Type<=2) [RHS<=0.8]` | #4045, #4084, #4135 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4063 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.2) [RHS<=0.8]` | #4047, #4057, #4114, #4120, #4189 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #4169 `K <- (Al<=0.1, Ca<=1, Na<=0.8, Type<=4) [RHS<=0.8]` | #4048, #4053, #4247 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4154 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.5, Si<=0.9) [RHS<=0.8]` | #4049, #4119, #4158, #4188 | sbilanciata × 4 |
| RHS=K, soglia 0.8 | #4124 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.3, Type<=5) [RHS<=0.8]` | #4050, #4125 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4194 `K <- (Ca<=1, Mg<=0.9, Na<=0.5) [RHS<=0.8]` | #4051, #4056, #4059, #4235, #4255 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #4052 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.4, Type<=1) [RHS<=0.8]` | #4227 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4078 `K <- (Al<=0, Ca<=1, Si<=0.9) [RHS<=0.8]` | #4054, #4098, #4170 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4241 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #4055, #4107, #4116, #4186, #4199, #4200, #4243 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4060 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #4242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4061 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #4115, #4173, #4178, #4179, #4192, #4225, #4228 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #4062 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #4113, #4121, #4147, #4155, #4190, #4224, #4226 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4064 `K <- (Al<=0.9, Ba<=0, ID<=9, Na<=0.1) [RHS<=0.8]` | #4278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4065 `K <- (Ca<=2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4275 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4138 `K <- (Al<=0.7, Ca<=1, Mg<=0.5, Si<=0.5) [RHS<=0.8]` | #4066, #4163 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4067 `K <- (Ca<=0, Na<=0.1) [RHS<=0.8]` | #4215, #4222, #4264 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4167 `K <- (Al<=0.5, Ba<=0, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #4068, #4069, #4095, #4157, #4206 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #4070 `K <- (Ba<=0, Ca<=2, ID<=8, Mg<=0.2) [RHS<=0.8]` | #4091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4221 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #4071, #4089, #4137, #4217, #4257, #4266 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4074 `K <- (Ba<=0, ID<=2, Si<=0.9) [RHS<=0.8]` | #4072, #4204 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4073 `K <- (Ba<=0, ID<=4, Si<=0.7) [RHS<=0.8]` | #4205, #4279 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4077 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #4164, #4231 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4229 `K <- (Ca<=1, Na<=0.5, Type<=0) [RHS<=0.8]` | #4079, #4083, #4172 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4271 `K <- (Ba<=0, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=0.8]` | #4081, #4272 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4145 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.9) [RHS<=0.8]` | #4082, #4175, #4176 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4090 `K <- (Al<=0.4, Ba<=0, ID<=9, Mg<=0.9) [RHS<=0.8]` | #4140, #4151, #4212, #4219 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4092 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=0.8) [RHS<=0.8]` | #4136, #4153, #4211 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4096 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #4127, #4133 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4097 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4101, #4130, #4202 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4233 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #4099, #4254 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4102 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4100, #4141, #4142, #4244, #4281 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4117 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.9, Type<=4) [RHS<=0.8]` | #4181, #4182 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4187 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=0.8, Na<=0.5) [RHS<=0.8]` | #4118, #4159 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4123 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.5, Type<=4) [RHS<=0.8]` | #4191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4126 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #4131, #4234 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #4128 `K <- (Al<=0.8, Ba<=0, ID<=3) [RHS<=0.8]` | #4216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4139 `K <- (Al<=0.3, Ca<=1, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #4183 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4268 `K <- (Al<=0.4, Ca<=1, ID<=9, Mg<=0.9) [RHS<=0.8]` | #4144, #4210 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4149 `K <- (Ca<=0, Si<=0.3) [RHS<=0.8]` | #4230 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4276 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4156 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4165 `K <- (Al<=0.4, Ba<=0, Mg<=0.9, Si<=0.3) [RHS<=0.8]` | #4250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4166 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #4177 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4238 `K <- (Al<=0.2, Ca<=1, Si<=0.9, Type<=4) [RHS<=0.8]` | #4168, #4249 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4270 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #4171, #4198 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4180 `K <- (Al<=0.9, Ba<=0, Ca<=3, Mg<=0.3, Na<=0.6) [RHS<=0.8]` | #4185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4196 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #4193, #4251, #4260, #4274 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #4195 `K <- (Ca<=0, Mg<=0.5, Na<=0.9) [RHS<=0.8]` | #4209, #4252, #4253 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4208 `K <- (Ba<=0, Na<=0.9, Si<=0) [RHS<=0.8]` | #4237 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4213 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #4265 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4236 `K <- (Al<=0.5, Ca<=4, Si<=0, Type<=4) [RHS<=0.8]` | #4239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4263 `K <- (Al<=0.9, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #4256 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4309 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #4285, #4286, #4333, #4334, #4572 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #4288 `K <- (Al<=0.9, Ca<=1, Fe<=0, ID<=9, Si<=0.4) [RHS<=0.7]` | #4489 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4472 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #4289, #4435 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4426 `K <- (Ca<=2, ID<=9, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #4290, #4291, #4412, #4413, #4500, #4513, #4520, #4521, #4653 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #4445 `K <- (Ca<=1, ID<=9, Si<=0.1) [RHS<=0.7]` | #4292, #4414, #4427, #4501, #4516, #4519, #4553, #4654 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #4364 `K <- (Ba<=0, ID<=9, Si<=0.1) [RHS<=0.7]` | #4293, #4298, #4416, #4598 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4295 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=0.9) [RHS<=0.7]` | #4504 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4296 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #4506, #4507, #4652, #4659, #4712 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #4297 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #4318, #4381, #4658, #4711 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4299 `K <- (Al<=0.5, Ba<=0, Ca<=2, Na<=0.9, Si<=0.3, Type<=3) [RHS<=0.7]` | #4660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4636 `K <- (Al<=0.2, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.7]` | #4300, #4395, #4434, #4630, #4673 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4647 `K <- (Ca<=1, Na<=0.5, Si<=0.4, Type<=4) [RHS<=0.7]` | #4301, #4350, #4663, #4693 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4380 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #4302, #4317, #4319, #4577 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4303 `K <- (Al<=0.3, Ba<=0, ID<=9, Mg<=0.9, Si<=0.4) [RHS<=0.7]` | #4622, #4623 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4514 `K <- (Ba<=0, ID<=9, Mg<=0.9, Na<=0.9, Si<=0.4) [RHS<=0.7]` | #4304, #4336, #4655 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4305 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #4374, #4376, #4602 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4306 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Type<=0) [RHS<=0.7]` | #4328, #4589, #4633, #4637 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4308 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Type<=1) [RHS<=0.7]` | #4455, #4563, #4568, #4581, #4603 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #4314 `K <- (Ca<=1, ID<=4, Mg<=0.7, Na<=0.9) [RHS<=0.7]` | #4586 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4384 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.9) [RHS<=0.7]` | #4316, #4383, #4430, #4549, #4578, #4616 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4320 `K <- (Al<=0.9, Ba<=0, Si<=0, Type<=2) [RHS<=0.7]` | #4649, #4694 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4714 `K <- (Ba<=0, Ca<=2, Si<=0.1, Type<=3) [RHS<=0.7]` | #4321, #4370, #4421, #4475, #4606, #4631, #4640, #4648, #4665 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4618 `K <- (Al<=0.2, Ca<=0, ID<=9) [RHS<=0.7]` | #4322, #4392, #4447, #4530, #4531, #4620, #4730, #4731 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4585 `K <- (Ca<=0, Fe<=0, Si<=0.3) [RHS<=0.7]` | #4323, #4348, #4396, #4720 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4324 `K <- (Al<=0.6, Ba<=0, Si<=0) [RHS<=0.7]` | #4632, #4634, #4642 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4388 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.8) [RHS<=0.7]` | #4326, #4337, #4355, #4473, #4487, #4502, #4534, #4612 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4645 `K <- (Al<=0.1, Ca<=1, Si<=0.9, Type<=0) [RHS<=0.7]` | #4327, #4332 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4394 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #4331 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4684 `K <- (Al<=0.1, Ba<=1, Ca<=1, Fe<=0, Si<=0.9) [RHS<=0.7]` | #4338, #4688 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4685 `K <- (Al<=0.2, Ba<=1, Ca<=1, Fe<=0, Si<=0.7) [RHS<=0.7]` | #4339, #4340, #4625, #4686, #4690 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4341 `K <- (Al<=0.5, Ca<=1, Fe<=0, Si<=0.3, Type<=4) [RHS<=0.7]` | #4372, #4626, #4627, #4687, #4691 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4342 `K <- (Al<=0.8, Si<=0, Type<=0) [RHS<=0.7]` | #4393, #4718, #4735 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4344 `K <- (Ca<=1, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=0.7]` | #4349, #4646, #4692 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4345 `K <- (Ca<=1, Mg<=0.2, Na<=0.9, Si<=0.5) [RHS<=0.7]` | #4351, #4573 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4499 `K <- (Al<=0.9, Ca<=1, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #4346, #4557, #4570 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4347 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #4352, #4390, #4565, #4607, #4664, #4716 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #4354 `K <- (Ba<=0, Ca<=2, ID<=3, Mg<=0.7) [RHS<=0.7]` | #4385, #4462, #4488 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4539 `K <- (Ba<=0, ID<=2, Si<=0.9, Type<=0) [RHS<=0.7]` | #4356, #4387, #4505, #4533, #4706, #4724 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4357 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #4399, #4471, #4611, #4635, #4672, #4677 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4358 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #4678 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4359 `K <- (Al<=0.2, Ca<=0, Si<=0.9) [RHS<=0.7]` | #4400, #4403, #4701 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4360 `K <- (Al<=0.3, Ca<=0, Si<=0.3) [RHS<=0.7]` | #4361, #4373, #4375, #4588 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4363 `K <- (Ba<=0, ID<=1, Si<=0.9) [RHS<=0.7]` | #4446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4523 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #4365, #4574, #4576 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4524 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4) [RHS<=0.7]` | #4366, #4529, #4567, #4575 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4641 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #4367, #4378, #4601, #4629, #4643 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4368 `K <- (Ba<=0, Mg<=0.9, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #4369, #4377, #4604 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4666 `K <- (Ca<=2, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #4371, #4465, #4466 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4379 `K <- (Ba<=0, Ca<=3, Na<=0.9, Si<=0.2, Type<=0) [RHS<=0.7]` | #4605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4386 `K <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.9) [RHS<=0.7]` | #4431, #4550 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4409 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #4389, #4444, #4452 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4443 `K <- (Al<=0.9, Ba<=0, Fe<=0, ID<=5, Mg<=0.9) [RHS<=0.7]` | #4391, #4442 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4397 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #4571 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4398 `K <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.9) [RHS<=0.7]` | #4436 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4401 `K <- (Al<=0.5, Ca<=2, Na<=0.9, Si<=0) [RHS<=0.7]` | #4461, #4481, #4668 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4404 `K <- (Al<=0.4, Ca<=1, Na<=0.8, Si<=0.3) [RHS<=0.7]` | #4433, #4474 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4405 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #4418 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4717 `K <- (Al<=0.1, Mg<=0.9, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #4406, #4437 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4721 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #4407 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4408 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #4451 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4410 `K <- (Ba<=0, Fe<=0, ID<=2, Si<=0.9) [RHS<=0.7]` | #4518 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4707 `K <- (Al<=0.2, Ca<=1, ID<=9, Mg<=0.9) [RHS<=0.7]` | #4415, #4615 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4459 `K <- (Al<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #4417, #4458, #4483, #4713, #4715 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4477 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #4420, #4661 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4425 `K <- (Ca<=1, ID<=9, Na<=0.9, Si<=0.4) [RHS<=0.7]` | #4429, #4469, #4657 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4610 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #4432, #4479, #4494, #4699 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4438 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #4566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4564 `K <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=0.7]` | #4439, #4569 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4448 `K <- (Ba<=0, Ca<=1, Fe<=0, ID<=4) [RHS<=0.7]` | #4493, #4517 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4449 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=3) [RHS<=0.7]` | #4453, #4491 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4450 `K <- (Ba<=0, Ca<=3, Fe<=0, ID<=2) [RHS<=0.7]` | #4454 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4460 `K <- (Al<=0.1, Na<=0.4, Si<=0.2, Type<=1) [RHS<=0.7]` | #4594 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4463 `K <- (Al<=0.9, Ba<=0, ID<=1) [RHS<=0.7]` | #4619, #4624 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4484 `K <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=3) [RHS<=0.7]` | #4478, #4480, #4662 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4485 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #4671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4495 `K <- (Al<=0.4, Ca<=1, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #4561, #4562 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4496 `K <- (Al<=0.3, Ca<=1, Mg<=0.9, Si<=0.3) [RHS<=0.7]` | #4600, #4638, #4674 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4497 `K <- (Al<=0.4, Ca<=1, Mg<=0.9, Si<=0.2) [RHS<=0.7]` | #4639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4547 `K <- (Ca<=0, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #4498 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4727 `K <- (Ba<=1, ID<=7, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #4503 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4650 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.9, Si<=0.5) [RHS<=0.7]` | #4508, #4509, #4512, #4590 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4511 `K <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #4651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4515 `K <- (Ba<=1, ID<=7, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #4522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4587 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #4526, #4528, #4559, #4656 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4722 `K <- (Ca<=2, Na<=0.4, Si<=0) [RHS<=0.7]` | #4527 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4537 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #4532, #4597 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4535 `K <- (Al<=0.1, ID<=9, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #4536, #4599 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4538 `K <- (Ba<=0, ID<=4, Si<=0.7, Type<=0) [RHS<=0.7]` | #4725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4541 `K <- (Al<=0.4, Ca<=1, ID<=6, Si<=0.9) [RHS<=0.7]` | #4621 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4543 `K <- (Al<=0.2, Ca<=1, ID<=9, Si<=0.5) [RHS<=0.7]` | #4545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4544 `K <- (Al<=0.4, Ca<=1, ID<=9, Si<=0.2) [RHS<=0.7]` | #4726 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4546 `K <- (Ca<=0, Si<=0.1) [RHS<=0.7]` | #4719 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4704 `K <- (Ca<=1, Si<=0.1, Type<=4) [RHS<=0.7]` | #4548, #4676 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4675 `K <- (Al<=0.4, Ba<=0, Ca<=2, Si<=0.2) [RHS<=0.7]` | #4558, #4592, #4595, #4670 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4560 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #4679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4591 `K <- (Al<=0.6, Ba<=0, Na<=0.7, Si<=0.2, Type<=3) [RHS<=0.7]` | #4593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4608 `K <- (Ba<=0, Na<=0.8, Si<=0) [RHS<=0.7]` | #4667, #4681, #4695, #4703 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4609 `K <- (Al<=0.3, Ca<=0, Mg<=0.5) [RHS<=0.7]` | #4705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4682 `K <- (Ca<=1, ID<=6, Si<=0.9, Type<=0) [RHS<=0.7]` | #4698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4737 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #5497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4738 `K <- (Al<=0.2, ID<=3, Na<=0.4) [RHS<=0.6]` | #4908, #5123, #5131, #5486 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4739 `K <- (Al<=0, ID<=9, Na<=0.1) [RHS<=0.6]` | #4910, #5115, #5117, #5135 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4740 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #4815 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4741 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #4839, #5490 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5006 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4742 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5452 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4743, #5349 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4775 `K <- (Ba<=0, ID<=2, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #4744, #5285 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4918 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #4745, #4747, #5086, #5220, #5221, #5229, #5238, #5370 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #4746 `K <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #5103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4752 `K <- (Al<=0.8, Ba<=0, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #4748, #5089, #5228 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #4749 `K <- (Al<=0.8, Ba<=0, ID<=9, Mg<=0.1, Si<=0.9) [RHS<=0.6]` | #4922 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4921 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.4) [RHS<=0.6]` | #4750, #5225, #5372 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5292 `K <- (Al<=0.6, Ba<=0, Ca<=2, ID<=5, Na<=0.8) [RHS<=0.6]` | #4751, #5087, #5219, #5226, #5291, #5293, #5335, #5341 | sbilanciata × 7; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4776 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #4753, #5090, #5091 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5014 `K <- (Ca<=1, ID<=5, Si<=0.1) [RHS<=0.6]` | #4754, #4756, #4974, #4999, #5101, #5105, #5118, #5338 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #4758 `K <- (Al<=0.5, ID<=7, Mg<=0.9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4755, #4765 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4969 `K <- (Al<=0.2, Ca<=2, ID<=9, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4757, #4760, #4841, #5296, #5297 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4993 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4759, #4968, #5211, #5214 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4991 `K <- (Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4761, #4768, #4842, #4930, #4975, #5099 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #5098 `K <- (Ba<=1, ID<=9, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #4762, #5216 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5388 `K <- (Ca<=1, ID<=9, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #4764, #5102, #5218 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4766 `K <- (Al<=0.5, ID<=9, Mg<=0.9, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #5055 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4769 `K <- (Al<=0.1, ID<=9, Mg<=0.4, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #4970 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5247 `K <- (Al<=0, Ca<=1, Mg<=0.9, Type<=3) [RHS<=0.6]` | #4770, #4791, #5315, #5316, #5391 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4771 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #4792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4772 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Na<=0.3) [RHS<=0.6]` | #4820, #4824, #4951, #5393 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5239 `K <- (Ca<=1, Mg<=0.9, Na<=0) [RHS<=0.6]` | #4773, #4829, #4859, #5145 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5148 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #4774, #5397 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4777 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #5339, #5340, #5417 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5140 `K <- (Ba<=0, ID<=4, Si<=0.3, Type<=0) [RHS<=0.6]` | #4779, #5479 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4846 `K <- (Al<=0.7, Si<=0, Type<=0) [RHS<=0.6]` | #4780, #4878, #4884, #4940, #5024, #5138, #5259, #5274, #5376, #5402, #5418, #5456, #5475 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4882 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #4781, #5000, #5016, #5276, #5390, #5488 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4782 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #4960, #5065, #5467 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4783 `K <- (Al<=0, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #4786, #5079, #5194, #5350 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4784 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #5170, #5207 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5451 `K <- (Ca<=1, Na<=0, Si<=0.9) [RHS<=0.6]` | #4785, #4827, #4952, #4961, #5025, #5332, #5351 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4787 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #4957, #5473 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4789 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4953, #5009, #5262, #5458 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4793 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #5250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4794 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #5022, #5173, #5237, #5272 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4796 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #4825, #5499 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4799 `K <- (Ca<=1, ID<=4, Mg<=0.9, Na<=0.8) [RHS<=0.6]` | #4800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4801 `K <- (Ca<=1, ID<=3, Mg<=0.9, Na<=0.8) [RHS<=0.6]` | #4989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4927 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.1) [RHS<=0.6]` | #4803, #4835, #5231, #5482 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4804 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #5233 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4806 `K <- (Ca<=2, ID<=3, Mg<=0.9, Na<=0.4) [RHS<=0.6]` | #4995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4919 `K <- (Al<=0.4, Ba<=0, ID<=5, Mg<=0.9) [RHS<=0.6]` | #4807, #4917, #5108, #5168, #5230, #5403 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #4843 `K <- (Al<=0, Na<=0.1, Type<=3) [RHS<=0.6]` | #4808, #5202, #5333 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4809 `K <- (Al<=0.6, Ba<=0, Si<=0, Type<=3) [RHS<=0.6]` | #4868, #4949, #5311, #5319 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5160 `K <- (Ca<=2, Mg<=0.9, Si<=0) [RHS<=0.6]` | #4810, #4852, #4902, #5324 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4886 `K <- (Ba<=0, Mg<=0.4, Na<=0.9, Si<=0.4, Type<=0) [RHS<=0.6]` | #4811, #4865, #5268, #5360 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4948 `K <- (Al<=0, Ca<=1, Na<=0.5, Si<=0.9) [RHS<=0.6]` | #4816, #4817, #5003 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4818 `K <- (Al<=0, Ba<=1, Ca<=1, Na<=0.9, Type<=0) [RHS<=0.6]` | #4821, #5260 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4947 `K <- (Al<=0.1, Ca<=1, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #4819, #4823, #4950, #5005 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4822 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.2, Type<=3) [RHS<=0.6]` | #5004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4826 `K <- (Ba<=0, Ca<=2, Na<=0, Type<=0) [RHS<=0.6]` | #5073, #5075, #5169, #5325 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5241 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #4828 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4830 `K <- (Al<=0.8, Ba<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #4924 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4831 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #4832, #4925, #5282, #5478 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5035 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #4833, #5104 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4834 `K <- (Al<=0.9, Ba<=0, ID<=9, Na<=0) [RHS<=0.6]` | #4926, #4990, #4996, #5133, #5232, #5483, #5485 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4837 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #4909, #4936, #5116, #5126 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #4871 `K <- (Ba<=0, Ca<=4, ID<=1, Mg<=0.4) [RHS<=0.6]` | #4840, #4913, #4928, #5284 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4847 `K <- (Al<=0.5, Si<=0, Type<=1) [RHS<=0.6]` | #4962 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4848 `K <- (Ca<=0, Mg<=0.4, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #4867, #5252 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5162 `K <- (Ca<=0, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #4849 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4850 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #5142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4851 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #4854, #5082, #5358, #5443 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4853 `K <- (Ca<=1, Mg<=0.2, Na<=0.5, Si<=0.9) [RHS<=0.6]` | #5146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4855 `K <- (Ca<=2, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #5149, #5178, #5457, #5459 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4856 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #4889, #5041, #5359 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5278 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4857, #4954, #5030, #5062, #5326, #5353 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #4858 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5367 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5431 `K <- (Al<=0.8, Ca<=1, Mg<=0.4, Na<=0.9, Si<=0.4) [RHS<=0.6]` | #4861, #5171, #5273 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #4863 `K <- (Al<=0.9, Ca<=1, Mg<=0.2, Si<=0.7, Type<=0) [RHS<=0.6]` | #4864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5083 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #4866 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4869 `K <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.3) [RHS<=0.6]` | #5111, #5369 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5416 `K <- (Al<=0.7, Ca<=1, ID<=3, Mg<=0.3) [RHS<=0.6]` | #4870, #5375 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4880 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #5266 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5157 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #4883, #4906, #5186, #5189 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5019 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=0.6]` | #4885, #5267, #5304, #5305, #5306, #5342 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5144 `K <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.8) [RHS<=0.6]` | #4887, #5174, #5203, #5204, #5205, #5206 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #5322 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #4888, #4981, #5366 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4890 `K <- (Ba<=0, Mg<=0.9, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #4903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5245 `K <- (Ba<=0, Mg<=0.5, Si<=0) [RHS<=0.6]` | #4891, #4904, #5070, #5072, #5143, #5196, #5310, #5312, #5314, #5320, #5321, #5323, #5377, #5401, #5420, #5421, #5422, #5424 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5365 `K <- (Ca<=2, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #4893, #5039, #5046 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5277 `K <- (Ba<=0, Na<=0.3, Si<=0) [RHS<=0.6]` | #4894 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5141 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #4895, #5044, #5347, #5363 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5248 `K <- (Al<=0.3, Ca<=0, Mg<=0.4, Type<=3) [RHS<=0.6]` | #4896, #4898, #5249 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5018 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.8, Type<=0) [RHS<=0.6]` | #4897, #5271, #5307 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4899 `K <- (Al<=0.8, Mg<=0.1, Si<=0) [RHS<=0.6]` | #5151, #5471, #5474 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4900 `K <- (Al<=0.4, Mg<=0.2, Si<=0) [RHS<=0.6]` | #5257 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5069 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #4901, #5059, #5254, #5264 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5029 `K <- (Al<=0.7, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #4905, #5071 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4911 `K <- (Al<=0.8, ID<=3, Mg<=0.9, Na<=0.2) [RHS<=0.6]` | #5484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4912 `K <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #5095 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4915 `K <- (Al<=0, Ba<=0, ID<=9, Mg<=0.9) [RHS<=0.6]` | #5106, #5165, #5289, #5413 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4916 `K <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.4) [RHS<=0.6]` | #4920 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4941 `K <- (Ba<=1, ID<=2, Na<=0.1) [RHS<=0.6]` | #4929 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4932 `K <- (Al<=0.9, Ba<=0, Fe<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #5012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4935 `K <- (Al<=0.5, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #4933, #5270, #5432 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #4939 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #5011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4956 `K <- (Al<=0, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #5461 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4958 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #5352 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4959 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #5028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5386 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #4965, #4984, #5052, #5426 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4987 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #4966, #5088, #5212, #5227, #5294, #5336, #5427 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #4988 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4967 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5137 `K <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4971, #4972, #5119, #5120, #5477 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4973 `K <- (Al<=0.8, Ca<=3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #5121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5023 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #4976 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5253 `K <- (Ca<=1, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #4977, #5419 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5460 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #4978, #5433 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4982 `K <- (Al<=0.2, Mg<=0.9, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #5058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5356 `K <- (Ca<=1, ID<=5, Si<=0.3, Type<=0) [RHS<=0.6]` | #4985, #5385 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4994 `K <- (Ca<=2, ID<=6, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #5124, #5492 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5487 `K <- (Ba<=1, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #4997, #5128 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5476 `K <- (Ba<=1, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #4998, #5129 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5295 `K <- (Al<=0.7, Ba<=0, Ca<=2, ID<=6, Na<=0.3) [RHS<=0.6]` | #5001, #5223, #5337 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5184 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #5007, #5183 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5331 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.6]` | #5008, #5255 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5063 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #5010, #5037, #5185, #5348 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5395 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.9) [RHS<=0.6]` | #5021, #5084, #5172, #5236 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5027 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #5074 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5033 `K <- (Al<=0.5, Na<=0.9, Si<=0, Type<=3) [RHS<=0.6]` | #5313, #5378, #5380 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5034 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #5107 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5328 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #5036, #5045, #5066, #5067, #5343, #5361, #5364 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #5179 `K <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #5038, #5344, #5439 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5061 `K <- (Al<=0.8, Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #5040, #5064 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5445 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5042, #5043, #5182, #5345, #5346, #5442 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5387 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #5048, #5051, #5053, #5217, #5430 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #5049 `K <- (Al<=0.9, Ca<=1, ID<=9, Mg<=0.1, Si<=0.9) [RHS<=0.6]` | #5050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5054 `K <- (Al<=0.7, Ca<=1, ID<=6, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #5429 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5056 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #5164, #5279 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5327 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #5060, #5068, #5362 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5076 `K <- (Ba<=1, Na<=0.6, Si<=0, Type<=0) [RHS<=0.6]` | #5468, #5480 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5453 `K <- (Ca<=2, Na<=0, Si<=0.4) [RHS<=0.6]` | #5077 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5080 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #5197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5081 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #5193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5092 `K <- (Ba<=0, ID<=6, Mg<=0.3, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #5213 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5093 `K <- (Ba<=1, ID<=5, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #5094, #5096 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5097 `K <- (Ba<=0, ID<=4, Mg<=0.4, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #5283 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5210 `K <- (Al<=0.2, Ca<=0, Na<=0.1) [RHS<=0.6]` | #5110, #5494 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5125 `K <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #5134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5132 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5127, #5489 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5136 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #5491 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5139 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #5481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5150 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5176, #5435 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5152 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5175, #5434 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5153 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #5180, #5437 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5154 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #5462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5246 `K <- (Ba<=1, Mg<=0.1, Si<=0) [RHS<=0.6]` | #5155, #5158, #5400, #5449, #5450 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5159 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #5187, #5190, #5191 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5161 `K <- (Ca<=0, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #5280, #5392 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5177 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5438 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5181 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #5441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5470 `K <- (Al<=0.7, Mg<=0.4, Na<=0, Si<=0.5) [RHS<=0.6]` | #5188 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5192 `K <- (Al<=0.3, Ba<=2, Mg<=0.4, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #5446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5200 `K <- (Al<=0, Ca<=2, Na<=0.4, Type<=4) [RHS<=0.6]` | #5357 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5222 `K <- (Al<=0.9, Ba<=0, ID<=5, Mg<=0.9, Na<=0.4) [RHS<=0.6]` | #5224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5251 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Type<=3) [RHS<=0.6]` | #5396 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5368 `K <- (Ba<=2, Ca<=1, Na<=0.6, Si<=0) [RHS<=0.6]` | #5256, #5258, #5379, #5381 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5261 `K <- (Al<=0.5, Ba<=2, Na<=0.3, Si<=0.2, Type<=3) [RHS<=0.6]` | #5263 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5300 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #5408 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5301 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #5404, #5410 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5330 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #5334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5411 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #5371, #5428 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5412 `K <- (Al<=0.2, Ca<=1, ID<=9, Mg<=0.4) [RHS<=0.6]` | #5415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5463 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5436 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5747 `K <- (Ca<=1, ID<=2, Na<=0.1) [RHS<=0.5]` | #5500, #5504, #5546, #5557, #5600 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #5501 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #5525, #5547, #5590, #5597, #5633, #5706, #5732 | condizione ridondante × 7 |
| RHS=K, soglia 0.5 | #5502 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #5559, #5592, #5608, #5724, #5741 | condizione ridondante × 5 |
| RHS=K, soglia 0.5 | #5573 `K <- (Al<=0, Ba<=0, ID<=9, Si<=0.2) [RHS<=0.5]` | #5505, #5506, #5541, #5577, #5611, #5612, #5623, #5625, #5687, #5751, #5753 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5689 `K <- (Al<=0.1, Ca<=1, ID<=8, Mg<=0.9, Na<=0.2) [RHS<=0.5]` | #5509, #5537, #5603, #5624, #5628 | sbilanciata × 5 |
| RHS=K, soglia 0.5 | #5740 `K <- (Al<=0.2, ID<=8, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #5511, #5626, #5693, #5715, #5716, #5738 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #5528 `K <- (Ca<=1, ID<=8, Mg<=0.9, Na<=0) [RHS<=0.5]` | #5512, #5534, #5560, #5595, #5599, #5601, #5602, #5620, #5639, #5643, #5709, #5712, #5714, #5739, #5743 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 5 |
| RHS=K, soglia 0.5 | #5723 `K <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.1) [RHS<=0.5]` | #5513, #5543, #5685 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #5707 `K <- (Ba<=0, ID<=9, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #5514, #5711 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5696 `K <- (Al<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #5516, #5571, #5674 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #5523 `K <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0.5]` | #5581, #5652, #5669, #5698, #5702, #5720 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5566 `K <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #5532, #5567, #5569, #5661, #5700, #5718 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5533 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.3, Si<=0.8) [RHS<=0.5]` | #5575, #5648 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5535 `K <- (Al<=0.9, Ba<=0, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #5596, #5679 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5536 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #5680 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5640 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #5544, #5561, #5621, #5682, #5692, #5710 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #5568 `K <- (Ca<=2, Mg<=0.1, Na<=0, Si<=0.3) [RHS<=0.5]` | #5699, #5719 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5591 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.4) [RHS<=0.5]` | #5670 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5593 `K <- (Al<=0, ID<=8, Mg<=0.9, Na<=0.5) [RHS<=0.5]` | #5631, #5729, #5731, #5736 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5606 `K <- (Al<=0.1, Ca<=1, ID<=1) [RHS<=0.5]` | #5660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5634 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #5629, #5630, #5642, #5704, #5705, #5733, #5737 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #5697 `K <- (Al<=0.8, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #5721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5748 `K <- (Ca<=0, ID<=6, Na<=0.2) [RHS<=0.5]` | #5725 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #5754 `K <- (Al<=0.1, ID<=1, Na<=0.3) [RHS<=0.4]` | #5917 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #5756 `K <- (Al<=0, ID<=8, Na<=0.1) [RHS<=0.4]` | #5919 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #5759 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.4]` | #5846, #5847, #5874, #5876 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #5762 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.2) [RHS<=0.4]` | #5860, #5861, #5862, #5863, #5864 | condizione ridondante × 5 |
| RHS=K, soglia 0.4 | #5821 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0.4]` | #5764, #5767, #5827 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #5921 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #5765, #5804 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #5769 `K <- (Al<=0, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #5837, #5867, #5902 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #5794 `K <- (Al<=0.1, Ba<=0, ID<=1, Na<=0.7, Si<=0.7) [RHS<=0.4]` | #5852, #5858, #5914 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #5831 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #5918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #5872 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.2) [RHS<=0.4]` | #5894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #5893 `K <- (Al<=0.4, Mg<=0.2, Na<=0, Si<=0.1) [RHS<=0.4]` | #5897 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #5930 `K <- (Al<=0.6, ID<=1, Na<=0.1) [RHS<=0.3]` | #5946, #5960, #5983 | condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #6012 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #5938, #5939, #5955, #5956, #6035, #6037, #6043, #6055 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #5950 `K <- (Al<=0, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.1) [RHS<=0.3]` | #5969, #6013 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #6057 `K <- (Al<=0, ID<=9, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #5965, #5968, #5987, #6001, #6048, #6051 | condizione ridondante × 6 |
| RHS=K, soglia 0.3 | #6050 `K <- (Al<=0.1, ID<=6, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.3]` | #5966 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #5974 `K <- (Al<=0.1, Ca<=1, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.3]` | #5978, #6004 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #5989 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.3]` | #6047, #6053, #6054 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.3 | #6014 `K <- (Al<=0, Ca<=1, ID<=9, Si<=0.2, Type<=0) [RHS<=0.3]` | #6042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #6152 `K <- (Al<=0, ID<=8, Mg<=0.9, Na<=0.1) [RHS<=0.2]` | #6079, #6083, #6182, #6261, #6266, #6273 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.2 | #6225 `K <- (Al<=0.1, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #6173, #6175 | condizione ridondante × 2 |
| RHS=Ca, soglia 9 | #6459 `Ca <- (Type<=2) [RHS<=9]` | #6463, #6467, #6469 | condizione ridondante × 3 |
| RHS=Ca, soglia 8 | #6479 `Ca <- (Al<=0.9, Na<=0.9) [RHS<=8]` | #6474, #6477 | sbilanciata × 2 |
| RHS=Ca, soglia 8 | #6478 `Ca <- (Al<=0.9, Si<=0.9) [RHS<=8]` | #6480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #6482 `Ca <- (Al<=0.6, Mg<=0.9) [RHS<=8]` | #6483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6487 `Ca <- (ID<=9, K<=0.5, Na<=0.7) [RHS<=7]` | #6484, #6485 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #6507 `Ca <- (ID<=8, Na<=0.7) [RHS<=7]` | #6486 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6488 `Ca <- (Al<=0.8, Na<=0.9, Si<=0.9) [RHS<=7]` | #6515, #6540 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #6530 `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.9) [RHS<=7]` | #6490, #6516 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #6542 `Ca <- (Al<=0.2, Mg<=0.9) [RHS<=7]` | #6491 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6495 `Ca <- (Al<=0.9, Ba<=1, Si<=0.5) [RHS<=7]` | #6499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6496 `Ca <- (Al<=0.9, Ba<=0, Si<=0.9) [RHS<=7]` | #6497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6518 `Ca <- (K<=0.9, Si<=0.9, Type<=4) [RHS<=7]` | #6498, #6517 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #6520 `Ca <- (Al<=0.2, ID<=9, K<=0.4) [RHS<=7]` | #6501 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6503 `Ca <- (Al<=0.4, K<=0.3, Na<=0.9) [RHS<=7]` | #6504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6508 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #6529, #6531, #6538 | sbilanciata × 3 |
| RHS=Ca, soglia 7 | #6512 `Ca <- (Al<=0.4, Na<=0.4, Type<=0) [RHS<=7]` | #6509 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6521 `Ca <- (Na<=0.5, Si<=0.9) [RHS<=7]` | #6528, #6541 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #6522 `Ca <- (K<=0.9, Na<=0) [RHS<=7]` | #6533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6544 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.9) [RHS<=6]` | #6571, #6603 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6545 `Ca <- (Al<=0.8, Na<=0.9, Si<=0.5) [RHS<=6]` | #6601, #6631 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #6546 `Ca <- (Al<=0.9, K<=0, Si<=0.9) [RHS<=6]` | #6575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6620 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #6547 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6549 `Ca <- (Al<=0.2, K<=0.5, Si<=0.9) [RHS<=6]` | #6565, #6609, #6623 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #6580 `Ca <- (K<=0.1, Na<=0.7) [RHS<=6]` | #6550, #6604 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6551 `Ca <- (Al<=0.9, K<=0.3, Si<=0.1) [RHS<=6]` | #6552, #6556 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6553 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #6554, #6555 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6559 `Ca <- (ID<=9, K<=0.4, Si<=0.9) [RHS<=6]` | #6630 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6614 `Ca <- (K<=0.5, Na<=0.9, Si<=0.9) [RHS<=6]` | #6560, #6613 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #6634 `Ca <- (Na<=0.9, Si<=0.2, Type<=4) [RHS<=6]` | #6567, #6586 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6570 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #6568 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6569 `Ca <- (Al<=0.5, Na<=0, Type<=4) [RHS<=6]` | #6605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6574 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #6621 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6576 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.9) [RHS<=6]` | #6598, #6608 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6578 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #6584, #6635 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6633 `Ca <- (Na<=0.6, Si<=0.9, Type<=1) [RHS<=6]` | #6585, #6607 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6591 `Ca <- (Mg<=0.9, Type<=2) [RHS<=6]` | #6590, #6592 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6596 `Ca <- (Al<=0.9, Ba<=0, Na<=0.9, Si<=0.8) [RHS<=6]` | #6594, #6595, #6617, #6618 | sbilanciata × 4 |
| RHS=Ca, soglia 6 | #6632 `Ca <- (Na<=0.9, Si<=0.8, Type<=1) [RHS<=6]` | #6599, #6600 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6624 `Ca <- (Al<=0.7, K<=0.3, Si<=0.9, Type<=4) [RHS<=6]` | #6610, #6611, #6628 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #6612 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=0.9) [RHS<=6]` | #6627 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6636 `Ca <- (Al<=0, Ba<=2, Type<=0) [RHS<=5]` | #6695, #6804 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #6689 `Ca <- (ID<=4, Na<=0.3) [RHS<=5]` | #6637, #6737 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6800 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #6638, #6807 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6639 `Ca <- (Al<=0.9, ID<=1, Na<=0.7) [RHS<=5]` | #6740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6799 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #6640, #6808 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6738 `Ca <- (ID<=9, K<=0.5, Na<=0.2) [RHS<=5]` | #6641, #6823 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6830 `Ca <- (Na<=0.8, Si<=0.1, Type<=4) [RHS<=5]` | #6644, #6673, #6763, #6789 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6708 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #6646 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6818 `Ca <- (Al<=0.3, Na<=0) [RHS<=5]` | #6647, #6694, #6769 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6648 `Ca <- (Al<=0.8, Na<=0.8, Si<=0) [RHS<=5]` | #6722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6709 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #6650, #6717 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6743 `Ca <- (Mg<=0.9, Na<=0.3, Type<=2) [RHS<=5]` | #6652, #6667, #6744, #6745 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6748 `Ca <- (Al<=0.9, Mg<=0.9, Type<=1) [RHS<=5]` | #6653, #6654, #6826, #6827, #6828 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #6735 `Ca <- (Al<=0.2, K<=0.5, Mg<=0.9) [RHS<=5]` | #6655, #6716, #6829 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6657 `Ca <- (Mg<=0.9, Na<=0) [RHS<=5]` | #6710 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6658 `Ca <- (Al<=0.2, K<=0.9, Si<=0) [RHS<=5]` | #6672, #6687, #6698 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #6659 `Ca <- (Al<=0.9, K<=0.3, Si<=0) [RHS<=5]` | #6701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6664 `Ca <- (Mg<=0.9, Si<=0.9, Type<=1) [RHS<=5]` | #6671, #6750, #6783, #6785, #6802 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #6731 `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.5) [RHS<=5]` | #6665, #6781 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6777 `Ca <- (Mg<=0.9, Na<=0.9, Si<=0.2) [RHS<=5]` | #6666, #6674 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6668 `Ca <- (ID<=9, K<=0.5, Si<=0.2) [RHS<=5]` | #6723, #6821 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6669 `Ca <- (ID<=9, K<=0.4, Si<=0.3) [RHS<=5]` | #6724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6670 `Ca <- (ID<=9, K<=0.3, Si<=0.9) [RHS<=5]` | #6715, #6747 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6752 `Ca <- (Al<=0.5, Ba<=0, Na<=0.4, Si<=0.7) [RHS<=5]` | #6675, #6762 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6793 `Ca <- (K<=0.9, Na<=0.4, Si<=0.4) [RHS<=5]` | #6676 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6792 `Ca <- (K<=0.4, Na<=0.7, Si<=0.6) [RHS<=5]` | #6677, #6683 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6751 `Ca <- (Al<=0.4, Ba<=0, Na<=0.5, Si<=0.9) [RHS<=5]` | #6678, #6761 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6679 `Ca <- (Al<=0.3, K<=0.9, Na<=0.9, Si<=0.9) [RHS<=5]` | #6755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6680 `Ca <- (Al<=0.4, K<=0.9, Na<=0.9, Si<=0.7) [RHS<=5]` | #6756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6790 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3) [RHS<=5]` | #6682 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6786 `Ca <- (K<=0.9, Na<=0.6, Si<=0.2) [RHS<=5]` | #6684 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6788 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #6685 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6733 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #6688, #6693 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6805 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #6692 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6697 `Ca <- (Al<=0, K<=0.1) [RHS<=5]` | #6734, #6770 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6702 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #6812 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6704 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #6806 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6706 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.5) [RHS<=5]` | #6759, #6825 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6707 `Ca <- (K<=0.7, Mg<=0.9, Na<=0.9) [RHS<=5]` | #6760, #6801 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6718 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #6754, #6758 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6720 `Ca <- (Ba<=0, Na<=0.8, Si<=0.1) [RHS<=5]` | #6753 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6721 `Ca <- (Ba<=0, Na<=0.4, Si<=0.4) [RHS<=5]` | #6833 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6727 `Ca <- (Al<=0.3, ID<=9, Si<=0.6) [RHS<=5]` | #6725, #6726 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6732 `Ca <- (ID<=9, K<=0.9, Mg<=0.9) [RHS<=5]` | #6782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6820 `Ca <- (ID<=8, Na<=0.4, Si<=0.9) [RHS<=5]` | #6746, #6819, #6822 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6749 `Ca <- (Al<=0.1, Mg<=0.9, Type<=4) [RHS<=5]` | #6795 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6757 `Ca <- (Al<=0.5, Ba<=0, Na<=0.9, Si<=0.3) [RHS<=5]` | #6767 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6831 `Ca <- (Na<=0.6, Si<=0.2, Type<=1) [RHS<=5]` | #6764, #6768 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6765 `Ca <- (Al<=0.3, Na<=0.9, Si<=0.9, Type<=1) [RHS<=5]` | #6766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6778 `Ca <- (Mg<=0.9, Na<=0.6, Si<=0.6) [RHS<=5]` | #6784 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6832 `Ca <- (Na<=0.1, Si<=0.7, Type<=4) [RHS<=5]` | #6779, #6787 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6811 `Ca <- (Al<=0.7, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #6813, #6814, #6815 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6845 `Ca <- (Al<=0.7, Mg<=0.9, Na<=0) [RHS<=4]` | #6835, #6856, #6872 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #6837 `Ca <- (Al<=0.8, Na<=0.7, Si<=0) [RHS<=4]` | #6902, #6971 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #6904 `Ca <- (Ba<=2, Na<=0, Si<=0.5) [RHS<=4]` | #6838, #6936, #6967, #7016 | sbilanciata × 4 |
| RHS=Ca, soglia 4 | #6839 `Ca <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=4]` | #6943 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7017 `Ca <- (Na<=0.1, Si<=0.2, Type<=4) [RHS<=4]` | #6840, #6905, #6968 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #6843 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.3) [RHS<=4]` | #6853, #7002 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6938 `Ca <- (K<=0.8, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=4]` | #6846, #6848, #6857, #6858, #6860, #6885, #6886, #6919, #6933, #6939, #6963, #6985, #6987, #7009 | condizione ridondante × 7; sbilanciata × 7 |
| RHS=Ca, soglia 4 | #6940 `Ca <- (K<=0.8, Mg<=0.9, Si<=0.5, Type<=4) [RHS<=4]` | #6847, #6962 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6850 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #6983 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6851 `Ca <- (Mg<=0.9, Si<=0.5, Type<=1) [RHS<=4]` | #6976 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6906 `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.1) [RHS<=4]` | #6852, #6878 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #6893 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.2) [RHS<=4]` | #6854, #6934, #6956 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6859 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.9, Si<=0.9) [RHS<=4]` | #6961 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6965 `Ca <- (K<=0.9, Na<=0.6, Si<=0.1) [RHS<=4]` | #6861, #6970 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6862 `Ca <- (Al<=0.1, K<=0.2, Na<=0.9, Si<=0.4) [RHS<=4]` | #6907, #6949 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6973 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #6864 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7013 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.7, Type<=2) [RHS<=4]` | #6866 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6868 `Ca <- (K<=0.4, Na<=0.7, Si<=0.5, Type<=0) [RHS<=4]` | #6910, #6911, #6914, #6946 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6869 `Ca <- (K<=0.3, Na<=0.9, Si<=0.9, Type<=0) [RHS<=4]` | #6913, #6975 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6969 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #6870 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6873 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3, Type<=0) [RHS<=4]` | #6909, #6912 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6874 `Ca <- (Al<=0.1, ID<=9, K<=0.9, Na<=0.3) [RHS<=4]` | #6881, #6929 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #6877 `Ca <- (Al<=0.2, Ba<=0, Na<=0.3, Si<=0.5, Type<=2) [RHS<=4]` | #6920 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6879 `Ca <- (Al<=0, Ba<=0, Na<=0.1, Type<=2) [RHS<=4]` | #6944 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6880 `Ca <- (K<=0.3, Si<=0, Type<=0) [RHS<=4]` | #6884, #6993 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6916 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #6883 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6888 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #7014 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6930 `Ca <- (Al<=0.1, ID<=7, Si<=0.9, Type<=0) [RHS<=4]` | #6889, #6981 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #7003 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=0.9) [RHS<=4]` | #6895 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6896 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.6, Si<=0.9, Type<=5) [RHS<=4]` | #6899 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #7005 `Ca <- (Ba<=2, Mg<=0.4, Na<=0.4, Si<=0.7) [RHS<=4]` | #6897, #7008 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #7004 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=4]` | #6898, #6977 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6901 `Ca <- (Al<=0.9, ID<=9, Si<=0) [RHS<=4]` | #6999 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6903 `Ca <- (Ba<=0, Na<=0.6, Si<=0.1) [RHS<=4]` | #6941 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6915 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.9, Type<=2) [RHS<=4]` | #6952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6917 `Ca <- (ID<=9, Mg<=0.9, Si<=0.9) [RHS<=4]` | #6918 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6921 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #6923 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6945 `Ca <- (Al<=0, Ba<=0, Na<=0.4, Si<=0.5) [RHS<=4]` | #6922, #6964 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6925 `Ca <- (ID<=9, K<=0.1, Na<=0.9) [RHS<=4]` | #6937 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6931 `Ca <- (Mg<=0.9, Na<=0.1, Type<=4) [RHS<=4]` | #7007 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7020 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #6948, #6951 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6953 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.6, Type<=4) [RHS<=4]` | #6980 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6954 `Ca <- (Al<=0.5, Mg<=0.2, Na<=0.9, Type<=4) [RHS<=4]` | #6979, #6990 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #6955 `Ca <- (Al<=0.4, Mg<=0.9, Na<=0.9, Type<=4) [RHS<=4]` | #6991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #7018 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #6974 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6978 `Ca <- (Mg<=0.9, Na<=0.9, Si<=0.2, Type<=4) [RHS<=4]` | #6986, #7000 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6989 `Ca <- (Al<=0.1, Si<=0) [RHS<=4]` | #6994 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7021 `Ca <- (Al<=0, ID<=9, Na<=0.9) [RHS<=3]` | #7153, #7192 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7022 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.3) [RHS<=3]` | #7024, #7027, #7316 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7026 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.8, Na<=0.2) [RHS<=3]` | #7023, #7029, #7315, #7441 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7025 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.3, Na<=0.2) [RHS<=3]` | #7388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7486 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #7028 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7030 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.3) [RHS<=3]` | #7465 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7031 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.2, Na<=0.2) [RHS<=3]` | #7064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7032 `Ca <- (Ba<=0, ID<=9, Mg<=0.9, Si<=0.9) [RHS<=3]` | #7090 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7036 `Ca <- (Al<=0.3, Mg<=0.9, Na<=0.1) [RHS<=3]` | #7417 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7040 `Ca <- (Al<=0.6, Mg<=0.9, Na<=0) [RHS<=3]` | #7161, #7213, #7331, #7335, #7347, #7378, #7422 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7041 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #7070, #7160, #7274, #7324, #7376, #7424, #7425 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7271 `Ca <- (Mg<=0.2, Na<=0.1, Type<=4) [RHS<=3]` | #7042, #7275 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7411 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.7, Type<=2) [RHS<=3]` | #7045, #7094, #7095, #7167 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #7410 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #7046, #7047, #7170, #7298 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7412 `Ca <- (Ba<=2, Mg<=0.7, Si<=0.3, Type<=2) [RHS<=3]` | #7048, #7163, #7176, #7252, #7368 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7302 `Ca <- (K<=0.2, Mg<=0.2, Si<=0.9, Type<=3) [RHS<=3]` | #7049, #7172, #7477 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7050 `Ca <- (ID<=2, K<=0.3, Si<=0.9) [RHS<=3]` | #7261, #7396 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7052 `Ca <- (ID<=3, K<=0.2, Si<=0.9) [RHS<=3]` | #7051, #7118 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7056 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #7267, #7294, #7385, #7401, #7404, #7406 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #7057 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #7265, #7395 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7383 `Ca <- (ID<=3, Si<=0.3, Type<=0) [RHS<=3]` | #7059, #7129 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7060 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #7122, #7269, #7287 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7061 `Ca <- (Al<=0, Ba<=2, Si<=0.2, Type<=2) [RHS<=3]` | #7445 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7062 `Ca <- (Mg<=0.9, Si<=0.9, Type<=0) [RHS<=3]` | #7326, #7375 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7063 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #7099, #7377 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7240 `Ca <- (ID<=9, Mg<=0.7, Si<=0.9) [RHS<=3]` | #7065, #7142, #7235, #7273 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #7466 `Ca <- (Ba<=2, Mg<=0, Na<=0.6, Si<=0.9) [RHS<=3]` | #7066 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7067 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.9, Si<=0.6) [RHS<=3]` | #7165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7409 `Ca <- (Ba<=0, Mg<=0.9, Si<=0.9, Type<=2) [RHS<=3]` | #7068, #7171 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7069 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.7, Na<=0.2, Si<=0.7) [RHS<=3]` | #7072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7228 `Ca <- (K<=0.9, Mg<=0.3, Na<=0.2, Type<=2) [RHS<=3]` | #7071, #7231, #7322, #7439, #7468 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7075 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.8) [RHS<=3]` | #7279, #7285 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7079 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.2, Si<=0.3) [RHS<=3]` | #7076, #7082, #7367 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7365 `Ca <- (Al<=0.1, K<=0.5, Mg<=0.9, Si<=0.9) [RHS<=3]` | #7077, #7081, #7127, #7169, #7360, #7476 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7083 `Ca <- (Al<=0.1, Ba<=2, Mg<=0.9, Si<=0.7) [RHS<=3]` | #7371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7372 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #7084 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7374 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #7089 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7092 `Ca <- (Al<=0.4, Ba<=0, ID<=9, Na<=0.9, Si<=0.5) [RHS<=3]` | #7452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7325 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Type<=3) [RHS<=3]` | #7093, #7168, #7330, #7420 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7196 `Ca <- (Al<=0.4, Mg<=0.9, Si<=0) [RHS<=3]` | #7096, #7199, #7337, #7341, #7390, #7391, #7419, #7426, #7483 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #7097 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #7145, #7215 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7098 `Ca <- (K<=0, Na<=0.9, Si<=0.9, Type<=0) [RHS<=3]` | #7212, #7447 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7101 `Ca <- (K<=0.9, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #7184, #7392 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7102 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #7217 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7277 `Ca <- (Ba<=2, Mg<=0.2, Na<=0) [RHS<=3]` | #7103 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7104 `Ca <- (K<=0.3, Na<=0.4, Si<=0.7, Type<=0) [RHS<=3]` | #7207 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7105 `Ca <- (K<=0.2, Na<=0.3, Si<=0.9, Type<=0) [RHS<=3]` | #7133, #7209 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7106 `Ca <- (K<=0.7, Na<=0.9, Si<=0.1, Type<=0) [RHS<=3]` | #7342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7108 `Ca <- (K<=0.2, Na<=0.9, Si<=0.6, Type<=0) [RHS<=3]` | #7107, #7208, #7211, #7218 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7109 `Ca <- (K<=0.9, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #7143, #7394 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7111 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #7112, #7222, #7224, #7225 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7113 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #7223, #7338, #7350 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7114 `Ca <- (Al<=0.9, ID<=9, K<=0, Na<=0.9) [RHS<=3]` | #7286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7259 `Ca <- (ID<=9, Mg<=0.2, Na<=0.2) [RHS<=3]` | #7116, #7455 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7399 `Ca <- (Al<=0.1, ID<=9, K<=0.2, Si<=0.9) [RHS<=3]` | #7117, #7238, #7398, #7456 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #7119 `Ca <- (Al<=0.9, ID<=9, K<=0.1, Na<=0.8) [RHS<=3]` | #7288 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7124 `Ca <- (ID<=9, Na<=0.5, Si<=0.3, Type<=0) [RHS<=3]` | #7293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7125 `Ca <- (ID<=3, Na<=0.7, Si<=0.3, Type<=0) [RHS<=3]` | #7292, #7429 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7256 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=3]` | #7126, #7229 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7128 `Ca <- (Ba<=0, ID<=4, Si<=0.2) [RHS<=3]` | #7382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7135 `Ca <- (Al<=0.8, K<=0, Na<=0.7, Type<=0) [RHS<=3]` | #7137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7141 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #7349 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7201 `Ca <- (Al<=0.3, K<=0.9, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #7144, #7219 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7202 `Ca <- (Al<=0.3, K<=0.9, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #7146, #7147 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7149 `Ca <- (Al<=0, Ba<=0, Na<=0.9, Si<=0.5, Type<=1) [RHS<=3]` | #7257 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7151 `Ca <- (Al<=0.2, Ba<=0, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #7221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7266 `Ca <- (Al<=0.1, ID<=7, Si<=0.7, Type<=0) [RHS<=3]` | #7155, #7402 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7157 `Ca <- (Al<=0.2, Ba<=0, ID<=9, Si<=0.5) [RHS<=3]` | #7268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7158 `Ca <- (Al<=0.9, Ba<=0, ID<=8, Si<=0.2) [RHS<=3]` | #7428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7191 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #7159, #7270, #7407 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7162 `Ca <- (K<=0.9, Mg<=0.3, Na<=0.1) [RHS<=3]` | #7336, #7380, #7423, #7471 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #7164 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #7472 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7166 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.7, Si<=0.8, Type<=3) [RHS<=3]` | #7475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7255 `Ca <- (K<=0.8, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=3]` | #7173, #7174, #7194, #7254, #7264, #7278 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7253 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.7, Si<=0.9) [RHS<=3]` | #7175, #7180 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7408 `Ca <- (Ba<=2, Mg<=0.7, Si<=0.9, Type<=1) [RHS<=3]` | #7177, #7297 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7462 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=3]` | #7181 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7303 `Ca <- (K<=0.9, Mg<=0.9, Si<=0.1, Type<=2) [RHS<=3]` | #7182, #7185, #7364 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7369 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.9, Si<=0.2) [RHS<=3]` | #7183, #7300 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7187 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.6, Si<=0.6, Type<=3) [RHS<=3]` | #7281 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7193 `Ca <- (Al<=0.4, ID<=2, Si<=0.5) [RHS<=3]` | #7295 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7195 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #7363 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7197 `Ca <- (Al<=0.9, Mg<=0.2, Si<=0) [RHS<=3]` | #7354 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7200 `Ca <- (Al<=0, Mg<=0.9, Si<=0.8) [RHS<=3]` | #7361, #7370 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7203 `Ca <- (Al<=0.1, K<=0.3, Na<=0.9, Si<=0.7, Type<=0) [RHS<=3]` | #7204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7345 `Ca <- (Al<=0.2, Na<=0.9, Si<=0.5, Type<=0) [RHS<=3]` | #7206 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7301 `Ca <- (K<=0, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=3]` | #7214, #7478 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7340 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #7220, #7418 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7226 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.9, Type<=1) [RHS<=3]` | #7318 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7299 `Ca <- (K<=0.2, Mg<=0.9, Si<=0.9, Type<=2) [RHS<=3]` | #7227, #7436, #7474 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7230 `Ca <- (K<=0.2, Mg<=0.2, Na<=0.9, Type<=4) [RHS<=3]` | #7321, #7413, #7415, #7433, #7435 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7232 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #7245 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7233 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.6, Type<=4) [RHS<=3]` | #7416, #7440 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7234 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #7484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7239 `Ca <- (ID<=7, Mg<=0.9, Si<=0.9) [RHS<=3]` | #7236 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7237 `Ca <- (Al<=0.5, ID<=8, Mg<=0.9, Na<=0.9) [RHS<=3]` | #7386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7434 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.6, Na<=0.8) [RHS<=3]` | #7241, #7242, #7296, #7304, #7305, #7306, #7309, #7414 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #7310 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.9, Type<=1) [RHS<=3]` | #7243, #7246, #7247, #7307 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #7431 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.6, Na<=0.9) [RHS<=3]` | #7244, #7308, #7312, #7313 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #7249 `Ca <- (Al<=0.6, K<=0.9, Mg<=0.3, Na<=0.9, Type<=1) [RHS<=3]` | #7248, #7250, #7317, #7319 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #7251 `Ca <- (Al<=0.7, K<=0.9, Mg<=0.3, Na<=0.7, Type<=2) [RHS<=3]` | #7323 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7263 `Ca <- (ID<=9, K<=0.3, Na<=0) [RHS<=3]` | #7460 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7473 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.9, Si<=0.6, Type<=3) [RHS<=3]` | #7280, #7283 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7290 `Ca <- (ID<=9, K<=0.3, Na<=0.9, Si<=0.6) [RHS<=3]` | #7289, #7291 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7464 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=3]` | #7314 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7442 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.5, Na<=0.6) [RHS<=3]` | #7320, #7432, #7438 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7333 `Ca <- (Al<=0.8, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=3]` | #7334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7339 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #7393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7356 `Ca <- (Mg<=0.7, Na<=0.2, Si<=0) [RHS<=3]` | #7427 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7358 `Ca <- (Al<=0.9, Mg<=0.7, Si<=0, Type<=5) [RHS<=3]` | #7381 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7359 `Ca <- (Al<=0.2, Mg<=0.7, Si<=0.9, Type<=1) [RHS<=3]` | #7479 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7387 `Ca <- (Ba<=0, K<=0.2, Mg<=0.9, Na<=0.4) [RHS<=3]` | #7443 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7389 `Ca <- (Ba<=0, K<=0.1, Mg<=0.9, Na<=0.6) [RHS<=3]` | #7444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7397 `Ca <- (Al<=0.2, ID<=3, K<=0.3, Si<=0.9) [RHS<=3]` | #7405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7400 `Ca <- (Al<=0.2, ID<=9, K<=0.3, Si<=0.6) [RHS<=3]` | #7403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7449 `Ca <- (Al<=0.3, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #7448, #7451 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7458 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #7454 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7463 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #7469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7480 `Ca <- (Al<=0, Ba<=0, K<=0.1, Na<=0.9, Type<=3) [RHS<=3]` | #7481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7489 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #7696, #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7490 `Ca <- (Al<=0, ID<=4, Na<=0.9) [RHS<=2]` | #8033, #8098, #8238, #8244 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7491 `Ca <- (Al<=0, ID<=9, Na<=0.1) [RHS<=2]` | #7515, #7598, #7642, #8030, #8034, #8035, #8242, #8293, #8294 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #7496 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.2) [RHS<=2]` | #7495, #7906 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7862 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.3, Na<=0.3) [RHS<=2]` | #7499, #7785, #8056, #8124 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7500 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Na<=0.9) [RHS<=2]` | #7851, #8193 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7916 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0) [RHS<=2]` | #7501, #7831, #7903, #8059 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7830 `Ca <- (Ba<=0, K<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #7503, #7506, #7783 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7848 `Ca <- (Al<=0.8, K<=0.9, Mg<=0.1, Na<=0.2) [RHS<=2]` | #7504, #7576, #7789 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7919 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0) [RHS<=2]` | #7505, #7731, #7971, #8290 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7507 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #7511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7508 `Ca <- (Al<=0.5, ID<=9, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #7841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7651 `Ca <- (Al<=0.5, ID<=9, Mg<=0.7, Na<=0.7) [RHS<=2]` | #7509, #8147 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8036 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=0.9) [RHS<=2]` | #7510, #7513, #8247 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8060 `Ca <- (ID<=4, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #7512, #7753, #8241 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8248 `Ca <- (Al<=0.8, ID<=8, K<=0.1, Si<=0.3) [RHS<=2]` | #7514, #7516, #8061, #8171 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8102 `Ca <- (Al<=0.5, ID<=9, Si<=0) [RHS<=2]` | #7517, #7522, #7530, #7745, #7757, #7803, #7847, #7875, #8299 | condizione ridondante × 9 |
| RHS=Ca, soglia 2 | #7518 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #8228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8225 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Si<=0.3) [RHS<=2]` | #7523, #7659, #7838, #8224, #8257 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7524 `Ca <- (Al<=0.8, Ba<=0, ID<=2, Mg<=0.9, Si<=0.4) [RHS<=2]` | #7660, #8321 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7639 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #7526, #7547, #7780, #7905, #8115, #8199 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #7792 `Ca <- (Al<=0.8, Na<=0.5, Si<=0, Type<=0) [RHS<=2]` | #7527, #7528, #7620, #7732, #7795, #7798, #7799, #7811, #7821, #7823, #7920, #7925, #7979, #8080, #8223, #8236, #8259, #8286, #8287, #8292 | a parità di distanza, si tiene la prima nell'ordine del file × 12; condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #7818 `Ca <- (Fe<=0, ID<=9, K<=0.9, Na<=0.5, Si<=0.2) [RHS<=2]` | #7529, #7743 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8003 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #7531, #7532, #7533, #7617, #7634, #7657, #7658, #8014 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8298 `Ca <- (Ba<=0, ID<=9, Na<=0.4, Si<=0.2) [RHS<=2]` | #7534, #7535 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7876 `Ca <- (Al<=0.7, ID<=9, Na<=0, Si<=0.3) [RHS<=2]` | #7536, #8304 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7537 `Ca <- (Ba<=1, ID<=9, Mg<=0.2, Na<=0) [RHS<=2]` | #7653, #7843, #8000 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7540 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #8001, #8042 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7549 `Ca <- (Al<=0, Na<=0.1, Type<=0) [RHS<=2]` | #7542, #7631, #7918 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7543 `Ca <- (Al<=0, K<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #8189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7544 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #7630 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7546 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Type<=2) [RHS<=2]` | #8012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7553 `Ca <- (ID<=3, K<=0, Mg<=0, Si<=0.9) [RHS<=2]` | #8253 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7554 `Ca <- (ID<=9, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #7665, #8186 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7556 `Ca <- (Al<=0.1, Si<=0, Type<=0) [RHS<=2]` | #7897, #8016, #8144, #8280, #8281 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7980 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=0.9) [RHS<=2]` | #7557, #7564, #8073 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7806 `Ca <- (Al<=0.3, K<=0.2, Mg<=0.9, Si<=0.2) [RHS<=2]` | #7558 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7559 `Ca <- (Al<=0.9, Ba<=1, K<=0.3, Mg<=0.9, Si<=0) [RHS<=2]` | #7561, #7709, #7713, #8077, #8079, #8081 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 2 | #7814 `Ca <- (Al<=0, K<=0.4, Mg<=0.9, Si<=0.9) [RHS<=2]` | #7560, #7563, #7703, #7982, #8076 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7807 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.9, Si<=0.1) [RHS<=2]` | #7562, #7976, #8078, #8314 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7566 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.2, Si<=0.8, Type<=0) [RHS<=2]` | #7700, #7716 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8187 `Ca <- (Al<=0.7, Mg<=0, Na<=0.4, Type<=0) [RHS<=2]` | #7567, #7699 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7701 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #7568, #7705, #7749, #7750, #7751, #7760, #7761, #7762, #8149, #8162 | sbilanciata × 5; condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7570 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #7603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7770 `Ca <- (K<=0.9, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #7571, #8215, #8258 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7583 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.5, Si<=0.2, Type<=0) [RHS<=2]` | #7572, #7724 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7893 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #7573, #7953 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7574 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=2]` | #7955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8202 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1, Type<=5) [RHS<=2]` | #7575, #7791 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7904 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.9) [RHS<=2]` | #7577, #7602, #7605, #7694, #8166 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #8015 `Ca <- (K<=0.9, Na<=0.5, Si<=0, Type<=1) [RHS<=2]` | #7578, #7712, #8072, #8138, #8219, #8312 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7915 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #7579, #7678, #7853, #8198, #8283, #8288 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #7752 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #7580, #7767 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7901 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #7581, #7585, #7958 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8200 `Ca <- (Al<=0.5, Mg<=0.5, Na<=0.5, Type<=0) [RHS<=2]` | #7582 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7896 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.4, Si<=0) [RHS<=2]` | #7584, #7715, #8272, #8289 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7606 `Ca <- (Ba<=0, K<=0.9, Mg<=0.5, Na<=0.9, Si<=0.9) [RHS<=2]` | #7586, #7587, #7948, #8153 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7604 `Ca <- (Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=2]` | #7588, #7739, #7742 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7734 `Ca <- (Al<=0.6, Ba<=1, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.7) [RHS<=2]` | #7589, #8170 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7590 `Ca <- (Al<=0.9, ID<=9, K<=0, Na<=0.9, Si<=0.9) [RHS<=2]` | #7756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8175 `Ca <- (ID<=9, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #7591 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8177 `Ca <- (ID<=9, K<=0.9, Na<=0.4, Si<=0.2) [RHS<=2]` | #7592, #7593, #7846, #7872, #7873, #8302 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8183 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #7594 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8173 `Ca <- (ID<=9, K<=0.1, Na<=0.6, Si<=0.9) [RHS<=2]` | #7595, #7596, #7597, #7754, #7820, #8039, #8181 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8180 `Ca <- (ID<=9, K<=0.9, Na<=0.2, Si<=0.3) [RHS<=2]` | #7600 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7755 `Ca <- (ID<=9, K<=0.1, Na<=0.9, Si<=0.6, Type<=0) [RHS<=2]` | #7601, #8071 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7609 `Ca <- (Ba<=0, K<=0.5, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=2]` | #7607, #7608, #7679, #7680, #7681, #7682, #7690, #7763, #7959, #7960, #7961, #8167 | sbilanciata × 10; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7614 `Ca <- (Ba<=0, K<=0.8, Mg<=0.7, Na<=0.9, Si<=0.7) [RHS<=2]` | #7610, #7612, #7615, #7740, #7942, #7967, #7968, #7970, #8165 | sbilanciata × 7; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7675 `Ca <- (Al<=0.9, K<=0.1, Mg<=0.9, Na<=0.4, Si<=0.8) [RHS<=2]` | #7611, #7673 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7900 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #7613, #7966, #7969 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8004 `Ca <- (Al<=0.2, K<=0, Na<=0.7, Si<=0.3) [RHS<=2]` | #7618 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7619 `Ca <- (Al<=0.9, K<=0.2, Na<=0, Si<=0.2, Type<=2) [RHS<=2]` | #8045 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8006 `Ca <- (Al<=0.2, K<=0.1, Na<=0, Si<=0.4) [RHS<=2]` | #7622, #7623, #7636, #8046 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7625 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #7628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8010 `Ca <- (Al<=0.5, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #7626, #8009 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7627 `Ca <- (Al<=0.1, K<=0.1, Na<=0.3, Si<=0.6, Type<=0) [RHS<=2]` | #7632 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8013 `Ca <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.6) [RHS<=2]` | #7633, #7635, #7638, #8043 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7640 `Ca <- (Al<=0.8, ID<=8, Mg<=0, Na<=0.9) [RHS<=2]` | #7641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7643 `Ca <- (Al<=0.8, ID<=1, Mg<=0.9, Na<=0.9) [RHS<=2]` | #7927, #7986, #8088, #8116 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7644 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.2) [RHS<=2]` | #7654, #7840, #7987, #8031, #8148 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7932 `Ca <- (ID<=9, K<=0.4, Mg<=0.2, Na<=0.9) [RHS<=2]` | #7645, #7931, #8089 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7646 `Ca <- (Al<=0.1, ID<=9, Mg<=0.8, Na<=0.9) [RHS<=2]` | #8233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7647 `Ca <- (Al<=0.3, ID<=9, Mg<=0.7, Na<=0.9) [RHS<=2]` | #7648, #8096, #8146 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7649 `Ca <- (Al<=0.1, ID<=9, Mg<=0.9, Na<=0.3) [RHS<=2]` | #8038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7650 `Ca <- (Al<=0.5, ID<=6, Mg<=0.9, Na<=0.9) [RHS<=2]` | #8094 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7652 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Na<=0.2) [RHS<=2]` | #7999 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7669 `Ca <- (Al<=0.7, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #7656, #8256 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7661 `Ca <- (Al<=0.8, ID<=9, K<=0.2, Mg<=0.9, Si<=0.3) [RHS<=2]` | #7663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8226 `Ca <- (Al<=0.8, ID<=9, Mg<=0.7, Si<=0.1) [RHS<=2]` | #7662 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7666 `Ca <- (Al<=0.1, ID<=4, Si<=0.5, Type<=0) [RHS<=2]` | #7886, #8066, #8240 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8212 `Ca <- (Al<=0, K<=0.1, Na<=0) [RHS<=2]` | #7667 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7898 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #7672, #7764 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7674 `Ca <- (Al<=0.9, K<=0, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #8311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7676 `Ca <- (Al<=0.9, K<=0, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=2]` | #7738 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7677 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #7688, #7689, #7735, #7759, #8158 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7683 `Ca <- (Al<=0.1, K<=0.9, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=2]` | #7706, #7719, #8150 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7684 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=2]` | #7686, #7765 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7856 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #7685, #7766 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7687 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.9, Na<=0.4, Si<=0.7) [RHS<=2]` | #7692, #7695, #7741, #7768, #7769 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8022 `Ca <- (K<=0.2, Na<=0, Si<=0.1, Type<=2) [RHS<=2]` | #7698 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8192 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #7702, #7718 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8217 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #7704, #7708, #8315 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8195 `Ca <- (Al<=0.5, Mg<=0.5, Na<=0.1, Type<=4) [RHS<=2]` | #7707, #7725, #7857, #7860, #7861 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7810 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.9, Si<=0.2) [RHS<=2]` | #7711, #7975 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8279 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #7720 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7722 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #7721, #7723 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8291 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=0.3) [RHS<=2]` | #7726, #8284 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8139 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.1, Si<=0.1) [RHS<=2]` | #7729 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7917 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #7733, #7784, #7825, #7865, #8058, #8135, #8201 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #7833 `Ca <- (Al<=0.8, Fe<=0, ID<=2, Si<=0.2) [RHS<=2]` | #7744, #7817 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7835 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #7746, #7985 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8260 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #7771, #7923, #7924, #8220, #8222, #8318, #8319 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #8114 `Ca <- (K<=0.9, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #7773, #8190 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8191 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.9, Type<=0) [RHS<=2]` | #7774, #8117, #8127, #8128, #8137 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #8053 `Ca <- (Ba<=0, K<=0.4, Mg<=0.1, Na<=0.9, Type<=1) [RHS<=2]` | #7775, #7778 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7776 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.6, Type<=2) [RHS<=2]` | #8052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7777 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=0.9, Type<=3) [RHS<=2]` | #7779, #8208, #8209, #8264 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8111 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #7781, #8129, #8136 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8112 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #7782, #8130 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7863 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.2, Na<=0.5) [RHS<=2]` | #7786, #8121 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7788 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.1, Na<=0.9, Type<=4) [RHS<=2]` | #7965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7866 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.1, Na<=0.6) [RHS<=2]` | #7790, #8125, #8263 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7793 `Ca <- (Al<=0.3, Na<=0, Si<=0.3, Type<=2) [RHS<=2]` | #8019 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7805 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #7981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7809 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=2]` | #8160 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7812 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.2, Si<=0) [RHS<=2]` | #7978, #8085 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7859 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #7826, #8267 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7827 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=0.9) [RHS<=2]` | #8206, #8266 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7828 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=2]` | #8054 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8235 `Ca <- (Al<=0.8, ID<=1, Mg<=0.9, Si<=0.9) [RHS<=2]` | #7836, #8254 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7837 `Ca <- (Ba<=1, ID<=9, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=2]` | #7988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7839 `Ca <- (Ba<=0, ID<=9, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=2]` | #7997 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8141 `Ca <- (ID<=9, K<=0.1, Na<=0.1) [RHS<=2]` | #7842, #7844 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7878 `Ca <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.3) [RHS<=2]` | #7845, #8297 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7849 `Ca <- (Al<=0.9, K<=0, Mg<=0.3, Na<=0.6) [RHS<=2]` | #7850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7864 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.3, Na<=0.6) [RHS<=2]` | #7852, #8126 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7855 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #8055, #8118, #8122 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7858 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #8050, #8120, #8270 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7868 `Ca <- (Al<=0.2, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #8032, #8246 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7874 `Ca <- (Al<=0.8, ID<=9, Na<=0.4, Si<=0.1, Type<=0) [RHS<=2]` | #8307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7877 `Ca <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #8296 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8100 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #7880 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7882 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #7890, #8301 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8143 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #7888, #8185, #8300 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7894 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.9, Si<=0.2) [RHS<=2]` | #7974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7895 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #8274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8069 `Ca <- (Ba<=0, ID<=9, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #7908, #7995, #8070 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7912 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #8277 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7983 `Ca <- (Al<=0.9, Ba<=0, Mg<=0, Si<=0.2) [RHS<=2]` | #7921 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7929 `Ca <- (ID<=9, K<=0.6, Mg<=0.1, Na<=0.9) [RHS<=2]` | #7926, #8090 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7928 `Ca <- (ID<=9, K<=0.3, Mg<=0.9, Na<=0.9) [RHS<=2]` | #8091, #8092, #8093, #8095 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7937 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.4, Si<=0.9) [RHS<=2]` | #7940, #7956 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7944 `Ca <- (Al<=0.9, Ba<=1, Mg<=0.1, Na<=0.9, Si<=0.1) [RHS<=2]` | #7954 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8273 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.6) [RHS<=2]` | #7946 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7951 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #7973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8276 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.9, Si<=0.3) [RHS<=2]` | #7964, #8275 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7977 `Ca <- (Al<=0, Ba<=1, Mg<=0.2, Si<=0.8) [RHS<=2]` | #8007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7984 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #8295 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7989 `Ca <- (Al<=0.7, Ba<=0, ID<=9, Mg<=0.4, Na<=0.9) [RHS<=2]` | #7993 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7990 `Ca <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.1, Na<=0.8) [RHS<=2]` | #7991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7992 `Ca <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.9, Na<=0.3) [RHS<=2]` | #8145 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7996 `Ca <- (Al<=0.7, Ba<=0, ID<=6, Mg<=0.9, Na<=0.9) [RHS<=2]` | #7998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8023 `Ca <- (K<=0, Na<=0.9, Si<=0.6, Type<=0) [RHS<=2]` | #8316, #8317 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8024 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.9, Si<=0.7, Type<=3) [RHS<=2]` | #8025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8310 `Ca <- (Al<=0.3, K<=0.2, Mg<=0.9, Si<=0.3, Type<=3) [RHS<=2]` | #8027, #8308 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8309 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #8028, #8082 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8087 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.7, Si<=0.4, Type<=1) [RHS<=2]` | #8029, #8075 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8105 `Ca <- (Al<=0.1, ID<=3, Si<=0.9) [RHS<=2]` | #8037 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8040 `Ca <- (Al<=0.4, ID<=3, K<=0.1, Na<=0.9) [RHS<=2]` | #8182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8262 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=0.2, Na<=0.9) [RHS<=2]` | #8051, #8203 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8057 `Ca <- (Ba<=0, K<=0.3, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=2]` | #8131 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8074 `Ca <- (Al<=0.8, Ba<=1, Mg<=0.7, Si<=0.3, Type<=1) [RHS<=2]` | #8083, #8084, #8313 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #8261 `Ca <- (Ba<=0, Mg<=0, Si<=0.3, Type<=2) [RHS<=2]` | #8086, #8320 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8110 `Ca <- (K<=0.4, Mg<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #8107, #8132 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8108 `Ca <- (K<=0.2, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=2]` | #8134 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8109 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.6, Type<=0) [RHS<=2]` | #8119, #8133 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8152 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.7, Type<=4) [RHS<=2]` | #8169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8157 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.1, Type<=4) [RHS<=2]` | #8163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8174 `Ca <- (ID<=2, K<=0.3, Na<=0.9, Si<=0.2) [RHS<=2]` | #8239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8196 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Type<=4) [RHS<=2]` | #8278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8265 `Ca <- (Al<=0.5, Ba<=1, K<=0.7, Mg<=0.1, Na<=0.9) [RHS<=2]` | #8204, #8205, #8207 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8269 `Ca <- (Al<=0.4, Ba<=1, K<=0, Mg<=0.4, Na<=0.9) [RHS<=2]` | #8210 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8216 `Ca <- (Al<=0, Mg<=0.9, Si<=0.9, Type<=1) [RHS<=2]` | #8285 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8234 `Ca <- (Al<=0.2, ID<=8, Mg<=0.9, Si<=0.4) [RHS<=2]` | #8227, #8232, #8249 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #8230 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #8255, #8305, #8306 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8231 `Ca <- (Al<=0.5, ID<=9, Mg<=0.9, Si<=0.1) [RHS<=2]` | #8250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8243 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Si<=0.9) [RHS<=2]` | #8245 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8323 `Ca <- (Al<=0, ID<=9, Na<=0) [RHS<=1]` | #8365, #8430, #8450, #8451, #8516, #8589, #8947, #9046, #9067, #9075, #9086, #9326, #9342, #9385, #9454 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8327 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0) [RHS<=1]` | #9048 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8329 `Ca <- (Al<=0, Ba<=0, Mg<=0.7, Na<=0.1) [RHS<=1]` | #8340, #8472, #8608, #8613, #9169, #9255 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #8330 `Ca <- (Al<=0.4, ID<=5, Mg<=0.9, Na<=0.3, Si<=0.5) [RHS<=1]` | #8452 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8331 `Ca <- (Al<=0.2, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #8453, #8644 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8332 `Ca <- (Al<=0.4, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #8351, #8362, #8399, #8404, #8405, #8454 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9065 `Ca <- (Al<=0.1, ID<=3, Na<=0.4, Si<=0.9) [RHS<=1]` | #8334 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9061 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #8336, #8595, #9018 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8347 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #8337, #8338, #9019 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #8985 `Ca <- (ID<=9, K<=0.9, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #8339, #8349, #8350, #8460, #8651, #9020, #9027 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8341 `Ca <- (Al<=0.4, ID<=9, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=1]` | #8978, #8992 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8464 `Ca <- (ID<=8, K<=0.9, Mg<=0, Si<=0.1) [RHS<=1]` | #8342, #8353, #8391, #8465, #8592, #8675, #8686, #8695, #9013 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9099 `Ca <- (ID<=9, K<=0.3, Mg<=0.9, Na<=0) [RHS<=1]` | #8343, #8642, #8646, #8982, #8987, #9016 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #8344 `Ca <- (Al<=0.6, ID<=9, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=1]` | #8346, #8361, #8604 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8345 `Ca <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4, Si<=0.9) [RHS<=1]` | #9015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8348 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #8352, #8358, #8360, #8983, #9028, #9042, #9043 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8354 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #8356, #9022, #9025 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #9072 `Ca <- (Al<=0.2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1]` | #8355, #8507 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9292 `Ca <- (ID<=8, K<=0.1, Na<=0) [RHS<=1]` | #8359, #8397, #9017, #9076, #9329, #9457 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #9380 `Ca <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.6) [RHS<=1]` | #8363, #8499 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8364 `Ca <- (Al<=0.2, ID<=3, K<=0.9, Si<=0.2, Type<=0) [RHS<=1]` | #9045 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8368 `Ca <- (Ba<=1, ID<=8, Mg<=0.2, Si<=0) [RHS<=1]` | #8373, #8794, #9354, #9366, #9367, #9399, #9444, #9459 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8372 `Ca <- (Ba<=0, ID<=1, Mg<=0, Si<=0.9) [RHS<=1]` | #9108 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8374 `Ca <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.9, Si<=0.4) [RHS<=1]` | #8419, #8422 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8375 `Ca <- (Al<=0.1, Ba<=0, ID<=9, Mg<=0.9, Si<=0.9) [RHS<=1]` | #8678 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9024 `Ca <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.9, Si<=0.1) [RHS<=1]` | #8376, #8416 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8377 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8415 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8380 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.9, Si<=0.4) [RHS<=1]` | #9372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8381 `Ca <- (Al<=0.3, Ba<=0, ID<=9, Mg<=0.7, Si<=0.3) [RHS<=1]` | #8386, #8626, #8704, #9234 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9394 `Ca <- (Al<=0.7, ID<=1, K<=0.4, Si<=0.9) [RHS<=1]` | #8382, #9240, #9373, #9397 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8383 `Ca <- (Al<=0.7, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #8692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8384 `Ca <- (Al<=0.8, Ba<=0, ID<=4, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8385 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.1, Si<=0.3) [RHS<=1]` | #9026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8388 `Ca <- (ID<=4, K<=0.9, Mg<=0, Na<=0.5, Type<=0) [RHS<=1]` | #8389, #8408, #9034, #9173, #9226, #9337, #9362, #9363 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #9106 `Ca <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.9) [RHS<=1]` | #8390, #9100, #9263 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8392 `Ca <- (ID<=9, K<=0, Mg<=0.4, Na<=0.9, Type<=0) [RHS<=1]` | #8710, #9298, #9299 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8974 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.2) [RHS<=1]` | #8393, #8868, #8972, #8975, #9023, #9085, #9166, #9452 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #8394 `Ca <- (Al<=0.3, Ba<=0, ID<=6, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #8417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8395 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #8398, #8400, #8593 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9014 `Ca <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.9, Si<=0.5) [RHS<=1]` | #8396, #8409, #8421 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9032 `Ca <- (Ba<=0, ID<=4, Mg<=0.1, Na<=0.9, Si<=0.8) [RHS<=1]` | #8401, #8410 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9033 `Ca <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.1, Si<=0.7) [RHS<=1]` | #8402, #9012 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9175 `Ca <- (Al<=0.9, Ba<=0, ID<=2, Mg<=0.2, Na<=0.5) [RHS<=1]` | #8403, #9178 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9036 `Ca <- (Ba<=0, ID<=5, Mg<=0.1, Na<=0.9, Si<=0.6) [RHS<=1]` | #8406 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9037 `Ca <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.2, Si<=0.6) [RHS<=1]` | #8407, #9041 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9031 `Ca <- (Ba<=0, ID<=3, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=1]` | #8412 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9001 `Ca <- (ID<=4, K<=0.9, Mg<=0.2, Na<=0.9, Si<=0.3) [RHS<=1]` | #8414, #8664, #9039 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9168 `Ca <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8418, #8420 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8572 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #8424, #8723, #8807 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8557 `Ca <- (Ba<=0, K<=0, Mg<=0.9, Na<=0.3, Si<=0.6) [RHS<=1]` | #8425 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9181 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #8426, #8428, #8584, #8631 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #9087 `Ca <- (Al<=0, K<=0, Si<=0.4) [RHS<=1]` | #8427, #8567, #9195 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9062 `Ca <- (Al<=0.2, ID<=3, Na<=0.4, Si<=0.2) [RHS<=1]` | #8429, #8494 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8431 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Na<=0.7, Si<=0.2) [RHS<=1]` | #8511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8433 `Ca <- (Al<=0.7, Ba<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=1]` | #8522, #8523, #8525 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #8434 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #8611, #9324 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8435 `Ca <- (Ba<=1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #9098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8438 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #8615, #9101, #9176 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8439 `Ca <- (ID<=5, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8442 `Ca <- (ID<=6, K<=0.7, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8441, #8601, #9088, #9368 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9094 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #8443, #8647, #8977 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8444 `Ca <- (ID<=9, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #8602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8633 `Ca <- (Al<=0.9, ID<=8, K<=0.2, Mg<=0.9, Na<=0.7, Si<=0.9) [RHS<=1]` | #8445, #8636, #8657, #8669 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #8446 `Ca <- (ID<=9, K<=0.3, Mg<=0.9, Na<=0.9, Si<=0.5, Type<=0) [RHS<=1]` | #8668, #9090 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8447 `Ca <- (ID<=7, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.5, Type<=0) [RHS<=1]` | #8603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8995 `Ca <- (ID<=6, K<=0.9, Mg<=0, Na<=0.9, Si<=0.6) [RHS<=1]` | #8448, #8654, #9089 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8637 `Ca <- (Al<=0.9, ID<=9, K<=0.2, Mg<=0.9, Na<=0.5, Si<=0.9) [RHS<=1]` | #8449, #8634, #8639, #8640, #9091 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9021 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=1]` | #8455, #8597 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8456 `Ca <- (Al<=0.7, ID<=9, Mg<=0.9, Na<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #8459, #8596 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8989 `Ca <- (ID<=8, K<=0.4, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=1]` | #8457, #8650 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8458 `Ca <- (Al<=0.7, ID<=9, Mg<=0.9, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #8598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8461 `Ca <- (Al<=0.1, K<=0.9, Na<=0, Type<=0) [RHS<=1]` | #8885, #8913, #8917, #8919 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8468 `Ca <- (ID<=2, K<=0, Mg<=0, Si<=0.9) [RHS<=1]` | #8696, #9320 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8469 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #8471, #8699, #9343 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8470 `Ca <- (ID<=1, K<=0.4, Mg<=0, Si<=0.9) [RHS<=1]` | #8707 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8956 `Ca <- (Al<=0, K<=0.4, Mg<=0.9, Si<=0.5) [RHS<=1]` | #8473, #8491, #8714 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8474 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.9, Si<=0.8) [RHS<=1]` | #9203 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8957 `Ca <- (Al<=0.7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #8475 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8958 `Ca <- (Al<=0.9, K<=0.3, Mg<=0.2, Si<=0) [RHS<=1]` | #8476, #8964, #9121 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8479 `Ca <- (Al<=0.7, Ba<=1, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1]` | #9206 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8480 `Ca <- (Al<=0.9, Ba<=1, K<=0.3, Mg<=0.7, Si<=0) [RHS<=1]` | #8743, #8752 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9116 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=0.9) [RHS<=1]` | #8481, #8492, #8867, #9130, #9220 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #9117 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.1, Si<=0.7) [RHS<=1]` | #8482 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9114 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8485 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8486 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1]` | #8487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8966 `Ca <- (Al<=0.4, K<=0.4, Mg<=0.7, Si<=0) [RHS<=1]` | #8489, #8552, #8742, #8780, #8790, #8791, #8792, #8793, #8795, #9119, #9250, #9251, #9356, #9450, #9461 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #8963 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #8490, #8746, #8897, #9219, #9471 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #9386 `Ca <- (Al<=0.2, ID<=6, K<=0, Si<=0.9) [RHS<=1]` | #8495, #8503, #8506, #8676, #8683, #8702 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #8496 `Ca <- (Al<=0.3, ID<=9, K<=0, Na<=0.2, Si<=0.9) [RHS<=1]` | #8504, #8576 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9068 `Ca <- (Al<=0.8, ID<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #8497, #8498, #9328, #9330, #9453 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8500 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #8520, #9010 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8501 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.9, Si<=0.6) [RHS<=1]` | #8521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9387 `Ca <- (Al<=0.1, ID<=9, K<=0, Si<=0.9) [RHS<=1]` | #8505 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8508 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.1, Si<=0.9) [RHS<=1]` | #8509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9390 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #8510, #9396 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9237 `Ca <- (Al<=0.1, Ba<=0, ID<=3, Si<=0.9) [RHS<=1]` | #8512, #9374 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9384 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #8513 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9077 `Ca <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=1]` | #8517 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9059 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1]` | #8519 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8524 `Ca <- (Al<=0.7, ID<=1, K<=0.9, Na<=0.9, Si<=0.4) [RHS<=1]` | #8869, #8892, #9167 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #8815 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #8526, #8527, #8804 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9161 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=0.9, Si<=0.7) [RHS<=1]` | #8528, #8821, #8839, #9123, #9302 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8816 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #8529, #8826, #8854 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8830 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #8530, #8820, #8853 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8831 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.3) [RHS<=1]` | #8531, #9213 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8532 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.1, Na<=0.5, Si<=0.9, Type<=1) [RHS<=1]` | #8533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8856 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #8537, #8538, #8841 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8858 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.5) [RHS<=1]` | #8539, #8852 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8540 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.9, Type<=1) [RHS<=1]` | #8545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8749 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #8544 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8546 `Ca <- (Ba<=1, Mg<=0, Na<=0.1, Si<=0.5, Type<=0) [RHS<=1]` | #8757, #8798 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9082 `Ca <- (Ba<=0, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #8547, #8551, #8560, #8565, #8773, #8859, #8882, #9136, #9148, #9149, #9154, #9313 | condizione ridondante × 12 |
| RHS=Ca, soglia 1 | #8787 `Ca <- (Al<=0.8, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #8548, #8799 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8549 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #9244, #9309, #9310 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8550 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #8789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8553 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #8797, #8887 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9273 `Ca <- (K<=0.1, Mg<=0.9, Na<=0, Type<=0) [RHS<=1]` | #8554, #8800, #8801, #8880, #8881, #8907, #8912 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #8555 `Ca <- (Ba<=1, K<=0, Mg<=0.9, Na<=0, Si<=0.5) [RHS<=1]` | #8564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9183 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1]` | #8556, #9083 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9162 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.9, Na<=0, Si<=0.9) [RHS<=1]` | #8559, #8842, #9160, #9412 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8952 `Ca <- (Al<=0.4, Na<=0, Si<=0.1, Type<=2) [RHS<=1]` | #8561 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8562 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #8866 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9080 `Ca <- (Ba<=0, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=1]` | #8563, #9311 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8946 `Ca <- (Al<=0.4, Na<=0, Si<=0.2, Type<=1) [RHS<=1]` | #8568, #8571, #9191, #9225, #9439 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9194 `Ca <- (Al<=0.1, K<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #8575 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8579 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0.3, Type<=2) [RHS<=1]` | #8586 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8580 `Ca <- (Al<=0.3, K<=0, Na<=0.7, Si<=0.1, Type<=2) [RHS<=1]` | #8721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8585 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #9276, #9277 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8943 `Ca <- (Al<=0.1, Na<=0, Si<=0.6, Type<=1) [RHS<=1]` | #8588, #9425 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8948 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #8590 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9190 `Ca <- (Al<=0.1, K<=0.1, Na<=0, Si<=0.4) [RHS<=1]` | #8591 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8600 `Ca <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #8605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8609 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #8619, #9044, #9177, #9179, #9266, #9295 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8612 `Ca <- (Al<=0, ID<=3, Mg<=0.9, Na<=0.5) [RHS<=1]` | #9066, #9171, #9239, #9258, #9379 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8614 `Ca <- (Al<=0.8, ID<=2, Mg<=0, Na<=0.4) [RHS<=1]` | #8616, #9296 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9327 `Ca <- (ID<=1, K<=0.9, Na<=0.4, Si<=0.9) [RHS<=1]` | #8617, #9073, #9180, #9456 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8618 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #9103, #9297 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8621 `Ca <- (ID<=1, K<=0.4, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8680 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8623 `Ca <- (ID<=9, K<=0.9, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #8625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8689 `Ca <- (Al<=0.3, ID<=9, K<=0.9, Mg<=0.7, Si<=0.3) [RHS<=1]` | #8627, #8705 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8628 `Ca <- (ID<=5, K<=0, Mg<=0.9, Si<=0.6, Type<=0) [RHS<=1]` | #8694 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8635 `Ca <- (Al<=0.9, ID<=9, K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.4) [RHS<=1]` | #8663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9005 `Ca <- (ID<=7, K<=0.3, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=1]` | #8638 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8981 `Ca <- (ID<=6, K<=0.9, Mg<=0.1, Na<=0.9, Si<=0.5) [RHS<=1]` | #8641, #8656, #8996, #9000 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8986 `Ca <- (ID<=8, K<=0.4, Mg<=0.9, Na<=0.2, Si<=0.6) [RHS<=1]` | #8643, #8645, #8653, #8984 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8988 `Ca <- (ID<=4, K<=0.9, Mg<=0.1, Na<=0.9, Si<=0.8) [RHS<=1]` | #8649, #8658 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8994 `Ca <- (ID<=5, K<=0.9, Mg<=0.1, Na<=0.9, Si<=0.6) [RHS<=1]` | #8652, #8655 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8660 `Ca <- (Al<=0.5, ID<=9, K<=0.9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #8666 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8698 `Ca <- (Al<=0.5, ID<=9, K<=0.9, Mg<=0.1, Si<=0.3) [RHS<=1]` | #8661, #8665 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8662 `Ca <- (Al<=0.3, ID<=9, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.4) [RHS<=1]` | #8671, #8673 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8685 `Ca <- (Al<=0.5, ID<=9, K<=0.9, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8667 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9254 `Ca <- (Al<=0.2, ID<=9, K<=0.9, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8670, #8672 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9003 `Ca <- (ID<=6, K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #8674 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9378 `Ca <- (Al<=0.3, ID<=9, K<=0, Si<=0.3) [RHS<=1]` | #8677 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9381 `Ca <- (Al<=0.2, ID<=9, K<=0, Si<=0.7) [RHS<=1]` | #8682 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9393 `Ca <- (Al<=0.2, ID<=2, K<=0.9, Si<=0.2) [RHS<=1]` | #8687, #9242 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8688 `Ca <- (Al<=0.5, ID<=9, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #8690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9388 `Ca <- (Al<=0.3, ID<=5, K<=0.1, Si<=0.2) [RHS<=1]` | #8700 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9389 `Ca <- (Al<=0.3, ID<=9, K<=0.1, Si<=0.1) [RHS<=1]` | #8703, #8706 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8709 `Ca <- (Al<=0.2, ID<=9, K<=0, Mg<=0, Si<=0.9) [RHS<=1]` | #9401 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9370 `Ca <- (Ba<=0, ID<=9, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #8711, #9233 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9446 `Ca <- (Al<=0.4, Mg<=0.9, Na<=0, Si<=0.5) [RHS<=1]` | #8712, #8718, #8726, #8774, #8775, #9050 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8713 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #8770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8967 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #8715, #8740, #8893, #9462 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8719 `Ca <- (Al<=0.9, K<=0, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #8727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8960 `Ca <- (Al<=0.2, K<=0.1, Mg<=0.9, Si<=0.2) [RHS<=1]` | #8720 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8722 `Ca <- (Al<=0.5, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #8731, #8814 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8724 `Ca <- (Al<=0.5, K<=0.1, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #8863 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8725 `Ca <- (Al<=0.1, K<=0.9, Mg<=0.9, Na<=0.5, Si<=0.5) [RHS<=1]` | #8803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8733 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.2) [RHS<=1]` | #8732, #8766, #8895 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8734 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=1]` | #8813 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8739 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #8735, #8894 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8736 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #8896 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8737 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.1) [RHS<=1]` | #8817, #9470 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8741 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.9, Na<=0.7, Si<=0.1) [RHS<=1]` | #8753, #8822 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8748 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #8772 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8750 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.3) [RHS<=1]` | #8782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8751 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #8765, #8845, #9146 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8754 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.2, Na<=0.7, Si<=0.2) [RHS<=1]` | #8760 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8755 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #8811 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8756 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #8761, #9147 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9434 `Ca <- (Al<=0.7, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=1]` | #8758, #8762, #8767, #8781, #8883, #8911, #8918, #9127 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #8759 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.3, Si<=0.2) [RHS<=1]` | #9142, #9304 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8768 `Ca <- (Al<=0.6, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #8764, #9150 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8769 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #9140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8776 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #9156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8779 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.1) [RHS<=1]` | #9159, #9314 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8785 `Ca <- (Al<=0.3, Mg<=0.9, Na<=0.1, Si<=0.5, Type<=4) [RHS<=1]` | #9139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9340 `Ca <- (Al<=0, Mg<=0.6, Na<=0.5, Type<=0) [RHS<=1]` | #8786 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9433 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #8796 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9204 `Ca <- (Al<=0.3, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.3, Type<=3) [RHS<=1]` | #8805, #9214 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8808 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #8835, #9205 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8809 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.6, Na<=0.9, Si<=0.9) [RHS<=1]` | #8855 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9211 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.9, Si<=0.8, Type<=3) [RHS<=1]` | #8810, #8834, #9212 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #8846 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=0.9, Si<=0.3) [RHS<=1]` | #8812, #9216 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8818 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=1]` | #8825, #8833 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8819 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.4) [RHS<=1]` | #8828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9406 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #8823, #8832 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8836 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0, Na<=0.9, Si<=0.8) [RHS<=1]` | #8843, #8849, #8857 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #8848 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.9) [RHS<=1]` | #8837, #8844 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9138 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #8838 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8850 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #8851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9218 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.6, Si<=0.9, Type<=2) [RHS<=1]` | #8862, #9208 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8870 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=1]` | #8970, #8971, #9084, #9451 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #8871 `Ca <- (K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8890, #8923, #8927, #8929 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8872 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #8888, #8920, #8924 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8944 `Ca <- (Al<=0.1, Na<=0.2, Si<=0, Type<=2) [RHS<=1]` | #8873, #9287, #9478 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8936 `Ca <- (K<=0.5, Mg<=0.6, Si<=0, Type<=0) [RHS<=1]` | #8875, #8937, #9353, #9436, #9437, #9472 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8876 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #8908, #8909, #9460 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8938 `Ca <- (K<=0.2, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8877, #8910, #8931, #9252, #9475, #9476, #9477 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #8878 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #8905, #8928, #9308 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9445 `Ca <- (Al<=0.4, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #8879 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8886 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #8884, #8899, #8916, #8925, #8930 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8889 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #8901, #8926 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9322 `Ca <- (ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #8891, #8990 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8903 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #8898, #9303 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8904 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.7, Type<=0) [RHS<=1]` | #8900, #9300 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8921 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.9, Na<=0.7, Si<=0.8, Type<=0) [RHS<=1]` | #8902, #8922 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8906 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #8914, #8915, #9301, #9312 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #8933 `Ca <- (K<=0, Mg<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #8934, #9480, #9482 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8939 `Ca <- (Al<=0, Ba<=0, Mg<=0.6, Na<=0.9, Type<=0) [RHS<=1]` | #9279 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9285 `Ca <- (Al<=0.1, K<=0.9, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #8940, #9281 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8941 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=1]` | #9286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8951 `Ca <- (Al<=0.3, Na<=0, Si<=0.2, Type<=2) [RHS<=1]` | #8954, #9199 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8961 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #9463 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9004 `Ca <- (ID<=7, K<=0.2, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=1]` | #8976, #8997 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9102 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.9) [RHS<=1]` | #8980, #9261, #9264 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8991 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.9, Si<=0.4) [RHS<=1]` | #8993 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9029 `Ca <- (Ba<=0, ID<=1, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #9007, #9172 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9093 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=0.9) [RHS<=1]` | #9009, #9257 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9011 `Ca <- (Ba<=1, ID<=5, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=1]` | #9262 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9060 `Ca <- (Al<=0.1, ID<=9, Na<=0, Si<=0.6) [RHS<=1]` | #9221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9074 `Ca <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.2) [RHS<=1]` | #9078 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9095 `Ca <- (ID<=1, K<=0.8, Mg<=0.4, Na<=0.9) [RHS<=1]` | #9107, #9265, #9278 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9097 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=0.9) [RHS<=1]` | #9105 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9115 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #9134, #9143, #9247, #9306 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #9118 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.6) [RHS<=1]` | #9249 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9427 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #9122 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9428 `Ca <- (Al<=0, Mg<=0.9, Na<=0.5, Si<=0.5) [RHS<=1]` | #9124, #9153 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9125 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.6, Si<=0.1) [RHS<=1]` | #9133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9131 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=0.9, Si<=0.7) [RHS<=1]` | #9132, #9155, #9307 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9145 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.2) [RHS<=1]` | #9305 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9152 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.9, Si<=0.4) [RHS<=1]` | #9246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9200 `Ca <- (K<=0.2, Na<=0, Si<=0.1, Type<=0) [RHS<=1]` | #9157 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9163 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.3, Na<=0.4, Si<=0.1) [RHS<=1]` | #9315 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9189 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #9288 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9207 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.7, Si<=0.4, Type<=3) [RHS<=1]` | #9209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9231 `Ca <- (ID<=1, K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #9382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9232 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #9391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9268 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #9243, #9365, #9369, #9398 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #9248 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #9469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9253 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #9481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9259 `Ca <- (Al<=0.5, ID<=4, K<=0.9, Mg<=0, Na<=0.5) [RHS<=1]` | #9260 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9271 `Ca <- (K<=0, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=1]` | #9280 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9274 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #9283 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9316 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1]` | #9317 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9332 `Ca <- (Ba<=0, ID<=9, K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #9339 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9333 `Ca <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.6, Si<=0.9) [RHS<=1]` | #9336 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9334 `Ca <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.9, Si<=0.4) [RHS<=1]` | #9338 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9335 `Ca <- (Ba<=0, ID<=8, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #9359, #9360, #9361 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9409 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.2, Na<=0.9) [RHS<=1]` | #9349 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9411 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.6, Na<=0) [RHS<=1]` | #9350 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9421 `Ca <- (Al<=0.1, Ba<=1, K<=0.3, Mg<=0.2, Na<=0.9) [RHS<=1]` | #9351 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9358 `Ca <- (Al<=0.6, Ba<=0, ID<=9, K<=0.3, Mg<=0.2, Na<=0.9, Si<=0.5) [RHS<=1]` | #9357, #9364 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9371 `Ca <- (Ba<=0, ID<=5, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #9484 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9377 `Ca <- (Al<=0.8, ID<=2, K<=0, Si<=0.6) [RHS<=1]` | #9383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9404 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.4, Na<=0.9) [RHS<=1]` | #9405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9414 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #9424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9466 `Ca <- (Al<=0, K<=0.9, Mg<=0.9, Si<=0.4, Type<=1) [RHS<=1]` | #9468 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9467 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Si<=0.1, Type<=1) [RHS<=1]` | #9473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9489 `Ca <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.4, Si<=0.7) [RHS<=0]` | #9539, #9759 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #9688 `Ca <- (Al<=0, ID<=9, Mg<=0.7, Na<=0) [RHS<=0]` | #9491, #9515, #9779, #9782, #9790, #9791, #9793, #9828, #9829, #9843 | condizione ridondante × 10 |
| RHS=Ca, soglia 0 | #9493 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.4, Si<=0.2) [RHS<=0]` | #9498 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9495 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0]` | #9541, #9552, #9761 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9497 `Ca <- (Al<=0.3, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #9509, #9532, #9840, #9918, #9949, #9967, #9973 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9507 `Ca <- (Al<=0.3, ID<=9, Mg<=0.2, Na<=0, Si<=0.3) [RHS<=0]` | #9590 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9684 `Ca <- (Al<=0, ID<=4, Mg<=0.5, Na<=0.5) [RHS<=0]` | #9514, #9527, #9528, #9538, #9555, #9572, #9573, #9612, #9616, #9685, #9686, #9691, #9702, #9727, #9758, #9986, #9993 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 0 | #9521 `Ca <- (Al<=0.8, ID<=3, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #9971 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9523 `Ca <- (Al<=0.1, ID<=1, Mg<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #9610, #9871 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9526 `Ca <- (Al<=0, ID<=7, Mg<=0.7, Na<=0.2, Si<=0.6) [RHS<=0]` | #9717, #9728, #9729 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #9531 `Ca <- (Al<=0.1, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #9592, #9732 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #9964 `Ca <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #9548, #9551, #9556 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #9561 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #9566, #9576, #9624, #9637, #9652, #9662, #9681, #9682, #9813, #9936, #9938 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 0 | #9563 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #9609, #9622 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #9696 `Ca <- (Al<=0.4, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #9567, #9720, #9721, #9733, #9735 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9982 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #9591, #9647, #9655, #9985 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9600 `Ca <- (Al<=0.7, ID<=2, K<=0, Mg<=0.1, Na<=0.7) [RHS<=0]` | #9603, #9611, #9618, #9638, #9660, #9713, #9745, #9757, #9774 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9649 `Ca <- (Al<=0.4, ID<=1, K<=0.5, Na<=0.2, Si<=0.2) [RHS<=0]` | #9650, #9934 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #9663 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #9913 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9693 `Ca <- (Al<=0.1, K<=0.9, Mg<=0, Na<=0, Type<=0) [RHS<=0]` | #9784, #9786, #9798, #9802, #9803, #9833, #9888 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9746 `Ca <- (Al<=0.7, ID<=2, K<=0, Mg<=0.1, Si<=0.3) [RHS<=0]` | #9697, #9766 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9703 `Ca <- (Al<=0.6, ID<=1, K<=0.5, Mg<=0.1, Na<=0.7, Si<=0.7) [RHS<=0]` | #9856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9751 `Ca <- (Al<=0.5, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #9704, #9705, #9765, #9805, #9870 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9923 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #9707 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9760 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #9708 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9709 `Ca <- (Al<=0.5, ID<=2, K<=0.4, Mg<=0.1, Na<=0.7, Si<=0.7) [RHS<=0]` | #9711, #9742 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9712 `Ca <- (Al<=0.6, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0]` | #9872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9924 `Ca <- (ID<=9, K<=0.9, Mg<=0, Na<=0.1, Si<=0.1) [RHS<=0]` | #9722, #9734, #9960 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9724 `Ca <- (Al<=0.1, ID<=9, K<=0, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0]` | #9725, #9731, #9861, #9877, #9884, #9897 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9753 `Ca <- (Al<=0.2, ID<=4, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #9874, #9878, #9882 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #9767 `Ca <- (Al<=0.2, ID<=2, K<=0.5, Mg<=0.1, Si<=0.2) [RHS<=0]` | #9857, #9858 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #9956 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Si<=0.2) [RHS<=0]` | #9773 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9855 `Ca <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #9849, #9905 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9898 `Ca <- (Al<=0.3, Ba<=0, ID<=9, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0]` | #9900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9917 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #9999 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9926 `Ca <- (ID<=3, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #9937, #9940 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #9988 `Ca <- (Al<=0.1, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0]` | #9991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #10001 `Ba <- (Al<=0.9) [RHS<=3]` | #10005 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #10009 `Ba <- (Type<=9) [RHS<=3]` | #10003, #10006, #10007 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #10040 `Ba <- (Al<=0.2, Mg<=0.9, Si<=0.1) [RHS<=2]` | #10011, #10030 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10156 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #10012, #10162 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10013 `Ba <- (Al<=0.1, Na<=0.5, Si<=0.9) [RHS<=2]` | #10026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10031 `Ba <- (Al<=0, Si<=0.9, Type<=1) [RHS<=2]` | #10014, #10041, #10103, #10182 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10015 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #10032, #10069, #10181 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10223 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #10022, #10124, #10177, #10195, #10196, #10197, #10203, #10205 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #10023 `Ba <- (Al<=0.4, K<=0.5, Na<=0.6, Type<=4) [RHS<=2]` | #10045, #10046 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10025 `Ba <- (Al<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #10224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10222 `Ba <- (Al<=0, Ca<=4, Type<=1) [RHS<=2]` | #10027, #10063, #10120, #10198, #10225 | sbilanciata × 3; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10028 `Ba <- (Al<=0.5, Si<=0.9, Type<=0) [RHS<=2]` | #10110, #10208 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10036 `Ba <- (Ca<=2, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=2]` | #10033, #10084, #10190, #10212 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10114 `Ba <- (Ca<=2, Mg<=0.9, Si<=0.9) [RHS<=2]` | #10034, #10073, #10081, #10090, #10097, #10167, #10185, #10192, #10193, #10221, #10249 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10077 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #10035, #10039, #10091, #10107, #10140 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #10038 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #10104, #10129 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10171 `Ba <- (Al<=0.2, Ca<=3, K<=0.6, Si<=0.9) [RHS<=2]` | #10042, #10082, #10088, #10100, #10125, #10172, #10186 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10098 `Ba <- (Al<=0.3, K<=0.9, Si<=0.9, Type<=1) [RHS<=2]` | #10043, #10044 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10144 `Ba <- (Ca<=3, Mg<=0.9, Na<=0.2) [RHS<=2]` | #10047, #10157 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10246 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #10048, #10059, #10158, #10173, #10200, #10201, #10206, #10244 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10159 `Ba <- (K<=0.5, Mg<=0.9, Na<=0.6) [RHS<=2]` | #10049, #10094, #10211, #10214 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10050 `Ba <- (Ca<=2, K<=0.7, Si<=0.7, Type<=4) [RHS<=2]` | #10072, #10083, #10101, #10138 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10150 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #10051, #10219, #10239 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10245 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #10052, #10068, #10113, #10141, #10151, #10220 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #10143 `Ba <- (Ca<=4, Mg<=0.9, Na<=0.1) [RHS<=2]` | #10053, #10116 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10054 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #10070, #10086, #10126 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10056 `Ba <- (Al<=0.4, Ca<=2, Na<=0.8, Si<=0.3) [RHS<=2]` | #10071, #10087 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10133 `Ba <- (Al<=0.4, K<=0.9, Na<=0.7, Si<=0.5) [RHS<=2]` | #10057, #10085 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10128 `Ba <- (Al<=0.2, K<=0.9, Na<=0.7, Si<=0.7) [RHS<=2]` | #10058, #10130, #10131 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #10060 `Ba <- (Ca<=3, K<=0, Type<=2) [RHS<=2]` | #10179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10165 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.9) [RHS<=2]` | #10061, #10062, #10095, #10119, #10146, #10147, #10168, #10175, #10213, #10226, #10248 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=Ba, soglia 2 | #10064 `Ba <- (Ca<=2, ID<=9, Si<=0.7) [RHS<=2]` | #10066, #10247 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10149 `Ba <- (K<=0.9, Si<=0.2, Type<=1) [RHS<=2]` | #10067 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10074 `Ba <- (Ca<=1, K<=0.2, Na<=0.6) [RHS<=2]` | #10207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10075 `Ba <- (K<=0.9, Na<=0.4, Si<=0.5) [RHS<=2]` | #10233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10076 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #10078, #10142, #10237, #10238 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10236 `Ba <- (Ca<=3, K<=0.2, Si<=0.9) [RHS<=2]` | #10079, #10217 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10187 `Ba <- (Mg<=0.9, Si<=0) [RHS<=2]` | #10080, #10111, #10218 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10183 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #10089 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10092 `Ba <- (Al<=0.2, Ca<=4, Mg<=0.9, Si<=0.3) [RHS<=2]` | #10210, #10228 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10152 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #10102, #10136, #10137, #10139, #10189 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #10180 `Ba <- (Al<=0.5, Ca<=3, Si<=0.1, Type<=3) [RHS<=2]` | #10105, #10106, #10184 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #10108 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #10229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10117 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.6) [RHS<=2]` | #10209, #10227 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10134 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #10118, #10202 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10243 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #10121, #10216 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10122 `Ba <- (Al<=0.9, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #10194 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10204 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #10123, #10170 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10127 `Ba <- (Al<=0.4, K<=0.9, Na<=0.9, Si<=0.2) [RHS<=2]` | #10132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10145 `Ba <- (Ca<=1, Mg<=0.9, Na<=0.4) [RHS<=2]` | #10166 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10164 `Ba <- (ID<=9, K<=0.1, Mg<=0.9) [RHS<=2]` | #10191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10169 `Ba <- (Al<=0.2, K<=0.1, Mg<=0.9) [RHS<=2]` | #10178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10230 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #10188 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10253 `Ba <- (Al<=0.1, ID<=3, Na<=0.9) [RHS<=1]` | #10325, #10460, #10520 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10254 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #10577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10607 `Ba <- (Ca<=1, Na<=0.6, Si<=0.9, Type<=0) [RHS<=1]` | #10256 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10533 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #10257, #10272, #10273, #10292, #10371 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10319 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #10258, #10553 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10259 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #10264, #10390, #10639 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10415 `Ba <- (K<=0.9, Na<=0.1, Si<=0.1) [RHS<=1]` | #10261, #10675 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10266 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #10505 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10268 `Ba <- (Ca<=1, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=1]` | #10487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10576 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #10269, #10495 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10310 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #10270, #10280, #10562, #10567 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10514 `Ba <- (Al<=0.5, Ca<=0, Na<=0.4) [RHS<=1]` | #10271, #10299, #10347, #10348, #10351, #10353, #10395, #10396, #10421, #10422, #10424, #10430, #10436, #10498, #10517, #10542, #10570, #10572, #10584, #10586, #10587, #10600, #10601, #10610, #10615, #10643, #10666, #10667, #10668, #10669 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ba, soglia 1 | #10379 `Ba <- (Al<=0.1, Mg<=0.9, Type<=0) [RHS<=1]` | #10276, #10277, #10625 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10336 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #10279, #10309, #10597, #10629, #10630, #10632 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10612 `Ba <- (Ca<=1, Na<=0.6, Si<=0.3, Type<=4) [RHS<=1]` | #10282, #10294, #10473, #10659 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10609 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #10284, #10344, #10391, #10400, #10401, #10404, #10427, #10440, #10543 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #10481 `Ba <- (Ca<=2, Mg<=0.9, Si<=0.1) [RHS<=1]` | #10285, #10330, #10340, #10425, #10605 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10483 `Ba <- (Ca<=0, Mg<=0.9, Si<=0.9) [RHS<=1]` | #10286, #10320, #10346, #10397, #10399, #10403, #10416, #10420, #10429, #10431, #10433, #10434, #10536, #10538, #10539, #10541, #10608, #10613 | condizione ridondante × 18 |
| RHS=Ba, soglia 1 | #10482 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #10288, #10393, #10444 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10547 `Ba <- (K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #10289, #10290, #10450, #10519 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10447 `Ba <- (Al<=0.9, K<=0.3, Si<=0.1, Type<=1) [RHS<=1]` | #10291, #10321, #10507, #10688 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10297 `Ba <- (Ca<=2, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #10293, #10304, #10306, #10472, #10503, #10509, #10611 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10296 `Ba <- (Ca<=2, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=1]` | #10295, #10432, #10504, #10506, #10660, #10661 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10298 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #10508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10494 `Ba <- (ID<=9, K<=0.4, Si<=0.9) [RHS<=1]` | #10302, #10322, #10621, #10652, #10653, #10655 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #10382 `Ba <- (K<=0.4, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #10303, #10372, #10373, #10375, #10685, #10686, #10687, #10689 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #10511 `Ba <- (Al<=0.9, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #10305, #10329, #10334, #10618 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10307 `Ba <- (K<=0.9, Na<=0, Type<=0) [RHS<=1]` | #10574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10308 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #10388, #10527, #10561, #10606, #10622 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10555 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #10311, #10362, #10462, #10640, #10649, #10680 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10365 `Ba <- (Ca<=1, ID<=9, Na<=0.8, Si<=0.9) [RHS<=1]` | #10312, #10313, #10361, #10412, #10468, #10475 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10314 `Ba <- (Al<=0.8, ID<=4, Mg<=0.9, Na<=0.5) [RHS<=1]` | #10457, #10458, #10459 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10367 `Ba <- (Ca<=2, ID<=9, Na<=0.4, Si<=0.9) [RHS<=1]` | #10315, #10316, #10363, #10463, #10465, #10466, #10470, #10500, #10502, #10658 | sbilanciata × 7; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10530 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #10317, #10529, #10552 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10318 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #10646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10546 `Ba <- (Ca<=2, ID<=9, K<=0.9, Mg<=0.3, Si<=0.9) [RHS<=1]` | #10323, #10428 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10579 `Ba <- (ID<=9, K<=0.1, Na<=0.9) [RHS<=1]` | #10324, #10453, #10602, #10656 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10575 `Ba <- (ID<=4, K<=0.9, Na<=0.4) [RHS<=1]` | #10326, #10461, #10683 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10378 `Ba <- (Ca<=0, ID<=5, Si<=0.9) [RHS<=1]` | #10327, #10368, #10477, #10478, #10479 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10332 `Ba <- (Al<=0.9, K<=0.9, Mg<=0.7, Na<=0.4, Si<=0.5) [RHS<=1]` | #10333 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10335 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #10585, #10627, #10648 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10338 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #10631 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10664 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #10339, #10341 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10665 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #10342, #10354, #10663 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10343 `Ba <- (Al<=0.4, Ca<=3, Na<=0.6, Si<=0.1) [RHS<=1]` | #10426 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10512 `Ba <- (Al<=0, Ca<=1, Na<=0.4) [RHS<=1]` | #10345 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10350 `Ba <- (Al<=0.5, Ca<=0, Na<=0.8, Si<=0.9) [RHS<=1]` | #10352, #10398, #10402, #10417, #10418, #10419, #10423, #10535, #10537, #10540 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10623 `Ba <- (Al<=0.4, Mg<=0.9, Na<=0.6, Type<=0) [RHS<=1]` | #10355, #10518 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10636 `Ba <- (Al<=0.3, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #10356, #10446 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10634 `Ba <- (Al<=0.4, Mg<=0.9, Si<=0.5, Type<=0) [RHS<=1]` | #10357 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10386 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #10358, #10360 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10635 `Ba <- (Al<=0.6, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #10359 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10560 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #10364, #10469, #10471, #10501, #10557, #10641, #10651 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10366 `Ba <- (Ca<=2, ID<=4, Na<=0.5, Si<=0.9) [RHS<=1]` | #10464 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10513 `Ba <- (Al<=0.1, Ca<=0, Na<=0.9) [RHS<=1]` | #10370, #10534, #10566, #10628, #10645 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10633 `Ba <- (Al<=0.8, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=1]` | #10374, #10380, #10387 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10376 `Ba <- (Ca<=2, ID<=9, Si<=0.1) [RHS<=1]` | #10493, #10554 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10528 `Ba <- (Ca<=1, Mg<=0.9, Na<=0.4, Type<=0) [RHS<=1]` | #10389, #10569 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10673 `Ba <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #10394, #10674 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10490 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #10406, #10443, #10638, #10670 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10491 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #10407, #10677 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10488 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #10409, #10449 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10489 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #10410, #10441, #10448, #10492, #10510, #10596, #10637, #10672 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10411 `Ba <- (Al<=0.1, ID<=9, Mg<=0.9) [RHS<=1]` | #10451, #10521 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10515 `Ba <- (Al<=0.4, Ca<=0, Na<=0.6) [RHS<=1]` | #10435, #10497, #10499, #10526, #10583, #10588, #10599 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10564 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #10442, #10532, #10616, #10626, #10644 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10452 `Ba <- (Al<=0.6, ID<=9, K<=0) [RHS<=1]` | #10604, #10657 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10484 `Ba <- (Al<=0.7, Mg<=0.7, Na<=0) [RHS<=1]` | #10454, #10524, #10568 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10563 `Ba <- (ID<=8, K<=0.1, Mg<=0.9) [RHS<=1]` | #10456, #10603 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10558 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #10467, #10476, #10480, #10654 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10556 `Ba <- (Al<=0.4, ID<=9, Si<=0.5) [RHS<=1]` | #10474 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10578 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #10486, #10496, #10681, #10682 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10522 `Ba <- (Al<=0.9, ID<=9, K<=0.7, Na<=0.4) [RHS<=1]` | #10550 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10580 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #10523 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10531 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #10551 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10573 `Ba <- (K<=0.9, Mg<=0.9, Na<=0.9, Si<=0) [RHS<=1]` | #10671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10642 `Ba <- (Ca<=1, ID<=7, Mg<=0.3, Si<=0.9) [RHS<=1]` | #10650 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10691 `Ba <- (Al<=0, ID<=9, Na<=0.5) [RHS<=0]` | #10925 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10806 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #10694, #10695, #10708, #10765, #10767, #10770, #10812, #10848, #10859, #10918 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10907 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #10696, #10753, #10755, #10799, #10801, #10903 | condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #10773 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=0.9) [RHS<=0]` | #10707, #10807, #10809 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10709 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #10784 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10710 `Ba <- (Al<=0, K<=0.3, Na<=0.9, Si<=0.4) [RHS<=0]` | #10837, #10838 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10711 `Ba <- (Al<=0.1, K<=0.3, Na<=0.9, Si<=0.1) [RHS<=0]` | #10839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10712 `Ba <- (Al<=0.1, K<=0, Na<=0.9, Si<=0.2) [RHS<=0]` | #10840 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10718 `Ba <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.4) [RHS<=0]` | #10727, #10756, #10771, #10775, #10780, #10787, #10790, #10794, #10860, #10876, #10877, #10895 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #10720 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #10761, #10782, #10819, #10836 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #10721 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #10785 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10730 `Ba <- (Al<=0.1, ID<=9, K<=0, Na<=0.9) [RHS<=0]` | #10862, #10890, #10933 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #10904 `Ba <- (Al<=0.1, ID<=9, Na<=0.1, Si<=0.6) [RHS<=0]` | #10733, #10751, #10758, #10803, #10853 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #10739 `Ba <- (Al<=0, K<=0.3, Na<=0.9, Type<=0) [RHS<=0]` | #10931 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10752 `Ba <- (Al<=0.2, ID<=8, K<=0.9, Na<=0.8, Si<=0.1) [RHS<=0]` | #10768, #10798, #10846 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #10914 `Ba <- (Al<=0.3, ID<=5, Na<=0.4, Si<=0.1) [RHS<=0]` | #10754, #10757, #10764, #10766, #10769, #10800, #10802, #10847 | condizione ridondante × 8 |
| RHS=Ba, soglia 0 | #10762 `Ba <- (Al<=0.1, K<=0, Na<=0.4, Si<=0.7, Type<=0) [RHS<=0]` | #10781, #10929 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10866 `Ba <- (Al<=0.1, Ca<=1, Mg<=0, Si<=0.1) [RHS<=0]` | #10776, #10816, #10873 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #10879 `Ba <- (Al<=0.2, Mg<=0, Na<=0.5, Si<=0.1) [RHS<=0]` | #10777, #10872 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #10779 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #10786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10791 `Ba <- (Al<=0.3, Ca<=1, Na<=0.3, Si<=0) [RHS<=0]` | #10884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10817 `Ba <- (Al<=0, Ca<=1, K<=0.3, Mg<=0.9, Si<=0.8) [RHS<=0]` | #10821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10863 `Ba <- (Al<=0.3, ID<=2, K<=0.9, Si<=0.1) [RHS<=0]` | #10913, #10928 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10868 `Ba <- (Al<=0, ID<=1) [RHS<=0]` | #10891, #10892, #10893, #10894, #10896, #10898, #10899 | condizione ridondante × 7 |
| RHS=Ba, soglia 0 | #10916 `Ba <- (Al<=0.1, ID<=9, Na<=0.5, Si<=0.1) [RHS<=0]` | #10926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #10941 `Fe <- (Ba<=9) [RHS<=1]` | #10937, #10939, #10940, #10943 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #11031 `Fe <- (Al<=0.2, ID<=7) [RHS<=0]` | #10945, #11038 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11034 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #10946, #10989, #11039 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #11033 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #10947, #10990, #11040 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #10948 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #11109, #11156 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #10951 `Fe <- (Al<=0.8, Na<=0.3, Si<=0.4) [RHS<=0]` | #10952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10953 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #11012, #11122 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #10954 `Fe <- (Al<=0.4, Na<=0.8, Si<=0.4) [RHS<=0]` | #10982 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10969 `Fe <- (Al<=0.4, Si<=0.2, Type<=2) [RHS<=0]` | #10955, #10976, #10984 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #10956 `Fe <- (Al<=0.7, Na<=0.4, Si<=0.4) [RHS<=0]` | #11052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10968 `Fe <- (Al<=0.3, Si<=0.4, Type<=2) [RHS<=0]` | #10957, #10975, #10983, #11061 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #11118 `Fe <- (Mg<=0.1, Si<=0.9) [RHS<=0]` | #10958, #11140 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #10960 `Fe <- (Mg<=0.9, Si<=0.1, Type<=2) [RHS<=0]` | #10985, #11135 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11136 `Fe <- (Ca<=2, Si<=0.4, Type<=0) [RHS<=0]` | #10961, #10970 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #10981 `Fe <- (Al<=0.2, Mg<=0.9, Si<=0.9) [RHS<=0]` | #10962, #10966, #11030, #11042, #11043, #11059, #11068, #11111 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Fe, soglia 0 | #11100 `Fe <- (ID<=9, Mg<=0.7, Na<=0.9) [RHS<=0]` | #10963, #10987, #11063, #11102 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #10967 `Fe <- (Al<=0.2, Si<=0.5, Type<=2) [RHS<=0]` | #10974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10971 `Fe <- (Al<=0.5, Si<=0.1, Type<=2) [RHS<=0]` | #10977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11146 `Fe <- (Ca<=0, Na<=0.3, Si<=0.4) [RHS<=0]` | #10972, #10980, #10992, #10997, #11010, #11121, #11150 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10973 `Fe <- (Al<=0.2, Ca<=0, Si<=0.9) [RHS<=0]` | #11143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10978 `Fe <- (Ca<=1, K<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #10979, #11015, #11049 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11057 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #10986, #11073, #11079, #11138 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #10988 `Fe <- (Ca<=1, ID<=9, Mg<=0.5) [RHS<=0]` | #11071 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11134 `Fe <- (Mg<=0.9, Na<=0.8, Si<=0.4) [RHS<=0]` | #10991, #11009, #11016, #11120, #11137, #11144 | condizione ridondante × 6 |
| RHS=Fe, soglia 0 | #11095 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #10993, #10994, #10995, #11093, #11127, #11128, #11130, #11131, #11132, #11164, #11165 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11005 `Fe <- (Ca<=2, ID<=9, Na<=0.8, Si<=0.7) [RHS<=0]` | #10996, #11002, #11003, #11004, #11045, #11062, #11110, #11141 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11011 `Fe <- (Al<=0.5, Na<=0.9, Si<=0.4, Type<=2) [RHS<=0]` | #10999, #11044, #11114 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #11001 `Fe <- (Al<=0.8, Ca<=1, Na<=0, Si<=0.7) [RHS<=0]` | #11000, #11029 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11007 `Fe <- (Al<=0.2, Mg<=0.9, Type<=1) [RHS<=0]` | #11041 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11008 `Fe <- (Ca<=2, ID<=9, Si<=0.1) [RHS<=0]` | #11086, #11092 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11054 `Fe <- (Na<=0, Si<=0.9, Type<=1) [RHS<=0]` | #11013 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11017 `Fe <- (ID<=7, Mg<=0.9, Type<=0) [RHS<=0]` | #11091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11018 `Fe <- (Al<=0.3, ID<=9, Mg<=0.9) [RHS<=0]` | #11020 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11084 `Fe <- (Al<=0.4, ID<=6, Si<=0.7) [RHS<=0]` | #11019, #11051 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11021 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #11037, #11117 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11023 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #11103 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11024 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #11147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11026 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #11067 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11027 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #11148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11069 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #11035, #11090 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11036 `Fe <- (Al<=0.3, ID<=5) [RHS<=0]` | #11108 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11083 `Fe <- (Al<=0.3, ID<=9, Si<=0.5) [RHS<=0]` | #11046, #11082 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11125 `Fe <- (Ca<=1, ID<=5, Type<=0) [RHS<=0]` | #11047, #11123, #11155 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11126 `Fe <- (Ca<=2, ID<=4, Type<=0) [RHS<=0]` | #11048, #11124, #11157 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11166 `Fe <- (Al<=0, Type<=2) [RHS<=0]` | #11058, #11098 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11060 `Fe <- (Al<=0.5, K<=0, Si<=0.9) [RHS<=0]` | #11149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11065 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #11064, #11129, #11142 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11075 `Fe <- (ID<=9, K<=0.1) [RHS<=0]` | #11066 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11074 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #11139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11076 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #11077 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11101 `Fe <- (ID<=2, Mg<=0.9, Na<=0.9) [RHS<=0]` | #11154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11115 `Fe <- (Al<=0.4, Ca<=1, K<=0.1, Si<=0.9) [RHS<=0]` | #11104, #11113 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11151 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #11116 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11160 `Fe <- (ID<=9, Na<=0.3, Si<=0.9) [RHS<=0]` | #11163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #11176 `Type <- (Ba<=9) [RHS<=6]` | #11171, #11173, #11174, #11175 | sbilanciata × 4 |
| RHS=Type, soglia 5 | #11177 `Type <- (K<=0.9, Na<=0, Si<=0.3) [RHS<=5]` | #11185, #11191 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 5 | #11187 `Type <- (Ba<=0, Na<=0.1, Si<=0.2) [RHS<=5]` | #11178, #11180, #11189 | sbilanciata × 3 |
| RHS=Type, soglia 5 | #11179 `Type <- (Al<=0.9, Na<=0, Si<=0.3) [RHS<=5]` | #11188 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #11186 `Type <- (Ba<=1, Na<=0.1, Si<=0.1) [RHS<=5]` | #11181, #11193 | sbilanciata × 2 |
| RHS=Type, soglia 4 | #11203 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #11196, #11199, #11205, #11208, #11212 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #11313 `Type <- (ID<=8, K<=0.9, Na<=0.3) [RHS<=1]` | #11294, #11326, #11387, #11401 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #11295 `Type <- (ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1]` | #11302 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11407 `Type <- (ID<=3, Na<=0.8, Si<=0.9) [RHS<=1]` | #11296, #11331, #11369, #11389 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #11315 `Type <- (ID<=3, K<=0.9, Na<=0.8) [RHS<=1]` | #11297, #11310, #11327 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #11298 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #11375, #11395, #11397 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #11299 `Type <- (Al<=0.9, ID<=9, Na<=0) [RHS<=1]` | #11328, #11406 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #11300 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #11396 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11312 `Type <- (ID<=7, K<=0.9, Na<=0.5) [RHS<=1]` | #11301, #11325, #11386, #11398, #11408 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11306 `Type <- (Al<=0.2, ID<=6, Na<=0.7) [RHS<=1]` | #11349 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11307 `Type <- (Al<=0.8, Ca<=1, ID<=3) [RHS<=1]` | #11335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11343 `Type <- (Ca<=0, ID<=6) [RHS<=1]` | #11308, #11390 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11309 `Type <- (Al<=0.1, Ca<=1, ID<=9) [RHS<=1]` | #11376 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11364 `Type <- (Al<=0.8, ID<=2) [RHS<=1]` | #11311, #11324, #11356, #11385 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #11314 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #11348 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11316 `Type <- (ID<=9, K<=0.9, Na<=0) [RHS<=1]` | #11391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11333 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #11318, #11344, #11346, #11362, #11383 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #11342 `Type <- (Ca<=2, ID<=1) [RHS<=1]` | #11319, #11358, #11366, #11378 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #11388 `Type <- (Ca<=1, ID<=9, Na<=0.4) [RHS<=1]` | #11321, #11339 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11377 `Type <- (Al<=0.2, Ca<=1, ID<=9, Na<=0.5) [RHS<=1]` | #11330, #11354 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11336 `Type <- (Ca<=0, ID<=9, K<=0.4) [RHS<=1]` | #11347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11337 `Type <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #11393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11405 `Type <- (ID<=8, Na<=0.6, Si<=0.3) [RHS<=1]` | #11338, #11392 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11380 `Type <- (ID<=9, Mg<=0.6) [RHS<=1]` | #11340, #11353, #11382, #11410 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #11402 `Type <- (ID<=9, Na<=0.1, Si<=0.8) [RHS<=1]` | #11345 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11357 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #11365 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11368 `Type <- (Al<=0.1, ID<=5, K<=0) [RHS<=1]` | #11360 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11404 `Type <- (ID<=7, Na<=0.8, Si<=0.4) [RHS<=1]` | #11370, #11394 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11371 `Type <- (Al<=0.9, ID<=7, Si<=0.1) [RHS<=1]` | #11374 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11373 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #11384, #11400 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11413 `Type <- (Al<=0.9, ID<=1, Na<=0.7) [RHS<=0]` | #11535, #11553, #11562, #11633 | sbilanciata × 4 |
| RHS=Type, soglia 0 | #11416 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #11635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11419 `Type <- (Al<=0.9, ID<=2, Na<=0.2) [RHS<=0]` | #11538, #11557, #11563, #11638 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #11631 `Type <- (Al<=0.3, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0]` | #11420, #11422, #11500 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #11474 `Type <- (ID<=6, K<=0.4, Mg<=0, Si<=0.1) [RHS<=0]` | #11421, #11532, #11546, #11548, #11604 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #11522 `Type <- (Al<=0.5, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #11423 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11426 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #11450, #11527 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #11427 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #11451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11428 `Type <- (Ca<=1, ID<=4, Mg<=0, Na<=0.7) [RHS<=0]` | #11510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11636 `Type <- (Ca<=1, ID<=5, Na<=0.1) [RHS<=0]` | #11429 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11436 `Type <- (ID<=4, Mg<=0, Na<=0.7, Si<=0.8) [RHS<=0]` | #11442, #11452, #11605 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11437 `Type <- (ID<=4, Mg<=0.3, Na<=0.2, Si<=0.8) [RHS<=0]` | #11454 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11443 `Type <- (ID<=3, Mg<=0, Na<=0.7, Si<=0.9) [RHS<=0]` | #11453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11449 `Type <- (ID<=5, K<=0, Mg<=0.1, Na<=0.9) [RHS<=0]` | #11445, #11447 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #11446 `Type <- (ID<=9, K<=0, Mg<=0, Na<=0.2) [RHS<=0]` | #11495 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11628 `Type <- (Al<=0.5, ID<=4, K<=0.4, Mg<=0) [RHS<=0]` | #11457, #11523 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 0 | #11472 `Type <- (ID<=7, K<=0, Mg<=0, Si<=0.2) [RHS<=0]` | #11481 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11473 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #11602, #11603 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11476 `Type <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=0]` | #11479 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11477 `Type <- (Ca<=2, ID<=4, K<=0, Mg<=0.2, Si<=0.1) [RHS<=0]` | #11478, #11542 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #11484 `Type <- (Al<=0.9, ID<=9, K<=0, Mg<=0, Na<=0.6) [RHS<=0]` | #11485 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11616 `Type <- (Al<=0.2, ID<=9, K<=0, Mg<=0) [RHS<=0]` | #11486 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11618 `Type <- (Al<=0.2, ID<=8, K<=0, Mg<=0.2) [RHS<=0]` | #11489, #11491 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11497 `Type <- (Al<=0.2, ID<=7, K<=0, Na<=0.7, Si<=0.2) [RHS<=0]` | #11499, #11502, #11543, #11600 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 0 | #11503 `Type <- (Al<=0.8, ID<=1, Si<=0.1) [RHS<=0]` | #11580 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11567 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #11507, #11550, #11607, #11617 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 0 | #11508 `Type <- (Ca<=1, ID<=4, K<=0, Mg<=0.2) [RHS<=0]` | #11509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11511 `Type <- (Ca<=1, ID<=9, K<=0, Mg<=0) [RHS<=0]` | #11589 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11521 `Type <- (Al<=0.2, ID<=6, Mg<=0.2, Na<=0.3) [RHS<=0]` | #11526 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11624 `Type <- (Al<=0.8, ID<=4, K<=0.3, Mg<=0) [RHS<=0]` | #11549 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11551 `Type <- (ID<=2, K<=0.3, Na<=0.4) [RHS<=0]` | #11634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11552 `Type <- (ID<=2, K<=0, Na<=0.9) [RHS<=0]` | #11613 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11554 `Type <- (ID<=3, K<=0.4, Na<=0.2) [RHS<=0]` | #11641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11555 `Type <- (ID<=5, K<=0.3, Na<=0.1) [RHS<=0]` | #11642, #11644 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11639 `Type <- (ID<=1, Na<=0.7, Si<=0.9) [RHS<=0]` | #11558, #11591 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11559 `Type <- (Ca<=2, ID<=4, K<=0, Si<=0.2) [RHS<=0]` | #11597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Fe, soglia RHS=1) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 10935 | `Fe <- (Al<=0.9) [RHS<=1]` | 2404 |
| 10940 | `Fe <- (RI<=0.9) [RHS<=1]` | 3528 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 75.62%; il minimo è 75.62%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 11648 a 6954 regole riduce il termine quadratico di circa **2.8 volte** ((11648/6954)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 4145 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_107_5/soglia_9/rfd_potate_glass_107_5_soglia_9.csv`
