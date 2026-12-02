# Potatura semantica delle RFD — bridges_56_1, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_bridges.csv`
- Dataset: `bridges_56_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 8961 |
| RFD dopo il pruning | 5598 |
| RFD rimosse | 3363 |
| Riduzione | 37.5% |
| Gruppi (RHS, soglia RHS) | 47 |
| Cluster totali | 5598 |
| Cluster con più di una RFD | 423 |
| Cluster da una sola RFD | 5175 |
| RFD con donor set vuoto (non fuse) | 4996 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.56x |

## Lettura del risultato

La riduzione è 37.5% (3363 regole su 8961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 423 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=SPAN, soglia RHS=6. Cluster di 3 regole; rappresentante scelta: #6216 `SPAN <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6) [RHS<=6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6054 | `SPAN <- (LENGTH<=40, PURPOSE<=6, RIVER<=9) [RHS<=6]` | 3 | 18 | 0.2500 | 0.1250 | sbilanciata (somma distanze 0.2500 contro 0.1250) |
| 6089 | `SPAN <- (ID<=3, LENGTH<=40, LOCATION<=9, PURPOSE<=6) [RHS<=6]` | 4 | 15 | 0.1250 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 6216 | `SPAN <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6) [RHS<=6]` | 3 | 15 | 0.1250 | 0.0000 | **rappresentante** |

La regola #6089 ha 4 attributi LHS contro 3 di #6216, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=REL-L, soglia RHS=2. Cluster di 6 regole; rappresentante scelta: #6554 `REL-L <- (LENGTH<=60, LOCATION<=9, MATERIAL<=4, TYPE<=6) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6554 | `REL-L <- (LENGTH<=60, LOCATION<=9, MATERIAL<=4, TYPE<=6) [RHS<=2]` | 4 | 9 | 0.1818 | 0.0000 | **rappresentante** |
| 6636 | `REL-L <- (LANES<=0.9, LENGTH<=70, LOCATION<=9, MATERIAL<=4) [RHS<=2]` | 4 | 8 | 0.5472 | 0.0000 | sbilanciata (somma distanze 0.5472 contro 0.1818) |
| 6751 | `REL-L <- (LENGTH<=70, LOCATION<=9, MATERIAL<=4, RIVER<=9) [RHS<=2]` | 4 | 11 | 0.9068 | 0.1818 | sbilanciata (somma distanze 0.9068 contro 0.1818) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #6554 ha la somma di distanze minima (0.1818). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #6751 (0.9068). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 9 | #1184 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=1) [RHS<=9]` | #1187, #1190 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 9 | #1191 `LOCATION <- (ERECTED<=1, LANES<=0.9, MATERIAL<=4, REL-L<=0, RIVER<=1) [RHS<=9]` | #1188, #1193, #1194 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 8 | #1198 `LOCATION <- (ID<=1, LENGTH<=30, PURPOSE<=6, TYPE<=3) [RHS<=8]` | #1210 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1207 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=1, SPAN<=5) [RHS<=8]` | #1200, #1202, #1204, #1206, #1211, #1213, #1214, #1215, #1216, #1217, #1218, #1219, #1220, #1221, #1222, #1223, #1224, #1226, #1227, #1228, #1230, #1231, #1233, #1234, #1238, #1242, #1243, #1244, #1245, #1247, #1250, #1251, #1254, #1255, #1256, #1257, #1258, #1259, #1261 | condizione ridondante × 39 |
| RHS=LOCATION, soglia 8 | #1201 `LOCATION <- (ID<=1, LENGTH<=10, RIVER<=9) [RHS<=8]` | #1253 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1237 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=9, TYPE<=5) [RHS<=8]` | #1203, #1232, #1235, #1241, #1246, #1263 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=LOCATION, soglia 8 | #1248 `LOCATION <- (CLEAR-G<=9, LENGTH<=50, PURPOSE<=6, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=8]` | #1205 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1225 `LOCATION <- (ERECTED<=0, LANES<=0.9, REL-L<=0, RIVER<=1) [RHS<=8]` | #1208 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1209 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=8]` | #1252 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1262 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=8]` | #1212, #1249 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #1273 `LOCATION <- (ERECTED<=7, LENGTH<=30, RIVER<=1) [RHS<=7]` | #1265, #1285, #1299, #1300, #1301, #1304, #1308, #1310, #1311, #1314, #1340, #1349, #1362, #1375, #1391, #1395, #1397, #1436, #1439, #1462, #1472, #1474 | condizione ridondante × 22 |
| RHS=LOCATION, soglia 7 | #1293 `LOCATION <- (LANES<=0.9, LENGTH<=40, RIVER<=1, SPAN<=5) [RHS<=7]` | #1267, #1269, #1278, #1286, #1287, #1288, #1289, #1290, #1291, #1292, #1307, #1309, #1312, #1313, #1315, #1316, #1318, #1319, #1320, #1321, #1322, #1325, #1327, #1328, #1329, #1330, #1331, #1334, #1345, #1346, #1351, #1352, #1353, #1355, #1363, #1364, #1365, #1367, #1369, #1370, #1376, #1378, #1381, #1382, #1385, #1392, #1393, #1394, #1398, #1407, #1415, #1424, #1432, #1433, #1434, #1435, #1437, #1444, #1445, #1452, #1456, #1457, #1460, #1465, #1467, #1468, #1471, #1473, #1475, #1480 | condizione ridondante × 68; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #1343 `LOCATION <- (LANES<=0.9, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | #1271, #1302, #1305, #1306, #1324, #1326, #1333, #1335, #1336, #1337, #1338, #1339, #1344, #1354, #1359, #1360, #1377, #1380, #1384, #1386, #1387, #1388, #1390, #1402, #1403, #1404, #1405, #1408, #1409, #1411, #1412, #1423, #1425, #1427, #1428, #1429, #1430, #1431, #1438, #1441, #1446, #1447, #1461, #1466, #1476 | condizione ridondante × 41; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #1272 `LOCATION <- (LANES<=0.9, LENGTH<=20, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #1274, #1361, #1410, #1477 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1419 `LOCATION <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=7]` | #1279, #1406, #1440 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #1342 `LOCATION <- (CLEAR-G<=9, LENGTH<=10, REL-L<=0, TYPE<=6) [RHS<=7]` | #1281, #1284, #1356, #1366, #1416, #1418, #1422, #1479 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 7 | #1478 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=40, PURPOSE<=6, TYPE<=4) [RHS<=7]` | #1282, #1283, #1296, #1297, #1417, #1421, #1449, #1450, #1453, #1454, #1455, #1459 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=LOCATION, soglia 7 | #1298 `LOCATION <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=7]` | #1371, #1374, #1458 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #1494 `LOCATION <- (ERECTED<=5, LENGTH<=30, RIVER<=1) [RHS<=6]` | #1484, #1487, #1488, #1495, #1496, #1502, #1506, #1507, #1511, #1514, #1518, #1519, #1522, #1523, #1524, #1525, #1526, #1527, #1528, #1529, #1539, #1540, #1541, #1562, #1563, #1565, #1578, #1579, #1580, #1585, #1596, #1597, #1604, #1605, #1606, #1607, #1610, #1611, #1627, #1628, #1629, #1649, #1655, #1660, #1661, #1662, #1670, #1671, #1682, #1685, #1686, #1690, #1698, #1699, #1700, #1713, #1726, #1731, #1739, #1740, #1741, #1749, #1759, #1760, #1773 | condizione ridondante × 63; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #1492 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #1485, #1486, #1498, #1499, #1501, #1508, #1509, #1510, #1512, #1515, #1521, #1531, #1532, #1533, #1534, #1535, #1538, #1542, #1544, #1545, #1546, #1547, #1549, #1550, #1551, #1552, #1554, #1555, #1557, #1558, #1559, #1560, #1561, #1566, #1569, #1570, #1571, #1572, #1573, #1574, #1575, #1582, #1584, #1587, #1589, #1590, #1591, #1600, #1601, #1602, #1603, #1608, #1615, #1618, #1619, #1620, #1621, #1625, #1626, #1630, #1631, #1632, #1633, #1637, #1640, #1643, #1648, #1650, #1652, #1653, #1656, #1657, #1658, #1675, #1676, #1677, #1678, #1679, #1680, #1684, #1687, #1688, #1692, #1693, #1694, #1695, #1697, #1701, #1702, #1705, #1706, #1707, #1708, #1709, #1712, #1715, #1716, #1717, #1723, #1724, #1727, #1728, #1729, #1733, #1734, #1746, #1747, #1748, #1752, #1753, #1761, #1762, #1763, #1764, #1771 | condizione ridondante × 110; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LOCATION, soglia 6 | #1696 `LOCATION <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6, SPAN<=5, T-OR-D<=9, TYPE<=4) [RHS<=6]` | #1500, #1666, #1735 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 6 | #1622 `LOCATION <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=90, REL-L<=0, SPAN<=5, TYPE<=6) [RHS<=6]` | #1681, #1689 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1691 `LOCATION <- (ERECTED<=3, LANES<=0.9, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #1722 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #1719 `LOCATION <- (ERECTED<=3, LANES<=0.9, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=6]` | #1769 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1888 `LOCATION <- (LANES<=0.9, LENGTH<=40, PURPOSE<=6, SPAN<=5, TYPE<=3) [RHS<=5]` | #1776, #1780, #1793, #1823, #1838, #1854, #1856, #1863, #1874, #1875, #1889, #1911, #1921, #1922 | condizione ridondante × 14 |
| RHS=LOCATION, soglia 5 | #1829 `LOCATION <- (ID<=1, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=5]` | #1777, #1790, #1796, #1803, #1805, #1815, #1820, #1831, #1833, #1835, #1850, #1857, #1864, #1886, #1892, #1901, #1915 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 5 | #1783 `LOCATION <- (LANES<=0.9, LENGTH<=10, RIVER<=9) [RHS<=5]` | #1816, #1822, #1830, #1855, #1858, #1870, #1873, #1876, #1885, #1902, #1903, #1930 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 5 | #1804 `LOCATION <- (ERECTED<=0, ID<=1, RIVER<=1, SPAN<=5) [RHS<=5]` | #1784, #1786, #1797, #1799, #1841, #1852, #1862, #1868, #1896 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #1828 `LOCATION <- (CLEAR-G<=9, LENGTH<=10, REL-L<=0, TYPE<=5) [RHS<=5]` | #1789, #1791, #1792, #1879, #1880, #1882, #1928, #1929 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 5 | #1900 `LOCATION <- (ERECTED<=1, ID<=1, LANES<=0.9, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=5]` | #1826, #1878, #1897, #1898 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 5 | #1908 `LOCATION <- (CLEAR-G<=9, ID<=1, LENGTH<=10, RIVER<=9) [RHS<=5]` | #1837, #1853 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 4 | #1977 `LOCATION <- (ID<=1, LANES<=0.9, LENGTH<=70, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=4]` | #1931, #1949, #1950, #1961, #1975, #1978, #1980, #1981, #1995, #1996, #2000, #2001, #2009, #2032 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 4 | #1942 `LOCATION <- (ERECTED<=9, LENGTH<=20, RIVER<=9) [RHS<=4]` | #1932, #1933, #1934, #1935, #1936, #1937, #1938, #1939, #1940, #1941, #1943, #1944, #1945, #1947, #1948, #1951, #1952, #1953, #1954, #1955, #1956, #1958, #1964, #1965, #1966, #1971, #1972, #1973, #1974, #1976, #1979, #1982, #1983, #1987, #1988, #1989, #1990, #1991, #1992, #1993, #1994, #1999, #2002, #2006, #2007, #2008, #2010, #2011, #2015, #2017, #2019, #2020, #2029, #2030, #2031, #2035, #2036, #2037, #2038, #2039, #2040, #2041 | condizione ridondante × 61; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #2070 `LOCATION <- (LANES<=0.9, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=3]` | #2042, #2054, #2060, #2076, #2082, #2099, #2103, #2116, #2119, #2120, #2129, #2134, #2135 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LOCATION, soglia 3 | #2064 `LOCATION <- (ERECTED<=3, LENGTH<=20, RIVER<=9) [RHS<=3]` | #2044, #2050, #2053, #2055, #2057, #2058, #2059, #2068, #2073, #2074, #2086, #2088, #2093, #2096, #2097, #2101, #2109, #2110, #2111, #2113, #2118, #2121, #2122, #2124, #2125, #2131, #2136, #2137, #2145, #2152, #2154, #2156, #2157, #2159, #2161, #2166 | condizione ridondante × 36 |
| RHS=LOCATION, soglia 3 | #2128 `LOCATION <- (CLEAR-G<=9, LENGTH<=0, REL-L<=0, TYPE<=5) [RHS<=3]` | #2085, #2108, #2147, #2164 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 2 | #2263 `LOCATION <- (ERECTED<=3, LENGTH<=20, REL-L<=0) [RHS<=2]` | #2172, #2173, #2174, #2176, #2177, #2179, #2184, #2185, #2186, #2192, #2195, #2196, #2197, #2201, #2202, #2204, #2211, #2212, #2215, #2216, #2217, #2218, #2219, #2220, #2221, #2222, #2224, #2225, #2229, #2230, #2231, #2236, #2238, #2241, #2244, #2246, #2247, #2250, #2251, #2252, #2255, #2259, #2261, #2264, #2265, #2268, #2271, #2282, #2283, #2284, #2286, #2287, #2289, #2292, #2295, #2298 | condizione ridondante × 56 |
| RHS=PURPOSE, soglia 8 | #2393 `PURPOSE <- (T-OR-D<=9) [RHS<=8]` | #2394, #2397, #2398, #2399, #2401, #2402 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 7 | #2403 `PURPOSE <- (ERECTED<=6, REL-L<=0, RIVER<=9, SPAN<=5) [RHS<=7]` | #2475, #2477, #2521 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #2520 `PURPOSE <- (ERECTED<=2, REL-L<=0, RIVER<=9) [RHS<=7]` | #2404, #2517 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2553 `PURPOSE <- (ERECTED<=6, LENGTH<=0) [RHS<=7]` | #2405, #2406, #2408, #2413, #2414, #2434, #2435, #2439, #2443, #2457, #2478, #2513, #2519, #2527, #2530 | condizione ridondante × 15 |
| RHS=PURPOSE, soglia 7 | #2409 `PURPOSE <- (ERECTED<=0, ID<=1) [RHS<=7]` | #2549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2456 `PURPOSE <- (ERECTED<=3, MATERIAL<=4, RIVER<=9, SPAN<=9) [RHS<=7]` | #2410, #2442, #2465, #2496, #2497, #2525, #2526 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2551 `PURPOSE <- (ERECTED<=2, LENGTH<=80) [RHS<=7]` | #2412, #2433, #2437, #2518 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #2547 `PURPOSE <- (LENGTH<=20, MATERIAL<=2, REL-L<=9) [RHS<=7]` | #2415, #2436, #2515, #2548 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2421 `PURPOSE <- (LENGTH<=90, LOCATION<=0, REL-L<=0) [RHS<=7]` | #2445 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2476 `PURPOSE <- (ERECTED<=3, ID<=1, RIVER<=9, SPAN<=9) [RHS<=7]` | #2426, #2462, #2500 | sbilanciata × 3 |
| RHS=PURPOSE, soglia 7 | #2427 `PURPOSE <- (ERECTED<=3, LOCATION<=9, MATERIAL<=4, RIVER<=9) [RHS<=7]` | #2459 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2536 `PURPOSE <- (ERECTED<=6, LOCATION<=9, SPAN<=5) [RHS<=7]` | #2428 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2429 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #2468, #2522 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2545 `PURPOSE <- (ERECTED<=4, RIVER<=9, SPAN<=5) [RHS<=7]` | #2440, #2454, #2495, #2534, #2546 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2448 `PURPOSE <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=9, TYPE<=5) [RHS<=7]` | #2523 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2481 `PURPOSE <- (CLEAR-G<=9, ERECTED<=1) [RHS<=7]` | #2463, #2539 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #2464 `PURPOSE <- (ERECTED<=4, RIVER<=9, T-OR-D<=9, TYPE<=5) [RHS<=7]` | #2528 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2552 `PURPOSE <- (ERECTED<=3, LENGTH<=10) [RHS<=7]` | #2466, #2529 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2467 `PURPOSE <- (CLEAR-G<=9, ERECTED<=2, RIVER<=9) [RHS<=7]` | #2492 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2470 `PURPOSE <- (ERECTED<=3, LOCATION<=9, REL-L<=0, RIVER<=9) [RHS<=7]` | #2489, #2502 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2479 `PURPOSE <- (ERECTED<=4, ID<=1, LOCATION<=9, TYPE<=5) [RHS<=7]` | #2480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2487 `PURPOSE <- (ERECTED<=3, LOCATION<=9, RIVER<=9, TYPE<=7) [RHS<=7]` | #2501 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2532 `PURPOSE <- (LENGTH<=40, REL-L<=1, TYPE<=4) [RHS<=7]` | #2503 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2509 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #2504 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2505 `PURPOSE <- (ERECTED<=3, LOCATION<=9, TYPE<=7) [RHS<=7]` | #2506 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #2554 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #2567, #2568, #2573, #2586, #2587 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #2575 `PURPOSE <- (ERECTED<=4, ID<=1, LOCATION<=4, MATERIAL<=2, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #2555 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #2563 `PURPOSE <- (ERECTED<=3, LOCATION<=2, MATERIAL<=4, REL-L<=0, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #2556, #2569, #2576 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #2583 `PURPOSE <- (ERECTED<=3, LOCATION<=1, MATERIAL<=4, T-OR-D<=9, TYPE<=6) [RHS<=6]` | #2557, #2562, #2578, #2579, #2580, #2584, #2588, #2591 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 6 | #2570 `PURPOSE <- (ERECTED<=2, LOCATION<=2, REL-L<=0, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #2558, #2561, #2572, #2574, #2577, #2581, #2585, #2590 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 6 | #2571 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, T-OR-D<=9, TYPE<=6) [RHS<=6]` | #2559, #2565, #2582 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #2564 `PURPOSE <- (ERECTED<=4, LOCATION<=4, MATERIAL<=2, REL-L<=0, T-OR-D<=9, TYPE<=6) [RHS<=6]` | #2566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #2592 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #2594, #2601, #2604, #2607, #2613 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #2593 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #2600, #2605, #2611, #2621 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #2612 `PURPOSE <- (ERECTED<=4, LOCATION<=1, MATERIAL<=4, T-OR-D<=9, TYPE<=5) [RHS<=4]` | #2595 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 4 | #2603 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #2606, #2614, #2617 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #3046 `PURPOSE <- (ERECTED<=4, LOCATION<=1, MATERIAL<=4, T-OR-D<=9, TYPE<=4) [RHS<=0]` | #2624, #2631, #2632, #2641, #2642, #2678, #2701, #2707, #2709, #2711, #2715, #2735, #2774, #2835, #3003, #3015 | condizione ridondante × 16 |
| RHS=PURPOSE, soglia 0 | #2644 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=9, TYPE<=5) [RHS<=0]` | #2627, #2663, #2673, #2823 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #2645 `PURPOSE <- (ERECTED<=0, LANES<=0.9, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #2629, #2633, #2636, #2650, #2651, #2657, #2664, #2670, #2694, #2698, #2706, #2726, #2729, #2744, #2757, #2760, #2790, #2794, #2811, #2816, #2836, #2839, #2840, #2864, #2879, #2887, #2900, #2905, #2924, #2930, #2941, #2966, #2981, #2995, #3007, #3012, #3024, #3049, #3067, #3106, #3109, #3115, #3116, #3130, #3131, #3134 | condizione ridondante × 41; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 0 | #2639 `PURPOSE <- (LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=0]` | #2692, #2892, #2919 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #2759 `PURPOSE <- (ERECTED<=0, LANES<=0.9, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2652, #2669, #2671, #2697, #2705, #2724, #2730, #2747, #2755, #2762, #2792, #2813, #2833, #2834, #2863, #2871, #2872, #2883, #2899, #2902, #2910, #2920, #2940, #2967, #2976, #2982, #2986, #2988, #3023, #3036, #3065, #3074, #3093, #3097, #3114, #3129, #3139 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #2946 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=0, RIVER<=9) [RHS<=0]` | #2654, #2693, #2748, #2749, #2750, #2758, #2768, #2769, #2817, #2818, #2819, #2927, #2928, #2972, #3009, #3037, #3055, #3056, #3064, #3084, #3091, #3092, #3107, #3112, #3118, #3119 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2656 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2659, #2672, #2681, #2686, #2704, #2881, #2916, #2931, #2992, #3048, #3128, #3138 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2658 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2661, #2679, #2684, #2691, #2880, #2911, #2932, #3008, #3047, #3127, #3137 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2712 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=5, MATERIAL<=4, SPAN<=9, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #2674, #2725, #2765, #2822, #2866 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2838 `PURPOSE <- (ERECTED<=5, LOCATION<=5, MATERIAL<=4, REL-L<=0, SPAN<=9, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #2675, #2727, #2766, #2815, #2842, #2843, #2867 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #2753 `PURPOSE <- (ERECTED<=4, LOCATION<=4, MATERIAL<=4, REL-L<=0, T-OR-D<=9, TYPE<=4) [RHS<=0]` | #2702, #2703, #2708, #2710, #2714, #2776, #2837, #2868, #2907, #2937, #2938, #2953, #2980, #2987, #3000, #3001, #3013 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #2983 `PURPOSE <- (ERECTED<=5, LANES<=0.9, LOCATION<=1, MATERIAL<=2, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #2716, #2865, #2869, #2877, #2878, #2896, #2897, #2936, #2952, #2963, #2969, #3133 | condizione ridondante × 12 |
| RHS=PURPOSE, soglia 0 | #2728 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, REL-L<=9) [RHS<=0]` | #2951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #3016 `PURPOSE <- (ERECTED<=5, LOCATION<=1, MATERIAL<=2, SPAN<=9, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #2777, #2812, #2814, #3004, #3005, #3040 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2807 `PURPOSE <- (ID<=1, LENGTH<=90, LOCATION<=1, MATERIAL<=2) [RHS<=0]` | #2965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2942 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #2884, #2914, #3052, #3132 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #2888 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2955, #3059, #3088 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2913 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=2, MATERIAL<=2, SPAN<=9, T-OR-D<=9) [RHS<=0]` | #3089, #3090 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #3098 `PURPOSE <- (ERECTED<=5, ID<=1, LOCATION<=4, MATERIAL<=4, SPAN<=5, TYPE<=7) [RHS<=0]` | #2921 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 0 | #3300 `LENGTH <- (ERECTED<=9, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #3328, #3353 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #4039 `LANES <- (CLEAR-G<=9, ERECTED<=3, LOCATION<=1, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #3433, #3434, #3723, #3724, #3775, #3783, #3834, #3835, #3869, #3871, #3875, #3893, #3894, #3963, #4082 | condizione ridondante × 15 |
| RHS=LANES, soglia 0 | #3711 `LANES <- (ID<=1, LENGTH<=90, LOCATION<=0, T-OR-D<=9) [RHS<=0]` | #3441, #3446, #3454, #3455, #3515, #3525, #3532, #3597, #3613, #3656, #3662, #3773, #3836, #3888, #3933, #3969, #4041 | condizione ridondante × 17 |
| RHS=LANES, soglia 0 | #3442 `LANES <- (CLEAR-G<=9, ERECTED<=1, REL-L<=1, RIVER<=1, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #3443, #3554, #3642, #3752 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #3647 `LANES <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #3444, #3523, #3524, #3537, #3546, #3576, #3754, #3788, #3810, #3829, #3928, #4084 | condizione ridondante × 12 |
| RHS=LANES, soglia 0 | #3448 `LANES <- (ERECTED<=6, LENGTH<=20, SPAN<=5) [RHS<=0]` | #3500, #3501, #3502, #3534, #3535, #3616, #3630, #3631, #3637, #3638, #3731, #3760, #3766, #3858, #3931, #3990, #4026, #4077, #4110, #4111 | condizione ridondante × 20 |
| RHS=LANES, soglia 0 | #3470 `LANES <- (CLEAR-G<=9, ERECTED<=5, LENGTH<=90, LOCATION<=9, TYPE<=4) [RHS<=0]` | #3471, #3472, #3504, #3505, #3549, #3550, #3645, #3970, #4073, #4074 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 5 |
| RHS=LANES, soglia 0 | #4107 `LANES <- (LENGTH<=40, LOCATION<=0, PURPOSE<=6) [RHS<=0]` | #3482, #3620 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #3487 `LANES <- (ID<=1, LENGTH<=90, LOCATION<=1, MATERIAL<=2, T-OR-D<=9) [RHS<=0]` | #3516, #3519, #3531, #3540, #3612, #3632, #3661, #3665, #3717, #3789, #3883, #3937, #3941, #3991, #3997, #4040, #4043, #4044, #4045, #4089 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #3899 `LANES <- (CLEAR-G<=9, ERECTED<=1, LOCATION<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #3495, #3900, #3953, #4113 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3542 `LANES <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=90, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #3658, #3912, #3975 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #3657 `LANES <- (CLEAR-G<=9, ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #3544, #3545, #3956 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #3973 `LANES <- (LENGTH<=0, LOCATION<=9, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #3583 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3732 `LANES <- (ERECTED<=9, LENGTH<=90, LOCATION<=3, MATERIAL<=2) [RHS<=0]` | #3654, #3694, #3695, #3737, #3767, #3817, #3824, #3851, #3922, #4053, #4055, #4118, #4120 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #3701 `LANES <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=70, LOCATION<=9) [RHS<=0]` | #3927, #4091 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3828 `LANES <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=1, PURPOSE<=6, REL-L<=1, T-OR-D<=9) [RHS<=0]` | #3917, #3918, #3982, #4027 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3974 `LANES <- (LENGTH<=0, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #3987 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #4015 `LANES <- (CLEAR-G<=9, ERECTED<=4, LOCATION<=0, T-OR-D<=9) [RHS<=0]` | #4097 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #4033 `LANES <- (LENGTH<=70, LOCATION<=0, PURPOSE<=6, T-OR-D<=9) [RHS<=0]` | #4072 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #4098 `LANES <- (CLEAR-G<=9, ERECTED<=1, LOCATION<=7, REL-L<=1, SPAN<=5, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #4049 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4122 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #4121, #4134, #4191, #4210, #4247, #4290, #4330, #4384, #4534, #4544, #4565, #4615, #4616, #4651, #4708 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #4123 `CLEAR-G <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #4510 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4139 `CLEAR-G <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=0]` | #4124, #4127, #4179, #4199, #4225, #4230, #4232, #4403, #4569, #4614, #4659, #4660 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4126 `CLEAR-G <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #4129, #4146, #4238, #4346, #4348, #4377, #4423, #4509, #4657 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4128 `CLEAR-G <- (LENGTH<=30, LOCATION<=7, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #4180, #4227, #4349 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4154 `CLEAR-G <- (LANES<=0.9, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #4131, #4164, #4188, #4213, #4402, #4426, #4472, #4622, #4702 | condizione ridondante × 9 |
| RHS=CLEAR-G, soglia 0 | #4181 `CLEAR-G <- (ID<=1, LENGTH<=70, SPAN<=5, TYPE<=3) [RHS<=0]` | #4132, #4133, #4153, #4166, #4178, #4204, #4214, #4233, #4234, #4251, #4276, #4282, #4291, #4305, #4308, #4342, #4380, #4387, #4388, #4390, #4412, #4433, #4442, #4443, #4506, #4516, #4517, #4551, #4576, #4577, #4579, #4608, #4638, #4688, #4699, #4712, #4713, #4714 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=CLEAR-G, soglia 0 | #4645 `CLEAR-G <- (ERECTED<=9, LENGTH<=40, REL-L<=0) [RHS<=0]` | #4144 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4147 `CLEAR-G <- (LENGTH<=40, LOCATION<=9, MATERIAL<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #4156, #4347 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4249 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #4148, #4155, #4157, #4158, #4173, #4174, #4277, #4397, #4526 | condizione ridondante × 9 |
| RHS=CLEAR-G, soglia 0 | #4260 `CLEAR-G <- (LENGTH<=40, LOCATION<=9, SPAN<=3, TYPE<=4) [RHS<=0]` | #4152, #4415 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4162 `CLEAR-G <- (LENGTH<=20, RIVER<=9, SPAN<=3, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #4533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4604 `CLEAR-G <- (LENGTH<=50, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=1) [RHS<=0]` | #4163, #4265, #4322, #4559 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #4398 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=1, RIVER<=9, TYPE<=4) [RHS<=0]` | #4165, #4182, #4239, #4240, #4399, #4404, #4405, #4492, #4512, #4514, #4548, #4549, #4655 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #4167 `CLEAR-G <- (ERECTED<=9, LENGTH<=50, PURPOSE<=7, RIVER<=1) [RHS<=0]` | #4168, #4169, #4300, #4301, #4309, #4310, #4311, #4339, #4340, #4392, #4447, #4521, #4522 | a parità di distanza, si tiene la prima nell'ordine del file × 11; condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4224 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | #4171, #4177, #4351, #4378 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #4431 `CLEAR-G <- (LENGTH<=70, LOCATION<=2, REL-L<=0, TYPE<=7) [RHS<=0]` | #4175, #4295, #4296, #4334, #4406, #4425, #4467, #4567, #4599, #4639, #4640 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4189 `CLEAR-G <- (LANES<=0.9, LENGTH<=50, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=0]` | #4176, #4270, #4272, #4293, #4297, #4332, #4333, #4365, #4427, #4474, #4504, #4528, #4553, #4555, #4568, #4575, #4581, #4583, #4626, #4661 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=CLEAR-G, soglia 0 | #4294 `CLEAR-G <- (LANES<=0.9, LENGTH<=70, LOCATION<=7, REL-L<=0, TYPE<=7) [RHS<=0]` | #4186, #4190, #4271, #4287, #4298, #4313, #4336, #4391, #4407, #4428, #4502, #4527, #4539, #4554, #4578, #4611 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4335 `CLEAR-G <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #4194, #4456, #4540 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #4196 `CLEAR-G <- (ERECTED<=9, LENGTH<=30, PURPOSE<=7, TYPE<=6) [RHS<=0]` | #4478, #4707 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4450 `CLEAR-G <- (LENGTH<=10, LOCATION<=7, MATERIAL<=2) [RHS<=0]` | #4200, #4226, #4231, #4273, #4328, #4451, #4453, #4570, #4584, #4664, #4666 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4274 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #4202, #4209, #4358, #4395, #4543, #4658 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #4275 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #4203, #4329, #4396, #4682 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #4207 `CLEAR-G <- (LANES<=0.9, LENGTH<=70, MATERIAL<=4, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #4205, #4304, #4505, #4529, #4598, #4610, #4722 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4208 `CLEAR-G <- (LANES<=0.9, LENGTH<=40, MATERIAL<=4, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #4618 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4263 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #4211, #4321, #4525, #4680 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4440 `CLEAR-G <- (ERECTED<=9, LENGTH<=40, TYPE<=5) [RHS<=0]` | #4212, #4705, #4706 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #4439 `CLEAR-G <- (ERECTED<=7, LENGTH<=30, TYPE<=6) [RHS<=0]` | #4235 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4672 `CLEAR-G <- (ERECTED<=9, LENGTH<=70, SPAN<=3, TYPE<=5) [RHS<=0]` | #4248, #4481, #4673 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4250 `CLEAR-G <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #4281, #4302, #4379, #4381, #4424, #4498, #4515, #4607, #4624, #4667, #4698 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4468 `CLEAR-G <- (ERECTED<=9, LANES<=0.9, LOCATION<=1, TYPE<=5) [RHS<=0]` | #4268, #4316, #4338, #4414, #4496, #4547 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4466 `CLEAR-G <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #4280, #4283, #4327, #4480, #4609, #4635, #4641, #4654 | condizione ridondante × 8 |
| RHS=CLEAR-G, soglia 0 | #4286 `CLEAR-G <- (LANES<=0.9, LENGTH<=40, MATERIAL<=4, RIVER<=9, SPAN<=5) [RHS<=0]` | #4462, #4530, #4562, #4600 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #4299 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, RIVER<=9, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #4679 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4319 `CLEAR-G <- (ID<=1, LENGTH<=70, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #4359, #4588 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4325 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=0]` | #4375, #4376 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4331 `CLEAR-G <- (LANES<=0.9, LOCATION<=1, MATERIAL<=4, REL-L<=9, TYPE<=5) [RHS<=0]` | #4675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4367 `CLEAR-G <- (ERECTED<=7, LENGTH<=80, LOCATION<=1) [RHS<=0]` | #4353, #4458, #4668 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #4362 `CLEAR-G <- (LENGTH<=30, LOCATION<=9, MATERIAL<=2, T-OR-D<=9) [RHS<=0]` | #4511 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4363 `CLEAR-G <- (LENGTH<=70, LOCATION<=2, MATERIAL<=4, T-OR-D<=9) [RHS<=0]` | #4420, #4436, #4513, #4691 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4364 `CLEAR-G <- (LENGTH<=30, LOCATION<=3, MATERIAL<=4, T-OR-D<=9) [RHS<=0]` | #4574 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4372 `CLEAR-G <- (ERECTED<=7, LENGTH<=40, LOCATION<=7) [RHS<=0]` | #4461, #4669 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4589 `CLEAR-G <- (LENGTH<=40, LOCATION<=9, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #4421 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4430 `CLEAR-G <- (LENGTH<=70, LOCATION<=9, REL-L<=0, TYPE<=4) [RHS<=0]` | #4422, #4434, #4435, #4441, #4523, #4524, #4545, #4546, #4591, #4592, #4619, #4621, #4636, #4637, #4642, #4644, #4656, #4683, #4690, #4692, #4693, #4697, #4701 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=CLEAR-G, soglia 0 | #4550 `CLEAR-G <- (LANES<=0.9, LOCATION<=1, PURPOSE<=6, REL-L<=9, TYPE<=3) [RHS<=0]` | #4497, #4663 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4590 `CLEAR-G <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #4500, #4694 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4507 `CLEAR-G <- (LANES<=0.9, LOCATION<=1, REL-L<=9, SPAN<=5, TYPE<=4) [RHS<=0]` | #4508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4532 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, RIVER<=1, T-OR-D<=9) [RHS<=0]` | #4536 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4594 `CLEAR-G <- (ERECTED<=9, ID<=1, LANES<=0.9, LOCATION<=1, T-OR-D<=9) [RHS<=0]` | #4601 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4696 `CLEAR-G <- (LENGTH<=70, REL-L<=1, SPAN<=3, TYPE<=3) [RHS<=0]` | #4602, #4650, #4652 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #4605 `CLEAR-G <- (LANES<=0.9, LENGTH<=70, LOCATION<=9, MATERIAL<=4, T-OR-D<=9) [RHS<=0]` | #4617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5126 `T-OR-D <- (ERECTED<=4, LENGTH<=80, REL-L<=1) [RHS<=0]` | #4725, #4764, #4772, #4807, #4849, #4909, #4916, #4917, #4985, #4987, #5006, #5025, #5070, #5112, #5140, #5180 | condizione ridondante × 16 |
| RHS=T-OR-D, soglia 0 | #4738 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #4727, #4765, #4806, #4816, #4902, #4949, #4959, #5066, #5196 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4745 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=7) [RHS<=0]` | #4728, #4729, #4747, #4750, #4755, #4756, #4779, #4786, #4788, #4792, #4793, #4794, #4803, #4805, #4823, #4827, #4828, #4829, #4830, #4873, #4894, #4924, #4939, #4950, #4955, #4963, #4978, #4983, #5017, #5018, #5034, #5046, #5047, #5051, #5063, #5113, #5119, #5141, #5183 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=T-OR-D, soglia 0 | #4736 `T-OR-D <- (LANES<=0.9, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #4951, #5064 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4948 `T-OR-D <- (LANES<=0.9, LENGTH<=90, RIVER<=1, TYPE<=5) [RHS<=0]` | #4762, #4768, #4833, #4882, #4943, #5053, #5081, #5195 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5082 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, LOCATION<=4, TYPE<=6) [RHS<=0]` | #4767, #5033 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4782 `T-OR-D <- (CLEAR-G<=9, ERECTED<=2, LOCATION<=7, REL-L<=9, TYPE<=4) [RHS<=0]` | #4817, #5030, #5085 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4783 `T-OR-D <- (CLEAR-G<=9, LENGTH<=40, LOCATION<=5, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #5054, #5174 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4798 `T-OR-D <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #4789, #4799, #4842, #4843, #4844, #5026, #5075, #5092, #5097, #5098, #5108, #5149 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=T-OR-D, soglia 0 | #4875 `T-OR-D <- (ERECTED<=0, ID<=1, LOCATION<=4) [RHS<=0]` | #4800, #4804, #4810, #4855, #4897, #4926, #4940, #4954, #4958, #4967, #4979, #5004, #5036, #5048, #5062, #5074, #5084, #5093, #5100, #5107, #5114, #5130, #5138, #5143 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4999 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=2, SPAN<=5) [RHS<=0]` | #4809, #5165 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4811 `T-OR-D <- (ERECTED<=9, LENGTH<=90, LOCATION<=4, REL-L<=1) [RHS<=0]` | #4812, #4822, #4945, #5058, #5177 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5128 `T-OR-D <- (ERECTED<=7, LENGTH<=50, REL-L<=1) [RHS<=0]` | #4841, #4848, #4851, #4864, #4865, #4908, #5079, #5155 | condizione ridondante × 8 |
| RHS=T-OR-D, soglia 0 | #4850 `T-OR-D <- (LENGTH<=40, LOCATION<=9, SPAN<=5, TYPE<=4) [RHS<=0]` | #5002, #5010, #5148, #5161 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #4853 `T-OR-D <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #4870, #4957, #5000, #5003, #5166 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4965 `T-OR-D <- (ERECTED<=1, LENGTH<=90, TYPE<=6) [RHS<=0]` | #4871, #4890, #4891, #4895, #4900, #4922, #4930, #4961, #4981, #4988, #4994, #5012, #5013, #5027, #5125, #5135, #5191 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #5057 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=4, REL-L<=1) [RHS<=0]` | #4878, #5001, #5044, #5071, #5175 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #5115 `T-OR-D <- (ERECTED<=0, LOCATION<=2, PURPOSE<=6) [RHS<=0]` | #4892, #4898, #4928, #4937, #4953, #4960, #4977, #4980, #5024, #5038, #5059, #5078, #5087, #5095, #5105, #5137, #5142, #5145 | condizione ridondante × 18 |
| RHS=T-OR-D, soglia 0 | #4893 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, LOCATION<=8, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #4938 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5127 `T-OR-D <- (ERECTED<=7, LENGTH<=70, REL-L<=0) [RHS<=0]` | #4923, #4986, #5073 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #5094 `T-OR-D <- (ERECTED<=3, LOCATION<=7, SPAN<=5, TYPE<=4) [RHS<=0]` | #5031, #5106 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5055 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=3, SPAN<=5, TYPE<=6) [RHS<=0]` | #5083, #5173 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5065 `T-OR-D <- (CLEAR-G<=9, LENGTH<=40, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #5134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5080 `T-OR-D <- (ERECTED<=9, LENGTH<=50, RIVER<=9, TYPE<=6) [RHS<=0]` | #5129 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5088 `T-OR-D <- (ID<=1, LENGTH<=40, PURPOSE<=7, RIVER<=9) [RHS<=0]` | #5123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5157 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=50, SPAN<=5) [RHS<=0]` | #5176 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #5200 `MATERIAL <- (ERECTED<=6, LOCATION<=9) [RHS<=5]` | #5210 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #5202 `MATERIAL <- (T-OR-D<=9) [RHS<=5]` | #5203, #5206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #5218 `MATERIAL <- (ERECTED<=6, RIVER<=1) [RHS<=5]` | #5217 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5222 `MATERIAL <- (CLEAR-G<=9, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #5263, #5369, #5370, #5447, #5448, #5449 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #5223 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=1) [RHS<=3]` | #5236, #5256, #5320, #5336, #5343, #5438 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5417 `MATERIAL <- (ERECTED<=6, LENGTH<=50, REL-L<=0) [RHS<=3]` | #5226, #5231, #5243, #5260, #5264, #5265, #5284, #5294, #5295, #5318, #5358, #5359, #5385, #5434, #5440, #5453, #5474 | condizione ridondante × 17 |
| RHS=MATERIAL, soglia 3 | #5273 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #5229, #5238, #5274, #5308, #5362, #5402 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5240 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, SPAN<=5) [RHS<=3]` | #5230 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5232 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=90, REL-L<=0, TYPE<=7) [RHS<=3]` | #5276, #5342, #5412 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5252 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=3]` | #5233, #5259, #5278, #5285, #5328, #5347, #5350, #5354, #5371, #5470 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5234 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=3]` | #5279, #5372, #5433, #5459 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #5361 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=3]` | #5235, #5296, #5389 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5378 `MATERIAL <- (ERECTED<=9, LANES<=0.9, LENGTH<=90, RIVER<=9) [RHS<=3]` | #5237, #5280 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5268 `MATERIAL <- (LENGTH<=10, LOCATION<=5, SPAN<=3, TYPE<=7) [RHS<=3]` | #5242, #5247, #5271, #5299, #5300, #5333, #5335, #5339, #5393, #5396, #5424, #5425, #5426, #5428, #5430 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5275 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=70, REL-L<=0, RIVER<=9) [RHS<=3]` | #5244, #5283, #5463 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5416 `MATERIAL <- (ERECTED<=4, LENGTH<=90, REL-L<=0) [RHS<=3]` | #5249, #5305, #5352 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5399 `MATERIAL <- (CLEAR-G<=9, ERECTED<=6, LENGTH<=90, REL-L<=0) [RHS<=3]` | #5253, #5330, #5401, #5454 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5261 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #5314 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5282 `MATERIAL <- (CLEAR-G<=9, LENGTH<=30, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #5360 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5475 `MATERIAL <- (ERECTED<=7, LENGTH<=20) [RHS<=3]` | #5297, #5315, #5316, #5322, #5348, #5418, #5477 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5387 `MATERIAL <- (ERECTED<=9, LANES<=0.9, LENGTH<=90) [RHS<=3]` | #5304 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5312 `MATERIAL <- (ERECTED<=9, LOCATION<=1, PURPOSE<=6, TYPE<=9) [RHS<=3]` | #5356, #5357, #5403, #5455 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 3 | #5364 `MATERIAL <- (ERECTED<=9, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=3]` | #5317, #5377 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5323 `MATERIAL <- (ID<=1, LENGTH<=90, LOCATION<=7, REL-L<=0) [RHS<=3]` | #5344 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5337 `MATERIAL <- (LENGTH<=20, LOCATION<=9, REL-L<=0) [RHS<=3]` | #5367, #5452 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5351 `MATERIAL <- (CLEAR-G<=9, LOCATION<=0, REL-L<=0, SPAN<=9, TYPE<=6) [RHS<=3]` | #5437 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5363 `MATERIAL <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6, RIVER<=9, TYPE<=7) [RHS<=3]` | #5460 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5388 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, PURPOSE<=6, RIVER<=9, SPAN<=3) [RHS<=3]` | #5374, #5380, #5409 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #5481 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #5596, #5696, #5812, #5973, #5981 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5483 `MATERIAL <- (ERECTED<=1, LENGTH<=90, SPAN<=3) [RHS<=0]` | #5498, #5518, #5566, #5584, #5591, #5650, #5684, #5695, #5810, #5820, #5828, #5896, #5931, #5933, #5952, #5953, #5954, #5971, #5983, #6015, #6034 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #5687 `MATERIAL <- (LANES<=0.9, LOCATION<=0, REL-L<=0, TYPE<=3) [RHS<=0]` | #5490, #5491, #5522, #5613, #5786, #5787, #5811, #5864, #5884, #6009, #6010 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5567 `MATERIAL <- (ERECTED<=6, LENGTH<=90, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #5500, #5533, #5636, #5654, #5740, #5947, #5992 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5551 `MATERIAL <- (ERECTED<=9, LENGTH<=90, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #5501, #5586, #5803, #6030, #6031 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5509 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=9, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #5644, #5804, #6019 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #5718 `MATERIAL <- (ERECTED<=9, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #5523, #5549, #5553, #5563, #5564, #5568, #5585, #5704, #5719 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5557 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5525, #5692, #5874, #5994 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #5680 `MATERIAL <- (ERECTED<=9, LANES<=0.9, LENGTH<=90, REL-L<=1, SPAN<=5) [RHS<=0]` | #5529, #5581, #5638, #5911, #6013 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #6032 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, TYPE<=5) [RHS<=0]` | #5534, #5536, #5642, #5643, #5822, #5830, #5876 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #5620 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=9, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #5554, #5655, #5656, #5658, #5660, #5796, #5797, #5877 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 0 | #5943 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #5558, #5595, #5727, #5819, #5982 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #5849 `MATERIAL <- (ERECTED<=6, LANES<=0.9, LENGTH<=90, TYPE<=7) [RHS<=0]` | #5583, #5639, #5711, #5754, #5824, #5985 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #5615 `MATERIAL <- (LENGTH<=20, LOCATION<=3, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #5618, #5735, #6022 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5894 `MATERIAL <- (ERECTED<=2, LANES<=0.9, LENGTH<=90) [RHS<=0]` | #5635, #5651, #5728, #5756, #5825, #5854, #5897, #6014 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 0 | #5688 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #5900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5995 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=7, REL-L<=0, SPAN<=5) [RHS<=0]` | #5689, #5890 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5715 `MATERIAL <- (LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=9, T-OR-D<=9) [RHS<=0]` | #5690, #5857, #5913 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #5699 `MATERIAL <- (CLEAR-G<=9, ERECTED<=4, LENGTH<=90, PURPOSE<=6) [RHS<=0]` | #5925, #5980 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5839 `MATERIAL <- (ERECTED<=6, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=0]` | #5736, #5737, #5738, #5781, #5871, #5873, #5987 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5807 `MATERIAL <- (CLEAR-G<=9, LOCATION<=0, REL-L<=0, SPAN<=9, TYPE<=5) [RHS<=0]` | #5858, #5865, #5901 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5875 `MATERIAL <- (CLEAR-G<=9, LENGTH<=80, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=0]` | #5914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5902 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=7, RIVER<=9, SPAN<=5) [RHS<=0]` | #5924, #5993 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6221 `SPAN <- (ERECTED<=3, LENGTH<=90) [RHS<=6]` | #6040, #6059, #6060, #6070, #6074, #6075, #6077, #6132, #6149, #6152, #6186, #6189, #6220 | condizione ridondante × 13 |
| RHS=SPAN, soglia 6 | #6062 `SPAN <- (LENGTH<=90, LOCATION<=3, REL-L<=0) [RHS<=6]` | #6041, #6044 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6042 `SPAN <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6043 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, PURPOSE<=6, REL-L<=9, RIVER<=9) [RHS<=6]` | #6129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6063 `SPAN <- (LENGTH<=40, LOCATION<=9, REL-L<=0) [RHS<=6]` | #6045, #6100, #6198 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6049 `SPAN <- (ERECTED<=0, LANES<=0.9, LOCATION<=9) [RHS<=6]` | #6064, #6107, #6181 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #6052 `SPAN <- (ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=7) [RHS<=6]` | #6172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6216 `SPAN <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6) [RHS<=6]` | #6054, #6089 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6104 `SPAN <- (ERECTED<=1, LOCATION<=5, PURPOSE<=3, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6056, #6096, #6097, #6207 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #6067 `SPAN <- (ERECTED<=1, LOCATION<=4, REL-L<=0, TYPE<=4) [RHS<=6]` | #6057, #6128, #6203, #6213 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6058 `SPAN <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #6071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6185 `SPAN <- (LENGTH<=90, LOCATION<=2, RIVER<=9) [RHS<=6]` | #6061, #6214 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6068 `SPAN <- (ERECTED<=3, LOCATION<=2, REL-L<=0, TYPE<=4) [RHS<=6]` | #6090, #6092, #6167, #6168 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #6069 `SPAN <- (ERECTED<=2, LOCATION<=3, REL-L<=0, TYPE<=4) [RHS<=6]` | #6111, #6113, #6202, #6223 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6072 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=7, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6117, #6118, #6188 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #6081 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=4, PURPOSE<=6, RIVER<=9, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6082 `SPAN <- (ERECTED<=0, RIVER<=9) [RHS<=6]` | #6193 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6087 `SPAN <- (ID<=1, LENGTH<=90, LOCATION<=9, PURPOSE<=6) [RHS<=6]` | #6197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6217 `SPAN <- (LENGTH<=90, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #6088, #6120 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6095 `SPAN <- (CLEAR-G<=9, LOCATION<=0, PURPOSE<=5, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6102 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6127 `SPAN <- (ID<=1, LOCATION<=3, MATERIAL<=2, PURPOSE<=3, REL-L<=0, RIVER<=9) [RHS<=6]` | #6109, #6130, #6154, #6159, #6184 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6119 `SPAN <- (ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, TYPE<=7) [RHS<=6]` | #6174, #6206 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6121 `SPAN <- (LOCATION<=0, MATERIAL<=4, PURPOSE<=7, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6192 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6173 `SPAN <- (ID<=1, LENGTH<=90, TYPE<=5) [RHS<=6]` | #6131, #6153, #6215 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6163 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #6150, #6155, #6196 | condizione ridondante × 3 |
| RHS=SPAN, soglia 0 | #6232 `SPAN <- (ERECTED<=9, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #6286, #6418 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #6383 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=0, TYPE<=7) [RHS<=0]` | #6242, #6243, #6287, #6349, #6469, #6474, #6530, #6541 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6465 `SPAN <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, REL-L<=0, TYPE<=4) [RHS<=0]` | #6262, #6263, #6275, #6313, #6400, #6526 | condizione ridondante × 6 |
| RHS=SPAN, soglia 0 | #6410 `SPAN <- (CLEAR-G<=9, ID<=1, LENGTH<=0, LOCATION<=9) [RHS<=0]` | #6269, #6509 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6514 `SPAN <- (ERECTED<=0, LOCATION<=1) [RHS<=0]` | #6282, #6326, #6329, #6481 | condizione ridondante × 4 |
| RHS=SPAN, soglia 0 | #6340 `SPAN <- (ERECTED<=2, ID<=1, LOCATION<=3, MATERIAL<=4, REL-L<=0, TYPE<=4) [RHS<=0]` | #6520 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6342 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=9, T-OR-D<=9) [RHS<=0]` | #6458, #6517 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #6464 `SPAN <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, REL-L<=0, TYPE<=4) [RHS<=0]` | #6492 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6552 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #6599, #6643, #6719, #6730 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6554 `REL-L <- (LENGTH<=60, LOCATION<=9, MATERIAL<=4, TYPE<=6) [RHS<=2]` | #6597, #6636, #6751, #6759, #6768 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6555 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6582 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=9, SPAN<=9) [RHS<=2]` | #6556, #6602, #6664 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6608 `REL-L <- (ID<=1, LANES<=0.9, LOCATION<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6557, #6574, #6651, #6653 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6558 `REL-L <- (ID<=1, LENGTH<=70, RIVER<=9, SPAN<=5) [RHS<=2]` | #6583, #6728, #6810 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #6606 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=5) [RHS<=2]` | #6559, #6640, #6660, #6678, #6680, #6738, #6809 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6561 `REL-L <- (LENGTH<=30, LOCATION<=9, TYPE<=5) [RHS<=2]` | #6633 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6562 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #6613, #6658 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6563 `REL-L <- (LENGTH<=40, LOCATION<=9, TYPE<=4) [RHS<=2]` | #6647, #6716, #6812 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6564 `REL-L <- (ID<=1, LENGTH<=30, RIVER<=9) [RHS<=2]` | #6642, #6666, #6670, #6681, #6694, #6696, #6725, #6726, #6779, #6789, #6790, #6791, #6792, #6804 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #6565 `REL-L <- (LANES<=0.9, LENGTH<=40, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #6624, #6739 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6566 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #6568 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6569 `REL-L <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6581, #6718, #6742, #6746, #6785 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 2 | #6572 `REL-L <- (ERECTED<=5, LENGTH<=90, RIVER<=9) [RHS<=2]` | #6604, #6646, #6757 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6573 `REL-L <- (ID<=2, LENGTH<=40, RIVER<=9, SPAN<=5, TYPE<=7) [RHS<=2]` | #6575, #6626, #6690 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6578 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6576, #6598, #6610, #6637, #6686, #6771, #6806 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6629 `REL-L <- (LANES<=0.9, LENGTH<=20, MATERIAL<=4, TYPE<=7) [RHS<=2]` | #6577 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6605 `REL-L <- (LENGTH<=10, MATERIAL<=2, SPAN<=5) [RHS<=2]` | #6580, #6586, #6587, #6622, #6627, #6667, #6783 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6584 `REL-L <- (CLEAR-G<=9, ID<=2, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #6702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6723 `REL-L <- (ERECTED<=9, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6585, #6668, #6737 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #6589 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=9, T-OR-D<=9, TYPE<=7) [RHS<=2]` | #6692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6731 `REL-L <- (LENGTH<=70, LOCATION<=9, MATERIAL<=4, SPAN<=5) [RHS<=2]` | #6590, #6687 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6638 `REL-L <- (ERECTED<=2, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=2]` | #6591, #6592 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6593 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=9, MATERIAL<=2, SPAN<=9) [RHS<=2]` | #6616, #6758 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6595 `REL-L <- (ERECTED<=8, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6724, #6750, #6754, #6762 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6659 `REL-L <- (LENGTH<=30, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6600, #6644, #6760 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6601 `REL-L <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #6603, #6688, #6689, #6707, #6708, #6709, #6733, #6797 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 2 | #6767 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=9) [RHS<=2]` | #6607, #6801 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6611 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6808 `REL-L <- (LENGTH<=30, LOCATION<=9, PURPOSE<=6) [RHS<=2]` | #6612 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6615 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=9, SPAN<=9) [RHS<=2]` | #6619 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6736 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #6620 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6621 `REL-L <- (LENGTH<=90, LOCATION<=0) [RHS<=2]` | #6704, #6734, #6748 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6630 `REL-L <- (ERECTED<=9, ID<=1, SPAN<=5, TYPE<=4) [RHS<=2]` | #6706 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6631 `REL-L <- (CLEAR-G<=9, LENGTH<=70, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6635 `REL-L <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=7, TYPE<=5) [RHS<=2]` | #6714, #6715 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6645 `REL-L <- (ID<=1, LENGTH<=90, LOCATION<=9, MATERIAL<=4) [RHS<=2]` | #6669, #6735 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6648 `REL-L <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, T-OR-D<=9) [RHS<=2]` | #6700, #6811 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6744 `REL-L <- (LENGTH<=70, MATERIAL<=4, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6662, #6769 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #6663 `REL-L <- (LENGTH<=20, MATERIAL<=2, SPAN<=5, T-OR-D<=9) [RHS<=2]` | #6741, #6784 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6665 `REL-L <- (ERECTED<=0, ID<=1, RIVER<=9) [RHS<=2]` | #6671 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6672 `REL-L <- (LANES<=0.9, LOCATION<=9, MATERIAL<=4, PURPOSE<=6, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6764 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6676 `REL-L <- (ERECTED<=7, LENGTH<=30, LOCATION<=9) [RHS<=2]` | #6679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6682 `REL-L <- (ERECTED<=4, LENGTH<=70, PURPOSE<=6) [RHS<=2]` | #6710, #6756 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6685 `REL-L <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6, RIVER<=9, SPAN<=5) [RHS<=2]` | #6729, #6747 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6691 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=9, SPAN<=9) [RHS<=2]` | #6799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6693 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6) [RHS<=2]` | #6713 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6695 `REL-L <- (CLEAR-G<=9, LANES<=0.9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6697 `REL-L <- (CLEAR-G<=9, LENGTH<=20, SPAN<=5, T-OR-D<=9, TYPE<=7) [RHS<=2]` | #6773 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6786 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=9, SPAN<=9) [RHS<=2]` | #6701 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6712 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=2]` | #6775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6721 `REL-L <- (LENGTH<=30, LOCATION<=9, MATERIAL<=4) [RHS<=2]` | #6780 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6722 `REL-L <- (LENGTH<=70, LOCATION<=4, MATERIAL<=4) [RHS<=2]` | #6787 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6727 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6766 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=9) [RHS<=2]` | #6740, #6743, #6800 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6749 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, TYPE<=7) [RHS<=2]` | #6807 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6765 `REL-L <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #6761 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6763 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=9, PURPOSE<=6, T-OR-D<=9) [RHS<=2]` | #6776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6778 `REL-L <- (ERECTED<=0, LOCATION<=4) [RHS<=2]` | #6772 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6814 `REL-L <- (ERECTED<=2, LENGTH<=60) [RHS<=2]` | #6796 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #6819 `REL-L <- (CLEAR-G<=9, ERECTED<=0, ID<=2, TYPE<=4) [RHS<=1]` | #6913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6871 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #6822, #6827, #6830, #6835, #6836, #6837, #6842, #6852, #6860, #6861, #6862, #6876, #6885, #6886, #6890, #6891, #6893, #6895, #6907, #6908, #6912, #6916, #6918, #6920, #6921, #6922, #6931, #6932, #6933, #6934, #6945, #6948, #6949, #6955, #6958, #6966, #6981, #6983, #7002, #7004, #7006, #7008, #7011, #7022, #7023, #7024, #7025, #7026, #7031, #7040, #7042, #7044, #7045, #7049, #7052, #7072, #7080, #7081, #7082, #7084, #7087, #7097, #7098, #7099, #7100, #7101, #7102, #7105, #7106, #7108, #7114, #7115, #7120, #7129, #7134 | condizione ridondante × 71; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 1 | #6969 `REL-L <- (ERECTED<=0, LANES<=0.9, LOCATION<=2) [RHS<=1]` | #6833, #6834, #6838, #6873, #6914, #6917, #6919, #6962, #7001, #7003, #7005, #7007, #7035, #7047, #7050, #7057, #7075, #7095, #7096, #7103, #7104, #7128, #7130 | condizione ridondante × 23 |
| RHS=REL-L, soglia 1 | #6843 `REL-L <- (ERECTED<=9, ID<=1, LOCATION<=3, T-OR-D<=9, TYPE<=4) [RHS<=1]` | #6844, #6846, #6896, #6897, #6898, #6899, #6950, #6967, #6984 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6859 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #6954 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #6991 `REL-L <- (ERECTED<=0, ID<=1, RIVER<=9, T-OR-D<=9) [RHS<=1]` | #6865, #6874, #6926, #7077, #7093 | condizione ridondante × 5 |
| RHS=REL-L, soglia 0 | #7351 `REL-L <- (ERECTED<=1, LENGTH<=90, LOCATION<=2) [RHS<=0]` | #7143, #7144, #7160, #7166, #7167, #7169, #7173, #7177, #7178, #7179, #7180, #7183, #7185, #7187, #7188, #7189, #7191, #7192, #7195, #7201, #7203, #7204, #7212, #7218, #7220, #7221, #7223, #7224, #7225, #7227, #7228, #7230, #7232, #7239, #7241, #7242, #7246, #7247, #7252, #7253, #7261, #7265, #7266, #7268, #7286, #7294, #7303, #7306, #7310, #7313, #7321, #7322, #7326, #7330, #7332, #7336, #7340, #7344, #7348, #7349, #7350, #7360, #7361, #7368, #7373, #7374, #7375, #7379, #7389, #7395, #7396, #7398, #7400, #7401, #7403, #7414, #7418, #7419, #7420, #7423, #7428, #7429, #7434, #7435, #7439, #7441, #7452, #7454, #7466, #7474, #7476, #7477, #7481, #7482, #7486, #7487, #7489, #7490, #7494, #7502, #7503, #7504, #7505, #7508, #7510, #7511, #7512, #7524, #7526, #7528, #7540, #7552, #7553, #7554, #7561, #7564, #7567, #7570, #7571, #7572, #7578, #7580, #7581, #7583, #7584, #7594, #7595, #7596, #7598, #7600, #7601, #7614, #7617, #7623, #7625, #7626, #7627, #7629, #7631, #7632, #7634, #7637, #7638, #7642, #7647, #7648, #7650, #7658, #7665 | condizione ridondante × 148; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7416 `REL-L <- (CLEAR-G<=9, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #7605 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #7683 `TYPE <- (T-OR-D<=9) [RHS<=8]` | #7686, #7699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #7694 `TYPE <- (CLEAR-G<=9, ID<=1, LOCATION<=2) [RHS<=8]` | #7691 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7704 `TYPE <- (ID<=1, LENGTH<=90, LOCATION<=9, REL-L<=0) [RHS<=7]` | #7700, #7713, #7731, #7743, #7748, #7891 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7726 `TYPE <- (LENGTH<=90, LOCATION<=1, REL-L<=0) [RHS<=7]` | #7701, #7738, #7827 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #7838 `TYPE <- (ID<=3, LENGTH<=70, MATERIAL<=2, RIVER<=1) [RHS<=7]` | #7702, #7898 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7824 `TYPE <- (LENGTH<=90, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=7]` | #7703, #7751, #7809, #7873, #7900 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #7720 `TYPE <- (ERECTED<=6, LENGTH<=80, RIVER<=9) [RHS<=7]` | #7706, #7714, #7734, #7754, #7790, #7792, #7820, #7836, #7842 | condizione ridondante × 9 |
| RHS=TYPE, soglia 7 | #7854 `TYPE <- (ERECTED<=5, LENGTH<=10, REL-L<=9) [RHS<=7]` | #7708, #7730, #7742, #7801, #7850, #7904 | condizione ridondante × 6 |
| RHS=TYPE, soglia 7 | #7709 `TYPE <- (ERECTED<=0, LANES<=0.9, LOCATION<=9) [RHS<=7]` | #7749, #7760, #7797, #7844 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7757 `TYPE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #7710, #7771, #7773, #7795, #7804, #7812, #7845, #7883, #7894 | condizione ridondante × 9 |
| RHS=TYPE, soglia 7 | #7711 `TYPE <- (ERECTED<=2, LENGTH<=90, SPAN<=5) [RHS<=7]` | #7718, #7719, #7728, #7756, #7778, #7779, #7785, #7787, #7791, #7796, #7799, #7803, #7810, #7828, #7829, #7830, #7831, #7848, #7852, #7853, #7856, #7865, #7882, #7885, #7899, #7903 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 7 | #7716 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=2) [RHS<=7]` | #7712, #7717, #7723, #7739, #7835 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7721 `TYPE <- (ERECTED<=9, LENGTH<=70, RIVER<=9) [RHS<=7]` | #7722, #7764 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7724 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=8, RIVER<=9) [RHS<=7]` | #7768, #7786, #7793, #7869, #7877, #7896 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7733 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=7]` | #7725, #7744, #7871 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7729 `TYPE <- (LANES<=0.9, LOCATION<=0, MATERIAL<=2) [RHS<=7]` | #7741, #7772, #7805, #7823, #7832, #7879 | condizione ridondante × 6 |
| RHS=TYPE, soglia 7 | #7732 `TYPE <- (ERECTED<=0, PURPOSE<=6, T-OR-D<=9) [RHS<=7]` | #7782, #7864 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7783 `TYPE <- (ERECTED<=5, LENGTH<=90, PURPOSE<=7, REL-L<=9) [RHS<=7]` | #7736, #7789, #7800, #7834, #7888, #7892, #7893 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #7740 `TYPE <- (ERECTED<=2, ID<=1, LENGTH<=90) [RHS<=7]` | #7752, #7758, #7849, #7908 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #7746 `TYPE <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #7798, #7818, #7870 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #7747 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=7]` | #7814 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7808 `TYPE <- (LENGTH<=0, MATERIAL<=2, RIVER<=9) [RHS<=7]` | #7753, #7755, #7770, #7781, #7788, #7839, #7858, #7872, #7878, #7880, #7881 | condizione ridondante × 11 |
| RHS=TYPE, soglia 7 | #7901 `TYPE <- (ERECTED<=5, LENGTH<=90, PURPOSE<=6) [RHS<=7]` | #7759 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7761 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=90, PURPOSE<=6, REL-L<=0) [RHS<=7]` | #7813, #7889 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7907 `TYPE <- (ERECTED<=2, LENGTH<=80) [RHS<=7]` | #7762, #7765, #7784, #7851, #7860, #7887 | condizione ridondante × 6 |
| RHS=TYPE, soglia 7 | #7902 `TYPE <- (ERECTED<=2, LENGTH<=90, PURPOSE<=7) [RHS<=7]` | #7763, #7766, #7821, #7833, #7859, #7866 | condizione ridondante × 6 |
| RHS=TYPE, soglia 7 | #7767 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=2, REL-L<=1) [RHS<=7]` | #7822, #7855 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7906 `TYPE <- (ERECTED<=1, LENGTH<=90) [RHS<=7]` | #7769 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7775 `TYPE <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, RIVER<=9) [RHS<=7]` | #7777, #7861, #7862 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7776 `TYPE <- (LENGTH<=90, MATERIAL<=2, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #7863, #7875, #7876 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #7780 `TYPE <- (ID<=1, LENGTH<=40, REL-L<=0, SPAN<=5) [RHS<=7]` | #7884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7807 `TYPE <- (LENGTH<=20, MATERIAL<=2, RIVER<=1) [RHS<=7]` | #7794 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7802 `TYPE <- (ERECTED<=9, LANES<=0.9, LOCATION<=1, SPAN<=5) [RHS<=7]` | #7840 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7886 `TYPE <- (ERECTED<=5, LENGTH<=90, MATERIAL<=2) [RHS<=7]` | #7806 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7897 `TYPE <- (ERECTED<=9, LENGTH<=80, LOCATION<=7) [RHS<=7]` | #7811 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7815 `TYPE <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2, RIVER<=1) [RHS<=7]` | #7817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7819 `TYPE <- (ID<=1, LENGTH<=40, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #7837, #7841, #7867 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7825 `TYPE <- (LENGTH<=20, MATERIAL<=2, REL-L<=0, RIVER<=9) [RHS<=7]` | #7890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7826 `TYPE <- (LANES<=0.9, LENGTH<=70, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #7874 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7846 `TYPE <- (ID<=1, LENGTH<=90, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #7843, #7905 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7857 `TYPE <- (ID<=1, LENGTH<=20, MATERIAL<=2) [RHS<=7]` | #7847 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #7920 `TYPE <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=3) [RHS<=6]` | #7909, #7910, #7935, #7940, #7956, #7978, #7997, #8008, #8014, #8025, #8028, #8035, #8040, #8060, #8071, #8077, #8084, #8094, #8113, #8126, #8141, #8155, #8169, #8179, #8197, #8204 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #7919 `TYPE <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=2) [RHS<=6]` | #7911, #7915, #7917, #7927, #7964, #7967, #7973, #7982, #8012, #8059, #8121, #8167 | condizione ridondante × 12 |
| RHS=TYPE, soglia 6 | #7912 `TYPE <- (ID<=2, LANES<=0.9, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #8018, #8041, #8085, #8124 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #8007 `TYPE <- (ID<=1, LENGTH<=0, MATERIAL<=2) [RHS<=6]` | #7914, #7922, #7924, #7937, #7938, #7944, #7957, #7968, #7983, #7989, #7996, #8000, #8001, #8002, #8009, #8017, #8026, #8030, #8038, #8044, #8047, #8064, #8068, #8075, #8080, #8091, #8095, #8096, #8098, #8099, #8108, #8114, #8115, #8118, #8127, #8134, #8149, #8163, #8166, #8171, #8175, #8180, #8186, #8195, #8198, #8212, #8218 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 6 | #7988 `TYPE <- (LANES<=0.9, LENGTH<=70, LOCATION<=2, MATERIAL<=4) [RHS<=6]` | #7916, #7932, #7946, #7966, #7970, #7974, #8016, #8029, #8055, #8073, #8093, #8160, #8183 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #7918 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=1) [RHS<=6]` | #8104 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7921 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=1) [RHS<=6]` | #7928, #7930, #7949, #7953, #7963, #7965, #7981, #7984, #7991, #7993, #7995, #7998, #8003, #8013, #8050, #8052, #8069, #8076, #8092, #8110, #8112, #8143, #8172, #8176, #8182, #8192, #8196, #8209 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=TYPE, soglia 6 | #7923 `TYPE <- (ERECTED<=9, LENGTH<=20, RIVER<=9) [RHS<=6]` | #7939, #7951, #7962, #7976, #7994, #7999, #8011, #8036, #8043, #8046, #8048, #8067, #8074, #8079, #8089, #8107, #8111, #8117, #8119, #8133, #8146, #8181, #8193, #8207, #8214 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #8177 `TYPE <- (ERECTED<=2, LENGTH<=60, REL-L<=1) [RHS<=6]` | #7931, #7936, #7943, #7955, #7959, #7961, #7992, #8020, #8037, #8070, #8132, #8205 | condizione ridondante × 12 |
| RHS=TYPE, soglia 6 | #8178 `TYPE <- (ERECTED<=3, LENGTH<=60, REL-L<=0) [RHS<=6]` | #7941, #7947, #7948, #7958, #7960, #7985, #8006, #8021, #8024, #8053, #8083, #8137, #8138, #8139, #8148, #8150, #8164 | condizione ridondante × 17 |
| RHS=TYPE, soglia 6 | #7945 `TYPE <- (ID<=1, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #7971, #8116, #8145 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8015 `TYPE <- (CLEAR-G<=9, ERECTED<=6, LENGTH<=90, LOCATION<=2) [RHS<=6]` | #7972, #7977, #7987, #8031, #8032, #8054, #8063, #8129 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #7975 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #8005, #8019, #8022, #8039, #8105, #8159, #8165, #8168, #8191 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8010 `TYPE <- (ERECTED<=0, ID<=1, LANES<=0.9) [RHS<=6]` | #8082 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8090 `TYPE <- (LENGTH<=60, LOCATION<=2, MATERIAL<=4) [RHS<=6]` | #8033, #8062, #8102, #8152, #8184, #8187, #8188, #8194 | condizione ridondante × 8 |
| RHS=TYPE, soglia 6 | #8034 `TYPE <- (ERECTED<=9, LENGTH<=80, LOCATION<=2) [RHS<=6]` | #8056, #8057, #8066, #8100, #8140, #8151, #8156, #8157, #8202, #8206 | condizione ridondante × 10 |
| RHS=TYPE, soglia 6 | #8051 `TYPE <- (ERECTED<=0, LANES<=0.9, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #8106 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8058 `TYPE <- (ERECTED<=9, LENGTH<=60, LOCATION<=7, T-OR-D<=9) [RHS<=6]` | #8120, #8174, #8201 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #8078 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=20, LOCATION<=9) [RHS<=6]` | #8061, #8072, #8087, #8142, #8158, #8189, #8200, #8213 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #8109 `TYPE <- (ERECTED<=0, LENGTH<=90, T-OR-D<=9) [RHS<=6]` | #8103, #8135, #8199 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #8122 `TYPE <- (LENGTH<=70, LOCATION<=4, MATERIAL<=4, PURPOSE<=6, T-OR-D<=9) [RHS<=6]` | #8128, #8130, #8144, #8154, #8203 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8217 `TYPE <- (ID<=1, LENGTH<=90, LOCATION<=4, SPAN<=5) [RHS<=6]` | #8161, #8170 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #8252 `TYPE <- (ERECTED<=0, PURPOSE<=6, REL-L<=1, RIVER<=1) [RHS<=5]` | #8223, #8227, #8231, #8233, #8234, #8239, #8254, #8255, #8256, #8258, #8262, #8263, #8268, #8276, #8286, #8291, #8304, #8306, #8326 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=TYPE, soglia 5 | #8226 `TYPE <- (ERECTED<=9, LENGTH<=70, LOCATION<=6, PURPOSE<=6, REL-L<=1) [RHS<=5]` | #8224, #8225, #8228, #8232, #8246, #8264, #8273, #8289, #8298, #8311, #8327, #8328 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 5 | #8260 `TYPE <- (ID<=1, LENGTH<=90, LOCATION<=2, MATERIAL<=2) [RHS<=5]` | #8235, #8236, #8237, #8244, #8261, #8288, #8313 | condizione ridondante × 7 |
| RHS=TYPE, soglia 5 | #8265 `TYPE <- (LANES<=0.9, LENGTH<=90, LOCATION<=4, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #8238, #8241, #8242, #8243, #8250, #8259, #8266, #8267, #8271, #8275, #8282, #8294, #8307 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 5 | #8274 `TYPE <- (ERECTED<=0, LANES<=0.9, RIVER<=1, T-OR-D<=9) [RHS<=5]` | #8245, #8280, #8300, #8308, #8319, #8321, #8333 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8296 `TYPE <- (ERECTED<=9, ID<=1, LANES<=0.9, LOCATION<=1, SPAN<=5) [RHS<=5]` | #8249 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #8269 `TYPE <- (ERECTED<=9, LENGTH<=90, LOCATION<=1, MATERIAL<=2) [RHS<=5]` | #8279, #8285, #8287, #8292, #8305, #8309, #8314, #8322, #8323, #8329, #8332 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 5 | #8270 `TYPE <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6, REL-L<=0, RIVER<=9) [RHS<=5]` | #8272, #8277, #8281, #8283, #8293, #8297, #8299, #8315 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 4 | #8340 `TYPE <- (ID<=1, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #8334, #8336, #8338, #8339, #8341, #8342 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 4 | #8335 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=80, PURPOSE<=7, REL-L<=0, RIVER<=1) [RHS<=4]` | #8337, #8343 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #8881 `TYPE <- (ERECTED<=3, LENGTH<=40, REL-L<=0) [RHS<=0]` | #8344, #8352, #8358, #8365, #8374, #8381, #8383, #8385, #8388, #8406, #8408, #8436, #8449, #8453, #8457, #8462, #8464, #8467, #8472, #8480, #8486, #8490, #8499, #8510, #8512, #8556, #8560, #8566, #8568, #8570, #8588, #8599, #8611, #8614, #8631, #8641, #8654, #8659, #8683, #8690, #8701, #8703, #8718, #8734, #8742, #8760, #8769, #8774, #8777, #8781, #8784, #8809, #8815, #8824, #8827, #8837, #8850, #8852, #8885, #8894, #8899, #8903, #8935, #8939, #8960 | condizione ridondante × 65 |
| RHS=TYPE, soglia 0 | #8954 `TYPE <- (ERECTED<=2, LENGTH<=0) [RHS<=0]` | #8345, #8346, #8350, #8354, #8359, #8361, #8362, #8364, #8367, #8368, #8375, #8376, #8377, #8378, #8393, #8395, #8399, #8401, #8409, #8415, #8421, #8422, #8425, #8428, #8430, #8432, #8434, #8448, #8451, #8458, #8471, #8474, #8478, #8482, #8484, #8494, #8496, #8501, #8508, #8515, #8520, #8524, #8525, #8526, #8529, #8532, #8537, #8538, #8544, #8547, #8548, #8549, #8550, #8551, #8554, #8559, #8562, #8571, #8575, #8577, #8579, #8585, #8589, #8590, #8595, #8596, #8604, #8615, #8619, #8625, #8627, #8638, #8642, #8648, #8655, #8657, #8667, #8669, #8674, #8675, #8686, #8688, #8691, #8692, #8693, #8695, #8706, #8710, #8714, #8721, #8723, #8727, #8731, #8737, #8741, #8745, #8748, #8750, #8752, #8756, #8761, #8765, #8770, #8785, #8786, #8787, #8793, #8797, #8800, #8802, #8816, #8826, #8831, #8833, #8838, #8847, #8854, #8857, #8860, #8864, #8865, #8868, #8869, #8875, #8879, #8882, #8886, #8891, #8896, #8898, #8904, #8906, #8908, #8914, #8923, #8927, #8928, #8929, #8930, #8932, #8934, #8945, #8946, #8950, #8958 | condizione ridondante × 145 |
| RHS=TYPE, soglia 0 | #8616 `TYPE <- (ERECTED<=1, LENGTH<=90, LOCATION<=2) [RHS<=0]` | #8349, #8355, #8363, #8369, #8372, #8373, #8380, #8387, #8389, #8400, #8418, #8439, #8442, #8444, #8445, #8456, #8466, #8468, #8469, #8477, #8487, #8489, #8491, #8495, #8504, #8506, #8514, #8518, #8519, #8521, #8523, #8533, #8534, #8539, #8552, #8555, #8565, #8578, #8583, #8586, #8591, #8594, #8598, #8601, #8608, #8609, #8612, #8618, #8635, #8643, #8650, #8652, #8653, #8656, #8660, #8662, #8663, #8664, #8665, #8672, #8694, #8704, #8708, #8716, #8717, #8725, #8728, #8738, #8747, #8762, #8763, #8772, #8779, #8780, #8783, #8788, #8789, #8794, #8798, #8801, #8806, #8807, #8808, #8810, #8817, #8818, #8832, #8834, #8839, #8846, #8858, #8859, #8871, #8874, #8887, #8888, #8890, #8893, #8918, #8919, #8925, #8926, #8938, #8949, #8957, #8959 | condizione ridondante × 103; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #8622 `TYPE <- (ERECTED<=2, LENGTH<=80, LOCATION<=2) [RHS<=0]` | #8357, #8360, #8366, #8379, #8382, #8384, #8386, #8397, #8402, #8404, #8405, #8407, #8412, #8417, #8435, #8446, #8452, #8454, #8460, #8463, #8465, #8470, #8476, #8481, #8488, #8492, #8493, #8500, #8511, #8528, #8543, #8546, #8557, #8564, #8567, #8569, #8574, #8576, #8592, #8593, #8597, #8600, #8613, #8624, #8629, #8630, #8632, #8633, #8636, #8646, #8658, #8661, #8671, #8684, #8685, #8700, #8702, #8712, #8729, #8735, #8740, #8743, #8764, #8766, #8767, #8773, #8776, #8778, #8782, #8792, #8796, #8814, #8823, #8825, #8830, #8840, #8844, #8845, #8851, #8853, #8863, #8884, #8892, #8895, #8900, #8921, #8933, #8937, #8953 | condizione ridondante × 88; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8371 `TYPE <- (ERECTED<=6, ID<=1, LOCATION<=1, REL-L<=0, SPAN<=5) [RHS<=0]` | #8502, #8775, #8821 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8581 `TYPE <- (CLEAR-G<=9, ERECTED<=2, LENGTH<=10) [RHS<=0]` | #8392, #8394, #8396, #8411, #8413, #8416, #8424, #8426, #8429, #8431, #8433, #8443, #8450, #8455, #8461, #8473, #8475, #8498, #8507, #8509, #8517, #8522, #8527, #8540, #8545, #8553, #8558, #8561, #8563, #8573, #8603, #8610, #8617, #8620, #8626, #8637, #8640, #8644, #8649, #8666, #8668, #8670, #8677, #8678, #8679, #8680, #8687, #8689, #8696, #8697, #8699, #8709, #8713, #8719, #8722, #8724, #8730, #8736, #8739, #8744, #8749, #8751, #8754, #8768, #8771, #8795, #8799, #8811, #8812, #8813, #8828, #8829, #8836, #8841, #8849, #8855, #8856, #8862, #8872, #8873, #8878, #8880, #8883, #8889, #8901, #8907, #8911, #8920, #8924, #8931, #8936, #8952 | condizione ridondante × 89; a parità di distanza, si tiene la prima nell'ordine del file × 3 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 2392 | `PURPOSE <- (RIVER<=9) [RHS<=8]` | 297 |
| 2399 | `PURPOSE <- (CLEAR-G<=9) [RHS<=8]` | 470 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 48.09%; il minimo è 48.09%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 8961 a 5598 regole riduce il termine quadratico di circa **2.6 volte** ((8961/5598)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 4996 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_56_1/soglia_9/rfd_potate_bridges_56_1_soglia_9.csv`
