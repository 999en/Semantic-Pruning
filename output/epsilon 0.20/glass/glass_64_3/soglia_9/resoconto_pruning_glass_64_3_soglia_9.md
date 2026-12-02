# Potatura semantica delle RFD — glass_64_3, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_glass.csv`
- Dataset: `glass_64_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 11648 |
| RFD dopo il pruning | 7236 |
| RFD rimosse | 4412 |
| Riduzione | 37.9% |
| Gruppi (RHS, soglia RHS) | 73 |
| Cluster totali | 7236 |
| Cluster con più di una RFD | 1457 |
| Cluster da una sola RFD | 5779 |
| RFD con donor set vuoto (non fuse) | 4760 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.59x |

## Lettura del risultato

La riduzione è 37.9% (4412 regole su 11648). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 1457 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=4. Cluster di 11 regole; rappresentante scelta: #6938 `Ca <- (K<=0.8, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6848 | `Ca <- (Ba<=2, K<=0.9, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=4]` | 5 | 525 | 0.4953 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 6860 | `Ca <- (Al<=0.9, Ba<=1, Mg<=0.9, Si<=0.8) [RHS<=4]` | 4 | 464 | 1.0900 | 0.1193 | sbilanciata (somma distanze 1.0900 contro 0.4923) |
| 6938 | `Ca <- (K<=0.8, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=4]` | 4 | 534 | 0.4923 | 0.0000 | **rappresentante** |

La regola #6848 ha 5 attributi LHS contro 4 di #6938, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=K, soglia RHS=0.6. Cluster di 22 regole; rappresentante scelta: #4998 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4998 | `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | 4 | 5 | 0.0000 | 0.0000 | **rappresentante** |
| 5071 | `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | 4 | 5 | 2.6000 | 0.0000 | sbilanciata (somma distanze 2.6000 contro 0.0000) |
| 5129 | `K <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | 4 | 5 | 0.2000 | 0.0000 | sbilanciata (somma distanze 0.2000 contro 0.0000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #4998 ha la somma di distanze minima (0.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #5071 (2.6000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 0.9 | #40 `Na <- (Al<=0.1, Ca<=0, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=0.9]` | #11, #13, #14 | condizione ridondante × 3 |
| RHS=Na, soglia 0.9 | #15 `Na <- (ID<=7, K<=0, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=0.9]` | #16, #17, #18, #21, #37, #38 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #20 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #25, #42, #44, #45 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Na, soglia 0.9 | #23 `Na <- (Al<=0.1, Ba<=0, K<=0, Si<=0.1, Type<=0) [RHS<=0.9]` | #61, #62 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #50 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #32, #43 | condizione ridondante × 2 |
| RHS=Na, soglia 0.8 | #94 `Na <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.8]` | #65, #67 | condizione ridondante × 2 |
| RHS=Na, soglia 0.8 | #69 `Na <- (Ca<=2, ID<=2, K<=0.1, Si<=0.1) [RHS<=0.8]` | #66, #79, #91 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 0.7 | #110 `Na <- (Al<=0.1, ID<=5, Si<=0.1, Type<=0) [RHS<=0.7]` | #118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.6 | #168 `Na <- (Al<=0.1, ID<=1, Si<=0.1) [RHS<=0.6]` | #141, #142, #143, #144, #145, #146, #160, #161 | condizione ridondante × 8 |
| RHS=Mg, soglia 0.9 | #415 `Mg <- (Al<=0.8, Ca<=0, K<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.9]` | #235, #259, #260, #261, #281, #339, #340, #342, #343, #346, #348, #349, #421, #425, #427, #428, #429, #483, #484 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Mg, soglia 0.9 | #451 `Mg <- (Ca<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #241 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #247 `Mg <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #249 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #334 `Mg <- (K<=0, Na<=0, Type<=0) [RHS<=0.9]` | #268, #270, #326, #327, #329 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.9 | #315 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #277 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #454 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.5) [RHS<=0.9]` | #301 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #302 `Mg <- (Al<=0.3, ID<=9, K<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #371, #382, #383 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.9 | #480 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #307, #380 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #308 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.9]` | #487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #309 `Mg <- (Al<=0.2, ID<=9, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #318 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #453 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.9]` | #312, #385 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #390 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #313, #386, #400 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #314 `Mg <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #489 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #391 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #373 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #481 `Mg <- (Al<=0.2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #384 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #407 `Mg <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #434 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #476 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #609 `Mg <- (ID<=1, K<=0.3, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #493, #516, #542, #549, #588, #592, #594, #615, #642, #672 | sbilanciata × 4; condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.8 | #496 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #528, #546, #614 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #668 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #524, #673, #675 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #541 `Mg <- (Fe<=0, ID<=1, Na<=0.9, Si<=0.4) [RHS<=0.8]` | #667, #671 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.8 | #618 `Mg <- (Al<=0.4, Na<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #558 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #664 `Mg <- (Ba<=0, Ca<=0, K<=0.3, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #561, #562 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #651 `Mg <- (Al<=0.5, ID<=1, K<=0.1, Si<=0.7) [RHS<=0.8]` | #674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #796 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #682, #746, #758, #780 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.7 | #684 `Mg <- (Ca<=1, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #713 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #686 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #727, #753, #754, #761, #788, #789 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #774 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.6) [RHS<=0.7]` | #720, #783 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #750 `Mg <- (Ca<=1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #721, #785 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #772 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #773, #782, #793 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.5 | #944 `Mg <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.5]` | #882, #883, #922, #930, #932, #946, #984, #1026 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #884 `Mg <- (Ca<=1, ID<=2, K<=0.2, Na<=0.1) [RHS<=0.5]` | #971, #986 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #972 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #916, #927, #1021 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1017 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #1012 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.4 | #1051 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #1070, #1079 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.4 | #1058 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #1068, #1075 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #1113 `Mg <- (ID<=1, K<=0.3, Si<=0.1) [RHS<=0.3]` | #1092, #1124, #1148, #1161 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1162 `Mg <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=0.3]` | #1116, #1117, #1140, #1153 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.3 | #1182 `Mg <- (ID<=2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #1119, #1128, #1175, #1188 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.3 | #1159 `Mg <- (Al<=0.1, ID<=4, K<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #1146, #1160 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1150 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.3) [RHS<=0.3]` | #1154, #1179, #1180 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #1176 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #1155 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #1257 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #1189, #1190, #1191 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.2 | #1239 `Mg <- (Ba<=0, ID<=1, K<=0.4, Na<=0.4, Si<=0.1) [RHS<=0.2]` | #1192, #1213, #1240, #1252 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1350 `Al <- (Ba<=1, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #1383, #1464, #1526, #1620, #1640 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1351 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #1479, #1527, #1637 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1638 `Al <- (Ca<=2, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #1352, #1379, #1467, #1468, #1481, #1529 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1353 `Al <- (ID<=2, Si<=0) [RHS<=0.9]` | #1373, #1385, #1438, #1462, #1513, #1517, #1555, #1556, #1582, #1618, #1619, #1642, #1668 | condizione ridondante × 13 |
| RHS=Al, soglia 0.9 | #1520 `Al <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1355, #1473, #1478, #1525, #1587 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1356 `Al <- (ID<=9, K<=0.4, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=0.9]` | #1374, #1477, #1535 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1357 `Al <- (Ca<=2, ID<=4, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1519, #1523, #1585 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1662 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #1360, #1596 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1362 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #1522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1538 `Al <- (Ca<=1, ID<=8, Mg<=0.3, Na<=0.9, Si<=0.3) [RHS<=0.9]` | #1365, #1367, #1483, #1531, #1539, #1562, #1564, #1565, #1622 | sbilanciata × 7; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1528 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #1366, #1375, #1426, #1536 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1368 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #1400, #1493, #1547 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1461 `Al <- (K<=0.2, Na<=0, Si<=0.1) [RHS<=0.9]` | #1369, #1399, #1590, #1607 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #1370 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #1401, #1608 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1372 `Al <- (ID<=9, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.9]` | #1658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1482 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #1376, #1427, #1471, #1544, #1569 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1570 `Al <- (Ca<=1, ID<=9, K<=0.4, Mg<=0.9, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #1377, #1614 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1518 `Al <- (ID<=2, K<=0.4, Si<=0.3) [RHS<=0.9]` | #1378, #1465 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1380 `Al <- (ID<=7, K<=0, Mg<=0.9, Si<=0.6) [RHS<=0.9]` | #1432, #1433, #1561 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1516 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #1381, #1459, #1621 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1583 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #1384, #1511, #1540, #1566, #1659 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #1392 `Al <- (Ca<=0, Mg<=0.9, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #1413, #1494, #1600, #1631, #1675, #1676 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1393 `Al <- (Ca<=1, Mg<=0.9, Na<=0, Si<=0.5) [RHS<=0.9]` | #1424 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1460 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #1397, #1589 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1567 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #1398, #1545, #1546 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1402 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #1445, #1514, #1665 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1404 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.1) [RHS<=0.9]` | #1503, #1674 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1405 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0) [RHS<=0.9]` | #1430, #1491 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1448 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #1406, #1414, #1441, #1509, #1623 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #1407 `Al <- (Ba<=0, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #1408, #1443, #1501, #1578, #1625 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1409 `Al <- (Ba<=1, Mg<=0, Na<=0.7, Si<=0.4, Type<=0) [RHS<=0.9]` | #1442, #1624 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1410 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.9]` | #1626 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1411 `Al <- (Ba<=0, Mg<=0, Na<=0.3, Si<=0.2, Type<=3) [RHS<=0.9]` | #1417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1574 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #1412, #1444, #1552, #1572, #1628 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #1418 `Al <- (Ca<=1, K<=0.4, Mg<=0, Si<=0.1, Type<=3) [RHS<=0.9]` | #1629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1428 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #1434, #1548, #1575, #1598 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1435 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #1592, #1595, #1650 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #1667 `Al <- (ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #1436, #1610, #1612, #1657 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #1439 `Al <- (Ca<=1, ID<=9, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #1489 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1450 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #1652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1498 `Al <- (Na<=0.9, Si<=0, Type<=0) [RHS<=0.9]` | #1455, #1559, #1568, #1648, #1654 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1466 `Al <- (ID<=7, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #1616 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1470 `Al <- (ID<=7, K<=0.9, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #1486, #1487, #1541, #1542 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1472 `Al <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #1474 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1475 `Al <- (ID<=7, K<=0.9, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #1543 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1476 `Al <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #1615 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1484 `Al <- (Ba<=0, ID<=9, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #1485, #1584 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1603 `Al <- (Ca<=1, K<=0.4, Mg<=0.9, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #1505 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1666 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #1506, #1521 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1661 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #1507, #1508 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1580 `Al <- (ID<=7, Mg<=0.3, Si<=0.1) [RHS<=0.9]` | #1512, #1581, #1646, #1677, #1678 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1515 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #1553, #1554, #1557 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1537 `Al <- (Ca<=1, ID<=9, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=0.9]` | #1571 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1549 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #1576, #1653 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1591 `Al <- (ID<=1, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1594 `Al <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #1664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1611 `Al <- (ID<=8, K<=0.4, Na<=0.8, Si<=0.1) [RHS<=0.9]` | #1613 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1669 `Al <- (ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1773 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #1681, #1788 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1737 `Al <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.8]` | #1682, #1760, #1789 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1687 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #1695, #1844 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1688 `Al <- (Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.8]` | #1689, #1690, #1696, #1699, #1846, #1899 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1692 `Al <- (Ca<=2, ID<=9, Mg<=0, Na<=0.1) [RHS<=0.8]` | #1698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1694 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #1697, #1716 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1847 `Al <- (ID<=1, K<=0.4, Na<=0.7, Si<=0.6) [RHS<=0.8]` | #1702, #1704, #1732, #1739, #1763, #1811, #1848, #1870, #1873, #1886, #1887, #1888, #1898, #1905, #1906, #1907 | condizione ridondante × 12; sbilanciata × 4 |
| RHS=Al, soglia 0.8 | #1705 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #1722, #1735, #1736, #1762, #1790, #1858, #1908 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1710 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #1892, #1910 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1712 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #1715, #1724, #1734, #1792, #1891, #1912 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1713 `Al <- (Ca<=2, ID<=8, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.8]` | #1882 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1714 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #1723, #1733, #1791, #1911 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1880 `Al <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=0.8]` | #1719, #1765 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1720 `Al <- (K<=0, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.8]` | #1725, #1728, #1766, #1925 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1721 `Al <- (K<=0.3, Na<=0.3, Si<=0, Type<=0) [RHS<=0.8]` | #1747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1729 `Al <- (Ca<=2, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.8]` | #1783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1741 `Al <- (ID<=1, K<=0.9, Si<=0.1, Type<=0) [RHS<=0.8]` | #1853, #1916, #1919 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #1742 `Al <- (Ca<=2, Mg<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #1842, #1900 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1758 `Al <- (Ca<=0, Mg<=0.4, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #1863 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1890 `Al <- (ID<=7, K<=0.3, Mg<=0.9, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #1761 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1822 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #1764, #1845, #1854, #1917 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1795 `Al <- (Ba<=0, ID<=3, K<=0.9, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #1799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1804 `Al <- (K<=0.2, Mg<=0.9, Na<=0.3, Si<=0) [RHS<=0.8]` | #1830, #1840 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1877 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #1806, #1889 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1807 `Al <- (ID<=1, K<=0.9, Na<=0.3) [RHS<=0.8]` | #1814, #1927 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1820 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.6) [RHS<=0.8]` | #1852, #1915 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1821 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #1851, #1914 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1831 `Al <- (Ca<=1, K<=0, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #1834 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1841 `Al <- (K<=0.4, Mg<=0.9, Na<=0.2, Si<=0, Type<=1) [RHS<=0.8]` | #1868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1894 `Al <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #1897 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1895 `Al <- (ID<=7, K<=0.9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #1896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2028 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #1934, #2034 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1990 `Al <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.7]` | #1937, #2006 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1983 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.1, Type<=2) [RHS<=0.7]` | #1939, #2032, #2175 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2083 `Al <- (ID<=9, K<=0.3, Na<=0.2, Si<=0.6, Type<=1) [RHS<=0.7]` | #1945, #2023, #2085, #2157, #2158, #2224, #2229 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #1946 `Al <- (Ca<=3, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #1952, #2021, #2084, #2095, #2096, #2098, #2154, #2170, #2225 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.7 | #1995 `Al <- (ID<=1, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.7]` | #1954, #1964, #1989, #2014, #2052, #2058, #2097, #2100, #2122, #2135, #2147, #2149, #2155, #2156, #2168, #2191, #2192, #2223, #2227 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #2071 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #1957, #2106, #2212 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #1962 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #1971, #1981, #2037, #2144, #2167, #2187, #2188 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #1963 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #1972, #1982, #2038, #2159, #2160, #2189, #2196 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1965 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #2165, #2193, #2202 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #2112 `Al <- (ID<=4, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #1969, #2163 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1973 `Al <- (Ca<=2, ID<=9, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #2164, #2203 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2108 `Al <- (ID<=9, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #1992 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2041 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.9, Na<=0.3) [RHS<=0.7]` | #1993, #2020 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2153 `Al <- (ID<=8, K<=0.3, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #1994, #2022, #2121 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #1996 `Al <- (ID<=2, K<=0.3, Si<=0.1, Type<=0) [RHS<=0.7]` | #2060, #2111 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #1997 `Al <- (ID<=7, K<=0.3, Mg<=0.9, Si<=0) [RHS<=0.7]` | #2152 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2094 `Al <- (ID<=9, K<=0.1, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #2012 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2099 `Al <- (ID<=4, K<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #2015 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2102 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #2016, #2105 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #2074 `Al <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #2017, #2103, #2107, #2213 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2113 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #2018, #2086 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2073 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #2024, #2092, #2109, #2211 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #2190 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #2039, #2143 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2114 `Al <- (ID<=1, K<=0.9, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #2053 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2118 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #2054, #2148, #2169, #2194 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #2056 `Al <- (ID<=1, K<=0.9, Na<=0.2) [RHS<=0.7]` | #2061, #2221 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2072 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #2110, #2214 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2079 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #2101, #2210 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2138 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.7]` | #2150, #2166, #2201 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #2140 `Al <- (Fe<=0, ID<=1, K<=0.4, Na<=0.9, Si<=0.3) [RHS<=0.7]` | #2141, #2205 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2290 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #2231, #2233, #2239 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #2232 `Al <- (Ba<=0, K<=0, Mg<=0.1, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.6]` | #2236 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2292 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #2240 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2254 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.6]` | #2259, #2286 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2370 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #2256, #2258, #2288, #2367 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #2366 `Al <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.6]` | #2257, #2403, #2411 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #2260 `Al <- (ID<=4, K<=0.3, Si<=0) [RHS<=0.6]` | #2291, #2378, #2405, #2418 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #2262 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #2297, #2310, #2399, #2420, #2475, #2502, #2538, #2542 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #2284 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #2267, #2268, #2315, #2316, #2328, #2354, #2391, #2402, #2404, #2456, #2481, #2482, #2504 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2271 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #2460, #2489, #2493, #2494 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Al, soglia 0.6 | #2280 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.6]` | #2467, #2484, #2510 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #2296 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #2472, #2539 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2392 `Al <- (Ba<=0, ID<=7, K<=0, Mg<=0.9, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #2306, #2394, #2434 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2388 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #2307 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2381 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #2312, #2408, #2519, #2520 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2337 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #2474, #2541 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2495 `Al <- (Ba<=0, ID<=8, Mg<=0, Na<=0.5, Si<=0.3) [RHS<=0.6]` | #2345, #2395, #2396, #2439, #2445 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #2496 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #2346, #2440, #2491 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #2497 `Al <- (Ba<=0, ID<=9, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #2347, #2442 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2356 `Al <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #2348, #2443, #2529 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #2500 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #2350, #2446, #2513 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2353 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #2389 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2368 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #2409, #2512 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2382 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #2407, #2521 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2486 `Al <- (Ba<=0, ID<=9, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #2390 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2436 `Al <- (Ba<=0, Fe<=0, ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #2524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2501 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #2503 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2572 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #2576, #2609 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #2577 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #2587, #2732, #2744 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #2670 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #2580, #2624, #2674, #2690, #2702, #2730, #2743, #2761, #2767, #2768, #2783, #2784 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #2590 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #2586, #2722, #2738 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.5 | #2749 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #2649, #2709 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #2681 `Al <- (ID<=2, K<=0.9, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #2765 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2682 `Al <- (ID<=9, K<=0.2, Na<=0.3, Si<=0) [RHS<=0.5]` | #2685, #2691, #2697, #2708, #2724 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #2737 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=0.9, Si<=0.4) [RHS<=0.5]` | #2705, #2781 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #2720 `Al <- (ID<=5, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #2742, #2748, #2758 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.4 | #2789 `Al <- (ID<=2, K<=0.2, Si<=0) [RHS<=0.4]` | #2786, #2856, #2863, #2865 | condizione ridondante × 4 |
| RHS=Al, soglia 0.4 | #2793 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #2882, #2906 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #2794 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #2883, #2907, #2912 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #2899 `Al <- (ID<=2, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #2915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #2945 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #2972, #2980 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #2949 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #2974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.2 | #3026 `Al <- (ID<=1, K<=0.9, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #3042, #3055 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3292 `Si <- (ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.9]` | #3100 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3103 `Si <- (Ca<=1, ID<=9, K<=0, Na<=0.1) [RHS<=0.9]` | #3116, #3190, #3245 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3293 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #3106, #3107, #3125, #3257, #3294 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3108 `Si <- (Ca<=4, ID<=1, Mg<=0, Na<=0.6) [RHS<=0.9]` | #3119, #3261 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3109 `Si <- (Ca<=3, ID<=2, Mg<=0, Na<=0.5) [RHS<=0.9]` | #3117, #3259 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3110 `Si <- (Ca<=2, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.9]` | #3118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3111 `Si <- (Ca<=1, ID<=2, Mg<=0, Na<=0.6) [RHS<=0.9]` | #3113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3112 `Si <- (Ca<=3, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #3123, #3124, #3267, #3269, #3339 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3114 `Si <- (ID<=9, K<=0, Mg<=0, Na<=0.4) [RHS<=0.9]` | #3121, #3178, #3214 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3206 `Si <- (Al<=0.2, ID<=8, K<=0.3, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #3145, #3149 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #3172 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #3154, #3208, #3209 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3161 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0, Na<=0.7) [RHS<=0.9]` | #3193, #3194, #3303, #3304, #3310, #3311 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3170 `Si <- (Al<=0.8, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #3204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3179 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #3211, #3212, #3218 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #3184 `Si <- (Al<=0.3, Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.9]` | #3217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3237 `Si <- (K<=0.1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #3229 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3239 `Si <- (K<=0, Mg<=0, Na<=0.2, Type<=4) [RHS<=0.9]` | #3274, #3330 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3244 `Si <- (Al<=0.8, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #3248, #3278, #3291 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3249 `Si <- (Al<=0.2, K<=0.2, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #3254 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3263 `Si <- (Al<=0.2, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=0.9]` | #3264, #3340 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3313 `Si <- (Ca<=1, ID<=8, K<=0.2, Mg<=0.9, Na<=0.1) [RHS<=0.9]` | #3321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3533 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #3354, #3355, #3366, #3454, #3592 | condizione ridondante × 5 |
| RHS=Si, soglia 0.8 | #3362 `Si <- (ID<=5, K<=0.9, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.8]` | #3417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3363 `Si <- (Ca<=1, ID<=9, Mg<=0, Na<=0.1) [RHS<=0.8]` | #3370 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3369 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3375, #3501, #3597 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3371 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #3431, #3607 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3627 `Si <- (Al<=0.1, Ca<=1, ID<=6, Mg<=0.9, Na<=0.2) [RHS<=0.8]` | #3388 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3506 `Si <- (Al<=0.1, ID<=2, Mg<=0, Na<=0.9) [RHS<=0.8]` | #3390, #3397, #3398, #3401, #3484, #3486, #3488, #3552, #3558, #3570, #3584 | condizione ridondante × 11 |
| RHS=Si, soglia 0.8 | #3404 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #3391, #3396, #3453, #3485, #3491, #3591 | condizione ridondante × 6 |
| RHS=Si, soglia 0.8 | #3403 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #3392, #3483 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3393 `Si <- (Al<=0.7, Ba<=0, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #3394, #3400, #3530 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Si, soglia 0.8 | #3469 `Si <- (Al<=0.1, ID<=4, K<=0.4, Mg<=0.2, Na<=0.5) [RHS<=0.8]` | #3395, #3399, #3556 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3409 `Si <- (Ca<=1, Mg<=0, Na<=0, Type<=0) [RHS<=0.8]` | #3478 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3508 `Si <- (Al<=0.1, ID<=8, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #3429 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3430 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.5) [RHS<=0.8]` | #3465, #3555, #3559, #3596 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3489 `Si <- (Ba<=0, ID<=3, K<=0.2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #3456, #3563 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3462 `Si <- (Al<=0.1, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3550 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3499 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3468, #3553, #3618 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #3480 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #3548, #3549 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3492 `Si <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.6) [RHS<=0.8]` | #3495, #3551, #3554, #3560 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3496 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #3631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3531 `Si <- (ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3632 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3532 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #3634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3621 `Si <- (Al<=0.2, Ca<=1, ID<=6, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #3610, #3625 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #3671 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #3689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #3708 `Si <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.3) [RHS<=0.7]` | #3682, #3690 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #3719 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #3725, #3730 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #3755 `Si <- (Al<=0.1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=0.6]` | #3756, #3758 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.5 | #3782 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #3792, #3804, #3829 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #3793 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.2, Na<=0.3) [RHS<=0.5]` | #3816 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3969 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.9, Si<=0.9) [RHS<=0.9]` | #3930 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3931 `K <- (Ba<=0, ID<=9, Mg<=0.7, Si<=0.9) [RHS<=0.9]` | #4024, #4026 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.9 | #3947 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #3934, #3961, #3982, #4025, #4028 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #4020 `K <- (Al<=0.5, Ca<=1, Mg<=0.9, Na<=0.9) [RHS<=0.9]` | #3936, #3938 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #3937 `K <- (Al<=0.9, Ba<=2, Ca<=1, Na<=0.7, Type<=2) [RHS<=0.9]` | #3939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #4000 `K <- (Ca<=1, Na<=0.9, Si<=0.5, Type<=4) [RHS<=0.9]` | #3941, #3960, #4010, #4017 | sbilanciata × 4 |
| RHS=K, soglia 0.9 | #3983 `K <- (Ca<=1, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=0.9]` | #3942, #4023 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #3986 `K <- (Al<=0.7, Ba<=0, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=0.9]` | #3946, #3987 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #3998 `K <- (Ca<=1, Na<=0.9, Si<=0.9, Type<=2) [RHS<=0.9]` | #3950, #3958, #4029 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #3955 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.9, Type<=4) [RHS<=0.9]` | #3951, #3975, #3976, #3990, #3991 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3952 `K <- (Al<=0.8, Ba<=0, Mg<=0.9, Na<=0.9, Type<=1) [RHS<=0.9]` | #3994 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3953 `K <- (Al<=0.8, Ba<=0, Mg<=0.9, Na<=0.6, Type<=3) [RHS<=0.9]` | #3956, #3989, #3993 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3954 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.9, Type<=4) [RHS<=0.9]` | #3974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3957 `K <- (Ba<=0, Si<=0) [RHS<=0.9]` | #4006 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3959 `K <- (Al<=0.3, Ca<=1, Mg<=0.9, Si<=0.9) [RHS<=0.9]` | #4014 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3964 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Si<=0.9) [RHS<=0.9]` | #4009 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3966 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=0.9) [RHS<=0.9]` | #3967 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3973 `K <- (Ba<=0, Ca<=6, Mg<=0.1, Na<=0.8, Si<=0.7) [RHS<=0.9]` | #3997 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3977 `K <- (Al<=0.4, Ba<=0, Ca<=6, Mg<=0.8, Na<=0.6) [RHS<=0.9]` | #3992 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3995 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #3979 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3988 `K <- (Al<=0.5, Ca<=0, Mg<=0.7) [RHS<=0.9]` | #4015, #4016 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #3999 `K <- (Ca<=1, Na<=0.8, Si<=0.9, Type<=4) [RHS<=0.9]` | #4018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #4021 `K <- (Ca<=1, Si<=0.5, Type<=0) [RHS<=0.9]` | #4003 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #4004 `K <- (Al<=0.7, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.9]` | #4005 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #4008 `K <- (Al<=0.3, Ca<=1, Si<=0.6, Type<=5) [RHS<=0.9]` | #4013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #4011 `K <- (Al<=0.7, Ba<=2, Ca<=1, Si<=0.5) [RHS<=0.9]` | #4012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #4022 `K <- (Ba<=1, Ca<=3, Si<=0, Type<=3) [RHS<=0.9]` | #4027 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4031 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #4282 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4032 `K <- (Al<=0.8, ID<=3, Na<=0.2) [RHS<=0.8]` | #4094 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4033 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.3) [RHS<=0.8]` | #4036, #4049 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4034 `K <- (Al<=0.9, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #4050, #4124, #4125, #4184, #4227 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #4148 `K <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.9) [RHS<=0.8]` | #4037, #4057, #4063, #4114, #4120, #4160, #4161, #4162, #4189, #4191 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4166 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #4038, #4108, #4177, #4232, #4250 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4174 `K <- (Ba<=0, Ca<=6, Mg<=0.4, Na<=0.9, Si<=0.5) [RHS<=0.8]` | #4040 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4041 `K <- (Ba<=0, ID<=9, Mg<=0.9, Si<=0.9) [RHS<=0.8]` | #4086, #4088, #4218, #4220, #4245, #4246, #4270 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.8 | #4284 `K <- (Ca<=1, ID<=8, Na<=0.9) [RHS<=0.8]` | #4044, #4129, #4283 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4045 `K <- (Al<=0.9, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.8]` | #4084, #4134, #4135, #4207 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #4046 `K <- (Al<=0.9, Ba<=0, Si<=0) [RHS<=0.8]` | #4105, #4146, #4208, #4236, #4237, #4239 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4235 `K <- (Ca<=1, Na<=0.5, Si<=0.9, Type<=4) [RHS<=0.8]` | #4051, #4056, #4255 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4058 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #4079, #4083, #4085, #4122, #4172 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #4060 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #4242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4061 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #4192 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4062 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #4112, #4121, #4147, #4190 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4065 `K <- (Ca<=2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4097, #4130, #4275, #4276 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4066 `K <- (Ca<=1, Mg<=0.5, Na<=0.9, Si<=0.5) [RHS<=0.8]` | #4138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4198 `K <- (Ca<=1, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #4068, #4069 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4070 `K <- (Ba<=0, Ca<=2, ID<=8, Mg<=0.2) [RHS<=0.8]` | #4080, #4091, #4219 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4071 `K <- (Ba<=0, Ca<=2, ID<=7, Mg<=0.9) [RHS<=0.8]` | #4089, #4092, #4093, #4136, #4137, #4153, #4211, #4266 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4074 `K <- (Ba<=0, ID<=2, Si<=0.9) [RHS<=0.8]` | #4072, #4204 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4176 `K <- (Ba<=0, Ca<=5, Mg<=0.4, Na<=0.8, Si<=0.9) [RHS<=0.8]` | #4082, #4175 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4111 `K <- (Ca<=1, ID<=7, Si<=0.9) [RHS<=0.8]` | #4087, #4103, #4259 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4090 `K <- (Al<=0.4, Ba<=0, ID<=9, Mg<=0.9) [RHS<=0.8]` | #4151 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4206 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.9, Type<=4) [RHS<=0.8]` | #4095, #4157 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4102 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4100, #4141, #4142, #4244, #4281 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4101 `K <- (Al<=0.5, Mg<=0.9, Na<=0.1, Si<=0.5, Type<=4) [RHS<=0.8]` | #4156, #4202 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4165 `K <- (Al<=0.4, Ba<=0, Mg<=0.9, Si<=0.3) [RHS<=0.8]` | #4104, #4106 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4241 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #4107, #4116, #4186, #4199, #4200 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #4145 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.9) [RHS<=0.8]` | #4113, #4155, #4180, #4224 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #4115 `K <- (Al<=0.8, Ba<=0, Mg<=0.5, Na<=0.9, Type<=1) [RHS<=0.8]` | #4173, #4225, #4228 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4117 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.9, Type<=4) [RHS<=0.8]` | #4178, #4179, #4181 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4118 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.5, Type<=4) [RHS<=0.8]` | #4159, #4187 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #4119 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.5, Type<=4) [RHS<=0.8]` | #4154, #4158, #4188 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4126 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #4131, #4234 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4217 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #4144, #4257, #4269 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4164 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Si<=0.9) [RHS<=0.8]` | #4231 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4185 `K <- (Al<=0.6, Ba<=0, Ca<=6, Mg<=0.3, Na<=0.6) [RHS<=0.8]` | #4182, #4226 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4194 `K <- (Ca<=1, Mg<=0.9, Na<=0.5) [RHS<=0.8]` | #4254, #4273 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4205 `K <- (Al<=0.8, Ba<=0, ID<=4, Si<=0.9) [RHS<=0.8]` | #4279 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4209 `K <- (Al<=0.5, Ca<=0, Mg<=0.5) [RHS<=0.8]` | #4252, #4253 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4210 `K <- (Al<=0.4, Ca<=1, ID<=9, Type<=0) [RHS<=0.8]` | #4268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4221 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #4223 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4238 `K <- (Al<=0.2, Ca<=1, Si<=0.9, Type<=4) [RHS<=0.8]` | #4249 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4251 `K <- (Ca<=1, Mg<=0.5, Na<=0.9, Si<=0.9, Type<=2) [RHS<=0.8]` | #4274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4263 `K <- (Al<=0.9, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #4256 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4265 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=9) [RHS<=0.8]` | #4271, #4272 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4295 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=0.9) [RHS<=0.7]` | #4285, #4286, #4333, #4354, #4385, #4449, #4462, #4488, #4688 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4287 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=9, Si<=0.9) [RHS<=0.7]` | #4685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4289 `K <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.9) [RHS<=0.7]` | #4435 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4426 `K <- (Ca<=2, ID<=9, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #4290, #4291, #4411, #4412, #4413, #4500, #4503, #4513, #4520, #4521, #4543, #4653, #4727 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4427 `K <- (Ca<=2, ID<=9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #4292, #4414, #4501, #4515, #4516, #4519, #4522, #4553, #4654 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #4293 `K <- (Al<=0.5, ID<=9, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #4416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4460 `K <- (Al<=0.1, Na<=0.4, Si<=0.2, Type<=1) [RHS<=0.7]` | #4294, #4535, #4536, #4594 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4296 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #4297, #4318, #4381, #4430, #4507, #4578, #4658, #4659, #4711, #4712 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4674 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=0.3) [RHS<=0.7]` | #4299, #4438, #4439, #4660 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4434 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.9, Si<=0.5) [RHS<=0.7]` | #4300, #4455, #4563, #4568, #4581, #4630 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4524 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4) [RHS<=0.7]` | #4301, #4366, #4529, #4557, #4567, #4570, #4571, #4575, #4663 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4307 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #4302, #4372, #4453, #4621 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4363 `K <- (Ba<=0, ID<=1, Si<=0.9) [RHS<=0.7]` | #4303, #4304, #4306, #4336, #4452, #4590, #4604, #4622, #4623, #4629 | condizione ridondante × 10 |
| RHS=K, soglia 0.7 | #4305 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #4334, #4374, #4376, #4454, #4627 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4308 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Type<=1) [RHS<=0.7]` | #4391, #4572 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4314 `K <- (Ca<=1, ID<=4, Mg<=0.7, Na<=0.9) [RHS<=0.7]` | #4586 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4409 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #4316, #4549 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4380 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #4317, #4319, #4442, #4602 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4324 `K <- (Al<=0.6, Ba<=0, Si<=0) [RHS<=0.7]` | #4320, #4330, #4343, #4362, #4401, #4461, #4481, #4527, #4608, #4632, #4634, #4642, #4644, #4649, #4667, #4668, #4680, #4694, #4695, #4718, #4722, #4733, #4734, #4735 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.7 | #4325 `K <- (Al<=0.4, Ba<=0, Si<=0.1) [RHS<=0.7]` | #4321, #4331, #4370, #4421, #4484, #4485, #4525, #4526, #4528, #4558, #4559, #4587, #4592, #4595, #4596, #4606, #4631, #4656, #4669, #4670, #4671, #4675, #4714 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4337 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.9) [RHS<=0.7]` | #4326, #4355, #4473, #4502, #4612 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4328 `K <- (Al<=0.2, Ba<=0, Ca<=1, Na<=0.9, Type<=0) [RHS<=0.7]` | #4332 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4338 `K <- (Al<=0.1, Ca<=1, Fe<=0, Si<=0.9, Type<=4) [RHS<=0.7]` | #4684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4339 `K <- (Al<=0.2, Ca<=1, Fe<=0, Si<=0.7, Type<=4) [RHS<=0.7]` | #4340 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4638 `K <- (Al<=0.3, Ca<=1, Si<=0.3, Type<=4) [RHS<=0.7]` | #4341, #4496 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4344 `K <- (Ca<=1, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=0.7]` | #4349, #4646, #4692 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4346 `K <- (Ca<=1, Mg<=0.5, Na<=0.9, Si<=0.4) [RHS<=0.7]` | #4499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4347 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #4664, #4716 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4721 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #4350, #4647, #4693 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4351 `K <- (Al<=0.9, Ca<=1, Mg<=0.2, Si<=0.5, Type<=1) [RHS<=0.7]` | #4352 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4356 `K <- (Ba<=0, Ca<=3, ID<=2, Mg<=0.7) [RHS<=0.7]` | #4387, #4505, #4533, #4539, #4724 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4358 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #4582 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4523 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #4365, #4565, #4574, #4576 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4463 `K <- (Al<=0.9, Ba<=0, ID<=1) [RHS<=0.7]` | #4382, #4386, #4550, #4601, #4624, #4633 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4383 `K <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.5) [RHS<=0.7]` | #4384, #4443, #4626 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4388 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.8) [RHS<=0.7]` | #4538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4691 `K <- (Al<=0.4, Ba<=0, Ca<=2, Fe<=0, Si<=0.3) [RHS<=0.7]` | #4390, #4489, #4607 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4394 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #4397 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4395 `K <- (Al<=0.2, Ca<=1, Na<=0.9, Si<=0.6) [RHS<=0.7]` | #4636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4404 `K <- (Al<=0.4, Ca<=1, Na<=0.8, Si<=0.3) [RHS<=0.7]` | #4433, #4474, #4495, #4497, #4639 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4405 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #4418 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4406 `K <- (Al<=0.1, Ca<=5, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #4437, #4717 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4410 `K <- (Ba<=0, Fe<=0, ID<=2, Si<=0.9) [RHS<=0.7]` | #4560, #4679 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4540 `K <- (Al<=0.2, Ca<=1, ID<=7, Si<=0.9) [RHS<=0.7]` | #4415, #4615, #4707 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4458 `K <- (Al<=0.8, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.7]` | #4417, #4419 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4420 `K <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #4464, #4466, #4476, #4477, #4478, #4480, #4661, #4662 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.7 | #4425 `K <- (Ca<=1, ID<=9, Na<=0.9, Si<=0.4) [RHS<=0.7]` | #4429, #4469, #4657 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4699 `K <- (Al<=0.2, Ca<=1, Mg<=0.9, Na<=0.9) [RHS<=0.7]` | #4432, #4479, #4494 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4561 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #4440, #4562, #4564, #4566, #4569, #4600 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #4472 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #4441, #4686 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4446 `K <- (Ca<=1, ID<=1, Si<=0.9) [RHS<=0.7]` | #4619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4448 `K <- (Ba<=0, Ca<=1, Fe<=0, ID<=4) [RHS<=0.7]` | #4487, #4534 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4450 `K <- (Ba<=0, Ca<=3, Fe<=0, ID<=2) [RHS<=0.7]` | #4706 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4456 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.5, Type<=0) [RHS<=0.7]` | #4510, #4511, #4577, #4616, #4651 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.7 | #4457 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=0.7]` | #4508, #4512, #4650 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #4459 `K <- (Al<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #4483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4548 `K <- (Ca<=1, Mg<=0.9, Si<=0.1) [RHS<=0.7]` | #4465, #4475, #4648, #4665, #4666 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #4491 `K <- (Ca<=1, Fe<=0, ID<=3, Mg<=0.9, Na<=0.9) [RHS<=0.7]` | #4493 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4506 `K <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.8, Si<=0.8) [RHS<=0.7]` | #4652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4589 `K <- (Al<=0.2, Ca<=1, Mg<=0.9, Type<=0) [RHS<=0.7]` | #4637 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4591 `K <- (Al<=0.6, Ba<=0, Na<=0.7, Si<=0.2, Type<=3) [RHS<=0.7]` | #4593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4603 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=0.7]` | #4625 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4678 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=0.5) [RHS<=0.7]` | #4617 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4641 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #4643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4682 `K <- (Ca<=1, ID<=6, Si<=0.9, Type<=0) [RHS<=0.7]` | #4698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4687 `K <- (Al<=0.6, Ba<=2, Ca<=1, Fe<=0, Si<=0.3) [RHS<=0.7]` | #4689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4737 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #5287, #5497 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4738 `K <- (Al<=0.2, ID<=3, Na<=0.4) [RHS<=0.6]` | #5131, #5132, #5301, #5486, #5489 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4740 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #4815, #5309 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4741 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #4839, #4942, #5490 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4772 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Na<=0.3) [RHS<=0.6]` | #4742, #4820, #4822, #4824, #4901, #5004, #5006, #5020, #5068, #5069, #5141, #5195, #5254, #5263, #5269, #5354 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.6 | #5157 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #4743, #4883, #4906, #5007, #5010, #5159, #5183, #5184, #5185, #5186, #5187, #5189, #5190, #5191, #5193, #5349 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4880 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #4744, #4746, #4775, #4776, #4777, #4779, #4811, #4869, #4870, #4871, #4913, #4916, #4920, #5034, #5035, #5104, #5140, #5266, #5268, #5340, #5369, #5417 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4914 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | #4745, #4747, #4748, #4749, #4752, #4753, #4807, #4885, #4897, #4917, #4919, #4922, #5018, #5086, #5089, #5090, #5092, #5168, #5220, #5221, #5222, #5223, #5224, #5227, #5228, #5229, #5230, #5238, #5271, #5291, #5292, #5293, #5294, #5295, #5307, #5337, #5403 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #4750 `K <- (Al<=0.7, Ba<=0, ID<=6, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #4751, #4825, #5012 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #5014 `K <- (Ca<=1, ID<=5, Si<=0.1) [RHS<=0.6]` | #4754, #4756, #4764, #4974, #4999, #5101, #5102, #5105, #5118, #5218, #5338 | condizione ridondante × 11 |
| RHS=K, soglia 0.6 | #4998 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #4755, #4757, #4760, #4762, #4763, #4768, #4841, #4905, #4969, #4971, #4972, #5071, #5098, #5119, #5120, #5129, #5137, #5215, #5216, #5296, #5476 | condizione ridondante × 17; sbilanciata × 4 |
| RHS=K, soglia 0.6 | #4758 `K <- (Al<=0.5, ID<=7, Mg<=0.9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4759, #4761, #4765, #4842, #4930, #4968, #4975, #5093, #5094, #5214 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4994 `K <- (Ca<=2, ID<=6, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #4766, #4803, #4804, #5055, #5100, #5125, #5134, #5492 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4837 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #4767, #4769, #4909, #4936, #4970, #5116, #5126, #5130 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4774 `K <- (Al<=0.9, Ba<=0, Mg<=0.2, Na<=0.3) [RHS<=0.6]` | #5148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4882 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #4781, #5000, #5016, #5276, #5390 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4782 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #4809, #4810, #4823, #4845, #4852, #4868, #4891, #4894, #4899, #4900, #4902, #4904, #4949, #4960, #4962, #5005, #5033, #5065, #5070, #5072, #5143, #5151, #5155, #5156, #5158, #5160, #5196, #5245, #5246, #5256, #5257, #5258, #5277, #5310, #5311, #5312, #5313, #5314, #5318, #5319, #5320, #5321, #5323, #5324, #5334, #5368, #5377, #5378, #5379, #5380, #5381, #5401, #5422, #5424, #5449, #5450, #5456, #5467, #5468, #5469, #5471, #5474, #5475 | condizione ridondante × 53; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=K, soglia 0.6 | #4785 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #4859, #4952, #4961, #4990, #4996, #5025, #5075, #5077, #5133, #5188, #5239, #5325, #5451, #5453, #5470, #5485 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #4787 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #4789, #5454 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4788 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #4955, #5059, #5264, #5472 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4790 `K <- (Al<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #5330, #5455 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5057 `K <- (Al<=0.1, Ba<=0, Mg<=0.2) [RHS<=0.6]` | #4792, #4939 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4793 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #4964 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4794 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #5011 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4799 `K <- (Ca<=1, ID<=4, Mg<=0.9, Na<=0.8) [RHS<=0.6]` | #4800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4801 `K <- (Ca<=1, ID<=3, Mg<=0.9, Na<=0.8) [RHS<=0.6]` | #4989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4908 `K <- (Al<=0.5, ID<=3, Mg<=0.9, Na<=0.4) [RHS<=0.6]` | #4806, #4912, #4995, #5095, #5096, #5107, #5123, #5127 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4947 `K <- (Al<=0.1, Ca<=1, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #4819, #4978, #5433, #5460 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4830 `K <- (Al<=0.8, Ba<=0, ID<=3, Na<=0.8) [RHS<=0.6]` | #4924 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4851 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #5358, #5443 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5082 `K <- (Al<=0.9, Ca<=1, Mg<=0, Si<=0.4) [RHS<=0.6]` | #4854, #4864, #4865, #5360 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5241 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #4855, #5149, #5457 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4856 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5041, #5060, #5176, #5327, #5359, #5362, #5363, #5435, #5440 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4857 `K <- (Ca<=2, Mg<=0.9, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4954, #4983, #5062, #5326, #5444, #5459 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4858 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #4893, #5039, #5040, #5061, #5152, #5175, #5365, #5367, #5434 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5080 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #4861, #5431 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4862 `K <- (Al<=0.9, Ca<=1, Mg<=0.1, Si<=0.9, Type<=0) [RHS<=0.6]` | #4863, #4866 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5150 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #4889 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4958 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #4892, #4895, #5031, #5038, #5042, #5043, #5044, #5179, #5181, #5182, #5192, #5344, #5345, #5346, #5347, #5352, #5439, #5441, #5442, #5445, #5446, #5465 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #4911 `K <- (Al<=0.8, ID<=3, Mg<=0.9, Na<=0.2) [RHS<=0.6]` | #5136, #5484, #5491 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #4918 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #5001, #5088, #5267, #5336, #5342, #5370 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #4921 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.4) [RHS<=0.6]` | #5372 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5499 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #4933, #4934, #4935, #5270 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #5463 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #4951, #4982, #5058, #5261, #5393, #5436, #5464 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4953 `K <- (Al<=0.2, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #5009, #5262, #5458 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4957 `K <- (Al<=0.6, Ca<=3, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #5178, #5473 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4959 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #5028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4984 `K <- (Ca<=1, ID<=5, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #4965 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4987 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #4966, #5212, #5427 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4967 `K <- (Al<=0.7, Ca<=1, ID<=6, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #5211, #5213 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5122 `K <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #4973, #5121 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5023 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #4976, #4977, #4980 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4979 `K <- (Al<=0.7, Mg<=0.2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #4981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5356 `K <- (Ca<=1, ID<=5, Si<=0.3, Type<=0) [RHS<=0.6]` | #4985, #5385 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4988 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4991, #4993 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4997 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #5128, #5487 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5278 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #5008, #5255, #5331, #5353 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5015 `K <- (Ca<=1, ID<=1, Si<=0.3) [RHS<=0.6]` | #5488 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5019 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=0.6]` | #5304, #5305, #5306 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5021 `K <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.9, Type<=4) [RHS<=0.6]` | #5236 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5022 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Na<=0.9, Type<=4) [RHS<=0.6]` | #5173, #5237 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5026 `K <- (Al<=0.2, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.6]` | #5124 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5027 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #5074 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5328 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #5036, #5066, #5153, #5180, #5343, #5361, #5364, #5437 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5063 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #5037, #5045, #5046, #5064, #5067, #5177, #5348, #5438 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5048 `K <- (Al<=0.9, Ca<=1, ID<=8, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #5049, #5051, #5217, #5430 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #5387 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #5052, #5053, #5054, #5386 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5087 `K <- (Ba<=0, ID<=5, Mg<=0.4, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #5226, #5341 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5097 `K <- (Ba<=0, ID<=4, Mg<=0.4, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #5283 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5495 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #5111 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5142 `K <- (Ba<=0, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #5171, #5197, #5273 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5163 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #5253 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5219 `K <- (Al<=0.9, Ba<=0, ID<=5, Mg<=0.9, Na<=0.8) [RHS<=0.6]` | #5335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5281 `K <- (Al<=0.2, Ca<=1, Mg<=0.2) [RHS<=0.6]` | #5251 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5478 `K <- (Ba<=0, ID<=4, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #5282 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5300 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #5408 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5322 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #5366 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5411 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #5371, #5384 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5416 `K <- (Al<=0.7, Ca<=1, ID<=3, Mg<=0.3) [RHS<=0.6]` | #5375 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5404 `K <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5) [RHS<=0.6]` | #5410, #5412 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5420 `K <- (Ba<=1, Mg<=0.5, Si<=0, Type<=3) [RHS<=0.6]` | #5421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5426 `K <- (Al<=0.9, Ca<=1, ID<=5, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #5428, #5429 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5462 `K <- (Al<=0.8, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #5466 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5500 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #5546, #5747 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5501 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #5723 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5502 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #5509, #5559, #5591, #5592, #5608, #5670, #5724, #5742 | condizione ridondante × 8 |
| RHS=K, soglia 0.5 | #5503 `K <- (Al<=0.1, ID<=1, Na<=0.4) [RHS<=0.5]` | #5504, #5510, #5582, #5603, #5624, #5689, #5741 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5642 `K <- (Ca<=2, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #5511, #5513, #5629, #5704, #5715, #5737, #5738 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5550 `K <- (Ca<=1, Mg<=0, Na<=0) [RHS<=0.5]` | #5512, #5528, #5620, #5639, #5643, #5712, #5739 | condizione ridondante × 7 |
| RHS=K, soglia 0.5 | #5634 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #5514, #5621, #5626, #5630, #5685, #5692, #5693, #5705, #5716, #5733, #5740 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5515 `K <- (Al<=0.8, ID<=9, Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #5631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5696 `K <- (Al<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #5516, #5571, #5674 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #5525 `K <- (Ca<=2, ID<=3, Mg<=0.9, Na<=0.1) [RHS<=0.5]` | #5547, #5590, #5597, #5633, #5706, #5732 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5529 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #5543, #5544, #5640 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5552 `K <- (Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.5]` | #5566, #5661 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5567 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #5697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5569 `K <- (Ca<=2, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #5700, #5718 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #5660 `K <- (Al<=0.1, Ba<=0, ID<=1) [RHS<=0.5]` | #5575, #5589 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #5606 `K <- (Al<=0.1, Ca<=1, ID<=1) [RHS<=0.5]` | #5628, #5734 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #5754 `K <- (Al<=0.1, ID<=1, Na<=0.3) [RHS<=0.4]` | #5763, #5764, #5765, #5767, #5804, #5827, #5841, #5858, #5872, #5894 | condizione ridondante × 10 |
| RHS=K, soglia 0.4 | #5757 `K <- (Al<=0.8, ID<=2, Na<=0) [RHS<=0.4]` | #5777, #5807, #5819, #5832, #5884, #5885, #5887, #5899, #5925 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #5759 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.4]` | #5846, #5847, #5874 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #5914 `K <- (Al<=0.1, Ba<=0, ID<=1, Si<=0.7, Type<=0) [RHS<=0.4]` | #5805 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #5821 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0.4]` | #5831, #5852, #5876, #5915, #5917, #5918, #5921 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #5930 `K <- (Al<=0.6, ID<=1, Na<=0.1) [RHS<=0.3]` | #5946, #5960, #5983 | condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #5933 `K <- (Al<=0.8, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #5967, #6048 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #5945 `K <- (Ca<=1, ID<=9, Mg<=0, Na<=0.1) [RHS<=0.3]` | #5936 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #6012 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #5937, #5938, #5939, #5954, #5955, #5956, #5989, #6035, #6036, #6037, #6043, #6047, #6053, #6054, #6055 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #6064 `K <- (Al<=0.8, ID<=1, Na<=0) [RHS<=0.2]` | #6065, #6077, #6080, #6081, #6091, #6093, #6094, #6111, #6117, #6120, #6122, #6128, #6130, #6145, #6155, #6160, #6168, #6181, #6184, #6193, #6198, #6201, #6209, #6239, #6246, #6247, #6259, #6272, #6287 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #6069 `K <- (Al<=0.8, ID<=8, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=0.2]` | #6071, #6112, #6236, #6252 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.2 | #6191 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #6072, #6073, #6108, #6113, #6237, #6238, #6245, #6256, #6268 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #6076 `K <- (Al<=0.8, ID<=6, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.2]` | #6078, #6110, #6125, #6132, #6135 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #6090 `K <- (Ca<=1, ID<=8, Mg<=0, Na<=0.1) [RHS<=0.2]` | #6129 | condizione ridondante × 1 |
| RHS=K, soglia 0.2 | #6092 `K <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.2]` | #6121, #6159 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.1 | #6310 `K <- (Ca<=1, ID<=4, Mg<=0, Na<=0) [RHS<=0.1]` | #6292, #6311, #6312, #6327, #6339, #6343, #6344, #6378, #6383, #6393, #6399, #6401 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 3 |
| RHS=K, soglia 0.1 | #6309 `K <- (Ca<=2, ID<=1, Mg<=0, Na<=0.1) [RHS<=0.1]` | #6342, #6398 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.1 | #6400 `K <- (Al<=0.2, ID<=2, Mg<=0, Na<=0.1) [RHS<=0.1]` | #6402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0 | #6406 `K <- (Al<=0.8, ID<=1, Mg<=0, Na<=0.1, Si<=0.4) [RHS<=0]` | #6435, #6439 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0 | #6453 `K <- (Al<=0.2, ID<=1, Mg<=0, Na<=0.1) [RHS<=0]` | #6415 | condizione ridondante × 1 |
| RHS=K, soglia 0 | #6428 `K <- (Ca<=2, ID<=1, Mg<=0, Na<=0) [RHS<=0]` | #6451, #6452 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 9 | #6459 `Ca <- (Type<=2) [RHS<=9]` | #6463, #6467, #6468, #6469 | condizione ridondante × 4 |
| RHS=Ca, soglia 9 | #6461 `Ca <- (Ba<=0, Si<=0.9) [RHS<=9]` | #6464 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #6472 `Ca <- (Al<=0.6, K<=0) [RHS<=8]` | #6475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #6474 `Ca <- (K<=0.9, Na<=0.9) [RHS<=8]` | #6479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #6476 `Ca <- (Si<=0.9, Type<=2) [RHS<=8]` | #6477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #6478 `Ca <- (Al<=0.9, Si<=0.9) [RHS<=8]` | #6480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #6482 `Ca <- (Al<=0.6, Mg<=0.9) [RHS<=8]` | #6483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6507 `Ca <- (ID<=8, Na<=0.7) [RHS<=7]` | #6484, #6487 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #6519 `Ca <- (ID<=9, K<=0.3) [RHS<=7]` | #6485, #6486 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #6530 `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.9) [RHS<=7]` | #6488, #6490, #6516, #6540 | sbilanciata × 4 |
| RHS=Ca, soglia 7 | #6494 `Ca <- (Ba<=0, Na<=0) [RHS<=7]` | #6522, #6533 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 7 | #6495 `Ca <- (Al<=0.9, Ba<=1, Si<=0.5) [RHS<=7]` | #6499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6496 `Ca <- (Al<=0.9, Ba<=0, Si<=0.9) [RHS<=7]` | #6497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6518 `Ca <- (K<=0.9, Si<=0.9, Type<=4) [RHS<=7]` | #6498, #6517 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #6500 `Ca <- (ID<=5) [RHS<=7]` | #6506 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6503 `Ca <- (Al<=0.4, K<=0.3, Na<=0.9) [RHS<=7]` | #6504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6508 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #6531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6512 `Ca <- (Al<=0.4, Na<=0.4, Type<=0) [RHS<=7]` | #6514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6521 `Ca <- (Na<=0.5, Si<=0.9) [RHS<=7]` | #6528, #6541 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #6529 `Ca <- (Al<=0.8, Si<=0.2) [RHS<=7]` | #6538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6544 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.9) [RHS<=6]` | #6571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6545 `Ca <- (Al<=0.8, Na<=0.9, Si<=0.5) [RHS<=6]` | #6601, #6631 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #6546 `Ca <- (Al<=0.9, K<=0, Si<=0.9) [RHS<=6]` | #6575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6620 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #6547 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6549 `Ca <- (Al<=0.2, K<=0.5, Si<=0.9) [RHS<=6]` | #6565, #6572, #6609, #6623 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6550 `Ca <- (Al<=0.7, K<=0.1, Si<=0.9) [RHS<=6]` | #6604 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6552 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #6551, #6556 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6553 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #6554 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6559 `Ca <- (ID<=9, K<=0.4, Si<=0.9) [RHS<=6]` | #6630 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6613 `Ca <- (K<=0.9, Na<=0.9, Si<=0.8) [RHS<=6]` | #6560, #6614 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #6605 `Ca <- (Al<=0.5, K<=0.9, Na<=0) [RHS<=6]` | #6561, #6569 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6566 `Ca <- (ID<=4, Na<=0.9) [RHS<=6]` | #6574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6586 `Ca <- (Ba<=1, Na<=0.9, Si<=0.2) [RHS<=6]` | #6567, #6634 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6573 `Ca <- (ID<=3, K<=0.5) [RHS<=6]` | #6621 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6576 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.9) [RHS<=6]` | #6598 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6578 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #6584, #6635 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6585 `Ca <- (Ba<=0, Na<=0.6, Si<=0.9) [RHS<=6]` | #6594, #6595, #6596, #6618 | condizione ridondante × 4 |
| RHS=Ca, soglia 6 | #6591 `Ca <- (Mg<=0.9, Type<=2) [RHS<=6]` | #6590, #6592 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6632 `Ca <- (Na<=0.9, Si<=0.8, Type<=1) [RHS<=6]` | #6599, #6600 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6607 `Ca <- (Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=6]` | #6615, #6633 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6608 `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.9, Type<=4) [RHS<=6]` | #6617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6628 `Ca <- (Al<=0.4, K<=0.4, Si<=0.9, Type<=4) [RHS<=6]` | #6610, #6611, #6624 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #6612 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=0.9) [RHS<=6]` | #6627 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6636 `Ca <- (Al<=0, Ba<=2, Type<=0) [RHS<=5]` | #6695, #6699, #6804 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #6689 `Ca <- (ID<=4, Na<=0.3) [RHS<=5]` | #6637, #6737 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6800 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #6638 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6639 `Ca <- (Al<=0.9, ID<=1, Na<=0.7) [RHS<=5]` | #6740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6799 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #6640, #6808 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6641 `Ca <- (Al<=0.5, ID<=9, Na<=0.2) [RHS<=5]` | #6823 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6709 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #6644, #6650, #6673, #6717, #6763 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #6708 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #6646 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6657 `Ca <- (Mg<=0.9, Na<=0) [RHS<=5]` | #6647 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6648 `Ca <- (Al<=0.8, Na<=0.8, Si<=0) [RHS<=5]` | #6661, #6662, #6722 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6734 `Ca <- (Al<=0, Mg<=0.9) [RHS<=5]` | #6649 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6743 `Ca <- (Mg<=0.9, Na<=0.3, Type<=2) [RHS<=5]` | #6652, #6667, #6744, #6745 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6748 `Ca <- (Al<=0.9, Mg<=0.9, Type<=1) [RHS<=5]` | #6653, #6654, #6826, #6827, #6828 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #6735 `Ca <- (Al<=0.2, K<=0.5, Mg<=0.9) [RHS<=5]` | #6655, #6716, #6829 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6658 `Ca <- (Al<=0.2, K<=0.9, Si<=0) [RHS<=5]` | #6659, #6672, #6687, #6701 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 5 | #6663 `Ca <- (Al<=0.3, K<=0, Si<=0.9) [RHS<=5]` | #6736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6664 `Ca <- (Mg<=0.9, Si<=0.9, Type<=1) [RHS<=5]` | #6671, #6750 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6731 `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.5) [RHS<=5]` | #6665, #6781 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6777 `Ca <- (Mg<=0.9, Na<=0.9, Si<=0.2) [RHS<=5]` | #6666, #6674, #6684, #6786 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6723 `Ca <- (Al<=0.9, ID<=9, Si<=0.2) [RHS<=5]` | #6668, #6821 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6669 `Ca <- (ID<=9, K<=0.4, Si<=0.3) [RHS<=5]` | #6724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6670 `Ca <- (ID<=9, K<=0.3, Si<=0.9) [RHS<=5]` | #6715, #6747 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6675 `Ca <- (Al<=0.5, K<=0.9, Na<=0.4, Si<=0.7) [RHS<=5]` | #6752, #6762 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6677 `Ca <- (Al<=0.6, K<=0.4, Na<=0.9, Si<=0.7) [RHS<=5]` | #6681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6678 `Ca <- (Al<=0.4, K<=0.9, Na<=0.5, Si<=0.9) [RHS<=5]` | #6751, #6761 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6679 `Ca <- (Al<=0.3, K<=0.9, Na<=0.9, Si<=0.9) [RHS<=5]` | #6755, #6765 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6680 `Ca <- (Al<=0.4, K<=0.9, Na<=0.9, Si<=0.7) [RHS<=5]` | #6756, #6766 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6682 `Ca <- (Al<=0.5, K<=0.9, Na<=0.9, Si<=0.3) [RHS<=5]` | #6757, #6767 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6792 `Ca <- (K<=0.4, Na<=0.7, Si<=0.6) [RHS<=5]` | #6683, #6685, #6788 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6818 `Ca <- (Al<=0.3, Na<=0) [RHS<=5]` | #6686, #6694, #6769 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6733 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #6693 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6697 `Ca <- (Al<=0, K<=0.1) [RHS<=5]` | #6770 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6702 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #6812 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6703 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #6797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6706 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.5) [RHS<=5]` | #6759 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6707 `Ca <- (K<=0.7, Mg<=0.9, Na<=0.9) [RHS<=5]` | #6760, #6801 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6718 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #6754, #6758 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6787 `Ca <- (K<=0.9, Na<=0.1, Si<=0.7) [RHS<=5]` | #6719, #6832 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6720 `Ca <- (Ba<=0, Na<=0.8, Si<=0.1) [RHS<=5]` | #6753 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6793 `Ca <- (K<=0.9, Na<=0.4, Si<=0.4) [RHS<=5]` | #6721, #6833 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6727 `Ca <- (Al<=0.3, ID<=9, Si<=0.6) [RHS<=5]` | #6725, #6726 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6732 `Ca <- (ID<=9, K<=0.9, Mg<=0.9) [RHS<=5]` | #6782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6822 `Ca <- (ID<=9, Na<=0.4, Si<=0.8) [RHS<=5]` | #6746, #6819, #6820 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6749 `Ca <- (Al<=0.1, Mg<=0.9, Type<=4) [RHS<=5]` | #6795 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6831 `Ca <- (Na<=0.6, Si<=0.2, Type<=1) [RHS<=5]` | #6764, #6768 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6778 `Ca <- (Mg<=0.9, Na<=0.6, Si<=0.6) [RHS<=5]` | #6784, #6825 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6783 `Ca <- (Mg<=0.9, Na<=0.9, Si<=0.9, Type<=2) [RHS<=5]` | #6785, #6802 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6789 `Ca <- (K<=0.9, Na<=0.8, Si<=0.1) [RHS<=5]` | #6830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6806 `Ca <- (Al<=0.6, ID<=4, K<=0.4) [RHS<=5]` | #6807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6811 `Ca <- (Al<=0.7, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #6813, #6814, #6815 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6845 `Ca <- (Al<=0.7, Mg<=0.9, Na<=0) [RHS<=4]` | #6835, #6856, #6872, #6966 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6888 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #6837, #6902, #6971, #7014 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #6838 `Ca <- (Al<=0.7, Na<=0, Si<=0.5) [RHS<=4]` | #6904, #6957, #7016 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6839 `Ca <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=4]` | #6943 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6968 `Ca <- (K<=0.9, Na<=0.1, Si<=0.2) [RHS<=4]` | #6840, #6905, #7017 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6842 `Ca <- (Al<=0, Na<=0.9, Si<=0.4) [RHS<=4]` | #6922, #6945, #6964 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #6843 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.3) [RHS<=4]` | #6853, #7002 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6938 `Ca <- (K<=0.8, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=4]` | #6846, #6848, #6860, #6885, #6886, #6939, #6961, #6963, #6985, #7009 | condizione ridondante × 5; sbilanciata × 5 |
| RHS=Ca, soglia 4 | #6851 `Ca <- (Mg<=0.9, Si<=0.5, Type<=1) [RHS<=4]` | #6847, #6940, #6976 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #6906 `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.1) [RHS<=4]` | #6852, #6861, #6959, #6965 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6893 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.2) [RHS<=4]` | #6854, #6934, #6956 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6987 `Ca <- (Al<=0.7, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=4]` | #6857, #6899, #6919, #6933 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6858 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.9, Si<=0.7) [RHS<=4]` | #6962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6973 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #6864 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6920 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #6867 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6868 `Ca <- (K<=0.4, Na<=0.7, Si<=0.5, Type<=0) [RHS<=4]` | #6910, #6911, #6914 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #6869 `Ca <- (K<=0.3, Na<=0.9, Si<=0.9, Type<=0) [RHS<=4]` | #6913 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6969 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #6870 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6873 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3, Type<=0) [RHS<=4]` | #6909, #6912 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6874 `Ca <- (Al<=0.1, ID<=9, K<=0.9, Na<=0.3) [RHS<=4]` | #6881, #6929 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6949 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.4, Type<=1) [RHS<=4]` | #6875, #6907 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6876 `Ca <- (Al<=0, Ba<=0, Na<=0.9, Si<=0.5, Type<=3) [RHS<=4]` | #7011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6903 `Ca <- (Ba<=0, Na<=0.6, Si<=0.1) [RHS<=4]` | #6878, #6941 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6879 `Ca <- (Al<=0, Ba<=0, Na<=0.1, Type<=2) [RHS<=4]` | #6944 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6880 `Ca <- (K<=0.3, Si<=0, Type<=0) [RHS<=4]` | #6884, #6960, #6994 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7004 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=4]` | #6895, #6898, #7003 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6953 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.6, Type<=4) [RHS<=4]` | #6896 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7005 `Ca <- (Ba<=2, Mg<=0.4, Na<=0.4, Si<=0.7) [RHS<=4]` | #6897, #7008 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6915 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.9, Type<=2) [RHS<=4]` | #6952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6917 `Ca <- (ID<=9, Mg<=0.9, Si<=0.9) [RHS<=4]` | #6918 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6921 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #6923, #7012 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #6925 `Ca <- (ID<=9, K<=0.1, Na<=0.9) [RHS<=4]` | #6937 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6981 `Ca <- (Al<=0.1, ID<=7, K<=0.9, Si<=0.9) [RHS<=4]` | #6930, #6996 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #6931 `Ca <- (Mg<=0.9, Na<=0.1, Type<=4) [RHS<=4]` | #7007 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6936 `Ca <- (Ba<=2, Mg<=0.4, Na<=0) [RHS<=4]` | #6967 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6942 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #7010 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7020 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #6948, #6951 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6954 `Ca <- (Al<=0.5, Mg<=0.2, Na<=0.9, Type<=4) [RHS<=4]` | #6990 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6955 `Ca <- (Al<=0.4, Mg<=0.9, Na<=0.9, Type<=4) [RHS<=4]` | #6991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #7018 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #6974 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6977 `Ca <- (Mg<=0.9, Na<=0.6, Si<=0.5, Type<=4) [RHS<=4]` | #7006 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6978 `Ca <- (Mg<=0.9, Na<=0.9, Si<=0.2, Type<=4) [RHS<=4]` | #6986, #7000, #7001 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7021 `Ca <- (Al<=0, ID<=9, Na<=0.9) [RHS<=3]` | #7061, #7130, #7140, #7192, #7263, #7445, #7460 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7022 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.3) [RHS<=3]` | #7075, #7279, #7285, #7316 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #7024 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.3) [RHS<=3]` | #7027 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7025 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.3, Na<=0.2) [RHS<=3]` | #7388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7441 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.9, Na<=0.2) [RHS<=3]` | #7026, #7029, #7315 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7277 `Ca <- (Ba<=2, Mg<=0.2, Na<=0) [RHS<=3]` | #7028, #7213 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7030 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.3) [RHS<=3]` | #7465 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7031 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.2, Na<=0.2) [RHS<=3]` | #7064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7032 `Ca <- (Ba<=0, ID<=9, Mg<=0.9, Si<=0.9) [RHS<=3]` | #7090 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7039 `Ca <- (Al<=0.1, Mg<=0.9, Na<=0.9) [RHS<=3]` | #7081, #7127, #7169, #7360, #7476 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #7040 `Ca <- (Al<=0.6, Mg<=0.9, Na<=0) [RHS<=3]` | #7103, #7378 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7041 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #7070, #7274, #7324, #7376, #7424, #7425 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #7042 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=3]` | #7271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7255 `Ca <- (K<=0.8, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=3]` | #7045, #7173, #7174, #7175, #7177, #7194, #7253, #7254, #7264, #7278, #7411 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7410 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #7047, #7170, #7280, #7283, #7298, #7473 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7412 `Ca <- (Ba<=2, Mg<=0.7, Si<=0.3, Type<=2) [RHS<=3]` | #7048, #7163, #7176, #7252, #7368 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7050 `Ca <- (ID<=2, K<=0.3, Si<=0.9) [RHS<=3]` | #7396 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7052 `Ca <- (ID<=3, K<=0.2, Si<=0.9) [RHS<=3]` | #7051, #7118 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7053 `Ca <- (ID<=4, K<=0.9, Si<=0.2) [RHS<=3]` | #7382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7054 `Ca <- (ID<=1, K<=0.4, Si<=0.9) [RHS<=3]` | #7461 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7055 `Ca <- (ID<=2, K<=0.4, Si<=0.5) [RHS<=3]` | #7193, #7295 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7056 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #7294, #7404 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7059 `Ca <- (ID<=3, K<=0.9, Si<=0.3) [RHS<=3]` | #7125, #7292, #7383 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7060 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #7122, #7269, #7287 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7062 `Ca <- (Mg<=0.9, Si<=0.9, Type<=0) [RHS<=3]` | #7375 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7063 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #7096, #7196, #7337, #7390, #7483 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #7240 `Ca <- (ID<=9, Mg<=0.7, Si<=0.9) [RHS<=3]` | #7065, #7142, #7235, #7273 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #7067 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.9, Si<=0.6) [RHS<=3]` | #7165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7409 `Ca <- (Ba<=0, Mg<=0.9, Si<=0.9, Type<=2) [RHS<=3]` | #7068, #7171 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7069 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.7, Na<=0.2, Si<=0.7) [RHS<=3]` | #7072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7228 `Ca <- (K<=0.9, Mg<=0.3, Na<=0.2, Type<=2) [RHS<=3]` | #7071, #7231, #7322, #7439, #7468 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7076 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.4, Si<=0.3) [RHS<=3]` | #7082 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7077 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Si<=0.9) [RHS<=3]` | #7365 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7079 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.2, Si<=0.3) [RHS<=3]` | #7367 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7083 `Ca <- (Al<=0.1, Ba<=2, Mg<=0.9, Si<=0.7) [RHS<=3]` | #7371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7372 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #7084 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7374 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #7089 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7359 `Ca <- (Al<=0.2, Mg<=0.7, Si<=0.9, Type<=1) [RHS<=3]` | #7093, #7168, #7325, #7330, #7420, #7479 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7297 `Ca <- (K<=0.9, Mg<=0.9, Si<=0.9, Type<=1) [RHS<=3]` | #7094, #7095, #7167, #7408, #7475 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7097 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #7145, #7215 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7098 `Ca <- (K<=0, Na<=0.9, Si<=0.9, Type<=0) [RHS<=3]` | #7135, #7137, #7212 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7199 `Ca <- (Al<=0.5, Mg<=0.3, Si<=0) [RHS<=3]` | #7099, #7341, #7357, #7358, #7377, #7381, #7391, #7419, #7426 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #7101 `Ca <- (K<=0.9, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #7184 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7102 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #7217 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7104 `Ca <- (K<=0.3, Na<=0.4, Si<=0.7, Type<=0) [RHS<=3]` | #7207 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7105 `Ca <- (K<=0.2, Na<=0.3, Si<=0.9, Type<=0) [RHS<=3]` | #7209 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7106 `Ca <- (K<=0.7, Na<=0.9, Si<=0.1, Type<=0) [RHS<=3]` | #7342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7107 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #7210, #7211 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7108 `Ca <- (K<=0.2, Na<=0.9, Si<=0.6, Type<=0) [RHS<=3]` | #7208, #7218 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7109 `Ca <- (K<=0.9, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #7143, #7394 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7111 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #7112, #7222, #7224, #7225 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7113 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #7223, #7338, #7350 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7114 `Ca <- (Al<=0.9, ID<=9, K<=0, Na<=0.9) [RHS<=3]` | #7286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7117 `Ca <- (Al<=0.1, ID<=9, K<=0.2, Na<=0.9) [RHS<=3]` | #7399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7119 `Ca <- (Al<=0.9, ID<=9, K<=0.1, Na<=0.8) [RHS<=3]` | #7288 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7124 `Ca <- (ID<=9, Na<=0.5, Si<=0.3, Type<=0) [RHS<=3]` | #7293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7226 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.9, Type<=1) [RHS<=3]` | #7126, #7229, #7256, #7318 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7129 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #7429 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7141 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #7136 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7138 `Ca <- (Al<=0.1, K<=0.1, Na<=0.9, Type<=0) [RHS<=3]` | #7204 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7201 `Ca <- (Al<=0.3, K<=0.9, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #7144, #7221 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7418 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.3, Si<=0.3) [RHS<=3]` | #7146, #7340 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7147 `Ca <- (Al<=0.3, Ba<=0, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #7202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7343 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #7148 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7149 `Ca <- (Al<=0, Ba<=0, Na<=0.9, Si<=0.5, Type<=1) [RHS<=3]` | #7480, #7481 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #7150 `Ca <- (Al<=0.2, Ba<=0, Na<=0.3, Si<=0.5, Type<=1) [RHS<=3]` | #7220 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7158 `Ca <- (Al<=0.9, Ba<=0, ID<=8, Si<=0.2) [RHS<=3]` | #7428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7161 `Ca <- (K<=0.9, Mg<=0.9, Na<=0) [RHS<=3]` | #7331, #7335, #7422 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7162 `Ca <- (K<=0.9, Mg<=0.3, Na<=0.1) [RHS<=3]` | #7336, #7380, #7423, #7471 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #7164 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #7472 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7434 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.6, Na<=0.8) [RHS<=3]` | #7166, #7242, #7247, #7305, #7309, #7310, #7414 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #7179 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.6, Si<=0.6, Type<=5) [RHS<=3]` | #7282 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7187 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.6, Si<=0.6, Type<=3) [RHS<=3]` | #7180, #7186, #7281 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7369 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.9, Si<=0.2) [RHS<=3]` | #7181, #7183 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7303 `Ca <- (K<=0.9, Mg<=0.9, Si<=0.1, Type<=2) [RHS<=3]` | #7182, #7185, #7364 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7191 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #7397 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7195 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #7363 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7200 `Ca <- (Al<=0, Mg<=0.9, Si<=0.8) [RHS<=3]` | #7361, #7370 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7348 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.6, Type<=0) [RHS<=3]` | #7203 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7301 `Ca <- (K<=0, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=3]` | #7214, #7478 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7299 `Ca <- (K<=0.2, Mg<=0.9, Si<=0.9, Type<=2) [RHS<=3]` | #7227, #7474 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7230 `Ca <- (K<=0.2, Mg<=0.2, Na<=0.9, Type<=4) [RHS<=3]` | #7415, #7435 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7232 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #7245 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7233 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.6, Type<=4) [RHS<=3]` | #7416, #7440 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7236 `Ca <- (Al<=0.9, ID<=7, Mg<=0.9, Na<=0.9) [RHS<=3]` | #7237 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7238 `Ca <- (Al<=0.1, ID<=9, Mg<=0.9, Na<=0.9) [RHS<=3]` | #7456 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7438 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.9, Na<=0.6) [RHS<=3]` | #7241 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7243 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.9, Na<=0.9, Type<=1) [RHS<=3]` | #7296 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7431 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.6, Na<=0.9) [RHS<=3]` | #7244, #7308 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7246 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.5, Na<=0.9, Type<=1) [RHS<=3]` | #7304, #7306, #7307 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7249 `Ca <- (Al<=0.6, K<=0.9, Mg<=0.3, Na<=0.9, Type<=1) [RHS<=3]` | #7248, #7251, #7317, #7319, #7323 | sbilanciata × 5 |
| RHS=Ca, soglia 3 | #7346 `Ca <- (Al<=0, Na<=0.9, Si<=0.4, Type<=2) [RHS<=3]` | #7257 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7265 `Ca <- (Al<=0.9, ID<=9, Si<=0.1, Type<=0) [RHS<=3]` | #7395 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7402 `Ca <- (Al<=0.1, ID<=7, K<=0.9, Si<=0.7) [RHS<=3]` | #7266, #7398 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7406 `Ca <- (Al<=0.5, ID<=9, K<=0.9, Si<=0.3) [RHS<=3]` | #7267, #7385, #7401 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7268 `Ca <- (Al<=0.2, ID<=9, Si<=0.5, Type<=0) [RHS<=3]` | #7403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7270 `Ca <- (Al<=0.4, ID<=3, Si<=0.5, Type<=0) [RHS<=3]` | #7407 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7290 `Ca <- (ID<=9, K<=0.3, Na<=0.9, Si<=0.6) [RHS<=3]` | #7289, #7291 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7302 `Ca <- (K<=0.2, Mg<=0.2, Si<=0.9, Type<=3) [RHS<=3]` | #7477 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7312 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.6, Na<=0.9, Type<=4) [RHS<=3]` | #7313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7464 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=3]` | #7314 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7442 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.5, Na<=0.6) [RHS<=3]` | #7320, #7432 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7433 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.2, Na<=0.7) [RHS<=3]` | #7321, #7413 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7326 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.9, Type<=0) [RHS<=3]` | #7362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7339 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #7393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7486 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #7347 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7356 `Ca <- (Mg<=0.7, Na<=0.2, Si<=0) [RHS<=3]` | #7427 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7387 `Ca <- (Ba<=0, K<=0.2, Mg<=0.9, Na<=0.4) [RHS<=3]` | #7443 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7448 `Ca <- (Al<=0.7, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #7449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7458 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #7454 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7463 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #7469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7489 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #7696, #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7491 `Ca <- (Al<=0, ID<=9, Na<=0.1) [RHS<=2]` | #7493, #7515, #7536, #7537, #7542, #7549, #7631, #7667, #7876, #8030, #8034, #8035, #8212, #8242, #8293, #8294, #8304 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #8105 `Ca <- (Al<=0.1, ID<=3, Si<=0.9) [RHS<=2]` | #7494, #8037 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7496 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.2) [RHS<=2]` | #7495, #7906 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7910 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #7497 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7862 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.3, Na<=0.3) [RHS<=2]` | #7499, #7785 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7914 `Ca <- (Al<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #7500, #7851, #8189, #8193 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7501 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.9, Na<=0) [RHS<=2]` | #7678, #7831, #7903, #8059 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7503 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.1) [RHS<=2]` | #7783 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7919 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0) [RHS<=2]` | #7505, #7526, #7598, #7731, #7905, #7971, #8290 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #7507 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #7511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8224 `Ca <- (Al<=0.8, ID<=8, Mg<=0.7, Si<=0.3) [RHS<=2]` | #7508, #7523, #7659, #7838, #7841, #8225, #8230, #8255, #8257, #8305, #8306 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7651 `Ca <- (Al<=0.5, ID<=9, Mg<=0.7, Na<=0.7) [RHS<=2]` | #7509, #8095, #8147 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7510 `Ca <- (Al<=0.1, ID<=9, Mg<=0.9, Na<=0.5, Si<=0.9) [RHS<=2]` | #7599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8060 `Ca <- (ID<=4, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #7512, #7753 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8247 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Si<=0.7) [RHS<=2]` | #7513, #8036 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8171 `Ca <- (ID<=9, K<=0.1, Na<=0.9, Si<=0.3) [RHS<=2]` | #7514, #7516, #7661, #7663, #8061, #8248 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7518 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #8228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7554 `Ca <- (ID<=9, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #7519, #7665, #8186 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7792 `Ca <- (Al<=0.8, Na<=0.5, Si<=0, Type<=0) [RHS<=2]` | #7527, #7528, #7559, #7561, #7578, #7709, #7795, #7799, #7821, #7823, #8015, #8077, #8144, #8292 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #7818 `Ca <- (Fe<=0, ID<=9, K<=0.9, Na<=0.5, Si<=0.2) [RHS<=2]` | #7529 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7617 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.4, Type<=2) [RHS<=2]` | #7531 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8003 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #7532, #7657 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8014 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #7533, #7634, #7658 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8298 `Ca <- (Ba<=0, ID<=9, Na<=0.4, Si<=0.2) [RHS<=2]` | #7535 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8143 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #7538 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7540 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #8001, #8042 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8213 `Ca <- (Al<=0.5, K<=0, Na<=0) [RHS<=2]` | #7541, #8002 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7543 `Ca <- (Al<=0, K<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #7869, #7977 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7544 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #7630 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7545 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Type<=0) [RHS<=2]` | #7546 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7639 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #7547, #7622, #7623, #7636, #7843, #8006, #8046 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #7918 `Ca <- (Al<=0, Mg<=0.9, Na<=0.1) [RHS<=2]` | #7548, #7642 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7550 `Ca <- (Al<=0.1, Na<=0, Type<=1) [RHS<=2]` | #7853, #8115 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8062 `Ca <- (ID<=3, K<=0, Si<=0.9, Type<=0) [RHS<=2]` | #7553, #8253 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7556 `Ca <- (Al<=0.1, Si<=0, Type<=0) [RHS<=2]` | #7897, #8280, #8281, #8286 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7814 `Ca <- (Al<=0, K<=0.4, Mg<=0.9, Si<=0.9) [RHS<=2]` | #7560, #7563, #7703, #7982, #8076, #8216, #8285 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #7807 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.9, Si<=0.1) [RHS<=2]` | #7562 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7980 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=0.9) [RHS<=2]` | #7564, #8073 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7700 `Ca <- (Al<=0.7, Mg<=0.9, Na<=0.2, Si<=0.8, Type<=0) [RHS<=2]` | #7566, #7716 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7567 `Ca <- (Ba<=1, Mg<=0, Na<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #8161 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7568 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #8149, #8162 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7570 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #7603, #8078, #8314 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #8258 `Ca <- (Ba<=1, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #7571, #7770, #8215 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7583 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.5, Si<=0.2, Type<=0) [RHS<=2]` | #7572, #7724 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7893 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #7573, #7953 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8202 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1, Type<=5) [RHS<=2]` | #7575, #7791 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7848 `Ca <- (Al<=0.8, K<=0.9, Mg<=0.1, Na<=0.2) [RHS<=2]` | #7576, #7789 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7904 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.9) [RHS<=2]` | #7577, #7605, #7694, #8166 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7915 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #7579, #7780, #7916, #8198, #8199, #8283, #8288 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7580 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #7582 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7901 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #7581, #7585, #7958 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7606 `Ca <- (Ba<=0, K<=0.9, Mg<=0.5, Na<=0.9, Si<=0.9) [RHS<=2]` | #7586, #7587, #7736, #7948 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7742 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=2]` | #7588, #7739 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8170 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.7, Na<=0.9, Si<=0.7, Type<=3) [RHS<=2]` | #7589, #7734 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8032 `Ca <- (Al<=0.4, ID<=9, K<=0, Na<=0.9) [RHS<=2]` | #7590, #7664, #7756 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7593 `Ca <- (Al<=0.7, ID<=9, K<=0.9, Na<=0.5, Si<=0.2) [RHS<=2]` | #7591, #7873 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8177 `Ca <- (ID<=9, K<=0.9, Na<=0.4, Si<=0.2) [RHS<=2]` | #7592, #7846, #7872, #8175 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8173 `Ca <- (ID<=9, K<=0.1, Na<=0.6, Si<=0.9) [RHS<=2]` | #7594, #7595, #7596, #7597, #7601, #7754, #7755, #7820, #8039 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8180 `Ca <- (ID<=9, K<=0.9, Na<=0.2, Si<=0.3) [RHS<=2]` | #7600 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7602 `Ca <- (Ba<=1, K<=0.5, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=2]` | #8154 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7959 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.7, Na<=0.3, Si<=0.9) [RHS<=2]` | #7607, #7608, #7679, #7680, #7681, #7690, #7960, #7961, #8167 | sbilanciata × 8; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7682 `Ca <- (Al<=0.8, K<=0.5, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=2]` | #7609, #7763 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7968 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.7, Na<=0.9, Si<=0.7) [RHS<=2]` | #7610, #7612, #7614, #7615, #7740, #7942, #7967, #7970, #8165 | sbilanciata × 7; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7900 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #7613, #7693, #7966, #7969 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7674 `Ca <- (Al<=0.9, K<=0, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #7618, #7670, #8311 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7653 `Ca <- (Al<=0.7, ID<=9, Mg<=0.9, Na<=0) [RHS<=2]` | #7619, #7793, #7794, #8000, #8019, #8045 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #7811 `Ca <- (Al<=0.4, K<=0.4, Mg<=0.9, Si<=0) [RHS<=2]` | #7620, #7712, #7713, #7714, #7732, #7925, #8016, #8079, #8080, #8081, #8138, #8219, #8223, #8236, #8259, #8287, #8312 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 2 | #7625 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #7628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8009 `Ca <- (Al<=0.4, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #7626, #8010 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7627 `Ca <- (Al<=0.1, K<=0.1, Na<=0.3, Si<=0.6, Type<=0) [RHS<=2]` | #7632 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8011 `Ca <- (Al<=0.4, K<=0.1, Na<=0.2, Si<=0) [RHS<=2]` | #7629 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7633 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5, Type<=2) [RHS<=2]` | #7635, #7638 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7640 `Ca <- (Al<=0.8, ID<=8, Mg<=0, Na<=0.9) [RHS<=2]` | #7641, #7988 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8142 `Ca <- (ID<=1, K<=0.3, Na<=0.9) [RHS<=2]` | #7643, #7927, #7986, #8088, #8116 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7644 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.2) [RHS<=2]` | #7652, #7654, #7987, #7999, #8148 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7645 `Ca <- (Al<=0.5, ID<=9, Mg<=0.4, Na<=0.9) [RHS<=2]` | #8089 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7646 `Ca <- (Al<=0.1, ID<=9, Mg<=0.8, Na<=0.9) [RHS<=2]` | #8233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7647 `Ca <- (Al<=0.3, ID<=9, Mg<=0.7, Na<=0.9) [RHS<=2]` | #7648, #8096, #8146 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7650 `Ca <- (Al<=0.5, ID<=6, Mg<=0.9, Na<=0.9) [RHS<=2]` | #8094 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8172 `Ca <- (ID<=6, K<=0, Na<=0.9, Si<=0.9) [RHS<=2]` | #7655 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7669 `Ca <- (Al<=0.7, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #7656 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8229 `Ca <- (Al<=0.5, ID<=2, Mg<=0.9, Si<=0.4) [RHS<=2]` | #7660, #8321 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8226 `Ca <- (Al<=0.8, ID<=9, Mg<=0.7, Si<=0.1) [RHS<=2]` | #7662, #8231, #8307 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7666 `Ca <- (Al<=0.1, ID<=4, Si<=0.5, Type<=0) [RHS<=2]` | #7886, #8240 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7894 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.9, Si<=0.2) [RHS<=2]` | #7671, #7974 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7898 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #7672, #7686, #7764 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7673 `Ca <- (Al<=0.8, K<=0.1, Mg<=0.9, Na<=0.4, Si<=0.9) [RHS<=2]` | #7675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7849 `Ca <- (Al<=0.9, K<=0, Mg<=0.3, Na<=0.6) [RHS<=2]` | #7676, #7850 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7677 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #7735, #7737, #7759 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7719 `Ca <- (Al<=0.1, Mg<=0.7, Na<=0.6, Si<=0.9, Type<=3) [RHS<=2]` | #7683, #7706, #8150 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7684 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=2]` | #7765 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7856 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #7685, #7766 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7687 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.9, Na<=0.4, Si<=0.7) [RHS<=2]` | #7692, #7695, #7741, #7768, #7769 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7689 `Ca <- (Al<=0.6, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #7688, #8074, #8083, #8084, #8158, #8313 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8188 `Ca <- (Al<=0.6, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #7699, #7938 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7701 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #7751, #7760, #7761 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8192 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #7702, #7718 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8217 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #7704, #7708, #8315 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7899 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=2]` | #7707, #7725 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8282 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #7711, #7975 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7720 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.8, Type<=4) [RHS<=2]` | #8151 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7722 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #7721, #7723 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8291 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=0.3) [RHS<=2]` | #7726, #8284 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7895 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #7729, #8139, #8274 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7917 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #7733, #7784, #7857, #7865, #8058, #8135, #8195, #8201 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #8269 `Ca <- (Al<=0.4, Ba<=1, K<=0, Mg<=0.4, Na<=0.9) [RHS<=2]` | #7738, #8026, #8268 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7833 `Ca <- (Al<=0.8, Fe<=0, ID<=2, Si<=0.2) [RHS<=2]` | #7744, #7817, #8174, #8239 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7835 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #7746, #7748, #7985 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7749 `Ca <- (K<=0.5, Mg<=0.9, Na<=0.9, Si<=0.8, Type<=0) [RHS<=2]` | #7750, #7762 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7752 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #7767 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8220 `Ca <- (Al<=0.6, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=2]` | #7771, #7923, #7924, #8222, #8260, #8318, #8319 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #7772 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.7, Type<=1) [RHS<=2]` | #7940 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8190 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #7773, #8114 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7776 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.6, Type<=2) [RHS<=2]` | #7775, #8052 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7777 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=0.9, Type<=3) [RHS<=2]` | #8153, #8264 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7866 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.1, Na<=0.6) [RHS<=2]` | #7778, #7790, #8125, #8205, #8263, #8265 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #7852 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.3, Na<=0.6) [RHS<=2]` | #7779 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7863 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.2, Na<=0.5) [RHS<=2]` | #7786 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7787 `Ca <- (Al<=0.4, Ba<=1, Mg<=0, Na<=0.9, Type<=4) [RHS<=2]` | #7963 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7788 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.1, Na<=0.9, Type<=4) [RHS<=2]` | #7965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7798 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #7920, #7979, #8072 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7809 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=2]` | #7810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8235 `Ca <- (Al<=0.8, ID<=1, Mg<=0.9, Si<=0.9) [RHS<=2]` | #7836, #8254 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7842 `Ca <- (Ba<=1, ID<=7, Mg<=0.9, Na<=0.1, Si<=0.9) [RHS<=2]` | #7844 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7878 `Ca <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.3) [RHS<=2]` | #7845 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7855 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #8118, #8122 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7858 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #8050, #8120, #8270 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7859 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #8267 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7860 `Ca <- (Al<=0.4, K<=0.2, Mg<=0.9, Na<=0.1) [RHS<=2]` | #7861 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7864 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.3, Na<=0.6) [RHS<=2]` | #8126 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8065 `Ca <- (K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #7871 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7877 `Ca <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #8296 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8100 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #7880, #7881, #8101 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7882 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #8301 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7888 `Ca <- (Al<=0.8, ID<=2, Na<=0.2, Si<=0.5) [RHS<=2]` | #8185, #8300 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7890 `Ca <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=2]` | #8302 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8104 `Ca <- (Al<=0.7, ID<=1, Si<=0.4) [RHS<=2]` | #7891, #8106 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7892 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #7944, #7954 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8070 `Ca <- (Ba<=0, ID<=9, K<=0.1, Na<=0.8, Si<=0.8) [RHS<=2]` | #7908, #8068, #8069 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7911 `Ca <- (Al<=0, Mg<=0.2, Na<=0.9) [RHS<=2]` | #8007 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7912 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #8277 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8237 `Ca <- (Ba<=0, K<=0.4, Mg<=0, Si<=0.1) [RHS<=2]` | #7921, #7922 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7926 `Ca <- (ID<=9, K<=0.9, Mg<=0.1, Na<=0.8) [RHS<=2]` | #7929, #7931, #8090 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7928 `Ca <- (ID<=9, K<=0.3, Mg<=0.9, Na<=0.9) [RHS<=2]` | #7933 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7934 `Ca <- (ID<=9, K<=0.9, Mg<=0.9, Na<=0.3) [RHS<=2]` | #8145 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8187 `Ca <- (Al<=0.7, Mg<=0, Na<=0.4, Type<=0) [RHS<=2]` | #7937, #7956 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7950 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.1, Na<=0.9, Si<=0.2) [RHS<=2]` | #7943, #7972 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8273 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.6) [RHS<=2]` | #7946 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7951 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #7973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7955 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=2]` | #8159 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7957 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.6, Si<=0.3) [RHS<=2]` | #8086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8275 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #7964 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7984 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #8295 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7989 `Ca <- (Al<=0.7, Ba<=0, ID<=9, Mg<=0.4, Na<=0.9) [RHS<=2]` | #7996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7990 `Ca <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.1, Na<=0.8) [RHS<=2]` | #7991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7997 `Ca <- (Al<=0.7, Ba<=0, ID<=9, Mg<=0.8, Na<=0.7) [RHS<=2]` | #7998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8004 `Ca <- (Al<=0.2, K<=0, Na<=0.7, Si<=0.3) [RHS<=2]` | #8013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8023 `Ca <- (K<=0, Na<=0.9, Si<=0.6, Type<=0) [RHS<=2]` | #8316, #8317 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8025 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=2]` | #8210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8309 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #8028 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8087 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.7, Si<=0.4, Type<=1) [RHS<=2]` | #8029, #8075 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8040 `Ca <- (Al<=0.4, ID<=3, K<=0.1, Na<=0.9) [RHS<=2]` | #8182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8056 `Ca <- (Ba<=0, K<=0.4, Mg<=0.3, Na<=0.3, Type<=2) [RHS<=2]` | #8124 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8093 `Ca <- (Al<=0.7, ID<=9, K<=0.4, Mg<=0.9, Na<=0.9) [RHS<=2]` | #8091, #8092 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8110 `Ca <- (K<=0.4, Mg<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #8107, #8132 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8108 `Ca <- (K<=0.2, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=2]` | #8134 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8109 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.6, Type<=0) [RHS<=2]` | #8133 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8112 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #8130 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8191 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.9, Type<=0) [RHS<=2]` | #8117, #8128 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8127 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.3, Na<=0.9, Type<=0) [RHS<=2]` | #8137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8129 `Ca <- (Al<=0.8, K<=0.9, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #8136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8156 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.3, Na<=0.9, Si<=0.2, Type<=4) [RHS<=2]` | #8160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8157 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.1, Type<=4) [RHS<=2]` | #8163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8176 `Ca <- (ID<=4, K<=0.2, Na<=0.9, Si<=0.2) [RHS<=2]` | #8241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8183 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #8184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8196 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Type<=4) [RHS<=2]` | #8278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8262 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=0.2, Na<=0.9) [RHS<=2]` | #8203, #8271 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8204 `Ca <- (Al<=0.9, Ba<=1, K<=0.4, Mg<=0.1, Na<=0.9, Type<=2) [RHS<=2]` | #8207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8266 `Ca <- (Al<=0.8, Ba<=1, K<=0.1, Mg<=0.2, Na<=0.9) [RHS<=2]` | #8206 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8208 `Ca <- (Al<=0.5, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.9, Type<=2) [RHS<=2]` | #8209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8232 `Ca <- (Al<=0.2, ID<=9, Mg<=0.7, Si<=0.4) [RHS<=2]` | #8234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8243 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Si<=0.9) [RHS<=2]` | #8245 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8323 `Ca <- (Al<=0, ID<=9, Na<=0) [RHS<=1]` | #8325, #8329, #8340, #8343, #8359, #8365, #8397, #8430, #8450, #8451, #8472, #8516, #8554, #8559, #8589, #8613, #8712, #8800, #8881, #8942, #8947, #8982, #9017, #9046, #9055, #9060, #9067, #9075, #9076, #9160, #9221, #9255, #9292, #9326, #9329, #9350, #9385, #9439, #9454, #9457 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8326 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #9151 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8327 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0) [RHS<=1]` | #8461, #8493, #8774, #8775, #8842, #8885, #8913, #8917, #8919, #9048, #9050, #9162, #9412 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #8328 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #9129 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8342 `Ca <- (Al<=0.8, ID<=6, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #8330, #8335, #8353, #8452, #8592, #9011, #9013, #9259 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8332 `Ca <- (Al<=0.4, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #8331, #8362, #8453, #8454 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8609 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #8333, #8619, #9096 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8607 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #8334, #9065 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9061 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #8336, #8494, #8595, #9018, #9063 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8337 `Ca <- (Al<=0.5, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #8347, #9019 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8338 `Ca <- (Al<=0.4, ID<=9, Mg<=0.9, Na<=0.4, Si<=0.2) [RHS<=1]` | #8456, #8459, #8596 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9072 `Ca <- (Al<=0.2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1]` | #8339, #8355, #8985, #9027 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8341 `Ca <- (Al<=0.4, ID<=9, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=1]` | #8460, #8706 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8344 `Ca <- (Al<=0.6, ID<=9, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=1]` | #8346, #8604, #8643, #8645, #8653, #8984, #8986 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8622 `Ca <- (ID<=3, K<=0, Mg<=0, Si<=0.9, Type<=0) [RHS<=1]` | #8345, #8630, #8681, #9296 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8348 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #8352, #8358, #8360, #8361, #8983, #9042, #9043 | a parità di distanza, si tiene la prima nell'ordine del file × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8349 `Ca <- (Al<=0.6, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #8350, #8651, #9020 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8356 `Ca <- (Al<=0.4, ID<=9, Mg<=0.9, Na<=0.3, Si<=0.3) [RHS<=1]` | #8351, #8354, #8458, #8598, #9025 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9380 `Ca <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.6) [RHS<=1]` | #8363, #8499 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9393 `Ca <- (Al<=0.2, ID<=2, K<=0.9, Si<=0.2) [RHS<=1]` | #8364, #8511 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8366 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #8498, #8508 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8374 `Ca <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.9, Si<=0.4) [RHS<=1]` | #8422 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9024 `Ca <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.9, Si<=0.1) [RHS<=1]` | #8376, #8416 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8377 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8415, #9040 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8380 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.9, Si<=0.4) [RHS<=1]` | #9372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8381 `Ca <- (Al<=0.3, Ba<=0, ID<=9, Mg<=0.7, Si<=0.3) [RHS<=1]` | #8386, #8417, #8419 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9243 `Ca <- (Al<=0.7, Ba<=0, ID<=1, Si<=0.4) [RHS<=1]` | #8382, #8433, #9029, #9373 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8383 `Ca <- (Al<=0.7, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #8412, #8414, #9031, #9039 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8385 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.1, Si<=0.3) [RHS<=1]` | #8396, #8413, #8421, #9014, #9026 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9100 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8387, #8390 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9104 `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #8388 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8392 `Ca <- (ID<=9, K<=0, Mg<=0.4, Na<=0.9, Type<=0) [RHS<=1]` | #8638, #9089, #9256 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8971 `Ca <- (Fe<=0, ID<=1, K<=0.9, Na<=0.7, Si<=0.9) [RHS<=1]` | #8393, #8970, #8975, #9084, #9451 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8395 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #8593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8398 `Ca <- (Al<=0.6, Ba<=0, ID<=9, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #8400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9032 `Ca <- (Ba<=0, ID<=4, Mg<=0.1, Na<=0.9, Si<=0.8) [RHS<=1]` | #8401, #8406, #8410, #9036 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9175 `Ca <- (Al<=0.9, Ba<=0, ID<=2, Mg<=0.2, Na<=0.5) [RHS<=1]` | #8403, #9177, #9178, #9179 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8404 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #8405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9037 `Ca <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.2, Si<=0.6) [RHS<=1]` | #8407 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9168 `Ca <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8418, #8420 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8572 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #8424, #8573, #8586 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8557 `Ca <- (Ba<=0, K<=0, Mg<=0.9, Na<=0.3, Si<=0.6) [RHS<=1]` | #8425 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9242 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #8431, #9045 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9291 `Ca <- (ID<=1, K<=0, Na<=0.2) [RHS<=1]` | #8434, #8611, #9098, #9324 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8435 `Ca <- (Ba<=1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #8617, #9073, #9180, #9327, #9456 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8437 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #8618, #9030 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8438 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #8497, #9068, #9176, #9328, #9330, #9453 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8442 `Ca <- (ID<=6, K<=0.7, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8439, #8441, #9088 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8443 `Ca <- (ID<=9, K<=0.9, Mg<=0.9, Na<=0.2, Si<=0.9, Type<=0) [RHS<=1]` | #8647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8449 `Ca <- (ID<=9, K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8445, #8636, #9091 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8446 `Ca <- (ID<=9, K<=0.3, Mg<=0.9, Na<=0.9, Si<=0.5, Type<=0) [RHS<=1]` | #8447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9005 `Ca <- (ID<=7, K<=0.3, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=1]` | #8448 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8614 `Ca <- (Al<=0.8, ID<=2, Mg<=0, Na<=0.4) [RHS<=1]` | #8455, #8469, #8597, #8616, #8699, #9015, #9343 | condizione ridondante × 5; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8464 `Ca <- (ID<=8, K<=0.9, Mg<=0, Si<=0.1) [RHS<=1]` | #8686, #8695 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8465 `Ca <- (ID<=7, K<=0.9, Mg<=0, Si<=0.2) [RHS<=1]` | #8675 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8468 `Ca <- (ID<=2, K<=0, Mg<=0, Si<=0.9) [RHS<=1]` | #8696, #9230, #9320, #9377, #9383 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8470 `Ca <- (ID<=1, K<=0.4, Mg<=0, Si<=0.9) [RHS<=1]` | #8707, #9108 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8471 `Ca <- (ID<=2, K<=0.4, Mg<=0, Si<=0.4) [RHS<=1]` | #9260 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9111 `Ca <- (Al<=0, Ba<=0, Mg<=0.9, Si<=0.4) [RHS<=1]` | #8473, #9466, #9468 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8474 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.9, Si<=0.8) [RHS<=1]` | #8484, #9203, #9404 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8477 `Ca <- (Al<=0.9, Ba<=1, K<=0, Mg<=0, Si<=0.2) [RHS<=1]` | #8475, #8757 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8964 `Ca <- (Al<=0.4, K<=0.1, Mg<=0.9, Si<=0) [RHS<=1]` | #8476, #8744 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9080 `Ca <- (Ba<=0, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=1]` | #8478, #8563, #8859, #9148, #9149, #9217, #9402 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #8479 `Ca <- (Al<=0.7, Ba<=1, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1]` | #8719, #8727, #9206 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8936 `Ca <- (K<=0.5, Mg<=0.6, Si<=0, Type<=0) [RHS<=1]` | #8480, #8489, #8552, #8742, #8743, #8752, #8790, #8791, #8792, #8793, #8795, #8873, #8875, #8937, #8966, #9119, #9250, #9251, #9353, #9356, #9436, #9437, #9461, #9472, #9478 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 1 | #8481 `Ca <- (Al<=0, Ba<=1, K<=0.4, Mg<=0.9, Si<=0.9) [RHS<=1]` | #8867, #9130 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8485 `Ca <- (Al<=0.4, Ba<=1, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8486 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1]` | #8544, #8749 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8735 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.7, Na<=0.7, Si<=0.2) [RHS<=1]` | #8487, #8739, #8894 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8736 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #8488, #8896 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8963 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #8490, #9219, #9471 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9116 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=0.9) [RHS<=1]` | #8491, #8492, #8786, #8939, #9153, #9220, #9279, #9340, #9410 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8495 `Ca <- (Al<=0.3, ID<=7, K<=0, Na<=0.9, Si<=0.7) [RHS<=1]` | #9009 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9059 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1]` | #8496, #8503, #8504, #8505, #8506, #9077 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8502 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.9, Si<=0.5) [RHS<=1]` | #8500, #8510, #9010 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8521 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=1]` | #8501, #8520 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8507 `Ca <- (Al<=0.3, ID<=9, K<=0.1, Na<=0.2, Si<=0.1) [RHS<=1]` | #8978 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9078 `Ca <- (Al<=0.2, ID<=4, Na<=0.2, Si<=0.3) [RHS<=1]` | #8509 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9374 `Ca <- (Al<=0.1, ID<=3, K<=0.9, Si<=0.9) [RHS<=1]` | #8512 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9062 `Ca <- (Al<=0.2, ID<=3, Na<=0.4, Si<=0.2) [RHS<=1]` | #8513, #8700, #9384, #9392 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8517 `Ca <- (Al<=0.2, ID<=2, K<=0.3, Na<=0.2, Si<=0.9) [RHS<=1]` | #8519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9231 `Ca <- (ID<=1, K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #8522, #8525, #8621, #8680, #9007, #9321, #9382, #9394 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #9397 `Ca <- (Al<=0.5, ID<=1, K<=0.9, Si<=0.9) [RHS<=1]` | #8523, #8524, #9398 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8815 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #8526, #8527 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8839 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.7, Na<=0.9, Si<=0.7) [RHS<=1]` | #8528, #8821, #8864 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8826 `Ca <- (Al<=0.7, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.6) [RHS<=1]` | #8529, #8816 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8853 `Ca <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #8530, #8820, #8830 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8831 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.3) [RHS<=1]` | #8531, #9213 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8856 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #8534, #8537, #8865 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8854 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.7) [RHS<=1]` | #8535 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9348 `Ca <- (Al<=0.4, Ba<=0, K<=0, Mg<=0.4, Na<=0.9, Type<=1) [RHS<=1]` | #8536 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8841 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.6) [RHS<=1]` | #8538 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8858 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.5) [RHS<=1]` | #8539, #8852 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8540 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.9, Type<=1) [RHS<=1]` | #8545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8863 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.4, Si<=0.6) [RHS<=1]` | #8542 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9434 `Ca <- (Al<=0.7, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=1]` | #8546, #8798, #8911, #8918, #9445 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8787 `Ca <- (Al<=0.8, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #8548, #8799 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8549 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #9244, #9309, #9310 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8550 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #8789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8553 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #8797, #8887 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8957 `Ca <- (Al<=0.7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #8556, #8758, #8762, #8767, #8781, #8959, #9083, #9127, #9183 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8558 `Ca <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=1]` | #8818, #8825, #8833, #9407 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8560 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #8561, #9157 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8562 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #8866 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9086 `Ca <- (Al<=0, Mg<=0.4, Na<=0) [RHS<=1]` | #8568, #8571, #8608, #8646, #8726, #8880, #8912, #8946, #8951, #8987, #9169, #9191, #9199, #9225, #9273, #9342, #9425 | condizione ridondante × 17 |
| RHS=Ca, soglia 1 | #8606 `Ca <- (K<=0, Na<=0, Type<=0) [RHS<=1]` | #8570, #8968, #9182, #9193, #9224, #9352 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8576 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #8574, #8585 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8575 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.5, Type<=2) [RHS<=1]` | #8579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9181 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #8577, #8631 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9186 `Ca <- (Al<=0.2, K<=0, Na<=0.7, Si<=0.1) [RHS<=1]` | #8580 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9189 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #8584 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8943 `Ca <- (Al<=0.1, Na<=0, Si<=0.6, Type<=1) [RHS<=1]` | #8588, #8591, #8642, #8718, #8801, #8907, #8954, #9016, #9099, #9190, #9235, #9341, #9411, #9446 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #8948 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #8590 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8601 `Ca <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.9, Si<=0.8, Type<=0) [RHS<=1]` | #9368 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8615 `Ca <- (Al<=0.8, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #9101 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8623 `Ca <- (ID<=9, K<=0.9, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #8625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8624 `Ca <- (ID<=5, K<=0.9, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=1]` | #8693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8626 `Ca <- (ID<=7, K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8627 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8628 `Ca <- (ID<=5, K<=0, Mg<=0.9, Si<=0.6, Type<=0) [RHS<=1]` | #8694, #8702 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8629 `Ca <- (ID<=3, K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9004 `Ca <- (ID<=7, K<=0.2, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=1]` | #8633, #8634, #8640 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8635 `Ca <- (Al<=0.9, ID<=9, K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.4) [RHS<=1]` | #8663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8639 `Ca <- (Al<=0.3, ID<=9, K<=0.2, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=1]` | #9090 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8981 `Ca <- (ID<=6, K<=0.9, Mg<=0.1, Na<=0.9, Si<=0.5) [RHS<=1]` | #8641 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8976 `Ca <- (ID<=7, K<=0.3, Mg<=0.9, Na<=0.4, Si<=0.9) [RHS<=1]` | #8648 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8988 `Ca <- (ID<=4, K<=0.9, Mg<=0.1, Na<=0.9, Si<=0.8) [RHS<=1]` | #8649, #8652, #8994 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8989 `Ca <- (ID<=8, K<=0.4, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=1]` | #8650 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9000 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=0.9, Si<=0.4) [RHS<=1]` | #8655 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8996 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=0.6, Si<=0.5) [RHS<=1]` | #8656 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8661 `Ca <- (Al<=0.5, ID<=9, K<=0.9, Mg<=0.1, Na<=0.9, Si<=0.4) [RHS<=1]` | #8665 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8705 `Ca <- (Al<=0.2, ID<=9, K<=0.9, Mg<=0.9, Si<=0.4) [RHS<=1]` | #8662, #8666, #8673 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8692 `Ca <- (Al<=0.7, ID<=4, K<=0.9, Mg<=0.2, Si<=0.3) [RHS<=1]` | #8664, #9001 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8685 `Ca <- (Al<=0.5, ID<=9, K<=0.9, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8667, #9002 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8997 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.6, Si<=0.9) [RHS<=1]` | #8668 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9254 `Ca <- (Al<=0.2, ID<=9, K<=0.9, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8670, #8672 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8671 `Ca <- (Al<=0.3, ID<=7, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.5) [RHS<=1]` | #8674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9093 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8676, #8683, #9257 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8677 `Ca <- (Al<=0.7, ID<=9, K<=0, Mg<=0.9, Si<=0.4) [RHS<=1]` | #8697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9381 `Ca <- (Al<=0.2, ID<=9, K<=0, Si<=0.7) [RHS<=1]` | #8682 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8688 `Ca <- (Al<=0.5, ID<=9, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #8690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8689 `Ca <- (Al<=0.3, ID<=9, K<=0.9, Mg<=0.7, Si<=0.3) [RHS<=1]` | #8704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8698 `Ca <- (Al<=0.5, ID<=9, K<=0.9, Mg<=0.1, Si<=0.3) [RHS<=1]` | #9008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8703 `Ca <- (Al<=0.5, ID<=9, K<=0.3, Mg<=0.9, Si<=0.1) [RHS<=1]` | #8992 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8708 `Ca <- (Al<=0.2, ID<=9, K<=0.9, Mg<=0, Si<=0.4) [RHS<=1]` | #8709 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9275 `Ca <- (Ba<=0, ID<=8, K<=0, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8710, #9298, #9299 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8713 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #8770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8956 `Ca <- (Al<=0, K<=0.4, Mg<=0.9, Si<=0.5) [RHS<=1]` | #8714, #9124, #9428 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8715 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.7, Na<=0.9, Si<=0.2) [RHS<=1]` | #8740, #8893 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8717 `Ca <- (Al<=0.9, K<=0, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #9400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8960 `Ca <- (Al<=0.2, K<=0.1, Mg<=0.9, Si<=0.2) [RHS<=1]` | #8720 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8961 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #8721, #8729, #9463 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8722 `Ca <- (Al<=0.5, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #8731 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8723 `Ca <- (Al<=0.9, K<=0, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #8807 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8732 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=1]` | #8733, #8895 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8734 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=1]` | #8764 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8737 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.1) [RHS<=1]` | #9470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8741 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.9, Na<=0.7, Si<=0.1) [RHS<=1]` | #8753, #8822 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9134 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.7, Na<=0.8, Si<=0.1) [RHS<=1]` | #8746, #8897, #9125, #9133, #9143, #9306 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8755 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #8812 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8761 `Ca <- (Al<=0.6, K<=0.9, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #8756, #9147 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8759 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.3, Si<=0.2) [RHS<=1]` | #9142, #9304 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9114 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8760 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8765 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #9146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8768 `Ca <- (Al<=0.6, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #9150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8769 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #9140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8776 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #9156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8779 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.1) [RHS<=1]` | #9159, #9163 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8944 `Ca <- (Al<=0.1, Na<=0.2, Si<=0, Type<=2) [RHS<=1]` | #8780, #9287, #9450 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8785 `Ca <- (Al<=0.3, Mg<=0.9, Na<=0.1, Si<=0.5, Type<=4) [RHS<=1]` | #9139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9433 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #8796, #9316 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8805 `Ca <- (Al<=0.3, Ba<=1, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=1]` | #9204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8808 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #8835, #9205 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8809 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.6, Na<=0.9, Si<=0.9) [RHS<=1]` | #8855 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9405 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8810, #8834, #9210, #9211, #9212 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8811 `Ca <- (Al<=0.9, Ba<=0, K<=0.3, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=1]` | #8829 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8819 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.4) [RHS<=1]` | #8828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8823 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #8832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8836 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0, Na<=0.9, Si<=0.8) [RHS<=1]` | #8843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8844 `Ca <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=1]` | #8837, #8848 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8846 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=0.9, Si<=0.3) [RHS<=1]` | #9216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8849 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0, Na<=0.7, Si<=0.9) [RHS<=1]` | #8857 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8850 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=1]` | #8851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8862 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.6, Na<=0.9, Si<=0.9) [RHS<=1]` | #9208, #9218 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9268 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #8868, #8974, #9023, #9166, #9365, #9369, #9452 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #8869 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=0.9, Si<=0.4) [RHS<=1]` | #8892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9240 `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.9) [RHS<=1]` | #8870, #9167 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8890 `Ca <- (K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.7, Type<=0) [RHS<=1]` | #8871, #8923, #8927, #8929 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8872 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #8888, #8920, #8924 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8876 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #8908, #8909, #9460 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8877 `Ca <- (K<=0.3, Mg<=0.9, Na<=0.8, Si<=0.3, Type<=0) [RHS<=1]` | #8910, #8931, #9475 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8878 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #8928 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8879 `Ca <- (K<=0.9, Mg<=0, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #8883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8889 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #8921, #8922, #8926 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8933 `Ca <- (K<=0, Mg<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #8899, #8925, #8930, #8934, #9271, #9272, #9280, #9482 | condizione ridondante × 5; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8903 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #9303 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9481 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #8905, #9477 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8914 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.9, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #8906, #9301, #9312 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #9480 `Ca <- (Al<=0.3, K<=0, Mg<=0.9, Si<=0.6, Type<=0) [RHS<=1]` | #8916 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8938 `Ca <- (K<=0.2, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #9476 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8940 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #9285 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8952 `Ca <- (Al<=0.4, Na<=0, Si<=0.1, Type<=2) [RHS<=1]` | #9200 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8967 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #9462 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8972 `Ca <- (Fe<=0, ID<=1, K<=0.9, Na<=0.9, Si<=0.4) [RHS<=1]` | #9085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9094 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #8977 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8979 `Ca <- (ID<=7, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #9003 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9102 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.9) [RHS<=1]` | #8980 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8991 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=0.9, Si<=0.4) [RHS<=1]` | #8993 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8995 `Ca <- (ID<=6, K<=0.9, Mg<=0, Na<=0.9, Si<=0.6) [RHS<=1]` | #9006 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9041 `Ca <- (Ba<=1, ID<=6, Mg<=0.9, Na<=0.2, Si<=0.4) [RHS<=1]` | #9262 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9057 `Ca <- (Al<=0.1, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #9194 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9095 `Ca <- (ID<=1, K<=0.8, Mg<=0.4, Na<=0.9) [RHS<=1]` | #9107, #9265, #9278 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9097 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=0.9) [RHS<=1]` | #9105 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9103 `Ca <- (ID<=3, K<=0.4, Mg<=0.4, Na<=0.2) [RHS<=1]` | #9297 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9115 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #9247, #9467 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9427 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #9122 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9123 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=0.9, Si<=0.6) [RHS<=1]` | #9161, #9302 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9431 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #9126 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9131 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=0.9, Si<=0.7) [RHS<=1]` | #9132, #9155, #9307 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9438 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.2, Si<=0.2) [RHS<=1]` | #9145, #9305 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9232 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #9391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9370 `Ca <- (Ba<=0, ID<=9, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #9233, #9234 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9248 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #9469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9253 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #9252, #9308 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9263 `Ca <- (Al<=0.3, ID<=4, K<=0.3, Mg<=0.4, Na<=0.9) [RHS<=1]` | #9264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9274 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #9283 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9315 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1]` | #9317 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9322 `Ca <- (ID<=2, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #9323 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9333 `Ca <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.6, Si<=0.9) [RHS<=1]` | #9357, #9358 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9335 `Ca <- (Ba<=0, ID<=8, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #9359, #9360 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9345 `Ca <- (Al<=0.5, Ba<=1, K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1]` | #9347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9414 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #9424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9479 `Ca <- (Al<=0.2, K<=0, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #9483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9683 `Ca <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0]` | #9489, #9492, #9533, #9604, #9610, #9618, #9623, #9624, #9633, #9635, #9652, #9662, #9698, #9724, #9725, #9731 | condizione ridondante × 16 |
| RHS=Ca, soglia 0 | #9565 `Ca <- (ID<=1, K<=0.9, Mg<=0.1, Na<=0.1) [RHS<=0]` | #9490, #9521, #9579, #9591, #9605, #9621, #9634, #9647, #9649, #9650, #9719, #9736, #9737, #9971 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9688 `Ca <- (Al<=0, ID<=9, Mg<=0.7, Na<=0) [RHS<=0]` | #9491, #9507, #9515, #9526, #9590, #9717, #9728, #9729, #9779, #9782, #9790, #9791, #9793, #9828, #9829, #9841, #9843 | condizione ridondante × 17 |
| RHS=Ca, soglia 0 | #9493 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.4, Si<=0.2) [RHS<=0]` | #9498 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9495 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0]` | #9761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9497 `Ca <- (Al<=0.3, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #9509, #9855, #9918, #9967 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9562 `Ca <- (ID<=1, K<=0, Mg<=0.2, Na<=0.5) [RHS<=0]` | #9523, #9587, #9595, #9630, #9636, #9639, #9657, #9690, #9695, #9752, #9812, #9815, #9922 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 0 | #9531 `Ca <- (Al<=0.1, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #9592, #9732 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #9541 `Ca <- (Al<=0.1, Ba<=0, ID<=5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #9552 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9548 `Ca <- (Al<=0.3, Ba<=0, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #9556 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9561 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #9611, #9637, #9638, #9660, #9697, #9707, #9713, #9746, #9813, #9938 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9563 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #9566, #9576, #9609, #9622, #9681, #9682 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #9735 `Ca <- (Al<=0.3, ID<=9, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #9567 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9593 `Ca <- (ID<=2, K<=0, Mg<=0, Si<=0.1) [RHS<=0]` | #9656, #9694, #9701, #9704, #9705, #9706, #9715, #9720, #9722, #9723, #9734, #9743, #9748, #9751, #9753, #9762, #9765, #9814, #9915, #9916, #9920, #9942, #9943, #9944, #9946, #9947, #9982 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #9603 `Ca <- (Al<=0.3, ID<=2, K<=0, Mg<=0.1, Na<=0.9) [RHS<=0]` | #9600, #9745, #9757, #9759, #9766, #9774 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 2 |
| RHS=Ca, soglia 0 | #9950 `Ca <- (Al<=0.2, ID<=1, K<=0, Si<=0.9) [RHS<=0]` | #9602, #9607, #9608, #9640, #9641, #9642, #9651, #9744, #9754 | condizione ridondante × 9 |
| RHS=Ca, soglia 0 | #9991 `Ca <- (Al<=0.1, ID<=2, Na<=0.3, Si<=0.2) [RHS<=0]` | #9643, #9655, #9659, #9699, #9726, #9926, #9939, #9940 | condizione ridondante × 8 |
| RHS=Ca, soglia 0 | #9663 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #9773, #9913, #9956 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #9756 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Mg<=0.1, Si<=0.7) [RHS<=0]` | #9703 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9760 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #9708, #9709, #9742 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #9917 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #9710, #9711, #9712, #9923, #9936, #9937 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #9721 `Ca <- (Al<=0.2, ID<=6, K<=0.5, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0]` | #9733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9785 `Ca <- (Al<=0.1, K<=0.1, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #9797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9823 `Ca <- (Al<=0.1, K<=0, Mg<=0, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0]` | #9833 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9825 `Ca <- (Al<=0.2, K<=0, Mg<=0, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0]` | #9846, #9852, #9853 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #9826 `Ca <- (Al<=0.2, K<=0.1, Mg<=0.2, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0]` | #9840 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9995 `Ca <- (Al<=0.1, K<=0, Mg<=0, Si<=0.1, Type<=0) [RHS<=0]` | #9847 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9857 `Ca <- (Ba<=0, ID<=2, K<=0.4, Mg<=0.1, Na<=0.7, Si<=0.4) [RHS<=0]` | #9858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9872 `Ca <- (Ba<=0, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0]` | #9874 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9898 `Ca <- (Al<=0.3, Ba<=0, ID<=9, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0]` | #9900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #10000 `Ba <- (Mg<=0.9) [RHS<=3]` | #10002 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #10009 `Ba <- (Type<=9) [RHS<=3]` | #10001, #10003, #10005, #10006, #10007 | sbilanciata × 5 |
| RHS=Ba, soglia 2 | #10011 `Ba <- (Al<=0.2, Na<=0.9, Si<=0.1) [RHS<=2]` | #10030, #10040 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #10187 `Ba <- (Mg<=0.9, Si<=0) [RHS<=2]` | #10012, #10111 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10013 `Ba <- (Al<=0.1, Na<=0.5, Si<=0.9) [RHS<=2]` | #10026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10014 `Ba <- (Al<=0, Na<=0.9, Si<=0.7) [RHS<=2]` | #10027, #10031, #10041, #10063, #10103, #10120, #10182, #10198, #10222, #10225 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10015 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #10032, #10069, #10181 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10153 `Ba <- (K<=0.9, Na<=0) [RHS<=2]` | #10016, #10109, #10231 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10165 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.9) [RHS<=2]` | #10022, #10061, #10062, #10095, #10119, #10124, #10146, #10147, #10168, #10175, #10177, #10195, #10196, #10197, #10203, #10213, #10223, #10226, #10248 | condizione ridondante × 11; sbilanciata × 8 |
| RHS=Ba, soglia 2 | #10023 `Ba <- (Al<=0.4, K<=0.5, Na<=0.6, Type<=4) [RHS<=2]` | #10045, #10046 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10024 `Ba <- (Al<=0.9, Na<=0.4, Type<=0) [RHS<=2]` | #10174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10025 `Ba <- (Al<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #10224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10028 `Ba <- (Al<=0.5, Si<=0.9, Type<=0) [RHS<=2]` | #10110, #10122, #10194, #10208 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10033 `Ba <- (Ca<=3, Mg<=0.9, Na<=0.5, Si<=0.9) [RHS<=2]` | #10212 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10114 `Ba <- (Ca<=2, Mg<=0.9, Si<=0.9) [RHS<=2]` | #10034, #10073, #10081, #10090, #10097, #10102, #10136, #10137, #10139, #10152, #10167, #10185, #10189, #10192, #10193, #10217, #10221, #10249 | condizione ridondante × 15; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #10077 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #10035, #10039, #10056, #10071, #10087, #10091, #10107, #10140 | condizione ridondante × 8 |
| RHS=Ba, soglia 2 | #10159 `Ba <- (K<=0.5, Mg<=0.9, Na<=0.6) [RHS<=2]` | #10036, #10049, #10084, #10094, #10190, #10211, #10214 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10038 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #10104, #10129, #10176, #10205 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10172 `Ba <- (Al<=0.2, Ca<=1, K<=0.7, Si<=0.9) [RHS<=2]` | #10042, #10058, #10082, #10088, #10100, #10125, #10128, #10130, #10131, #10171, #10186, #10209, #10227 | sbilanciata × 10; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10098 `Ba <- (Al<=0.3, K<=0.9, Si<=0.9, Type<=1) [RHS<=2]` | #10043, #10044 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10154 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #10047, #10144, #10157 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10246 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #10048, #10059, #10158, #10173, #10200, #10201, #10206, #10244 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10079 `Ba <- (K<=0.2, Na<=0.9, Si<=0.9) [RHS<=2]` | #10050, #10072, #10083, #10101, #10138, #10236 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10219 `Ba <- (K<=0.9, Mg<=0.9, Si<=0.1) [RHS<=2]` | #10051, #10105, #10106, #10150, #10180, #10184, #10239 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10220 `Ba <- (K<=0.8, Mg<=0.9, Si<=0.2) [RHS<=2]` | #10052, #10067, #10068, #10113, #10127, #10132, #10141, #10149 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10053 `Ba <- (Mg<=0.9, Na<=0.1, Type<=4) [RHS<=2]` | #10116, #10143 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10054 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #10070, #10086, #10126 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10057 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #10085, #10133 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10135 `Ba <- (K<=0, Mg<=0.9) [RHS<=2]` | #10060, #10096, #10179 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10160 `Ba <- (Al<=0.9, ID<=9, Si<=0.9) [RHS<=2]` | #10064, #10066, #10247 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #10074 `Ba <- (Ca<=1, K<=0.2, Na<=0.6) [RHS<=2]` | #10207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10075 `Ba <- (K<=0.9, Na<=0.4, Si<=0.5) [RHS<=2]` | #10233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10076 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #10078, #10121, #10142, #10237, #10238 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10080 `Ba <- (K<=0.9, Na<=0.9, Si<=0) [RHS<=2]` | #10218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10183 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #10089 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10228 `Ba <- (Al<=0.2, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #10092, #10210 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10243 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #10099, #10216 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10108 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #10229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10117 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.6) [RHS<=2]` | #10118, #10123, #10170, #10204 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10134 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #10202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10145 `Ba <- (Ca<=1, Mg<=0.9, Na<=0.4) [RHS<=2]` | #10166 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10245 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #10151 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10164 `Ba <- (ID<=9, K<=0.1, Mg<=0.9) [RHS<=2]` | #10191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10178 `Ba <- (Al<=0.2, Ca<=2, K<=0.1) [RHS<=2]` | #10169, #10199 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10230 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #10188 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10254 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #10577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10336 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #10256, #10279, #10309, #10356, #10357, #10446, #10518, #10597, #10607, #10629, #10630, #10632, #10634, #10636 | condizione ridondante × 12; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10369 `Ba <- (Al<=0.1, Ca<=1, K<=0.1, Mg<=0.7) [RHS<=1]` | #10257, #10272, #10273, #10292, #10371, #10533 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10482 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #10258, #10288, #10319, #10393, #10444, #10553 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #10259 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #10264, #10383, #10384, #10390, #10392, #10548, #10671 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10261 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #10415, #10675 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10268 `Ba <- (Ca<=1, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=1]` | #10315, #10316, #10367, #10465, #10487, #10500, #10522, #10658 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10576 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #10269, #10495 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10310 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #10270, #10280, #10562, #10567, #10623 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10379 `Ba <- (Al<=0.1, Mg<=0.9, Type<=0) [RHS<=1]` | #10277, #10625 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10569 `Ba <- (Ca<=1, K<=0.7, Na<=0.4, Type<=0) [RHS<=1]` | #10278, #10389, #10528 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10663 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #10282, #10659 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10284 `Ba <- (Ca<=1, Mg<=0.9, Na<=0.8, Si<=0.4) [RHS<=1]` | #10391, #10440 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10481 `Ba <- (Ca<=2, Mg<=0.9, Si<=0.1) [RHS<=1]` | #10285, #10291, #10321, #10330, #10343, #10409, #10425, #10426, #10447, #10449, #10507, #10605, #10688 | condizione ridondante × 13 |
| RHS=Ba, soglia 1 | #10483 `Ba <- (Ca<=0, Mg<=0.9, Si<=0.9) [RHS<=1]` | #10286, #10320, #10346, #10399, #10419, #10421, #10424, #10430, #10434, #10437, #10534, #10537, #10542, #10608, #10615, #10643 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10664 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #10287, #10339, #10341 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10547 `Ba <- (K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #10289, #10290, #10303, #10355, #10372, #10373, #10375, #10382, #10450, #10519, #10685, #10686, #10687, #10689 | condizione ridondante × 14 |
| RHS=Ba, soglia 1 | #10665 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #10293, #10332, #10503 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10609 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #10294, #10344, #10400, #10401, #10404, #10427, #10473, #10543, #10612 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10296 `Ba <- (Ca<=2, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=1]` | #10295, #10305, #10329, #10334, #10432, #10504, #10506, #10511, #10618, #10660, #10661 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #10297 `Ba <- (Ca<=2, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #10304, #10306, #10333, #10472, #10509, #10611 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10298 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #10508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10377 `Ba <- (Ca<=0, ID<=9, Si<=0.5) [RHS<=1]` | #10299, #10327, #10347, #10348, #10350, #10352, #10353, #10368, #10378, #10395, #10396, #10397, #10398, #10402, #10403, #10477, #10478, #10479, #10515, #10526, #10584, #10585, #10648, #10668, #10669, #10684 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ba, soglia 1 | #10494 `Ba <- (ID<=9, K<=0.4, Si<=0.9) [RHS<=1]` | #10302, #10322, #10323, #10361, #10365, #10412, #10428, #10474, #10546, #10621, #10652, #10653, #10655 | condizione ridondante × 13 |
| RHS=Ba, soglia 1 | #10308 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #10388, #10527, #10561, #10606, #10622 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10555 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #10311, #10362, #10462, #10640, #10649, #10680 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10312 `Ba <- (Al<=0.5, ID<=9, Mg<=0.9, Na<=0.5) [RHS<=1]` | #10313 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10314 `Ba <- (Al<=0.8, ID<=4, Mg<=0.9, Na<=0.5) [RHS<=1]` | #10457, #10458, #10459 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10530 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #10317, #10529, #10552 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10318 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #10646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10603 `Ba <- (Ca<=1, ID<=9, K<=0.1) [RHS<=1]` | #10324, #10453, #10456, #10563, #10579, #10602, #10656 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10325 `Ba <- (Al<=0.1, ID<=4, Na<=0.9, Type<=0) [RHS<=1]` | #10460, #10520 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10575 `Ba <- (ID<=4, K<=0.9, Na<=0.4) [RHS<=1]` | #10326, #10461, #10683 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10338 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #10445, #10631 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10342 `Ba <- (Al<=0.4, Ca<=2, Na<=0.4, Si<=0.4) [RHS<=1]` | #10354 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10345 `Ba <- (Al<=0, Ca<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #10581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10513 `Ba <- (Al<=0.1, Ca<=0, Na<=0.9) [RHS<=1]` | #10349, #10416, #10420, #10422, #10429, #10431, #10436, #10536, #10541, #10566, #10613, #10645 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10635 `Ba <- (Al<=0.6, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #10359 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10386 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #10360 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10363 `Ba <- (Ca<=2, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #10463, #10466, #10470, #10502 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10560 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #10364, #10469, #10471, #10501, #10641, #10651 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #10366 `Ba <- (Ca<=2, ID<=4, Na<=0.5, Si<=0.9) [RHS<=1]` | #10464 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10380 `Ba <- (K<=0.9, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=1]` | #10374, #10387, #10633 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10376 `Ba <- (Ca<=2, ID<=9, Si<=0.1) [RHS<=1]` | #10493, #10554 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10673 `Ba <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #10394, #10674 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10405 `Ba <- (Al<=0.4, K<=0.4, Mg<=0.9, Si<=0) [RHS<=1]` | #10573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10490 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #10406, #10443, #10589, #10638, #10670 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10491 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #10407, #10591, #10677 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10489 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #10410, #10441, #10448, #10510, #10596, #10624, #10637, #10672 | condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #10411 `Ba <- (Al<=0.1, ID<=9, Mg<=0.9) [RHS<=1]` | #10451, #10521 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10413 `Ba <- (K<=0.9, Na<=0.6, Si<=0) [RHS<=1]` | #10414, #10639 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10564 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #10442, #10532, #10616, #10626, #10644 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10545 `Ba <- (ID<=5, K<=0) [RHS<=1]` | #10452, #10604, #10657 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10558 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #10467, #10650 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10556 `Ba <- (Al<=0.4, ID<=9, Si<=0.5) [RHS<=1]` | #10468, #10475, #10559 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10476 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=0.9) [RHS<=1]` | #10654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10480 `Ba <- (Al<=0.7, Ca<=1, ID<=7, Si<=0.8) [RHS<=1]` | #10642 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10578 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #10486, #10496, #10681, #10682 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10580 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #10523, #10550 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10531 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #10551 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10690 `Ba <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0]` | #10733, #10751, #10758, #10803, #10853, #10904 | condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #10694 `Ba <- (Al<=0.8, ID<=2, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #10695, #10708, #10765, #10767, #10770, #10848, #10859 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #10696 `Ba <- (Al<=0.3, ID<=9, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0]` | #10755, #10801 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10701 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #10714, #10717, #10783, #10791, #10797, #10824, #10828, #10841, #10867, #10884, #10885, #10887 | condizione ridondante × 12 |
| RHS=Ba, soglia 0 | #10773 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=0.9) [RHS<=0]` | #10707, #10807, #10809, #10817, #10821 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10709 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #10784 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10710 `Ba <- (Al<=0, K<=0.3, Na<=0.9, Si<=0.4) [RHS<=0]` | #10739, #10924 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10711 `Ba <- (Al<=0.1, K<=0.3, Na<=0.9, Si<=0.1) [RHS<=0]` | #10839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10713 `Ba <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.1) [RHS<=0]` | #10716 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10720 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #10761, #10762, #10782, #10819, #10836, #10929 | condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #10721 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #10785 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10775 `Ba <- (Al<=0.1, K<=0, Mg<=0.3, Na<=0.2, Si<=0.5) [RHS<=0]` | #10727 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10897 `Ba <- (Al<=0.1, ID<=8, K<=0) [RHS<=0]` | #10730, #10756, #10771, #10860, #10862, #10890 | condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #10896 `Ba <- (Al<=0, ID<=9, K<=0.3) [RHS<=0]` | #10750, #10856, #10864, #10892, #10925 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #10907 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #10752, #10753, #10768, #10798, #10799, #10846, #10903 | condizione ridondante × 7 |
| RHS=Ba, soglia 0 | #10754 `Ba <- (Al<=0.3, ID<=6, K<=0.9, Na<=0.8, Si<=0.1) [RHS<=0]` | #10757, #10764, #10766, #10769, #10800, #10802, #10847 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #10779 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #10786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10781 `Ba <- (Al<=0.1, K<=0, Mg<=0.3, Na<=0.5, Si<=0.5) [RHS<=0]` | #10818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10806 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #10812, #10863, #10911, #10913, #10918, #10928 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ba, soglia 0 | #10838 `Ba <- (Al<=0, K<=0.3, Mg<=0.9, Si<=0.5) [RHS<=0]` | #10837, #10931 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #10916 `Ba <- (Al<=0.1, ID<=9, Na<=0.5, Si<=0.1) [RHS<=0]` | #10849, #10926 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10914 `Ba <- (Al<=0.3, ID<=5, Na<=0.4, Si<=0.1) [RHS<=0]` | #10915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #10943 `Fe <- (Type<=9) [RHS<=1]` | #10935, #10937, #10939, #10940, #10941 | sbilanciata × 5 |
| RHS=Fe, soglia 0 | #11157 `Fe <- (Ca<=2, ID<=4, Na<=0.8) [RHS<=0]` | #10946, #11048 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #10948 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #11109, #11156 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #10953 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #10956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10954 `Fe <- (Al<=0.4, Na<=0.8, Si<=0.4) [RHS<=0]` | #10999, #11011 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #10957 `Fe <- (Al<=0.3, Na<=0.9, Si<=0.4) [RHS<=0]` | #10983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10958 `Fe <- (Mg<=0.1, Na<=0.9) [RHS<=0]` | #11118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10959 `Fe <- (Mg<=0.9, Na<=0) [RHS<=0]` | #11000, #11001, #11013, #11029, #11054 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #10985 `Fe <- (Al<=0.7, Mg<=0.9, Si<=0.1) [RHS<=0]` | #10960, #10971, #10977 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #11136 `Fe <- (Ca<=2, Si<=0.4, Type<=0) [RHS<=0]` | #10961, #10970 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #10981 `Fe <- (Al<=0.2, Mg<=0.9, Si<=0.9) [RHS<=0]` | #10962, #11030, #11042, #11043, #11111 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #11059 `Fe <- (Al<=0.2, Mg<=0.9, Na<=0.9) [RHS<=0]` | #10966, #11068 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #10967 `Fe <- (Al<=0.2, Si<=0.5, Type<=2) [RHS<=0]` | #10974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10975 `Fe <- (Al<=0.3, Ca<=2, Si<=0.4) [RHS<=0]` | #10968, #11061 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #10984 `Fe <- (Al<=0.4, Mg<=0.9, Si<=0.2) [RHS<=0]` | #10969, #10976 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #10972 `Fe <- (Ca<=0, Mg<=0.9, Na<=0.9, Si<=0.4) [RHS<=0]` | #10992, #10997, #11010, #11112, #11121 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Fe, soglia 0 | #10978 `Fe <- (Ca<=1, K<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #11015, #11049 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11056 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #10980, #11022 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #10982 `Fe <- (Al<=0.4, Mg<=0.7, Si<=0.4) [RHS<=0]` | #11139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11070 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #10986, #11073, #11079, #11138 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #11100 `Fe <- (ID<=9, Mg<=0.7, Na<=0.9) [RHS<=0]` | #10987, #11063, #11102 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #10988 `Fe <- (Ca<=1, ID<=9, Mg<=0.5) [RHS<=0]` | #11071 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11034 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #10989, #11039 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11033 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #10990, #11040 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11074 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #10991, #11120 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #10994 `Fe <- (Ca<=2, ID<=9, K<=0.7, Si<=0.6) [RHS<=0]` | #10993, #11141 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #10995 `Fe <- (Ca<=1, ID<=9, K<=0.7, Si<=0.9) [RHS<=0]` | #11131 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11130 `Fe <- (Ca<=2, ID<=8, Si<=0.7, Type<=0) [RHS<=0]` | #10996, #11127, #11128, #11132 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11003 `Fe <- (Ca<=1, ID<=9, Na<=0.8, Si<=0.9) [RHS<=0]` | #11002, #11110 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11004 `Fe <- (Ca<=2, ID<=9, Na<=0.9, Si<=0.5) [RHS<=0]` | #11062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11045 `Fe <- (Al<=0.5, ID<=9, Na<=0.9, Si<=0.7) [RHS<=0]` | #11005, #11129 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11163 `Fe <- (ID<=9, Na<=0.4, Si<=0.7) [RHS<=0]` | #11006 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11097 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #11007, #11041 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11008 `Fe <- (Ca<=2, ID<=9, Si<=0.1) [RHS<=0]` | #11086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11119 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #11009, #11016 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11052 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #11012, #11122 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11017 `Fe <- (ID<=7, Mg<=0.9, Type<=0) [RHS<=0]` | #11091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11021 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #11020, #11037, #11117 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11023 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #11103 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11024 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #11147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11026 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #11067 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11027 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #11148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11031 `Fe <- (Al<=0.2, ID<=7) [RHS<=0]` | #11038 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11069 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #11035, #11090 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11036 `Fe <- (Al<=0.3, ID<=5) [RHS<=0]` | #11108 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11044 `Fe <- (Al<=0.5, K<=0.7, Si<=0.4, Type<=2) [RHS<=0]` | #11114 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11155 `Fe <- (Ca<=1, ID<=5, Na<=0.8) [RHS<=0]` | #11047 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11159 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #11060 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11065 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #11064, #11142 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11082 `Fe <- (Al<=0.3, ID<=7, Si<=0.9) [RHS<=0]` | #11083 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11088 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #11123, #11125 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11093 `Fe <- (ID<=8, Mg<=0.5, Si<=0.9) [RHS<=0]` | #11095 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11096 `Fe <- (Ca<=1, K<=0.1, Na<=0, Type<=3) [RHS<=0]` | #11106 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11098 `Fe <- (Al<=0, Mg<=0.9) [RHS<=0]` | #11166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11099 `Fe <- (Al<=0.5, Mg<=0.1) [RHS<=0]` | #11140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11101 `Fe <- (ID<=2, Mg<=0.9, Na<=0.9) [RHS<=0]` | #11154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11104 `Fe <- (Al<=0.4, Ca<=1, K<=0.1, Na<=0.9) [RHS<=0]` | #11115 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11151 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #11116 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11124 `Fe <- (Ca<=2, ID<=4, K<=0.7) [RHS<=0]` | #11126 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11134 `Fe <- (Mg<=0.9, Na<=0.8, Si<=0.4) [RHS<=0]` | #11137, #11144 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11164 `Fe <- (ID<=8, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=0]` | #11165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #11174 `Type <- (RI<=0.9) [RHS<=6]` | #11171, #11173, #11175, #11176 | sbilanciata × 4 |
| RHS=Type, soglia 5 | #11177 `Type <- (K<=0.9, Na<=0, Si<=0.3) [RHS<=5]` | #11179, #11185, #11188, #11191 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 5 | #11189 `Type <- (Ca<=2, Na<=0.1, Si<=0.2) [RHS<=5]` | #11178, #11180, #11192 | sbilanciata × 3 |
| RHS=Type, soglia 5 | #11193 `Type <- (Mg<=0.5, Na<=0.1, Si<=0.1) [RHS<=5]` | #11181, #11186 | sbilanciata × 2 |
| RHS=Type, soglia 4 | #11203 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #11196, #11199, #11208 | condizione ridondante × 3 |
| RHS=Type, soglia 4 | #11201 `Type <- (Ca<=0, Mg<=0.4, Na<=0) [RHS<=4]` | #11206, #11209, #11212 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #11223 `Type <- (Al<=0.7, Mg<=0, Na<=0) [RHS<=2]` | #11220, #11221, #11229, #11234, #11238, #11247, #11255, #11257, #11258, #11260, #11261, #11262, #11271, #11281, #11283, #11288, #11289, #11290, #11292 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #11286 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #11227, #11230, #11236, #11239, #11242, #11252, #11253, #11254, #11269, #11275, #11276, #11277, #11279, #11280, #11287 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11313 `Type <- (ID<=8, K<=0.9, Na<=0.3) [RHS<=1]` | #11294, #11326, #11387, #11401 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11295 `Type <- (ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1]` | #11302, #11388 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #11389 `Type <- (Ca<=2, ID<=3, Na<=0.8) [RHS<=1]` | #11297, #11307, #11315, #11327 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #11298 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #11375, #11377, #11395 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #11309 `Type <- (Al<=0.1, Ca<=1, ID<=9) [RHS<=1]` | #11300, #11376, #11396 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #11312 `Type <- (ID<=7, K<=0.9, Na<=0.5) [RHS<=1]` | #11301, #11325, #11386, #11408 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #11343 `Type <- (Ca<=0, ID<=6) [RHS<=1]` | #11308, #11336, #11347, #11390 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #11331 `Type <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=1]` | #11310, #11335, #11369, #11407 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #11320 `Type <- (ID<=2, Si<=0.9) [RHS<=1]` | #11311, #11356, #11385 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #11314 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #11321, #11339, #11348, #11398, #11399 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #11317 `Type <- (ID<=9, K<=0, Na<=0.5) [RHS<=1]` | #11334, #11351 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11333 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #11318, #11344, #11346, #11362 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #11319 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #11342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11364 `Type <- (Al<=0.8, ID<=2) [RHS<=1]` | #11324, #11379 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #11372 `Type <- (Al<=0.2, ID<=9, Si<=0.6) [RHS<=1]` | #11330, #11354, #11397 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #11374 `Type <- (Al<=0.5, ID<=9, Si<=0.1) [RHS<=1]` | #11332, #11371 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #11337 `Type <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #11393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11373 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #11338, #11384, #11392, #11400 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #11380 `Type <- (ID<=9, Mg<=0.6) [RHS<=1]` | #11340, #11353, #11381, #11382, #11410 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #11358 `Type <- (ID<=1, K<=0.9) [RHS<=1]` | #11366, #11378 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #11368 `Type <- (Al<=0.1, ID<=5, K<=0) [RHS<=1]` | #11360, #11361 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11370 `Type <- (Al<=0.7, ID<=7, Si<=0.4) [RHS<=1]` | #11383, #11394, #11404 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #11567 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #11413, #11507, #11535, #11550, #11553, #11558, #11562, #11591, #11607, #11617, #11633, #11639 | sbilanciata × 7; condizione ridondante × 5 |
| RHS=Type, soglia 0 | #11416 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #11554, #11635, #11641 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #11417 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #11555, #11636, #11642 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11419 `Type <- (Al<=0.9, ID<=2, Na<=0.2) [RHS<=0]` | #11538, #11557, #11563, #11638 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 0 | #11420 `Type <- (Al<=0.2, ID<=8, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #11500 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11444 `Type <- (ID<=6, Mg<=0, Na<=0.1, Si<=0.8) [RHS<=0]` | #11421, #11474, #11532, #11546, #11604 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11427 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #11423, #11435, #11451 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 0 | #11426 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #11434, #11450, #11527 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #11436 `Type <- (ID<=4, Mg<=0, Na<=0.7, Si<=0.8) [RHS<=0]` | #11428, #11442, #11452, #11510, #11605 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11429 `Type <- (Ca<=1, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #11437, #11454, #11528 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #11512 `Type <- (ID<=2, K<=0.4, Mg<=0) [RHS<=0]` | #11443, #11453, #11537, #11627 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 0 | #11445 `Type <- (ID<=7, K<=0, Mg<=0, Na<=0.9) [RHS<=0]` | #11446, #11458, #11484, #11485, #11486, #11495, #11511, #11589, #11615, #11616 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 0 | #11447 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=0.9) [RHS<=0]` | #11449, #11508, #11509, #11621, #11622, #11623 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Type, soglia 0 | #11448 `Type <- (ID<=5, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0]` | #11462, #11490 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11624 `Type <- (Al<=0.8, ID<=4, K<=0.3, Mg<=0) [RHS<=0]` | #11457, #11549 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11473 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #11602, #11603 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11618 `Type <- (Al<=0.2, ID<=8, K<=0, Mg<=0.2) [RHS<=0]` | #11489, #11491 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11521 `Type <- (Al<=0.2, ID<=6, Mg<=0.2, Na<=0.3) [RHS<=0]` | #11526 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11523 `Type <- (Al<=0.5, ID<=4, Mg<=0, Na<=0.7) [RHS<=0]` | #11628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11551 `Type <- (ID<=2, K<=0.3, Na<=0.4) [RHS<=0]` | #11634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11552 `Type <- (ID<=2, K<=0, Na<=0.9) [RHS<=0]` | #11566, #11613, #11626 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Fe, soglia RHS=1) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 10938 | `Fe <- (Si<=0.9) [RHS<=1]` | 1230 |
| 10941 | `Fe <- (Ba<=9) [RHS<=1]` | 2000 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 61.34%; il minimo è 61.34%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 11648 a 7236 regole riduce il termine quadratico di circa **2.6 volte** ((11648/7236)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 4760 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_64_3/soglia_9/rfd_potate_glass_64_3_soglia_9.csv`
