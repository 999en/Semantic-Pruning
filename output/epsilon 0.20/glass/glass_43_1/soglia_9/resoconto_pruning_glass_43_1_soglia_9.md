# Potatura semantica delle RFD — glass_43_1, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_glass.csv`
- Dataset: `glass_43_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 11648 |
| RFD dopo il pruning | 7062 |
| RFD rimosse | 4586 |
| Riduzione | 39.4% |
| Gruppi (RHS, soglia RHS) | 73 |
| Cluster totali | 7062 |
| Cluster con più di una RFD | 1322 |
| Cluster da una sola RFD | 5740 |
| RFD con donor set vuoto (non fuse) | 4811 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.72x |

## Lettura del risultato

La riduzione è 39.4% (4586 regole su 11648). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 1322 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Fe, soglia RHS=0. Cluster di 3 regole; rappresentante scelta: #11151 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 11116 | `Fe <- (Al<=0.9, Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | 4 | 353 | 0.1287 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 11151 | `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | 3 | 374 | 0.1429 | 0.0000 | **rappresentante** |

La regola #11116 ha 4 attributi LHS contro 3 di #11151, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Fe, soglia RHS=0. Cluster di 23 regole; rappresentante scelta: #11095 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 11017 | `Fe <- (ID<=7, Mg<=0.9, Type<=0) [RHS<=0]` | 3 | 72 | 3.1196 | 0.1389 | sbilanciata (somma distanze 3.1196 contro 1.4792) |
| 11091 | `Fe <- (ID<=7, K<=0.7, Mg<=0.9) [RHS<=0]` | 3 | 72 | 3.1798 | 0.1389 | sbilanciata (somma distanze 3.1798 contro 1.4792) |
| 11093 | `Fe <- (ID<=8, Mg<=0.5, Si<=0.9) [RHS<=0]` | 3 | 78 | 1.6910 | 0.0769 | sbilanciata (somma distanze 1.6910 contro 1.4792) |
| 11095 | `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | 3 | 74 | 1.4792 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #11095 ha la somma di distanze minima (1.4792). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #11091 (3.1798). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 0.9 | #15 `Na <- (ID<=7, K<=0, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=0.9]` | #16, #17, #18, #21, #23, #37, #38, #61, #62 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #20 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #25, #44 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #50 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #32, #43 | condizione ridondante × 2 |
| RHS=Na, soglia 0.9 | #51 `Na <- (Al<=0.4, ID<=2, Si<=0.1) [RHS<=0.9]` | #33 | condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #42 `Na <- (Al<=0.5, ID<=4, K<=0.3, Si<=0.1) [RHS<=0.9]` | #45 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #64 `Na <- (Al<=0.8, ID<=5, K<=0, Mg<=0.9, Si<=0.1) [RHS<=0.8]` | #65, #67 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.8 | #69 `Na <- (Ca<=2, ID<=2, K<=0.1, Si<=0.1) [RHS<=0.8]` | #79, #91 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.8 | #73 `Na <- (Al<=0, Ba<=0, K<=0.1, Si<=0.1, Type<=1) [RHS<=0.8]` | #101, #104 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #110 `Na <- (Al<=0.1, ID<=5, Si<=0.1, Type<=0) [RHS<=0.7]` | #118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.6 | #160 `Na <- (Al<=0.1, ID<=4, K<=0, Si<=0.1) [RHS<=0.6]` | #141, #142, #144, #145 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.9 | #243 `Mg <- (Al<=0, Ba<=1, Si<=0, Type<=2) [RHS<=0.9]` | #240, #262, #332, #354, #366, #404, #417, #418, #423, #426, #439, #440, #461, #466 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.9 | #241 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.9]` | #301 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #308 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.9]` | #275 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #415 `Mg <- (Al<=0.8, Ca<=0, K<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.9]` | #281, #421, #425, #427, #428, #429 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #293 `Mg <- (Al<=0.5, Ca<=1, ID<=3, K<=0.1, Na<=0.4) [RHS<=0.9]` | #314, #316 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #480 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #307, #311, #380 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #310 `Mg <- (Al<=0.3, ID<=5, K<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #400 `Mg <- (ID<=2, K<=0.1, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #313 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #481 `Mg <- (Al<=0.2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #371 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #388 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #373, #383, #391 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #382 `Mg <- (Al<=0.3, Ca<=1, ID<=9, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #384 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #390 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #386 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #493 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.7) [RHS<=0.8]` | #549, #588, #592, #594, #609, #615, #672 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #502 `Mg <- (Al<=0, K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #571, #617, #636 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #667 `Mg <- (Al<=0.2, Ca<=1, ID<=1, Na<=0.7) [RHS<=0.8]` | #674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #668 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #796 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #682 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #721 `Mg <- (Al<=0.3, ID<=5, K<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #746 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #758, #780 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #761 `Mg <- (Ca<=1, ID<=2, Si<=0.1) [RHS<=0.7]` | #753, #754 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #772 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #773, #774, #791 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.7 | #783 `Mg <- (Al<=0.2, ID<=1, Na<=0.9, Si<=0.6) [RHS<=0.7]` | #793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1014 `Mg <- (ID<=1, Na<=0.3, Si<=0.9) [RHS<=0.5]` | #882 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #884 `Mg <- (Ca<=1, ID<=2, K<=0.2, Na<=0.1) [RHS<=0.5]` | #971, #986 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #1009 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #916, #927, #1018 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #972 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #1021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1026 `Mg <- (Ca<=1, ID<=1, Na<=0.1) [RHS<=0.5]` | #983 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.4 | #1078 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #1051, #1079 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #1182 `Mg <- (ID<=2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #1110, #1178 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #1113 `Mg <- (ID<=1, K<=0.3, Si<=0.1) [RHS<=0.3]` | #1117, #1148 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #1116 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #1153 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #1119 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #1175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1176 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #1127, #1146, #1155, #1166 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.3 | #1188 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #1128 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1350 `Al <- (Ba<=1, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #1620, #1640 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1351 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #1637 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1352 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #1379, #1638 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1525 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #1355, #1478, #1586, #1587 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #1520 `Al <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1356, #1473, #1477, #1484, #1584 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #1357 `Al <- (Ca<=2, ID<=4, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1446 `Al <- (Ca<=0, ID<=7, Si<=0.3) [RHS<=0.9]` | #1358, #1359, #1370, #1401, #1403, #1416, #1419, #1422, #1429, #1437, #1440, #1449, #1452, #1488, #1490, #1492, #1532, #1558, #1601, #1602, #1605, #1606, #1608, #1617, #1644, #1651, #1660 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1662 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #1360 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1434 `Al <- (Mg<=0.2, Na<=0, Type<=0) [RHS<=0.9]` | #1361, #1593, #1663 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1362 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #1522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1363 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #1498, #1559, #1568, #1648, #1654 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1526 `Al <- (Ca<=2, ID<=7, Mg<=0.3, Na<=0.9, Si<=0.3) [RHS<=0.9]` | #1365, #1464, #1483, #1538 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1536 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #1366, #1375, #1426, #1470, #1486, #1528, #1542 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1553 `Al <- (ID<=9, K<=0.4, Si<=0.3, Type<=0) [RHS<=0.9]` | #1367, #1557 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1368 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #1393, #1400, #1424, #1493, #1547 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1369 `Al <- (Ba<=1, K<=0.2, Na<=0, Si<=0.3) [RHS<=0.9]` | #1399, #1607 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1667 `Al <- (ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #1372 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1535 `Al <- (Ca<=1, ID<=9, Mg<=0.9, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #1374, #1469, #1485 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1482 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #1376, #1471, #1476, #1544, #1569, #1571, #1615 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #1377 `Al <- (ID<=9, K<=0.4, Mg<=0.9, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #1570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1380 `Al <- (ID<=7, K<=0, Mg<=0.9, Si<=0.6) [RHS<=0.9]` | #1382, #1432, #1561, #1621 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1516 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #1381 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1515 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #1383, #1554 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1583 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #1384, #1566 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1636 `Al <- (Mg<=0.1, Na<=0, Si<=0.1) [RHS<=0.9]` | #1386, #1496 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1504 `Al <- (Ca<=0, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #1389, #1392, #1394, #1413, #1431, #1495, #1599, #1673, #1675, #1676 | condizione ridondante × 10 |
| RHS=Al, soglia 0.9 | #1634 `Al <- (Mg<=0.1, Na<=0.3, Si<=0) [RHS<=0.9]` | #1390 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1395 `Al <- (Ca<=1, K<=0, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #1398, #1425 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1460 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #1397, #1589, #1635 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1402 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #1445, #1514, #1665 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1405 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0) [RHS<=0.9]` | #1430, #1455, #1491, #1609 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1406 `Al <- (Ba<=1, Mg<=0, Na<=0.9, Si<=0.3, Type<=0) [RHS<=0.9]` | #1407, #1408, #1409, #1441, #1442, #1443, #1475, #1480, #1501, #1543, #1578, #1623, #1624, #1625 | a parità di distanza, si tiene la prima nell'ordine del file × 12; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1410 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.9]` | #1626 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1412 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.9, Type<=0) [RHS<=0.9]` | #1444, #1572, #1628 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #1448 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #1414, #1509 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1537 `Al <- (Ca<=1, ID<=9, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=0.9]` | #1427 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1598 `Al <- (Ca<=2, Na<=0, Type<=0) [RHS<=0.9]` | #1428, #1497, #1548, #1575 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1435 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #1588, #1592, #1595, #1650 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1436 `Al <- (Ca<=2, ID<=7, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #1439, #1489, #1610, #1657 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1450 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #1652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1453 `Al <- (Ca<=1, K<=0, Mg<=0.9, Si<=0.2) [RHS<=0.9]` | #1503 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1457 `Al <- (Ca<=1, K<=0, Mg<=0, Si<=0.3) [RHS<=0.9]` | #1510, #1672 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1639 `Al <- (Ca<=0, ID<=9, Mg<=0.2, Si<=0.6) [RHS<=0.9]` | #1463, #1530, #1533, #1534, #1563, #1641, #1643, #1645 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #1466 `Al <- (ID<=7, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #1616 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1467 `Al <- (ID<=3, K<=0.4, Mg<=0.9, Na<=0.9, Si<=0.4) [RHS<=0.9]` | #1468, #1481, #1529 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #1472 `Al <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #1474, #1614 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1479 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Na<=0.9, Si<=0.6) [RHS<=0.9]` | #1527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1487 `Al <- (Ba<=1, ID<=6, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #1541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1550 `Al <- (Ca<=0, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=0.9]` | #1494, #1573, #1600, #1630, #1631 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1603 `Al <- (Ca<=1, K<=0.4, Mg<=0.9, Na<=0.2, Si<=0.2) [RHS<=0.9]` | #1505 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1666 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #1506, #1508, #1521 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1661 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #1507 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1511 `Al <- (ID<=7, Mg<=0.3, Na<=0.9, Si<=0.2) [RHS<=0.9]` | #1540, #1659 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1580 `Al <- (ID<=7, Mg<=0.3, Si<=0.1) [RHS<=0.9]` | #1512, #1611, #1613, #1677, #1678 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #1523 `Al <- (ID<=6, K<=0.5, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1585 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1539 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.9, Si<=0.3) [RHS<=0.9]` | #1531, #1565 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1567 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #1545 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1549 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #1576, #1653 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1574 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #1552 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1564 `Al <- (Ca<=1, ID<=8, K<=0.7, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #1562, #1622 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1581 `Al <- (ID<=8, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #1646 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1591 `Al <- (ID<=1, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1649, #1670 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1612 `Al <- (ID<=7, K<=0.9, Na<=0.3, Si<=0.3) [RHS<=0.9]` | #1658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1772 `Al <- (Ba<=1, Mg<=0, Na<=0.1, Si<=0.9, Type<=0) [RHS<=0.8]` | #1680, #1777, #1787 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1711 `Al <- (Ca<=1, ID<=9, Mg<=0, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #1681, #1773, #1788 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1737 `Al <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.8]` | #1682, #1760, #1789 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1685 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #1745, #1815 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1687 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #1695, #1844 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1688 `Al <- (Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.8]` | #1690, #1696, #1899 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1856 `Al <- (Ca<=0, ID<=1, Si<=0.6) [RHS<=0.8]` | #1689, #1693, #1707, #1719, #1730, #1746, #1780, #1819, #1876, #1893, #1902, #1903 | condizione ridondante × 12 |
| RHS=Al, soglia 0.8 | #1692 `Al <- (Ca<=2, ID<=9, Mg<=0, Na<=0.1) [RHS<=0.8]` | #1698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1694 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #1697, #1716 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1699 `Al <- (ID<=7, K<=0, Mg<=0.9, Na<=0.3) [RHS<=0.8]` | #1846 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1809 `Al <- (ID<=7, K<=0.9, Na<=0) [RHS<=0.8]` | #1700, #1717, #1770, #1801, #1810, #1926 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1702 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.6) [RHS<=0.8]` | #1732, #1870, #1887 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #1703 `Al <- (Ca<=1, ID<=9, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.8]` | #1797, #1798, #1904 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #1820 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.6) [RHS<=0.8]` | #1704, #1852, #1873, #1886, #1888, #1898, #1905, #1906, #1907, #1915 | condizione ridondante × 7; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1705 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #1715, #1722, #1735, #1790, #1891, #1908, #1912 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1710 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #1892, #1910 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1712 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #1724, #1734, #1792, #1896 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1714 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #1723, #1733, #1736, #1762, #1791, #1858, #1894, #1895, #1897, #1911 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Al, soglia 0.8 | #1881 `Al <- (K<=0.2, Na<=0.1, Si<=0) [RHS<=0.8]` | #1718, #1721, #1774, #1775, #1776, #1816, #1836, #1838, #1839, #1864, #1866, #1867, #1885 | condizione ridondante × 13 |
| RHS=Al, soglia 0.8 | #1726 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2) [RHS<=0.8]` | #1725, #1728, #1766, #1769, #1925 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1793 `Al <- (K<=0, Na<=0, Type<=0) [RHS<=0.8]` | #1727, #1768, #1794, #1818, #1884 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #1729 `Al <- (Ca<=2, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.8]` | #1738, #1783 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1731 `Al <- (Ca<=0, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=0.8]` | #1779, #1862, #1863 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1739 `Al <- (ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.8]` | #1763, #1811, #1847, #1848 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1740 `Al <- (ID<=1, K<=0, Si<=0.6, Type<=0) [RHS<=0.8]` | #1812, #1849 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1741 `Al <- (ID<=1, K<=0.9, Si<=0.1, Type<=0) [RHS<=0.8]` | #1853, #1916, #1919 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #1742 `Al <- (Ca<=2, Mg<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #1778, #1842, #1843, #1900 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1751 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.8]` | #1752, #1803, #1932 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #1757 `Al <- (Ca<=0, Mg<=0.9, Na<=0.4, Si<=0.1) [RHS<=0.8]` | #1758, #1781, #1785, #1817, #1824, #1859, #1920, #1922 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1890 `Al <- (ID<=7, K<=0.3, Mg<=0.9, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #1761 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1822 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #1764, #1845, #1854, #1917 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1795 `Al <- (Ba<=0, ID<=3, K<=0.9, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #1799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1807 `Al <- (ID<=1, K<=0.9, Na<=0.3) [RHS<=0.8]` | #1800, #1814, #1927 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1804 `Al <- (K<=0.2, Mg<=0.9, Na<=0.3, Si<=0) [RHS<=0.8]` | #1840, #1841, #1868 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1877 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #1806, #1889 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1821 `Al <- (Ca<=2, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #1851, #1914 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1879 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #1826, #1837, #1865 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1830 `Al <- (Ca<=1, K<=0.2, Mg<=0.9, Na<=0.5, Si<=0) [RHS<=0.8]` | #1827 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1855 `Al <- (ID<=9, K<=0.9, Na<=0, Si<=0.9) [RHS<=0.8]` | #1913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1909 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.5) [RHS<=0.8]` | #1857 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2028 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #1934, #1935, #2034, #2204 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1958 `Al <- (Ca<=2, ID<=3, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.7]` | #1937, #1959, #1980, #2036, #2043, #2151, #2183, #2185 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #1946 `Al <- (Ca<=3, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #1938, #1940, #1947, #1950, #1951, #1952, #1953, #1960, #1961, #1966, #1967, #1968, #1974, #1977, #1985, #2010, #2019, #2027, #2030, #2035, #2040, #2042, #2044, #2045, #2059, #2067, #2070, #2078, #2084, #2088, #2089, #2090, #2096, #2098, #2115, #2116, #2125, #2126, #2127, #2130, #2136, #2139, #2162, #2171, #2172, #2174, #2177, #2178, #2180, #2184, #2225, #2226, #2228 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 17 |
| RHS=Al, soglia 0.7 | #1943 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #1998, #2123 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2102 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #1945, #2012, #2016, #2023, #2083, #2085, #2094, #2105, #2157, #2158, #2224, #2229 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #1989 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #1954, #2122, #2149, #2223 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #1955 `Al <- (Ba<=1, Fe<=0, ID<=1, Si<=0.1, Type<=0) [RHS<=0.7]` | #2081, #2140, #2142, #2205, #2206 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.7 | #1956 `Al <- (Ba<=0, ID<=9, K<=0.4, Na<=0) [RHS<=0.7]` | #2049, #2069, #2093, #2199, #2208, #2209, #2216 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2071 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #1957, #2092, #2106, #2212 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #1962 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #1981, #1992, #2037 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #1972 `Al <- (Ca<=2, ID<=7, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #1963, #1973, #1982, #2038, #2159, #2164, #2189, #2196, #2203 | sbilanciata × 5; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2079 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #1964, #2101, #2168, #2191, #2192, #2210 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1965 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #2165, #2193 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #1969 `Al <- (Ca<=2, ID<=4, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #2163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1971 `Al <- (Ca<=2, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #2167, #2187, #2202 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #1978 `Al <- (K<=0, Na<=0, Si<=0.7, Type<=0) [RHS<=0.7]` | #2082, #2091 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #1983 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.1, Type<=2) [RHS<=0.7]` | #2032, #2175 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #1984 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0) [RHS<=0.7]` | #2215 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #1990 `Al <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.7]` | #2006 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2041 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.9, Na<=0.3) [RHS<=0.7]` | #1993, #2020, #2161 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #2153 `Al <- (ID<=8, K<=0.3, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #1994, #2022 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1995 `Al <- (ID<=1, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.7]` | #2052, #2058, #2097, #2135, #2147, #2156, #2227 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1996 `Al <- (ID<=2, K<=0.3, Si<=0.1, Type<=0) [RHS<=0.7]` | #2060, #2111 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2002 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.1) [RHS<=0.7]` | #2222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2100 `Al <- (ID<=1, K<=0.3, Na<=0.5, Si<=0.6) [RHS<=0.7]` | #2014, #2155 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2074 `Al <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #2017, #2103, #2107, #2213 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2113 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #2018, #2086 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2095 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #2021, #2154, #2170 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #2109 `Al <- (ID<=4, K<=0.9, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #2024, #2073, #2195, #2211 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #2029 `Al <- (Ca<=0, K<=0.3, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=0.7]` | #2128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2190 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #2039, #2143 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2118 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #2054, #2148, #2169, #2194 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #2056 `Al <- (ID<=1, K<=0.9, Na<=0.2) [RHS<=0.7]` | #2061, #2114, #2221 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2066 `Al <- (Ca<=0, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.7]` | #2062, #2129, #2131, #2176 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #2133 `Al <- (Ba<=0, ID<=9, K<=0.5, Na<=0, Type<=0) [RHS<=0.7]` | #2064, #2134, #2145, #2146, #2218 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2072 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #2108, #2110, #2214 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #2188 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #2144 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2150 `Al <- (Ba<=1, ID<=2, Mg<=0.2, Si<=0.1, Type<=0) [RHS<=0.7]` | #2166, #2201 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2232 `Al <- (Ba<=0, K<=0, Mg<=0.1, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.6]` | #2306, #2394, #2434 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2296 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #2233, #2236, #2317, #2458, #2468, #2469, #2472, #2539 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #2448 `Al <- (Ba<=0, Na<=0.2, Si<=0, Type<=0) [RHS<=0.6]` | #2235, #2291, #2294, #2333, #2335, #2341 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #2366 `Al <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.6]` | #2237, #2238, #2240, #2246, #2247, #2248, #2255, #2257, #2269, #2275, #2276, #2278, #2279, #2292, #2311, #2319, #2322, #2324, #2327, #2330, #2338, #2342, #2351, #2358, #2359, #2360, #2362, #2372, #2375, #2380, #2386, #2397, #2403, #2411, #2413, #2415, #2428, #2429, #2432, #2441, #2447, #2450, #2451, #2452, #2453, #2454, #2455, #2507, #2531, #2532, #2544, #2546 | condizione ridondante × 51; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2290 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #2239 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2254 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.6]` | #2259, #2286 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2367 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #2256, #2258, #2280, #2287, #2288, #2370, #2408, #2467, #2484, #2510 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2262 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #2310, #2399, #2420, #2542 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2298 `Al <- (ID<=1, K<=0, Si<=0.3, Type<=0) [RHS<=0.6]` | #2263, #2313, #2318, #2373, #2421, #2466 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2266 `Al <- (Ba<=0, Fe<=0, ID<=1, Si<=0.1, Type<=0) [RHS<=0.6]` | #2437, #2525 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2284 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #2267, #2402, #2456, #2481 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2404 `Al <- (ID<=5, K<=0.4, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #2268, #2391, #2482 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #2271 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #2460, #2489 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2283 `Al <- (Ba<=0, ID<=5, K<=0.4, Na<=0) [RHS<=0.6]` | #2357, #2361, #2363, #2379, #2406, #2423, #2449, #2465, #2509, #2517, #2518, #2527 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.6 | #2297 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #2314, #2475, #2502, #2538 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2392 `Al <- (Ba<=0, ID<=7, K<=0, Mg<=0.9, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #2305, #2393, #2433 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2308 `Al <- (Ba<=0, ID<=8, K<=0, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #2329, #2355 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2520 `Al <- (Ba<=0, ID<=1, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #2312 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2504 `Al <- (Ba<=0, ID<=6, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #2315, #2316, #2328, #2348, #2354, #2356, #2443, #2529 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #2332 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #2345, #2395, #2396, #2439, #2445, #2483, #2495, #2505, #2514 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.6 | #2337 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #2474, #2541 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2339 `Al <- (Ba<=0, Ca<=0, Mg<=0.1, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #2431 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2344 `Al <- (Ba<=0, Ca<=0, Mg<=0.1, Na<=0.2, Si<=0.3, Type<=0) [RHS<=0.6]` | #2430 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2496 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #2346, #2440 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2511 `Al <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #2347, #2442 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2498 `Al <- (Ba<=0, ID<=9, Mg<=0, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #2349, #2398, #2444, #2506, #2508 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2500 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #2350, #2446, #2513 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2353 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #2389 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2368 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #2409, #2512 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2381 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #2519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2382 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #2407, #2521 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2436 `Al <- (Ba<=0, Fe<=0, ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #2524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2492 `Al <- (Ba<=0, ID<=9, Mg<=0.9, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #2503 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2526 `Al <- (Ba<=0, Ca<=1, ID<=9, K<=0, Na<=0.2, Type<=0) [RHS<=0.6]` | #2528 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2630 `Al <- (Ba<=0, Mg<=0.1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.5]` | #2548, #2551, #2642 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #2631 `Al <- (Ba<=0, Mg<=0.7, Na<=0.1, Si<=0, Type<=0) [RHS<=0.5]` | #2550 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2658 `Al <- (ID<=1, K<=0, Na<=0.3) [RHS<=0.5]` | #2554, #2557, #2561, #2563, #2569, #2573, #2574, #2579, #2582, #2583, #2589, #2599, #2600, #2603, #2607, #2610, #2614, #2616, #2618, #2621, #2623, #2626, #2628, #2629, #2632, #2646, #2650, #2653, #2654, #2655, #2659, #2665, #2671, #2676, #2687, #2689, #2699, #2701, #2718, #2721, #2723, #2727, #2729, #2734, #2745, #2751, #2754, #2756, #2757, #2774, #2776, #2777, #2778 | condizione ridondante × 51; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #2572 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #2576, #2577, #2587, #2590, #2609, #2651, #2717, #2722, #2732, #2738, #2744 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #2575 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #2740 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2580 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.2, Si<=0.1) [RHS<=0.5]` | #2624, #2674, #2702, #2743, #2783 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2588 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0, Si<=0.5) [RHS<=0.5]` | #2652, #2656, #2700, #2719, #2741, #2755 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2613 `Al <- (ID<=2, K<=0, Si<=0.1, Type<=0) [RHS<=0.5]` | #2620, #2660, #2683, #2684, #2695, #2696, #2698, #2707, #2763, #2784 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #2678 `Al <- (ID<=1, K<=0, Na<=0.9, Si<=0.3) [RHS<=0.5]` | #2622, #2625, #2657, #2692, #2706, #2731, #2782 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2644 `Al <- (Ba<=0, Ca<=0, Mg<=0.1, Na<=0.2, Si<=0.1, Type<=0) [RHS<=0.5]` | #2712 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2649 `Al <- (Ba<=0, ID<=9, Mg<=0.1, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.5]` | #2709 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2662 `Al <- (Ba<=0, Ca<=2, ID<=9, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.5]` | #2769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2704 `Al <- (Ba<=0, ID<=1, K<=0.2, Mg<=0, Si<=0.6) [RHS<=0.5]` | #2762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2737 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=0.9, Si<=0.4) [RHS<=0.5]` | #2705, #2781 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #2720 `Al <- (ID<=5, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #2758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2748 `Al <- (Ba<=0, ID<=4, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.5]` | #2749 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2768 `Al <- (Ba<=0, ID<=1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #2761 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2770 `Al <- (Ba<=0, ID<=9, K<=0, Mg<=0.9, Na<=0.1, Type<=0) [RHS<=0.5]` | #2775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #2793 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #2794, #2882, #2883, #2906, #2907, #2911 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 0.4 | #2809 `Al <- (Ba<=0, ID<=5, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.4]` | #2836, #2841, #2873, #2914 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #2810 `Al <- (Ba<=0, ID<=2, Mg<=0, Na<=0.2) [RHS<=0.4]` | #2830, #2834, #2835, #2838, #2839, #2840, #2844, #2876, #2904, #2923, #2930 | condizione ridondante × 11 |
| RHS=Al, soglia 0.4 | #2815 `Al <- (Ca<=2, ID<=1, K<=0, Mg<=0.1, Si<=0.2) [RHS<=0.4]` | #2842, #2895 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #2867 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0, Mg<=0.1, Si<=0.6) [RHS<=0.4]` | #2872, #2874, #2935 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #2912 `Al <- (Ba<=0, ID<=9, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #2868 | condizione ridondante × 1 |
| RHS=Al, soglia 0.3 | #2937 `Al <- (ID<=2, K<=0, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.3]` | #2969, #2976 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #2945 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #2972, #2980 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #2954 `Al <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.3]` | #2985, #3004, #3007 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.3 | #2962 `Al <- (Ba<=0, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.3]` | #2955, #2956, #2964, #2982, #3000, #3002, #3006 | condizione ridondante × 7 |
| RHS=Al, soglia 0.2 | #3045 `Al <- (Ba<=0, ID<=1, Mg<=0, Na<=0.1, Si<=0.4) [RHS<=0.2]` | #3029, #3064, #3065, #3068, #3069, #3076 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3341 `Si <- (Ca<=0, ID<=2, Na<=0.3) [RHS<=0.9]` | #3096, #3102, #3146, #3150, #3151, #3153, #3176, #3181, #3185, #3186, #3235, #3281, #3282, #3283, #3287, #3289, #3316, #3320, #3326, #3327 | condizione ridondante × 20 |
| RHS=Si, soglia 0.9 | #3294 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #3100, #3106, #3107, #3112, #3123, #3124, #3267, #3269 | condizione ridondante × 8 |
| RHS=Si, soglia 0.9 | #3101 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.3) [RHS<=0.9]` | #3115, #3121 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3296 `Si <- (ID<=1, K<=0, Na<=0.2) [RHS<=0.9]` | #3103, #3108, #3109, #3110, #3111, #3113, #3114, #3116, #3117, #3118, #3119, #3120, #3122, #3126, #3137, #3147, #3161, #3165, #3178, #3184, #3190, #3192, #3205, #3214, #3215, #3216, #3217, #3221, #3226, #3237, #3238, #3239, #3244, #3251, #3254, #3259, #3261, #3274, #3304 | condizione ridondante × 39 |
| RHS=Si, soglia 0.9 | #3293 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #3125 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3136 `Si <- (Al<=0.1, Ca<=4, ID<=3, K<=0, Mg<=0.3) [RHS<=0.9]` | #3210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3140 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #3193, #3194, #3229, #3248, #3249, #3278, #3291, #3310, #3311 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #3173 `Si <- (Al<=0.1, Ca<=0, ID<=8, K<=0.3, Na<=0.5) [RHS<=0.9]` | #3142, #3152, #3155, #3159, #3160 | condizione ridondante × 5 |
| RHS=Si, soglia 0.9 | #3143 `Si <- (Al<=0.2, Ca<=0, ID<=9, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=0.9]` | #3300, #3301 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3145 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #3149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3180 `Si <- (Al<=0.2, Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=0.9]` | #3148, #3183, #3213 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3172 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #3154, #3208 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #3265 `Si <- (Al<=0, ID<=5, Mg<=0.5, Na<=0.7) [RHS<=0.9]` | #3171, #3189, #3207, #3223, #3268, #3323 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3179 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #3218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3264 `Si <- (Al<=0.2, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=0.9]` | #3222 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3241 `Si <- (K<=0, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #3245, #3252, #3257, #3260, #3262, #3303, #3330 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #3263 `Si <- (Al<=0.2, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=0.9]` | #3340 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3450 `Si <- (K<=0, Mg<=0, Na<=0.1) [RHS<=0.8]` | #3352, #3362, #3363, #3370, #3372, #3390, #3396, #3397, #3398, #3401, #3422, #3428, #3440, #3457, #3463, #3470, #3481, #3482, #3484, #3486, #3487, #3488, #3492, #3493, #3495, #3506, #3508, #3531, #3540, #3541, #3543, #3544, #3545, #3546, #3547, #3551, #3552, #3554, #3557, #3558, #3560, #3561, #3562, #3564, #3570, #3584, #3587, #3589, #3599, #3600, #3606, #3611 | condizione ridondante × 51; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3532 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #3354, #3366, #3404, #3491, #3533, #3632, #3634 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #3364 `Si <- (Ca<=1, ID<=9, Mg<=0.9, Na<=0) [RHS<=0.8]` | #3374, #3439, #3539, #3602 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3369 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3371 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #3607 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3423 `Si <- (Al<=0.1, Ca<=0, ID<=4, K<=0.3, Na<=0.5) [RHS<=0.8]` | #3380, #3382, #3386, #3435 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3424 `Si <- (Al<=0.1, Ca<=0, ID<=7, K<=0.1, Na<=0.3) [RHS<=0.8]` | #3381, #3519, #3613 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3415 `Si <- (Ba<=0, K<=0, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.8]` | #3388, #3625 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3391 `Si <- (Al<=0.7, Ba<=0, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3453, #3485, #3591 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3392 `Si <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #3454, #3456, #3483, #3592 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3394 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3399, #3530 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #3403 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #3417, #3538, #3559, #3596 | condizione ridondante × 4 |
| RHS=Si, soglia 0.8 | #3500 `Si <- (Al<=0, ID<=6, Mg<=0.5, Na<=0.6) [RHS<=0.8]` | #3418, #3427, #3434, #3460, #3471, #3505, #3507, #3619, #3622, #3626 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #3499 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3429, #3462, #3618 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #3465 `Si <- (Al<=0.1, ID<=4, K<=0.1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #3430, #3469 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3432 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0, Na<=0.6) [RHS<=0.8]` | #3466, #3542, #3586 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3480 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #3548 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3489 `Si <- (Ba<=0, ID<=3, K<=0.2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #3563 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3490 `Si <- (Ba<=0, ID<=8, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #3549 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3496 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #3631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3501 `Si <- (Al<=0.2, ID<=8, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #3621, #3627 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3511 `Si <- (Al<=0.1, K<=0, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.8]` | #3550, #3597 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3529 `Si <- (Al<=0.1, Ba<=0, Ca<=0, ID<=3, Na<=0.5) [RHS<=0.8]` | #3566, #3568, #3569, #3571 | condizione ridondante × 4 |
| RHS=Si, soglia 0.7 | #3636 `Si <- (ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #3638, #3642, #3645, #3646, #3647, #3648, #3649, #3650, #3651, #3652, #3653, #3655, #3658, #3666, #3667, #3670, #3672, #3673, #3674, #3680, #3681, #3682, #3683, #3684, #3685, #3686, #3690, #3691, #3692, #3694, #3700, #3701, #3702, #3703, #3704, #3706, #3707, #3708 | condizione ridondante × 38 |
| RHS=Si, soglia 0.7 | #3671 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #3689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #3699 `Si <- (Al<=0.1, Ca<=0, ID<=1, Na<=0.5) [RHS<=0.7]` | #3696 | condizione ridondante × 1 |
| RHS=Si, soglia 0.6 | #3717 `Si <- (ID<=2, Mg<=0, Na<=0.1) [RHS<=0.6]` | #3719, #3720, #3723, #3729, #3732, #3740, #3741, #3742, #3752, #3753, #3755 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.6 | #3725 `Si <- (Ca<=1, ID<=1, K<=0.1, Na<=0.1) [RHS<=0.6]` | #3730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #3745 `Si <- (Al<=0.7, ID<=9, K<=0.3, Mg<=0.2, Na<=0) [RHS<=0.6]` | #3747, #3761, #3763 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.6 | #3756 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.6]` | #3758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #3782 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #3772, #3773, #3774, #3781, #3783, #3787, #3788, #3794, #3796, #3797, #3798, #3806, #3808, #3809, #3810, #3811, #3812, #3815, #3816, #3817, #3828, #3829, #3837, #3839 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.5 | #3804 `Si <- (Al<=0.3, ID<=1, K<=0.1, Mg<=0.9, Na<=0.1) [RHS<=0.5]` | #3792 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3980 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #3930, #3936, #3937, #3938, #3939, #3946, #3950, #3951, #3955, #3958, #3965, #3966, #3967, #3969, #3975, #3976, #3978, #3986, #3987, #3990, #3991, #3998, #3999, #4018, #4020, #4029 | condizione ridondante × 26 |
| RHS=K, soglia 0.9 | #3983 `K <- (Ca<=1, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=0.9]` | #3931, #4023, #4024, #4026 | sbilanciata × 4 |
| RHS=K, soglia 0.9 | #3979 `K <- (Ca<=1, Mg<=0.9, Na<=0.9, Type<=1) [RHS<=0.9]` | #3940, #3942, #3952, #3994 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #3960 `K <- (Al<=0.9, Ca<=1, Mg<=0.9, Si<=0.5) [RHS<=0.9]` | #3941, #3949, #3963, #3997, #4000, #4004, #4007, #4010, #4011, #4017, #4019 | sbilanciata × 10; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3984 `K <- (Al<=0.5, Ca<=0, Mg<=0.9, Type<=0) [RHS<=0.9]` | #3944, #3945, #4016 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3982 `K <- (Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=0.9]` | #3947, #4028 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3956 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #3953, #3977, #3989, #3992, #3993 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.9 | #3964 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Si<=0.9) [RHS<=0.9]` | #3954, #3959, #3974, #4002, #4008, #4009, #4013, #4014 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #3962 `K <- (Ca<=0, Si<=0.9) [RHS<=0.9]` | #3968, #3981, #3996 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #3995 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #3971 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3985 `K <- (Al<=0.4, Ca<=1, Mg<=0.9, Type<=0) [RHS<=0.9]` | #4001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3988 `K <- (Al<=0.5, Ca<=0, Mg<=0.7) [RHS<=0.9]` | #4015 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #4005 `K <- (Al<=0.9, Ca<=1, Si<=0.4, Type<=4) [RHS<=0.9]` | #4012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #4006 `K <- (Al<=0.5, Ca<=5, Si<=0, Type<=4) [RHS<=0.9]` | #4027 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4033 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.3) [RHS<=0.8]` | #4049, #4158 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4036 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #4034, #4050, #4124, #4125, #4161 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4241 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #4035, #4055, #4107, #4116, #4186, #4243 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4063 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.2) [RHS<=0.8]` | #4037, #4047, #4057, #4114, #4120, #4148, #4160, #4162, #4189 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4150 `K <- (Ca<=1, Mg<=0.9, Si<=0.3) [RHS<=0.8]` | #4038, #4165, #4166, #4177, #4240, #4250 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #4145 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.9) [RHS<=0.8]` | #4039, #4062, #4112, #4113, #4121, #4147, #4155, #4180, #4185, #4190, #4224, #4226 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4233 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #4040, #4099, #4254 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4041 `K <- (Ba<=0, ID<=9, Mg<=0.9, Si<=0.9) [RHS<=0.8]` | #4129, #4171, #4198, #4218, #4220, #4270 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4197 `K <- (Al<=0.4, Ca<=1, Mg<=0.5, Type<=0) [RHS<=0.8]` | #4043, #4151, #4210 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4283 `K <- (Ca<=1, ID<=9, Na<=0.8) [RHS<=0.8]` | #4044, #4087, #4103, #4259, #4284 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4135 `K <- (Ba<=0, Na<=0.7, Si<=0.1, Type<=3) [RHS<=0.8]` | #4045, #4084, #4134, #4207 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4046 `K <- (Al<=0.9, Ba<=0, Si<=0) [RHS<=0.8]` | #4208, #4237 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4169 `K <- (Al<=0.1, Ca<=1, Na<=0.8, Type<=4) [RHS<=0.8]` | #4048, #4053, #4247 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4194 `K <- (Ca<=1, Mg<=0.9, Na<=0.5) [RHS<=0.8]` | #4051, #4056, #4118, #4159, #4182, #4187, #4235, #4255 | condizione ridondante × 8 |
| RHS=K, soglia 0.8 | #4078 `K <- (Al<=0, Ca<=1, Si<=0.9) [RHS<=0.8]` | #4054, #4098, #4170 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4229 `K <- (Ca<=1, Na<=0.5, Type<=0) [RHS<=0.8]` | #4058, #4079, #4080, #4083, #4152, #4172 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #4060 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #4242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4196 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #4061, #4082, #4095, #4117, #4157, #4167, #4175, #4176, #4178, #4179, #4181, #4192, #4206, #4251, #4260, #4274 | condizione ridondante × 16 |
| RHS=K, soglia 0.8 | #4064 `K <- (Al<=0.9, Ba<=0, ID<=9, Na<=0.1) [RHS<=0.8]` | #4278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4065 `K <- (Ca<=2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4097, #4101, #4130, #4156, #4202, #4275, #4276 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4138 `K <- (Al<=0.7, Ca<=1, Mg<=0.5, Si<=0.5) [RHS<=0.8]` | #4066, #4163, #4174 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4193 `K <- (Ca<=1, Mg<=0.5, Na<=0.9, Type<=1) [RHS<=0.8]` | #4068, #4069, #4115, #4173, #4225, #4228 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #4091 `K <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.8]` | #4070, #4269 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4221 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #4071, #4089, #4111, #4137, #4257, #4266 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4073 `K <- (Ba<=0, ID<=4, Si<=0.7) [RHS<=0.8]` | #4256, #4263 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4074 `K <- (Ba<=0, ID<=2, Si<=0.9) [RHS<=0.8]` | #4204 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4075 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #4081 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4076 `K <- (Al<=0.5, Ca<=2, Si<=0) [RHS<=0.8]` | #4236, #4239 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4077 `K <- (Al<=0.2, Ca<=1, Si<=0.6) [RHS<=0.8]` | #4164, #4168, #4231, #4238, #4249 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #4088 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=0.9) [RHS<=0.8]` | #4086, #4246 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4268 `K <- (Al<=0.4, Ca<=1, ID<=9, Mg<=0.9) [RHS<=0.8]` | #4090, #4140, #4144, #4212, #4219 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4093 `K <- (Ba<=0, Ca<=2, ID<=8, Na<=0.9) [RHS<=0.8]` | #4092, #4136, #4153, #4211, #4245 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4096 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #4127, #4133, #4143 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4102 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4100, #4142, #4244 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4119 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.5, Type<=4) [RHS<=0.8]` | #4108, #4154, #4188 | sbilanciata × 3 |
| RHS=K, soglia 0.8 | #4109 `K <- (Ca<=0, ID<=9, Si<=0.9) [RHS<=0.8]` | #4215, #4222, #4258, #4264 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4123 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.5, Type<=4) [RHS<=0.8]` | #4191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4126 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #4131, #4141, #4234, #4281 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.8 | #4139 `K <- (Al<=0.3, Ca<=1, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #4183 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4273 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #4184, #4227 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4195 `K <- (Ca<=0, Mg<=0.5, Na<=0.9) [RHS<=0.8]` | #4209, #4252, #4253 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4199 `K <- (Al<=0.9, Ba<=0, Na<=0.1, Si<=0.9, Type<=3) [RHS<=0.8]` | #4200 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4271 `K <- (Ba<=0, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=0.8]` | #4201, #4272 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4205 `K <- (Al<=0.8, Ba<=0, ID<=4, Si<=0.9) [RHS<=0.8]` | #4279 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4213 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #4265 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4217 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #4267 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4261 `K <- (Ba<=2, Ca<=1, Si<=0.3) [RHS<=0.8]` | #4232, #4262 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4285 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.9) [RHS<=0.7]` | #4333, #4452, #4572 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4309 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #4286, #4334 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4288 `K <- (Al<=0.9, Ca<=1, Fe<=0, ID<=9, Si<=0.4) [RHS<=0.7]` | #4489 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4472 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #4289, #4435 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4426 `K <- (Ca<=2, ID<=9, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #4290, #4291, #4412, #4413, #4500, #4513, #4520, #4521, #4653 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #4427 `K <- (Ca<=2, ID<=9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #4292, #4293, #4414, #4416, #4417, #4419, #4459, #4501, #4516, #4519, #4553, #4654 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4314 `K <- (Ca<=1, ID<=4, Mg<=0.7, Na<=0.9) [RHS<=0.7]` | #4295, #4586, #4697, #4725 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4296 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #4316, #4430, #4506, #4507, #4549, #4578, #4652, #4659, #4682, #4698, #4712 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4381 `K <- (Al<=0.9, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.7]` | #4297, #4318, #4658, #4711 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4364 `K <- (Ba<=0, ID<=9, Si<=0.1) [RHS<=0.7]` | #4298, #4445, #4598 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4344 `K <- (Ca<=1, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=0.7]` | #4299, #4349, #4433, #4474, #4562, #4646, #4660, #4692 | condizione ridondante × 5; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4636 `K <- (Al<=0.2, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.7]` | #4300, #4395, #4434, #4630, #4673 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4647 `K <- (Ca<=1, Na<=0.5, Si<=0.4, Type<=4) [RHS<=0.7]` | #4301, #4350, #4397, #4529, #4571, #4663, #4693 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4317 `K <- (Al<=0.9, Ba<=0, ID<=8, Mg<=0.2, Type<=0) [RHS<=0.7]` | #4302, #4319, #4374, #4470, #4577, #4602 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4543 `K <- (Al<=0.2, Ca<=1, ID<=9, Si<=0.5) [RHS<=0.7]` | #4303, #4386, #4415, #4431, #4545, #4615, #4622, #4623, #4707 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4425 `K <- (Ca<=1, ID<=9, Na<=0.9, Si<=0.4) [RHS<=0.7]` | #4304, #4429, #4469, #4514, #4655, #4657 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4305 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #4376 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4306 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Type<=0) [RHS<=0.7]` | #4328, #4540, #4550, #4589, #4633, #4637 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4620 `K <- (Al<=0.4, Ca<=0, ID<=6) [RHS<=0.7]` | #4310, #4311, #4312, #4313, #4315, #4322, #4353, #4373, #4375, #4392, #4422, #4447, #4467, #4468, #4486, #4490, #4492, #4530, #4542, #4551, #4580, #4588, #4614, #4696, #4708, #4709, #4710, #4723, #4730, #4731 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4608 `K <- (Ba<=0, Na<=0.8, Si<=0) [RHS<=0.7]` | #4320, #4667, #4681, #4694 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4325 `K <- (Al<=0.4, Ba<=0, Si<=0.1) [RHS<=0.7]` | #4321, #4631, #4714 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4324 `K <- (Al<=0.6, Ba<=0, Si<=0) [RHS<=0.7]` | #4343, #4362, #4401, #4461, #4481, #4632, #4634, #4642, #4644, #4668, #4718, #4722, #4734, #4735 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.7 | #4326 `K <- (Al<=0.9, Ba<=0, ID<=4, Na<=0.9, Si<=0.9) [RHS<=0.7]` | #4502, #4534 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4645 `K <- (Al<=0.1, Ca<=1, Si<=0.9, Type<=0) [RHS<=0.7]` | #4327, #4332 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4358 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #4330, #4678 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4394 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #4331 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4369 `K <- (Ba<=0, Mg<=0.5, Na<=0.9, Si<=0.4, Type<=0) [RHS<=0.7]` | #4336, #4509, #4590, #4604 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4582 `K <- (Al<=0.1, Ca<=1, Fe<=0, Si<=0.6) [RHS<=0.7]` | #4338, #4684, #4688 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4339 `K <- (Al<=0.2, Ca<=1, Fe<=0, Si<=0.7, Type<=4) [RHS<=0.7]` | #4625, #4685, #4686, #4690 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4341 `K <- (Al<=0.5, Ca<=1, Fe<=0, Si<=0.3, Type<=4) [RHS<=0.7]` | #4372, #4617, #4626, #4627, #4687, #4689, #4691 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4345 `K <- (Ca<=1, Mg<=0.2, Na<=0.9, Si<=0.5) [RHS<=0.7]` | #4573 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4557 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #4346, #4366, #4499, #4570, #4575 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4347 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #4365, #4390, #4565, #4574, #4576, #4607, #4664, #4716 | condizione ridondante × 8 |
| RHS=K, soglia 0.7 | #4359 `K <- (Al<=0.2, Ca<=0, Si<=0.9) [RHS<=0.7]` | #4348, #4400, #4402, #4403, #4554, #4700, #4719 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4385 `K <- (Al<=0.9, Ba<=0, ID<=3, Mg<=0.7) [RHS<=0.7]` | #4354, #4449, #4453, #4488 | sbilanciata × 4 |
| RHS=K, soglia 0.7 | #4487 `K <- (Ba<=0, Ca<=1, ID<=4, Type<=0) [RHS<=0.7]` | #4355, #4448 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4454 `K <- (Al<=0.9, Ba<=0, Fe<=0, ID<=2) [RHS<=0.7]` | #4356, #4450, #4706 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4357 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #4398, #4399, #4471, #4611, #4635, #4672, #4677 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4363 `K <- (Ba<=0, ID<=1, Si<=0.9) [RHS<=0.7]` | #4446, #4619 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4641 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #4367, #4378, #4601, #4629, #4643 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4368 `K <- (Ba<=0, Mg<=0.9, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #4377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4587 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #4370, #4421, #4526, #4548, #4559, #4606, #4640, #4656, #4676 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4528 `K <- (Ba<=0, Mg<=0.6, Na<=0.6, Si<=0.1) [RHS<=0.7]` | #4371, #4465, #4466, #4480, #4662, #4665, #4666 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #4379 `K <- (Ba<=0, Ca<=3, Na<=0.9, Si<=0.2, Type<=0) [RHS<=0.7]` | #4532, #4605 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4541 `K <- (Al<=0.4, Ca<=1, ID<=6, Si<=0.9) [RHS<=0.7]` | #4384, #4621 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4729 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #4387, #4410, #4505 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4388 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.8) [RHS<=0.7]` | #4473, #4612 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4389 `K <- (Al<=0.9, Ba<=0, Fe<=0, ID<=4, Na<=0.9) [RHS<=0.7]` | #4444, #4517 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4391 `K <- (Al<=0.9, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.7]` | #4442, #4443 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4561 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #4404, #4439, #4495, #4496, #4564, #4569, #4600, #4638, #4674 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4405 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #4418 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4717 `K <- (Al<=0.1, Mg<=0.9, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #4406, #4437 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4721 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #4407 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4411 `K <- (Al<=0.2, Ca<=3, ID<=9, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #4515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4424 `K <- (Ca<=1, ID<=6, Na<=0.9, Si<=0.5) [RHS<=0.7]` | #4508, #4650 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4610 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #4432, #4455, #4479, #4494, #4563, #4568, #4581, #4603, #4699 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #4438 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #4566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4485 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #4440, #4671 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4458 `K <- (Al<=0.8, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.7]` | #4483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4476 `K <- (Al<=0.4, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.7]` | #4464 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4648 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #4475 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4484 `K <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=3) [RHS<=0.7]` | #4477, #4478, #4661 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4482 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.7]` | #4503 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4491 `K <- (Ca<=1, Fe<=0, ID<=3, Mg<=0.9, Na<=0.9) [RHS<=0.7]` | #4493 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4558 `K <- (Al<=0.4, Ba<=0, Mg<=0.9, Si<=0.2) [RHS<=0.7]` | #4497, #4525, #4591, #4592, #4593, #4595, #4639, #4675 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4547 `K <- (Ca<=0, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #4498, #4552, #4584, #4609, #4683, #4701, #4732 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4511 `K <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #4651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4512 `K <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.4, Si<=0.8) [RHS<=0.7]` | #4616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4518 `K <- (Ba<=0, Ca<=3, Fe<=0, ID<=2, Na<=0.4) [RHS<=0.7]` | #4613 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4524 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4) [RHS<=0.7]` | #4567 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4539 `K <- (Ba<=0, ID<=2, Si<=0.9, Type<=0) [RHS<=0.7]` | #4533, #4724 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4544 `K <- (Al<=0.4, Ca<=1, ID<=9, Si<=0.2) [RHS<=0.7]` | #4726 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4560 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #4679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4597 `K <- (Al<=0.4, Ba<=0, ID<=7, Si<=0.2) [RHS<=0.7]` | #4713, #4715 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4703 `K <- (Ba<=1, Ca<=2, Si<=0) [RHS<=0.7]` | #4649, #4680, #4695 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4702 `K <- (Ba<=2, Ca<=1, Si<=0.1) [RHS<=0.7]` | #4704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5161 `K <- (Ca<=0, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #4736, #4795, #4797, #4798, #4802, #4805, #4813, #4848, #4867, #4872, #4873, #4896, #4898, #4923, #4937, #4938, #5017, #5047, #5078, #5112, #5166, #5167, #5242, #5243, #5248, #5249, #5252, #5280, #5288, #5299, #5355, #5373, #5374, #5382, #5383, #5392, #5406, #5407, #5414, #5493, #5498 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #4739 `K <- (Al<=0, ID<=9, Na<=0.1) [RHS<=0.6]` | #4843, #5202, #5333 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4741 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #4839, #4840, #4942 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5006 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4742 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5452 `K <- (Ca<=1, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4743, #5159, #5187, #5190, #5191, #5349 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #5495 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #4744, #4775, #4869, #5085, #5285, #5369 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #4885 `K <- (Ba<=0, Mg<=0.2, Na<=0.9, Si<=0.8, Type<=0) [RHS<=0.6]` | #4745, #4748, #5019, #5086, #5220, #5221, #5238, #5267, #5304, #5305, #5306, #5342, #5370 | sbilanciata × 8; condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #4886 `K <- (Ba<=0, Mg<=0.4, Na<=0.9, Si<=0.4, Type<=0) [RHS<=0.6]` | #4746, #4811, #5091, #5103, #5268 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4747 `K <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #5050, #5229 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5271 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Si<=0.9, Type<=0) [RHS<=0.6]` | #4749, #4862, #4897, #4922, #5018, #5049, #5307 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5387 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #4750, #4752, #5053, #5054, #5089, #5225, #5228, #5371, #5428, #5429 | condizione ridondante × 10 |
| RHS=K, soglia 0.6 | #5219 `K <- (Al<=0.9, Ba<=0, ID<=5, Mg<=0.9, Na<=0.8) [RHS<=0.6]` | #4751, #5335, #5341 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5384 `K <- (Ca<=1, ID<=6, Mg<=0.4, Si<=0.5) [RHS<=0.6]` | #4753, #4776, #5090 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4999 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #4754, #4974, #5105, #5118, #5122, #5338 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4777 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #4755, #4985, #5339, #5385, #5417 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4760 `K <- (Al<=0.2, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4757, #4841, #4969, #5296, #5297 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5071 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #4758, #4765, #4842, #4905, #4971, #5029, #5119, #5120, #5477 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4759 `K <- (Al<=0.5, ID<=5, Mg<=0.9, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4968 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5137 `K <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4761, #4762, #4768, #4930, #4972, #4975, #5098, #5216 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #4764 `K <- (Al<=0.8, ID<=9, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #4977, #5102, #5218 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4766 `K <- (Al<=0.5, ID<=9, Mg<=0.9, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #5055, #5100 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5056 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #4770, #4791, #4816, #4817, #4948, #5003, #5164, #5200, #5247, #5279, #5315, #5316, #5357, #5391 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4771 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #4792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4772 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Na<=0.3) [RHS<=0.6]` | #4820, #4824, #4951, #5393 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4784 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #4773, #4827, #4829, #4952, #5145, #5170, #5207, #5239, #5329, #5351, #5451 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.6 | #5148 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #4774, #5397 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4778 `K <- (Ba<=0, ID<=9, Mg<=0.4, Si<=0.1) [RHS<=0.6]` | #5419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4787 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #4957, #5454, #5473 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4788 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #4955 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4793 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #4918, #5250 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4796 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #4964, #5499 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4799 `K <- (Ca<=1, ID<=4, Mg<=0.9, Na<=0.8) [RHS<=0.6]` | #4800, #4870, #5097, #5282, #5283, #5375 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5416 `K <- (Al<=0.7, Ca<=1, ID<=3, Mg<=0.3) [RHS<=0.6]` | #4801, #4924, #4931, #4989 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4803 `K <- (Ca<=1, ID<=6, Mg<=0.9, Na<=0.1) [RHS<=0.6]` | #4927, #5231 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4804 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #5233 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4806 `K <- (Ca<=2, ID<=3, Mg<=0.9, Na<=0.4) [RHS<=0.6]` | #4932, #4995 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4917 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #4807, #5168 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4845 `K <- (Al<=0.1, Si<=0, Type<=3) [RHS<=0.6]` | #4809, #4852, #4868, #4891, #4900, #4949, #4962, #5033, #5143, #5155, #5158, #5160, #5196, #5245, #5311, #5313, #5318, #5319, #5324, #5368, #5377, #5378, #5379, #5380, #5381, #5420, #5421, #5422, #5450 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #4810 `K <- (Al<=0.7, Ba<=0, Si<=0, Type<=2) [RHS<=0.6]` | #4902, #4904, #5072, #5258, #5323, #5424 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #5300 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #4815, #5309 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4947 `K <- (Al<=0.1, Ca<=1, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #4819, #4823, #4950, #5005 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4822 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.2, Type<=3) [RHS<=0.6]` | #5004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5241 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #4828 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4831 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #4832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5035 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #4833 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4835 `K <- (Al<=0.9, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #4836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4837 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #4936, #5116, #5126 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4850 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #5142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4851 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #5358, #5443 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4853 `K <- (Ca<=1, Mg<=0.2, Na<=0.5, Si<=0.9) [RHS<=0.6]` | #5146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4854 `K <- (Ca<=1, Mg<=0, Na<=0.9, Si<=0.5) [RHS<=0.6]` | #5082, #5205 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4855 `K <- (Ca<=2, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #5149, #5457 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4856 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #4889, #5041, #5042, #5043, #5345, #5346, #5359, #5445 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #5278 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4857, #4954, #5030, #5062, #5326, #5353 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #5453 `K <- (Ca<=2, Na<=0, Si<=0.4) [RHS<=0.6]` | #4859, #5077 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4861 `K <- (Al<=0.8, Ca<=1, Mg<=0.4, Si<=0.4, Type<=3) [RHS<=0.6]` | #5171, #5273, #5431 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #5430 `K <- (Al<=0.9, Ca<=1, ID<=8, Mg<=0.2, Na<=0.9) [RHS<=0.6]` | #4863, #5048, #5051, #5217 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #4865 `K <- (Al<=0.9, Ca<=1, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #4864, #5360 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4871 `K <- (Ba<=0, Ca<=4, ID<=1, Mg<=0.4) [RHS<=0.6]` | #4913, #5284, #5408, #5490 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4879 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #5014, #5265 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4880 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #5015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5157 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #4883, #4906, #5186, #5189 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5144 `K <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.8) [RHS<=0.6]` | #4887, #5174, #5204, #5206 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4888 `K <- (Ba<=1, Mg<=0.9, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #4979, #4981, #5366 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4890 `K <- (Ba<=0, Mg<=0.9, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #5099 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4958 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #4892, #5352 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4893 `K <- (Ba<=1, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #5365, #5367 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5141 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #4895, #5044, #5060, #5068, #5181, #5327, #5347, #5362, #5363, #5441 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5069 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #4901, #5059, #5254, #5264 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5322 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #4903, #4991 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4908 `K <- (Al<=0.5, ID<=3, Mg<=0.9, Na<=0.4) [RHS<=0.6]` | #4909, #4970 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4911 `K <- (Al<=0.8, ID<=3, Mg<=0.9, Na<=0.2) [RHS<=0.6]` | #5136, #5286 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4912 `K <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #5095, #5287 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4984 `K <- (Ca<=1, ID<=5, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #4914, #4965, #5052, #5087, #5226, #5292, #5386, #5426 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4916 `K <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.4) [RHS<=0.6]` | #4920, #5412, #5415 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #4919 `K <- (Al<=0.4, Ba<=0, ID<=5, Mg<=0.9) [RHS<=0.6]` | #5108, #5230, #5403 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4935 `K <- (Al<=0.5, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #4933, #5270, #5432 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #4939 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #5011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4953 `K <- (Al<=0.2, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #5009, #5262, #5458 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4959 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #5028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4987 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #4966, #5088, #5212, #5227, #5294, #5336, #5427 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #4967 `K <- (Al<=0.7, Ca<=1, ID<=6, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #5001, #5092, #5213, #5223, #5224, #5295 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5023 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #4973, #4976, #5121 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4978 `K <- (Al<=0.1, Mg<=0.4, Na<=0.4, Si<=0.6, Type<=4) [RHS<=0.6]` | #5433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4982 `K <- (Al<=0.2, Mg<=0.9, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #5058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4988 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #5337 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4993 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #5211, #5214 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4994 `K <- (Ca<=2, ID<=6, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #5026, #5027, #5032, #5074, #5134, #5492 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.6 | #4997 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #5487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4998 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #5129, #5476 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5007 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #5183, #5184 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5331 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.6]` | #5008, #5255 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5063 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #5010, #5037, #5039, #5040, #5046, #5061, #5064, #5185, #5348 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=K, soglia 0.6 | #5301 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #5012, #5107, #5404, #5410 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5395 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.9) [RHS<=0.6]` | #5021, #5084, #5172, #5236 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5396 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #5022, #5173, #5237, #5251, #5272 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5328 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #5036, #5045, #5066, #5067, #5343, #5361, #5364 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #5179 `K <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #5038, #5344, #5439 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5070 `K <- (Ba<=0, Na<=0.9, Si<=0, Type<=2) [RHS<=0.6]` | #5256, #5310, #5312, #5314, #5320, #5321 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5080 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #5197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5081 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #5193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5124 `K <- (Al<=0.2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #5125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5131 `K <- (Al<=0.8, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #5486 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5132 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5489 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5139 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #5481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5356 `K <- (Ca<=1, ID<=5, Si<=0.3, Type<=0) [RHS<=0.6]` | #5140, #5340 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5150 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5176, #5435 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5152 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5175, #5434 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5153 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #5180, #5437 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5154 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #5462, #5466 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5177 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5438 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5459 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #5178, #5444 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5465 `K <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5182, #5442 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5192 `K <- (Al<=0.3, Ba<=2, Mg<=0.4, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #5440, #5446 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5240 `K <- (Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=0.6]` | #5201, #5448 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5291 `K <- (Al<=0.8, Ba<=0, Ca<=2, ID<=5, Na<=0.6) [RHS<=0.6]` | #5222, #5293 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5253 `K <- (Ca<=1, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #5388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5401 `K <- (Ca<=1, Si<=0, Type<=3) [RHS<=0.6]` | #5257, #5456, #5468, #5471, #5475 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #5354 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #5261, #5263 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5330 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #5334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5411 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #5372 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5464 `K <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #5436 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5501 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #5557 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5503 `K <- (Al<=0.1, ID<=1, Na<=0.4) [RHS<=0.5]` | #5660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5592 `K <- (Al<=0.1, ID<=4, Mg<=0.9, Na<=0.3) [RHS<=0.5]` | #5509, #5510, #5537, #5603, #5624, #5628, #5689 | condizione ridondante × 7 |
| RHS=K, soglia 0.5 | #5642 `K <- (Ca<=2, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #5511, #5513, #5621, #5626, #5629, #5692, #5693, #5704, #5705, #5711, #5715, #5716, #5737, #5738, #5740 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #5634 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #5514, #5515, #5630, #5631, #5707, #5733 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5589 `K <- (Al<=0.1, Ba<=0, ID<=9, Mg<=0) [RHS<=0.5]` | #5516, #5571, #5575, #5591, #5648, #5670 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5525 `K <- (Ca<=2, ID<=3, Mg<=0.9, Na<=0.1) [RHS<=0.5]` | #5590, #5597, #5600, #5742 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5529 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #5535, #5596, #5679 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #5536 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #5685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5543 `K <- (Ca<=1, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #5680 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5640 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #5544, #5682 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #5547 `K <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #5723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5558 `K <- (Al<=0.2, Ba<=0, ID<=8, Na<=0.1) [RHS<=0.5]` | #5561, #5710 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #5559 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.3) [RHS<=0.5]` | #5608, #5724 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5567 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #5697, #5721 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5581 `K <- (Ba<=0, Na<=0, Si<=0.1) [RHS<=0.5]` | #5568, #5669, #5677, #5719, #5720 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5706 `K <- (Ba<=1, ID<=3, Na<=0.1, Si<=0.9) [RHS<=0.5]` | #5732 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #5755 `K <- (Al<=0, ID<=4, Na<=0.5) [RHS<=0.4]` | #5756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #5764 `K <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.4, Si<=0.6) [RHS<=0.4]` | #5767, #5805, #5827, #5847, #5860, #5861, #5863, #5874, #5876 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #5901 `K <- (Al<=0.1, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #5765 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #5917 `K <- (Al<=0.1, ID<=1, Na<=0.4, Si<=0.7) [RHS<=0.4]` | #5794, #5852, #5858, #5914 | condizione ridondante × 4 |
| RHS=K, soglia 0.4 | #5921 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #5804, #5842, #5915 | condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #6034 `K <- (Al<=0, ID<=1) [RHS<=0.3]` | #5929, #5930, #5964 | condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #5933 `K <- (Al<=0.8, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #5938, #5956, #6035 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.3 | #5939 `K <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #5967, #5989, #6047, #6048, #6053, #6054 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #5955 `K <- (Ca<=2, ID<=5, Mg<=0.3, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #5966, #6015, #6037, #6050 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #6012 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #6043, #6055 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #6262 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.2]` | #6073, #6113, #6238, #6245 | condizione ridondante × 4 |
| RHS=K, soglia 0.2 | #6191 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #6256, #6268 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 9 | #6459 `Ca <- (Type<=2) [RHS<=9]` | #6463, #6467, #6469 | condizione ridondante × 3 |
| RHS=Ca, soglia 8 | #6470 `Ca <- (Al<=0.4) [RHS<=8]` | #6483 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #6474 `Ca <- (K<=0.9, Na<=0.9) [RHS<=8]` | #6479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #6478 `Ca <- (Al<=0.9, Si<=0.9) [RHS<=8]` | #6480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6507 `Ca <- (ID<=8, Na<=0.7) [RHS<=7]` | #6484, #6487 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #6519 `Ca <- (ID<=9, K<=0.3) [RHS<=7]` | #6485, #6486 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #6515 `Ca <- (K<=0.9, Na<=0.9, Si<=0.9) [RHS<=7]` | #6488, #6498, #6517, #6518, #6540 | sbilanciata × 5 |
| RHS=Ca, soglia 7 | #6495 `Ca <- (Al<=0.9, Ba<=1, Si<=0.5) [RHS<=7]` | #6499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6496 `Ca <- (Al<=0.9, Ba<=0, Si<=0.9) [RHS<=7]` | #6497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6500 `Ca <- (ID<=5) [RHS<=7]` | #6506 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6508 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #6511, #6531 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #6516 `Ca <- (K<=0.9, Mg<=0.9, Si<=0.9) [RHS<=7]` | #6530 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6521 `Ca <- (Na<=0.5, Si<=0.9) [RHS<=7]` | #6528, #6541 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #6522 `Ca <- (K<=0.9, Na<=0) [RHS<=7]` | #6533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6529 `Ca <- (Al<=0.8, Si<=0.2) [RHS<=7]` | #6538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6543 `Ca <- (ID<=4, Si<=0.4) [RHS<=6]` | #6574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6544 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.9) [RHS<=6]` | #6571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6631 `Ca <- (Na<=0.9, Si<=0.5, Type<=2) [RHS<=6]` | #6545, #6601 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6546 `Ca <- (Al<=0.9, K<=0, Si<=0.9) [RHS<=6]` | #6575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6558 `Ca <- (ID<=9, K<=0.5, Si<=0.6) [RHS<=6]` | #6559, #6630 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6613 `Ca <- (K<=0.9, Na<=0.9, Si<=0.8) [RHS<=6]` | #6560, #6614, #6615 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6569 `Ca <- (Al<=0.5, Na<=0, Type<=4) [RHS<=6]` | #6605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6572 `Ca <- (Al<=0.2, Si<=0.9, Type<=1) [RHS<=6]` | #6609, #6623 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6576 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.9) [RHS<=6]` | #6598 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6578 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #6584, #6635 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6585 `Ca <- (Ba<=0, Na<=0.6, Si<=0.9) [RHS<=6]` | #6594, #6595 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6586 `Ca <- (Ba<=1, Na<=0.9, Si<=0.2) [RHS<=6]` | #6634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6591 `Ca <- (Mg<=0.9, Type<=2) [RHS<=6]` | #6590, #6592 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6596 `Ca <- (Al<=0.9, Ba<=0, Na<=0.9, Si<=0.8) [RHS<=6]` | #6618 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6632 `Ca <- (Na<=0.9, Si<=0.8, Type<=1) [RHS<=6]` | #6600, #6633 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #6610 `Ca <- (Al<=0.7, Ba<=1, K<=0.3, Si<=0.9) [RHS<=6]` | #6624 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6611 `Ca <- (Al<=0.4, Ba<=1, K<=0.4, Si<=0.9) [RHS<=6]` | #6628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6612 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=0.9) [RHS<=6]` | #6627 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6734 `Ca <- (Al<=0, Mg<=0.9) [RHS<=5]` | #6636, #6649, #6695, #6699, #6804, #6809 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6637 `Ca <- (Al<=0.9, ID<=4, Na<=0.4) [RHS<=5]` | #6737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6800 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #6638, #6807 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6796 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #6639, #6740 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6690 `Ca <- (ID<=5, Na<=0.2) [RHS<=5]` | #6641, #6738 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6643 `Ca <- (ID<=4, Si<=0.2) [RHS<=5]` | #6668, #6723, #6821 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6650 `Ca <- (Al<=0.8, Na<=0.6, Si<=0.1) [RHS<=5]` | #6644, #6673, #6763 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6647 `Ca <- (Al<=0.4, Na<=0, Si<=0.9) [RHS<=5]` | #6694, #6769 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #6743 `Ca <- (Mg<=0.9, Na<=0.3, Type<=2) [RHS<=5]` | #6652, #6667 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6748 `Ca <- (Al<=0.9, Mg<=0.9, Type<=1) [RHS<=5]` | #6653, #6654, #6826, #6827, #6828 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #6655 `Ca <- (Al<=0.2, Ba<=2, Mg<=0.9, Type<=4) [RHS<=5]` | #6716, #6829 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6663 `Ca <- (Al<=0.3, K<=0, Si<=0.9) [RHS<=5]` | #6736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6664 `Ca <- (Mg<=0.9, Si<=0.9, Type<=1) [RHS<=5]` | #6671, #6750, #6783, #6785, #6802 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #6731 `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.5) [RHS<=5]` | #6665, #6778, #6781 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6666 `Ca <- (Mg<=0.9, Si<=0.2, Type<=4) [RHS<=5]` | #6777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6669 `Ca <- (ID<=9, K<=0.4, Si<=0.3) [RHS<=5]` | #6724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6670 `Ca <- (ID<=9, K<=0.3, Si<=0.9) [RHS<=5]` | #6715, #6747 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6674 `Ca <- (Al<=0.7, K<=0.9, Na<=0.9, Si<=0.2) [RHS<=5]` | #6684, #6764, #6768 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #6675 `Ca <- (Al<=0.5, K<=0.9, Na<=0.4, Si<=0.7) [RHS<=5]` | #6762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6677 `Ca <- (Al<=0.6, K<=0.4, Na<=0.9, Si<=0.7) [RHS<=5]` | #6683 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6678 `Ca <- (Al<=0.4, K<=0.9, Na<=0.5, Si<=0.9) [RHS<=5]` | #6761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6679 `Ca <- (Al<=0.3, K<=0.9, Na<=0.9, Si<=0.9) [RHS<=5]` | #6765 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6680 `Ca <- (Al<=0.4, K<=0.9, Na<=0.9, Si<=0.7) [RHS<=5]` | #6766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6682 `Ca <- (Al<=0.5, K<=0.9, Na<=0.9, Si<=0.3) [RHS<=5]` | #6767 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6788 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #6685, #6792 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6818 `Ca <- (Al<=0.3, Na<=0) [RHS<=5]` | #6686 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6733 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #6688 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6803 `Ca <- (Al<=0.1, K<=0.3, Type<=0) [RHS<=5]` | #6691, #6774 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6702 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #6812 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6704 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #6739 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6706 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.5) [RHS<=5]` | #6759 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6707 `Ca <- (K<=0.7, Mg<=0.9, Na<=0.9) [RHS<=5]` | #6760, #6801 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6709 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #6717, #6789, #6830 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6711 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #6787, #6832 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6718 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #6754, #6758 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6720 `Ca <- (Ba<=0, Na<=0.8, Si<=0.1) [RHS<=5]` | #6753 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6815 `Ca <- (Al<=0.6, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #6728, #6811 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6730 `Ca <- (Al<=0.1, Mg<=0.9, Si<=0.6) [RHS<=5]` | #6810 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6732 `Ca <- (ID<=9, K<=0.9, Mg<=0.9) [RHS<=5]` | #6782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6822 `Ca <- (ID<=9, Na<=0.4, Si<=0.8) [RHS<=5]` | #6746, #6819, #6820 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6749 `Ca <- (Al<=0.1, Mg<=0.9, Type<=4) [RHS<=5]` | #6795 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6786 `Ca <- (K<=0.9, Na<=0.6, Si<=0.2) [RHS<=5]` | #6831 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6793 `Ca <- (K<=0.9, Na<=0.4, Si<=0.4) [RHS<=5]` | #6833 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6813 `Ca <- (Al<=0.3, K<=0.2, Si<=0.6, Type<=0) [RHS<=5]` | #6816 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6845 `Ca <- (Al<=0.7, Mg<=0.9, Na<=0) [RHS<=4]` | #6835 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6988 `Ca <- (Al<=0, Si<=0.2) [RHS<=4]` | #6841, #6842 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6939 `Ca <- (K<=0.8, Mg<=0.7, Si<=0.9, Type<=4) [RHS<=4]` | #6846, #6963 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6940 `Ca <- (K<=0.8, Mg<=0.9, Si<=0.5, Type<=4) [RHS<=4]` | #6847, #6962 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6938 `Ca <- (K<=0.8, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=4]` | #6848, #6857, #6858, #6860, #6885, #6886, #6899, #6919, #6933, #6961, #6985, #6987, #7009 | condizione ridondante × 7; sbilanciata × 6 |
| RHS=Ca, soglia 4 | #6852 `Ca <- (Mg<=0.9, Si<=0.1, Type<=4) [RHS<=4]` | #6906 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6893 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.2) [RHS<=4]` | #6854, #6956 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6894 `Ca <- (K<=0, Na<=0) [RHS<=4]` | #6856 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6965 `Ca <- (K<=0.9, Na<=0.6, Si<=0.1) [RHS<=4]` | #6861, #6970 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6862 `Ca <- (Al<=0.1, K<=0.2, Na<=0.9, Si<=0.4) [RHS<=4]` | #6863 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6973 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #6864, #6972 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6882 `Ca <- (Al<=0.1, K<=0.3, Na<=0.1, Type<=0) [RHS<=4]` | #6865 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6920 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #6867, #6921, #6923 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6869 `Ca <- (K<=0.3, Na<=0.9, Si<=0.9, Type<=0) [RHS<=4]` | #6868, #6913 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6966 `Ca <- (K<=0.2, Na<=0, Si<=0.9) [RHS<=4]` | #6872 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6873 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3, Type<=0) [RHS<=4]` | #6912 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6874 `Ca <- (Al<=0.1, ID<=9, K<=0.9, Na<=0.3) [RHS<=4]` | #6929 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6903 `Ca <- (Ba<=0, Na<=0.6, Si<=0.1) [RHS<=4]` | #6878, #6941 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6881 `Ca <- (Al<=0.1, Ba<=1, ID<=9, Na<=0.3) [RHS<=4]` | #6996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6916 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #6883 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6892 `Ca <- (K<=0.1, Mg<=0.9, Na<=0.6) [RHS<=4]` | #6980 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7004 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=4]` | #6896 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7005 `Ca <- (Ba<=2, Mg<=0.4, Na<=0.4, Si<=0.7) [RHS<=4]` | #6897 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6976 `Ca <- (Mg<=0.9, Na<=0.9, Si<=0.5, Type<=2) [RHS<=4]` | #6898, #6977 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6904 `Ca <- (Ba<=2, Na<=0, Si<=0.5) [RHS<=4]` | #6967, #7016 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #6905 `Ca <- (Ba<=2, Na<=0.1, Si<=0.2) [RHS<=4]` | #6968, #7017 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #6949 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.4, Type<=1) [RHS<=4]` | #6907 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6910 `Ca <- (Al<=0.6, K<=0.4, Na<=0.9, Si<=0.5, Type<=0) [RHS<=4]` | #6911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6946 `Ca <- (Al<=0.3, Na<=0.9, Si<=0.5, Type<=0) [RHS<=4]` | #6914 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6915 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.9, Type<=2) [RHS<=4]` | #6952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6917 `Ca <- (ID<=9, Mg<=0.9, Si<=0.9) [RHS<=4]` | #6937 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6930 `Ca <- (Al<=0.1, ID<=7, Si<=0.9, Type<=0) [RHS<=4]` | #6981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #7020 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #6948, #6951 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6954 `Ca <- (Al<=0.5, Mg<=0.2, Na<=0.9, Type<=4) [RHS<=4]` | #6990 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6955 `Ca <- (Al<=0.4, Mg<=0.9, Na<=0.9, Type<=4) [RHS<=4]` | #6991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6978 `Ca <- (Mg<=0.9, Na<=0.9, Si<=0.2, Type<=4) [RHS<=4]` | #6986, #7000 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #6982 `Ca <- (Al<=0.2, ID<=9, K<=0.3, Si<=0.9) [RHS<=4]` | #6997 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #7003 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=0.9) [RHS<=4]` | #7006 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #7012 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.4, Type<=3) [RHS<=4]` | #7013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7022 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.3) [RHS<=3]` | #7075 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7023 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.9, Na<=0.2) [RHS<=3]` | #7026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7025 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.3, Na<=0.2) [RHS<=3]` | #7027, #7049, #7172, #7388 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7030 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.3) [RHS<=3]` | #7316 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7228 `Ca <- (K<=0.9, Mg<=0.3, Na<=0.2, Type<=2) [RHS<=3]` | #7031, #7064, #7231, #7322, #7439 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7035 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #7054, #7461 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7040 `Ca <- (Al<=0.6, Mg<=0.9, Na<=0) [RHS<=3]` | #7331, #7335 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7041 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #7417, #7424, #7425 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7298 `Ca <- (K<=0.8, Mg<=0.9, Si<=0.6, Type<=2) [RHS<=3]` | #7045 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7299 `Ca <- (K<=0.2, Mg<=0.9, Si<=0.9, Type<=2) [RHS<=3]` | #7046, #7474 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7410 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #7047 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7252 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=3]` | #7048 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7050 `Ca <- (ID<=2, K<=0.3, Si<=0.9) [RHS<=3]` | #7055, #7261, #7295 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7059 `Ca <- (ID<=3, K<=0.9, Si<=0.3) [RHS<=3]` | #7051, #7052, #7118, #7125, #7292, #7383 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7053 `Ca <- (ID<=4, K<=0.9, Si<=0.2) [RHS<=3]` | #7060, #7122, #7269, #7287, #7382 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #7056 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #7058, #7294, #7404 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7057 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #7265, #7395 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7130 `Ca <- (Al<=0, Na<=0.2, Type<=0) [RHS<=3]` | #7061, #7139, #7140, #7141, #7198, #7200, #7346, #7349, #7361, #7370, #7445 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 3 | #7062 `Ca <- (Mg<=0.9, Si<=0.9, Type<=0) [RHS<=3]` | #7375 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7065 `Ca <- (ID<=9, K<=0.9, Mg<=0.9, Na<=0.9) [RHS<=3]` | #7236, #7273 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7066 `Ca <- (Al<=0.5, Ba<=2, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=3]` | #7311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7067 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.9, Si<=0.6) [RHS<=3]` | #7165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7409 `Ca <- (Ba<=0, Mg<=0.9, Si<=0.9, Type<=2) [RHS<=3]` | #7068, #7171 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7069 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.7, Na<=0.2, Si<=0.7) [RHS<=3]` | #7072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7376 `Ca <- (Mg<=0.7, Na<=0.1, Si<=0.9, Type<=3) [RHS<=3]` | #7070, #7274 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7468 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.2, Si<=0.8) [RHS<=3]` | #7071 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7076 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.4, Si<=0.3) [RHS<=3]` | #7082 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7079 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.2, Si<=0.3) [RHS<=3]` | #7367 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7081 `Ca <- (Al<=0.1, Ba<=1, Mg<=0.9, Si<=0.8) [RHS<=3]` | #7083 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7372 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #7084, #7086, #7131 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7085 `Ca <- (Al<=0.4, K<=0, Na<=0.9, Si<=0.5) [RHS<=3]` | #7137, #7214 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7087 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4) [RHS<=3]` | #7138, #7203, #7204, #7450 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7148 `Ca <- (Al<=0.1, Ba<=0, Na<=0.5, Si<=0.5, Type<=1) [RHS<=3]` | #7091 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7156 `Ca <- (Al<=0.6, Ba<=0, ID<=9, Si<=0.3) [RHS<=3]` | #7092, #7430 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7479 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.9, Si<=0.9, Type<=1) [RHS<=3]` | #7093 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7255 `Ca <- (K<=0.8, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=3]` | #7094, #7095, #7194, #7253, #7264, #7297 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7097 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #7215 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7098 `Ca <- (K<=0, Na<=0.9, Si<=0.9, Type<=0) [RHS<=3]` | #7135, #7212, #7301, #7478 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7102 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #7217 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7111 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #7104, #7225, #7379 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7105 `Ca <- (K<=0.2, Na<=0.3, Si<=0.9, Type<=0) [RHS<=3]` | #7133, #7209 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7106 `Ca <- (K<=0.7, Na<=0.9, Si<=0.1, Type<=0) [RHS<=3]` | #7182, #7185 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7108 `Ca <- (K<=0.2, Na<=0.9, Si<=0.6, Type<=0) [RHS<=3]` | #7107, #7211, #7218 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7112 `Ca <- (K<=0.5, Na<=0.4, Si<=0.4, Type<=0) [RHS<=3]` | #7222, #7224 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7485 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #7113, #7223 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7114 `Ca <- (Al<=0.9, ID<=9, K<=0, Na<=0.9) [RHS<=3]` | #7286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7121 `Ca <- (ID<=1, Na<=0.2) [RHS<=3]` | #7115, #7191, #7193, #7258, #7266, #7396, #7397, #7402 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #7259 `Ca <- (ID<=9, Mg<=0.2, Na<=0.2) [RHS<=3]` | #7116, #7458 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7117 `Ca <- (Al<=0.1, ID<=9, K<=0.2, Na<=0.9) [RHS<=3]` | #7398, #7399, #7456 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #7124 `Ca <- (ID<=9, Na<=0.5, Si<=0.3, Type<=0) [RHS<=3]` | #7293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7226 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.9, Type<=1) [RHS<=3]` | #7126, #7318, #7321, #7413 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #7360 `Ca <- (Al<=0.1, Mg<=0.9, Si<=0.9, Type<=1) [RHS<=3]` | #7127, #7169, #7365, #7476 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7240 `Ca <- (ID<=9, Mg<=0.7, Si<=0.9) [RHS<=3]` | #7142, #7235, #7288, #7289, #7290 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #7162 `Ca <- (K<=0.9, Mg<=0.3, Na<=0.1) [RHS<=3]` | #7271, #7336, #7380, #7471 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7164 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Si<=0.7, Type<=3) [RHS<=3]` | #7472 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7411 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.7, Type<=2) [RHS<=3]` | #7167, #7174, #7180 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7359 `Ca <- (Al<=0.2, Mg<=0.7, Si<=0.9, Type<=1) [RHS<=3]` | #7168, #7420 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7187 `Ca <- (Ba<=2, Mg<=0.7, Na<=0.6, Si<=0.6, Type<=3) [RHS<=3]` | #7170, #7280, #7281 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7254 `Ca <- (K<=0.9, Mg<=0.4, Na<=0.9, Si<=0.9) [RHS<=3]` | #7173, #7186 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7408 `Ca <- (Ba<=2, Mg<=0.7, Si<=0.9, Type<=1) [RHS<=3]` | #7175, #7177, #7278 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7412 `Ca <- (Ba<=2, Mg<=0.7, Si<=0.3, Type<=2) [RHS<=3]` | #7176 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7465 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=3]` | #7178 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7179 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.6, Si<=0.6, Type<=5) [RHS<=3]` | #7282 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7462 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=3]` | #7181 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7369 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.9, Si<=0.2) [RHS<=3]` | #7183, #7300 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7195 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #7221, #7363 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7451 `Ca <- (Al<=0.2, K<=0.1, Si<=0.4, Type<=0) [RHS<=3]` | #7205, #7206 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7227 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.9, Type<=2) [RHS<=3]` | #7233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7437 `Ca <- (Al<=0.9, K<=0.1, Mg<=0.2, Na<=0.9) [RHS<=3]` | #7230, #7415 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7232 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #7245 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7438 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.9, Na<=0.6) [RHS<=3]` | #7241, #7243, #7296 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7244 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.9, Type<=3) [RHS<=3]` | #7242, #7247 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7246 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.5, Na<=0.9, Type<=1) [RHS<=3]` | #7249, #7307, #7319 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7248 `Ca <- (Al<=0.7, K<=0.9, Mg<=0.3, Na<=0.8, Type<=1) [RHS<=3]` | #7250, #7317 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7251 `Ca <- (Al<=0.7, K<=0.9, Mg<=0.3, Na<=0.7, Type<=2) [RHS<=3]` | #7304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7267 `Ca <- (Al<=0.6, ID<=9, Si<=0.3, Type<=0) [RHS<=3]` | #7401 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7400 `Ca <- (Al<=0.2, ID<=9, K<=0.3, Si<=0.6) [RHS<=3]` | #7268, #7403 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7270 `Ca <- (Al<=0.4, ID<=3, Si<=0.5, Type<=0) [RHS<=3]` | #7405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7276 `Ca <- (Ba<=2, Mg<=0, Na<=0.1) [RHS<=3]` | #7277, #7378, #7486, #7487 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7279 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.7, Type<=5) [RHS<=3]` | #7285 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7302 `Ca <- (K<=0.2, Mg<=0.2, Si<=0.9, Type<=3) [RHS<=3]` | #7477 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7303 `Ca <- (K<=0.9, Mg<=0.9, Si<=0.1, Type<=2) [RHS<=3]` | #7364 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7431 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.6, Na<=0.9) [RHS<=3]` | #7305, #7308, #7309, #7310, #7414, #7434 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7306 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.5, Na<=0.9, Type<=2) [RHS<=3]` | #7323 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7441 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.9, Na<=0.2) [RHS<=3]` | #7315 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7442 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.5, Na<=0.6) [RHS<=3]` | #7320 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7325 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Type<=3) [RHS<=3]` | #7330 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7333 `Ca <- (Al<=0.8, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=3]` | #7334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7338 `Ca <- (Al<=0.6, Na<=0.2, Si<=0.4, Type<=0) [RHS<=3]` | #7350 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7343 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #7348, #7371 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7353 `Ca <- (Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=3]` | #7463 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7385 `Ca <- (Al<=0.5, ID<=9, Mg<=0.9, Si<=0.3) [RHS<=3]` | #7406 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7392 `Ca <- (Ba<=0, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #7394 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7444 `Ca <- (Al<=0.9, K<=0.1, Mg<=0.9, Na<=0.6) [RHS<=3]` | #7416 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7453 `Ca <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.3) [RHS<=3]` | #7454 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7467 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #7470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7489 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #7492, #7494, #7538, #7666, #7886, #7887, #7888, #8037, #8105, #8140, #8143, #8185, #8240, #8243, #8245 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #7496 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.2) [RHS<=2]` | #7495, #7576, #7906 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7910 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #7497 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7499 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #7502, #7504, #7586, #7587, #7606, #7774, #7775, #7776, #7779, #7781, #7782, #7826, #7827, #7828, #7829, #7898, #7922, #7948, #8051, #8052, #8053, #8055, #8056, #8057, #8210 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 2 | #7501 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.9, Na<=0) [RHS<=2]` | #7853, #8198 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7507 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #7511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7651 `Ca <- (Al<=0.5, ID<=9, Mg<=0.7, Na<=0.7) [RHS<=2]` | #7509 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7649 `Ca <- (Al<=0.1, ID<=9, Mg<=0.9, Na<=0.3) [RHS<=2]` | #7510, #7513, #7599, #8036, #8038, #8233, #8247 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8060 `Ca <- (ID<=4, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #7512, #7753, #8176, #8241 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7659 `Ca <- (Al<=0.8, ID<=9, K<=0.9, Mg<=0.7, Si<=0.3) [RHS<=2]` | #7514, #7661 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7518 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #8228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7519 `Ca <- (Ba<=1, ID<=9, Mg<=0, Si<=0.3) [RHS<=2]` | #7837, #7988 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7520 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.9) [RHS<=2]` | #7836, #8235, #8252, #8254 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #8225 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Si<=0.3) [RHS<=2]` | #7523, #7838, #8257, #8306 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7617 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.4, Type<=2) [RHS<=2]` | #7531, #7633, #7635, #7638, #7738, #8026, #8268, #8269, #8316 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7867 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #7533, #7625, #7627, #7628, #7634, #7658, #7870, #8014 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7540 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #8001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7549 `Ca <- (Al<=0, Na<=0.1, Type<=0) [RHS<=2]` | #7542, #7560, #7563, #7631, #7703, #7796, #7800, #7801, #7814, #7851, #7911, #7914, #7918, #7977, #8076, #8189, #8193, #8216, #8285 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #7544 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #7630 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7551 `Ca <- (ID<=9, K<=0, Mg<=0, Si<=0.6) [RHS<=2]` | #7590, #7664, #7756, #8251 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7553 `Ca <- (ID<=3, K<=0, Mg<=0, Si<=0.9) [RHS<=2]` | #7655, #8062, #8253 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7554 `Ca <- (ID<=9, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #7640, #7641, #7665, #8186 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7566 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.2, Si<=0.8, Type<=0) [RHS<=2]` | #7700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7567 `Ca <- (Ba<=1, Mg<=0, Na<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #7772, #8161 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7569 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.4, Type<=3) [RHS<=2]` | #7577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7570 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #7603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8258 `Ca <- (Ba<=1, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #7571, #7572, #7583, #7770 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7893 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #7573, #7953 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7895 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #7574 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7575 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.1, Si<=0.9, Type<=5) [RHS<=2]` | #7946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7901 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #7581, #7958, #8084 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7766 `Ca <- (Al<=0.9, K<=0.1, Mg<=0.9, Na<=0.6, Si<=0.9, Type<=4) [RHS<=2]` | #7588 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7765 `Ca <- (Al<=0.9, K<=0.5, Mg<=0.9, Na<=0.6, Si<=0.7, Type<=4) [RHS<=2]` | #7589 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7879 `Ca <- (Al<=0.1, ID<=9, Na<=0.5, Si<=0.2) [RHS<=2]` | #7591 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7882 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #7592, #7593, #7846, #7872, #7873, #8301 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8183 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #7594, #8184 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8173 `Ca <- (ID<=9, K<=0.1, Na<=0.6, Si<=0.9) [RHS<=2]` | #7595, #8061, #8171, #8181 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7597 `Ca <- (Al<=0.9, ID<=9, K<=0.1, Na<=0.8, Si<=0.8) [RHS<=2]` | #7596, #7601, #7754, #7755, #7820 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7654 `Ca <- (Al<=0.5, ID<=9, Mg<=0.9, Na<=0.2) [RHS<=2]` | #7600 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7605 `Ca <- (Ba<=1, K<=0.9, Mg<=0.9, Na<=0.2, Si<=0.8) [RHS<=2]` | #7602, #7694 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7607 `Ca <- (Ba<=0, K<=0.9, Mg<=0.7, Na<=0.3, Si<=0.9) [RHS<=2]` | #7959 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7608 `Ca <- (Ba<=0, K<=0.9, Mg<=0.9, Na<=0.3, Si<=0.8) [RHS<=2]` | #7960, #7961 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7610 `Ca <- (Ba<=0, K<=0.5, Mg<=0.9, Na<=0.9, Si<=0.7) [RHS<=2]` | #7942 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7614 `Ca <- (Ba<=0, K<=0.8, Mg<=0.7, Na<=0.9, Si<=0.7) [RHS<=2]` | #7612, #7740, #7968, #7970, #8165 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7613 `Ca <- (Ba<=0, K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.7) [RHS<=2]` | #7966, #7969 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7615 `Ca <- (Ba<=0, K<=0.9, Mg<=0.6, Na<=0.9, Si<=0.7) [RHS<=2]` | #7967 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8064 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #7618, #7670, #7674, #8311 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #8009 `Ca <- (Al<=0.4, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #7626, #8010 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7643 `Ca <- (Al<=0.8, ID<=1, Mg<=0.9, Na<=0.9) [RHS<=2]` | #7927, #7986, #8088, #8116 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7644 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.2) [RHS<=2]` | #7652, #7840, #7877, #7987, #7999, #8031, #8148, #8180, #8296 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #8226 `Ca <- (Al<=0.8, ID<=9, Mg<=0.7, Si<=0.1) [RHS<=2]` | #7656, #7662, #8307 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8003 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #7657, #7868, #8013, #8024 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7660 `Ca <- (Al<=0.8, ID<=2, K<=0.9, Mg<=0.9, Si<=0.4) [RHS<=2]` | #8321 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8224 `Ca <- (Al<=0.8, ID<=8, Mg<=0.7, Si<=0.3) [RHS<=2]` | #7663, #8230, #8248, #8305 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7672 `Ca <- (Al<=0.7, K<=0.9, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #7764 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7673 `Ca <- (Al<=0.8, K<=0.1, Mg<=0.9, Na<=0.4, Si<=0.9) [RHS<=2]` | #7675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7849 `Ca <- (Al<=0.9, K<=0, Mg<=0.3, Na<=0.6) [RHS<=2]` | #7676, #7850, #8023, #8317 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7677 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #7688, #7689 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7916 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0) [RHS<=2]` | #7678, #7903, #7975, #8283, #8288 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7682 `Ca <- (Al<=0.8, K<=0.5, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=2]` | #7679, #7681, #7690, #7763 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7680 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=2]` | #8167 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7683 `Ca <- (Al<=0.1, K<=0.9, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=2]` | #7719, #8150 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7684 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.6, Si<=0.7) [RHS<=2]` | #7686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7687 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.9, Na<=0.4, Si<=0.7) [RHS<=2]` | #7692, #7693, #7741, #7768 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7695 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #7769 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7696 `Ca <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=2]` | #8234, #8300 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8188 `Ca <- (Al<=0.6, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #7699, #7938 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7701 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #7705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7702 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.6, Si<=0.7, Type<=3) [RHS<=2]` | #7718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8217 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #7704, #7708, #7710, #8276, #8315 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7707 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.1, Si<=0.9, Type<=4) [RHS<=2]` | #7725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7810 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.9, Si<=0.2) [RHS<=2]` | #7711, #8282 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8190 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #7716 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8279 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #7720, #8151 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7721 `Ca <- (Al<=0.7, Mg<=0.9, Na<=0.4, Si<=0.3, Type<=0) [RHS<=2]` | #7722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8220 `Ca <- (Al<=0.6, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=2]` | #7723 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8215 `Ca <- (Al<=0.7, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #7724 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8274 `Ca <- (Al<=0.8, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #7726 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7728 `Ca <- (Al<=0.8, Mg<=0.9, Na<=0.2, Si<=0.1, Type<=0) [RHS<=2]` | #7730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8284 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.1, Si<=0.3) [RHS<=2]` | #7729, #8291 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8273 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.6) [RHS<=2]` | #7733 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7735 `Ca <- (Al<=0.9, Ba<=1, K<=0.5, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #7759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7739 `Ca <- (Al<=0.4, Ba<=1, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=2]` | #7742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7749 `Ca <- (K<=0.5, Mg<=0.9, Na<=0.9, Si<=0.8, Type<=0) [RHS<=2]` | #7750, #7751, #7762 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7752 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #7767 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7760 `Ca <- (Al<=0.6, K<=0.9, Mg<=0.7, Na<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #7761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7771 `Ca <- (K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=2]` | #7923, #8318 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8114 `Ca <- (K<=0.9, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #7773 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7777 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.3, Na<=0.9, Type<=3) [RHS<=2]` | #8264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8265 `Ca <- (Al<=0.5, Ba<=1, K<=0.7, Mg<=0.1, Na<=0.9) [RHS<=2]` | #7778, #8205 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7865 `Ca <- (Al<=0.8, K<=0.9, Mg<=0.3, Na<=0.1) [RHS<=2]` | #7784, #7791, #8058, #8135, #8201 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7862 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.3, Na<=0.3) [RHS<=2]` | #7785 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7863 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.2, Na<=0.5) [RHS<=2]` | #7786 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8187 `Ca <- (Al<=0.7, Mg<=0, Na<=0.4, Type<=0) [RHS<=2]` | #7787, #7937, #7940, #7956, #7963 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7848 `Ca <- (Al<=0.8, K<=0.9, Mg<=0.1, Na<=0.2) [RHS<=2]` | #7789 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7866 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.1, Na<=0.6) [RHS<=2]` | #7790, #8263 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7806 `Ca <- (Al<=0.3, K<=0.2, Mg<=0.9, Si<=0.2) [RHS<=2]` | #7809 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7807 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.9, Si<=0.1) [RHS<=2]` | #7952, #8042, #8157, #8163 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7808 `Ca <- (Al<=0.8, K<=0, Mg<=0.9, Si<=0.2) [RHS<=2]` | #7950, #7951, #7972, #7973, #8156 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7813 `Ca <- (Al<=0.9, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #7943 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8213 `Ca <- (Al<=0.5, K<=0, Na<=0) [RHS<=2]` | #7831, #8059 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7928 `Ca <- (ID<=9, K<=0.3, Mg<=0.9, Na<=0.9) [RHS<=2]` | #7832, #7932, #8089, #8093 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7841 `Ca <- (Ba<=1, ID<=7, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #8255 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7859 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #7854, #8267 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7856 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #7855, #8118 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7917 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #7857, #8195, #8202 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7858 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #8050, #8120, #8270 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7864 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.3, Na<=0.6) [RHS<=2]` | #8208, #8271 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8231 `Ca <- (Al<=0.5, ID<=9, Mg<=0.9, Si<=0.1) [RHS<=2]` | #7874 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8100 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #7880 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8104 `Ca <- (Al<=0.7, ID<=1, Si<=0.4) [RHS<=2]` | #7891, #8106, #8229 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7892 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #7944, #7954 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7894 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.9, Si<=0.2) [RHS<=2]` | #7976 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7900 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #7904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8260 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #7924, #8319 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7926 `Ca <- (ID<=9, K<=0.9, Mg<=0.1, Na<=0.8) [RHS<=2]` | #7929, #7931, #8090 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7934 `Ca <- (ID<=9, K<=0.9, Mg<=0.9, Na<=0.3) [RHS<=2]` | #8145 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8086 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Si<=0.3, Type<=1) [RHS<=2]` | #7939, #7957, #8155, #8320 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7945 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=2]` | #8160 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7949 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.9, Na<=0.2, Si<=0.2) [RHS<=2]` | #8159 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8218 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.4, Type<=0) [RHS<=2]` | #7964, #8029, #8087, #8275 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8278 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Si<=0.9) [RHS<=2]` | #7965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7996 `Ca <- (Al<=0.7, Ba<=0, ID<=6, Mg<=0.9, Na<=0.9) [RHS<=2]` | #7998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8043 `Ca <- (Ba<=0, K<=0, Na<=0.4, Si<=0.4, Type<=2) [RHS<=2]` | #8025, #8075 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8032 `Ca <- (Al<=0.4, ID<=9, K<=0, Na<=0.9) [RHS<=2]` | #8172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8222 `Ca <- (Al<=0.7, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #8074, #8313 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8091 `Ca <- (Al<=0.7, ID<=8, K<=0.5, Mg<=0.9, Na<=0.9) [RHS<=2]` | #8092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8096 `Ca <- (Al<=0.3, ID<=9, K<=0.9, Mg<=0.8, Na<=0.9) [RHS<=2]` | #8146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8108 `Ca <- (K<=0.2, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=2]` | #8113, #8134 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8109 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.6, Type<=0) [RHS<=2]` | #8119, #8133 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8110 `Ca <- (K<=0.4, Mg<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #8132 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8111 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #8129, #8136 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8112 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #8130 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8191 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.9, Type<=0) [RHS<=2]` | #8117, #8128 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8121 `Ca <- (Al<=0.9, K<=0.2, Mg<=0.2, Na<=0.6, Type<=3) [RHS<=2]` | #8122, #8123 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8126 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.6, Type<=2) [RHS<=2]` | #8131 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8127 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.3, Na<=0.9, Type<=0) [RHS<=2]` | #8137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8152 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.7, Type<=4) [RHS<=2]` | #8169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8154 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.9, Na<=0.2, Si<=0.7, Type<=4) [RHS<=2]` | #8166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8175 `Ca <- (ID<=9, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #8177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8182 `Ca <- (ID<=3, K<=0.1, Na<=0.9, Si<=0.9) [RHS<=2]` | #8256 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8266 `Ca <- (Al<=0.8, Ba<=1, K<=0.1, Mg<=0.2, Na<=0.9) [RHS<=2]` | #8203, #8206 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8204 `Ca <- (Al<=0.9, Ba<=1, K<=0.4, Mg<=0.1, Na<=0.9, Type<=2) [RHS<=2]` | #8207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8262 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=0.2, Na<=0.9) [RHS<=2]` | #8209 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8214 `Ca <- (Al<=0.8, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=2]` | #8314 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8227 `Ca <- (Al<=0.2, ID<=9, Mg<=0.9, Si<=0.3) [RHS<=2]` | #8232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8325 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #8473, #8481, #8491, #8492, #8714, #8786, #8867, #8942, #8945, #8947, #8948, #8956, #9124, #9220, #9279, #9340, #9341, #9410, #9428, #9440, #9468 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Ca, soglia 1 | #8326 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #8532, #8533, #8534, #8535, #8542, #8558, #8562, #8809, #8818, #8824, #8825, #8827, #8829, #8833, #8836, #8839, #8840, #8843, #8849, #8857, #8864, #8866, #8940, #8941, #9117, #9118, #9138, #9141, #9152, #9155, #9161, #9207, #9210, #9217, #9249, #9346, #9348, #9349, #9402, #9405, #9407, #9408, #9409, #9417 | condizione ridondante × 42; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8330 `Ca <- (Al<=0.4, ID<=5, Mg<=0.9, Na<=0.3, Si<=0.5) [RHS<=1]` | #8335, #8362, #8452, #9015 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8331 `Ca <- (Al<=0.2, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #8453, #8705 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8332 `Ca <- (Al<=0.4, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #8351, #8356, #8454, #8660, #8661, #8665 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8616 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #8333, #8345, #8353, #8622, #8628, #8630, #8681, #8694, #9259, #9260, #9296 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #9291 `Ca <- (ID<=1, K<=0, Na<=0.2) [RHS<=1]` | #8334, #8363, #8434, #8437, #8468, #8496, #8499, #8500, #8502, #8503, #8512, #8517, #8519, #8520, #8607, #8614, #9010, #9059, #9065, #9077, #9230, #9320, #9324, #9374, #9377, #9380, #9383, #9391 | condizione ridondante × 28 |
| RHS=Ca, soglia 1 | #8366 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #8336, #8595, #9018, #9023, #9365, #9369, #9392 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8337 `Ca <- (Al<=0.5, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #8338, #8667 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8339 `Ca <- (Al<=0.8, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #8341, #8349, #8651, #8703, #8706, #8762, #8978, #8985, #9027, #9083, #9127 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9011 `Ca <- (Ba<=1, ID<=5, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=1]` | #8342, #8354, #8440, #9013, #9025 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8344 `Ca <- (Al<=0.6, ID<=9, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=1]` | #8346, #8361, #8643, #8645, #8647 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8347 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #8459, #9019 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9094 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #8348, #8352, #8358, #8360, #8443, #8653, #8977, #8983, #8984, #8986, #9042 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #8350 `Ca <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #8460, #9020 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8355 `Ca <- (Al<=0.8, ID<=9, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=1]` | #8556 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9387 `Ca <- (Al<=0.1, ID<=9, K<=0, Si<=0.9) [RHS<=1]` | #8357, #8504, #8505, #8506, #8678, #8682, #8708, #8709 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #8469 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #8388, #8389, #8699, #9343 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #9100 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8390, #9106 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8391 `Ca <- (ID<=5, K<=0.9, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #8604, #9041, #9043 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8676 `Ca <- (Al<=0.7, ID<=8, K<=0, Mg<=0.9, Si<=0.6) [RHS<=1]` | #8392, #8677, #8683, #8697, #9256, #9257 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8394 `Ca <- (Al<=0.3, Ba<=0, ID<=6, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #8418, #8420, #8594, #8599, #9368 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9052 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #8424, #8805, #9204, #9215 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8557 `Ca <- (Ba<=0, K<=0, Mg<=0.9, Na<=0.3, Si<=0.6) [RHS<=1]` | #8425, #8536, #8543, #8806, #8808, #8810, #8834, #8835, #8855, #9205, #9209, #9211, #9212, #9253, #9300 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8435 `Ca <- (Ba<=1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #8617, #9180 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9003 `Ca <- (ID<=6, K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #8439, #8441, #8442, #9088 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8627 `Ca <- (ID<=9, K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8444, #8634, #8635, #8637, #8640, #8663, #8668, #8711 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #8445 `Ca <- (ID<=8, K<=0.3, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8446, #8449, #8636, #8657, #9091 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8447 `Ca <- (ID<=7, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.5, Type<=0) [RHS<=1]` | #8633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8448 `Ca <- (ID<=9, K<=0.3, Mg<=0, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8638 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9021 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=1]` | #8455, #8597 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8456 `Ca <- (Al<=0.7, ID<=9, Mg<=0.9, Na<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #8596 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8458 `Ca <- (Al<=0.7, ID<=9, Mg<=0.9, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #8592, #8598, #8648 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #8464 `Ca <- (ID<=8, K<=0.9, Mg<=0, Si<=0.1) [RHS<=1]` | #8686, #8693, #8700, #8992 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8465 `Ca <- (ID<=7, K<=0.9, Mg<=0, Si<=0.2) [RHS<=1]` | #8623, #8624, #8625, #8675, #9002 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8470 `Ca <- (ID<=1, K<=0.4, Mg<=0, Si<=0.9) [RHS<=1]` | #8621, #8680, #8707, #9007, #9108, #9231, #9321, #9382 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #8482 `Ca <- (Al<=0.1, Ba<=1, K<=0.2, Mg<=0.1, Si<=0.9) [RHS<=1]` | #8474, #8483, #8484, #9203, #9351, #9404, #9420, #9421 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8475 `Ca <- (Al<=0.7, Ba<=1, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #8732, #8895 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8477 `Ca <- (Al<=0.9, Ba<=1, K<=0, Mg<=0, Si<=0.2) [RHS<=1]` | #8479, #8485, #8719, #8727, #8733, #8754, #8757, #8766, #9206 | a parità di distanza, si tiene la prima nell'ordine del file × 6; sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8486 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.7, Si<=0.2) [RHS<=1]` | #8544, #8573, #8749, #8760 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8487 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.7, Si<=0.2) [RHS<=1]` | #8488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8490 `Ca <- (Al<=0.3, Ba<=1, K<=0.4, Mg<=0.7, Si<=0.1) [RHS<=1]` | #9219 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8495 `Ca <- (Al<=0.3, ID<=7, K<=0, Na<=0.9, Si<=0.7) [RHS<=1]` | #9009 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9390 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #8501, #8510, #8521, #9396 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9078 `Ca <- (Al<=0.2, ID<=4, Na<=0.2, Si<=0.3) [RHS<=1]` | #8509, #8518 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8611 `Ca <- (Al<=0.8, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #8522, #8523, #8524, #8525, #8696, #9073, #9098, #9327, #9394, #9397, #9398, #9456 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8526 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.8, Si<=0.4, Type<=3) [RHS<=1]` | #8527, #8529, #8530 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8821 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.9, Na<=0.7, Si<=0.7) [RHS<=1]` | #8528 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8852 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.5) [RHS<=1]` | #8537, #8539, #8865 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8819 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.4) [RHS<=1]` | #8540, #8545 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8549 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #8822 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8550 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #8789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8553 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #8797, #8887 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8572 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #8586 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8574 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #8585 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9194 `Ca <- (Al<=0.1, K<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #8575, #8576 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8619 `Ca <- (Al<=0.5, ID<=3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #8609, #9295 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8618 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #9030, #9103, #9262, #9297 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8626 `Ca <- (ID<=7, K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8979, #8991, #8993, #8997, #9004 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9102 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.9) [RHS<=1]` | #8629, #8980 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8689 `Ca <- (Al<=0.3, ID<=9, K<=0.9, Mg<=0.7, Si<=0.3) [RHS<=1]` | #8639, #8662, #8666, #9090 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8994 `Ca <- (ID<=5, K<=0.9, Mg<=0.1, Na<=0.9, Si<=0.6) [RHS<=1]` | #8641, #8652 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9104 `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #8644, #8976 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8692 `Ca <- (Al<=0.7, ID<=4, K<=0.9, Mg<=0.2, Si<=0.3) [RHS<=1]` | #8649 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8691 `Ca <- (Al<=0.8, ID<=9, K<=0.3, Mg<=0, Si<=0.3) [RHS<=1]` | #8654 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8981 `Ca <- (ID<=6, K<=0.9, Mg<=0.1, Na<=0.9, Si<=0.5) [RHS<=1]` | #8656 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8701 `Ca <- (Al<=0.5, ID<=5, K<=0.2, Mg<=0.9, Si<=0.3) [RHS<=1]` | #8658, #8664 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8704 `Ca <- (Al<=0.3, ID<=7, K<=0.9, Mg<=0.9, Si<=0.3) [RHS<=1]` | #8669, #8671, #8673 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8688 `Ca <- (Al<=0.5, ID<=9, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #8690, #8698 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9093 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8702 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8770 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #8713, #8904, #8905, #9481 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8967 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #8715, #8740, #8893, #9462, #9465 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8960 `Ca <- (Al<=0.2, K<=0.1, Mg<=0.9, Si<=0.2) [RHS<=1]` | #8720 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8959 `Ca <- (Al<=0.9, K<=0, Mg<=0, Si<=0.1) [RHS<=1]` | #8721, #8729, #8734, #8758, #8767, #8781, #8957, #8961, #8963, #8965, #9163, #9164, #9315, #9463, #9470, #9471, #9473, #9474 | condizione ridondante × 14; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8722 `Ca <- (Al<=0.5, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #8724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8723 `Ca <- (Al<=0.9, K<=0, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #8807, #8812 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8725 `Ca <- (Al<=0.1, K<=0.9, Mg<=0.9, Na<=0.5, Si<=0.5) [RHS<=1]` | #8784, #8803 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8731 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #8750 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8735 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.7, Na<=0.7, Si<=0.2) [RHS<=1]` | #8894, #8896 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8736 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #8739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8737 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.1) [RHS<=1]` | #8741 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8746 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.7, Na<=0.9, Si<=0.1) [RHS<=1]` | #8779, #8897, #9317 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9284 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.9, Type<=0) [RHS<=1]` | #8748, #8772, #8861 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8759 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.3, Si<=0.2) [RHS<=1]` | #9304 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8761 `Ca <- (Al<=0.6, K<=0.9, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #9147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8764 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #8768, #9150 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8765 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #8776, #9146, #9156 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #8769 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #8903 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8777 `Ca <- (Al<=0.5, K<=0.3, Mg<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #8899, #8916, #9345, #9347, #9401, #9480 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8782 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #8804, #8928 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8787 `Ca <- (Al<=0.8, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #8799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9431 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #8788, #9126 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9433 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #8796 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8814 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #8863 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8815 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #8830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8816 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #8854 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9129 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.9) [RHS<=1]` | #8837 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8844 `Ca <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=1]` | #9309 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8856 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #8858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9248 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8860 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8862 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.6, Na<=0.9, Si<=0.9) [RHS<=1]` | #9208, #9218 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8871 `Ca <- (K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8889, #8890 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8938 `Ca <- (K<=0.2, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8877, #8878 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8886 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #8925 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8888 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #8924 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9232 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #8891, #9322, #9323 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9283 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #8898 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8902 `Ca <- (Al<=0.4, K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8921 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9426 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #8906, #8914 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9460 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=1]` | #8908, #8909 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8922 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.9, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #8926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8923 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #8929 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8930 `Ca <- (Al<=0.5, K<=0.3, Mg<=0, Na<=0.7, Si<=0.8, Type<=0) [RHS<=1]` | #8932 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9476 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8931, #9475 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8933 `Ca <- (K<=0, Mg<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #8934, #9271, #9272, #9280, #9482 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8968 `Ca <- (Al<=0.5, Ba<=0, K<=0, Na<=0) [RHS<=1]` | #9350, #9422 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8988 `Ca <- (ID<=4, K<=0.9, Mg<=0.1, Na<=0.9, Si<=0.8) [RHS<=1]` | #9001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9105 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8990 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9000 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=0.9, Si<=0.4) [RHS<=1]` | #8995, #8996, #9005, #9006, #9008 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8999 `Ca <- (ID<=7, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #9484 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9095 `Ca <- (ID<=1, K<=0.8, Mg<=0.4, Na<=0.9) [RHS<=1]` | #9107, #9265, #9278 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9096 `Ca <- (ID<=2, K<=0.9, Mg<=0.2, Na<=0.5) [RHS<=1]` | #9097 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9427 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #9122 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9125 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.6, Si<=0.1) [RHS<=1]` | #9133, #9134, #9143, #9159, #9306 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9439 `Ca <- (Al<=0.6, Mg<=0.9, Na<=0, Si<=0.2) [RHS<=1]` | #9139, #9142, #9160, #9162, #9446 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9140 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #9303 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9145 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.2) [RHS<=1]` | #9244, #9310 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9261 `Ca <- (Al<=0.6, ID<=3, K<=0.5, Mg<=0.2, Na<=0.9) [RHS<=1]` | #9266 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9285 `Ca <- (Al<=0.1, K<=0.9, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #9286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9305 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.9, Na<=0.2, Si<=0.2, Type<=5) [RHS<=1]` | #9314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9467 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Si<=0.1, Type<=1) [RHS<=1]` | #9316 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9403 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #9479, #9483 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9406 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #9416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9413 `Ca <- (Al<=0.4, Ba<=1, K<=0, Mg<=0.4, Na<=0.2) [RHS<=1]` | #9415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9414 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #9424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9429 `Ca <- (Al<=0.1, Mg<=0.9, Na<=0.5, Si<=0.2) [RHS<=1]` | #9432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9438 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.2, Si<=0.2) [RHS<=1]` | #9466 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9561 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #9489, #9523, #9533, #9562, #9587, #9595, #9600, #9602, #9603, #9604, #9607, #9608, #9610, #9618, #9620, #9623, #9624, #9630, #9633, #9635, #9636, #9637, #9638, #9639, #9640, #9641, #9642, #9651, #9652, #9657, #9660, #9662, #9683, #9690, #9695, #9697, #9703, #9708, #9709, #9724, #9731, #9742, #9744, #9745, #9746, #9752, #9754, #9755, #9756, #9757, #9759, #9760, #9766, #9774, #9812, #9813, #9815, #9922, #9923, #9934, #9950 | condizione ridondante × 52; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ca, soglia 0 | #9492 `Ca <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.3, Si<=0.3) [RHS<=0]` | #9698, #9718, #9725 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #9498 `Ca <- (Al<=0.1, ID<=9, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #9699, #9726 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #9743 `Ca <- (Al<=0.8, ID<=3, K<=0, Mg<=0.1, Si<=0.1) [RHS<=0]` | #9567, #9696, #9704, #9705, #9706, #9733, #9734, #9751, #9916, #9920, #9926, #9939, #9942, #9943, #9947 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 7 |
| RHS=Ca, soglia 0 | #9611 `Ca <- (Al<=0.6, ID<=3, K<=0, Mg<=0.1, Na<=0.4) [RHS<=0]` | #9710, #9711, #9712, #9713, #9917, #9936, #9937 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #9938 `Ca <- (ID<=3, K<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=0]` | #9707 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9975 `Ca <- (Al<=0, Mg<=0.1, Na<=0.1, Si<=0.2) [RHS<=0]` | #9791, #9795, #9797, #9840, #9976 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9823 `Ca <- (Al<=0.1, K<=0, Mg<=0, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0]` | #9833 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9825 `Ca <- (Al<=0.2, K<=0, Mg<=0, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0]` | #9846, #9853 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #9940 `Ca <- (ID<=3, K<=0.5, Mg<=0.2, Na<=0.2, Si<=0.2) [RHS<=0]` | #9944, #9946 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 3 | #10000 `Ba <- (Mg<=0.9) [RHS<=3]` | #10002 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #10009 `Ba <- (Type<=9) [RHS<=3]` | #10001, #10003, #10005, #10006, #10007 | sbilanciata × 5 |
| RHS=Ba, soglia 2 | #10247 `Ba <- (ID<=9, Na<=0.9, Si<=0.9) [RHS<=2]` | #10010, #10064, #10066, #10160 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #10011 `Ba <- (Al<=0.2, Na<=0.9, Si<=0.1) [RHS<=2]` | #10030, #10040 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #10156 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #10012, #10080, #10187 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10026 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #10013, #10205 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10015 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #10032, #10069, #10181 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10016 `Ba <- (Al<=0.7, Na<=0, Si<=0.9) [RHS<=2]` | #10231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10062 `Ba <- (Al<=0.1, Mg<=0.7, Type<=1) [RHS<=2]` | #10022, #10061, #10095, #10119, #10124, #10146, #10147, #10165, #10175, #10177, #10195, #10197, #10203, #10213, #10223, #10226, #10248 | condizione ridondante × 10; sbilanciata × 7 |
| RHS=Ba, soglia 2 | #10212 `Ba <- (Al<=0.9, Ca<=3, Mg<=0.9, Na<=0.5) [RHS<=2]` | #10023, #10033 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10024 `Ba <- (Al<=0.9, Na<=0.4, Type<=0) [RHS<=2]` | #10174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10025 `Ba <- (Al<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #10224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10027 `Ba <- (Al<=0, Na<=0.9, Type<=4) [RHS<=2]` | #10120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10110 `Ba <- (Na<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #10028, #10208 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10031 `Ba <- (Al<=0, Si<=0.9, Type<=1) [RHS<=2]` | #10041, #10103, #10182 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10114 `Ba <- (Ca<=2, Mg<=0.9, Si<=0.9) [RHS<=2]` | #10034, #10045, #10046, #10073, #10081, #10090, #10167, #10185, #10192, #10193, #10217, #10249 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10077 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #10035, #10039, #10056, #10071, #10087, #10091, #10107, #10140 | condizione ridondante × 8 |
| RHS=Ba, soglia 2 | #10159 `Ba <- (K<=0.5, Mg<=0.9, Na<=0.6) [RHS<=2]` | #10036, #10049, #10084, #10094, #10190, #10211, #10214 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10037 `Ba <- (Ca<=0, Na<=0.6) [RHS<=2]` | #10112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10038 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #10129 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10186 `Ba <- (Al<=0.2, Ca<=1, Si<=0.9, Type<=4) [RHS<=2]` | #10042, #10082, #10088, #10100, #10125, #10171, #10172, #10209, #10227 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10098 `Ba <- (Al<=0.3, K<=0.9, Si<=0.9, Type<=1) [RHS<=2]` | #10043, #10044 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10144 `Ba <- (Ca<=3, Mg<=0.9, Na<=0.2) [RHS<=2]` | #10047, #10157 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10158 `Ba <- (K<=0.1, Mg<=0.9, Na<=0.9) [RHS<=2]` | #10048, #10206 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10138 `Ba <- (K<=0.9, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #10050, #10072, #10083, #10101 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10219 `Ba <- (K<=0.9, Mg<=0.9, Si<=0.1) [RHS<=2]` | #10051, #10105, #10106, #10150, #10180, #10184 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10113 `Ba <- (Ca<=3, Mg<=0.9, Si<=0.2) [RHS<=2]` | #10052, #10067, #10068, #10127, #10132, #10141, #10149, #10151, #10220 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #10143 `Ba <- (Ca<=4, Mg<=0.9, Na<=0.1) [RHS<=2]` | #10053, #10116 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10054 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #10070, #10086, #10126 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10057 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #10085, #10133 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10131 `Ba <- (Al<=0.2, K<=0.8, Na<=0.8, Si<=0.7) [RHS<=2]` | #10058, #10128, #10130 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #10059 `Ba <- (Ca<=2, K<=0.1, Type<=2) [RHS<=2]` | #10173, #10200, #10201 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10135 `Ba <- (K<=0, Mg<=0.9) [RHS<=2]` | #10060, #10179 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10222 `Ba <- (Al<=0, Ca<=4, Type<=1) [RHS<=2]` | #10063, #10225 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10074 `Ba <- (Ca<=1, K<=0.2, Na<=0.6) [RHS<=2]` | #10207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10145 `Ba <- (Ca<=1, Mg<=0.9, Na<=0.4) [RHS<=2]` | #10075, #10166, #10233 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10076 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #10078, #10142, #10237 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10079 `Ba <- (K<=0.2, Na<=0.9, Si<=0.9) [RHS<=2]` | #10236 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10183 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #10089 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10092 `Ba <- (Al<=0.2, Ca<=4, Mg<=0.9, Si<=0.3) [RHS<=2]` | #10210, #10228 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10136 `Ba <- (K<=0.9, Na<=0.9, Si<=0.9, Type<=3) [RHS<=2]` | #10097, #10102, #10137, #10139, #10189 | sbilanciata × 5 |
| RHS=Ba, soglia 2 | #10243 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #10099, #10216 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10168 `Ba <- (Al<=0.1, K<=0.3, Mg<=0.9) [RHS<=2]` | #10104, #10196 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10108 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #10229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10117 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.6) [RHS<=2]` | #10118, #10123, #10170, #10204 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10121 `Ba <- (Al<=0.9, K<=0.6, Si<=0.4) [RHS<=2]` | #10238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10122 `Ba <- (Al<=0.9, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #10194 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10134 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #10202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10152 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #10221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10164 `Ba <- (ID<=9, K<=0.1, Mg<=0.9) [RHS<=2]` | #10191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10169 `Ba <- (Al<=0.2, K<=0.1, Mg<=0.9) [RHS<=2]` | #10178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10230 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #10188 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10244 `Ba <- (K<=0.1, Si<=0.9) [RHS<=2]` | #10246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10254 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #10577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10310 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #10256, #10270, #10280, #10355, #10518, #10562, #10567, #10607, #10623 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #10533 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #10257 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10319 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #10258, #10553 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10259 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #10264, #10413, #10573, #10671 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10261 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #10415, #10675 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10465 `Ba <- (Al<=0.7, ID<=9, Na<=0.4, Si<=0.9) [RHS<=1]` | #10268, #10315, #10316, #10367, #10487, #10500, #10522, #10658 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10576 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #10269, #10495 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10483 `Ba <- (Ca<=0, Mg<=0.9, Si<=0.9) [RHS<=1]` | #10271, #10286, #10299, #10320, #10346, #10347, #10348, #10350, #10352, #10353, #10395, #10396, #10397, #10398, #10399, #10402, #10403, #10416, #10417, #10418, #10419, #10420, #10421, #10422, #10423, #10424, #10429, #10430, #10431, #10433, #10434, #10436, #10497, #10515, #10526, #10535, #10536, #10537, #10538, #10539, #10540, #10541, #10542, #10570, #10584, #10599, #10600, #10608, #10613, #10615, #10643, #10668, #10669 | condizione ridondante × 46; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ba, soglia 1 | #10371 `Ba <- (Al<=0.1, Ca<=1, K<=0.3, Mg<=0.3) [RHS<=1]` | #10272, #10273, #10292 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10276 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #10277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10569 `Ba <- (Ca<=1, K<=0.7, Na<=0.4, Type<=0) [RHS<=1]` | #10278, #10389, #10528 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10336 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #10279, #10309, #10597, #10629, #10630, #10632 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10294 `Ba <- (Ca<=1, K<=0.8, Na<=0.6, Si<=0.3) [RHS<=1]` | #10282, #10473, #10612, #10659 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10284 `Ba <- (Ca<=1, Mg<=0.9, Na<=0.8, Si<=0.4) [RHS<=1]` | #10391, #10440 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10481 `Ba <- (Ca<=2, Mg<=0.9, Si<=0.1) [RHS<=1]` | #10285, #10291, #10321, #10330, #10447, #10688 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #10664 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #10287, #10339, #10341 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10482 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #10288, #10393, #10444 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10689 `Ba <- (Al<=0.9, K<=0.9, Mg<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #10289, #10290, #10303, #10372, #10373, #10685, #10686 | sbilanciata × 7 |
| RHS=Ba, soglia 1 | #10665 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #10293, #10332, #10342, #10354, #10503, #10663 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10511 `Ba <- (Al<=0.9, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #10295, #10296, #10305, #10329, #10334, #10432, #10504, #10506, #10618, #10660, #10661 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #10509 `Ba <- (Al<=0.7, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #10297, #10304, #10306, #10333, #10472, #10611 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10508 `Ba <- (Al<=0.9, K<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #10298, #10328 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10494 `Ba <- (ID<=9, K<=0.4, Si<=0.9) [RHS<=1]` | #10302, #10322, #10323, #10361, #10365, #10412, #10428, #10475, #10546, #10621, #10652, #10653, #10655 | condizione ridondante × 13 |
| RHS=Ba, soglia 1 | #10308 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #10388, #10527, #10561, #10606, #10622 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10680 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #10311, #10462 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10463 `Ba <- (Al<=0.7, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #10312, #10363, #10466, #10470, #10502 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10580 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #10313, #10468, #10523, #10550 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10366 `Ba <- (Ca<=2, ID<=4, Na<=0.5, Si<=0.9) [RHS<=1]` | #10314, #10457, #10458, #10459, #10464 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10530 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #10317, #10529, #10552 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10318 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #10646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10453 `Ba <- (Al<=0.4, ID<=9, K<=0.1) [RHS<=1]` | #10324, #10456, #10563, #10579, #10602, #10603, #10656 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10325 `Ba <- (Al<=0.1, ID<=4, Na<=0.9, Type<=0) [RHS<=1]` | #10460, #10520 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10575 `Ba <- (ID<=4, K<=0.9, Na<=0.4) [RHS<=1]` | #10326, #10461, #10683 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10338 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #10631 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10605 `Ba <- (Ca<=2, Na<=0.6, Si<=0.1, Type<=4) [RHS<=1]` | #10340, #10343, #10425, #10426 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10609 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #10344, #10400, #10401, #10404, #10427, #10543 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10514 `Ba <- (Al<=0.5, Ca<=0, Na<=0.4) [RHS<=1]` | #10351, #10435, #10498, #10499, #10517, #10572, #10583, #10586, #10587, #10588, #10601, #10610, #10666, #10667 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 1 | #10636 `Ba <- (Al<=0.3, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #10356, #10446 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10634 `Ba <- (Al<=0.4, Mg<=0.9, Si<=0.5, Type<=0) [RHS<=1]` | #10357 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10635 `Ba <- (Al<=0.6, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #10358, #10359 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10386 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #10360 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10555 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #10362, #10640, #10649 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10560 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #10364, #10469, #10471, #10501, #10557, #10641, #10651 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10633 `Ba <- (Al<=0.8, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=1]` | #10374, #10380, #10387 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10547 `Ba <- (K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #10375, #10382, #10450, #10519, #10687 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10493 `Ba <- (ID<=9, K<=0.9, Si<=0.1) [RHS<=1]` | #10376, #10554 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10673 `Ba <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #10394, #10674 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10490 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #10406, #10443, #10638, #10670 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10491 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #10407, #10677 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10409 `Ba <- (Al<=0.4, K<=0.3, Mg<=0.9, Si<=0.1) [RHS<=1]` | #10408, #10449, #10507 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10489 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #10410, #10441, #10448, #10492, #10510, #10596, #10637, #10672 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10411 `Ba <- (Al<=0.1, ID<=9, Mg<=0.9) [RHS<=1]` | #10521 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10616 `Ba <- (Al<=0, Ca<=1, K<=0.1) [RHS<=1]` | #10442, #10626, #10644 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10452 `Ba <- (Al<=0.6, ID<=9, K<=0) [RHS<=1]` | #10604, #10657 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10558 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #10467, #10476, #10480, #10642, #10650, #10654 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #10556 `Ba <- (Al<=0.4, ID<=9, Si<=0.5) [RHS<=1]` | #10474, #10559 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10578 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #10486, #10496, #10681, #10682 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10531 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #10551 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10564 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #10532 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10692 `Ba <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0]` | #10806, #10812, #10911, #10918 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #10694 `Ba <- (Al<=0.8, ID<=2, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #10708, #10859 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10863 `Ba <- (Al<=0.3, ID<=2, K<=0.9, Si<=0.1) [RHS<=0]` | #10695, #10757, #10764, #10765, #10766, #10767, #10770, #10800, #10802, #10847, #10848, #10913, #10914, #10928 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #10696 `Ba <- (Al<=0.3, ID<=9, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0]` | #10754, #10755, #10769, #10801, #10903 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 0 | #10699 `Ba <- (Al<=0.3, Na<=0.1, Si<=0) [RHS<=0]` | #10701, #10745, #10783, #10867, #10884, #10887 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10773 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=0.9) [RHS<=0]` | #10707, #10807, #10809, #10821 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10709 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #10784 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10710 `Ba <- (Al<=0, K<=0.3, Na<=0.9, Si<=0.4) [RHS<=0]` | #10817, #10837, #10838 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10711 `Ba <- (Al<=0.1, K<=0.3, Na<=0.9, Si<=0.1) [RHS<=0]` | #10839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10712 `Ba <- (Al<=0.1, K<=0, Na<=0.9, Si<=0.2) [RHS<=0]` | #10840 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10720 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #10782, #10819, #10836 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #10721 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #10785 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10897 `Ba <- (Al<=0.1, ID<=8, K<=0) [RHS<=0]` | #10727, #10730, #10762, #10775, #10862, #10890, #10933 | condizione ridondante × 7 |
| RHS=Ba, soglia 0 | #10733 `Ba <- (Al<=0.1, ID<=9, K<=0.7, Na<=0.1) [RHS<=0]` | #10751, #10758, #10803, #10853 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #10744 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #10852 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10752 `Ba <- (Al<=0.2, ID<=8, K<=0.9, Na<=0.8, Si<=0.1) [RHS<=0]` | #10753, #10768 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10761 `Ba <- (Al<=0.1, K<=0, Na<=0.9, Si<=0.4, Type<=0) [RHS<=0]` | #10781, #10818, #10929 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #10779 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #10786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10915 `Ba <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0]` | #10798, #10799, #10846 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #10916 `Ba <- (Al<=0.1, ID<=9, Na<=0.5, Si<=0.1) [RHS<=0]` | #10849, #10926 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #10934 `Fe <- (Mg<=0.9) [RHS<=1]` | #10936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #10940 `Fe <- (RI<=0.9) [RHS<=1]` | #10935, #10937, #10939, #10941, #10943 | sbilanciata × 5 |
| RHS=Fe, soglia 0 | #11031 `Fe <- (Al<=0.2, ID<=7) [RHS<=0]` | #10945 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11034 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #10946, #10949, #10989, #11039, #11076 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11033 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #10947, #10990, #11040, #11089 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #10948 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #11109, #11156 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #10952 `Fe <- (Al<=0.9, Na<=0.3, Si<=0.3) [RHS<=0]` | #10951, #11055 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #10954 `Fe <- (Al<=0.4, Na<=0.8, Si<=0.4) [RHS<=0]` | #10953, #10982, #10999, #11011, #11044, #11114 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #10969 `Fe <- (Al<=0.4, Si<=0.2, Type<=2) [RHS<=0]` | #10955, #10976, #10984 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #11052 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #10956, #11012, #11122 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #10968 `Fe <- (Al<=0.3, Si<=0.4, Type<=2) [RHS<=0]` | #10957, #10975, #10983, #11061 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #11140 `Fe <- (Ca<=1, Mg<=0.1) [RHS<=0]` | #10958, #11099, #11118 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #10959 `Fe <- (Mg<=0.9, Na<=0) [RHS<=0]` | #11000, #11001, #11013, #11029, #11054 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #10985 `Fe <- (Al<=0.7, Mg<=0.9, Si<=0.1) [RHS<=0]` | #10960, #10971, #10977, #11135 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #10961 `Fe <- (Mg<=0.9, Si<=0.4, Type<=0) [RHS<=0]` | #10970, #11136 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11097 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #10962, #10966, #10981, #11007, #11030, #11041, #11042, #11043, #11059, #11068, #11111 | condizione ridondante × 11 |
| RHS=Fe, soglia 0 | #11095 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #10963, #10987, #10993, #10994, #10996, #11002, #11003, #11005, #11017, #11063, #11091, #11093, #11100, #11102, #11110, #11127, #11128, #11130, #11132, #11141, #11164, #11165 | condizione ridondante × 17; sbilanciata × 5 |
| RHS=Fe, soglia 0 | #10967 `Fe <- (Al<=0.2, Si<=0.5, Type<=2) [RHS<=0]` | #10974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11150 `Fe <- (Ca<=0, K<=0.5, Si<=0.4) [RHS<=0]` | #10972, #10992, #10997, #11010, #11121 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #10973 `Fe <- (Al<=0.2, Ca<=0, Si<=0.9) [RHS<=0]` | #11143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10978 `Fe <- (Ca<=1, K<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #11015, #11049 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11151 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #10979, #11116 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11146 `Fe <- (Ca<=0, Na<=0.3, Si<=0.4) [RHS<=0]` | #10980, #10998 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11070 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #10986, #11057, #11073, #11079, #11138 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11021 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #10988, #10995, #11020, #11037, #11071, #11117, #11131 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11119 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #10991, #11009, #11016, #11074, #11120, #11134, #11137, #11139, #11144 | condizione ridondante × 9 |
| RHS=Fe, soglia 0 | #11064 `Fe <- (ID<=9, K<=0.3, Si<=0.6) [RHS<=0]` | #11004, #11045, #11062, #11065, #11094, #11129, #11142 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11163 `Fe <- (ID<=9, Na<=0.4, Si<=0.7) [RHS<=0]` | #11006 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11008 `Fe <- (Ca<=2, ID<=9, Si<=0.1) [RHS<=0]` | #11086, #11092 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11018 `Fe <- (Al<=0.3, ID<=9, Mg<=0.9) [RHS<=0]` | #11038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11019 `Fe <- (Al<=0.4, ID<=6, Mg<=0.9) [RHS<=0]` | #11051, #11084 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11023 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #11103 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11024 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #11147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11026 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #11025, #11067 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11027 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #11148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11069 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #11035, #11090 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11082 `Fe <- (Al<=0.3, ID<=7, Si<=0.9) [RHS<=0]` | #11046, #11083 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11088 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #11047, #11077, #11108, #11123, #11125, #11155 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11124 `Fe <- (Ca<=2, ID<=4, K<=0.7) [RHS<=0]` | #11048, #11126, #11157 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11107 `Fe <- (Al<=0.2, Ca<=0, ID<=9) [RHS<=0]` | #11050 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11158 `Fe <- (K<=0.1, Si<=0) [RHS<=0]` | #11053 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11159 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #11060, #11133, #11149 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #11075 `Fe <- (ID<=9, K<=0.1) [RHS<=0]` | #11066 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11096 `Fe <- (Ca<=1, K<=0.1, Na<=0, Type<=3) [RHS<=0]` | #11106 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11098 `Fe <- (Al<=0, Mg<=0.9) [RHS<=0]` | #11166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11101 `Fe <- (ID<=2, Mg<=0.9, Na<=0.9) [RHS<=0]` | #11154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11104 `Fe <- (Al<=0.4, Ca<=1, K<=0.1, Na<=0.9) [RHS<=0]` | #11115 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #11174 `Type <- (RI<=0.9) [RHS<=6]` | #11169, #11171, #11173, #11175, #11176 | sbilanciata × 5 |
| RHS=Type, soglia 5 | #11177 `Type <- (K<=0.9, Na<=0, Si<=0.3) [RHS<=5]` | #11179, #11185, #11188 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 5 | #11178 `Type <- (K<=0.9, Na<=0.1, Si<=0.2) [RHS<=5]` | #11180, #11187 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 5 | #11181 `Type <- (Al<=0.9, Na<=0.1, Si<=0.1) [RHS<=5]` | #11186, #11193 | sbilanciata × 2 |
| RHS=Type, soglia 5 | #11189 `Type <- (Ca<=2, Na<=0.1, Si<=0.2) [RHS<=5]` | #11192 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 4 | #11203 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #11196, #11199, #11205, #11208, #11212 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #11245 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #11274 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11313 `Type <- (ID<=8, K<=0.9, Na<=0.3) [RHS<=1]` | #11294, #11326, #11387, #11401 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #11295 `Type <- (ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1]` | #11302 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11297 `Type <- (Al<=0.9, ID<=3, Na<=0.9) [RHS<=1]` | #11315, #11327, #11389 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11298 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #11306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11300 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #11376 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11312 `Type <- (ID<=7, K<=0.9, Na<=0.5) [RHS<=1]` | #11301, #11325, #11386 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #11335 `Type <- (Ca<=1, ID<=3, K<=0.3) [RHS<=1]` | #11307, #11310 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #11343 `Type <- (Ca<=0, ID<=6) [RHS<=1]` | #11308, #11336, #11347, #11390 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #11311 `Type <- (ID<=2, K<=0.9, Na<=0.9) [RHS<=1]` | #11324, #11385 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #11314 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #11321, #11339, #11348, #11388 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #11333 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #11318, #11338, #11344, #11346, #11362 | condizione ridondante × 5 |
| RHS=Type, soglia 1 | #11319 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #11358, #11366, #11378 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11377 `Type <- (Al<=0.2, Ca<=1, ID<=9, Na<=0.5) [RHS<=1]` | #11330, #11354, #11397 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #11331 `Type <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=1]` | #11407 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11334 `Type <- (ID<=9, K<=0, Si<=0.4) [RHS<=1]` | #11360, #11361, #11368 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11337 `Type <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #11393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11380 `Type <- (ID<=9, Mg<=0.6) [RHS<=1]` | #11340, #11353, #11382, #11410 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #11364 `Type <- (Al<=0.8, ID<=2) [RHS<=1]` | #11379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11370 `Type <- (Al<=0.7, ID<=7, Si<=0.4) [RHS<=1]` | #11373, #11383, #11384, #11400 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Type, soglia 1 | #11371 `Type <- (Al<=0.9, ID<=7, Si<=0.1) [RHS<=1]` | #11374 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11372 `Type <- (Al<=0.2, ID<=9, Si<=0.6) [RHS<=1]` | #11395 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11404 `Type <- (ID<=7, Na<=0.8, Si<=0.4) [RHS<=1]` | #11392, #11394, #11405 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 1 | #11398 `Type <- (Al<=0.9, ID<=8, Na<=0.5, Si<=0.9) [RHS<=1]` | #11399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11413 `Type <- (Al<=0.9, ID<=1, Na<=0.7) [RHS<=0]` | #11535, #11550, #11553, #11562, #11633 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Type, soglia 0 | #11416 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #11429, #11524, #11554, #11635, #11641 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #11467 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #11417, #11555, #11636, #11642, #11644 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #11419 `Type <- (Al<=0.9, ID<=2, Na<=0.2) [RHS<=0]` | #11538, #11557, #11563, #11638 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 0 | #11434 `Type <- (ID<=3, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0]` | #11420, #11426, #11450, #11500, #11521, #11527, #11569, #11576 | sbilanciata × 6; condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11444 `Type <- (ID<=6, Mg<=0, Na<=0.1, Si<=0.8) [RHS<=0]` | #11421, #11473, #11532, #11546, #11548, #11603 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11631 `Type <- (Al<=0.3, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0]` | #11422 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11436 `Type <- (ID<=4, Mg<=0, Na<=0.7, Si<=0.8) [RHS<=0]` | #11423, #11442, #11451, #11452, #11605 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11427 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #11428, #11435, #11443, #11453, #11476, #11479, #11530 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11454 `Type <- (ID<=4, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=0]` | #11437, #11528 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #11552 `Type <- (ID<=2, K<=0, Na<=0.9) [RHS<=0]` | #11448, #11566 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11510 `Type <- (Ca<=1, ID<=4, K<=0.4, Mg<=0) [RHS<=0]` | #11457 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11472 `Type <- (ID<=7, K<=0, Mg<=0, Si<=0.2) [RHS<=0]` | #11458, #11480, #11481, #11482, #11508, #11509, #11511, #11539, #11540, #11545, #11559, #11582, #11597, #11616, #11618 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Type, soglia 0 | #11516 `Type <- (ID<=4, Mg<=0, Si<=0.1) [RHS<=0]` | #11474, #11602, #11604 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #11567 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #11507, #11607, #11617 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #11522 `Type <- (Al<=0.5, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #11523 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11525 `Type <- (Al<=0.4, ID<=4, Mg<=0.2, Na<=0.3) [RHS<=0]` | #11526 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11551 `Type <- (ID<=2, K<=0.3, Na<=0.4) [RHS<=0]` | #11634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11639 `Type <- (ID<=1, Na<=0.7, Si<=0.9) [RHS<=0]` | #11558, #11591 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11615 `Type <- (Al<=0.8, ID<=8, K<=0, Mg<=0) [RHS<=0]` | #11590, #11621, #11622, #11623 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11613 `Type <- (Al<=0.8, ID<=2, K<=0) [RHS<=0]` | #11626 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11624 `Type <- (Al<=0.8, ID<=4, K<=0.3, Mg<=0) [RHS<=0]` | #11627, #11628 | sbilanciata × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Fe, soglia RHS=1) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 10938 | `Fe <- (Si<=0.9) [RHS<=1]` | 945 |
| 10940 | `Fe <- (RI<=0.9) [RHS<=1]` | 1248 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 77.97%; il minimo è 77.97%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 11648 a 7062 regole riduce il termine quadratico di circa **2.7 volte** ((11648/7062)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 4811 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_43_1/soglia_9/rfd_potate_glass_43_1_soglia_9.csv`
