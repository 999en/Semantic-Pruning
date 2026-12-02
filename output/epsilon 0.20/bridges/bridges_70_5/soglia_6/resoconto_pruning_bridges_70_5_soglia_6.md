# Potatura semantica delle RFD — bridges_70_5, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_bridges.csv`
- Dataset: `bridges_70_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5381 |
| RFD dopo il pruning | 4177 |
| RFD rimosse | 1204 |
| Riduzione | 22.4% |
| Gruppi (RHS, soglia RHS) | 38 |
| Cluster totali | 4177 |
| Cluster con più di una RFD | 228 |
| Cluster da una sola RFD | 3949 |
| RFD con donor set vuoto (non fuse) | 3854 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.66x |

## Lettura del risultato

La riduzione è 22.4% (1204 regole su 5381). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 228 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=REL-L, soglia RHS=2. Cluster di 5 regole; rappresentante scelta: #4230 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4111 | `REL-L <- (CLEAR-G<=6, LENGTH<=30, PURPOSE<=6, T-OR-D<=6) [RHS<=2]` | 4 | 7 | 0.2500 | 0.0000 | condizione ridondante (2 attributo/i in più del rappresentante) |
| 4230 | `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | 2 | 8 | 0.2361 | 0.0000 | **rappresentante** |

La regola #4111 ha 4 attributi LHS contro 2 di #4230, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=TYPE, soglia RHS=6. Cluster di 9 regole; rappresentante scelta: #4919 `TYPE <- (LENGTH<=60, LOCATION<=3, MATERIAL<=4, REL-L<=1) [RHS<=6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4882 | `TYPE <- (CLEAR-G<=6, LENGTH<=30, LOCATION<=3, REL-L<=1) [RHS<=6]` | 4 | 5 | 0.3333 | 0.0000 | sbilanciata (somma distanze 0.3333 contro 0.0000) |
| 4919 | `TYPE <- (LENGTH<=60, LOCATION<=3, MATERIAL<=4, REL-L<=1) [RHS<=6]` | 4 | 5 | 0.0000 | 0.0000 | **rappresentante** |
| 4920 | `TYPE <- (CLEAR-G<=6, LENGTH<=30, LOCATION<=3, T-OR-D<=6) [RHS<=6]` | 4 | 6 | 0.8333 | 0.0000 | sbilanciata (somma distanze 0.8333 contro 0.0000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #4919 ha la somma di distanze minima (0.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #4920 (0.8333). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 6 | #902 `LOCATION <- (ERECTED<=2, LENGTH<=40, REL-L<=0) [RHS<=6]` | #744, #761, #764, #766, #767, #768, #791, #793, #794, #795, #800, #801, #802, #803, #805, #815, #816, #828, #849, #853, #856, #857, #869, #870, #879, #880, #898, #899, #900, #907, #909, #910, #921, #926, #928 | condizione ridondante × 35 |
| RHS=LOCATION, soglia 6 | #835 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #748, #757, #774, #792, #862 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 6 | #750 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #758, #759, #765, #784, #785, #787, #788, #797, #809, #821, #826, #832, #845, #848, #855, #877, #883, #905, #918 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #927 `LOCATION <- (LENGTH<=30, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=6]` | #752, #756, #763, #769, #776, #777, #779, #780, #786, #796, #822, #827, #839, #852, #868, #888, #908, #915, #916 | condizione ridondante × 19 |
| RHS=LOCATION, soglia 6 | #782 `LOCATION <- (LANES<=0.6, LENGTH<=60, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #770, #783, #838, #864, #874, #896 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #789 `LOCATION <- (LANES<=0.6, LENGTH<=60, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #790, #842, #843, #865, #881, #906 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=LOCATION, soglia 6 | #807 `LOCATION <- (ID<=1, LENGTH<=30, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=6]` | #810, #824, #825, #830, #833, #846, #851, #876, #878, #884, #887, #917, #925 | condizione ridondante × 13 |
| RHS=LOCATION, soglia 6 | #831 `LOCATION <- (LENGTH<=60, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #808, #820, #829, #854, #871, #882, #885, #914, #924 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #834 `LOCATION <- (LENGTH<=20, PURPOSE<=6, REL-L<=6, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #811, #847, #886 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1050 `LOCATION <- (LENGTH<=20, REL-L<=0, RIVER<=6, TYPE<=4) [RHS<=5]` | #937, #938, #940, #942, #943, #944, #954, #956, #963, #971, #987, #995, #1006, #1013, #1017, #1020, #1024, #1027, #1030, #1038, #1054, #1056, #1067, #1078 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #958 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=5]` | #949, #957, #1044, #1051, #1055, #1058, #1059 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #962 `LOCATION <- (LENGTH<=10, RIVER<=6, SPAN<=5, T-OR-D<=6, TYPE<=6) [RHS<=5]` | #973, #1021 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #1023 `LOCATION <- (ID<=1, LENGTH<=20, REL-L<=0, RIVER<=6) [RHS<=5]` | #964, #972, #991, #1000, #1014, #1018, #1025, #1028, #1033, #1034, #1048, #1063, #1066, #1068, #1069, #1071, #1073, #1085 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1064 `LOCATION <- (LENGTH<=20, PURPOSE<=6, RIVER<=6, SPAN<=5, T-OR-D<=6, TYPE<=6) [RHS<=5]` | #1001, #1043, #1070 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 4 | #1094 `LOCATION <- (LENGTH<=0, RIVER<=6, SPAN<=5, TYPE<=6) [RHS<=4]` | #1118, #1122 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 3 | #1154 `LOCATION <- (LENGTH<=0, RIVER<=6, SPAN<=5, TYPE<=4) [RHS<=3]` | #1142, #1144, #1155, #1158, #1180, #1182, #1189, #1193, #1199, #1201, #1213 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 6 | #1393 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, T-OR-D<=6, TYPE<=6) [RHS<=6]` | #1384 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #1395 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, TYPE<=6) [RHS<=6]` | #1409 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 4 | #1424 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, TYPE<=5) [RHS<=4]` | #1415, #1420, #1421, #1425, #1441 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1448 `PURPOSE <- (ID<=1, LANES<=0.6, LENGTH<=60, LOCATION<=4) [RHS<=0]` | #1559, #1596, #1597, #1792, #1821 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 0 | #1672 `PURPOSE <- (ERECTED<=1, LOCATION<=4, REL-L<=0, TYPE<=4) [RHS<=0]` | #1449, #1451, #1452, #1497, #1499, #1504, #1572, #1578, #1579, #1580, #1592, #1636, #1637, #1662, #1673, #1703, #1704, #1716, #1774, #1775, #1776, #1818, #1819, #1820, #1839, #1840 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1751 `PURPOSE <- (LANES<=0.6, LENGTH<=20, LOCATION<=4, REL-L<=1) [RHS<=0]` | #1453, #1700, #1814 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1461 `PURPOSE <- (LANES<=0.6, LOCATION<=0, REL-L<=0) [RHS<=0]` | #1558, #1598, #1664, #1811 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1809 `PURPOSE <- (ERECTED<=0, ID<=1, LOCATION<=6, REL-L<=0) [RHS<=0]` | #1467, #1468, #1629, #1630 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #1669 `PURPOSE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=20, LOCATION<=6, T-OR-D<=6) [RHS<=0]` | #1470, #1799, #1810 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1481 `PURPOSE <- (ERECTED<=2, ID<=1, LANES<=0.6, LOCATION<=4, MATERIAL<=2) [RHS<=0]` | #1477, #1639, #1645, #1652, #1653, #1666, #1668, #1678, #1764 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1623 `PURPOSE <- (ERECTED<=3, LENGTH<=60, LOCATION<=5) [RHS<=0]` | #1478, #1485, #1507, #1508, #1561, #1617, #1618, #1619, #1638, #1771, #1807, #1836 | condizione ridondante × 12 |
| RHS=PURPOSE, soglia 0 | #1484 `PURPOSE <- (ERECTED<=5, ID<=1, LOCATION<=5, MATERIAL<=4, REL-L<=1, SPAN<=5, TYPE<=6) [RHS<=0]` | #1512, #1626 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1607 `PURPOSE <- (LANES<=0.6, LENGTH<=60, LOCATION<=0) [RHS<=0]` | #1527, #1680, #1687, #1749 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #1543 `PURPOSE <- (LANES<=0.6, LENGTH<=0, LOCATION<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #1544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1595 `PURPOSE <- (ERECTED<=0, ID<=1, MATERIAL<=4, RIVER<=6, TYPE<=6) [RHS<=0]` | #1641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1651 `PURPOSE <- (ERECTED<=5, ID<=1, LANES<=0.6, LOCATION<=5, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #1803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1805 `PURPOSE <- (ERECTED<=6, ID<=1, LOCATION<=3, MATERIAL<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #1667 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1682 `PURPOSE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=0, RIVER<=6) [RHS<=0]` | #1815 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1816 `PURPOSE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, LOCATION<=3) [RHS<=0]` | #1690 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1834 `PURPOSE <- (ERECTED<=0, LENGTH<=60) [RHS<=0]` | #1788 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #2052 `LANES <- (ERECTED<=3, LENGTH<=30, RIVER<=6) [RHS<=0]` | #2025, #2028, #2039, #2042, #2043, #2049, #2051, #2054, #2056, #2066, #2068, #2069, #2079, #2085, #2088, #2090, #2093, #2097, #2107, #2110, #2111, #2117, #2131, #2142, #2171, #2175, #2176, #2184, #2199, #2202, #2204, #2206, #2214, #2224, #2228, #2231, #2232, #2234, #2235, #2236, #2257, #2265, #2266, #2278, #2279, #2288, #2290, #2308, #2309, #2310, #2311, #2317, #2319, #2322, #2323, #2324, #2325, #2363, #2378, #2385 | condizione ridondante × 50; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=LANES, soglia 0 | #2377 `LANES <- (ID<=1, LENGTH<=40, LOCATION<=0) [RHS<=0]` | #2034, #2060, #2071, #2086, #2118, #2134, #2159, #2327 | condizione ridondante × 8 |
| RHS=LANES, soglia 0 | #2388 `LANES <- (ERECTED<=3, LENGTH<=10) [RHS<=0]` | #2035, #2047, #2055, #2057, #2064, #2092, #2096, #2108, #2124, #2150, #2155, #2183, #2207, #2218, #2272, #2305, #2328, #2345, #2369, #2370, #2380 | condizione ridondante × 21 |
| RHS=LANES, soglia 0 | #2037 `LANES <- (ERECTED<=5, LENGTH<=30, SPAN<=5) [RHS<=0]` | #2048, #2059, #2065, #2095, #2116, #2125, #2152, #2174, #2208, #2233, #2315, #2329, #2364 | condizione ridondante × 13 |
| RHS=LANES, soglia 0 | #2127 `LANES <- (ID<=1, LENGTH<=0, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #2038, #2040, #2080, #2139, #2144, #2145, #2151, #2160, #2161, #2226, #2227, #2297, #2300, #2316, #2362 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=LANES, soglia 0 | #2104 `LANES <- (LENGTH<=10, LOCATION<=1, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #2041, #2058, #2077, #2105, #2114, #2120, #2162, #2223, #2293, #2346, #2371 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #2061 `LANES <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6, RIVER<=6) [RHS<=0]` | #2078, #2084, #2087, #2089, #2094, #2099, #2130, #2133, #2141, #2170, #2172, #2180, #2213, #2216, #2230, #2248, #2268, #2291, #2318, #2330, #2331, #2337, #2349, #2353, #2365, #2367, #2386 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LANES, soglia 0 | #2194 `LANES <- (LENGTH<=40, LOCATION<=4, PURPOSE<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #2112, #2195, #2196, #2205, #2263, #2264, #2301, #2348 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=LANES, soglia 0 | #2121 `LANES <- (LENGTH<=20, LOCATION<=2, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #2182, #2351, #2372 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #2383 `LANES <- (LENGTH<=40, LOCATION<=0, PURPOSE<=6) [RHS<=0]` | #2122, #2274, #2332, #2347, #2352, #2384 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2153 `LANES <- (ID<=1, LENGTH<=0, TYPE<=5) [RHS<=0]` | #2123, #2136, #2143, #2237, #2296, #2302 | condizione ridondante × 6 |
| RHS=LANES, soglia 0 | #2132 `LANES <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LOCATION<=6, TYPE<=6) [RHS<=0]` | #2356 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #2135 `LANES <- (CLEAR-G<=6, ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, T-OR-D<=6) [RHS<=0]` | #2273, #2277, #2368 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2215 `LANES <- (ID<=1, LENGTH<=0, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #2217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2225 `LANES <- (LENGTH<=0, PURPOSE<=6, SPAN<=3, TYPE<=6) [RHS<=0]` | #2258, #2294 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2392 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #2391, #2455, #2505, #2523 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2393 `CLEAR-G <- (LENGTH<=60, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2394, #2674, #2675 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2401 `CLEAR-G <- (ID<=1, LENGTH<=40, RIVER<=6, SPAN<=5) [RHS<=0]` | #2483, #2517, #2537, #2548, #2580, #2695, #2728, #2758, #2759, #2830 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #2472 `CLEAR-G <- (LENGTH<=30, MATERIAL<=4, RIVER<=1, TYPE<=5) [RHS<=0]` | #2426, #2430, #2461, #2462, #2494, #2495, #2544, #2588, #2589, #2590, #2706, #2707, #2708, #2763, #2764, #2779, #2780, #2786, #2787, #2788, #2809, #2810, #2812, #2813 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2724 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #2429, #2451, #2453, #2546, #2579, #2696, #2697, #2757 | condizione ridondante × 8 |
| RHS=CLEAR-G, soglia 0 | #2449 `CLEAR-G <- (ERECTED<=3, ID<=1, LANES<=0.6, LOCATION<=1) [RHS<=0]` | #2496, #2575, #2638, #2642, #2735, #2745 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #2503 `CLEAR-G <- (LENGTH<=60, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #2454, #2563 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #2504 `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, REL-L<=1, RIVER<=6) [RHS<=0]` | #2693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2529 `CLEAR-G <- (ID<=1, LENGTH<=40, LOCATION<=6, MATERIAL<=4) [RHS<=0]` | #2639, #2646, #2666, #2752, #2753, #2833, #2842 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2583 `CLEAR-G <- (LOCATION<=0, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #2536 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2540 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=6) [RHS<=0]` | #2541, #2547, #2716, #2750, #2751 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2549 `CLEAR-G <- (LANES<=0.6, LOCATION<=1, MATERIAL<=4, REL-L<=6, TYPE<=5) [RHS<=0]` | #2672, #2805 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2564 `CLEAR-G <- (LENGTH<=60, PURPOSE<=6, REL-L<=0, RIVER<=1, T-OR-D<=6) [RHS<=0]` | #2565, #2738, #2793 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #2621 `CLEAR-G <- (ERECTED<=6, LENGTH<=30, TYPE<=6) [RHS<=0]` | #2622, #2651, #2661, #2662 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3014 `T-OR-D <- (LANES<=0.6, LENGTH<=60, SPAN<=5, TYPE<=5) [RHS<=0]` | #2844, #2981, #2998, #2999, #3026, #3027, #3054, #3055, #3085, #3100, #3108, #3119, #3120, #3122, #3168 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #3052 `T-OR-D <- (ERECTED<=1, ID<=1, LENGTH<=60) [RHS<=0]` | #2846, #2877, #2883, #2925, #2943, #2956, #2957, #2962, #2979, #2983, #2990, #2991, #2992, #3004, #3005, #3056, #3110, #3149, #3156, #3164, #3165, #3166, #3167, #3174, #3178, #3205 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 5 | #3229 `MATERIAL <- (T-OR-D<=6) [RHS<=5]` | #3233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3244 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=30) [RHS<=3]` | #3248, #3263, #3285, #3315, #3330 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #3254 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=6) [RHS<=3]` | #3250, #3265, #3289, #3360 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #3355 `MATERIAL <- (ERECTED<=6, LENGTH<=60, LOCATION<=6) [RHS<=3]` | #3255, #3256, #3276, #3277, #3287, #3303, #3304, #3305, #3306, #3313, #3347 | condizione ridondante × 11 |
| RHS=MATERIAL, soglia 3 | #3300 `MATERIAL <- (ERECTED<=6, LANES<=0.6, LENGTH<=60) [RHS<=3]` | #3257 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3264 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #3273, #3286, #3342, #3345 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #3266 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=60, REL-L<=0, TYPE<=6) [RHS<=3]` | #3318 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3363 `MATERIAL <- (ERECTED<=6, LENGTH<=20) [RHS<=3]` | #3268 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3271 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=60, PURPOSE<=6) [RHS<=3]` | #3339 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3343 `MATERIAL <- (CLEAR-G<=6, LENGTH<=50, PURPOSE<=6, REL-L<=6, SPAN<=3) [RHS<=3]` | #3274, #3321, #3338, #3344 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3278 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, SPAN<=5) [RHS<=3]` | #3354 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3279 `MATERIAL <- (LENGTH<=20, REL-L<=0, RIVER<=6) [RHS<=3]` | #3281, #3308, #3314, #3323 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #3319 `MATERIAL <- (CLEAR-G<=6, LENGTH<=30, PURPOSE<=6, TYPE<=6) [RHS<=3]` | #3326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3350 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=40, REL-L<=0) [RHS<=3]` | #3358 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3369 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #3391, #3440, #3497, #3643, #3652 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3370 `MATERIAL <- (ID<=1, LENGTH<=60, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #3392, #3395, #3399, #3423, #3455, #3465, #3502, #3561, #3582, #3583, #3657, #3674 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #3398 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #3381, #3385, #3402, #3419, #3461, #3467, #3482, #3533, #3563, #3589, #3621, #3641, #3675 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #3383 `MATERIAL <- (ERECTED<=3, LENGTH<=30, RIVER<=6) [RHS<=0]` | #3420, #3446, #3499, #3509, #3519, #3586, #3656 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3512 `MATERIAL <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=0]` | #3396, #3478, #3504, #3557, #3628, #3673 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #3403 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=3, PURPOSE<=6) [RHS<=0]` | #3426, #3427, #3479, #3487, #3488, #3521, #3613, #3614, #3627, #3671 | a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=MATERIAL, soglia 0 | #3421 `MATERIAL <- (ERECTED<=1, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #3409 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3422 `MATERIAL <- (ERECTED<=2, LOCATION<=4, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #3410 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3562 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #3413, #3471, #3522, #3626, #3645 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3664 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #3417, #3448, #3466, #3481, #3491, #3492, #3493, #3494, #3498, #3549, #3566, #3590, #3639 | condizione ridondante × 13 |
| RHS=MATERIAL, soglia 0 | #3418 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3560 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3682 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #3434, #3526, #3527, #3543, #3545, #3547, #3553, #3596, #3605, #3617, #3619, #3655 | condizione ridondante × 12 |
| RHS=MATERIAL, soglia 0 | #3459 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=60, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #3505, #3654 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3468 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=20, REL-L<=6, SPAN<=5) [RHS<=0]` | #3495, #3599 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #3469 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, REL-L<=1, SPAN<=5) [RHS<=0]` | #3489 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3470 `MATERIAL <- (ERECTED<=6, LANES<=0.6, LENGTH<=60, REL-L<=6) [RHS<=0]` | #3484, #3514, #3570, #3661 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #3625 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #3541, #3565, #3650 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #3544 `MATERIAL <- (ERECTED<=3, LENGTH<=30, TYPE<=6) [RHS<=0]` | #3577, #3606, #3681 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #3669 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, TYPE<=5) [RHS<=0]` | #3620, #3640 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3659 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, REL-L<=1, SPAN<=3) [RHS<=0]` | #3660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3706 `SPAN <- (LENGTH<=60, LOCATION<=2, REL-L<=1) [RHS<=6]` | #3687, #3690, #3707, #3816, #3841 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3688 `SPAN <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, T-OR-D<=6, TYPE<=6) [RHS<=6]` | #3735, #3736, #3768, #3769, #3827 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=SPAN, soglia 6 | #3765 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=3, MATERIAL<=2, PURPOSE<=6, RIVER<=6, T-OR-D<=6) [RHS<=6]` | #3689, #3723, #3790 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=SPAN, soglia 6 | #3708 `SPAN <- (LENGTH<=40, LOCATION<=6, REL-L<=0) [RHS<=6]` | #3691, #3740, #3829 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3795 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #3694, #3783 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3695 `SPAN <- (ERECTED<=5, LANES<=0.6, LOCATION<=1) [RHS<=6]` | #3774, #3839 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3696 `SPAN <- (ERECTED<=6, ID<=1, LANES<=0.6, LOCATION<=3, PURPOSE<=6, T-OR-D<=6) [RHS<=6]` | #3701, #3749 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3773 `SPAN <- (ERECTED<=5, ID<=1, LANES<=0.6, LOCATION<=3, REL-L<=1) [RHS<=6]` | #3699 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3846 `SPAN <- (LENGTH<=20, PURPOSE<=6) [RHS<=6]` | #3700, #3719 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3743 `SPAN <- (ERECTED<=1, LOCATION<=5, PURPOSE<=3, REL-L<=0, T-OR-D<=6) [RHS<=6]` | #3702, #3737, #3738, #3762, #3776, #3843 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3703 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=3, MATERIAL<=2, REL-L<=6) [RHS<=6]` | #3759, #3822, #3823 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3720 `SPAN <- (ERECTED<=3, ID<=1, LANES<=0.6, PURPOSE<=6, REL-L<=1, RIVER<=6) [RHS<=6]` | #3705, #3721, #3772, #3785, #3797, #3817, #3820 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #3710 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=3, PURPOSE<=6, T-OR-D<=6) [RHS<=6]` | #3717, #3818, #3819, #3840 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3724 `SPAN <- (ERECTED<=0, RIVER<=6) [RHS<=6]` | #3789 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3764 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=3, T-OR-D<=6, TYPE<=5) [RHS<=6]` | #3726, #3837, #3850 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3727 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=4, RIVER<=6, T-OR-D<=6, TYPE<=5) [RHS<=6]` | #3838 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3845 `SPAN <- (LENGTH<=60, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #3729, #3757 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3753 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=2, T-OR-D<=6) [RHS<=6]` | #3745 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3752 `SPAN <- (ERECTED<=1, LANES<=0.6, LOCATION<=4, T-OR-D<=6) [RHS<=6]` | #3746 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3787 `SPAN <- (ID<=1, LOCATION<=3, PURPOSE<=6, REL-L<=0, RIVER<=6, TYPE<=4) [RHS<=6]` | #3748, #3815 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3756 `SPAN <- (ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, TYPE<=6) [RHS<=6]` | #3825 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3760 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=6, PURPOSE<=3, REL-L<=6, RIVER<=6) [RHS<=6]` | #3761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3763 `SPAN <- (ID<=1, LOCATION<=3, MATERIAL<=2, PURPOSE<=3, REL-L<=0, RIVER<=6) [RHS<=6]` | #3767, #3786 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3766 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=3, PURPOSE<=6, REL-L<=6, RIVER<=6, TYPE<=4) [RHS<=6]` | #3792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3788 `SPAN <- (ERECTED<=0, LOCATION<=6, T-OR-D<=6) [RHS<=6]` | #3775, #3780, #3781 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #3782 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=6, TYPE<=4) [RHS<=6]` | #3847, #3848 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3791 `SPAN <- (LANES<=0.6, LOCATION<=0, MATERIAL<=2, T-OR-D<=6) [RHS<=6]` | #3793 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3804 `SPAN <- (ID<=1, LENGTH<=60, TYPE<=5) [RHS<=6]` | #3803 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3833 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=3, REL-L<=1) [RHS<=6]` | #3810 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3834 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=2, REL-L<=6) [RHS<=6]` | #3811 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3832 `SPAN <- (ERECTED<=1, LANES<=0.6, LOCATION<=4, REL-L<=6) [RHS<=6]` | #3812 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3821 `SPAN <- (ERECTED<=1, LANES<=0.6, LOCATION<=5, PURPOSE<=6, REL-L<=6) [RHS<=6]` | #3824 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #4031 `SPAN <- (CLEAR-G<=6, ERECTED<=0, LOCATION<=4, TYPE<=4) [RHS<=0]` | #3858 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #4026 `SPAN <- (ERECTED<=0, LOCATION<=1) [RHS<=0]` | #3859, #3861, #3862, #3893, #3912, #3916, #3921, #3924, #3944, #3946, #3950, #3965, #3980, #3981, #3989, #3997, #4001, #4002, #4005, #4010, #4028, #4038, #4087 | condizione ridondante × 23 |
| RHS=SPAN, soglia 0 | #4032 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=1, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #3871, #3955 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #3875 `SPAN <- (ERECTED<=2, LANES<=0.6, LOCATION<=2, MATERIAL<=2, REL-L<=6) [RHS<=0]` | #3876, #3895, #3919, #3920, #3974, #3983, #3988, #3993, #3995, #4011, #4067, #4069 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #4084 `SPAN <- (ERECTED<=2, LENGTH<=10) [RHS<=0]` | #3883, #3899, #3900, #3961, #3962, #3977, #3986, #4012, #4022, #4072, #4085 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #3969 `SPAN <- (ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, TYPE<=5) [RHS<=0]` | #3888, #3948, #3998, #4004, #4055, #4060 | condizione ridondante × 6 |
| RHS=SPAN, soglia 0 | #3930 `SPAN <- (ERECTED<=2, LENGTH<=30, T-OR-D<=6) [RHS<=0]` | #3913, #3976 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #3922 `SPAN <- (CLEAR-G<=6, ERECTED<=6, LANES<=0.6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #4040 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #4073 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=0, TYPE<=6) [RHS<=0]` | #3947, #4074, #4075 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #4043 `SPAN <- (CLEAR-G<=6, ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, TYPE<=6) [RHS<=0]` | #4053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #4083 `SPAN <- (ERECTED<=1, LENGTH<=30) [RHS<=0]` | #4066 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4088 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #4130, #4142 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4089 `REL-L <- (ID<=2, LENGTH<=60, MATERIAL<=4, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #4231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4170 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4091, #4100, #4171 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4092 `REL-L <- (LENGTH<=40, PURPOSE<=6, RIVER<=6, SPAN<=5, T-OR-D<=6) [RHS<=2]` | #4167 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4093 `REL-L <- (ERECTED<=6, ID<=1, PURPOSE<=6, RIVER<=6, T-OR-D<=6) [RHS<=2]` | #4225 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4196 `REL-L <- (ID<=1, LANES<=0.6, LOCATION<=4, MATERIAL<=4, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4094, #4113 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4230 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #4097, #4111, #4121, #4129 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #4098 `REL-L <- (ID<=1, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #4101 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4122 `REL-L <- (CLEAR-G<=6, LENGTH<=10, SPAN<=5, TYPE<=6) [RHS<=2]` | #4102, #4123 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4103 `REL-L <- (LENGTH<=0, LOCATION<=6, TYPE<=6) [RHS<=2]` | #4104, #4210, #4211, #4215 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4133 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #4105, #4135, #4168 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #4106 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4177, #4197 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4114 `REL-L <- (LANES<=0.6, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #4109, #4144, #4165, #4175 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4115 `REL-L <- (LENGTH<=10, RIVER<=6, SPAN<=5, TYPE<=6) [RHS<=2]` | #4112, #4117, #4169 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4241 `REL-L <- (ERECTED<=2, LENGTH<=60) [RHS<=2]` | #4118, #4139, #4158, #4217, #4238 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #4124 `REL-L <- (ERECTED<=6, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4141, #4147, #4153, #4159, #4182, #4200 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4146 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #4148 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4149 `REL-L <- (ERECTED<=5, LOCATION<=4, MATERIAL<=4, T-OR-D<=6) [RHS<=2]` | #4154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4150 `REL-L <- (LENGTH<=10, MATERIAL<=2, SPAN<=5) [RHS<=2]` | #4173, #4212 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4155 `REL-L <- (LENGTH<=60, MATERIAL<=4, RIVER<=6, TYPE<=5) [RHS<=2]` | #4157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4163 `REL-L <- (LENGTH<=10, MATERIAL<=4, RIVER<=6) [RHS<=2]` | #4193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4214 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=6, SPAN<=6) [RHS<=2]` | #4178 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4180 `REL-L <- (ID<=2, LENGTH<=30, PURPOSE<=6, RIVER<=6) [RHS<=2]` | #4207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4183 `REL-L <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #4181 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4202 `REL-L <- (ERECTED<=5, LOCATION<=1) [RHS<=2]` | #4186, #4201 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4188 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=6) [RHS<=2]` | #4227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4249 `REL-L <- (LENGTH<=20, LOCATION<=6, TYPE<=4) [RHS<=1]` | #4244, #4322, #4323, #4359, #4387, #4457, #4460 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #4287 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #4247, #4263, #4282, #4283, #4308, #4309, #4406, #4413, #4438 | condizione ridondante × 9 |
| RHS=REL-L, soglia 1 | #4312 `REL-L <- (ERECTED<=5, ID<=1, LANES<=0.6, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=1]` | #4248, #4313, #4334, #4355, #4375, #4376, #4403, #4465 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #4250 `REL-L <- (LENGTH<=10, LOCATION<=5, TYPE<=5) [RHS<=1]` | #4251, #4269, #4461, #4464, #4467 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4426 `REL-L <- (ERECTED<=1, ID<=1, LANES<=0.6, LOCATION<=6, T-OR-D<=6) [RHS<=1]` | #4252, #4275, #4307 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #4367 `REL-L <- (LENGTH<=0, RIVER<=6, SPAN<=5, TYPE<=5) [RHS<=1]` | #4260 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4352 `REL-L <- (ERECTED<=3, LANES<=0.6, LOCATION<=1) [RHS<=1]` | #4264, #4265, #4267, #4285, #4286, #4324, #4326, #4340, #4342, #4346, #4363, #4371, #4377, #4385, #4410, #4412, #4420, #4425, #4435, #4436, #4437, #4443, #4445, #4447 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #4415 `REL-L <- (ERECTED<=5, LANES<=0.6, LOCATION<=1, SPAN<=5) [RHS<=1]` | #4266, #4278, #4314, #4325, #4339, #4341, #4343, #4356, #4364, #4374, #4378, #4408, #4442, #4444, #4446 | condizione ridondante × 15 |
| RHS=REL-L, soglia 1 | #4300 `REL-L <- (ERECTED<=5, ID<=1, LOCATION<=6, PURPOSE<=5, T-OR-D<=6, TYPE<=5) [RHS<=1]` | #4280, #4351, #4401, #4428 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4289 `REL-L <- (ERECTED<=0, LANES<=0.6, PURPOSE<=6, T-OR-D<=6, TYPE<=5) [RHS<=1]` | #4466 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4370 `REL-L <- (ERECTED<=0, LENGTH<=60, TYPE<=6) [RHS<=1]` | #4293, #4373, #4390, #4458 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #4555 `REL-L <- (CLEAR-G<=6, LENGTH<=10, RIVER<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #4731 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4939 `TYPE <- (ERECTED<=1, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #4824, #4858, #4870, #4887, #4908, #4930 | condizione ridondante × 6 |
| RHS=TYPE, soglia 6 | #4871 `TYPE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=20, RIVER<=6) [RHS<=6]` | #4825, #4969 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #4827 `TYPE <- (ID<=1, LANES<=0.6, LENGTH<=60, MATERIAL<=4, RIVER<=6) [RHS<=6]` | #4854 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4829 `TYPE <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=4, PURPOSE<=6, T-OR-D<=6) [RHS<=6]` | #4850, #4890, #4924 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #4830 `TYPE <- (ID<=1, LENGTH<=20, RIVER<=6, SPAN<=5) [RHS<=6]` | #4856, #4874, #4925, #4959, #4996 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #4841 `TYPE <- (ERECTED<=6, LENGTH<=20, RIVER<=6) [RHS<=6]` | #4833, #4836, #4893, #4894, #4895, #4905, #4917, #4931, #4946, #4947, #4948, #4965, #4975, #4991 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 6 | #4857 `TYPE <- (CLEAR-G<=6, ID<=1, LENGTH<=20, LOCATION<=6) [RHS<=6]` | #4834, #4911, #4997 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4838 `TYPE <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=2) [RHS<=6]` | #4915 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4919 `TYPE <- (LENGTH<=60, LOCATION<=3, MATERIAL<=4, REL-L<=1) [RHS<=6]` | #4842, #4849, #4882, #4883, #4909, #4920, #4921, #4985 | sbilanciata × 4; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4843 `TYPE <- (LENGTH<=60, LOCATION<=1, REL-L<=0) [RHS<=6]` | #4866, #4963 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4844 `TYPE <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=6]` | #4867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4993 `TYPE <- (LENGTH<=60, LOCATION<=6, PURPOSE<=6, REL-L<=0, RIVER<=6) [RHS<=6]` | #4845, #4868, #4923, #4974 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #4846 `TYPE <- (LANES<=0.6, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #4886, #4906, #4934, #4938 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 6 | #4862 `TYPE <- (CLEAR-G<=6, ID<=1, LENGTH<=20, PURPOSE<=6) [RHS<=6]` | #4994 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4944 `TYPE <- (ERECTED<=3, LENGTH<=60, REL-L<=0) [RHS<=6]` | #4865, #4898, #4929, #4945, #4951, #4972, #4986 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4872 `TYPE <- (ID<=1, LENGTH<=0, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #4888, #4889 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #4875 `TYPE <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=3, SPAN<=3, T-OR-D<=6) [RHS<=6]` | #4904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4879 `TYPE <- (LANES<=0.6, LENGTH<=60, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=6]` | #4936, #4971, #4992 | sbilanciata × 3 |
| RHS=TYPE, soglia 6 | #4881 `TYPE <- (ID<=1, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #4913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4901 `TYPE <- (CLEAR-G<=6, ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=6]` | #4902, #4995 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #4962 `TYPE <- (ERECTED<=0, REL-L<=0, RIVER<=6) [RHS<=6]` | #4910 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4964 `TYPE <- (LENGTH<=20, LOCATION<=6, MATERIAL<=4, PURPOSE<=6) [RHS<=6]` | #4916, #4927, #4978 | sbilanciata × 3 |
| RHS=TYPE, soglia 6 | #4942 `TYPE <- (CLEAR-G<=6, ID<=1, LENGTH<=10, RIVER<=6) [RHS<=6]` | #4973 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4988 `TYPE <- (ERECTED<=6, LENGTH<=20, LOCATION<=6) [RHS<=6]` | #4950, #4981 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #5024 `TYPE <- (LANES<=0.6, LENGTH<=60, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=5]` | #5001, #5020, #5051 | condizione ridondante × 3 |
| RHS=TYPE, soglia 5 | #5026 `TYPE <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6, REL-L<=0, RIVER<=6) [RHS<=5]` | #5004, #5007, #5010, #5028, #5042 | condizione ridondante × 5 |
| RHS=TYPE, soglia 5 | #5023 `TYPE <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, MATERIAL<=4, REL-L<=1) [RHS<=5]` | #5027, #5034, #5045 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 5 | #5030 `TYPE <- (CLEAR-G<=6, ID<=1, LOCATION<=0, MATERIAL<=2, T-OR-D<=6) [RHS<=5]` | #5049 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 4 | #5056 `TYPE <- (ID<=1, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #5055 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #5341 `TYPE <- (ERECTED<=3, LENGTH<=40, REL-L<=0) [RHS<=0]` | #5060, #5072, #5074, #5089, #5090, #5091, #5141, #5149, #5165, #5166, #5195, #5196, #5223, #5231, #5233, #5241, #5249, #5258, #5266, #5300, #5304, #5333, #5360, #5361, #5369 | condizione ridondante × 25 |
| RHS=TYPE, soglia 0 | #5194 `TYPE <- (LANES<=0.6, LENGTH<=30, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=0]` | #5061, #5075, #5081, #5101, #5135, #5168, #5216, #5220 | condizione ridondante × 8 |
| RHS=TYPE, soglia 0 | #5132 `TYPE <- (LENGTH<=20, LOCATION<=6, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5071, #5082, #5085, #5193, #5348 | condizione ridondante × 5 |
| RHS=TYPE, soglia 0 | #5340 `TYPE <- (ERECTED<=6, LENGTH<=0, REL-L<=0) [RHS<=0]` | #5073, #5087, #5114, #5120, #5129, #5145, #5147, #5148, #5163, #5164, #5167, #5169, #5173, #5175, #5210, #5224, #5263, #5264, #5316, #5326, #5327, #5363 | condizione ridondante × 22 |
| RHS=TYPE, soglia 0 | #5122 `TYPE <- (ERECTED<=6, LENGTH<=0, LOCATION<=6, REL-L<=1) [RHS<=0]` | #5077, #5117, #5118, #5119, #5172, #5174, #5192, #5214, #5286, #5350, #5380 | condizione ridondante × 11 |
| RHS=TYPE, soglia 0 | #5078 `TYPE <- (LANES<=0.6, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #5105, #5156, #5171, #5191, #5244, #5275, #5296, #5297, #5321 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #5189 `TYPE <- (LANES<=0.6, LENGTH<=60, LOCATION<=3, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #5092, #5097, #5160, #5179, #5190, #5212, #5236, #5268, #5269, #5318, #5319, #5347, #5367 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=TYPE, soglia 0 | #5133 `TYPE <- (LENGTH<=60, LOCATION<=1, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5095, #5144, #5225, #5243, #5293, #5294, #5298, #5320, #5338, #5377 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #5213 `TYPE <- (LENGTH<=30, LOCATION<=6, PURPOSE<=6, REL-L<=0, RIVER<=6) [RHS<=0]` | #5096, #5158, #5267, #5364 | condizione ridondante × 4 |
| RHS=TYPE, soglia 0 | #5127 `TYPE <- (CLEAR-G<=6, ID<=1, LOCATION<=0, MATERIAL<=2, PURPOSE<=5) [RHS<=0]` | #5155, #5355 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #5128 `TYPE <- (LANES<=0.6, LENGTH<=20, LOCATION<=6, REL-L<=0, T-OR-D<=6) [RHS<=0]` | #5138, #5325, #5365 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5137 `TYPE <- (CLEAR-G<=6, ID<=1, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5323 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #5245 `TYPE <- (ID<=1, LANES<=0.6, LENGTH<=60, REL-L<=0, RIVER<=1) [RHS<=0]` | #5140, #5246, #5336 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5209 `TYPE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=0, REL-L<=1, RIVER<=6) [RHS<=0]` | #5270, #5310 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #5226 `TYPE <- (LENGTH<=20, LOCATION<=3, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #5295 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #5315 `TYPE <- (ERECTED<=6, LANES<=0.6, LENGTH<=60, REL-L<=1, RIVER<=1) [RHS<=0]` | #5237 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #5256 `TYPE <- (ERECTED<=5, LANES<=0.6, LENGTH<=20, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #5335, #5351 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 3229 | `MATERIAL <- (T-OR-D<=6) [RHS<=5]` | 249 |
| 3230 | `MATERIAL <- (TYPE<=6) [RHS<=5]` | 226 |

Copertura: Cov(A→B) = 57.46%, Cov(B→A) = 82.39%; il minimo è 57.46%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5381 a 4177 regole riduce il termine quadratico di circa **1.7 volte** ((5381/4177)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 3854 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_70_5/soglia_6/rfd_potate_bridges_70_5_soglia_6.csv`
