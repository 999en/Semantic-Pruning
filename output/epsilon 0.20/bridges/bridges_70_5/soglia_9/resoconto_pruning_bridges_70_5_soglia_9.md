# Potatura semantica delle RFD — bridges_70_5, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_bridges.csv`
- Dataset: `bridges_70_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 8961 |
| RFD dopo il pruning | 6352 |
| RFD rimosse | 2609 |
| Riduzione | 29.1% |
| Gruppi (RHS, soglia RHS) | 47 |
| Cluster totali | 6352 |
| Cluster con più di una RFD | 408 |
| Cluster da una sola RFD | 5944 |
| RFD con donor set vuoto (non fuse) | 5745 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.99x |

## Lettura del risultato

La riduzione è 29.1% (2609 regole su 8961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 408 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=TYPE, soglia RHS=7. Cluster di 7 regole; rappresentante scelta: #7776 `TYPE <- (LENGTH<=90, MATERIAL<=2, PURPOSE<=6, RIVER<=1) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 7776 | `TYPE <- (LENGTH<=90, MATERIAL<=2, PURPOSE<=6, RIVER<=1) [RHS<=7]` | 4 | 9 | 0.2250 | 0.0000 | **rappresentante** |
| 7777 | `TYPE <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=7]` | 4 | 9 | 0.2250 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 7786 | `TYPE <- (CLEAR-G<=9, LENGTH<=90, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=7]` | 5 | 9 | 0.2250 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #7786 ha 5 attributi LHS contro 4 di #7776, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=CLEAR-G, soglia RHS=0. Cluster di 9 regole; rappresentante scelta: #4274 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4274 | `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | 4 | 5 | 0.3667 | 0.0000 | **rappresentante** |
| 4351 | `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | 4 | 6 | 1.5000 | 0.1667 | sbilanciata (somma distanze 1.5000 contro 0.3667) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #4274 ha la somma di distanze minima (0.3667). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #4351 (1.5000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 9 | #1184 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=1) [RHS<=9]` | #1187 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 9 | #1195 `LOCATION <- (ERECTED<=7, LANES<=0.9, LENGTH<=90, RIVER<=1) [RHS<=9]` | #1188, #1189, #1191, #1193, #1194 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 8 | #1198 `LOCATION <- (ID<=1, LENGTH<=30, PURPOSE<=6, TYPE<=3) [RHS<=8]` | #1205, #1217, #1218, #1233, #1234, #1242, #1243, #1253 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #1206 `LOCATION <- (LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=8]` | #1200, #1215, #1228, #1256, #1259 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 8 | #1202 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #1216, #1231, #1248, #1258 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 8 | #1204 `LOCATION <- (CLEAR-G<=9, ID<=2, LENGTH<=50, PURPOSE<=6, SPAN<=3, T-OR-D<=9, TYPE<=6) [RHS<=8]` | #1213 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1207 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=1, SPAN<=5) [RHS<=8]` | #1209, #1222, #1237, #1241, #1244, #1246 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #1214 `LOCATION <- (ID<=2, LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #1219, #1220, #1221, #1238, #1245, #1247, #1254, #1255, #1257 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1308 `LOCATION <- (CLEAR-G<=9, ERECTED<=3, LANES<=0.9, LENGTH<=90, REL-L<=0) [RHS<=7]` | #1264, #1298, #1301, #1371 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #1268 `LOCATION <- (ID<=1, LENGTH<=20, RIVER<=9, SPAN<=5) [RHS<=7]` | #1265, #1266, #1302, #1325, #1327, #1328, #1329, #1339, #1345, #1346, #1362, #1369, #1376, #1379, #1397, #1404, #1411, #1419, #1450, #1462 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #1383 `LOCATION <- (LENGTH<=30, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #1269, #1275, #1277, #1280, #1287, #1305, #1306, #1307, #1315, #1318, #1323, #1326, #1363, #1372, #1393, #1425, #1427, #1428, #1447, #1448, #1467 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1281 `LOCATION <- (CLEAR-G<=9, ID<=2, LENGTH<=30, REL-L<=0, TYPE<=6) [RHS<=7]` | #1270, #1286, #1303, #1367, #1416, #1449, #1465 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 7 | #1276 `LOCATION <- (ID<=2, LENGTH<=20, RIVER<=9, SPAN<=5, TYPE<=6) [RHS<=7]` | #1321, #1357, #1365, #1413, #1420, #1456, #1457, #1469, #1470 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 7 | #1279 `LOCATION <- (CLEAR-G<=9, ID<=2, LENGTH<=40, PURPOSE<=6, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=7]` | #1437 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1343 `LOCATION <- (LANES<=0.9, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | #1282, #1283, #1312, #1337, #1344, #1386, #1408, #1417, #1431, #1441 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1293 `LOCATION <- (LANES<=0.9, LENGTH<=40, RIVER<=1, SPAN<=5) [RHS<=7]` | #1330, #1331, #1384, #1471, #1480 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #1474 `LOCATION <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=90, PURPOSE<=6, REL-L<=1) [RHS<=7]` | #1299, #1309, #1458 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #1304 `LOCATION <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=90, MATERIAL<=4, PURPOSE<=6, REL-L<=0) [RHS<=7]` | #1322, #1358 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #1338 `LOCATION <- (LENGTH<=90, PURPOSE<=6, REL-L<=0, RIVER<=1, TYPE<=5) [RHS<=7]` | #1364, #1370, #1378, #1381, #1398, #1405, #1412, #1433 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1342 `LOCATION <- (CLEAR-G<=9, LENGTH<=10, REL-L<=0, TYPE<=6) [RHS<=7]` | #1385, #1423, #1451 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #1426 `LOCATION <- (CLEAR-G<=9, ERECTED<=2, LENGTH<=90, REL-L<=0) [RHS<=7]` | #1348 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1360 `LOCATION <- (LANES<=0.9, LENGTH<=90, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=7]` | #1403, #1415, #1429, #1432, #1461 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1442 `LOCATION <- (CLEAR-G<=9, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=7]` | #1373 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #1730 `LOCATION <- (ERECTED<=2, LENGTH<=40, REL-L<=0) [RHS<=6]` | #1481, #1496, #1505, #1506, #1507, #1512, #1514, #1517, #1518, #1522, #1523, #1524, #1525, #1562, #1563, #1564, #1565, #1567, #1568, #1576, #1577, #1578, #1579, #1580, #1581, #1584, #1585, #1598, #1599, #1600, #1613, #1623, #1649, #1654, #1663, #1664, #1665, #1669, #1685, #1686, #1700, #1703, #1704, #1726, #1727, #1728, #1729, #1736, #1739, #1740, #1741, #1745, #1750, #1751, #1757, #1763, #1766 | condizione ridondante × 57 |
| RHS=LOCATION, soglia 6 | #1635 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #1485, #1497, #1531, #1566, #1675 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 6 | #1765 `LOCATION <- (LENGTH<=30, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=6]` | #1491, #1493, #1510, #1515, #1516, #1543, #1544, #1545, #1546, #1547, #1549, #1569, #1572, #1608, #1615, #1619, #1638, #1657, #1684, #1694, #1695, #1711, #1737, #1747, #1748 | condizione ridondante × 25 |
| RHS=LOCATION, soglia 6 | #1492 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #1500, #1501, #1513, #1553, #1554, #1555, #1557, #1558, #1570, #1587, #1591, #1609, #1617, #1626, #1631, #1650, #1653, #1658, #1667, #1697, #1702, #1708, #1733, #1753 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #1499 `LOCATION <- (CLEAR-G<=9, ID<=1, LENGTH<=90, PURPOSE<=6, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=6]` | #1681, #1689, #1764 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1551 `LOCATION <- (LANES<=0.9, LENGTH<=70, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #1533, #1552, #1637, #1648, #1680, #1705, #1734 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1560 `LOCATION <- (LANES<=0.9, LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #1561, #1643, #1678, #1692, #1723, #1735 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=LOCATION, soglia 6 | #1586 `LOCATION <- (ID<=1, LENGTH<=30, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=6]` | #1571, #1589, #1602, #1616, #1618, #1620, #1630, #1633, #1652, #1656, #1659, #1696, #1701, #1707, #1710, #1752, #1762 | condizione ridondante × 17 |
| RHS=LOCATION, soglia 6 | #1634 `LOCATION <- (LENGTH<=20, PURPOSE<=6, REL-L<=9, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #1588, #1651, #1712 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1632 `LOCATION <- (LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #1590, #1603, #1625, #1666, #1688, #1706, #1709, #1746, #1761 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #1902 `LOCATION <- (LENGTH<=20, REL-L<=0, RIVER<=9, TYPE<=4) [RHS<=5]` | #1777, #1785, #1789, #1801, #1816, #1818, #1820, #1822, #1831, #1836, #1842, #1845, #1849, #1860, #1869, #1877, #1883, #1887, #1905, #1907, #1917, #1927 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1828 `LOCATION <- (CLEAR-G<=9, LENGTH<=10, REL-L<=0, TYPE<=5) [RHS<=5]` | #1781, #1787, #1791, #1851, #1903, #1906, #1909, #1910 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #1788 `LOCATION <- (LENGTH<=10, RIVER<=9, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=5]` | #1794, #1814, #1827 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1886 `LOCATION <- (ID<=1, LENGTH<=20, REL-L<=0, RIVER<=9) [RHS<=5]` | #1790, #1815, #1817, #1819, #1821, #1824, #1835, #1837, #1840, #1843, #1846, #1850, #1861, #1872, #1879, #1884, #1893, #1913, #1915, #1919 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1914 `LOCATION <- (LENGTH<=20, PURPOSE<=6, RIVER<=9, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=5]` | #1881, #1918 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 4 | #1946 `LOCATION <- (LENGTH<=0, RIVER<=9, SPAN<=5, TYPE<=6) [RHS<=4]` | #2005, #2012 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 3 | #2071 `LOCATION <- (LENGTH<=0, RIVER<=9, SPAN<=5, TYPE<=4) [RHS<=3]` | #2054, #2060, #2072, #2079, #2115, #2117, #2128, #2135, #2141, #2143, #2162 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 8 | #2393 `PURPOSE <- (T-OR-D<=9) [RHS<=8]` | #2394, #2397, #2398, #2399, #2401, #2402 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 7 | #2404 `PURPOSE <- (ERECTED<=3, REL-L<=0, RIVER<=9, SPAN<=9) [RHS<=7]` | #2470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2405 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #2406, #2415, #2436, #2491 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2410 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #2442, #2456, #2465, #2496, #2497, #2525, #2526 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2412 `PURPOSE <- (ERECTED<=3, LENGTH<=90, SPAN<=5) [RHS<=7]` | #2413, #2414, #2419, #2439, #2515, #2540 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2484 `PURPOSE <- (LENGTH<=20, LOCATION<=0) [RHS<=7]` | #2418, #2420, #2542 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #2493 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, LOCATION<=9) [RHS<=7]` | #2423, #2505 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #2424 `PURPOSE <- (ERECTED<=4, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #2536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2476 `PURPOSE <- (ERECTED<=3, ID<=1, RIVER<=9, SPAN<=9) [RHS<=7]` | #2426, #2489 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2427 `PURPOSE <- (ERECTED<=3, LOCATION<=9, MATERIAL<=4, RIVER<=9) [RHS<=7]` | #2459, #2487 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #2545 `PURPOSE <- (ERECTED<=4, RIVER<=9, SPAN<=5) [RHS<=7]` | #2428 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2429 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #2462 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2550 `PURPOSE <- (ERECTED<=1, LENGTH<=90) [RHS<=7]` | #2433, #2510, #2518, #2529, #2551 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2437 `PURPOSE <- (ERECTED<=3, ID<=1, LENGTH<=90) [RHS<=7]` | #2513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2495 `PURPOSE <- (CLEAR-G<=9, ERECTED<=6, RIVER<=9, SPAN<=5) [RHS<=7]` | #2440, #2534 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #2531 `PURPOSE <- (LENGTH<=40, REL-L<=0, TYPE<=5) [RHS<=7]` | #2443 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2448 `PURPOSE <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=9, TYPE<=5) [RHS<=7]` | #2503 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2546 `PURPOSE <- (ERECTED<=6, RIVER<=9, SPAN<=3) [RHS<=7]` | #2454 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2492 `PURPOSE <- (ERECTED<=2, MATERIAL<=4, RIVER<=9) [RHS<=7]` | #2460, #2467 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #2539 `PURPOSE <- (ERECTED<=1, MATERIAL<=2) [RHS<=7]` | #2463, #2481 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #2464 `PURPOSE <- (ERECTED<=4, RIVER<=9, T-OR-D<=9, TYPE<=5) [RHS<=7]` | #2528 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2466 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #2533 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2468 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, ID<=1, LOCATION<=9) [RHS<=7]` | #2480, #2500, #2501 | sbilanciata × 3 |
| RHS=PURPOSE, soglia 7 | #2475 `PURPOSE <- (ERECTED<=4, ID<=1, RIVER<=9, SPAN<=5) [RHS<=7]` | #2502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2504 `PURPOSE <- (CLEAR-G<=9, LENGTH<=20, REL-L<=9, TYPE<=5) [RHS<=7]` | #2523 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2509 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #2532 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #2555 `PURPOSE <- (ERECTED<=3, LOCATION<=4, MATERIAL<=4, REL-L<=0, RIVER<=9, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #2556 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #2571 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, T-OR-D<=9, TYPE<=6) [RHS<=6]` | #2559 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #2564 `PURPOSE <- (ERECTED<=4, LOCATION<=4, MATERIAL<=2, REL-L<=0, T-OR-D<=9, TYPE<=6) [RHS<=6]` | #2566, #2589 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #2573 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, TYPE<=7) [RHS<=6]` | #2577, #2582, #2587 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #2604 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, TYPE<=5) [RHS<=4]` | #2594, #2598, #2600, #2601, #2605, #2621 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2985 `PURPOSE <- (ERECTED<=9, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #2623, #2695, #2779, #2812, #2835, #2845, #2865, #2869, #2896, #2908, #2970, #3018, #3120 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2630 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=4) [RHS<=0]` | #2769, #2817, #2818, #2819, #3084, #3118, #3119 | condizione ridondante × 7 |
| RHS=PURPOSE, soglia 0 | #2631 `PURPOSE <- (ERECTED<=4, ID<=1, LANES<=0.9, LOCATION<=4, MATERIAL<=2, T-OR-D<=9) [RHS<=0]` | #2712, #2765, #2899, #3097 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #2931 `PURPOSE <- (ERECTED<=1, LOCATION<=4, REL-L<=0, TYPE<=4) [RHS<=0]` | #2633, #2635, #2636, #2684, #2686, #2691, #2793, #2811, #2880, #2881, #2916, #2932, #2977, #2992, #3065, #3066, #3067, #3115, #3116, #3117, #3137, #3138 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #3113 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, LOCATION<=3) [RHS<=0]` | #2637, #2662, #2670, #2673, #2694, #2705, #2747, #2883, #2967 | condizione ridondante × 9 |
| RHS=PURPOSE, soglia 0 | #3034 `PURPOSE <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, REL-L<=1) [RHS<=0]` | #2638, #2975, #3111 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2639 `PURPOSE <- (LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=0]` | #2767, #2820, #2919, #3108 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #3106 `PURPOSE <- (ERECTED<=0, ID<=1, LOCATION<=9, REL-L<=0) [RHS<=0]` | #2651, #2652, #2790, #2871, #2986, #3134 | condizione ridondante × 6 |
| RHS=PURPOSE, soglia 0 | #2927 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=10, LOCATION<=9, T-OR-D<=9) [RHS<=0]` | #2654, #2928, #3091, #3092, #3107 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #2665 `PURPOSE <- (ERECTED<=2, ID<=1, LANES<=0.9, LOCATION<=4, MATERIAL<=2) [RHS<=0]` | #2661, #2681, #2717, #2718, #2884, #2900, #2904, #2921, #2922, #2923, #3021, #3100, #3101 | condizione ridondante × 13 |
| RHS=PURPOSE, soglia 0 | #2669 `PURPOSE <- (ERECTED<=5, ID<=1, LOCATION<=5, MATERIAL<=4, REL-L<=1, SPAN<=5, TYPE<=7) [RHS<=0]` | #2690, #2736, #2834, #2953 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #2696 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, LANES<=0.9, LOCATION<=4, MATERIAL<=4, REL-L<=0, SPAN<=5) [RHS<=0]` | #2674, #2702, #2703, #2708, #2863, #2867 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #3135 `PURPOSE <- (ERECTED<=0, LENGTH<=90) [RHS<=0]` | #2699, #2700, #2724, #2733, #2738, #2773, #2829, #2848, #2849, #2850, #2851, #2857, #2859, #2924, #2981, #3002, #3010, #3025, #3039, #3041, #3104, #3140, #3142, #3145 | condizione ridondante × 24 |
| RHS=PURPOSE, soglia 0 | #2707 `PURPOSE <- (ERECTED<=5, ID<=1, LANES<=0.9, LOCATION<=4, MATERIAL<=2, REL-L<=1, T-OR-D<=9) [RHS<=0]` | #2813, #2864 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #3098 `PURPOSE <- (ERECTED<=5, ID<=1, LOCATION<=4, MATERIAL<=4, SPAN<=5, TYPE<=7) [RHS<=0]` | #2716, #2822 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #2753 `PURPOSE <- (ERECTED<=4, LOCATION<=4, MATERIAL<=4, REL-L<=0, T-OR-D<=9, TYPE<=4) [RHS<=0]` | #2725, #2727, #2838, #2877 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #2832 `PURPOSE <- (LANES<=0.9, LENGTH<=90, LOCATION<=0) [RHS<=0]` | #2728, #2944, #2951, #2973, #2974, #3032, #3035 | condizione ridondante × 7 |
| RHS=PURPOSE, soglia 0 | #2751 `PURPOSE <- (LANES<=0.9, LENGTH<=0, LOCATION<=9, REL-L<=1, SPAN<=5) [RHS<=0]` | #2752 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2792 `PURPOSE <- (ERECTED<=2, LOCATION<=5, REL-L<=0, SPAN<=3, T-OR-D<=9) [RHS<=0]` | #2794, #2872, #2976, #2988, #3131 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2816 `PURPOSE <- (ERECTED<=0, ID<=1, MATERIAL<=4, RIVER<=9, TYPE<=7) [RHS<=0]` | #2840 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2836 `PURPOSE <- (ERECTED<=5, LOCATION<=5, MATERIAL<=4, REL-L<=0, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #2968 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2895 `PURPOSE <- (ERECTED<=9, LANES<=0.9, LENGTH<=90, LOCATION<=5) [RHS<=0]` | #2839, #3079, #3122, #3130 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #2980 `PURPOSE <- (ERECTED<=3, LANES<=0.9, LOCATION<=4, MATERIAL<=2, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #2842, #2843, #2866 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #2942 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #2890, #2901, #2914, #2920, #2925, #3052, #3132 | condizione ridondante × 7 |
| RHS=PURPOSE, soglia 0 | #2893 `PURPOSE <- (ERECTED<=9, LENGTH<=90, LOCATION<=5, MATERIAL<=2, T-OR-D<=9) [RHS<=0]` | #3061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2954 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, LOCATION<=4, REL-L<=1) [RHS<=0]` | #2917 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2946 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=0, RIVER<=9) [RHS<=0]` | #3112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 80 | #3171 `LENGTH <- (ERECTED<=0, LANES<=0.9, LOCATION<=2, PURPOSE<=6) [RHS<=80]` | #3148, #3149, #3150, #3151, #3152, #3153, #3154, #3155, #3156, #3158, #3159, #3160, #3162, #3163, #3164, #3165, #3166, #3167, #3168, #3169, #3170, #3172, #3173, #3174, #3175, #3176, #3177, #3178, #3179, #3180, #3181, #3183, #3184, #3185, #3186, #3187, #3188, #3189, #3190, #3191 | condizione ridondante × 40 |
| RHS=LANES, soglia 0 | #3473 `LANES <- (ERECTED<=3, LENGTH<=30, RIVER<=9) [RHS<=0]` | #3430, #3435, #3436, #3437, #3438, #3439, #3440, #3451, #3457, #3459, #3460, #3461, #3467, #3470, #3471, #3472, #3475, #3478, #3480, #3484, #3489, #3492, #3500, #3505, #3510, #3512, #3526, #3534, #3543, #3550, #3553, #3559, #3571, #3573, #3575, #3584, #3586, #3587, #3595, #3601, #3603, #3606, #3608, #3610, #3621, #3625, #3626, #3627, #3637, #3640, #3650, #3670, #3681, #3690, #3696, #3701, #3707, #3713, #3738, #3742, #3747, #3751, #3759, #3765, #3766, #3768, #3778, #3790, #3794, #3796, #3797, #3806, #3816, #3818, #3819, #3826, #3831, #3837, #3839, #3841, #3849, #3853, #3856, #3861, #3863, #3864, #3865, #3880, #3881, #3886, #3895, #3908, #3911, #3920, #3924, #3925, #3934, #3936, #3943, #3944, #3965, #3972, #3981, #3996, #4004, #4014, #4020, #4023, #4028, #4029, #4031, #4034, #4056, #4058, #4060, #4064, #4086, #4119 | condizione ridondante × 111; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=LANES, soglia 0 | #3582 `LANES <- (LENGTH<=40, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #3431, #3482, #3540, #3618, #3703, #3789, #3828, #3969, #4040 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3432 `LANES <- (CLEAR-G<=9, ERECTED<=1, LOCATION<=9, MATERIAL<=4, REL-L<=0, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #3962 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #4107 `LANES <- (LENGTH<=40, LOCATION<=0, PURPOSE<=6) [RHS<=0]` | #3441, #3518, #3581, #3613, #3620, #3937, #4033, #4041, #4042, #4044, #4045, #4093, #4108 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3442 `LANES <- (CLEAR-G<=9, ERECTED<=1, REL-L<=1, RIVER<=1, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #3443, #3642, #3666 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3711 `LANES <- (ID<=1, LENGTH<=90, LOCATION<=0, T-OR-D<=9) [RHS<=0]` | #3446, #3525, #3544, #3545, #3597, #3656, #3956, #4027 | condizione ridondante × 8 |
| RHS=LANES, soglia 0 | #3639 `LANES <- (ID<=1, LENGTH<=0, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #3447, #3454, #3455, #3507, #3508, #3513, #3514, #3515, #3516, #3531, #3532, #3561, #3562, #3612, #3632, #3661, #3663, #3665, #3672, #3673, #3684, #3714, #3717, #3836, #3846, #3847, #3848, #3860, #3968, #3974, #3980, #3991, #3993, #3997, #4072 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=LANES, soglia 0 | #4116 `LANES <- (ERECTED<=3, LENGTH<=10) [RHS<=0]` | #3448, #3452, #3458, #3466, #3469, #3477, #3479, #3481, #3488, #3502, #3527, #3555, #3564, #3589, #3617, #3655, #3687, #3731, #3758, #3763, #3771, #3803, #3811, #3812, #3844, #3857, #3932, #3942, #3957, #3983, #4009, #4076, #4091 | condizione ridondante × 33 |
| RHS=LANES, soglia 0 | #3449 `LANES <- (ERECTED<=1, LENGTH<=90, SPAN<=3) [RHS<=0]` | #3643, #3667, #3692, #3949, #4010, #4083 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3450 `LANES <- (ERECTED<=5, LENGTH<=30, SPAN<=5) [RHS<=0]` | #3456, #3465, #3468, #3485, #3486, #3490, #3528, #3563, #3590, #3634, #3685, #3708, #3743, #3884, #3989, #4036 | condizione ridondante × 16 |
| RHS=LANES, soglia 0 | #3520 `LANES <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=9, REL-L<=0, TYPE<=5) [RHS<=0]` | #3453, #3497, #3537, #3674, #3718, #4069 | condizione ridondante × 6 |
| RHS=LANES, soglia 0 | #3745 `LANES <- (ERECTED<=2, LENGTH<=70, LOCATION<=9) [RHS<=0]` | #3483, #3503, #3509, #3511, #3530, #3542, #3549, #3552, #3567, #3598, #3602, #3604, #3607, #3609, #3611, #3633, #3645, #3659, #3682, #3683, #3702, #3716, #3749, #3800, #3817, #3830, #3855, #3879, #3907, #3909, #3919, #3923, #3935, #3964, #3966, #4011, #4053, #4061, #4062, #4063, #4073, #4118 | condizione ridondante × 41; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #4096 `LANES <- (ID<=1, LENGTH<=40, LOCATION<=0) [RHS<=0]` | #3487, #3657, #3933, #3982 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #3491 `LANES <- (ERECTED<=7, LENGTH<=30, PURPOSE<=6, RIVER<=9) [RHS<=0]` | #3493, #3501, #3529, #3547, #3551, #3560, #3572, #3574, #3594, #3616, #3622, #3631, #3638, #3644, #3651, #3653, #3654, #3669, #3680, #3688, #3689, #3691, #3693, #3694, #3695, #3699, #3704, #3705, #3706, #3732, #3733, #3734, #3735, #3737, #3739, #3740, #3741, #3760, #3764, #3767, #3769, #3770, #3793, #3798, #3807, #3809, #3820, #3821, #3822, #3823, #3824, #3825, #3851, #3852, #3854, #3858, #3859, #3862, #3866, #3882, #3885, #3887, #3896, #3913, #3922, #3970, #3984, #3990, #4012, #4013, #4016, #4021, #4022, #4026, #4032, #4054, #4055, #4057, #4065, #4066, #4067, #4068, #4074, #4078, #4110, #4117, #4120 | condizione ridondante × 70; a parità di distanza, si tiene la prima nell'ordine del file × 17 |
| RHS=LANES, soglia 0 | #4005 `LANES <- (ERECTED<=2, LENGTH<=30, REL-L<=1) [RHS<=0]` | #3499, #3504, #3541, #3558, #3570, #3593, #3629, #3636, #3709, #3744, #3772, #3845, #3914, #3975, #4025, #4077, #4087, #4090, #4102 | condizione ridondante × 19 |
| RHS=LANES, soglia 0 | #3519 `LANES <- (ID<=1, LENGTH<=90, LOCATION<=1, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #3773, #3941, #3988, #4089 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3523 `LANES <- (CLEAR-G<=9, ERECTED<=0, ID<=2, LOCATION<=9, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #3576, #3754, #4080 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #3524 `LANES <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LOCATION<=9, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #3579, #3867, #3870, #4098 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #4007 `LANES <- (ERECTED<=6, LENGTH<=0, REL-L<=0) [RHS<=0]` | #3533, #3556, #3565, #3591, #3624, #3658, #3710, #3761, #3801, #3927, #3977, #4051, #4088, #4101, #4104, #4109 | condizione ridondante × 16 |
| RHS=LANES, soglia 0 | #4008 `LANES <- (ERECTED<=2, LENGTH<=70, REL-L<=0) [RHS<=0]` | #3535, #3557, #3568, #3592, #3630, #3677, #3715, #3762, #3802, #3931, #3978, #4075, #4111 | condizione ridondante × 13 |
| RHS=LANES, soglia 0 | #3546 `LANES <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LOCATION<=9, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #4112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3686 `LANES <- (ID<=1, LENGTH<=0, TYPE<=5) [RHS<=0]` | #3583, #3652, #3662, #3671, #3883, #3973, #3986 | condizione ridondante × 7 |
| RHS=LANES, soglia 0 | #3784 `LANES <- (LENGTH<=40, LOCATION<=4, PURPOSE<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #3599, #3785, #3786, #3799, #3918, #3985 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=LANES, soglia 0 | #3619 `LANES <- (LENGTH<=20, LOCATION<=2, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3757, #4043, #4094 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #3647 `LANES <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #3727, #3940, #3955, #4070 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #3719 `LANES <- (CLEAR-G<=9, ERECTED<=1, ID<=1, LOCATION<=9, REL-L<=0, RIVER<=9, SPAN<=5) [RHS<=0]` | #3890, #3892 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3808 `LANES <- (ID<=1, LENGTH<=0, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #3827, #3888 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3813 `LANES <- (ERECTED<=7, ID<=1, LENGTH<=90, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #3912, #4003 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3843 `LANES <- (LENGTH<=0, PURPOSE<=6, SPAN<=3, TYPE<=6) [RHS<=0]` | #3889, #3967 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4122 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #4121, #4171, #4203, #4209, #4275, #4395, #4396, #4682 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #4123 `CLEAR-G <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #4126, #4509, #4510 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4645 `CLEAR-G <- (ERECTED<=9, LENGTH<=40, REL-L<=0) [RHS<=0]` | #4134, #4144, #4167, #4168, #4169, #4191, #4247, #4290, #4300, #4301, #4309, #4310, #4311, #4319, #4330, #4339, #4340, #4384, #4392, #4447, #4521, #4522, #4534, #4565, #4615, #4616, #4708 | condizione ridondante × 27 |
| RHS=CLEAR-G, soglia 0 | #4433 `CLEAR-G <- (LENGTH<=40, LOCATION<=9, REL-L<=0, TYPE<=7) [RHS<=0]` | #4156, #4158, #4174, #4421, #4422, #4589, #4591 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4273 `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, REL-L<=1, RIVER<=9) [RHS<=0]` | #4162, #4326, #4531, #4620, #4643 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4322 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=9) [RHS<=0]` | #4163, #4265, #4323, #4329, #4559, #4603, #4604 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #4305 `CLEAR-G <- (ID<=1, LENGTH<=40, LOCATION<=7, MATERIAL<=4) [RHS<=0]` | #4166, #4213, #4466, #4472, #4501, #4576, #4577, #4578, #4605, #4607, #4608, #4609, #4622, #4654, #4688, #4712, #4713, #4714, #4722 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #4569 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #4170, #4199, #4201, #4226, #4328, #4383, #4491, #4535, #4536, #4614 | condizione ridondante × 10 |
| RHS=CLEAR-G, soglia 0 | #4439 `CLEAR-G <- (ERECTED<=7, LENGTH<=30, TYPE<=6) [RHS<=0]` | #4196, #4208, #4440, #4478, #4493, #4494, #4707 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4197 `CLEAR-G <- (ERECTED<=3, ID<=1, LANES<=0.9, LOCATION<=1) [RHS<=0]` | #4266, #4374, #4464, #4468, #4547, #4580, #4594, #4597 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #4274 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #4202, #4210, #4299, #4351, #4543, #4544, #4651, #4679 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #4227 `CLEAR-G <- (LENGTH<=30, MATERIAL<=4, RIVER<=1, TYPE<=5) [RHS<=0]` | #4263, #4264, #4397, #4546, #4621, #4644, #4650, #4652, #4680, #4683 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4385 `CLEAR-G <- (LOCATION<=0, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #4318 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4331 `CLEAR-G <- (LANES<=0.9, LOCATION<=1, MATERIAL<=4, REL-L<=9, TYPE<=5) [RHS<=0]` | #4508, #4675 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4358 `CLEAR-G <- (LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=1, T-OR-D<=9) [RHS<=0]` | #4359, #4588, #4658 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4934 `T-OR-D <- (LANES<=0.9, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #4725, #4882, #4901, #4916, #4917, #4948, #4949, #4983, #4984, #5001, #5027, #5044, #5045, #5069, #5071, #5073, #5176 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #4981 `T-OR-D <- (ERECTED<=1, ID<=1, LENGTH<=90) [RHS<=0]` | #4730, #4826, #4849, #4864, #4865, #4890, #4891, #4900, #4909, #4910, #4922, #4923, #4985, #4988, #4994, #5040, #5088, #5103, #5123, #5127, #5128, #5135, #5140, #5157 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #5125 `T-OR-D <- (ERECTED<=3, LENGTH<=90, REL-L<=1) [RHS<=0]` | #4764, #4772, #4871, #4908, #4986, #4987, #5012, #5013, #5070, #5112, #5126 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4807 `T-OR-D <- (ERECTED<=7, LENGTH<=80, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #4851, #4930, #5180 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4895 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #5200 `MATERIAL <- (ERECTED<=6, LOCATION<=9) [RHS<=5]` | #5210 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #5202 `MATERIAL <- (T-OR-D<=9) [RHS<=5]` | #5203, #5206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5219 `MATERIAL <- (ID<=1, LENGTH<=30, RIVER<=9, SPAN<=5) [RHS<=3]` | #5230, #5241, #5277, #5319, #5380 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #5224 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=8) [RHS<=3]` | #5240, #5289, #5339, #5381, #5420, #5425, #5430 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5227 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #5245, #5298, #5312, #5356, #5357, #5436, #5455 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 3 | #5274 `MATERIAL <- (CLEAR-G<=9, LENGTH<=30, LOCATION<=8, PURPOSE<=6) [RHS<=3]` | #5229, #5282, #5287, #5296, #5402, #5429 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5311 `MATERIAL <- (ERECTED<=7, LENGTH<=80, LOCATION<=6) [RHS<=3]` | #5231, #5238, #5251, #5273, #5302, #5316, #5333, #5359, #5379, #5442, #5474 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5232 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=90, REL-L<=0, TYPE<=7) [RHS<=3]` | #5235, #5244, #5318, #5435 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5234 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=3]` | #5242, #5281, #5374, #5385 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #5335 `MATERIAL <- (CLEAR-G<=9, LENGTH<=30, LOCATION<=6, SPAN<=5) [RHS<=3]` | #5237, #5247, #5266, #5286, #5308, #5317, #5377, #5396, #5459 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 3 | #5310 `MATERIAL <- (ERECTED<=4, LENGTH<=80, LOCATION<=9) [RHS<=3]` | #5239, #5262, #5303, #5329, #5378 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #5344 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=3]` | #5243, #5246, #5276, #5330, #5395, #5398, #5407, #5412, #5467, #5469 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5249 `MATERIAL <- (ERECTED<=9, ID<=1, LENGTH<=90, REL-L<=0, TYPE<=7) [RHS<=3]` | #5253, #5358 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5337 `MATERIAL <- (LENGTH<=20, LOCATION<=9, REL-L<=0) [RHS<=3]` | #5261, #5309, #5373, #5393, #5408, #5411, #5424, #5426, #5458 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 3 | #5367 `MATERIAL <- (LENGTH<=20, REL-L<=0, RIVER<=9) [RHS<=3]` | #5275, #5292, #5314, #5400, #5428 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #5475 `MATERIAL <- (ERECTED<=7, LENGTH<=20) [RHS<=3]` | #5297, #5315, #5348, #5418, #5476 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5306 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=40, REL-L<=0) [RHS<=3]` | #5304, #5331, #5463 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5322 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=30) [RHS<=3]` | #5394, #5397, #5406, #5410, #5465, #5468 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #5387 `MATERIAL <- (ERECTED<=9, LANES<=0.9, LENGTH<=90) [RHS<=3]` | #5334 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5352 `MATERIAL <- (ERECTED<=6, ID<=1, LENGTH<=90, REL-L<=0) [RHS<=3]` | #5399, #5454 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5419 `MATERIAL <- (ERECTED<=9, LENGTH<=40, REL-L<=0) [RHS<=3]` | #5353, #5364, #5433, #5453 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #5355 `MATERIAL <- (ERECTED<=9, LENGTH<=90, LOCATION<=6, PURPOSE<=7) [RHS<=3]` | #5361, #5362, #5363, #5388, #5389, #5390, #5443, #5460 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 3 | #5446 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, LOCATION<=8) [RHS<=3]` | #5360, #5409, #5440, #5441 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #5481 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #5506, #5596, #5696, #5955, #5981 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5482 `MATERIAL <- (ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #5511, #5524, #5562, #5706, #5743, #5862, #5896, #5897, #6024 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5551 `MATERIAL <- (ERECTED<=9, LENGTH<=90, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #5484, #5501, #5529, #5566, #5584, #5736, #5803, #6014, #6029 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5523 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #5494, #5495, #5499, #5528, #5555, #5591, #5643, #5645, #5677, #5714, #5774, #5830, #5875, #5946, #5969 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #5497 `MATERIAL <- (ERECTED<=3, LENGTH<=30, RIVER<=9) [RHS<=0]` | #5559, #5598, #5621, #5663, #5699, #5702, #5713, #5720, #5752, #5814, #5817, #5871, #5992, #6034 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #6030 `MATERIAL <- (ERECTED<=9, LENGTH<=90, REL-L<=0, TYPE<=3) [RHS<=0]` | #5500, #5577, #5586, #5738, #5873 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #5531 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=20, LOCATION<=9, PURPOSE<=7) [RHS<=0]` | #5507, #5532, #5571, #5572, #5637, #5685, #5730, #5776, #5902, #5921, #6007 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #5616 `MATERIAL <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5509, #5510, #5617, #5654, #5655, #5657, #5658, #5661, #5688, #5716, #5796, #5833, #5904, #5923, #5928, #5930, #6019 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5719 `MATERIAL <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=0]` | #5513, #5515, #5518, #5520, #5649, #5675, #5708, #5751, #5815, #5818, #5958, #6000, #6004, #6013 | condizione ridondante × 14 |
| RHS=MATERIAL, soglia 0 | #5991 `MATERIAL <- (ID<=1, LENGTH<=90, REL-L<=0, TYPE<=3) [RHS<=0]` | #5521, #5525, #5627, #5715, #5857, #5863, #5931 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #5560 `MATERIAL <- (ERECTED<=1, LOCATION<=7, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #5541 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5561 `MATERIAL <- (ERECTED<=2, LOCATION<=4, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #5542 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5812 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #5547, #5664, #5944, #5973 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #6039 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #5549, #5563, #5585, #5592, #5593, #5650, #5652, #5740, #5754, #5755, #5756, #5767, #5768, #5788, #5790, #5792, #5809, #5825, #5850, #5851, #5894, #5908, #5970, #5972, #5985, #5987, #5988 | condizione ridondante × 27 |
| RHS=MATERIAL, soglia 0 | #5553 `MATERIAL <- (ERECTED<=5, LENGTH<=30, PURPOSE<=7, TYPE<=7) [RHS<=0]` | #5568, #5651, #5682, #5709, #5737, #5840, #5999 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #6008 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #5556, #5623, #5644, #5676, #5689, #5690, #5691, #5692, #5693, #5697, #5698, #5742, #5804, #5828, #5829, #5874, #5876, #5967 | condizione ridondante × 18 |
| RHS=MATERIAL, soglia 0 | #5567 `MATERIAL <- (ERECTED<=6, LENGTH<=90, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #5583, #6031 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5943 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #5595, #5727, #5775, #5819, #5834, #5979, #5982 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #5620 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=9, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #5653, #5666, #5694, #5793, #5797, #5879, #6003 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #5635 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=70, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #5741, #5913, #5933, #5984 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #5642 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #5822 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5673 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, RIVER<=9, SPAN<=5) [RHS<=0]` | #5686, #5753, #5861, #5920, #5975, #6016 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #6032 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, TYPE<=5) [RHS<=0]` | #5704, #5705, #5765, #5820, #5835, #5932, #5939, #5968, #6025 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 0 | #5789 `MATERIAL <- (ERECTED<=3, LENGTH<=30, TYPE<=7) [RHS<=0]` | #5849, #5910, #5998 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #5821 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=7, REL-L<=1, TYPE<=7) [RHS<=0]` | #5853, #5924, #6006 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5823 `MATERIAL <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6, REL-L<=1, TYPE<=7) [RHS<=0]` | #5888, #5995 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5898 `MATERIAL <- (LANES<=0.9, LENGTH<=20, LOCATION<=9, SPAN<=5, TYPE<=7) [RHS<=0]` | #5890, #5994, #5996 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5900 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, REL-L<=1, TYPE<=7) [RHS<=0]` | #5940 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5966 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #5914, #5957, #5993, #6020 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #6061 `SPAN <- (LENGTH<=90, LOCATION<=2, REL-L<=1) [RHS<=6]` | #6041, #6044, #6062 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6042 `SPAN <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6043 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, PURPOSE<=6, REL-L<=9, RIVER<=9) [RHS<=6]` | #6081, #6129, #6157 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6063 `SPAN <- (LENGTH<=40, LOCATION<=9, REL-L<=0) [RHS<=6]` | #6045, #6100, #6198 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6047 `SPAN <- (ERECTED<=6, ID<=1, LANES<=0.9, LOCATION<=3, PURPOSE<=6, T-OR-D<=9) [RHS<=6]` | #6055, #6110 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6050 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=1) [RHS<=6]` | #6140, #6146, #6211 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #6139 `SPAN <- (ERECTED<=5, ID<=1, LANES<=0.9, LOCATION<=3, REL-L<=1) [RHS<=6]` | #6053 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6218 `SPAN <- (LENGTH<=20, PURPOSE<=6) [RHS<=6]` | #6054, #6076 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6104 `SPAN <- (ERECTED<=1, LOCATION<=5, PURPOSE<=3, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6056, #6096, #6097, #6126, #6142, #6207 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6057 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=3, MATERIAL<=2, REL-L<=9) [RHS<=6]` | #6065, #6073, #6101, #6116, #6166, #6187, #6188, #6194, #6195, #6213 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=SPAN, soglia 6 | #6058 `SPAN <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #6071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6077 `SPAN <- (ERECTED<=3, ID<=1, LANES<=0.9, PURPOSE<=6, REL-L<=1, RIVER<=9) [RHS<=6]` | #6059, #6078, #6132, #6165, #6186, #6189 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6064 `SPAN <- (ERECTED<=1, LANES<=0.9, LOCATION<=5, PURPOSE<=6, T-OR-D<=9) [RHS<=6]` | #6193, #6196 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6072 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=7, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6117, #6118 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6075 `SPAN <- (ERECTED<=9, ID<=1, LENGTH<=90) [RHS<=6]` | #6162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6084 `SPAN <- (ERECTED<=9, ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, PURPOSE<=6, T-OR-D<=9) [RHS<=6]` | #6170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6128 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=3, T-OR-D<=9, TYPE<=5) [RHS<=6]` | #6085, #6208, #6223 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6086 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=4, RIVER<=9, T-OR-D<=9, TYPE<=5) [RHS<=6]` | #6209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6217 `SPAN <- (LENGTH<=90, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #6088, #6120 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6216 `SPAN <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6) [RHS<=6]` | #6089 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6094 `SPAN <- (CLEAR-G<=9, LOCATION<=0, PURPOSE<=7, T-OR-D<=9, TYPE<=4) [RHS<=6]` | #6134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6095 `SPAN <- (CLEAR-G<=9, LOCATION<=0, PURPOSE<=5, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6098 `SPAN <- (ERECTED<=9, ID<=1, LOCATION<=3, MATERIAL<=2, PURPOSE<=3, REL-L<=0) [RHS<=6]` | #6109, #6125, #6154, #6184 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6102 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6114 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=2, T-OR-D<=9) [RHS<=6]` | #6106, #6180, #6204 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6113 `SPAN <- (ERECTED<=1, LANES<=0.9, LOCATION<=4, T-OR-D<=9) [RHS<=6]` | #6107, #6181, #6202 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6119 `SPAN <- (ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, TYPE<=7) [RHS<=6]` | #6191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6121 `SPAN <- (LOCATION<=0, MATERIAL<=4, PURPOSE<=7, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6127 `SPAN <- (ID<=1, LOCATION<=3, MATERIAL<=2, PURPOSE<=3, REL-L<=0, RIVER<=9) [RHS<=6]` | #6131, #6153 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6130 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=3, PURPOSE<=6, REL-L<=9, RIVER<=9, TYPE<=4) [RHS<=6]` | #6159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6135 `SPAN <- (LENGTH<=90, LOCATION<=1) [RHS<=6]` | #6151, #6215 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6141 `SPAN <- (ERECTED<=1, ID<=1, LANES<=0.9, LOCATION<=4, REL-L<=9) [RHS<=6]` | #6147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6145 `SPAN <- (ERECTED<=6, LANES<=0.9, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #6148, #6201 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6149 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=9, TYPE<=4) [RHS<=6]` | #6220 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6150 `SPAN <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=9) [RHS<=6]` | #6155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6158 `SPAN <- (LANES<=0.9, LOCATION<=0, MATERIAL<=2, T-OR-D<=9) [RHS<=6]` | #6192, #6206 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6203 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=3, REL-L<=1) [RHS<=6]` | #6179 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6185 `SPAN <- (LENGTH<=90, LOCATION<=2, RIVER<=9) [RHS<=6]` | #6214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6221 `SPAN <- (ERECTED<=3, LENGTH<=90) [RHS<=6]` | #6222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 4 | #6228 `SPAN <- (ERECTED<=2, LENGTH<=70, REL-L<=1) [RHS<=4]` | #6227, #6230 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #6347 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=1, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #6242, #6243 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #6276 `SPAN <- (CLEAR-G<=9, ERECTED<=6, LANES<=0.9, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #6245, #6316, #6318, #6319, #6403, #6494, #6532 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #6250 `SPAN <- (ERECTED<=2, LANES<=0.9, LOCATION<=2, MATERIAL<=2, REL-L<=9) [RHS<=0]` | #6251, #6261, #6274, #6317, #6531, #6533 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=SPAN, soglia 0 | #6337 `SPAN <- (ID<=1, LENGTH<=90, LOCATION<=1, MATERIAL<=2) [RHS<=0]` | #6270, #6271, #6272, #6343, #6435, #6506, #6535 | condizione ridondante × 7 |
| RHS=SPAN, soglia 0 | #6273 `SPAN <- (ERECTED<=0, LOCATION<=4, T-OR-D<=9, TYPE<=4) [RHS<=0]` | #6332, #6391, #6483, #6516 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6275 `SPAN <- (ERECTED<=1, LANES<=0.9, LOCATION<=4, MATERIAL<=4, T-OR-D<=9, TYPE<=4) [RHS<=0]` | #6314, #6325, #6333, #6400, #6478, #6492 | condizione ridondante × 6 |
| RHS=SPAN, soglia 0 | #6514 `SPAN <- (ERECTED<=0, LOCATION<=1) [RHS<=0]` | #6283, #6285, #6320, #6326, #6329, #6345, #6348, #6392, #6393, #6407, #6408, #6420, #6431, #6433, #6458, #6470, #6471, #6481, #6488, #6496, #6497, #6499, #6517, #6551 | condizione ridondante × 24 |
| RHS=SPAN, soglia 0 | #6383 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=0, TYPE<=7) [RHS<=0]` | #6286, #6305, #6540, #6541, #6542 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #6303 `SPAN <- (ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, TYPE<=5) [RHS<=0]` | #6287, #6328, #6349, #6371, #6405, #6503, #6530 | condizione ridondante × 7 |
| RHS=SPAN, soglia 0 | #6438 `SPAN <- (ERECTED<=2, LENGTH<=30, T-OR-D<=9) [RHS<=0]` | #6288, #6415, #6419, #6479 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6549 `SPAN <- (ERECTED<=2, LENGTH<=10) [RHS<=0]` | #6300, #6301, #6402, #6412, #6413, #6456, #6480, #6486, #6504, #6510, #6538, #6550 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6362 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=2, PURPOSE<=6, T-OR-D<=9) [RHS<=0]` | #6477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6484 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=1, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #6399, #6414, #6432 | condizione ridondante × 3 |
| RHS=SPAN, soglia 0 | #6469 `SPAN <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LOCATION<=1, PURPOSE<=6, TYPE<=7) [RHS<=0]` | #6474 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #6548 `SPAN <- (ERECTED<=1, LENGTH<=30) [RHS<=0]` | #6534 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6552 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #6719, #6730 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6553 `REL-L <- (CLEAR-G<=9, LENGTH<=10, RIVER<=9) [RHS<=2]` | #6567 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6554 `REL-L <- (LENGTH<=60, LOCATION<=9, MATERIAL<=4, TYPE<=6) [RHS<=2]` | #6688, #6751 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6555 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6695, #6753, #6755 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6556 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6763, #6799 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6651 `REL-L <- (ID<=1, LANES<=0.9, LOCATION<=4, MATERIAL<=4, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6557, #6574 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6560 `REL-L <- (LENGTH<=0, LOCATION<=9, TYPE<=7) [RHS<=2]` | #6561, #6562, #6657, #6658, #6788 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6563 `REL-L <- (LENGTH<=40, LOCATION<=9, TYPE<=4) [RHS<=2]` | #6650, #6748 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6564 `REL-L <- (ID<=1, LENGTH<=30, RIVER<=9) [RHS<=2]` | #6694, #6804 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6720 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #6565, #6590, #6624 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6569 `REL-L <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6666, #6689 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6623 `REL-L <- (LENGTH<=30, LOCATION<=9, SPAN<=5, TYPE<=7) [RHS<=2]` | #6573, #6703 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6578 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6576, #6598 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6577 `REL-L <- (LENGTH<=20, MATERIAL<=4, PURPOSE<=7, T-OR-D<=9, TYPE<=7) [RHS<=2]` | #6599, #6600 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6693 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6) [RHS<=2]` | #6584, #6702, #6713 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6585 `REL-L <- (ERECTED<=9, MATERIAL<=4, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6701, #6750 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6615 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=9, SPAN<=9) [RHS<=2]` | #6588, #6589, #6608, #6655, #6668, #6675, #6737, #6786, #6795 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #6591 `REL-L <- (ERECTED<=9, MATERIAL<=4, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=2]` | #6803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6777 `REL-L <- (ERECTED<=5, LOCATION<=1) [RHS<=2]` | #6594, #6639 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6595 `REL-L <- (ERECTED<=8, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6754, #6762 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6727 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6597 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6601 `REL-L <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #6612, #6629, #6643, #6644, #6700, #6811 | condizione ridondante × 6 |
| RHS=REL-L, soglia 2 | #6602 `REL-L <- (ERECTED<=7, ID<=1, RIVER<=9, SPAN<=9, TYPE<=7) [RHS<=2]` | #6616, #6664, #6758 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6605 `REL-L <- (LENGTH<=10, MATERIAL<=2, SPAN<=5) [RHS<=2]` | #6627 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6736 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #6606 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6609 `REL-L <- (ERECTED<=8, LOCATION<=4, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6653 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6813 `REL-L <- (ERECTED<=0, LENGTH<=70) [RHS<=2]` | #6614, #6682, #6710, #6728, #6789, #6814 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6626 `REL-L <- (ID<=2, LENGTH<=40, PURPOSE<=6, RIVER<=9, SPAN<=5) [RHS<=2]` | #6685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6774 `REL-L <- (CLEAR-G<=9, ID<=2, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6631, #6699 | sbilanciata × 2 |
| RHS=REL-L, soglia 2 | #6723 `REL-L <- (ERECTED<=9, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6632, #6776 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6636 `REL-L <- (LANES<=0.9, LENGTH<=70, LOCATION<=9, MATERIAL<=4) [RHS<=2]` | #6749, #6807 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6645 `REL-L <- (ID<=1, LENGTH<=90, LOCATION<=9, MATERIAL<=4) [RHS<=2]` | #6731, #6747, #6787, #6810 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6648 `REL-L <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, T-OR-D<=9) [RHS<=2]` | #6649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6808 `REL-L <- (LENGTH<=30, LOCATION<=9, PURPOSE<=6) [RHS<=2]` | #6659, #6760 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6674 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=9) [RHS<=2]` | #6687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6705 `REL-L <- (LANES<=0.9, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #6721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6712 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=2]` | #6775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6714 `REL-L <- (CLEAR-G<=9, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #6715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6740 `REL-L <- (ERECTED<=5, LOCATION<=4, MATERIAL<=4, T-OR-D<=9) [RHS<=2]` | #6743 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6744 `REL-L <- (LENGTH<=70, MATERIAL<=4, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6782 `REL-L <- (ERECTED<=8, PURPOSE<=6, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6745 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6768 `REL-L <- (LANES<=0.9, LENGTH<=70, MATERIAL<=4, RIVER<=9) [RHS<=2]` | #6759 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6765 `REL-L <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #6761 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6766 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=9) [RHS<=2]` | #6800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6780 `REL-L <- (ID<=2, LENGTH<=30, MATERIAL<=4, PURPOSE<=6) [RHS<=2]` | #6781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6823 `REL-L <- (LENGTH<=10, LOCATION<=7, TYPE<=4) [RHS<=1]` | #6815, #6816, #6825, #6929, #6930, #6980, #7020, #7118, #7122, #7123 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #6871 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #6819, #6842, #6866, #6867, #6912, #6913, #7047, #7057, #7091 | condizione ridondante × 9 |
| RHS=REL-L, soglia 1 | #6917 `REL-L <- (ERECTED<=5, ID<=1, LANES<=0.9, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=1]` | #6821, #6918, #6920, #6944, #6971, #6998, #7002, #7003, #7004, #7005, #7037, #7128, #7129 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #6824 `REL-L <- (LENGTH<=0, LOCATION<=9, TYPE<=5) [RHS<=1]` | #6826, #6848, #6849, #7124, #7127, #7131, #7132 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7068 `REL-L <- (ERECTED<=1, ID<=1, LANES<=0.9, LOCATION<=9, T-OR-D<=9) [RHS<=1]` | #6828, #6856, #6909 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #6992 `REL-L <- (LENGTH<=0, RIVER<=9, SPAN<=5, TYPE<=5) [RHS<=1]` | #6839 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #6968 `REL-L <- (ERECTED<=3, LANES<=0.9, LOCATION<=1) [RHS<=1]` | #6843, #6844, #6846, #6869, #6870, #6910, #6911, #6931, #6933, #6950, #6951, #6953, #6961, #6972, #6984, #6987, #6997, #7006, #7008, #7017, #7051, #7053, #7054, #7056, #7065, #7069, #7070, #7086, #7088, #7089, #7116 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #7059 `REL-L <- (ERECTED<=5, LANES<=0.9, LOCATION<=1, SPAN<=5) [RHS<=1]` | #6845, #6861, #6919, #6932, #6934, #6952, #6956, #6973, #6985, #6988, #7001, #7007, #7050, #7095, #7096, #7097, #7098, #7099, #7101, #7102, #7103, #7104, #7105 | condizione ridondante × 23 |
| RHS=REL-L, soglia 1 | #6896 `REL-L <- (ERECTED<=5, ID<=1, LOCATION<=6, PURPOSE<=5, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #6863, #6864, #6924, #6967, #7038, #7039, #7076 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6877 `REL-L <- (ERECTED<=0, LANES<=0.9, PURPOSE<=6, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #7130 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6995 `REL-L <- (ERECTED<=0, LENGTH<=70, TYPE<=6) [RHS<=1]` | #6882, #7000, #7018, #7119 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7270 `REL-L <- (CLEAR-G<=9, LENGTH<=10, RIVER<=9, SPAN<=5, TYPE<=5) [RHS<=0]` | #7548, #7549 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7451 `REL-L <- (LENGTH<=90, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #7274, #7407, #7463 | condizione ridondante × 3 |
| RHS=TYPE, soglia 8 | #7683 `TYPE <- (T-OR-D<=9) [RHS<=8]` | #7686, #7699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #7698 `TYPE <- (ERECTED<=6, RIVER<=1) [RHS<=8]` | #7697 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7712 `TYPE <- (ERECTED<=9, LANES<=0.9, LENGTH<=90, LOCATION<=9) [RHS<=7]` | #7702, #7792, #7834, #7835 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7833 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=7]` | #7703, #7796, #7799, #7859, #7860, #7900 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7704 `TYPE <- (ID<=1, LENGTH<=90, LOCATION<=9, REL-L<=0) [RHS<=7]` | #7761 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7705 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #7773 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7815 `TYPE <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2, RIVER<=1) [RHS<=7]` | #7706, #7754, #7759, #7768, #7820, #7836 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=TYPE, soglia 7 | #7708 `TYPE <- (ID<=1, LENGTH<=90, RIVER<=9, SPAN<=5) [RHS<=7]` | #7713, #7731, #7743, #7843, #7878 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7906 `TYPE <- (ERECTED<=1, LENGTH<=90) [RHS<=7]` | #7711, #7730, #7740, #7744, #7752, #7753, #7819, #7849, #7865, #7880, #7881, #7887, #7902, #7907 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7720 `TYPE <- (ERECTED<=6, LENGTH<=80, RIVER<=9) [RHS<=7]` | #7714, #7719, #7721, #7739, #7764, #7765, #7783, #7787, #7789, #7790, #7814, #7842, #7848, #7851, #7852, #7855, #7877, #7885, #7886, #7893 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 7 | #7853 `TYPE <- (ERECTED<=7, LENGTH<=30, REL-L<=0) [RHS<=7]` | #7718, #7734, #7784, #7785, #7793, #7854, #7874, #7892, #7897, #7901, #7903 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #7722 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=9, SPAN<=3) [RHS<=7]` | #7723, #7811 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7724 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=8, RIVER<=9) [RHS<=7]` | #7818, #7896 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7846 `TYPE <- (ID<=1, LENGTH<=90, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #7725 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7726 `TYPE <- (LENGTH<=90, LOCATION<=1, REL-L<=0) [RHS<=7]` | #7738 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7778 `TYPE <- (LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=9) [RHS<=7]` | #7728, #7779, #7828, #7829, #7830, #7882 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=TYPE, soglia 7 | #7733 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=7]` | #7889 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7845 `TYPE <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=7]` | #7735, #7774, #7795, #7812 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #7746 `TYPE <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #7736, #7798, #7800, #7826, #7868, #7870, #7888 | condizione ridondante × 7 |
| RHS=TYPE, soglia 7 | #7747 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=7]` | #7775, #7861, #7875, #7876 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #7750 `TYPE <- (CLEAR-G<=9, LENGTH<=40, REL-L<=0, RIVER<=9) [RHS<=7]` | #7751, #7756, #7766, #7809, #7824 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7755 `TYPE <- (ID<=1, LENGTH<=30, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #7781, #7788, #7867 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7821 `TYPE <- (LENGTH<=90, LOCATION<=9, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #7762, #7866 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7763 `TYPE <- (LANES<=0.9, LENGTH<=90, MATERIAL<=4, REL-L<=1, RIVER<=9) [RHS<=7]` | #7873, #7899 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #7776 `TYPE <- (LENGTH<=90, MATERIAL<=2, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #7777, #7786, #7810, #7838, #7862, #7863 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7822 `TYPE <- (LENGTH<=90, LOCATION<=3, MATERIAL<=4, REL-L<=1) [RHS<=7]` | #7791 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7801 `TYPE <- (ID<=1, LENGTH<=70, REL-L<=0, RIVER<=9) [RHS<=7]` | #7841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7803 `TYPE <- (ERECTED<=2, LANES<=0.9, LENGTH<=90) [RHS<=7]` | #7850, #7905 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7806 `TYPE <- (CLEAR-G<=9, LENGTH<=90, PURPOSE<=6, RIVER<=9, SPAN<=5) [RHS<=7]` | #7898 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7807 `TYPE <- (LENGTH<=20, MATERIAL<=2, RIVER<=1) [RHS<=7]` | #7825 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7808 `TYPE <- (LENGTH<=0, MATERIAL<=2, RIVER<=9) [RHS<=7]` | #7839 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7904 `TYPE <- (ID<=1, LENGTH<=90, LOCATION<=9, SPAN<=5) [RHS<=7]` | #7813 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7817 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=4, PURPOSE<=6) [RHS<=7]` | #7869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7831 `TYPE <- (LENGTH<=90, PURPOSE<=6, REL-L<=0, RIVER<=9, SPAN<=5) [RHS<=7]` | #7856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8178 `TYPE <- (ERECTED<=3, LENGTH<=60, REL-L<=0) [RHS<=6]` | #7909, #7951, #7993, #8006, #8025, #8043, #8064, #8074, #8087, #8089, #8095, #8101, #8126, #8147, #8169, #8182, #8213 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7910 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=90, MATERIAL<=4, RIVER<=9) [RHS<=6]` | #8028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8202 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, RIVER<=1, T-OR-D<=9) [RHS<=6]` | #7911, #7987, #8128, #8167, #8174, #8203 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=TYPE, soglia 6 | #7914 `TYPE <- (ID<=1, LENGTH<=20, RIVER<=9, SPAN<=5) [RHS<=6]` | #7939, #7940, #8008, #8077, #8079, #8161, #8217, #8218 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 6 | #8033 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, T-OR-D<=9) [RHS<=6]` | #7915, #7964, #8137, #8138 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #8122 `TYPE <- (LENGTH<=70, LOCATION<=4, MATERIAL<=4, PURPOSE<=6, T-OR-D<=9) [RHS<=6]` | #7916, #7927, #8062, #8073, #8144, #8160 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #8092 `TYPE <- (LENGTH<=70, LOCATION<=1, MATERIAL<=4) [RHS<=6]` | #7917, #7932, #7970, #7988, #8102, #8140, #8192, #8196, #8206 | condizione ridondante × 9 |
| RHS=TYPE, soglia 6 | #7918 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=1) [RHS<=6]` | #7937, #7938, #8000, #8001, #8104, #8108, #8190 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #7919 `TYPE <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=2) [RHS<=6]` | #7977, #7982, #8066 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #7921 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=1) [RHS<=6]` | #7984, #8152 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #7923 `TYPE <- (ERECTED<=9, LENGTH<=20, RIVER<=9) [RHS<=6]` | #7922, #7956, #7957, #7958, #7959, #7960, #7961, #7966, #7967, #7972, #7973, #7974, #7994, #8014, #8020, #8022, #8031, #8036, #8038, #8055, #8057, #8094, #8107, #8121, #8129, #8133, #8149, #8156, #8179, #8180, #8181, #8187, #8188, #8204 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=TYPE, soglia 6 | #7924 `TYPE <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #7976, #7999, #8117, #8134, #8163 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 6 | #7947 `TYPE <- (CLEAR-G<=9, LENGTH<=30, LOCATION<=3, REL-L<=1) [RHS<=6]` | #7931, #7948, #7975, #8083, #8148, #8150, #8159, #8165 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #8172 `TYPE <- (ERECTED<=1, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #7933, #7979, #8045, #8097, #8162 | condizione ridondante × 5 |
| RHS=TYPE, soglia 6 | #7935 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=20, PURPOSE<=6) [RHS<=6]` | #8040 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #7943 `TYPE <- (LANES<=0.9, LENGTH<=90, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=6]` | #7936, #8037, #8070, #8205 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=TYPE, soglia 6 | #8024 `TYPE <- (LANES<=0.9, LENGTH<=90, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=6]` | #7941, #8039 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7945 `TYPE <- (ID<=1, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #8145 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8151 `TYPE <- (CLEAR-G<=9, LENGTH<=30, LOCATION<=3, T-OR-D<=9) [RHS<=6]` | #7946, #8100 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #8069 `TYPE <- (LENGTH<=70, LOCATION<=1, REL-L<=0) [RHS<=6]` | #7965, #8090, #8135, #8194 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8116 `TYPE <- (ID<=1, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #7969, #7971, #8219 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #8013 `TYPE <- (ERECTED<=0, REL-L<=0, RIVER<=9) [RHS<=6]` | #7981, #8076 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #8019 `TYPE <- (LANES<=0.9, LENGTH<=90, LOCATION<=4, MATERIAL<=4, REL-L<=1) [RHS<=6]` | #7985, #8105, #8164 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7989 `TYPE <- (LANES<=0.9, LENGTH<=20, LOCATION<=9, MATERIAL<=4) [RHS<=6]` | #8141, #8195 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8060 `TYPE <- (ERECTED<=9, LANES<=0.9, LENGTH<=20, LOCATION<=9) [RHS<=6]` | #7992, #8053, #8168 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #7997 `TYPE <- (ID<=1, LENGTH<=70, LOCATION<=9, REL-L<=0, RIVER<=9) [RHS<=6]` | #8072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8035 `TYPE <- (ERECTED<=9, LENGTH<=10, LOCATION<=9) [RHS<=6]` | #8005, #8017, #8021, #8030, #8054, #8056, #8058, #8120, #8132, #8157, #8183, #8191, #8198 | condizione ridondante × 13 |
| RHS=TYPE, soglia 6 | #8177 `TYPE <- (ERECTED<=2, LENGTH<=60, REL-L<=1) [RHS<=6]` | #8061, #8067, #8084, #8088, #8106, #8200 | condizione ridondante × 6 |
| RHS=TYPE, soglia 6 | #8068 `TYPE <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=6]` | #8091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8078 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=20, LOCATION<=9) [RHS<=6]` | #8175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8099 `TYPE <- (ID<=1, LENGTH<=0, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #8080, #8118, #8119 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8098 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, RIVER<=9) [RHS<=6]` | #8207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8267 `TYPE <- (LANES<=0.9, LENGTH<=80, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=5]` | #8224, #8232, #8238, #8241, #8243, #8246, #8259, #8264, #8270, #8275, #8281, #8282, #8293, #8294, #8307, #8311, #8327, #8328 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8265 `TYPE <- (LANES<=0.9, LENGTH<=90, LOCATION<=4, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #8225, #8266, #8289 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #8226 `TYPE <- (ERECTED<=9, LENGTH<=70, LOCATION<=6, PURPOSE<=6, REL-L<=1) [RHS<=5]` | #8228, #8277 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #8258 `TYPE <- (LANES<=0.9, LENGTH<=70, LOCATION<=1, MATERIAL<=2) [RHS<=5]` | #8231, #8308, #8319, #8333 | condizione ridondante × 4 |
| RHS=TYPE, soglia 5 | #8260 `TYPE <- (ID<=1, LENGTH<=90, LOCATION<=2, MATERIAL<=2) [RHS<=5]` | #8235, #8236, #8237, #8261, #8288, #8312, #8318, #8331 | condizione ridondante × 8 |
| RHS=TYPE, soglia 5 | #8250 `TYPE <- (LENGTH<=70, LOCATION<=4, PURPOSE<=6, REL-L<=0, RIVER<=9, SPAN<=5) [RHS<=5]` | #8298, #8299 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #8271 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0, RIVER<=9) [RHS<=5]` | #8315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8272 `TYPE <- (LENGTH<=40, LOCATION<=9, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=9, SPAN<=5) [RHS<=5]` | #8273, #8283, #8297 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #8278 `TYPE <- (CLEAR-G<=9, ID<=1, LOCATION<=0, MATERIAL<=2, T-OR-D<=9) [RHS<=5]` | #8325 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8287 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=1, PURPOSE<=7, REL-L<=1, T-OR-D<=9) [RHS<=5]` | #8279, #8309, #8314, #8321 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=TYPE, soglia 4 | #8337 `TYPE <- (ERECTED<=9, ID<=1, LANES<=0.9, LENGTH<=40, REL-L<=1, SPAN<=5) [RHS<=4]` | #8343 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 4 | #8340 `TYPE <- (ID<=1, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #8339 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #8630 `TYPE <- (LENGTH<=30, LOCATION<=9, PURPOSE<=6, REL-L<=0, RIVER<=9) [RHS<=0]` | #8344, #8357, #8374, #8412, #8435, #8436, #8446, #8480, #8492, #8493, #8543, #8560, #8636, #8646, #8740, #8764, #8792, #8823, #8837 | condizione ridondante × 19 |
| RHS=TYPE, soglia 0 | #8881 `TYPE <- (ERECTED<=3, LENGTH<=40, REL-L<=0) [RHS<=0]` | #8345, #8346, #8358, #8360, #8393, #8394, #8395, #8399, #8415, #8456, #8457, #8474, #8475, #8509, #8517, #8528, #8552, #8556, #8557, #8573, #8574, #8603, #8604, #8642, #8649, #8666, #8668, #8669, #8674, #8677, #8686, #8706, #8709, #8713, #8724, #8743, #8756, #8809, #8810, #8816, #8856, #8862, #8889, #8909, #8911, #8923, #8924, #8927, #8942 | condizione ridondante × 49 |
| RHS=TYPE, soglia 0 | #8529 `TYPE <- (ERECTED<=7, LANES<=0.9, LENGTH<=20, REL-L<=0) [RHS<=0]` | #8350, #8482, #8520, #8522, #8562, #8657, #8781, #8799, #8860 | condizione ridondante × 9 |
| RHS=TYPE, soglia 0 | #8883 `TYPE <- (ERECTED<=6, LENGTH<=0, REL-L<=0) [RHS<=0]` | #8352, #8359, #8366, #8381, #8383, #8385, #8388, #8407, #8448, #8450, #8455, #8486, #8510, #8512, #8524, #8540, #8553, #8554, #8558, #8559, #8566, #8568, #8570, #8600, #8626, #8627, #8648, #8701, #8703, #8741, #8744, #8768, #8841, #8851, #8854, #8855, #8899, #8904, #8931, #8953 | condizione ridondante × 40 |
| RHS=TYPE, soglia 0 | #8496 `TYPE <- (LENGTH<=20, LOCATION<=6, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #8361, #8375, #8691, #8886, #8901 | condizione ridondante × 5 |
| RHS=TYPE, soglia 0 | #8368 `TYPE <- (LANES<=0.9, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #8362, #8376, #8422, #8494, #8537, #8563, #8595, #8675, #8695, #8748, #8800, #8802, #8833, #8847 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 0 | #8461 `TYPE <- (ERECTED<=6, LENGTH<=0, LOCATION<=9, REL-L<=1) [RHS<=0]` | #8365, #8379, #8382, #8384, #8386, #8406, #8452, #8453, #8454, #8500, #8511, #8564, #8567, #8569, #8599, #8631, #8700, #8702, #8712, #8782, #8840, #8850, #8852, #8853, #8892, #8900, #8903, #8937 | condizione ridondante × 28 |
| RHS=TYPE, soglia 0 | #8696 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=0]` | #8367, #8392, #8413, #8443, #8508, #8544, #8545, #8678, #8680, #8697, #8699, #8737, #8739, #8793, #8811, #8813, #8828, #8836, #8838, #8872, #8873, #8907 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8592 `TYPE <- (LANES<=0.9, LENGTH<=70, LOCATION<=3, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #8397, #8404, #8405, #8417, #8546, #8576, #8593, #8624, #8629, #8671, #8683, #8684, #8734, #8735, #8767, #8796, #8824, #8844, #8845, #8895, #8935 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=TYPE, soglia 0 | #8495 `TYPE <- (LENGTH<=70, LOCATION<=1, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #8400, #8504, #8506, #8514, #8521, #8523, #8578, #8594, #8635, #8650, #8656, #8694, #8747, #8794, #8798, #8801, #8832, #8846, #8859, #8874, #8887, #8888, #8957 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #8597 `TYPE <- (LANES<=0.9, LENGTH<=30, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=0]` | #8402, #8472, #8690, #8766, #8933 | condizione ridondante × 5 |
| RHS=TYPE, soglia 0 | #8527 `TYPE <- (ERECTED<=5, LANES<=0.9, LENGTH<=20, REL-L<=1) [RHS<=0]` | #8408, #8481, #8499, #8633, #8685, #8776, #8777, #8814, #8815, #8830, #8952 | condizione ridondante × 11 |
| RHS=TYPE, soglia 0 | #8479 `TYPE <- (CLEAR-G<=9, ID<=1, LOCATION<=0, MATERIAL<=2, PURPOSE<=5) [RHS<=0]` | #8536, #8915 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #8484 `TYPE <- (LANES<=0.9, LENGTH<=20, LOCATION<=6, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #8596, #8765, #8857, #8934 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #8501 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #8849 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #8625 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=0, REL-L<=1, RIVER<=9) [RHS<=0]` | #8730, #8736, #8797, #8826 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #8721 `TYPE <- (ERECTED<=5, LANES<=0.9, LENGTH<=20, PURPOSE<=7, REL-L<=1) [RHS<=0]` | #8632, #8778, #8863 | condizione ridondante × 3 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=TYPE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 7680 | `TYPE <- (LANES<=0.9) [RHS<=8]` | 331 |
| 7683 | `TYPE <- (T-OR-D<=9) [RHS<=8]` | 744 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 58.83%; il minimo è 58.83%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 8961 a 6352 regole riduce il termine quadratico di circa **2.0 volte** ((8961/6352)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 5745 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_70_5/soglia_9/rfd_potate_bridges_70_5_soglia_9.csv`
