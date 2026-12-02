# Potatura semantica delle RFD — bridges_70_4, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_bridges.csv`
- Dataset: `bridges_70_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5381 |
| RFD dopo il pruning | 4059 |
| RFD rimosse | 1322 |
| Riduzione | 24.6% |
| Gruppi (RHS, soglia RHS) | 38 |
| Cluster totali | 4059 |
| Cluster con più di una RFD | 252 |
| Cluster da una sola RFD | 3807 |
| RFD con donor set vuoto (non fuse) | 3677 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.76x |

## Lettura del risultato

La riduzione è 24.6% (1322 regole su 5381). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 252 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=CLEAR-G, soglia RHS=0. Cluster di 4 regole; rappresentante scelta: #2540 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=6) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 2540 | `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=6) [RHS<=0]` | 5 | 6 | 0.3333 | 0.0000 | **rappresentante** |
| 2541 | `CLEAR-G <- (LENGTH<=40, MATERIAL<=4, PURPOSE<=6, RIVER<=6, T-OR-D<=6) [RHS<=0]` | 5 | 5 | 0.3333 | 0.1667 | a parità di distanza, si tiene la prima nell'ordine del file |
| 2807 | `CLEAR-G <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4, PURPOSE<=6, RIVER<=6, T-OR-D<=6) [RHS<=0]` | 6 | 6 | 0.3333 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #2807 ha 6 attributi LHS contro 5 di #2540, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=CLEAR-G, soglia RHS=0. Cluster di 27 regole; rappresentante scelta: #2469 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 2469 | `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | 4 | 5 | 0.0000 | 0.0000 | **rappresentante** |
| 2485 | `CLEAR-G <- (LENGTH<=60, LOCATION<=6, PURPOSE<=6, REL-L<=0) [RHS<=0]` | 4 | 8 | 0.8667 | 0.0000 | sbilanciata (somma distanze 0.8667 contro 0.0000) |
| 2503 | `CLEAR-G <- (LENGTH<=60, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | 4 | 6 | 1.0667 | 0.0000 | sbilanciata (somma distanze 1.0667 contro 0.0000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #2469 ha la somma di distanze minima (0.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #2503 (1.0667). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=PURPOSE, soglia 6 | #1380 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #1391, #1392, #1394, #1395, #1396, #1409, #1410 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 6 | #1393 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, T-OR-D<=6, TYPE<=6) [RHS<=6]` | #1381, #1382, #1384, #1386, #1387, #1388, #1389, #1390, #1397, #1398, #1399, #1403, #1404, #1405, #1406, #1407, #1408, #1411, #1412 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 4 | #1413 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #1415, #1416, #1417, #1421, #1424, #1427, #1428, #1432, #1433, #1434, #1437 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #1414 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #1418, #1419, #1420, #1425, #1429, #1431, #1436, #1438, #1441 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #1474 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #1442, #1443, #1446, #1449, #1450, #1451, #1458, #1459, #1476, #1477, #1486, #1491, #1493, #1494, #1495, #1499, #1503, #1504, #1509, #1510, #1511, #1512, #1513, #1514, #1516, #1526, #1533, #1534, #1539, #1545, #1547, #1548, #1564, #1565, #1566, #1567, #1572, #1578, #1579, #1592, #1593, #1610, #1612, #1627, #1633, #1634, #1636, #1645, #1656, #1657, #1662, #1668, #1673, #1688, #1689, #1696, #1697, #1703, #1704, #1707, #1708, #1710, #1711, #1712, #1713, #1720, #1731, #1734, #1735, #1736, #1737, #1740, #1758, #1759, #1769, #1770, #1774, #1775, #1796, #1812, #1819, #1820, #1829, #1840 | condizione ridondante × 83; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1460 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=6, TYPE<=5) [RHS<=0]` | #1445, #1452, #1472, #1475, #1479, #1487, #1497, #1551, #1576, #1601, #1635, #1638, #1655, #1665, #1671, #1672, #1676, #1681, #1709, #1716, #1717, #1718, #1719, #1730, #1733, #1739, #1741, #1757, #1761, #1793, #1795, #1817, #1823, #1830, #1839 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 0 | #1538 `PURPOSE <- (ERECTED<=5, LOCATION<=5, MATERIAL<=4, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #1447, #1594, #1609, #1611, #1613, #1614, #1626 | condizione ridondante × 7 |
| RHS=PURPOSE, soglia 0 | #1448 `PURPOSE <- (ID<=1, LANES<=0.6, LENGTH<=60, LOCATION<=4) [RHS<=0]` | #1559, #1596, #1597, #1792, #1821 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 0 | #1682 `PURPOSE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=0, RIVER<=6) [RHS<=0]` | #1453, #1470, #1640, #1690, #1810 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 0 | #1678 `PURPOSE <- (ID<=1, LANES<=0.6, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #1454, #1519, #1520, #1523, #1556, #1600, #1639, #1651, #1653, #1660, #1666, #1667, #1764, #1803, #1804, #1805, #1831 | condizione ridondante × 17 |
| RHS=PURPOSE, soglia 0 | #1456 `PURPOSE <- (ERECTED<=0, LANES<=0.6, REL-L<=0, T-OR-D<=6) [RHS<=0]` | #1471, #1473, #1478, #1485, #1492, #1549, #1575, #1580, #1604, #1637, #1644, #1746, #1760, #1776, #1783, #1794, #1818, #1828, #1833, #1841 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 0 | #1461 `PURPOSE <- (LANES<=0.6, LOCATION<=0, REL-L<=0) [RHS<=0]` | #1664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1463 `PURPOSE <- (ERECTED<=3, LENGTH<=20, RIVER<=6) [RHS<=0]` | #1623, #1625, #1698, #1790 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1468 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=5, REL-L<=0, SPAN<=3) [RHS<=0]` | #1469, #1529, #1530, #1552, #1553, #1683, #1691, #1763 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #1543 `PURPOSE <- (LANES<=0.6, LENGTH<=0, LOCATION<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #1544, #1669, #1799 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1659 `PURPOSE <- (ID<=1, LANES<=0.6, LOCATION<=2, MATERIAL<=2, SPAN<=6, T-OR-D<=6) [RHS<=0]` | #1797 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1679 `PURPOSE <- (ID<=1, LANES<=0.6, LOCATION<=1, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #1661, #1832 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #1751 `PURPOSE <- (LANES<=0.6, LENGTH<=20, LOCATION<=4, REL-L<=1) [RHS<=0]` | #1700, #1814, #1815 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1837 `PURPOSE <- (LANES<=0.6, LENGTH<=60, LOCATION<=3, TYPE<=6) [RHS<=0]` | #1743 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 30 | #1853 `LENGTH <- (CLEAR-G<=6, ERECTED<=0, LOCATION<=4, PURPOSE<=6, SPAN<=5) [RHS<=30]` | #1854 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 20 | #1860 `LENGTH <- (CLEAR-G<=6, ERECTED<=0, LOCATION<=2, PURPOSE<=6, TYPE<=6) [RHS<=20]` | #1855, #1856, #1858, #1861, #1863, #1865, #1867, #1869, #1873, #1874, #1876, #1878, #1879, #1880, #1881, #1883, #1885, #1887, #1888, #1890, #1891, #1893, #1896, #1897, #1899, #1901, #1902, #1903, #1904, #1905, #1907, #1911, #1914, #1915, #1916, #1917, #1918, #1919, #1920, #1922, #1923, #1925, #1926, #1928, #1929, #1933, #1935, #1936 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=LENGTH, soglia 20 | #1882 `LENGTH <- (CLEAR-G<=6, ERECTED<=2, LOCATION<=1, REL-L<=0, TYPE<=4) [RHS<=20]` | #1857, #1859, #1862, #1864, #1866, #1868, #1871, #1884, #1886, #1898, #1900, #1908, #1913, #1924, #1927, #1930, #1931, #1934, #1937 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LENGTH, soglia 20 | #1877 `LENGTH <- (CLEAR-G<=6, ERECTED<=1, LANES<=0.6, LOCATION<=1, REL-L<=0) [RHS<=20]` | #1889, #1892, #1932 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LENGTH, soglia 0 | #1979 `LENGTH <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LOCATION<=4, PURPOSE<=6) [RHS<=0]` | #1939, #1943, #1963, #1965, #1966, #1967, #1982, #1984, #1988, #1989, #1990, #1995, #1996, #1998, #2002, #2004, #2011, #2013, #2016, #2019 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2333 `LANES <- (CLEAR-G<=6, ERECTED<=0, LOCATION<=4, TYPE<=5) [RHS<=0]` | #2029, #2030, #2050, #2062, #2129, #2132, #2168, #2255, #2256, #2275, #2276, #2313, #2343, #2356, #2357, #2373, #2389, #2390 | condizione ridondante × 18 |
| RHS=LANES, soglia 0 | #2388 `LANES <- (ERECTED<=3, LENGTH<=10) [RHS<=0]` | #2052, #2150, #2175, #2207, #2311 | condizione ridondante × 5 |
| RHS=LANES, soglia 0 | #2075 `LANES <- (CLEAR-G<=6, ERECTED<=1, LOCATION<=6, REL-L<=0, TYPE<=4) [RHS<=0]` | #2083, #2269 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #2134 `LANES <- (CLEAR-G<=6, ID<=1, LOCATION<=0, PURPOSE<=6, REL-L<=6, T-OR-D<=6) [RHS<=0]` | #2086, #2118, #2327 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2145 `LANES <- (ID<=1, LENGTH<=40, LOCATION<=4, MATERIAL<=2) [RHS<=0]` | #2112, #2194, #2205, #2226, #2237 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #2272 `LANES <- (CLEAR-G<=6, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #2369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2383 `LANES <- (LENGTH<=40, LOCATION<=0, PURPOSE<=6) [RHS<=0]` | #2332 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2391 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=6, SPAN<=5) [RHS<=0]` | #2400, #2421, #2433, #2445, #2486, #2524, #2623, #2673 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #2394 `CLEAR-G <- (LENGTH<=40, LOCATION<=6, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2414, #2455, #2505, #2547, #2561, #2611, #2743, #2750 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2407 `CLEAR-G <- (LENGTH<=20, LOCATION<=0, TYPE<=6) [RHS<=0]` | #2395, #2451, #2471, #2473, #2474, #2544, #2569, #2570, #2632, #2665, #2731, #2796 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2401 `CLEAR-G <- (ID<=1, LENGTH<=40, RIVER<=6, SPAN<=5) [RHS<=0]` | #2517, #2558, #2728, #2758, #2759, #2809 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2631 `CLEAR-G <- (LENGTH<=10, LOCATION<=6, MATERIAL<=2) [RHS<=0]` | #2413, #2452, #2504, #2546, #2568, #2693, #2694, #2696, #2697, #2724, #2725, #2757 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2415 `CLEAR-G <- (ERECTED<=5, LENGTH<=60, RIVER<=1) [RHS<=0]` | #2416, #2417, #2428, #2468, #2530, #2566, #2573, #2574, #2698, #2699, #2700, #2701, #2741, #2781 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #2613 `CLEAR-G <- (LENGTH<=50, LOCATION<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #2418, #2419, #2439, #2481, #2588, #2589, #2706, #2707 | condizione ridondante × 8 |
| RHS=CLEAR-G, soglia 0 | #2491 `CLEAR-G <- (LENGTH<=40, LOCATION<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #2420, #2425, #2456, #2537, #2605 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2422 `CLEAR-G <- (LANES<=0.6, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #2460, #2691 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2601 `CLEAR-G <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #2426, #2446, #2453, #2497, #2516, #2519, #2520, #2555, #2608, #2625, #2626, #2627, #2678, #2713, #2726, #2730, #2733, #2769, #2770, #2771, #2835, #2836, #2837 | condizione ridondante × 23 |
| RHS=CLEAR-G, soglia 0 | #2469 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | #2427, #2432, #2454, #2482, #2485, #2503, #2506, #2543, #2564, #2576, #2577, #2590, #2591, #2595, #2614, #2663, #2682, #2704, #2708, #2716, #2744, #2751, #2762, #2764, #2791, #2813 | condizione ridondante × 20; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #2430 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=0]` | #2461, #2774, #2790 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2444 `CLEAR-G <- (LANES<=0.6, LENGTH<=50, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=0]` | #2437, #2457, #2498, #2499, #2500, #2514, #2521, #2526, #2550, #2551, #2553, #2554, #2586, #2618, #2648, #2711, #2712, #2729, #2732, #2734, #2752, #2760, #2800 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=CLEAR-G, soglia 0 | #2438 `CLEAR-G <- (ID<=1, LENGTH<=60, SPAN<=5, TYPE<=3) [RHS<=0]` | #2465, #2510, #2538, #2624, #2677, #2822, #2823 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #2450 `CLEAR-G <- (LENGTH<=0, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #2571 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2459 `CLEAR-G <- (LANES<=0.6, LENGTH<=60, MATERIAL<=4, T-OR-D<=6, TYPE<=5) [RHS<=0]` | #2527, #2688, #2689, #2690 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #2509 `CLEAR-G <- (ID<=1, LENGTH<=40, MATERIAL<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #2462, #2548, #2641 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2563 `CLEAR-G <- (LENGTH<=60, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #2463, #2539, #2639, #2683, #2684, #2753, #2773, #2778, #2780, #2819 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2782 `CLEAR-G <- (ERECTED<=6, LENGTH<=10, REL-L<=1) [RHS<=0]` | #2464, #2512, #2592 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #2799 `CLEAR-G <- (ID<=1, LENGTH<=60, REL-L<=0, TYPE<=3) [RHS<=0]` | #2476, #2477, #2523, #2602 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #2529 `CLEAR-G <- (ID<=1, LENGTH<=40, LOCATION<=6, MATERIAL<=4) [RHS<=0]` | #2483, #2580, #2833 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2490 `CLEAR-G <- (LENGTH<=10, LOCATION<=5, SPAN<=3, TYPE<=6) [RHS<=0]` | #2488, #2492, #2557, #2562, #2584, #2587, #2598, #2599, #2606, #2634, #2636, #2637, #2645, #2668, #2692, #2715, #2717, #2718, #2721, #2736, #2776, #2779, #2814 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #2821 `CLEAR-G <- (LENGTH<=60, REL-L<=1, SPAN<=3, TYPE<=3) [RHS<=0]` | #2494, #2508, #2545, #2686, #2786, #2788 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #2495 `CLEAR-G <- (LENGTH<=40, MATERIAL<=4, SPAN<=5, T-OR-D<=6, TYPE<=6) [RHS<=0]` | #2787 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2528 `CLEAR-G <- (ID<=1, LENGTH<=60, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #2607, #2640 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2705 `CLEAR-G <- (ERECTED<=6, LANES<=0.6, LOCATION<=1, T-OR-D<=6) [RHS<=0]` | #2532, #2556, #2604, #2740 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2535 `CLEAR-G <- (LANES<=0.6, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #2709 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2540 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=6) [RHS<=0]` | #2541, #2666, #2807 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2559 `CLEAR-G <- (ID<=1, LENGTH<=60, LOCATION<=4, MATERIAL<=4, RIVER<=6) [RHS<=0]` | #2710 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2565 `CLEAR-G <- (LENGTH<=40, PURPOSE<=6, REL-L<=0, RIVER<=6, T-OR-D<=6) [RHS<=0]` | #2675, #2812 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2746 `CLEAR-G <- (LANES<=0.6, LENGTH<=60, LOCATION<=6, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2567, #2597, #2619, #2667, #2669, #2670, #2723, #2754, #2767, #2842 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2581 `CLEAR-G <- (ID<=1, LENGTH<=60, LOCATION<=6, REL-L<=0) [RHS<=0]` | #2695, #2830 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2742 `CLEAR-G <- (LENGTH<=60, LOCATION<=3, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #2610 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2621 `CLEAR-G <- (ERECTED<=6, LENGTH<=30, TYPE<=6) [RHS<=0]` | #2661 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2841 `CLEAR-G <- (ERECTED<=6, LENGTH<=0) [RHS<=0]` | #2622, #2662, #2801, #2802, #2803 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #2630 `CLEAR-G <- (LENGTH<=60, LOCATION<=1, MATERIAL<=4) [RHS<=0]` | #2676, #2794, #2795 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #2658 `CLEAR-G <- (ID<=1, LENGTH<=40, LOCATION<=4, TYPE<=5) [RHS<=0]` | #2784 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2792 `CLEAR-G <- (LENGTH<=60, LOCATION<=4, MATERIAL<=2, REL-L<=1, RIVER<=6) [RHS<=0]` | #2681 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2687 `CLEAR-G <- (LENGTH<=60, REL-L<=0, SPAN<=5, T-OR-D<=6, TYPE<=3) [RHS<=0]` | #2777, #2793 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2810 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, RIVER<=6, SPAN<=5, T-OR-D<=6, TYPE<=5) [RHS<=0]` | #2825 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2908 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=6, SPAN<=6) [RHS<=0]` | #2843, #2849, #2850, #2864, #2866, #2867, #2868, #2880, #2882, #2887, #2888, #2893, #2895, #2921, #2948, #2949, #2950, #2951, #2952, #2993, #3000, #3001, #3002, #3003, #3012, #3023, #3024, #3025, #3067, #3089, #3103, #3104, #3107, #3180, #3181, #3182, #3187, #3188, #3189, #3210 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=T-OR-D, soglia 0 | #2845 `T-OR-D <- (LENGTH<=40, LOCATION<=6, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #2844, #2874, #2897, #2970, #2999, #3147 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #2846 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=6, SPAN<=5) [RHS<=0]` | #2974, #3115, #3149, #3173, #3206, #3218 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2847 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=6) [RHS<=0]` | #2938, #2946, #3095, #3211, #3216, #3217 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2853 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=6) [RHS<=0]` | #2884, #3208 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2854 `T-OR-D <- (LENGTH<=40, LOCATION<=6, TYPE<=4) [RHS<=0]` | #2878, #2940, #2998, #3021, #3026, #3027, #3040, #3114, #3222 | condizione ridondante × 9 |
| RHS=T-OR-D, soglia 0 | #2855 `T-OR-D <- (LENGTH<=0, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2856, #2885, #2945, #2985, #3120, #3184, #3194 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2860 `T-OR-D <- (ID<=1, LANES<=0.6, LENGTH<=60, LOCATION<=6) [RHS<=0]` | #2943 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2863 `T-OR-D <- (ERECTED<=6, LENGTH<=20, RIVER<=6) [RHS<=0]` | #2914, #2915, #2956, #2957, #2979, #2983, #3004, #3005, #3007, #3008, #3032, #3076, #3077, #3078, #3109, #3172, #3178 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2870 `T-OR-D <- (ID<=1, LANES<=0.6, PURPOSE<=6, REL-L<=1, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=0]` | #3105 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2904 `T-OR-D <- (LENGTH<=10, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #2872, #2886, #2955, #2980, #3020, #3148, #3221 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2877 `T-OR-D <- (ERECTED<=6, ID<=1, LANES<=0.6, LENGTH<=60) [RHS<=0]` | #2889, #2990, #3190 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2879 `T-OR-D <- (ID<=2, LENGTH<=30, SPAN<=5, TYPE<=4) [RHS<=0]` | #3204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3205 `T-OR-D <- (ID<=1, LANES<=0.6, LENGTH<=50, SPAN<=5) [RHS<=0]` | #2883 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2891 `T-OR-D <- (CLEAR-G<=6, LENGTH<=40, LOCATION<=5, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #3129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3030 `T-OR-D <- (CLEAR-G<=6, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | #2899, #2906 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3046 `T-OR-D <- (ERECTED<=1, LENGTH<=60, TYPE<=6) [RHS<=0]` | #2900, #2901, #3037, #3126, #3127, #3128, #3219 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #2954 `T-OR-D <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=6, TYPE<=4) [RHS<=0]` | #2905 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2969 `T-OR-D <- (LENGTH<=0, TYPE<=4) [RHS<=0]` | #2907, #2981 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3062 `T-OR-D <- (LANES<=0.6, LENGTH<=60, LOCATION<=2, SPAN<=5) [RHS<=0]` | #2913, #3063 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2916 `T-OR-D <- (ERECTED<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=0]` | #2917, #2971, #3086 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2918 `T-OR-D <- (LENGTH<=40, MATERIAL<=4, RIVER<=1, TYPE<=5) [RHS<=0]` | #2941, #2963, #2994, #3113 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3177 `T-OR-D <- (CLEAR-G<=6, ERECTED<=0, LOCATION<=6, TYPE<=4) [RHS<=0]` | #2919, #2932, #2988, #3059, #3131 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #3165 `T-OR-D <- (ERECTED<=6, LENGTH<=50, REL-L<=1) [RHS<=0]` | #2922, #3056, #3166, #3167 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2925 `T-OR-D <- (CLEAR-G<=6, ID<=1, LANES<=0.6, LENGTH<=40) [RHS<=0]` | #2992, #3156 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2939 `T-OR-D <- (LENGTH<=40, LOCATION<=0) [RHS<=0]` | #3053, #3183 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2947 `T-OR-D <- (ERECTED<=0, ID<=1, SPAN<=6, TYPE<=4) [RHS<=0]` | #3036 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2953 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=4, REL-L<=1, RIVER<=6, SPAN<=5) [RHS<=0]` | #3195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2959 `T-OR-D <- (LANES<=0.6, LOCATION<=0, REL-L<=1, SPAN<=6) [RHS<=0]` | #3060, #3081, #3193 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #3212 `T-OR-D <- (ERECTED<=3, LANES<=0.6, RIVER<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #2972 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2982 `T-OR-D <- (ERECTED<=6, ID<=1, LANES<=0.6, PURPOSE<=6, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=0]` | #3191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2984 `T-OR-D <- (LENGTH<=40, RIVER<=1, TYPE<=4) [RHS<=0]` | #3055, #3072, #3085, #3130, #3162, #3163, #3185, #3220 | condizione ridondante × 8 |
| RHS=T-OR-D, soglia 0 | #2995 `T-OR-D <- (LANES<=0.6, LENGTH<=60, LOCATION<=1) [RHS<=0]` | #3138 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2996 `T-OR-D <- (LANES<=0.6, LENGTH<=10, LOCATION<=4) [RHS<=0]` | #3054, #3075, #3111, #3199, #3200 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #3009 `T-OR-D <- (LENGTH<=10, LOCATION<=4, SPAN<=5) [RHS<=0]` | #3033, #3034 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3014 `T-OR-D <- (LANES<=0.6, LENGTH<=60, SPAN<=5, TYPE<=5) [RHS<=0]` | #3168 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3015 `T-OR-D <- (CLEAR-G<=6, ID<=1, LENGTH<=10) [RHS<=0]` | #3016, #3110 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3022 `T-OR-D <- (LANES<=0.6, LENGTH<=10, PURPOSE<=6, RIVER<=6) [RHS<=0]` | #3117, #3155 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #3084 `T-OR-D <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #3035, #3100, #3108, #3116, #3118, #3119, #3215 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #3038 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=4, PURPOSE<=6, REL-L<=1, RIVER<=6) [RHS<=0]` | #3125, #3136, #3137 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #3042 `T-OR-D <- (ERECTED<=2, LOCATION<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #3087, #3202 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3209 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=4) [RHS<=0]` | #3045, #3164 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3047 `T-OR-D <- (ERECTED<=5, LENGTH<=30, TYPE<=5) [RHS<=0]` | #3083, #3153 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3064 `T-OR-D <- (LENGTH<=40, LOCATION<=2, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #3065 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3071 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=6, PURPOSE<=6) [RHS<=0]` | #3073, #3079, #3090, #3135 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3224 `T-OR-D <- (ERECTED<=6, LENGTH<=10) [RHS<=0]` | #3096 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3139 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #3186 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3197 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=4) [RHS<=0]` | #3154, #3213, #3214 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3244 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=30) [RHS<=3]` | #3271, #3300 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3246 `MATERIAL <- (ID<=1, LENGTH<=60, LOCATION<=6, REL-L<=0) [RHS<=3]` | #3265, #3312 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #3258 `MATERIAL <- (LENGTH<=60, LOCATION<=1, REL-L<=0) [RHS<=3]` | #3247, #3356 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3320 `MATERIAL <- (LANES<=0.6, LOCATION<=0, REL-L<=0, SPAN<=5) [RHS<=3]` | #3249, #3267, #3270, #3275, #3361 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #3252 `MATERIAL <- (CLEAR-G<=6, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #3282, #3348 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3347 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, LOCATION<=6) [RHS<=3]` | #3255, #3287 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3256 `MATERIAL <- (CLEAR-G<=6, LENGTH<=30, LOCATION<=6, SPAN<=5) [RHS<=3]` | #3257 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3259 `MATERIAL <- (LENGTH<=20, LOCATION<=6, REL-L<=0) [RHS<=3]` | #3279 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3260 `MATERIAL <- (LENGTH<=0, RIVER<=6, SPAN<=3, TYPE<=6) [RHS<=3]` | #3261, #3263, #3285, #3302, #3309, #3310, #3327, #3329, #3330, #3339, #3346 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #3264 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #3286, #3345 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3364 `MATERIAL <- (LANES<=0.6, LENGTH<=20, LOCATION<=4, TYPE<=6) [RHS<=3]` | #3269, #3324, #3336 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #3272 `MATERIAL <- (ERECTED<=6, ID<=1, LENGTH<=60, REL-L<=0) [RHS<=3]` | #3314 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3313 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #3277, #3305, #3306, #3344 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #3358 `MATERIAL <- (ID<=1, LENGTH<=60, REL-L<=0, RIVER<=6, T-OR-D<=6) [RHS<=3]` | #3281 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3293 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, REL-L<=0) [RHS<=3]` | #3283, #3284, #3295, #3307, #3316, #3341, #3349 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 3 | #3303 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, RIVER<=6, SPAN<=3) [RHS<=3]` | #3304, #3321, #3338, #3343 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3308 `MATERIAL <- (ID<=1, LENGTH<=40, REL-L<=0, RIVER<=6) [RHS<=3]` | #3350 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3354 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, TYPE<=6) [RHS<=3]` | #3319 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3332 `MATERIAL <- (ERECTED<=4, LENGTH<=60, REL-L<=0) [RHS<=3]` | #3333, #3334, #3355, #3357 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3362 `MATERIAL <- (ERECTED<=5, LENGTH<=30) [RHS<=3]` | #3363 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3369 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #3471, #3522, #3562, #3645 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3370 `MATERIAL <- (ID<=1, LENGTH<=60, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #3399, #3419, #3448, #3482, #3494, #3657 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3377 `MATERIAL <- (CLEAR-G<=6, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #3378, #3665 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3450 `MATERIAL <- (LENGTH<=0, LOCATION<=6, SPAN<=3, TYPE<=5) [RHS<=0]` | #3380, #3392, #3423, #3452, #3457, #3500, #3501, #3506, #3523, #3524, #3532, #3533, #3538, #3548, #3555, #3566, #3579, #3583, #3594, #3597, #3633, #3636, #3638, #3639, #3640, #3641, #3668, #3674 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 0 | #3453 `MATERIAL <- (LENGTH<=40, LOCATION<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #3381, #3408, #3458, #3556, #3598, #3608, #3635, #3654 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 0 | #3382 `MATERIAL <- (ERECTED<=6, LENGTH<=0, RIVER<=6) [RHS<=0]` | #3424, #3435, #3439, #3507, #3557, #3609, #3610, #3679 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3383 `MATERIAL <- (ERECTED<=3, LENGTH<=30, RIVER<=6) [RHS<=0]` | #3486, #3509, #3575, #3617, #3618 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3384 `MATERIAL <- (ERECTED<=1, LENGTH<=60, RIVER<=6) [RHS<=0]` | #3546 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3396 `MATERIAL <- (ERECTED<=6, LENGTH<=60, PURPOSE<=6, RIVER<=6) [RHS<=0]` | #3386, #3415, #3416, #3519, #3586 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3387 `MATERIAL <- (ERECTED<=2, ID<=1, LOCATION<=6, REL-L<=0, SPAN<=3) [RHS<=0]` | #3388, #3644 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #3390 `MATERIAL <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=0]` | #3425, #3541, #3565, #3650 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #3490 `MATERIAL <- (LANES<=0.6, LOCATION<=0, REL-L<=0, TYPE<=3) [RHS<=0]` | #3397, #3442, #3542, #3552, #3559, #3581, #3584, #3585, #3600 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3398 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #3470, #3606 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #3420 `MATERIAL <- (ERECTED<=6, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #3409, #3410 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3411 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=0, REL-L<=1) [RHS<=0]` | #3525 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3412 `MATERIAL <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=5) [RHS<=0]` | #3414 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3664 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #3417, #3444, #3463, #3473, #3480, #3535, #3592, #3601, #3621, #3648 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 0 | #3418 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3560 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3421 `MATERIAL <- (ERECTED<=1, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #3422 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3563 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, RIVER<=6, TYPE<=5) [RHS<=0]` | #3464 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3465 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #3561, #3605, #3680 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3669 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, TYPE<=5) [RHS<=0]` | #3466 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3685 `MATERIAL <- (LANES<=0.6, LENGTH<=20, LOCATION<=4, TYPE<=5) [RHS<=0]` | #3467, #3476, #3503, #3505, #3550, #3593, #3607, #3630 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 0 | #3683 `MATERIAL <- (LANES<=0.6, LENGTH<=40, LOCATION<=4, TYPE<=4) [RHS<=0]` | #3474, #3551, #3604, #3611, #3631 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #3496 `MATERIAL <- (CLEAR-G<=6, ERECTED<=1, LENGTH<=60) [RHS<=0]` | #3499, #3596, #3673 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3512 `MATERIAL <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=0]` | #3651, #3656 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3543 `MATERIAL <- (ERECTED<=6, LENGTH<=0, TYPE<=6) [RHS<=0]` | #3545, #3547, #3568, #3570, #3577, #3619, #3662 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #3582 `MATERIAL <- (LENGTH<=60, PURPOSE<=6, REL-L<=6, SPAN<=3, TYPE<=3) [RHS<=0]` | #3580 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3591 `MATERIAL <- (LANES<=0.6, LOCATION<=1, PURPOSE<=6, REL-L<=0, TYPE<=3) [RHS<=0]` | #3666 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3739 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #3687, #3690, #3691, #3707, #3708, #3740 | condizione ridondante × 6 |
| RHS=SPAN, soglia 6 | #3804 `SPAN <- (ID<=1, LENGTH<=60, TYPE<=5) [RHS<=6]` | #3688, #3711, #3723, #3748, #3751, #3756, #3758, #3763, #3766, #3767, #3786, #3787, #3792, #3815, #3825, #3827, #3831 | condizione ridondante × 17 |
| RHS=SPAN, soglia 6 | #3689 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=3, MATERIAL<=2, PURPOSE<=6, REL-L<=6, RIVER<=6) [RHS<=6]` | #3790 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3693 `SPAN <- (ID<=1, LENGTH<=50, PURPOSE<=6) [RHS<=6]` | #3794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3724 `SPAN <- (ERECTED<=0, RIVER<=6) [RHS<=6]` | #3694, #3783, #3802, #3821, #3824 | condizione ridondante × 5 |
| RHS=SPAN, soglia 6 | #3695 `SPAN <- (ERECTED<=5, LANES<=0.6, LOCATION<=1) [RHS<=6]` | #3839 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3698 `SPAN <- (ID<=1, LENGTH<=60, PURPOSE<=6, TYPE<=6) [RHS<=6]` | #3803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3844 `SPAN <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6) [RHS<=6]` | #3700, #3730 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3703 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=3, MATERIAL<=2, REL-L<=6) [RHS<=6]` | #3822, #3823 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #3704 `SPAN <- (CLEAR-G<=6, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #3715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3721 `SPAN <- (ERECTED<=2, ID<=1, LANES<=0.6, PURPOSE<=6, REL-L<=6, RIVER<=6) [RHS<=6]` | #3705 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3771 `SPAN <- (LENGTH<=20, LOCATION<=2) [RHS<=6]` | #3706, #3816, #3841 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #3710 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=3, PURPOSE<=6, T-OR-D<=6) [RHS<=6]` | #3716, #3717, #3726, #3727, #3764 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3842 `SPAN <- (ID<=1, LENGTH<=60, LOCATION<=4) [RHS<=6]` | #3728, #3742, #3784, #3828 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #3845 `SPAN <- (LENGTH<=60, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #3729, #3757, #3791 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #3735 `SPAN <- (CLEAR-G<=6, LOCATION<=0, PURPOSE<=6, T-OR-D<=6, TYPE<=4) [RHS<=6]` | #3736, #3768, #3769 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #3753 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=2, T-OR-D<=6) [RHS<=6]` | #3745, #3773, #3774, #3780 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #3760 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=6, PURPOSE<=3, REL-L<=6, RIVER<=6) [RHS<=6]` | #3761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3829 `SPAN <- (LENGTH<=40, REL-L<=0, TYPE<=5) [RHS<=6]` | #3765 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3795 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #3788 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3793 `SPAN <- (CLEAR-G<=6, LOCATION<=0, MATERIAL<=2, PURPOSE<=6, T-OR-D<=6) [RHS<=6]` | #3805, #3826, #3836 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3833 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=3, REL-L<=1) [RHS<=6]` | #3813 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3850 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=3, REL-L<=6, TYPE<=5) [RHS<=6]` | #3838 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #4070 `SPAN <- (ID<=1, LENGTH<=60, LOCATION<=0) [RHS<=0]` | #3854, #3855, #3856, #3865, #3870, #3871, #3883, #3885, #3888, #3891, #3901, #3910, #3911, #3915, #3917, #3918, #3928, #3929, #3941, #3942, #3947, #3948, #3952, #3953, #3954, #3955, #3956, #3964, #3969, #3970, #3973, #3975, #3985, #3987, #3998, #3999, #4004, #4007, #4008, #4012, #4013, #4014, #4016, #4017, #4020, #4021, #4029, #4032, #4039, #4043, #4048, #4052, #4053, #4055, #4059, #4060, #4071, #4073, #4074, #4075, #4078 | condizione ridondante × 60; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #3882 `SPAN <- (ERECTED<=6, LENGTH<=0, RIVER<=6) [RHS<=0]` | #3900, #4024, #4062 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #3912 `SPAN <- (ERECTED<=0, ID<=1, LANES<=0.6, RIVER<=6) [RHS<=0]` | #3884, #3903, #3904, #3944, #3950, #3997, #4080 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #3922 `SPAN <- (CLEAR-G<=6, ERECTED<=6, LANES<=0.6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #3992, #4045, #4046 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #4083 `SPAN <- (ERECTED<=1, LENGTH<=30) [RHS<=0]` | #3930, #3976, #4066 | condizione ridondante × 3 |
| RHS=SPAN, soglia 0 | #4026 `SPAN <- (ERECTED<=0, LOCATION<=1) [RHS<=0]` | #3943, #4005, #4028, #4038 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #4088 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #4130 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4208 `REL-L <- (ID<=1, LENGTH<=60, TYPE<=4) [RHS<=2]` | #4089, #4099, #4205 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #4090 `REL-L <- (CLEAR-G<=6, LENGTH<=10, RIVER<=6) [RHS<=2]` | #4157 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4147 `REL-L <- (ERECTED<=6, RIVER<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4093, #4094 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4230 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #4097, #4111, #4121, #4129 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #4106 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4177, #4197 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4184 `REL-L <- (ERECTED<=2, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=2]` | #4108, #4136, #4137 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #4241 `REL-L <- (ERECTED<=2, LENGTH<=60) [RHS<=2]` | #4118, #4158, #4217, #4238 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #4122 `REL-L <- (CLEAR-G<=6, LENGTH<=10, SPAN<=5, TYPE<=6) [RHS<=2]` | #4123, #4165, #4195 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4125 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4179, #4206 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4128 `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=60, PURPOSE<=6) [RHS<=2]` | #4139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4133 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #4163, #4190 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4180 `REL-L <- (ID<=2, LENGTH<=30, PURPOSE<=6, RIVER<=6) [RHS<=2]` | #4207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4193 `REL-L <- (LENGTH<=60, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #4194 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4248 `REL-L <- (CLEAR-G<=6, ERECTED<=6, ID<=1, LANES<=0.6, RIVER<=6, T-OR-D<=6, TYPE<=4) [RHS<=1]` | #4276, #4280 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4262 `REL-L <- (LENGTH<=0, MATERIAL<=4, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #4261, #4310 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4370 `REL-L <- (ERECTED<=0, LENGTH<=60, TYPE<=6) [RHS<=1]` | #4293, #4373, #4390 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4380 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, SPAN<=5) [RHS<=1]` | #4320, #4427 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #4644 `REL-L <- (CLEAR-G<=6, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #4770, #4771 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #4821 `TYPE <- (ID<=1, LENGTH<=60, LOCATION<=4, REL-L<=0) [RHS<=6]` | #4856, #4905 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #4822 `TYPE <- (ID<=1, LENGTH<=20, LOCATION<=6, REL-L<=0) [RHS<=6]` | #4857, #4869, #4914, #4959 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #4843 `TYPE <- (LENGTH<=60, LOCATION<=1, REL-L<=0) [RHS<=6]` | #4823, #4833, #4981, #4989 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4850 `TYPE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, LOCATION<=4, T-OR-D<=6) [RHS<=6]` | #4825, #4845, #4868, #4879, #4923, #4924, #4936, #4971, #4992 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #4890 `TYPE <- (LENGTH<=60, LOCATION<=4, MATERIAL<=4, PURPOSE<=6, T-OR-D<=6) [RHS<=6]` | #4829, #4969, #4974 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=TYPE, soglia 6 | #4830 `TYPE <- (ID<=1, LENGTH<=20, RIVER<=6, SPAN<=5) [RHS<=6]` | #4862, #4900, #4911, #4973, #4997 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #4887 `TYPE <- (ID<=1, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #4840, #4863, #4901, #4902, #4908, #4957, #4998 | condizione ridondante × 7 |
| RHS=TYPE, soglia 6 | #4841 `TYPE <- (ERECTED<=6, LENGTH<=20, RIVER<=6) [RHS<=6]` | #4894, #4942, #4946, #4948, #4950, #4972, #4988 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #4844 `TYPE <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=6]` | #4883 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4867 `TYPE <- (LENGTH<=20, LOCATION<=3, MATERIAL<=4) [RHS<=6]` | #4849 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4958 `TYPE <- (ERECTED<=0, ID<=1, LANES<=0.6) [RHS<=6]` | #4859, #4899, #4912 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #4987 `TYPE <- (ERECTED<=6, LENGTH<=60, LOCATION<=2) [RHS<=6]` | #4865, #4895 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #4866 `TYPE <- (LENGTH<=60, LOCATION<=2, MATERIAL<=4) [RHS<=6]` | #4915, #4963 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #4871 `TYPE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=20, RIVER<=6) [RHS<=6]` | #4978 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4872 `TYPE <- (ID<=1, LENGTH<=0, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #4889 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4985 `TYPE <- (LENGTH<=60, LOCATION<=3, MATERIAL<=4, T-OR-D<=6) [RHS<=6]` | #4875 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4881 `TYPE <- (ID<=1, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #4913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4882 `TYPE <- (CLEAR-G<=6, LENGTH<=30, LOCATION<=3, REL-L<=1) [RHS<=6]` | #4919 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4888 `TYPE <- (ID<=1, LENGTH<=20, REL-L<=1, SPAN<=5) [RHS<=6]` | #4941, #4977, #4994 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4968 `TYPE <- (ID<=2, LANES<=0.6, LOCATION<=0, REL-L<=0, SPAN<=6) [RHS<=6]` | #4897 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4962 `TYPE <- (ERECTED<=0, REL-L<=0, RIVER<=6) [RHS<=6]` | #4910 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4916 `TYPE <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=6, PURPOSE<=6) [RHS<=6]` | #4964 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4935 `TYPE <- (ID<=1, LENGTH<=60, LOCATION<=6, REL-L<=0, RIVER<=6) [RHS<=6]` | #4956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4944 `TYPE <- (ERECTED<=3, LENGTH<=60, REL-L<=0) [RHS<=6]` | #4951 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #5023 `TYPE <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, MATERIAL<=4, REL-L<=1) [RHS<=5]` | #5001, #5004, #5010, #5020, #5028, #5034, #5051 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #5024 `TYPE <- (LANES<=0.6, LENGTH<=60, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=5]` | #5007, #5027, #5031, #5045 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 5 | #5029 `TYPE <- (ERECTED<=0, LANES<=0.6, RIVER<=1, T-OR-D<=6) [RHS<=5]` | #5037 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #5030 `TYPE <- (CLEAR-G<=6, ID<=1, LOCATION<=0, MATERIAL<=2, T-OR-D<=6) [RHS<=5]` | #5049 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 4 | #5056 `TYPE <- (ID<=1, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #5055 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #5179 `TYPE <- (ID<=2, LANES<=0.6, LENGTH<=60, LOCATION<=4, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #5061, #5135, #5168, #5216, #5367 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5132 `TYPE <- (LENGTH<=20, LOCATION<=6, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5065, #5085, #5086, #5125, #5126, #5154, #5158, #5159, #5161, #5176, #5186, #5188, #5213, #5267, #5288, #5301, #5302, #5303, #5323, #5328, #5334, #5354, #5362 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5071 `TYPE <- (LENGTH<=20, LOCATION<=6, MATERIAL<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #5137, #5259, #5271 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5201 `TYPE <- (LENGTH<=0, LOCATION<=2, MATERIAL<=2, T-OR-D<=6) [RHS<=0]` | #5092, #5244, #5353 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5107 `TYPE <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=0, REL-L<=1) [RHS<=0]` | #5232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5206 `TYPE <- (ERECTED<=3, LENGTH<=10, LOCATION<=2) [RHS<=0]` | #5121, #5123, #5141, #5165, #5166, #5249, #5250, #5276, #5283, #5341, #5342 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #5337 `TYPE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=10, LOCATION<=2, SPAN<=5) [RHS<=0]` | #5338 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 3229 | `MATERIAL <- (T-OR-D<=6) [RHS<=5]` | 532 |
| 3233 | `MATERIAL <- (SPAN<=6) [RHS<=5]` | 632 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 77.23%; il minimo è 77.23%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5381 a 4059 regole riduce il termine quadratico di circa **1.8 volte** ((5381/4059)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 3677 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_70_4/soglia_6/rfd_potate_bridges_70_4_soglia_6.csv`
