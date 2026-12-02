# Potatura semantica delle RFD — bridges_14_4, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_bridges.csv`
- Dataset: `bridges_14_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 8961 |
| RFD dopo il pruning | 7729 |
| RFD rimosse | 1232 |
| Riduzione | 13.7% |
| Gruppi (RHS, soglia RHS) | 47 |
| Cluster totali | 7729 |
| Cluster con più di una RFD | 164 |
| Cluster da una sola RFD | 7565 |
| RFD con donor set vuoto (non fuse) | 7470 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.34x |

## Lettura del risultato

La riduzione è 13.7% (1232 regole su 8961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 164 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=LOCATION, soglia RHS=8. Cluster di 3 regole; rappresentante scelta: #1262 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1212 | `LOCATION <- (CLEAR-G<=9, ID<=2, LANES<=0.9, LENGTH<=50, PURPOSE<=6, REL-L<=9, T-OR-D<=9, TYPE<=6) [RHS<=8]` | 8 | 10 | 0.0000 | 0.0000 | condizione ridondante (3 attributo/i in più del rappresentante) |
| 1262 | `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=8]` | 5 | 10 | 0.0000 | 0.0000 | **rappresentante** |

La regola #1212 ha 8 attributi LHS contro 5 di #1262, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=CLEAR-G, soglia RHS=0. Cluster di 13 regole; rappresentante scelta: #4322 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=9) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4322 | `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=9) [RHS<=0]` | 5 | 6 | 0.3333 | 0.0000 | **rappresentante** |
| 4323 | `CLEAR-G <- (LENGTH<=40, MATERIAL<=4, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=0]` | 5 | 6 | 0.3333 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 4326 | `CLEAR-G <- (LENGTH<=30, MATERIAL<=4, RIVER<=9, T-OR-D<=9, TYPE<=7) [RHS<=0]` | 5 | 6 | 1.8333 | 0.1667 | sbilanciata (somma distanze 1.8333 contro 0.3333) |
| 4511 | `CLEAR-G <- (LENGTH<=30, LOCATION<=9, MATERIAL<=4, T-OR-D<=9, TYPE<=7) [RHS<=0]` | 5 | 6 | 1.8333 | 0.1667 | sbilanciata (somma distanze 1.8333 contro 0.3333) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #4322 ha la somma di distanze minima (0.3333). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #4326 (1.8333). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 9 | #1185 `LOCATION <- (LANES<=0.9, LENGTH<=20, RIVER<=9) [RHS<=9]` | #1195 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 9 | #1191 `LOCATION <- (ERECTED<=1, LANES<=0.9, MATERIAL<=4, REL-L<=0, RIVER<=1) [RHS<=9]` | #1188, #1189, #1193, #1194 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 8 | #1202 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #1204, #1206, #1213, #1214, #1215, #1216, #1217, #1228, #1230, #1231, #1235, #1238, #1243, #1244, #1245, #1247, #1250, #1251, #1254, #1255, #1256, #1257, #1258, #1259, #1263 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 8 | #1209 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=8]` | #1205, #1248, #1252 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #1262 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=8]` | #1212, #1249 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 8 | #1222 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, RIVER<=9, SPAN<=5, TYPE<=6) [RHS<=8]` | #1218, #1219, #1220, #1227 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #1246 `LOCATION <- (LANES<=0.9, LENGTH<=70, MATERIAL<=4, REL-L<=0, TYPE<=5) [RHS<=8]` | #1221, #1241, #1261 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 8 | #1237 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=9, TYPE<=5) [RHS<=8]` | #1232 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1233 `LOCATION <- (ID<=1, LENGTH<=90, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #1234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1266 `LOCATION <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, REL-L<=1, SPAN<=5, TYPE<=6) [RHS<=7]` | #1284, #1295, #1303, #1366, #1420, #1422 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #1287 `LOCATION <- (LENGTH<=40, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #1267, #1269, #1286, #1305, #1306, #1307, #1315, #1318, #1321, #1326, #1329, #1335, #1339, #1349, #1360, #1363, #1368, #1370, #1377, #1385, #1389, #1398, #1400, #1404, #1411, #1416, #1423, #1425, #1427, #1437, #1449, #1456, #1463, #1464, #1465, #1467, #1476, #1477 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 7 | #1271 `LOCATION <- (LANES<=0.9, LENGTH<=40, RIVER<=1, T-OR-D<=9) [RHS<=7]` | #1270, #1274, #1313, #1324, #1336, #1350, #1429, #1438, #1461 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1273 `LOCATION <- (ERECTED<=7, LENGTH<=30, RIVER<=1) [RHS<=7]` | #1272, #1275, #1277, #1280, #1285, #1293, #1323, #1333, #1340, #1354, #1361, #1372, #1383, #1388, #1396, #1407, #1410, #1413, #1418, #1432, #1436, #1443, #1448, #1469 | condizione ridondante × 24 |
| RHS=LOCATION, soglia 7 | #1294 `LOCATION <- (LANES<=0.9, LENGTH<=20, RIVER<=9, SPAN<=5) [RHS<=7]` | #1276, #1281, #1289, #1317, #1328, #1332, #1337, #1341, #1356, #1365, #1369, #1374, #1379, #1386, #1394, #1399, #1401, #1408, #1415, #1431, #1441, #1457 | condizione ridondante × 22 |
| RHS=LOCATION, soglia 7 | #1419 `LOCATION <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=7]` | #1279, #1406, #1440 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #1282 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=7]` | #1296, #1455 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #1417 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, REL-L<=0, TYPE<=5) [RHS<=7]` | #1283, #1450, #1453, #1459 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #1290 `LOCATION <- (ID<=1, LENGTH<=90, MATERIAL<=4, RIVER<=9, TYPE<=4) [RHS<=7]` | #1291, #1292, #1319, #1320, #1325, #1327, #1382, #1424, #1473 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 7 | #1478 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=40, PURPOSE<=6, TYPE<=4) [RHS<=7]` | #1297, #1421, #1454 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #1447 `LOCATION <- (LENGTH<=90, REL-L<=0, RIVER<=9, TYPE<=4) [RHS<=7]` | #1302, #1312, #1338, #1364, #1376, #1378, #1393, #1403, #1405, #1412, #1428, #1433 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 7 | #1343 `LOCATION <- (LANES<=0.9, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | #1384, #1446 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #1380 `LOCATION <- (LANES<=0.9, LENGTH<=40, RIVER<=9, TYPE<=5) [RHS<=7]` | #1357, #1359, #1367, #1387, #1390, #1402, #1409, #1430, #1444, #1466 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 7 | #1442 `LOCATION <- (CLEAR-G<=9, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=7]` | #1373, #1479 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1494 `LOCATION <- (ERECTED<=5, LENGTH<=30, RIVER<=1) [RHS<=6]` | #1484, #1485, #1486, #1487, #1491, #1492, #1493, #1496, #1498, #1504, #1511, #1513, #1516, #1519, #1522, #1524, #1525, #1532, #1534, #1539, #1540, #1541, #1543, #1548, #1550, #1553, #1555, #1559, #1561, #1574, #1575, #1578, #1579, #1588, #1590, #1601, #1603, #1604, #1605, #1606, #1607, #1609, #1610, #1611, #1614, #1617, #1621, #1624, #1626, #1627, #1628, #1629, #1631, #1633, #1637, #1638, #1643, #1644, #1645, #1646, #1648, #1653, #1664, #1668, #1671, #1678, #1679, #1680, #1682, #1683, #1685, #1690, #1692, #1699, #1705, #1706, #1707, #1708, #1709, #1711, #1712, #1713, #1716, #1720, #1721, #1723, #1724, #1734, #1737, #1745, #1752, #1759, #1765, #1771, #1773 | condizione ridondante × 95 |
| RHS=LOCATION, soglia 6 | #1696 `LOCATION <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6, SPAN<=5, T-OR-D<=9, TYPE<=4) [RHS<=6]` | #1500, #1666, #1667, #1735 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 6 | #1618 `LOCATION <- (ID<=1, LENGTH<=40, REL-L<=0, RIVER<=9, SPAN<=5, TYPE<=6) [RHS<=6]` | #1508, #1509, #1542, #1571, #1620, #1656, #1681, #1689, #1693 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1684 `LOCATION <- (LENGTH<=70, REL-L<=0, SPAN<=5, T-OR-D<=9, TYPE<=3) [RHS<=6]` | #1510, #1515, #1531, #1533, #1535, #1544, #1545, #1546, #1549, #1554, #1557, #1560, #1566, #1569, #1570, #1572, #1582, #1589, #1591, #1602, #1608, #1619, #1625, #1630, #1632, #1634, #1640, #1651, #1657, #1675, #1687, #1688, #1694, #1701, #1702, #1733, #1746, #1747, #1748, #1761 | condizione ridondante × 39; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1615 `LOCATION <- (ID<=2, LENGTH<=90, REL-L<=0, RIVER<=9, SPAN<=5, TYPE<=4) [RHS<=6]` | #1547, #1587, #1658, #1695, #1753 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 6 | #1551 `LOCATION <- (LANES<=0.9, LENGTH<=70, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #1552, #1573, #1727 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1691 `LOCATION <- (ERECTED<=3, LANES<=0.9, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #1722, #1775 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1830 `LOCATION <- (LANES<=0.9, LENGTH<=20, REL-L<=1, RIVER<=9) [RHS<=5]` | #1776, #1781, #1782, #1785, #1789, #1793, #1801, #1802, #1813, #1816, #1817, #1818, #1819, #1822, #1823, #1827, #1834, #1836, #1838, #1839, #1846, #1849, #1854, #1855, #1856, #1858, #1861, #1863, #1867, #1869, #1870, #1872, #1873, #1874, #1876, #1879, #1880, #1881, #1884, #1885, #1887, #1888, #1891, #1899, #1902, #1905, #1907, #1909, #1911, #1912, #1913, #1914, #1917, #1918, #1919, #1921, #1922, #1923, #1925, #1927, #1930 | condizione ridondante × 58; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 5 | #1893 `LOCATION <- (CLEAR-G<=9, LENGTH<=30, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=5]` | #1792, #1843, #1882, #1929 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1900 `LOCATION <- (ERECTED<=1, ID<=1, LANES<=0.9, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=5]` | #1826, #1878, #1897, #1898 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 4 | #1942 `LOCATION <- (ERECTED<=9, LENGTH<=20, RIVER<=9) [RHS<=4]` | #1932, #1933, #1935, #1936, #1939, #1941, #1943, #1944, #1945, #1947, #1948, #1951, #1952, #1953, #1954, #1955, #1956, #1957, #1959, #1962, #1963, #1965, #1967, #1968, #1969, #1970, #1971, #1973, #1976, #1979, #1984, #1985, #1986, #1990, #1991, #1992, #1993, #1997, #1998, #2003, #2004, #2006, #2007, #2008, #2010, #2011, #2013, #2014, #2015, #2017, #2018, #2020, #2021, #2022, #2023, #2024, #2025, #2026, #2027, #2028, #2029, #2030, #2031, #2033, #2036, #2037, #2038, #2039, #2040, #2041 | condizione ridondante × 69; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 8 | #2393 `PURPOSE <- (T-OR-D<=9) [RHS<=8]` | #2394, #2397, #2398, #2399, #2401, #2402 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 7 | #2403 `PURPOSE <- (ERECTED<=6, REL-L<=0, RIVER<=9, SPAN<=5) [RHS<=7]` | #2404, #2517 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #2405 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #2415, #2443, #2516, #2531 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #2406 `PURPOSE <- (LENGTH<=40, SPAN<=5, TYPE<=4) [RHS<=7]` | #2436 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2410 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #2442, #2456, #2465, #2496, #2526 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 7 | #2417 `PURPOSE <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=7]` | #2448, #2523 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2493 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, LOCATION<=9) [RHS<=7]` | #2423, #2427, #2459, #2487, #2505 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2545 `PURPOSE <- (ERECTED<=4, RIVER<=9, SPAN<=5) [RHS<=7]` | #2424, #2428, #2440, #2454, #2495, #2497, #2525, #2534, #2536, #2546 | condizione ridondante × 7; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2426 `PURPOSE <- (ERECTED<=3, ID<=1, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #2468, #2476, #2480, #2500, #2502 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 7 | #2429 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #2462, #2470 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2551 `PURPOSE <- (ERECTED<=2, LENGTH<=80) [RHS<=7]` | #2433, #2437, #2518, #2529 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #2506 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #2441, #2464, #2486, #2528 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #2449 `PURPOSE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #2453, #2520, #2538 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2450 `PURPOSE <- (ERECTED<=1, ID<=1, MATERIAL<=4) [RHS<=7]` | #2479, #2541 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2460 `PURPOSE <- (ERECTED<=2, RIVER<=9, TYPE<=7) [RHS<=7]` | #2467, #2492 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #2463 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #2481, #2539, #2549 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #2475 `PURPOSE <- (ERECTED<=4, ID<=1, RIVER<=9, SPAN<=5) [RHS<=7]` | #2477, #2489, #2501, #2521 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #2491 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=9) [RHS<=7]` | #2533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2532 `PURPOSE <- (LENGTH<=40, REL-L<=1, TYPE<=4) [RHS<=7]` | #2503 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2509 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #2504 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #2573 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, TYPE<=7) [RHS<=6]` | #2565, #2568, #2577, #2582, #2587 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #2592 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #2593, #2602, #2603, #2608, #2609, #2610, #2611, #2613, #2615, #2617, #2618, #2619 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2656 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2631, #2658, #2659, #2661, #2665, #2666, #2669, #2675, #2679, #2681, #2704, #2707, #2710, #2712, #2713, #2715, #2716, #2717, #2718, #2765, #2766, #2775, #2822, #2840, #2888, #2889, #2890, #2899, #2900, #2901, #2902, #2904, #2905, #2911, #2920, #2921, #2922, #2923, #2925, #2962, #2994, #2995, #3000, #3001, #3004, #3005, #3011, #3012, #3020, #3021, #3040, #3047, #3048, #3087, #3088, #3090, #3097, #3098, #3099, #3100, #3101, #3127, #3128, #3133 | condizione ridondante × 63; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2823 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=9, T-OR-D<=9) [RHS<=0]` | #2673 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2763 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=5, MATERIAL<=4, REL-L<=1, T-OR-D<=9) [RHS<=0]` | #3091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2942 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #2884, #2914, #3052, #3132 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #2893 `PURPOSE <- (ERECTED<=9, LENGTH<=90, LOCATION<=5, MATERIAL<=2, T-OR-D<=9) [RHS<=0]` | #3061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2943 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #2913, #2915, #3089 | condizione ridondante × 3 |
| RHS=LENGTH, soglia 0 | #3300 `LENGTH <- (ERECTED<=9, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #3328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3442 `LANES <- (CLEAR-G<=9, ERECTED<=1, REL-L<=1, RIVER<=1, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #3443, #3554, #3642, #3666, #3678, #3752 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3647 `LANES <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #3444, #3523, #3524, #3537, #3546, #3576, #3754, #3788, #3810, #3829, #3928, #4084 | condizione ridondante × 12 |
| RHS=LANES, soglia 0 | #3470 `LANES <- (CLEAR-G<=9, ERECTED<=5, LENGTH<=90, LOCATION<=9, TYPE<=4) [RHS<=0]` | #3454, #3471, #3472, #3504, #3505, #3515, #3516, #3549, #3550, #3633, #3645, #3970, #4073, #4074 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 0 | #3542 `LANES <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=90, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #3658, #3912, #3975 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #3701 `LANES <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=70, LOCATION<=9) [RHS<=0]` | #3927, #4091 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4724 `CLEAR-G <- (ERECTED<=9, LENGTH<=0) [RHS<=0]` | #4122, #4143, #4144, #4154, #4172, #4181, #4187, #4198, #4212, #4280, #4283, #4284, #4290, #4312, #4315, #4438, #4448, #4527, #4528, #4646, #4651, #4673, #4696 | condizione ridondante × 23 |
| RHS=CLEAR-G, soglia 0 | #4123 `CLEAR-G <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #4126, #4128, #4177, #4180, #4224, #4227, #4325, #4362, #4378, #4509, #4510, #4532, #4536 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=CLEAR-G, soglia 0 | #4140 `CLEAR-G <- (LENGTH<=20, LOCATION<=0, TYPE<=7) [RHS<=0]` | #4125, #4127, #4194, #4199, #4226, #4228, #4229, #4230, #4231, #4279, #4292, #4335, #4345, #4444, #4452, #4453, #4456, #4585, #4613, #4629, #4630, #4659, #4660, #4664, #4665, #4716, #4717, #4721 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4134 `CLEAR-G <- (ID<=1, LENGTH<=40, RIVER<=9, SPAN<=5) [RHS<=0]` | #4130, #4131, #4166, #4167, #4168, #4169, #4191, #4213, #4218, #4222, #4267, #4300, #4301, #4303, #4305, #4310, #4311, #4319, #4339, #4340, #4342, #4343, #4344, #4356, #4380, #4384, #4392, #4401, #4402, #4447, #4454, #4461, #4472, #4476, #4485, #4489, #4499, #4521, #4522, #4534, #4537, #4538, #4552, #4579, #4607, #4608, #4615, #4616, #4622, #4669, #4688, #4698, #4712, #4713, #4714 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 26 |
| RHS=CLEAR-G, soglia 0 | #4197 `CLEAR-G <- (ERECTED<=3, ID<=1, LANES<=0.9, LOCATION<=1) [RHS<=0]` | #4135, #4145, #4266, #4374, #4464, #4468, #4547, #4580, #4594, #4597, #4601 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #4149 `CLEAR-G <- (ERECTED<=7, LENGTH<=50, RIVER<=1) [RHS<=0]` | #4150, #4245, #4360, #4372, #4518, #4519 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4322 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=9) [RHS<=0]` | #4163, #4323, #4326, #4501, #4511, #4539, #4540, #4578, #4605, #4617, #4618, #4677 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 2 |
| RHS=CLEAR-G, soglia 0 | #4171 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=0]` | #4286, #4320, #4473, #4542, #4654, #4658, #4679, #4722 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #4174 `CLEAR-G <- (LENGTH<=50, LOCATION<=9, REL-L<=0, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #4276, #4602, #4708 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4196 `CLEAR-G <- (ERECTED<=9, LENGTH<=30, PURPOSE<=7, TYPE<=6) [RHS<=0]` | #4235, #4281, #4465, #4478, #4493, #4671, #4674, #4707 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4440 `CLEAR-G <- (ERECTED<=9, LENGTH<=40, TYPE<=5) [RHS<=0]` | #4204, #4207, #4248, #4263, #4278, #4282, #4285, #4304, #4314, #4327, #4470, #4481, #4494, #4525, #4529, #4587, #4647, #4650, #4652, #4672, #4695, #4706 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4358 `CLEAR-G <- (LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=1, T-OR-D<=9) [RHS<=0]` | #4209, #4543 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4359 `CLEAR-G <- (LENGTH<=40, PURPOSE<=6, REL-L<=0, RIVER<=9, T-OR-D<=9) [RHS<=0]` | #4210, #4544 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4247 `CLEAR-G <- (ID<=1, LENGTH<=70, RIVER<=1, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #4576, #4577 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4264 `CLEAR-G <- (LENGTH<=40, MATERIAL<=4, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #4530 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4317 `CLEAR-G <- (LANES<=0.9, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #4331 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4364 `CLEAR-G <- (LENGTH<=30, LOCATION<=3, MATERIAL<=4, T-OR-D<=9) [RHS<=0]` | #4574 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4818 `T-OR-D <- (CLEAR-G<=9, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #5159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #5202 `MATERIAL <- (T-OR-D<=9) [RHS<=5]` | #5203, #5206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #5209 `MATERIAL <- (ID<=2, LOCATION<=2, REL-L<=0) [RHS<=5]` | #5213 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #5214 `MATERIAL <- (CLEAR-G<=9, ID<=1, LOCATION<=2) [RHS<=5]` | #5211 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5475 `MATERIAL <- (ERECTED<=7, LENGTH<=20) [RHS<=3]` | #5220, #5297, #5315, #5316, #5317, #5377, #5459, #5476 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5252 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=3]` | #5222, #5278, #5351, #5369, #5447 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #5223 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=1) [RHS<=3]` | #5247, #5333, #5334, #5335, #5446 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #5273 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #5229, #5238, #5308, #5362, #5402, #5460 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #5306 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=40, REL-L<=0) [RHS<=3]` | #5232 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5240 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, SPAN<=5) [RHS<=3]` | #5296, #5409, #5429, #5440, #5441 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #5462 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, TYPE<=7) [RHS<=3]` | #5282 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5318 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=3]` | #5385 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5387 `MATERIAL <- (ERECTED<=9, LANES<=0.9, LENGTH<=90) [RHS<=3]` | #5418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5483 `MATERIAL <- (ERECTED<=1, LENGTH<=90, SPAN<=3) [RHS<=0]` | #5695, #5699, #5810, #5812, #5849, #5894, #5973, #5980, #5981, #5987, #6034 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #5811 `MATERIAL <- (CLEAR-G<=9, LOCATION<=0, REL-L<=0, TYPE<=4) [RHS<=0]` | #5490, #5491, #5786, #5787, #5807, #5901, #6010 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #5521 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=90, REL-L<=0, TYPE<=5) [RHS<=0]` | #5581, #5635, #5706, #5768, #5896, #5897, #5985 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #5523 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #5704, #5705, #5767, #5931, #5932, #5933, #5939 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5534 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=9, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #5536, #5830, #5875, #5914 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #6032 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, TYPE<=5) [RHS<=0]` | #5557, #5643, #5821 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #5718 `MATERIAL <- (ERECTED<=9, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #5563, #5564, #5650, #5651, #5652, #5679, #5680, #5683, #5719, #5737, #5738, #5739, #5824, #5825, #5838, #5873, #5972, #6013 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5620 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=9, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #5621, #5622, #5662, #5663, #5673, #5712, #5713, #5902, #5957, #5958, #5959 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #5627 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #5694, #5995 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5728 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, REL-L<=1, RIVER<=9) [RHS<=0]` | #5639, #5640, #5641, #5806 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5908 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, TYPE<=5) [RHS<=0]` | #5642, #5688, #5822, #5823, #5900, #6033 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=MATERIAL, soglia 0 | #5966 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #5653, #5654, #5924, #5993, #5994, #5996 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #5992 `MATERIAL <- (ERECTED<=6, LANES<=0.9, LENGTH<=90, PURPOSE<=6) [RHS<=0]` | #6014 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6158 `SPAN <- (LANES<=0.9, LOCATION<=0, MATERIAL<=2, T-OR-D<=9) [RHS<=6]` | #6042, #6190, #6192, #6206 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #6093 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #6045, #6060, #6063, #6070, #6100, #6162, #6173, #6198 | condizione ridondante × 8 |
| RHS=SPAN, soglia 6 | #6050 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=1) [RHS<=6]` | #6053, #6068, #6085, #6090, #6111, #6122, #6128, #6140, #6146, #6167, #6208, #6211, #6223 | condizione ridondante × 13 |
| RHS=SPAN, soglia 6 | #6052 `SPAN <- (ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=7) [RHS<=6]` | #6087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6054 `SPAN <- (LENGTH<=40, PURPOSE<=6, RIVER<=9) [RHS<=6]` | #6076 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6139 `SPAN <- (ERECTED<=5, ID<=1, LANES<=0.9, LOCATION<=3, REL-L<=1) [RHS<=6]` | #6055 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6150 `SPAN <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=9) [RHS<=6]` | #6056, #6096, #6097, #6104, #6155, #6207 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6114 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=2, T-OR-D<=9) [RHS<=6]` | #6057, #6106, #6180, #6203, #6204, #6213 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6058 `SPAN <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #6071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6073 `SPAN <- (ERECTED<=6, LANES<=0.9, LOCATION<=3, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6101, #6116, #6166 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6221 `SPAN <- (ERECTED<=3, LENGTH<=90) [RHS<=6]` | #6075, #6212, #6222 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6086 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=4, RIVER<=9, T-OR-D<=9, TYPE<=5) [RHS<=6]` | #6209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6095 `SPAN <- (CLEAR-G<=9, LOCATION<=0, PURPOSE<=5, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6102 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6121 `SPAN <- (LOCATION<=0, MATERIAL<=4, PURPOSE<=7, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6172 `SPAN <- (ID<=1, LENGTH<=90, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6179 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=3, REL-L<=1, RIVER<=9) [RHS<=6]` | #6187 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6182 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=4, REL-L<=1, RIVER<=9) [RHS<=6]` | #6188 | condizione ridondante × 1 |
| RHS=SPAN, soglia 4 | #6226 `SPAN <- (ERECTED<=1, ID<=1, LENGTH<=70) [RHS<=4]` | #6224, #6225, #6227, #6228, #6230 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6232 `SPAN <- (ERECTED<=9, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #6286, #6312, #6418 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #6374 `SPAN <- (ERECTED<=2, LENGTH<=70, LOCATION<=9) [RHS<=0]` | #6240, #6248, #6288, #6300, #6306, #6323, #6334, #6341, #6356, #6415, #6416, #6419, #6451, #6461, #6486, #6511, #6534, #6538, #6539 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6385 `SPAN <- (ERECTED<=3, LOCATION<=1, REL-L<=0, T-OR-D<=9, TYPE<=4) [RHS<=0]` | #6245, #6318, #6399, #6401, #6414, #6432, #6484, #6521, #6532 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #6342 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=9, T-OR-D<=9) [RHS<=0]` | #6458, #6517 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #6479 `SPAN <- (ERECTED<=2, LANES<=0.9, LENGTH<=90) [RHS<=0]` | #6395 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6552 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #6654, #6719, #6730 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6555 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6655 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=7, T-OR-D<=9) [RHS<=2]` | #6556, #6589, #6616, #6701, #6763, #6795 | condizione ridondante × 6 |
| RHS=REL-L, soglia 2 | #6566 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #6568, #6699 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6569 `REL-L <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6666, #6689 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6713 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=9) [RHS<=2]` | #6575, #6577, #6599, #6600, #6622, #6648, #6649, #6659, #6662, #6663, #6674, #6690, #6702, #6744 | condizione ridondante × 14 |
| RHS=REL-L, soglia 2 | #6583 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=2]` | #6597, #6625 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6595 `REL-L <- (ERECTED<=8, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6585, #6668, #6724, #6737, #6750, #6754, #6782 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6588 `REL-L <- (ERECTED<=8, ID<=1, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6675, #6745 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6777 `REL-L <- (ERECTED<=5, LOCATION<=1) [RHS<=2]` | #6611, #6767, #6802 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6631 `REL-L <- (CLEAR-G<=9, LENGTH<=70, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6634 `REL-L <- (CLEAR-G<=9, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #6635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6695 `REL-L <- (CLEAR-G<=9, LANES<=0.9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6712 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=2]` | #6775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6714 `REL-L <- (CLEAR-G<=9, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #6715, #6749, #6807 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6727 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6766 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=9) [RHS<=2]` | #6740 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #7012 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, SPAN<=5) [RHS<=1]` | #6818, #6927, #7067 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #7088 `REL-L <- (ERECTED<=5, LOCATION<=1, TYPE<=5) [RHS<=1]` | #6844, #6845, #6846, #6864, #6896, #6898, #6899, #6951, #6952, #7038, #7039, #7054, #7076, #7078, #7116 | condizione ridondante × 15 |
| RHS=REL-L, soglia 0 | #7176 `REL-L <- (ERECTED<=9, LOCATION<=0, MATERIAL<=4) [RHS<=0]` | #7301, #7579, #7593, #7603 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #7416 `REL-L <- (CLEAR-G<=9, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #7605, #7606 | condizione ridondante × 2 |
| RHS=TYPE, soglia 8 | #7683 `TYPE <- (T-OR-D<=9) [RHS<=8]` | #7686, #7699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #7694 `TYPE <- (CLEAR-G<=9, ID<=1, LOCATION<=2) [RHS<=8]` | #7691 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7705 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #7774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7906 `TYPE <- (ERECTED<=1, LENGTH<=90) [RHS<=7]` | #7711, #7732, #7737, #7740, #7743, #7748, #7764, #7783, #7871, #7872, #7878, #7901, #7902, #7907 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7717 `TYPE <- (CLEAR-G<=9, LENGTH<=30, LOCATION<=8) [RHS<=7]` | #7722, #7723, #7724, #7750, #7751, #7756, #7766, #7791, #7794, #7796, #7798, #7799, #7809, #7898, #7900, #7908 | condizione ridondante × 16 |
| RHS=TYPE, soglia 6 | #7934 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #7969, #7971, #7979, #8004, #8023, #8027, #8116, #8219 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #8082 `TYPE <- (ERECTED<=0, ID<=1, LENGTH<=90) [RHS<=6]` | #7955, #7962, #8081, #8088, #8089, #8106, #8109, #8112, #8176, #8177, #8182, #8200 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 5 | #8284 `TYPE <- (CLEAR-G<=9, ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=9) [RHS<=5]` | #8251, #8295, #8316, #8317 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 2392 | `PURPOSE <- (RIVER<=9) [RHS<=8]` | 103 |
| 2397 | `PURPOSE <- (SPAN<=9) [RHS<=8]` | 176 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 48.30%; il minimo è 48.30%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 8961 a 7729 regole riduce il termine quadratico di circa **1.3 volte** ((8961/7729)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 7470 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_14_4/soglia_9/rfd_potate_bridges_14_4_soglia_9.csv`
