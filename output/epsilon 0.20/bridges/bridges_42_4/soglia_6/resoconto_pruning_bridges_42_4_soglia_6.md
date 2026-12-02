# Potatura semantica delle RFD — bridges_42_4, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_bridges.csv`
- Dataset: `bridges_42_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5381 |
| RFD dopo il pruning | 4117 |
| RFD rimosse | 1264 |
| Riduzione | 23.5% |
| Gruppi (RHS, soglia RHS) | 38 |
| Cluster totali | 4117 |
| Cluster con più di una RFD | 170 |
| Cluster da una sola RFD | 3947 |
| RFD con donor set vuoto (non fuse) | 3816 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.71x |

## Lettura del risultato

La riduzione è 23.5% (1264 regole su 5381). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 170 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=SPAN, soglia RHS=6. Cluster di 2 regole; rappresentante scelta: #3844 `SPAN <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6) [RHS<=6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3730 | `SPAN <- (ID<=3, LENGTH<=40, LOCATION<=6, PURPOSE<=6) [RHS<=6]` | 4 | 8 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 3844 | `SPAN <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6) [RHS<=6]` | 3 | 8 | 0.0000 | 0.0000 | **rappresentante** |

La regola #3730 ha 4 attributi LHS contro 3 di #3844, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=SPAN, soglia RHS=6. Cluster di 3 regole; rappresentante scelta: #3708 `SPAN <- (LENGTH<=40, LOCATION<=6, REL-L<=0) [RHS<=6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3708 | `SPAN <- (LENGTH<=40, LOCATION<=6, REL-L<=0) [RHS<=6]` | 3 | 4 | 0.2000 | 0.0000 | **rappresentante** |
| 3740 | `SPAN <- (LENGTH<=40, REL-L<=0, RIVER<=6) [RHS<=6]` | 3 | 5 | 0.4000 | 0.2000 | sbilanciata (somma distanze 0.4000 contro 0.2000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #3708 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #3740 (0.4000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 6 | #750 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #748, #759, #774, #785, #787, #792, #798, #804, #821, #848, #855, #862, #876, #886, #893, #914, #925 | condizione ridondante × 17 |
| RHS=LOCATION, soglia 5 | #1026 `LOCATION <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, SPAN<=5, TYPE<=3) [RHS<=5]` | #945, #967, #970, #975, #977, #999, #1057, #1074, #1075, #1076 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 5 | #976 `LOCATION <- (ID<=1, LENGTH<=10, RIVER<=6, TYPE<=6) [RHS<=5]` | #960, #1014, #1049 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #1380 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #1391, #1392, #1394, #1401, #1402 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #1405 `PURPOSE <- (ERECTED<=3, LOCATION<=1, MATERIAL<=4, T-OR-D<=6, TYPE<=6) [RHS<=6]` | #1381, #1383, #1387, #1398, #1399, #1400, #1406, #1412 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 6 | #1403 `PURPOSE <- (ERECTED<=2, LOCATION<=2, MATERIAL<=4, T-OR-D<=6, TYPE<=6) [RHS<=6]` | #1382, #1386, #1388, #1389, #1390, #1397, #1404, #1408, #1411 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 6 | #1393 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, T-OR-D<=6, TYPE<=6) [RHS<=6]` | #1384, #1407 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 6 | #1395 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, TYPE<=6) [RHS<=6]` | #1409 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 4 | #1413 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #1417, #1427, #1428, #1433, #1437 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 4 | #1414 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #1416, #1429, #1431, #1432, #1438 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 4 | #1424 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, TYPE<=5) [RHS<=4]` | #1415, #1421, #1434 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 4 | #1419 `PURPOSE <- (ERECTED<=1, LOCATION<=2, REL-L<=0, T-OR-D<=6) [RHS<=4]` | #1418, #1420, #1425, #1436, #1441 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #1423 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #1430, #1439 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #1474 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #1442, #1446, #1447, #1449, #1450, #1451, #1476, #1486, #1493, #1494, #1503, #1509, #1510, #1513, #1516, #1534, #1539, #1545, #1548, #1579, #1583, #1594, #1606, #1611, #1613, #1626, #1633, #1657, #1668, #1689, #1697, #1704, #1707, #1712, #1731, #1740, #1759, #1774, #1796, #1819, #1829 | condizione ridondante × 41 |
| RHS=PURPOSE, soglia 0 | #1834 `PURPOSE <- (ERECTED<=0, LENGTH<=60) [RHS<=0]` | #1443, #1445, #1456, #1458, #1459, #1460, #1471, #1472, #1473, #1475, #1478, #1479, #1485, #1487, #1491, #1492, #1511, #1533, #1551, #1564, #1565, #1566, #1567, #1576, #1580, #1593, #1601, #1604, #1610, #1634, #1635, #1644, #1656, #1665, #1688, #1709, #1718, #1720, #1733, #1735, #1737, #1741, #1746, #1758, #1761, #1794, #1817, #1828, #1833 | condizione ridondante × 49 |
| RHS=PURPOSE, soglia 0 | #1462 `PURPOSE <- (ERECTED<=6, LENGTH<=0, RIVER<=6) [RHS<=0]` | #1444, #1448, #1453, #1454, #1455, #1457, #1463, #1464, #1465, #1468, #1469, #1470, #1483, #1488, #1489, #1500, #1501, #1502, #1506, #1515, #1519, #1521, #1523, #1525, #1530, #1531, #1532, #1536, #1537, #1540, #1541, #1542, #1544, #1550, #1553, #1557, #1559, #1562, #1563, #1569, #1570, #1574, #1582, #1585, #1587, #1588, #1589, #1596, #1597, #1602, #1605, #1615, #1616, #1620, #1622, #1625, #1630, #1632, #1640, #1642, #1646, #1649, #1651, #1653, #1658, #1660, #1667, #1669, #1670, #1674, #1675, #1682, #1686, #1693, #1695, #1699, #1701, #1721, #1723, #1725, #1726, #1727, #1728, #1732, #1745, #1748, #1751, #1754, #1755, #1756, #1762, #1765, #1766, #1767, #1797, #1798, #1800, #1803, #1805, #1810, #1814, #1821, #1825, #1831, #1832 | condizione ridondante × 102; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #1672 `PURPOSE <- (ERECTED<=1, LOCATION<=4, REL-L<=0, TYPE<=4) [RHS<=0]` | #1452, #1497, #1549, #1575, #1637, #1681, #1716, #1717, #1749, #1776, #1793, #1818, #1839 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1467 `PURPOSE <- (ERECTED<=1, ID<=1, LOCATION<=5, REL-L<=0, SPAN<=6) [RHS<=0]` | #1528, #1554, #1684, #1692, #1752 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #1578 `PURPOSE <- (ERECTED<=2, LOCATION<=5, REL-L<=0, SPAN<=3, T-OR-D<=6) [RHS<=0]` | #1477, #1495, #1512, #1514, #1526, #1538, #1547, #1592, #1609, #1612, #1614, #1627, #1645, #1663, #1696, #1703, #1711, #1713, #1770, #1775, #1812 | condizione ridondante × 21 |
| RHS=PURPOSE, soglia 0 | #1584 `PURPOSE <- (ERECTED<=6, LENGTH<=20, RIVER<=6, SPAN<=5) [RHS<=0]` | #1481, #1484, #1518, #1520, #1522, #1524, #1529, #1543, #1552, #1556, #1568, #1571, #1586, #1591, #1600, #1629, #1631, #1639, #1643, #1650, #1652, #1659, #1666, #1678, #1685, #1694, #1714, #1724, #1744, #1764, #1804, #1808 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #1535 `PURPOSE <- (ERECTED<=6, LENGTH<=60, LOCATION<=5, TYPE<=5) [RHS<=0]` | #1499, #1504, #1555, #1572, #1581, #1599, #1621, #1636, #1662, #1673, #1690, #1769, #1799, #1820, #1840 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1623 `PURPOSE <- (ERECTED<=3, LENGTH<=60, LOCATION<=5) [RHS<=0]` | #1507, #1508, #1561, #1617, #1618, #1619, #1648, #1743, #1771, #1788, #1807, #1816, #1836, #1837 | condizione ridondante × 14 |
| RHS=PURPOSE, soglia 0 | #1671 `PURPOSE <- (ERECTED<=0, LOCATION<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #1638, #1655, #1676, #1708, #1710, #1719, #1730, #1734, #1736, #1739, #1757, #1760, #1783, #1795, #1823, #1830, #1841 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1789 `PURPOSE <- (ERECTED<=6, LENGTH<=0, REL-L<=0) [RHS<=0]` | #1683, #1691, #1698, #1700, #1715, #1722, #1729, #1738, #1747, #1750, #1753, #1763, #1768, #1772, #1773, #1778, #1779, #1780, #1784, #1785, #1786, #1787, #1790, #1792, #1806, #1813, #1815, #1824, #1827, #1838 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2036 `LANES <- (ERECTED<=1, LENGTH<=60, SPAN<=3) [RHS<=0]` | #2028, #2048, #2053, #2059, #2064, #2117, #2149, #2150, #2154, #2158, #2206, #2268, #2271, #2309, #2323, #2324, #2325, #2363, #2366, #2370 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LANES, soglia 0 | #2050 `LANES <- (CLEAR-G<=6, ERECTED<=0, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=0]` | #2029, #2030, #2031, #2032, #2100, #2102, #2109, #2129, #2132, #2157, #2166, #2219, #2238, #2243, #2246, #2251, #2255, #2259, #2276, #2281, #2307, #2313, #2334, #2336, #2342, #2355, #2373, #2390 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #2035 `LANES <- (ERECTED<=6, LENGTH<=20, SPAN<=5) [RHS<=0]` | #2037, #2039, #2047, #2054, #2057, #2061, #2065, #2085, #2088, #2089, #2090, #2108, #2110, #2111, #2133, #2141, #2142, #2152, #2171, #2172, #2174, #2176, #2202, #2204, #2208, #2213, #2214, #2218, #2231, #2235, #2236, #2257, #2278, #2279, #2290, #2310, #2349, #2353, #2378, #2386 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LANES, soglia 0 | #2038 `LANES <- (LENGTH<=0, MATERIAL<=4, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=0]` | #2112, #2136, #2194, #2195, #2205, #2263, #2301, #2302, #2348 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #2040 `LANES <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=4, PURPOSE<=6, T-OR-D<=6) [RHS<=0]` | #2131 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2333 `LANES <- (CLEAR-G<=6, ERECTED<=0, LOCATION<=4, TYPE<=5) [RHS<=0]` | #2046, #2062, #2063, #2072, #2073, #2074, #2075, #2081, #2083, #2098, #2101, #2103, #2115, #2146, #2147, #2163, #2167, #2168, #2169, #2173, #2178, #2179, #2187, #2188, #2189, #2190, #2191, #2197, #2198, #2210, #2220, #2239, #2245, #2250, #2252, #2256, #2262, #2269, #2275, #2280, #2285, #2312, #2326, #2335, #2338, #2339, #2340, #2343, #2357, #2358, #2359, #2360, #2389 | condizione ridondante × 53 |
| RHS=LANES, soglia 0 | #2051 `LANES <- (CLEAR-G<=6, ERECTED<=6, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2066, #2291, #2367 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #2092 `LANES <- (ERECTED<=6, LENGTH<=60, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #2055, #2084, #2095, #2096, #2097, #2116, #2124, #2125, #2170, #2180, #2216, #2224, #2230, #2233, #2305, #2328, #2329, #2330, #2331, #2364, #2365, #2385 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #2140 `LANES <- (ERECTED<=1, LENGTH<=60, RIVER<=6, SPAN<=5) [RHS<=0]` | #2087, #2094, #2184, #2199, #2212, #2315, #2321, #2322, #2345, #2375 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #2128 `LANES <- (CLEAR-G<=6, ERECTED<=0, ID<=1, REL-L<=0, RIVER<=6, SPAN<=5) [RHS<=0]` | #2091, #2119, #2200, #2229, #2249, #2284, #2356 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #2153 `LANES <- (ID<=1, LENGTH<=0, TYPE<=5) [RHS<=0]` | #2215, #2217 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #2387 `LANES <- (ERECTED<=1, LENGTH<=30) [RHS<=0]` | #2183, #2228, #2248, #2288 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #2225 `LANES <- (LENGTH<=0, PURPOSE<=6, SPAN<=3, TYPE<=6) [RHS<=0]` | #2258 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2841 `CLEAR-G <- (ERECTED<=6, LENGTH<=0) [RHS<=0]` | #2392, #2411, #2450, #2464, #2512, #2571, #2644, #2738, #2782 | condizione ridondante × 9 |
| RHS=CLEAR-G, soglia 0 | #2406 `CLEAR-G <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=0]` | #2393, #2395, #2396, #2397, #2413, #2434, #2435, #2451, #2452, #2470, #2471, #2472, #2473, #2475, #2504, #2544, #2546, #2560, #2568, #2569, #2570, #2594, #2610, #2616, #2631, #2632, #2665, #2674, #2676, #2693, #2694, #2696, #2697, #2724, #2725, #2731, #2742, #2757, #2794, #2796, #2818 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #2394 `CLEAR-G <- (LENGTH<=40, LOCATION<=6, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2414, #2419, #2427, #2439, #2543, #2561, #2589, #2611, #2666, #2743, #2807 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2745 `CLEAR-G <- (ID<=1, LANES<=0.6, LOCATION<=1, REL-L<=0) [RHS<=0]` | #2403, #2749 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2469 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | #2432, #2480, #2481, #2482, #2576, #2577, #2591, #2595, #2663, #2675, #2681, #2682, #2704, #2791, #2792, #2812 | condizione ridondante × 16 |
| RHS=CLEAR-G, soglia 0 | #2837 `CLEAR-G <- (LANES<=0.6, LENGTH<=40, LOCATION<=4, TYPE<=4) [RHS<=0]` | #2436, #2437, #2443, #2444, #2457, #2459, #2460, #2497, #2498, #2499, #2500, #2514, #2519, #2520, #2526, #2550, #2551, #2552, #2586, #2596, #2597, #2618, #2619, #2627, #2685, #2688, #2689, #2711, #2712, #2722, #2723, #2729, #2746, #2747, #2748, #2752, #2754, #2760, #2761, #2767, #2771, #2800 | condizione ridondante × 42 |
| RHS=CLEAR-G, soglia 0 | #2583 `CLEAR-G <- (LOCATION<=0, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #2441, #2448, #2652 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #2447 `CLEAR-G <- (ID<=1, LANES<=0.6, LOCATION<=0) [RHS<=0]` | #2804, #2828 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2449 `CLEAR-G <- (ERECTED<=3, ID<=1, LANES<=0.6, LOCATION<=1) [RHS<=0]` | #2705, #2735, #2739 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2505 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #2455, #2540, #2541, #2547, #2750 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #2511 `CLEAR-G <- (ID<=2, LENGTH<=20, MATERIAL<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #2824 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2531 `CLEAR-G <- (ID<=1, LENGTH<=0, MATERIAL<=4) [RHS<=0]` | #2517 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2751 `CLEAR-G <- (LENGTH<=50, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=1) [RHS<=0]` | #2716 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3014 `T-OR-D <- (LANES<=0.6, LENGTH<=60, SPAN<=5, TYPE<=5) [RHS<=0]` | #2844, #2874, #2886, #2897, #2970, #2981, #2998, #2999, #3021, #3026, #3027, #3035, #3054, #3055, #3085, #3100, #3108, #3116, #3118, #3119, #3120, #3122, #3130, #3147, #3148, #3168, #3215, #3220 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=T-OR-D, soglia 0 | #2854 `T-OR-D <- (LENGTH<=40, LOCATION<=6, TYPE<=4) [RHS<=0]` | #2845, #2918, #2984, #3072, #3154 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2846 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=6, SPAN<=5) [RHS<=0]` | #3033, #3064, #3173, #3218 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2853 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=6) [RHS<=0]` | #3208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2855 `T-OR-D <- (LENGTH<=0, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2856, #2963, #2985, #3040, #3155, #3194 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #3224 `T-OR-D <- (ERECTED<=6, LENGTH<=10) [RHS<=0]` | #2862, #2863, #2914, #2915, #2927, #2928, #2929, #2956, #2957, #2979, #2983, #3004, #3005, #3007, #3008, #3032, #3037, #3056, #3076, #3077, #3078, #3109, #3127, #3128, #3133, #3165, #3166, #3167, #3172, #3178 | condizione ridondante × 30 |
| RHS=T-OR-D, soglia 0 | #2966 `T-OR-D <- (ERECTED<=0, ID<=1, LOCATION<=4) [RHS<=0]` | #2864, #2921, #2968, #3125, #3180, #3181, #3182, #3187, #3188, #3189 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3097 `T-OR-D <- (ERECTED<=0, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #2866 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2869 `T-OR-D <- (ERECTED<=3, LANES<=0.6, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #2870, #2905, #2954, #2971, #2972, #2982, #3039, #3066, #3086, #3105, #3191, #3212 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #2878 `T-OR-D <- (CLEAR-G<=6, LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=0]` | #3185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2884 `T-OR-D <- (ID<=1, LENGTH<=30, REL-L<=1) [RHS<=0]` | #3015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2920 `T-OR-D <- (CLEAR-G<=6, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #3195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2967 `T-OR-D <- (ERECTED<=6, ID<=1, LOCATION<=0) [RHS<=0]` | #3145 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3209 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=4) [RHS<=0]` | #2974, #3016, #3110, #3149 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #3009 `T-OR-D <- (LENGTH<=10, LOCATION<=4, SPAN<=5) [RHS<=0]` | #3034, #3065, #3115, #3206 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #3045 `T-OR-D <- (CLEAR-G<=6, ID<=1, LENGTH<=40, LOCATION<=6) [RHS<=0]` | #3164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3050 `T-OR-D <- (CLEAR-G<=6, LENGTH<=30, SPAN<=5, TYPE<=5) [RHS<=0]` | #3204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #3229 `MATERIAL <- (T-OR-D<=6) [RHS<=5]` | #3233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #3240 `MATERIAL <- (CLEAR-G<=6, ID<=1, LOCATION<=2) [RHS<=5]` | #3237 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #3239 `MATERIAL <- (ID<=2, LOCATION<=0, PURPOSE<=6) [RHS<=5]` | #3241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3246 `MATERIAL <- (ID<=1, LENGTH<=60, LOCATION<=6, REL-L<=0) [RHS<=3]` | #3255, #3265, #3350, #3360 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 3 | #3293 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, REL-L<=0) [RHS<=3]` | #3249, #3267, #3270, #3275, #3283, #3284, #3295, #3307, #3316, #3320, #3341, #3349, #3361 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3252 `MATERIAL <- (CLEAR-G<=6, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #3282, #3348 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3256 `MATERIAL <- (CLEAR-G<=6, LENGTH<=30, LOCATION<=6, SPAN<=5) [RHS<=3]` | #3287 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3259 `MATERIAL <- (LENGTH<=20, LOCATION<=6, REL-L<=0) [RHS<=3]` | #3279 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3319 `MATERIAL <- (CLEAR-G<=6, LENGTH<=30, PURPOSE<=6, TYPE<=6) [RHS<=3]` | #3274, #3277 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3296 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, REL-L<=0, SPAN<=5) [RHS<=3]` | #3321, #3338, #3343 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #3304 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=3]` | #3305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3377 `MATERIAL <- (CLEAR-G<=6, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #3665 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3469 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, REL-L<=1, SPAN<=5) [RHS<=0]` | #3394, #3489, #3537, #3564, #3623, #3667, #3676 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #3490 `MATERIAL <- (LANES<=0.6, LOCATION<=0, REL-L<=0, TYPE<=3) [RHS<=0]` | #3397, #3442, #3542, #3552, #3559, #3581, #3584, #3585, #3591, #3600, #3666 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3401 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=1, TYPE<=5) [RHS<=0]` | #3407 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3466 `MATERIAL <- (CLEAR-G<=6, LENGTH<=30, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #3408, #3561, #3563 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #3664 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #3417, #3465, #3467, #3505, #3535, #3549, #3560, #3589, #3590, #3621 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 0 | #3418 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3659 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3605 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, TYPE<=5) [RHS<=0]` | #3474, #3611, #3683 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3491 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=0]` | #3492 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3710 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=3, PURPOSE<=6, T-OR-D<=6) [RHS<=6]` | #3686, #3696, #3717, #3720, #3749, #3772, #3801, #3848 | condizione ridondante × 8 |
| RHS=SPAN, soglia 6 | #3707 `SPAN <- (LENGTH<=60, LOCATION<=3, REL-L<=0) [RHS<=6]` | #3687, #3690, #3765 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #3771 `SPAN <- (LENGTH<=20, LOCATION<=2) [RHS<=6]` | #3688, #3758, #3826, #3827, #3836 | condizione ridondante × 5 |
| RHS=SPAN, soglia 6 | #3689 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=3, MATERIAL<=2, PURPOSE<=6, REL-L<=6, RIVER<=6) [RHS<=6]` | #3723, #3790 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3708 `SPAN <- (LENGTH<=40, LOCATION<=6, REL-L<=0) [RHS<=6]` | #3691, #3740 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=SPAN, soglia 6 | #3693 `SPAN <- (ID<=1, LENGTH<=50, PURPOSE<=6) [RHS<=6]` | #3698, #3794, #3803 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3724 `SPAN <- (ERECTED<=0, RIVER<=6) [RHS<=6]` | #3694, #3821, #3824 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #3695 `SPAN <- (ERECTED<=5, LANES<=0.6, LOCATION<=1) [RHS<=6]` | #3839 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3764 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=3, T-OR-D<=6, TYPE<=5) [RHS<=6]` | #3699, #3726 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3704 `SPAN <- (CLEAR-G<=6, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #3715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3721 `SPAN <- (ERECTED<=2, ID<=1, LANES<=0.6, PURPOSE<=6, REL-L<=6, RIVER<=6) [RHS<=6]` | #3705, #3802 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3756 `SPAN <- (ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, TYPE<=6) [RHS<=6]` | #3711, #3825, #3831 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3713 `SPAN <- (ERECTED<=3, LOCATION<=2, REL-L<=0, TYPE<=4) [RHS<=6]` | #3731, #3745, #3753, #3774, #3780, #3798 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3718 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=6) [RHS<=6]` | #3716, #3782, #3817, #3847 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #3725 `SPAN <- (ERECTED<=3, LOCATION<=6, PURPOSE<=3, REL-L<=0, RIVER<=6) [RHS<=6]` | #3722, #3744, #3755, #3762, #3777, #3778, #3807, #3808, #3814, #3820 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=SPAN, soglia 6 | #3773 `SPAN <- (ERECTED<=5, ID<=1, LANES<=0.6, LOCATION<=3, REL-L<=1) [RHS<=6]` | #3727 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3845 `SPAN <- (LENGTH<=60, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #3729, #3757, #3816, #3841 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=SPAN, soglia 6 | #3844 `SPAN <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6) [RHS<=6]` | #3730 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3736 `SPAN <- (CLEAR-G<=6, LOCATION<=0, PURPOSE<=5, T-OR-D<=6, TYPE<=6) [RHS<=6]` | #3768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3741 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=6) [RHS<=6]` | #3829 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3742 `SPAN <- (ID<=1, LENGTH<=60, RIVER<=6, T-OR-D<=6) [RHS<=6]` | #3784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3786 `SPAN <- (ID<=1, LOCATION<=3, PURPOSE<=3, REL-L<=0, RIVER<=6, TYPE<=6) [RHS<=6]` | #3748, #3787 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3760 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=6, PURPOSE<=3, REL-L<=6, RIVER<=6) [RHS<=6]` | #3761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3766 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=3, PURPOSE<=6, REL-L<=6, RIVER<=6, TYPE<=4) [RHS<=6]` | #3767, #3792 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #3795 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #3812, #3832 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3810 `SPAN <- (ERECTED<=5, LANES<=0.6, LOCATION<=3, REL-L<=1, RIVER<=6) [RHS<=6]` | #3837 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3833 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=3, REL-L<=1) [RHS<=6]` | #3813, #3838, #3850 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #3822 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=3, PURPOSE<=3, REL-L<=6) [RHS<=6]` | #3823 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3842 `SPAN <- (ID<=1, LENGTH<=60, LOCATION<=4) [RHS<=6]` | #3828 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #3981 `SPAN <- (ERECTED<=5, LANES<=0.6, LOCATION<=1, T-OR-D<=6, TYPE<=6) [RHS<=0]` | #3859, #3864, #3921, #3937, #4076 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #3880 `SPAN <- (ERECTED<=0, LENGTH<=60, RIVER<=6) [RHS<=0]` | #3881, #3976, #4036, #4050, #4061 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=SPAN, soglia 0 | #3912 `SPAN <- (ERECTED<=0, ID<=1, LANES<=0.6, RIVER<=6) [RHS<=0]` | #3884, #3903, #3904, #3944, #3997, #4080 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #3969 `SPAN <- (ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, TYPE<=5) [RHS<=0]` | #3888, #3954, #3970, #3987, #3998, #4043, #4055, #4060 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #3930 `SPAN <- (ERECTED<=2, LENGTH<=30, T-OR-D<=6) [RHS<=0]` | #3913, #4066 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #3918 `SPAN <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #3955, #4029 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #3922 `SPAN <- (CLEAR-G<=6, ERECTED<=6, LANES<=0.6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #3992, #4045, #4046 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #4091 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4104 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #4092, #4120, #4127, #4136, #4141, #4164, #4183, #4218, #4233, #4238 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #4096 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=6, SPAN<=6) [RHS<=2]` | #4225 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4097 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6) [RHS<=2]` | #4109, #4126, #4129, #4144, #4175, #4180, #4206, #4207 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4100 `REL-L <- (CLEAR-G<=6, LANES<=0.6, RIVER<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4165 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=20, TYPE<=6) [RHS<=2]` | #4102 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4223 `REL-L <- (ERECTED<=6, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #4105, #4149, #4169, #4212, #4237 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4107 `REL-L <- (ERECTED<=6, LENGTH<=60, RIVER<=6) [RHS<=2]` | #4114, #4117, #4140, #4168, #4192, #4216, #4242 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4121 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=6) [RHS<=2]` | #4111, #4194 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4150 `REL-L <- (LENGTH<=10, MATERIAL<=2, SPAN<=5) [RHS<=2]` | #4115, #4131 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4116 `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4119 `REL-L <- (ERECTED<=6, LENGTH<=60, TYPE<=4) [RHS<=2]` | #4160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4124 `REL-L <- (ERECTED<=6, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4125 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4179 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4132 `REL-L <- (LENGTH<=20, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=2]` | #4213 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4133 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #4137, #4154, #4173 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #4157 `REL-L <- (LENGTH<=60, MATERIAL<=4, RIVER<=6, T-OR-D<=6) [RHS<=2]` | #4135 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4146 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #4148, #4162 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4151 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #4236 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4155 `REL-L <- (LENGTH<=60, MATERIAL<=4, RIVER<=6, TYPE<=5) [RHS<=2]` | #4190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4230 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #4163 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4208 `REL-L <- (ID<=1, LENGTH<=60, TYPE<=4) [RHS<=2]` | #4176 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4177 `REL-L <- (CLEAR-G<=6, LENGTH<=60, RIVER<=6, T-OR-D<=6) [RHS<=2]` | #4197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4232 `REL-L <- (LENGTH<=30, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #4181, #4182, #4185, #4231 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #4188 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=6) [RHS<=2]` | #4227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4189 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=6) [RHS<=2]` | #4228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4200 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=6, T-OR-D<=6) [RHS<=2]` | #4214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4249 `REL-L <- (LENGTH<=20, LOCATION<=6, TYPE<=4) [RHS<=1]` | #4244, #4269, #4291, #4299, #4348, #4394, #4405, #4416, #4460, #4467 | condizione ridondante × 10 |
| RHS=REL-L, soglia 1 | #4287 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #4247, #4263, #4282, #4283, #4289, #4406, #4438, #4466 | condizione ridondante × 8 |
| RHS=REL-L, soglia 1 | #4395 `REL-L <- (LENGTH<=20, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=1]` | #4274, #4303, #4318, #4473 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4422 `REL-L <- (ERECTED<=6, LENGTH<=30, RIVER<=6, TYPE<=5) [RHS<=1]` | #4306, #4338, #4419, #4424 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4322 `REL-L <- (LENGTH<=10, RIVER<=1, TYPE<=4) [RHS<=1]` | #4359, #4387 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #4398 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=1]` | #4450 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4435 `REL-L <- (ERECTED<=5, LOCATION<=1, TYPE<=5) [RHS<=1]` | #4410, #4436 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4527 `REL-L <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #4478, #4496, #4497, #4529, #4541, #4545, #4547, #4548, #4552, #4554, #4557, #4564, #4567, #4568, #4578, #4585, #4599, #4600, #4614, #4619, #4622, #4641, #4656, #4665, #4666, #4684, #4687, #4688, #4689, #4691, #4693, #4703, #4714, #4722, #4726, #4729, #4731, #4734, #4735, #4736, #4740, #4741, #4744, #4748, #4752, #4772, #4780, #4781, #4783, #4787, #4788, #4794, #4800, #4809, #4812, #4818 | condizione ridondante × 50; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=REL-L, soglia 0 | #4502 `REL-L <- (ERECTED<=6, LOCATION<=0, MATERIAL<=4) [RHS<=0]` | #4576, #4759 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #4526 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=1, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #4710, #4727, #4745, #4770 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #4581 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=2, MATERIAL<=4) [RHS<=0]` | #4549, #4694, #4777 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4838 `TYPE <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=2) [RHS<=6]` | #4825, #4829, #4842, #4845, #4849, #4850, #4866, #4868, #4875, #4879, #4883, #4890, #4904, #4909, #4915, #4919, #4921, #4923, #4924, #4936, #4963, #4969, #4971, #4974, #4985, #4992, #4993 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4831 `TYPE <- (ERECTED<=0, LANES<=0.6, RIVER<=6, T-OR-D<=6) [RHS<=6]` | #4828, #4943 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4932 `TYPE <- (ERECTED<=0, LANES<=0.6, REL-L<=0) [RHS<=6]` | #4855, #4891 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #4958 `TYPE <- (ERECTED<=0, ID<=1, LANES<=0.6) [RHS<=6]` | #4859 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4899 `TYPE <- (ERECTED<=0, LANES<=0.6, PURPOSE<=6, T-OR-D<=6) [RHS<=6]` | #4912 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #5023 `TYPE <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, MATERIAL<=4, REL-L<=1) [RHS<=5]` | #5001, #5004, #5007, #5010, #5020, #5024, #5027, #5028, #5031, #5034, #5042, #5045, #5051 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 5 | #5015 `TYPE <- (ERECTED<=0, PURPOSE<=6, REL-L<=1, RIVER<=1) [RHS<=5]` | #5029, #5050 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #5189 `TYPE <- (LANES<=0.6, LENGTH<=60, LOCATION<=3, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #5061, #5075, #5092, #5101, #5135, #5160, #5168, #5179, #5212, #5216, #5237, #5267, #5268, #5318, #5335, #5347, #5367 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #5218 `TYPE <- (ERECTED<=0, PURPOSE<=6, RIVER<=1, SPAN<=5, T-OR-D<=6) [RHS<=0]` | #5064 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 3229 | `MATERIAL <- (T-OR-D<=6) [RHS<=5]` | 243 |
| 3230 | `MATERIAL <- (TYPE<=6) [RHS<=5]` | 236 |

Copertura: Cov(A→B) = 59.74%, Cov(B→A) = 83.64%; il minimo è 59.74%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5381 a 4117 regole riduce il termine quadratico di circa **1.7 volte** ((5381/4117)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 3816 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_42_4/soglia_6/rfd_potate_bridges_42_4_soglia_6.csv`
