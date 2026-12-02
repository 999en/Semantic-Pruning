# Potatura semantica delle RFD — bridges_42_3, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_bridges.csv`
- Dataset: `bridges_42_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5381 |
| RFD dopo il pruning | 3688 |
| RFD rimosse | 1693 |
| Riduzione | 31.5% |
| Gruppi (RHS, soglia RHS) | 38 |
| Cluster totali | 3688 |
| Cluster con più di una RFD | 234 |
| Cluster da una sola RFD | 3454 |
| RFD con donor set vuoto (non fuse) | 3306 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.13x |

## Lettura del risultato

La riduzione è 31.5% (1693 regole su 5381). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 234 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=SPAN, soglia RHS=6. Cluster di 2 regole; rappresentante scelta: #3844 `SPAN <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6) [RHS<=6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3730 | `SPAN <- (ID<=3, LENGTH<=40, LOCATION<=6, PURPOSE<=6) [RHS<=6]` | 4 | 7 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 3844 | `SPAN <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6) [RHS<=6]` | 3 | 7 | 0.0000 | 0.0000 | **rappresentante** |

La regola #3730 ha 4 attributi LHS contro 3 di #3844, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=TYPE, soglia RHS=6. Cluster di 5 regole; rappresentante scelta: #4846 `TYPE <- (LANES<=0.6, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4846 | `TYPE <- (LANES<=0.6, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=6]` | 4 | 4 | 0.2000 | 0.0000 | **rappresentante** |
| 4934 | `TYPE <- (LANES<=0.6, LENGTH<=20, MATERIAL<=4, RIVER<=6) [RHS<=6]` | 4 | 5 | 0.8000 | 0.2000 | sbilanciata (somma distanze 0.8000 contro 0.2000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #4846 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #4934 (0.8000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 6 | #770 `LOCATION <- (LENGTH<=60, MATERIAL<=2, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #776, #808, #852 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 6 | #894 `LOCATION <- (ERECTED<=3, LANES<=0.6, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #929 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1045 `LOCATION <- (ERECTED<=1, ID<=1, LANES<=0.6, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=5]` | #1005, #1040, #1041, #1042 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 6 | #1380 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #1381, #1382, #1384, #1385, #1386, #1387, #1388, #1389, #1390, #1391, #1392, #1393, #1394, #1395, #1396, #1397, #1398, #1399, #1400, #1401, #1402, #1403, #1404, #1405, #1406, #1407, #1408, #1409, #1410, #1411, #1412 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=PURPOSE, soglia 4 | #1413 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #1414, #1415, #1416, #1417, #1418, #1419, #1420, #1421, #1422, #1423, #1424, #1425, #1426, #1427, #1428, #1429, #1430, #1431, #1432, #1433, #1434, #1435, #1436, #1437, #1438, #1439, #1440, #1441 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 0 | #1460 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=6, TYPE<=5) [RHS<=0]` | #1443, #1445, #1458, #1459, #1467, #1468, #1469, #1471, #1472, #1473, #1474, #1479, #1480, #1484, #1487, #1488, #1504, #1517, #1518, #1519, #1520, #1521, #1522, #1523, #1526, #1528, #1529, #1530, #1533, #1538, #1539, #1545, #1546, #1547, #1548, #1549, #1564, #1565, #1566, #1567, #1572, #1575, #1576, #1578, #1579, #1580, #1593, #1594, #1595, #1601, #1604, #1609, #1610, #1611, #1612, #1613, #1614, #1628, #1629, #1630, #1635, #1636, #1637, #1641, #1642, #1666, #1667, #1671, #1672, #1673, #1677, #1683, #1691, #1692, #1696, #1703, #1704, #1710, #1711, #1712, #1713, #1718, #1719, #1720, #1724, #1725, #1730, #1731, #1733, #1734, #1735, #1736, #1737, #1754, #1757, #1758, #1759, #1760, #1761, #1769, #1793, #1794, #1795, #1796, #1800, #1801, #1803, #1804, #1805, #1809, #1812, #1818, #1819, #1820, #1833 | condizione ridondante × 103; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=PURPOSE, soglia 0 | #1461 `PURPOSE <- (LANES<=0.6, LOCATION<=0, REL-L<=0) [RHS<=0]` | #1505, #1527, #1664, #1687 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=LENGTH, soglia 20 | #1861 `LENGTH <- (CLEAR-G<=6, ERECTED<=0, LOCATION<=4, PURPOSE<=6, TYPE<=4) [RHS<=20]` | #1865, #1879 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2076 `LANES <- (CLEAR-G<=6, ERECTED<=3, LOCATION<=1, REL-L<=0, TYPE<=4) [RHS<=0]` | #2026, #2027, #2034, #2044, #2045, #2082, #2126, #2148, #2165, #2181, #2211, #2240, #2254, #2260, #2261, #2270, #2273, #2282, #2289, #2314, #2354, #2374, #2381, #2382 | condizione ridondante × 24 |
| RHS=LANES, soglia 0 | #2036 `LANES <- (ERECTED<=1, LENGTH<=60, SPAN<=3) [RHS<=0]` | #2028, #2048, #2053, #2059, #2087, #2094, #2117, #2140, #2150, #2154, #2158, #2199, #2206, #2212, #2268, #2309, #2321, #2322, #2323, #2324, #2325, #2363, #2366, #2375 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LANES, soglia 0 | #2333 `LANES <- (CLEAR-G<=6, ERECTED<=0, LOCATION<=4, TYPE<=5) [RHS<=0]` | #2029, #2030, #2031, #2032, #2046, #2050, #2062, #2063, #2072, #2073, #2074, #2075, #2081, #2083, #2098, #2100, #2101, #2102, #2103, #2109, #2115, #2129, #2132, #2146, #2147, #2157, #2163, #2166, #2167, #2168, #2169, #2173, #2178, #2179, #2187, #2188, #2189, #2190, #2191, #2197, #2198, #2210, #2219, #2220, #2238, #2239, #2243, #2245, #2246, #2250, #2251, #2252, #2255, #2256, #2259, #2262, #2269, #2275, #2276, #2280, #2281, #2285, #2307, #2312, #2313, #2326, #2334, #2335, #2336, #2338, #2339, #2340, #2342, #2343, #2355, #2357, #2358, #2359, #2360, #2373, #2389, #2390 | condizione ridondante × 82 |
| RHS=LANES, soglia 0 | #2035 `LANES <- (ERECTED<=6, LENGTH<=20, SPAN<=5) [RHS<=0]` | #2037, #2047, #2057, #2065, #2108, #2152, #2208, #2310 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #2054 `LANES <- (ERECTED<=6, LENGTH<=0, RIVER<=6) [RHS<=0]` | #2038, #2039, #2051, #2061, #2066, #2085, #2088, #2089, #2090, #2110, #2111, #2133, #2141, #2142, #2171, #2172, #2176, #2204, #2213, #2214, #2235, #2257, #2279, #2291, #2349, #2353, #2367, #2386 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #2226 `LANES <- (ID<=1, LENGTH<=40, LOCATION<=4, PURPOSE<=6) [RHS<=0]` | #2040, #2316, #2362 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #2383 `LANES <- (LENGTH<=40, LOCATION<=0, PURPOSE<=6) [RHS<=0]` | #2041, #2058, #2086, #2120, #2134, #2160, #2223, #2293 | condizione ridondante × 8 |
| RHS=LANES, soglia 0 | #2092 `LANES <- (ERECTED<=6, LENGTH<=60, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #2055, #2084, #2095, #2096, #2097, #2116, #2170, #2216, #2230, #2305, #2330, #2331, #2364, #2365, #2385 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2377 `LANES <- (ID<=1, LENGTH<=40, LOCATION<=0) [RHS<=0]` | #2060, #2080, #2127, #2135, #2139, #2144, #2145, #2151, #2159, #2161, #2215, #2217, #2227, #2300 | condizione ridondante × 14 |
| RHS=LANES, soglia 0 | #2064 `LANES <- (ERECTED<=3, LENGTH<=60, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #2149, #2184, #2271, #2315, #2345, #2370 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #2128 `LANES <- (CLEAR-G<=6, ERECTED<=0, ID<=1, REL-L<=0, RIVER<=6, SPAN<=5) [RHS<=0]` | #2091, #2119, #2200, #2229, #2249, #2284, #2356 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #2384 `LANES <- (LENGTH<=0, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #2104, #2105, #2122, #2162, #2274, #2332, #2346, #2347, #2352, #2371 | condizione ridondante × 10 |
| RHS=LANES, soglia 0 | #2194 `LANES <- (LENGTH<=40, LOCATION<=4, PURPOSE<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #2112, #2195, #2205, #2263, #2301, #2348 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #2121 `LANES <- (LENGTH<=20, LOCATION<=2, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #2182, #2351, #2372 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #2296 `LANES <- (LENGTH<=0, LOCATION<=6, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #2123, #2174, #2218, #2378 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2224 `LANES <- (ERECTED<=6, LENGTH<=60, REL-L<=0, SPAN<=5) [RHS<=0]` | #2124, #2125, #2180, #2233, #2328, #2329 | condizione ridondante × 6 |
| RHS=LANES, soglia 0 | #2202 `LANES <- (ERECTED<=6, LENGTH<=20, TYPE<=5) [RHS<=0]` | #2136, #2231, #2236, #2278, #2290, #2302 | condizione ridondante × 6 |
| RHS=LANES, soglia 0 | #2388 `LANES <- (ERECTED<=3, LENGTH<=10) [RHS<=0]` | #2155, #2183 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #2241 `LANES <- (CLEAR-G<=6, ERECTED<=3, LOCATION<=1, REL-L<=0, SPAN<=6, T-OR-D<=6) [RHS<=0]` | #2164, #2253, #2283 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2196 `LANES <- (LENGTH<=40, LOCATION<=2, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #2264, #2303 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2225 `LANES <- (LENGTH<=0, PURPOSE<=6, SPAN<=3, TYPE<=6) [RHS<=0]` | #2258, #2294 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #2272 `LANES <- (CLEAR-G<=6, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #2369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2297 `LANES <- (LENGTH<=0, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #2304 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2392 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #2391, #2420, #2421, #2425, #2438, #2456, #2463, #2491, #2494, #2508, #2510, #2513, #2523, #2527, #2538, #2539, #2545, #2562, #2563, #2567, #2593, #2605, #2636, #2639, #2647, #2648, #2667, #2668, #2669, #2670, #2683, #2684, #2686, #2687, #2690, #2691, #2703, #2718, #2736, #2738, #2753, #2773, #2777, #2778, #2780, #2793, #2810, #2819, #2821, #2822, #2823, #2825, #2842 | condizione ridondante × 46; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=CLEAR-G, soglia 0 | #2631 `CLEAR-G <- (LENGTH<=10, LOCATION<=6, MATERIAL<=2) [RHS<=0]` | #2393, #2396, #2413, #2434, #2435, #2446, #2451, #2453, #2472, #2504, #2516, #2546, #2557, #2560, #2568, #2594, #2625, #2626, #2634, #2665, #2674, #2693, #2694, #2696, #2697, #2713, #2724, #2726, #2730, #2755, #2757, #2769, #2770, #2796, #2835, #2836 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2394 `CLEAR-G <- (LENGTH<=40, LOCATION<=6, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2414, #2427, #2432, #2436, #2437, #2443, #2444, #2454, #2455, #2457, #2459, #2469, #2482, #2485, #2497, #2498, #2499, #2503, #2505, #2514, #2519, #2520, #2521, #2526, #2543, #2547, #2551, #2552, #2553, #2554, #2555, #2561, #2565, #2577, #2591, #2595, #2596, #2597, #2611, #2614, #2618, #2619, #2627, #2681, #2682, #2688, #2689, #2704, #2711, #2712, #2716, #2722, #2723, #2729, #2732, #2733, #2734, #2743, #2744, #2746, #2747, #2748, #2750, #2751, #2762, #2764, #2767, #2771, #2791, #2792, #2800, #2813, #2837 | condizione ridondante × 63; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=CLEAR-G, soglia 0 | #2601 `CLEAR-G <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #2395, #2471, #2544, #2570, #2607, #2610, #2632, #2676, #2731, #2742, #2763 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2406 `CLEAR-G <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=0]` | #2397, #2473, #2475, #2592, #2616, #2661, #2662, #2794, #2818 | condizione ridondante × 9 |
| RHS=CLEAR-G, soglia 0 | #2658 `CLEAR-G <- (ID<=1, LENGTH<=40, LOCATION<=4, TYPE<=5) [RHS<=0]` | #2398, #2399, #2400, #2433, #2445, #2465, #2476, #2477, #2479, #2486, #2502, #2507, #2524, #2533, #2534, #2537, #2602, #2603, #2612, #2623, #2624, #2633, #2646, #2650, #2673, #2677, #2784, #2799, #2816 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2401 `CLEAR-G <- (ID<=1, LENGTH<=40, RIVER<=6, SPAN<=5) [RHS<=0]` | #2430, #2461, #2462, #2483, #2495, #2509, #2580, #2774, #2787, #2790, #2809, #2833 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2403 `CLEAR-G <- (ID<=1, LANES<=0.6, LOCATION<=1, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #2412, #2749 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2487 `CLEAR-G <- (LENGTH<=0, LOCATION<=0) [RHS<=0]` | #2405, #2407, #2474, #2583, #2617, #2795, #2831 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #2415 `CLEAR-G <- (ERECTED<=5, LENGTH<=60, RIVER<=1) [RHS<=0]` | #2411, #2416, #2417, #2428, #2440, #2464, #2466, #2467, #2468, #2512, #2525, #2530, #2566, #2572, #2573, #2574, #2620, #2621, #2622, #2628, #2651, #2654, #2655, #2656, #2657, #2698, #2699, #2700, #2701, #2741, #2781, #2782, #2829 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=CLEAR-G, soglia 0 | #2613 `CLEAR-G <- (LENGTH<=50, LOCATION<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #2418, #2419, #2439, #2480, #2481, #2506, #2588, #2589, #2590, #2663, #2706, #2707 | condizione ridondante × 12 |
| RHS=CLEAR-G, soglia 0 | #2531 `CLEAR-G <- (ID<=1, LENGTH<=0, MATERIAL<=4) [RHS<=0]` | #2426, #2431, #2488, #2490, #2492, #2493, #2511, #2582, #2606, #2608, #2609, #2640, #2660, #2678, #2775, #2779, #2789, #2817, #2827 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2449 `CLEAR-G <- (ERECTED<=3, ID<=1, LANES<=0.6, LOCATION<=1) [RHS<=0]` | #2458, #2496, #2642, #2705, #2735, #2739 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2725 `CLEAR-G <- (LENGTH<=0, MATERIAL<=2, RIVER<=6) [RHS<=0]` | #2452 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2460 `CLEAR-G <- (LANES<=0.6, LENGTH<=40, MATERIAL<=4, T-OR-D<=6, TYPE<=6) [RHS<=0]` | #2540, #2541, #2666, #2685, #2752, #2760, #2761, #2807 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2478 `CLEAR-G <- (ID<=1, LANES<=0.6, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #2629, #2804, #2828 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2564 `CLEAR-G <- (LENGTH<=60, PURPOSE<=6, REL-L<=0, RIVER<=1, T-OR-D<=6) [RHS<=0]` | #2500, #2550, #2576, #2586, #2675, #2708, #2754, #2812 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #2517 `CLEAR-G <- (ID<=1, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #2529, #2548, #2558, #2559, #2581, #2641, #2695, #2710, #2728, #2758, #2759, #2830 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #2528 `CLEAR-G <- (ID<=1, LENGTH<=60, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #2659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2535 `CLEAR-G <- (LANES<=0.6, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #2671, #2672 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2549 `CLEAR-G <- (LANES<=0.6, LOCATION<=1, MATERIAL<=4, REL-L<=6, TYPE<=5) [RHS<=0]` | #2805 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2569 `CLEAR-G <- (LENGTH<=60, LOCATION<=2, MATERIAL<=4, T-OR-D<=6) [RHS<=0]` | #2615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2575 `CLEAR-G <- (ID<=1, LANES<=0.6, LOCATION<=1, TYPE<=4) [RHS<=0]` | #2638, #2702 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2600 `CLEAR-G <- (LENGTH<=60, LOCATION<=1, REL-L<=0) [RHS<=0]` | #2630 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2786 `CLEAR-G <- (LENGTH<=60, MATERIAL<=2, REL-L<=1, SPAN<=5, TYPE<=5) [RHS<=0]` | #2788 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3085 `T-OR-D <- (LANES<=0.6, LENGTH<=50, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #2844, #2885, #2886, #2897, #2981, #2998, #2999, #3111, #3147, #3148, #3168 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2854 `T-OR-D <- (LENGTH<=40, LOCATION<=6, TYPE<=4) [RHS<=0]` | #2845, #2846, #2878, #2911, #2942, #2974, #2984, #3021, #3072, #3088, #3093, #3130, #3141, #3203, #3220, #3222 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2848 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #2939, #3009, #3033, #3034, #3064, #3065, #3206 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2849 `T-OR-D <- (CLEAR-G<=6, ERECTED<=4, LANES<=0.6, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #2850, #3023, #3024, #3025, #3067, #3125, #3137 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=T-OR-D, soglia 0 | #2857 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=4, PURPOSE<=6, REL-L<=6, TYPE<=5) [RHS<=0]` | #2870, #2935, #3074, #3157 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2858 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=6, PURPOSE<=6, REL-L<=6, TYPE<=4) [RHS<=0]` | #2936, #3105, #3158 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2860 `T-OR-D <- (ID<=1, LANES<=0.6, LENGTH<=60, LOCATION<=6) [RHS<=0]` | #2862, #2877, #2889, #2915, #2917, #2922, #2926, #2928, #2929, #2956, #2970, #2972, #2973, #2979, #3004, #3005, #3073, #3077, #3171, #3218 | a parità di distanza, si tiene la prima nell'ordine del file × 12; condizione ridondante × 8 |
| RHS=T-OR-D, soglia 0 | #3043 `T-OR-D <- (ERECTED<=2, LOCATION<=3, REL-L<=6, TYPE<=5) [RHS<=0]` | #2861, #2873, #2882, #2888, #2890, #2896, #2919, #2948, #2976, #3003, #3058 | condizione ridondante × 11 |
| RHS=T-OR-D, soglia 0 | #2869 `T-OR-D <- (ERECTED<=3, LANES<=0.6, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #2965 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3030 `T-OR-D <- (CLEAR-G<=6, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | #2872, #2904, #2980, #3020 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #3026 `T-OR-D <- (LANES<=0.6, LENGTH<=60, RIVER<=1, TYPE<=5) [RHS<=0]` | #2874, #2883, #2916, #2971, #2997, #3112, #3149, #3205 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #3075 `T-OR-D <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=0]` | #2891, #3129, #3162, #3163, #3221 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2898 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=0) [RHS<=0]` | #2953, #2993 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2900 `T-OR-D <- (ERECTED<=6, LENGTH<=60, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #2901, #3219 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2954 `T-OR-D <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=6, TYPE<=4) [RHS<=0]` | #2905 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3052 `T-OR-D <- (ERECTED<=1, ID<=1, LENGTH<=60) [RHS<=0]` | #2923, #2925, #2943, #2957, #2962, #2990, #3056, #3102, #3108, #3109, #3118, #3119, #3120, #3164, #3165, #3167, #3178, #3179, #3196 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2955 `T-OR-D <- (CLEAR-G<=6, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #2994 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2959 `T-OR-D <- (LANES<=0.6, LOCATION<=0, REL-L<=1, SPAN<=6) [RHS<=0]` | #3060, #3081 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #3046 `T-OR-D <- (ERECTED<=1, LENGTH<=60, TYPE<=6) [RHS<=0]` | #2964, #3192 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2969 `T-OR-D <- (LENGTH<=0, TYPE<=4) [RHS<=0]` | #3117, #3154, #3213 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #3166 `T-OR-D <- (ERECTED<=6, LENGTH<=60, REL-L<=0) [RHS<=0]` | #2983, #2991, #2992, #3014, #3016, #3032, #3040, #3042, #3045, #3066, #3070, #3078, #3079, #3110, #3155, #3172, #3202 | condizione ridondante × 17 |
| RHS=T-OR-D, soglia 0 | #2996 `T-OR-D <- (LANES<=0.6, LENGTH<=10, LOCATION<=4) [RHS<=0]` | #3199, #3200 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3048 `T-OR-D <- (ERECTED<=3, LENGTH<=60, TYPE<=5) [RHS<=0]` | #3006, #3037, #3044, #3086, #3126, #3127, #3128, #3226 | condizione ridondante × 8 |
| RHS=T-OR-D, soglia 0 | #3027 `T-OR-D <- (LANES<=0.6, LENGTH<=50, RIVER<=6, TYPE<=5) [RHS<=0]` | #3170, #3212 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3116 `T-OR-D <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=50, TYPE<=4) [RHS<=0]` | #3035, #3087, #3174 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #3224 `T-OR-D <- (ERECTED<=6, LENGTH<=10) [RHS<=0]` | #3047, #3049, #3096 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #3054 `T-OR-D <- (LANES<=0.6, LENGTH<=60, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=0]` | #3055 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3082 `T-OR-D <- (ERECTED<=6, LANES<=0.6, LENGTH<=60, TYPE<=4) [RHS<=0]` | #3083 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #3229 `MATERIAL <- (T-OR-D<=6) [RHS<=5]` | #3233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3244 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=30) [RHS<=3]` | #3268 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3245 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60) [RHS<=3]` | #3278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3252 `MATERIAL <- (CLEAR-G<=6, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #3249, #3267, #3275, #3282, #3283, #3284, #3295, #3307, #3316, #3341, #3348, #3349 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #3313 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #3277 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3362 `MATERIAL <- (ERECTED<=5, LENGTH<=30) [RHS<=3]` | #3300, #3363 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3420 `MATERIAL <- (ERECTED<=6, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #3377, #3378, #3397, #3442, #3542, #3584, #3585, #3591, #3665 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 0 | #3384 `MATERIAL <- (ERECTED<=1, LENGTH<=60, RIVER<=6) [RHS<=0]` | #3386, #3396, #3415, #3416, #3496, #3499, #3546, #3673 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #3682 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #3402, #3406, #3434, #3468, #3495, #3526, #3527, #3544, #3553, #3570, #3596, #3599, #3606, #3617, #3620, #3655, #3675 | condizione ridondante × 17 |
| RHS=MATERIAL, soglia 0 | #3683 `MATERIAL <- (LANES<=0.6, LENGTH<=40, LOCATION<=4, TYPE<=4) [RHS<=0]` | #3408, #3464, #3551, #3611, #3631 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #3465 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #3561, #3680 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3669 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, TYPE<=5) [RHS<=0]` | #3469 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3543 `MATERIAL <- (ERECTED<=6, LENGTH<=0, TYPE<=6) [RHS<=0]` | #3470, #3484, #3485, #3545, #3547, #3568, #3577, #3619, #3663 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #3474 `MATERIAL <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, REL-L<=6, TYPE<=4) [RHS<=0]` | #3563 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3605 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, TYPE<=5) [RHS<=0]` | #3483, #3662 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3625 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #3666 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3707 `SPAN <- (LENGTH<=60, LOCATION<=3, REL-L<=0) [RHS<=6]` | #3690 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3708 `SPAN <- (LENGTH<=40, LOCATION<=6, REL-L<=0) [RHS<=6]` | #3691 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3753 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=2, T-OR-D<=6) [RHS<=6]` | #3696, #3701, #3716, #3717, #3745, #3749, #3780, #3785, #3797, #3818, #3819 | condizione ridondante × 11 |
| RHS=SPAN, soglia 6 | #3752 `SPAN <- (ERECTED<=1, LANES<=0.6, LOCATION<=4, T-OR-D<=6) [RHS<=6]` | #3702, #3703, #3709, #3833 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3704 `SPAN <- (CLEAR-G<=6, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #3715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3710 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=3, PURPOSE<=6, T-OR-D<=6) [RHS<=6]` | #3737, #3743, #3744, #3776, #3778, #3840, #3843 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3804 `SPAN <- (ID<=1, LENGTH<=60, TYPE<=5) [RHS<=6]` | #3728, #3828, #3829 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3845 `SPAN <- (LENGTH<=60, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #3729 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3844 `SPAN <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6) [RHS<=6]` | #3730 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3734 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #3794 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3736 `SPAN <- (CLEAR-G<=6, LOCATION<=0, PURPOSE<=5, T-OR-D<=6, TYPE<=6) [RHS<=6]` | #3758, #3768 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #3741 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=6) [RHS<=6]` | #3835 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3742 `SPAN <- (ID<=1, LENGTH<=60, RIVER<=6, T-OR-D<=6) [RHS<=6]` | #3784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3756 `SPAN <- (ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, TYPE<=6) [RHS<=6]` | #3763, #3786, #3825 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3834 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=2, REL-L<=6) [RHS<=6]` | #3759, #3760, #3761, #3811, #3812, #3838 | condizione ridondante × 6 |
| RHS=SPAN, soglia 6 | #3771 `SPAN <- (LENGTH<=20, LOCATION<=2) [RHS<=6]` | #3816 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3795 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #3788 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3832 `SPAN <- (ERECTED<=1, LANES<=0.6, LOCATION<=4, REL-L<=6) [RHS<=6]` | #3821, #3822, #3823, #3824, #3837, #3850 | condizione ridondante × 6 |
| RHS=SPAN, soglia 0 | #3854 `SPAN <- (ID<=1, LOCATION<=0, MATERIAL<=2, PURPOSE<=5) [RHS<=0]` | #4075 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #4067 `SPAN <- (ERECTED<=2, LANES<=0.6, LOCATION<=2, MATERIAL<=2, T-OR-D<=6) [RHS<=0]` | #3874, #3988 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #3900 `SPAN <- (ERECTED<=6, LENGTH<=0, TYPE<=5) [RHS<=0]` | #3977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #3973 `SPAN <- (CLEAR-G<=6, ID<=1, LANES<=0.6, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=0]` | #4053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4088 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #4130, #4142 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4089 `REL-L <- (ID<=2, LENGTH<=60, MATERIAL<=4, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #4231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4114 `REL-L <- (LANES<=0.6, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #4092, #4105, #4151, #4167, #4168, #4181, #4183 | condizione ridondante × 7 |
| RHS=REL-L, soglia 2 | #4199 `REL-L <- (ID<=1, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #4095, #4115, #4131, #4134, #4139, #4158, #4205, #4209, #4217, #4240 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4096 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=6, SPAN<=6) [RHS<=2]` | #4225 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4097 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6) [RHS<=2]` | #4121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4098 `REL-L <- (ID<=1, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #4101, #4122, #4226 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4100 `REL-L <- (CLEAR-G<=6, LANES<=0.6, RIVER<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4102 `REL-L <- (CLEAR-G<=6, LENGTH<=20, SPAN<=5, T-OR-D<=6, TYPE<=6) [RHS<=2]` | #4164, #4195 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4103 `REL-L <- (LENGTH<=0, LOCATION<=6, TYPE<=6) [RHS<=2]` | #4210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4106 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4177, #4197 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4233 `REL-L <- (ERECTED<=6, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4107, #4185, #4238 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4109 `REL-L <- (LANES<=0.6, LENGTH<=30, RIVER<=6, TYPE<=6) [RHS<=2]` | #4140, #4242 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4111 `REL-L <- (CLEAR-G<=6, LENGTH<=30, PURPOSE<=6, T-OR-D<=6) [RHS<=2]` | #4129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4169 `REL-L <- (LENGTH<=40, LOCATION<=6, SPAN<=5, TYPE<=6) [RHS<=2]` | #4112, #4117 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4116 `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4128, #4198 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4118 `REL-L <- (ERECTED<=3, LENGTH<=60, TYPE<=6) [RHS<=2]` | #4222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4120 `REL-L <- (ERECTED<=6, LENGTH<=20, TYPE<=6) [RHS<=2]` | #4165, #4175 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4123 `REL-L <- (CLEAR-G<=6, LENGTH<=20, SPAN<=5, TYPE<=5) [RHS<=2]` | #4132, #4213 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4124 `REL-L <- (ERECTED<=6, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4126 `REL-L <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4179, #4192 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4237 `REL-L <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #4127, #4135, #4216, #4218 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #4136 `REL-L <- (ERECTED<=6, MATERIAL<=4, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=2]` | #4137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4141 `REL-L <- (ERECTED<=6, LOCATION<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4144 `REL-L <- (LANES<=0.6, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #4223 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4146 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #4162 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4152 `REL-L <- (ERECTED<=2, LOCATION<=6, PURPOSE<=6, SPAN<=6) [RHS<=2]` | #4239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4193 `REL-L <- (LENGTH<=60, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #4155 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4156 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=6, T-OR-D<=6) [RHS<=2]` | #4229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4157 `REL-L <- (LENGTH<=60, MATERIAL<=4, RIVER<=6, T-OR-D<=6) [RHS<=2]` | #4190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4159 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=6, SPAN<=6) [RHS<=2]` | #4214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4203 `REL-L <- (ERECTED<=0, LOCATION<=4) [RHS<=2]` | #4161, #4191 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4170 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4173 `REL-L <- (ID<=2, LENGTH<=20, MATERIAL<=2, SPAN<=5) [RHS<=2]` | #4212 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4178 `REL-L <- (CLEAR-G<=6, ID<=1, LANES<=0.6, LOCATION<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4232 `REL-L <- (LENGTH<=30, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #4180, #4207 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4189 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=6) [RHS<=2]` | #4228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4194 `REL-L <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, T-OR-D<=6) [RHS<=2]` | #4206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4211 `REL-L <- (LENGTH<=40, RIVER<=6, TYPE<=5) [RHS<=2]` | #4215 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4241 `REL-L <- (ERECTED<=2, LENGTH<=60) [RHS<=2]` | #4220 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4264 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=3, T-OR-D<=6, TYPE<=4) [RHS<=1]` | #4243, #4256, #4257, #4258, #4265, #4266, #4276, #4300, #4301, #4302, #4329, #4330, #4331, #4333, #4334, #4340, #4341, #4342, #4343, #4355, #4356, #4363, #4371, #4391, #4392, #4401, #4417, #4418, #4420, #4428, #4430 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #4249 `REL-L <- (LENGTH<=20, LOCATION<=6, TYPE<=4) [RHS<=1]` | #4244, #4291, #4460 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #4369 `REL-L <- (ERECTED<=3, LENGTH<=30, TYPE<=5) [RHS<=1]` | #4245, #4304, #4317, #4384, #4399, #4400, #4412, #4415, #4441, #4458, #4459, #4468 | condizione ridondante × 12 |
| RHS=REL-L, soglia 1 | #4247 `REL-L <- (CLEAR-G<=6, ERECTED<=0, ID<=2, TYPE<=4) [RHS<=1]` | #4263, #4289, #4438 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4444 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=1]` | #4248, #4313, #4325, #4364, #4376, #4403 | condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #4250 `REL-L <- (LENGTH<=10, LOCATION<=5, TYPE<=5) [RHS<=1]` | #4251, #4461, #4464 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4407 `REL-L <- (ERECTED<=1, ID<=1, LANES<=0.6, LOCATION<=4, SPAN<=6) [RHS<=1]` | #4252, #4275, #4280, #4297, #4298, #4351, #4354, #4470 | condizione ridondante × 8 |
| RHS=REL-L, soglia 1 | #4471 `REL-L <- (ID<=1, LENGTH<=20, LOCATION<=2) [RHS<=1]` | #4253, #4386 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #4452 `REL-L <- (ERECTED<=0, LOCATION<=1) [RHS<=1]` | #4259, #4268, #4272, #4273, #4279, #4281, #4309, #4311, #4315, #4336, #4344, #4347, #4349, #4353, #4360, #4379, #4381, #4393, #4397, #4402, #4411, #4413, #4414, #4423, #4429, #4431, #4432, #4434, #4440, #4448, #4454, #4455, #4456, #4469 | condizione ridondante × 34 |
| RHS=REL-L, soglia 1 | #4310 `REL-L <- (CLEAR-G<=6, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #4261, #4274, #4318, #4395 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4323 `REL-L <- (LENGTH<=0, RIVER<=6, TYPE<=4) [RHS<=1]` | #4262, #4292, #4396 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #4269 `REL-L <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=6, TYPE<=5) [RHS<=1]` | #4467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4290 `REL-L <- (LENGTH<=40, LOCATION<=3, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #4271, #4337 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #4278 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=6, SPAN<=6, TYPE<=5) [RHS<=1]` | #4312, #4314, #4324, #4326, #4374, #4375, #4377, #4442, #4443, #4445, #4447 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 1 | #4282 `REL-L <- (ERECTED<=0, ID<=1, T-OR-D<=6, TYPE<=5) [RHS<=1]` | #4406 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4370 `REL-L <- (ERECTED<=0, LENGTH<=60, TYPE<=6) [RHS<=1]` | #4283, #4390, #4466 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4285 `REL-L <- (ERECTED<=3, ID<=1, LANES<=0.6, LOCATION<=1) [RHS<=1]` | #4346, #4378, #4410, #4437, #4446 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #4352 `REL-L <- (ERECTED<=3, LANES<=0.6, LOCATION<=1) [RHS<=1]` | #4286, #4385, #4435, #4436 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #4299 `REL-L <- (ERECTED<=6, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=1]` | #4394 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4473 `REL-L <- (LANES<=0.6, LENGTH<=20, LOCATION<=6, TYPE<=5) [RHS<=1]` | #4303, #4338, #4348, #4405, #4416, #4419 | condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #4422 `REL-L <- (ERECTED<=6, LENGTH<=30, RIVER<=6, TYPE<=5) [RHS<=1]` | #4306, #4424 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4426 `REL-L <- (ERECTED<=1, ID<=1, LANES<=0.6, LOCATION<=6, T-OR-D<=6) [RHS<=1]` | #4307, #4319, #4404 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #4322 `REL-L <- (LENGTH<=10, RIVER<=1, TYPE<=4) [RHS<=1]` | #4359, #4387, #4457 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #4339 `REL-L <- (CLEAR-G<=6, ERECTED<=6, ID<=1, LOCATION<=4, SPAN<=6, TYPE<=4) [RHS<=1]` | #4465 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #4527 `REL-L <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #4478, #4496, #4529, #4541, #4545, #4547, #4552, #4554, #4568, #4578, #4600, #4614, #4687, #4688, #4689, #4691, #4693, #4734, #4741, #4752, #4781, #4787, #4788, #4794 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #4480 `REL-L <- (ID<=2, LANES<=0.6, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #4525, #4667, #4796 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4487 `REL-L <- (ERECTED<=6, ID<=1, LANES<=0.6, LOCATION<=2, MATERIAL<=4, T-OR-D<=6) [RHS<=0]` | #4627, #4682 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #4657 `REL-L <- (ERECTED<=0, LENGTH<=60, TYPE<=5) [RHS<=0]` | #4489, #4495, #4506, #4507, #4512, #4520, #4533, #4577, #4597, #4601, #4609, #4620, #4632, #4633, #4642, #4649, #4650, #4658, #4663, #4668, #4674, #4678, #4680, #4685, #4686, #4699, #4705, #4708, #4709, #4718, #4733, #4739, #4742, #4746, #4749, #4762, #4764, #4768, #4776, #4791, #4792, #4797, #4798, #4802, #4804, #4808 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #4493 `REL-L <- (ID<=1, LANES<=0.6, LOCATION<=1, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #4509, #4510, #4514, #4603, #4630, #4654, #4775, #4784, #4786 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4557 `REL-L <- (LENGTH<=20, LOCATION<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #4497, #4548, #4564, #4567, #4585, #4599, #4619, #4622, #4641, #4656, #4665, #4666, #4684, #4703, #4714, #4722, #4726, #4729, #4731, #4735, #4736, #4740, #4744, #4748, #4755, #4772, #4780, #4783, #4800, #4809, #4812, #4818 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #4604 `REL-L <- (ERECTED<=2, LENGTH<=60, LOCATION<=2) [RHS<=0]` | #4524, #4536, #4543, #4544, #4546, #4553, #4569, #4570, #4573, #4584, #4598, #4602, #4607, #4611, #4613, #4623, #4628, #4631, #4634, #4635, #4636, #4651, #4681, #4690, #4692, #4707, #4711, #4712, #4713, #4717, #4719, #4720, #4724, #4730, #4738, #4743, #4747, #4763, #4765, #4767, #4773, #4774, #4795, #4811, #4815, #4819, #4820 | condizione ridondante × 46; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4645 `REL-L <- (ERECTED<=0, ID<=1, PURPOSE<=6, SPAN<=6, TYPE<=4) [RHS<=0]` | #4532, #4675 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #4706 `REL-L <- (ERECTED<=5, LOCATION<=1, MATERIAL<=4, SPAN<=6, TYPE<=5) [RHS<=0]` | #4801, #4807 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4745 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, LOCATION<=3, TYPE<=5) [RHS<=0]` | #4710 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #4770 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, LOCATION<=1, SPAN<=5) [RHS<=0]` | #4727 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4881 `TYPE <- (ID<=1, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #4821, #4822, #4823, #4830, #4869, #4872, #4876, #4888, #4889, #4900, #4913, #4914, #4933, #4935, #4937, #4941, #4952, #4954, #4956, #4973, #4989, #4997 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #4829 `TYPE <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=4, PURPOSE<=6, T-OR-D<=6) [RHS<=6]` | #4825, #4850, #4969, #4971 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=TYPE, soglia 6 | #4990 `TYPE <- (LENGTH<=0, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #4826, #4864, #4907, #4968 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #4856 `TYPE <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=4) [RHS<=6]` | #4827, #4834, #4873, #4874, #4911, #4925, #4940, #4977, #4984, #4996 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #4838 `TYPE <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=2) [RHS<=6]` | #4839, #4849 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4902 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=6, T-OR-D<=6) [RHS<=6]` | #4840, #4995 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4909 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #4842, #4845, #4868, #4879, #4992, #4993 | condizione ridondante × 6 |
| RHS=TYPE, soglia 6 | #4843 `TYPE <- (LENGTH<=60, LOCATION<=1, REL-L<=0) [RHS<=6]` | #4866 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4844 `TYPE <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=6]` | #4867, #4882, #4883, #4919, #4920, #4921, #4985 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=TYPE, soglia 6 | #4846 `TYPE <- (LANES<=0.6, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #4906, #4927, #4934, #4938 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=TYPE, soglia 6 | #4962 `TYPE <- (ERECTED<=0, REL-L<=0, RIVER<=6) [RHS<=6]` | #4855, #4910 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #4861 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #4949, #4970 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #4887 `TYPE <- (ID<=1, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #4863, #4957, #4998 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #4871 `TYPE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=20, RIVER<=6) [RHS<=6]` | #4978 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4890 `TYPE <- (LENGTH<=60, LOCATION<=4, MATERIAL<=4, PURPOSE<=6, T-OR-D<=6) [RHS<=6]` | #4923, #4924, #4936, #4974 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #4960 `TYPE <- (CLEAR-G<=6, ERECTED<=2, LENGTH<=20) [RHS<=6]` | #4898, #4905, #4931, #4955, #4965, #4986 | condizione ridondante × 6 |
| RHS=TYPE, soglia 6 | #4901 `TYPE <- (CLEAR-G<=6, ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=6]` | #4908 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4942 `TYPE <- (CLEAR-G<=6, ID<=1, LENGTH<=10, RIVER<=6) [RHS<=6]` | #4976, #4994 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #5023 `TYPE <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, MATERIAL<=4, REL-L<=1) [RHS<=5]` | #5001, #5004, #5007, #5010, #5020, #5024, #5027, #5034, #5045 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 5 | #5032 `TYPE <- (CLEAR-G<=6, ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=6) [RHS<=5]` | #5014, #5047 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #5026 `TYPE <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6, REL-L<=0, RIVER<=6) [RHS<=5]` | #5028, #5042, #5051 | condizione ridondante × 3 |
| RHS=TYPE, soglia 5 | #5030 `TYPE <- (CLEAR-G<=6, ID<=1, LOCATION<=0, MATERIAL<=2, T-OR-D<=6) [RHS<=5]` | #5036, #5046, #5049 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 4 | #5056 `TYPE <- (ID<=1, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #5055 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #5101 `TYPE <- (ID<=2, LANES<=0.6, LENGTH<=60, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=0]` | #5061, #5075, #5135, #5158, #5160, #5168, #5179, #5216, #5267, #5347, #5367 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 0 | #5373 `TYPE <- (ID<=1, LENGTH<=60, LOCATION<=0) [RHS<=0]` | #5065, #5086, #5099, #5100, #5125, #5126, #5127, #5137, #5146, #5154, #5155, #5157, #5159, #5161, #5162, #5176, #5186, #5187, #5188, #5259, #5273, #5288, #5301, #5302, #5303, #5312, #5317, #5328, #5329, #5330, #5334, #5354, #5362 | condizione ridondante × 33 |
| RHS=TYPE, soglia 0 | #5066 `TYPE <- (ERECTED<=6, ID<=1, LANES<=0.6, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #5069, #5339 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #5132 `TYPE <- (LENGTH<=20, LOCATION<=6, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5071, #5081, #5082, #5092, #5096, #5097, #5128, #5189, #5190, #5193, #5194, #5212, #5213, #5236, #5244, #5268, #5269, #5275, #5297, #5318, #5319, #5321, #5364 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5078 `TYPE <- (LANES<=0.6, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #5105, #5156, #5191, #5209, #5270, #5296, #5310 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #5143 `TYPE <- (LANES<=0.6, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #5094 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #5133 `TYPE <- (LENGTH<=60, LOCATION<=1, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5095, #5144, #5298, #5299, #5353 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #5234 `TYPE <- (LENGTH<=60, LOCATION<=0, REL-L<=0) [RHS<=0]` | #5107, #5201, #5232, #5235, #5251, #5294, #5308, #5355 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #5134 `TYPE <- (LENGTH<=0, LOCATION<=1, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #5131, #5243, #5271, #5323 | condizione ridondante × 4 |
| RHS=TYPE, soglia 0 | #5325 `TYPE <- (LANES<=0.6, LENGTH<=20, REL-L<=0, RIVER<=6, T-OR-D<=6) [RHS<=0]` | #5138, #5295, #5365 | condizione ridondante × 3 |
| RHS=TYPE, soglia 0 | #5145 `TYPE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #5171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5208 `TYPE <- (LENGTH<=0, LOCATION<=0, SPAN<=5) [RHS<=0]` | #5225, #5261, #5262, #5320 | condizione ridondante × 4 |
| RHS=TYPE, soglia 0 | #5226 `TYPE <- (LENGTH<=20, LOCATION<=3, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #5220, #5237, #5348 | condizione ridondante × 3 |
| RHS=TYPE, soglia 0 | #5337 `TYPE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=10, LOCATION<=2, SPAN<=5) [RHS<=0]` | #5292 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 3227 | `MATERIAL <- (LANES<=0.6) [RHS<=5]` | 114 |
| 3230 | `MATERIAL <- (TYPE<=6) [RHS<=5]` | 120 |

Copertura: Cov(A→B) = 66.67%, Cov(B→A) = 75.00%; il minimo è 66.67%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5381 a 3688 regole riduce il termine quadratico di circa **2.1 volte** ((5381/3688)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 3306 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_42_3/soglia_6/rfd_potate_bridges_42_3_soglia_6.csv`
