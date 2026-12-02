# Potatura semantica delle RFD — bridges_42_2, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_bridges.csv`
- Dataset: `bridges_42_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5381 |
| RFD dopo il pruning | 3842 |
| RFD rimosse | 1539 |
| Riduzione | 28.6% |
| Gruppi (RHS, soglia RHS) | 38 |
| Cluster totali | 3842 |
| Cluster con più di una RFD | 275 |
| Cluster da una sola RFD | 3567 |
| RFD con donor set vuoto (non fuse) | 3441 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.96x |

## Lettura del risultato

La riduzione è 28.6% (1539 regole su 5381). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 275 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 15 regole; rappresentante scelta: #2984 `T-OR-D <- (LENGTH<=40, RIVER<=1, TYPE<=4) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 2874 | `T-OR-D <- (ID<=2, LANES<=0.6, LENGTH<=60, RIVER<=6, TYPE<=5) [RHS<=0]` | 5 | 8 | 0.4000 | 0.0000 | condizione ridondante (2 attributo/i in più del rappresentante) |
| 2984 | `T-OR-D <- (LENGTH<=40, RIVER<=1, TYPE<=4) [RHS<=0]` | 3 | 8 | 0.4000 | 0.0000 | **rappresentante** |

La regola #2874 ha 5 attributi LHS contro 3 di #2984, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 6 regole; rappresentante scelta: #3213 `T-OR-D <- (CLEAR-G<=6, LENGTH<=20, TYPE<=4) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3030 | `T-OR-D <- (CLEAR-G<=6, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | 3 | 6 | 0.8333 | 0.1667 | sbilanciata (somma distanze 0.8333 contro 0.1667) |
| 3213 | `T-OR-D <- (CLEAR-G<=6, LENGTH<=20, TYPE<=4) [RHS<=0]` | 3 | 5 | 0.1667 | 0.0000 | **rappresentante** |
| 3214 | `T-OR-D <- (CLEAR-G<=6, LENGTH<=10, TYPE<=5) [RHS<=0]` | 3 | 5 | 0.1667 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #3213 ha la somma di distanze minima (0.1667). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #3030 (0.8333). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 6 | #834 `LOCATION <- (LENGTH<=20, PURPOSE<=6, REL-L<=6, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #748, #774, #792, #811, #847, #862, #886 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #927 `LOCATION <- (LENGTH<=30, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=6]` | #750, #751, #752, #756, #758, #759, #762, #763, #765, #769, #770, #771, #772, #773, #776, #777, #778, #779, #780, #781, #784, #785, #786, #787, #788, #796, #797, #798, #804, #807, #808, #809, #810, #820, #821, #822, #824, #825, #826, #827, #829, #830, #831, #832, #833, #839, #845, #846, #848, #851, #852, #854, #855, #860, #861, #868, #871, #872, #875, #876, #877, #878, #882, #883, #884, #885, #887, #888, #891, #892, #893, #897, #905, #908, #914, #915, #916, #917, #918, #924, #925 | condizione ridondante × 81 |
| RHS=LOCATION, soglia 6 | #835 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #757 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1023 `LOCATION <- (ID<=1, LENGTH<=20, REL-L<=0, RIVER<=6) [RHS<=5]` | #937, #938, #940, #942, #943, #944, #949, #954, #956, #963, #964, #965, #971, #972, #985, #987, #989, #991, #994, #995, #998, #1000, #1006, #1013, #1014, #1015, #1017, #1018, #1020, #1024, #1025, #1027, #1028, #1030, #1031, #1032, #1033, #1034, #1038, #1047, #1048, #1050, #1052, #1054, #1056, #1058, #1061, #1062, #1063, #1066, #1067, #1068, #1069, #1071, #1072, #1073, #1077, #1078, #1079, #1080, #1081, #1085 | condizione ridondante × 58; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 5 | #962 `LOCATION <- (LENGTH<=10, RIVER<=6, SPAN<=5, T-OR-D<=6, TYPE<=6) [RHS<=5]` | #973, #1021 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #1064 `LOCATION <- (LENGTH<=20, PURPOSE<=6, RIVER<=6, SPAN<=5, T-OR-D<=6, TYPE<=6) [RHS<=5]` | #1001, #1043, #1070 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #1461 `PURPOSE <- (LANES<=0.6, LOCATION<=0, REL-L<=0) [RHS<=0]` | #1558, #1598, #1664, #1811 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1527 `PURPOSE <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, REL-L<=6) [RHS<=0]` | #1680, #1687 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #1588 `PURPOSE <- (ID<=1, LENGTH<=40, LOCATION<=5, MATERIAL<=2) [RHS<=0]` | #1555, #1596, #1693, #1799, #1824 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 0 | #1610 `PURPOSE <- (ERECTED<=6, LOCATION<=1, MATERIAL<=4, REL-L<=0, SPAN<=6, T-OR-D<=6, TYPE<=5) [RHS<=0]` | #1593 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1659 `PURPOSE <- (ID<=1, LANES<=0.6, LOCATION<=2, MATERIAL<=2, SPAN<=6, T-OR-D<=6) [RHS<=0]` | #1797 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #2228 `LANES <- (ERECTED<=2, LENGTH<=30, T-OR-D<=6) [RHS<=0]` | #2025, #2308, #2380 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2221 `LANES <- (CLEAR-G<=6, ERECTED<=5, LOCATION<=1, PURPOSE<=6, REL-L<=1, SPAN<=6) [RHS<=0]` | #2026, #2027, #2186, #2222, #2240, #2244, #2254 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #2050 `LANES <- (CLEAR-G<=6, ERECTED<=0, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=0]` | #2029, #2030, #2031, #2032, #2091, #2100, #2102, #2128, #2157, #2200, #2229, #2243, #2250, #2255, #2276, #2312, #2334, #2336, #2343, #2373, #2389, #2390 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2113 `LANES <- (CLEAR-G<=6, ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #2033, #2034, #2044, #2045, #2063, #2076, #2082, #2086, #2098, #2103, #2109, #2118, #2135, #2147, #2164, #2165, #2166, #2179, #2181, #2185, #2187, #2188, #2189, #2190, #2191, #2192, #2197, #2219, #2220, #2239, #2245, #2251, #2256, #2270, #2273, #2275, #2277, #2280, #2281, #2282, #2283, #2292, #2314, #2333, #2338, #2339, #2340, #2358, #2360, #2381 | condizione ridondante × 49; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2035 `LANES <- (ERECTED<=6, LENGTH<=20, SPAN<=5) [RHS<=0]` | #2065, #2125, #2202, #2233 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2037 `LANES <- (ERECTED<=5, LENGTH<=30, SPAN<=5) [RHS<=0]` | #2124, #2133, #2204, #2231, #2328, #2329 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2051 `LANES <- (CLEAR-G<=6, ERECTED<=6, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2040, #2066, #2131, #2291 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2054 `LANES <- (ERECTED<=6, LENGTH<=0, RIVER<=6) [RHS<=0]` | #2042, #2043, #2068, #2069, #2080, #2117, #2121, #2142, #2143, #2160, #2161, #2176, #2184, #2195, #2199, #2206, #2215, #2217, #2225, #2226, #2227, #2232, #2234, #2237, #2258, #2265, #2266, #2279, #2294, #2296, #2297, #2301, #2302, #2303, #2310, #2316, #2345, #2362 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #2074 `LANES <- (CLEAR-G<=6, ERECTED<=0, LOCATION<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #2046, #2062, #2072, #2073, #2075, #2081, #2083, #2101, #2119, #2129, #2146, #2163, #2167, #2168, #2173, #2178, #2198, #2210, #2238, #2246, #2252, #2259, #2262, #2269, #2307, #2313, #2335, #2342, #2357, #2359 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2052 `LANES <- (ERECTED<=3, LENGTH<=30, RIVER<=6) [RHS<=0]` | #2056, #2057, #2085, #2092, #2093, #2108, #2110, #2111, #2112, #2123, #2150, #2175, #2182, #2194, #2196, #2205, #2214, #2218, #2224, #2235, #2236, #2263, #2264, #2278, #2288, #2290, #2305, #2309, #2311, #2348, #2351, #2370, #2372, #2378, #2385 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #2061 `LANES <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6, RIVER<=6) [RHS<=0]` | #2141, #2180, #2213, #2216, #2349, #2353, #2386 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #2105 `LANES <- (LENGTH<=40, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #2120, #2293, #2304, #2346, #2352, #2371 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2388 `LANES <- (ERECTED<=3, LENGTH<=10) [RHS<=0]` | #2107, #2155, #2183, #2207 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #2169 `LANES <- (CLEAR-G<=6, ERECTED<=0, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=0]` | #2115, #2284, #2285, #2326, #2356 | condizione ridondante × 5 |
| RHS=LANES, soglia 0 | #2260 `LANES <- (CLEAR-G<=6, ERECTED<=6, LOCATION<=1, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #2126, #2148, #2201, #2261, #2286, #2287, #2354, #2374, #2382 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LANES, soglia 0 | #2132 `LANES <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LOCATION<=6, TYPE<=6) [RHS<=0]` | #2249, #2355 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #2341 `LANES <- (CLEAR-G<=6, ERECTED<=3, LOCATION<=1, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #2193, #2211, #2241, #2253, #2289, #2361 | condizione ridondante × 6 |
| RHS=LANES, soglia 0 | #2272 `LANES <- (CLEAR-G<=6, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #2369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2392 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #2391, #2420, #2462, #2491, #2508, #2527, #2545, #2562, #2567, #2605, #2636, #2648, #2667, #2668, #2669, #2670, #2683, #2684, #2690, #2718, #2736, #2738, #2773, #2774, #2777, #2778, #2787, #2819, #2821, #2825 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #2393 `CLEAR-G <- (LENGTH<=60, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2413, #2436, #2519, #2552, #2560, #2596, #2681, #2742, #2792, #2837 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2394 `CLEAR-G <- (LENGTH<=40, LOCATION<=6, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2396, #2414, #2418, #2419, #2437, #2439, #2457, #2481, #2482, #2485, #2506, #2521, #2550, #2553, #2561, #2564, #2577, #2604, #2609, #2627, #2675, #2682, #2686, #2687, #2723, #2732, #2733, #2734, #2743, #2744, #2746, #2748, #2754, #2767, #2771, #2791 | condizione ridondante × 32; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2395 `CLEAR-G <- (LENGTH<=10, LOCATION<=6, MATERIAL<=4, TYPE<=6) [RHS<=0]` | #2426, #2678 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2840 `CLEAR-G <- (ERECTED<=0, LENGTH<=30) [RHS<=0]` | #2397, #2404, #2410, #2427, #2501, #2556, #2610, #2672, #2719, #2740, #2795, #2808 | condizione ridondante × 12 |
| RHS=CLEAR-G, soglia 0 | #2401 `CLEAR-G <- (ID<=1, LENGTH<=40, RIVER<=6, SPAN<=5) [RHS<=0]` | #2398, #2440, #2467, #2509, #2525, #2528, #2529, #2558, #2559, #2580, #2593, #2646, #2650, #2654, #2655, #2656, #2659, #2677, #2710, #2822, #2833 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=CLEAR-G, soglia 0 | #2758 `CLEAR-G <- (ID<=1, LENGTH<=50, MATERIAL<=4, RIVER<=1) [RHS<=0]` | #2399, #2445, #2483, #2502, #2537, #2641, #2759 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2517 `CLEAR-G <- (ID<=1, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #2400, #2433, #2486, #2524, #2534, #2548, #2623, #2624, #2728, #2816 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2406 `CLEAR-G <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=0]` | #2459, #2518, #2535, #2586, #2805 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #2622 `CLEAR-G <- (ERECTED<=6, LENGTH<=40, TYPE<=5) [RHS<=0]` | #2411, #2425, #2463, #2464, #2468, #2484, #2512, #2530, #2565, #2611, #2644, #2653, #2662, #2714, #2776, #2781, #2801, #2803 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2415 `CLEAR-G <- (ERECTED<=5, LENGTH<=60, RIVER<=1) [RHS<=0]` | #2416, #2428, #2566, #2661, #2761 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2417 `CLEAR-G <- (ERECTED<=6, LENGTH<=40, RIVER<=6) [RHS<=0]` | #2522, #2573, #2574, #2621, #2651, #2698, #2699, #2700, #2701, #2731, #2798, #2802 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #2422 `CLEAR-G <- (LANES<=0.6, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #2432, #2443, #2444, #2469, #2497, #2498, #2499, #2500, #2526, #2554, #2576, #2595, #2619, #2688, #2704 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2631 `CLEAR-G <- (LENGTH<=10, LOCATION<=6, MATERIAL<=2) [RHS<=0]` | #2429, #2488, #2490, #2579, #2598, #2755, #2796 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #2563 `CLEAR-G <- (LENGTH<=60, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #2430 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2450 `CLEAR-G <- (LENGTH<=0, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #2431, #2492, #2571, #2599, #2606, #2645, #2782, #2820 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2504 `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, REL-L<=1, RIVER<=6) [RHS<=0]` | #2434, #2546, #2594, #2626, #2726, #2770 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2472 `CLEAR-G <- (LENGTH<=30, MATERIAL<=4, RIVER<=1, TYPE<=5) [RHS<=0]` | #2435, #2455, #2514, #2551, #2597, #2711, #2800 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #2649 `CLEAR-G <- (ID<=1, LOCATION<=0, TYPE<=3) [RHS<=0]` | #2441, #2448, #2578, #2832 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #2442 `CLEAR-G <- (LANES<=0.6, LENGTH<=0, MATERIAL<=4) [RHS<=0]` | #2601 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2511 `CLEAR-G <- (ID<=2, LENGTH<=20, MATERIAL<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #2446, #2557, #2608, #2715, #2717, #2824 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #2449 `CLEAR-G <- (ERECTED<=3, ID<=1, LANES<=0.6, LOCATION<=1) [RHS<=0]` | #2458, #2496, #2575, #2638, #2702, #2735, #2739, #2745 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2724 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #2451, #2471, #2625, #2757, #2769 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #2725 `CLEAR-G <- (LENGTH<=0, MATERIAL<=2, RIVER<=6) [RHS<=0]` | #2452, #2836 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2453 `CLEAR-G <- (LENGTH<=20, PURPOSE<=6, REL-L<=0, RIVER<=6) [RHS<=0]` | #2516, #2713, #2730 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2503 `CLEAR-G <- (LENGTH<=60, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #2454, #2461, #2494, #2588, #2590, #2810, #2813 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #2568 `CLEAR-G <- (LENGTH<=30, LOCATION<=6, MATERIAL<=2, T-OR-D<=6) [RHS<=0]` | #2460, #2647, #2691, #2752, #2753 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #2600 `CLEAR-G <- (LENGTH<=60, LOCATION<=1, REL-L<=0) [RHS<=0]` | #2475, #2532, #2549, #2630, #2671, #2709, #2720, #2772, #2775, #2783, #2818 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #2799 `CLEAR-G <- (ID<=1, LENGTH<=60, REL-L<=0, TYPE<=3) [RHS<=0]` | #2476, #2477, #2533, #2612, #2633 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #2569 `CLEAR-G <- (LENGTH<=60, LOCATION<=2, MATERIAL<=4, T-OR-D<=6) [RHS<=0]` | #2480, #2539, #2674, #2789 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #2639 `CLEAR-G <- (LENGTH<=60, LOCATION<=6, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #2495, #2538, #2666, #2676, #2790, #2842 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #2705 `CLEAR-G <- (ERECTED<=6, LANES<=0.6, LOCATION<=1, T-OR-D<=6) [RHS<=0]` | #2505, #2547, #2555, #2589, #2591, #2618, #2663, #2689, #2716, #2750, #2751, #2812 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #2570 `CLEAR-G <- (LENGTH<=30, LOCATION<=3, MATERIAL<=4, T-OR-D<=6) [RHS<=0]` | #2513, #2685, #2703 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #2520 `CLEAR-G <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, REL-L<=6, TYPE<=4) [RHS<=0]` | #2607, #2707, #2722 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2572 `CLEAR-G <- (ERECTED<=3, LENGTH<=60, LOCATION<=6) [RHS<=0]` | #2523, #2809 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2583 `CLEAR-G <- (LOCATION<=0, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #2536 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2592 `CLEAR-G <- (ERECTED<=6, LANES<=0.6, LENGTH<=60, LOCATION<=6) [RHS<=0]` | #2540, #2541, #2544, #2694, #2697 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #2543 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, RIVER<=6, T-OR-D<=6, TYPE<=4) [RHS<=0]` | #2747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2584 `CLEAR-G <- (ID<=2, LENGTH<=20, PURPOSE<=6, SPAN<=3, TYPE<=3) [RHS<=0]` | #2779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2637 `CLEAR-G <- (LANES<=0.6, LENGTH<=20, RIVER<=6, SPAN<=5, TYPE<=6) [RHS<=0]` | #2587, #2695, #2814 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2614 `CLEAR-G <- (LENGTH<=60, LOCATION<=6, REL-L<=0, TYPE<=4) [RHS<=0]` | #2613, #2712, #2729, #2762 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2615 `CLEAR-G <- (LENGTH<=60, LOCATION<=2, REL-L<=0, TYPE<=6) [RHS<=0]` | #2616, #2642, #2680, #2768, #2834 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2620 `CLEAR-G <- (ERECTED<=3, LENGTH<=60, TYPE<=5) [RHS<=0]` | #2679, #2797, #2838 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #2632 `CLEAR-G <- (LENGTH<=10, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #2634, #2835 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2640 `CLEAR-G <- (LENGTH<=60, LOCATION<=3, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #2760 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2665 `CLEAR-G <- (LENGTH<=60, LOCATION<=3, MATERIAL<=4, PURPOSE<=6, T-OR-D<=6) [RHS<=0]` | #2793, #2807 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2693 `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, RIVER<=6, T-OR-D<=6) [RHS<=0]` | #2696 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2764 `CLEAR-G <- (LENGTH<=50, REL-L<=0, RIVER<=6, TYPE<=5) [RHS<=0]` | #2706, #2708 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2780 `CLEAR-G <- (LENGTH<=50, REL-L<=1, RIVER<=6, SPAN<=3, TYPE<=5) [RHS<=0]` | #2786, #2788 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2856 `T-OR-D <- (LENGTH<=10, LOCATION<=5, TYPE<=5) [RHS<=0]` | #2845, #2854, #2872, #2886, #2904, #2970, #2980, #3020, #3021, #3040, #3147, #3163, #3184, #3194, #3220, #3222 | condizione ridondante × 15; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #3209 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=4) [RHS<=0]` | #2846, #2860, #2974, #3071, #3218 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #2847 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=6) [RHS<=0]` | #3216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2848 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #3198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3224 `T-OR-D <- (ERECTED<=6, LENGTH<=10) [RHS<=0]` | #2851, #2863, #2868, #2875, #2876, #2900, #2901, #2912, #2914, #2915, #2916, #2926, #2927, #2928, #2929, #2933, #2934, #2942, #2952, #2962, #2971, #2975, #2978, #2979, #2987, #2997, #3006, #3007, #3012, #3047, #3049, #3082, #3083, #3086, #3091, #3096, #3112, #3126, #3127, #3128, #3133, #3134, #3167, #3190, #3192, #3203, #3219 | condizione ridondante × 47 |
| RHS=T-OR-D, soglia 0 | #2852 `T-OR-D <- (LANES<=0.6, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #3139, #3168 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2853 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=6) [RHS<=0]` | #2989, #3153, #3158 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #2855 `T-OR-D <- (LENGTH<=0, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2985, #3060 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2859 `T-OR-D <- (LANES<=0.6, LENGTH<=20, PURPOSE<=6, RIVER<=6, SPAN<=5) [RHS<=0]` | #3029 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2943 `T-OR-D <- (ID<=1, LANES<=0.6, LENGTH<=60, RIVER<=6) [RHS<=0]` | #2870, #3135, #3149 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2984 `T-OR-D <- (LENGTH<=40, RIVER<=1, TYPE<=4) [RHS<=0]` | #2874, #2918, #2998, #2999, #3026, #3027, #3054, #3055, #3072, #3075, #3085, #3120, #3138, #3155 | condizione ridondante × 14 |
| RHS=T-OR-D, soglia 0 | #2878 `T-OR-D <- (CLEAR-G<=6, LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2891, #3129, #3185 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2879 `T-OR-D <- (ID<=2, LENGTH<=30, SPAN<=5, TYPE<=4) [RHS<=0]` | #3014, #3204 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #3099 `T-OR-D <- (ID<=1, LENGTH<=30, SPAN<=5) [RHS<=0]` | #2883, #2925, #3205 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #2892 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #2884 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3217 `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #2885, #2899, #2938, #2940, #3022, #3095, #3148 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #2889 `T-OR-D <- (ID<=1, LANES<=0.6, LENGTH<=60, SPAN<=5, TYPE<=5) [RHS<=0]` | #3039, #3105 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2898 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=0) [RHS<=0]` | #2910, #2911, #3066, #3079, #3157, #3208 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3062 `T-OR-D <- (LANES<=0.6, LENGTH<=60, LOCATION<=2, SPAN<=5) [RHS<=0]` | #2913, #3028 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2991 `T-OR-D <- (ID<=1, LANES<=0.6, LENGTH<=50, REL-L<=0) [RHS<=0]` | #2923, #2992, #3068 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2939 `T-OR-D <- (LENGTH<=40, LOCATION<=0) [RHS<=0]` | #2941, #2995, #3081, #3183, #3193 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #3045 `T-OR-D <- (CLEAR-G<=6, ID<=1, LENGTH<=40, LOCATION<=6) [RHS<=0]` | #2944, #3164 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2996 `T-OR-D <- (LANES<=0.6, LENGTH<=10, LOCATION<=4) [RHS<=0]` | #2945, #3113, #3114, #3199, #3200 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #2946 `T-OR-D <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #3034, #3211 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2993 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #2953 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3213 `T-OR-D <- (CLEAR-G<=6, LENGTH<=20, TYPE<=4) [RHS<=0]` | #2955, #2994, #3030, #3154, #3214 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3124 `T-OR-D <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #2958, #2961, #3013, #3090, #3207 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3064 `T-OR-D <- (LENGTH<=40, LOCATION<=2, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #2960 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2969 `T-OR-D <- (LENGTH<=0, TYPE<=4) [RHS<=0]` | #3197 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3166 `T-OR-D <- (ERECTED<=6, LENGTH<=60, REL-L<=0) [RHS<=0]` | #3002, #3065, #3107, #3201 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #3009 `T-OR-D <- (LENGTH<=10, LOCATION<=4, SPAN<=5) [RHS<=0]` | #3057, #3063, #3165, #3174 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3116 `T-OR-D <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=50, TYPE<=4) [RHS<=0]` | #3035, #3215 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3118 `T-OR-D <- (LANES<=0.6, LENGTH<=60, REL-L<=1, TYPE<=4) [RHS<=0]` | #3084, #3100, #3119 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3206 `T-OR-D <- (LENGTH<=40, LOCATION<=4, REL-L<=1, SPAN<=5) [RHS<=0]` | #3104, #3106, #3173 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #3221 `T-OR-D <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, TYPE<=5) [RHS<=0]` | #3130, #3162 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3245 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60) [RHS<=3]` | #3347 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3246 `MATERIAL <- (ID<=1, LENGTH<=60, LOCATION<=6, REL-L<=0) [RHS<=3]` | #3266, #3314, #3360 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3353 `MATERIAL <- (ID<=1, LOCATION<=0, REL-L<=0) [RHS<=3]` | #3247, #3292, #3342 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #3275 `MATERIAL <- (LANES<=0.6, LOCATION<=2, PURPOSE<=6, REL-L<=0, RIVER<=6, SPAN<=3) [RHS<=3]` | #3249, #3335 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3252 `MATERIAL <- (CLEAR-G<=6, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #3270, #3348 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3254 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=6) [RHS<=3]` | #3259 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3255 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, SPAN<=3) [RHS<=3]` | #3287 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3260 `MATERIAL <- (LENGTH<=0, RIVER<=6, SPAN<=3, TYPE<=6) [RHS<=3]` | #3280, #3281, #3288, #3291, #3302, #3309, #3310, #3311, #3315, #3318, #3323, #3340 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 3 | #3261 `MATERIAL <- (LENGTH<=20, LOCATION<=6, SPAN<=3, T-OR-D<=6, TYPE<=6) [RHS<=3]` | #3339 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3262 `MATERIAL <- (LENGTH<=40, LOCATION<=1, SPAN<=5, T-OR-D<=6, TYPE<=6) [RHS<=3]` | #3337 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3264 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #3286 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3363 `MATERIAL <- (ERECTED<=6, LENGTH<=20) [RHS<=3]` | #3268 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3271 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=60, PURPOSE<=6) [RHS<=3]` | #3290, #3297, #3331 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #3300 `MATERIAL <- (ERECTED<=6, LANES<=0.6, LENGTH<=60) [RHS<=3]` | #3272, #3308, #3312, #3358 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #3274 `MATERIAL <- (CLEAR-G<=6, LENGTH<=40, PURPOSE<=6, REL-L<=6, TYPE<=6) [RHS<=3]` | #3277, #3305, #3344 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #3276 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #3304, #3338 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3278 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, SPAN<=5) [RHS<=3]` | #3354 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3279 `MATERIAL <- (LENGTH<=20, REL-L<=0, RIVER<=6) [RHS<=3]` | #3330, #3352 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3361 `MATERIAL <- (CLEAR-G<=6, LOCATION<=0, REL-L<=0, SPAN<=5, T-OR-D<=6) [RHS<=3]` | #3282 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3295 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=3) [RHS<=3]` | #3283, #3284, #3341 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #3285 `MATERIAL <- (LENGTH<=50, REL-L<=0, RIVER<=6, SPAN<=5, T-OR-D<=6, TYPE<=6) [RHS<=3]` | #3336 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3296 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, REL-L<=0, SPAN<=5) [RHS<=3]` | #3327, #3329 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3343 `MATERIAL <- (CLEAR-G<=6, LENGTH<=50, PURPOSE<=6, REL-L<=6, SPAN<=3) [RHS<=3]` | #3303, #3321 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3349 `MATERIAL <- (CLEAR-G<=6, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=3, TYPE<=6) [RHS<=3]` | #3307 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3319 `MATERIAL <- (CLEAR-G<=6, LENGTH<=30, PURPOSE<=6, TYPE<=6) [RHS<=3]` | #3326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3332 `MATERIAL <- (ERECTED<=4, LENGTH<=60, REL-L<=0) [RHS<=3]` | #3333, #3334, #3350, #3357 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3369 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #3522 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3370 `MATERIAL <- (ID<=1, LENGTH<=60, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #3394, #3403, #3430, #3459, #3482, #3502, #3571, #3573, #3587, #3588, #3613, #3623 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3371 `MATERIAL <- (ERECTED<=1, LENGTH<=60, SPAN<=3) [RHS<=0]` | #3384, #3470, #3496, #3546, #3643 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3373 `MATERIAL <- (LENGTH<=60, LOCATION<=0, TYPE<=4) [RHS<=0]` | #3404, #3411, #3433, #3436, #3447, #3449, #3525, #3528, #3534, #3572, #3624, #3678 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #3374 `MATERIAL <- (LENGTH<=40, LOCATION<=1, TYPE<=4) [RHS<=0]` | #3539, #3649 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3375 `MATERIAL <- (LENGTH<=20, LOCATION<=2, TYPE<=4) [RHS<=0]` | #3379, #3380, #3382, #3388, #3399, #3417, #3419, #3428, #3429, #3432, #3446, #3450, #3452, #3454, #3456, #3457, #3461, #3477, #3481, #3494, #3498, #3499, #3507, #3518, #3523, #3524, #3532, #3535, #3538, #3554, #3558, #3560, #3566, #3574, #3576, #3590, #3594, #3610, #3614, #3651, #3660, #3664 | condizione ridondante × 39; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #3559 `MATERIAL <- (CLEAR-G<=6, LOCATION<=0, REL-L<=0, TYPE<=4) [RHS<=0]` | #3377, #3378, #3552, #3665 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #3383 `MATERIAL <- (ERECTED<=3, LENGTH<=30, RIVER<=6) [RHS<=0]` | #3381, #3386, #3398, #3410, #3412, #3414, #3415, #3416, #3420, #3422, #3424, #3431, #3437, #3466, #3492, #3609, #3644, #3654, #3681 | condizione ridondante × 19 |
| RHS=MATERIAL, soglia 0 | #3533 `MATERIAL <- (LENGTH<=20, RIVER<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #3385, #3521 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3519 `MATERIAL <- (ERECTED<=6, LANES<=0.6, LENGTH<=60, LOCATION<=6) [RHS<=0]` | #3387, #3598, #3676 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #3392 `MATERIAL <- (LENGTH<=20, RIVER<=6, SPAN<=3, T-OR-D<=6, TYPE<=5) [RHS<=0]` | #3526 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3418 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3393, #3408, #3444, #3467, #3491, #3493, #3500, #3548, #3549, #3563, #3589, #3659 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3657 `MATERIAL <- (ID<=1, LENGTH<=60, REL-L<=0, TYPE<=3) [RHS<=0]` | #3395, #3441, #3448, #3511 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #3512 `MATERIAL <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=0]` | #3396, #3478, #3514, #3557, #3673 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #3647 `MATERIAL <- (LENGTH<=60, LOCATION<=2, REL-L<=1, SPAN<=5, T-OR-D<=6, TYPE<=5) [RHS<=0]` | #3397, #3442 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3402 `MATERIAL <- (ID<=1, LENGTH<=30, SPAN<=5, TYPE<=3) [RHS<=0]` | #3620, #3671, #3675 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3406 `MATERIAL <- (ID<=1, LANES<=0.6, LENGTH<=60, SPAN<=5, TYPE<=3) [RHS<=0]` | #3520, #3527, #3556 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3407 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=2, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #3582, #3583, #3637, #3672 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #3413 `MATERIAL <- (ERECTED<=1, LOCATION<=6, REL-L<=0, SPAN<=5) [RHS<=0]` | #3537, #3655 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3423 `MATERIAL <- (LENGTH<=50, REL-L<=0, RIVER<=6, SPAN<=5, T-OR-D<=6, TYPE<=5) [RHS<=0]` | #3648 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3543 `MATERIAL <- (ERECTED<=6, LENGTH<=0, TYPE<=6) [RHS<=0]` | #3434, #3485, #3545, #3553, #3568, #3617, #3619, #3662, #3663 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #3509 `MATERIAL <- (ERECTED<=3, LENGTH<=60, LOCATION<=6) [RHS<=0]` | #3435, #3439, #3486, #3569, #3577, #3586, #3596, #3618, #3653, #3679 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #3438 `MATERIAL <- (ERECTED<=6, LENGTH<=60, LOCATION<=1, TYPE<=5) [RHS<=0]` | #3541, #3595, #3650 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3453 `MATERIAL <- (LENGTH<=40, LOCATION<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #3458 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3455 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #3604, #3639 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3476 `MATERIAL <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, REL-L<=1, TYPE<=6) [RHS<=0]` | #3463, #3489, #3503, #3505, #3592 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3474 `MATERIAL <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, REL-L<=6, TYPE<=4) [RHS<=0]` | #3464, #3584 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3468 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=20, REL-L<=6, SPAN<=5) [RHS<=0]` | #3479, #3495, #3555 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #3469 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, REL-L<=1, SPAN<=5) [RHS<=0]` | #3473, #3506, #3513, #3564, #3579, #3599, #3607 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3480 `MATERIAL <- (LANES<=0.6, LENGTH<=20, REL-L<=0, RIVER<=6) [RHS<=0]` | #3597, #3601, #3627 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3483 `MATERIAL <- (LANES<=0.6, LENGTH<=60, REL-L<=6, SPAN<=5, TYPE<=3) [RHS<=0]` | #3580 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3570 `MATERIAL <- (ERECTED<=5, LENGTH<=30, REL-L<=6, SPAN<=5) [RHS<=0]` | #3484 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3674 `MATERIAL <- (LENGTH<=60, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=0]` | #3501, #3633, #3636, #3638, #3640 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #3575 `MATERIAL <- (ERECTED<=3, ID<=1, LENGTH<=60, LOCATION<=6) [RHS<=0]` | #3515, #3540, #3667 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #3682 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #3544, #3547, #3606 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #3562 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #3645 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3611 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, LOCATION<=4, TYPE<=5) [RHS<=0]` | #3680 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3621 `MATERIAL <- (LENGTH<=20, REL-L<=0, RIVER<=6, TYPE<=5) [RHS<=0]` | #3641 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3661 `MATERIAL <- (ERECTED<=6, LENGTH<=60, LOCATION<=6, SPAN<=5) [RHS<=0]` | #3622 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3634 `MATERIAL <- (LENGTH<=60, LOCATION<=2, REL-L<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #3635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3642 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #3658 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3689 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=3, MATERIAL<=2, PURPOSE<=6, REL-L<=6, RIVER<=6) [RHS<=6]` | #3790 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3708 `SPAN <- (LENGTH<=40, LOCATION<=6, REL-L<=0) [RHS<=6]` | #3691 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3693 `SPAN <- (ID<=1, LENGTH<=50, PURPOSE<=6) [RHS<=6]` | #3742 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3694 `SPAN <- (ERECTED<=0, LANES<=0.6, LOCATION<=6) [RHS<=6]` | #3702 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3773 `SPAN <- (ERECTED<=5, ID<=1, LANES<=0.6, LOCATION<=3, REL-L<=1) [RHS<=6]` | #3696, #3697, #3699, #3701, #3723, #3765, #3766, #3772, #3775, #3781, #3792, #3801, #3817 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #3804 `SPAN <- (ID<=1, LENGTH<=60, TYPE<=5) [RHS<=6]` | #3698 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3833 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=3, REL-L<=1) [RHS<=6]` | #3703, #3759, #3810, #3813, #3822, #3823, #3837, #3838, #3850 | condizione ridondante × 9 |
| RHS=SPAN, soglia 6 | #3704 `SPAN <- (CLEAR-G<=6, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #3715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3721 `SPAN <- (ERECTED<=2, ID<=1, LANES<=0.6, PURPOSE<=6, REL-L<=6, RIVER<=6) [RHS<=6]` | #3705 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3770 `SPAN <- (LENGTH<=60, LOCATION<=1) [RHS<=6]` | #3706, #3771, #3816, #3841 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3752 `SPAN <- (ERECTED<=1, LANES<=0.6, LOCATION<=4, T-OR-D<=6) [RHS<=6]` | #3709, #3710, #3717, #3726, #3727, #3746, #3764, #3812, #3818, #3819, #3832, #3840 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3849 `SPAN <- (ERECTED<=6, LENGTH<=60) [RHS<=6]` | #3719 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3720 `SPAN <- (ERECTED<=3, ID<=1, LANES<=0.6, PURPOSE<=6, REL-L<=1, RIVER<=6) [RHS<=6]` | #3802, #3820 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3844 `SPAN <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6) [RHS<=6]` | #3730 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3734 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #3794 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3743 `SPAN <- (ERECTED<=1, LOCATION<=5, PURPOSE<=3, REL-L<=0, T-OR-D<=6) [RHS<=6]` | #3737, #3776, #3843 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3744 `SPAN <- (ERECTED<=3, LOCATION<=3, PURPOSE<=3, REL-L<=0, T-OR-D<=6) [RHS<=6]` | #3778, #3807 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #3797 `SPAN <- (ERECTED<=2, ID<=1, LANES<=0.6, PURPOSE<=6, RIVER<=6, T-OR-D<=6) [RHS<=6]` | #3749, #3785 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3751 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=6]` | #3805 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3760 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=6, PURPOSE<=3, REL-L<=6, RIVER<=6) [RHS<=6]` | #3761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3795 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #3788 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3789 `SPAN <- (ERECTED<=0, LOCATION<=6, TYPE<=5) [RHS<=6]` | #3806 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3834 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=2, REL-L<=6) [RHS<=6]` | #3811 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3821 `SPAN <- (ERECTED<=1, LANES<=0.6, LOCATION<=5, PURPOSE<=6, REL-L<=6) [RHS<=6]` | #3824 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #3867 `SPAN <- (ERECTED<=1, ID<=1, LANES<=0.6, LOCATION<=4, MATERIAL<=4, REL-L<=6) [RHS<=0]` | #3872, #3877, #3896, #3920, #3925, #3926, #3971, #3974, #3983, #3993, #3995, #3996, #4011, #4054, #4081, #4082 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #3871 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=1, PURPOSE<=6, REL-L<=6, TYPE<=6) [RHS<=0]` | #3948, #3955, #3973 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #3912 `SPAN <- (ERECTED<=0, ID<=1, LANES<=0.6, RIVER<=6) [RHS<=0]` | #3878, #3933, #3934, #3935, #3944, #3965, #3997, #4009, #4079 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #3884 `SPAN <- (ERECTED<=1, ID<=1, LANES<=0.6, MATERIAL<=4, PURPOSE<=6, REL-L<=6, RIVER<=1) [RHS<=0]` | #3903, #3904, #4080 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #3950 `SPAN <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LOCATION<=6) [RHS<=0]` | #4065 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4088 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #4130, #4142 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4109 `REL-L <- (LANES<=0.6, LENGTH<=30, RIVER<=6, TYPE<=6) [RHS<=2]` | #4089, #4112, #4135, #4140, #4169, #4206, #4242 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #4091 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4159 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=6, SPAN<=6) [RHS<=2]` | #4093, #4096, #4225 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #4145 `REL-L <- (ID<=1, LANES<=0.6, MATERIAL<=4, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4094 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4098 `REL-L <- (ID<=1, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #4095, #4101, #4139, #4205, #4226, #4240 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4097 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6) [RHS<=2]` | #4129 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4199 `REL-L <- (ID<=1, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #4099, #4153, #4208, #4209 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4100 `REL-L <- (CLEAR-G<=6, LANES<=0.6, RIVER<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4122 `REL-L <- (CLEAR-G<=6, LENGTH<=10, SPAN<=5, TYPE<=6) [RHS<=2]` | #4102, #4165 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4103 `REL-L <- (LENGTH<=0, LOCATION<=6, TYPE<=6) [RHS<=2]` | #4210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4193 `REL-L <- (LENGTH<=60, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #4104, #4155, #4211, #4221 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4114 `REL-L <- (LANES<=0.6, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #4105, #4151, #4168 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #4106 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4177, #4197 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4176 `REL-L <- (ERECTED<=6, ID<=1, SPAN<=5, TYPE<=4) [RHS<=2]` | #4108 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4166 `REL-L <- (LENGTH<=60, LOCATION<=0) [RHS<=2]` | #4110, #4220 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4150 `REL-L <- (LENGTH<=10, MATERIAL<=2, SPAN<=5) [RHS<=2]` | #4115, #4131, #4132, #4173, #4213 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #4116 `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4128, #4198 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4123 `REL-L <- (CLEAR-G<=6, LENGTH<=20, SPAN<=5, TYPE<=5) [RHS<=2]` | #4195 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4124 `REL-L <- (ERECTED<=6, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4230 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #4125, #4179 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4126 `REL-L <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4192, #4236 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4133 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #4185, #4190 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4136 `REL-L <- (ERECTED<=6, MATERIAL<=4, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=2]` | #4137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4144 `REL-L <- (LANES<=0.6, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #4163, #4175 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4146 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #4162 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4156 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=6, T-OR-D<=6) [RHS<=2]` | #4239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4232 `REL-L <- (LENGTH<=30, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #4167, #4180, #4181, #4183 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #4249 `REL-L <- (LENGTH<=20, LOCATION<=6, TYPE<=4) [RHS<=1]` | #4244, #4250, #4271, #4290, #4291, #4292, #4303, #4304, #4318, #4322, #4337, #4361, #4387, #4395, #4457, #4460, #4461, #4473 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #4246 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, T-OR-D<=6, TYPE<=5) [RHS<=1]` | #4320, #4427 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #4278 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=6, SPAN<=6, TYPE<=5) [RHS<=1]` | #4248, #4276, #4280, #4312, #4313, #4314, #4333, #4334, #4343, #4371, #4391, #4392, #4404, #4417, #4418, #4428, #4430, #4465 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4251 `REL-L <- (LENGTH<=0, LOCATION<=6, TYPE<=5) [RHS<=1]` | #4262, #4323, #4396, #4464 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4284 `REL-L <- (ID<=1, LANES<=0.6, LOCATION<=0) [RHS<=1]` | #4253, #4270, #4328, #4345, #4358, #4388, #4449, #4471 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #4372 `REL-L <- (LENGTH<=0, LOCATION<=2, MATERIAL<=2) [RHS<=1]` | #4255, #4305, #4462, #4463 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #4283 `REL-L <- (ERECTED<=0, ID<=2, T-OR-D<=6, TYPE<=4) [RHS<=1]` | #4259, #4289, #4413 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4309 `REL-L <- (ERECTED<=0, ID<=2, SPAN<=5, TYPE<=4) [RHS<=1]` | #4438 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4348 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=1]` | #4338, #4419 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4346 `REL-L <- (ID<=1, LANES<=0.6, LOCATION<=1, TYPE<=4) [RHS<=1]` | #4386, #4398, #4450 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4367 `REL-L <- (LENGTH<=0, RIVER<=6, SPAN<=5, TYPE<=5) [RHS<=1]` | #4439 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4436 `REL-L <- (ERECTED<=6, LOCATION<=1, TYPE<=4) [RHS<=1]` | #4410, #4437 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #4483 `REL-L <- (LENGTH<=60, LOCATION<=0, TYPE<=4) [RHS<=0]` | #4474, #4475, #4480, #4484, #4485, #4518, #4519, #4536, #4537, #4538, #4573, #4591, #4598, #4669, #4670, #4681, #4774, #4820 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #4806 `REL-L <- (ID<=1, LENGTH<=20, LOCATION<=1) [RHS<=0]` | #4479, #4481, #4486, #4500, #4525, #4534, #4560, #4565, #4580, #4593, #4610, #4623, #4638, #4661, #4676, #4679, #4695, #4724, #4777, #4815 | condizione ridondante × 20 |
| RHS=REL-L, soglia 0 | #4563 `REL-L <- (LENGTH<=0, LOCATION<=6, SPAN<=3, TYPE<=5) [RHS<=0]` | #4482, #4498, #4515, #4549, #4592, #4643, #4652 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #4608 `REL-L <- (LENGTH<=0, LOCATION<=0, SPAN<=5) [RHS<=0]` | #4493, #4513, #4531, #4535, #4561, #4574, #4581, #4621, #4637, #4647, #4667, #4677, #4694, #4696, #4757, #4805, #4813 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4557 `REL-L <- (LENGTH<=20, LOCATION<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #4497, #4501, #4516, #4548, #4555, #4562, #4564, #4566, #4599, #4636, #4639, #4640, #4641, #4653, #4666, #4673, #4684, #4703, #4711, #4722, #4735, #4780, #4800 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #4514 `REL-L <- (ERECTED<=6, ID<=1, LANES<=0.6, LOCATION<=1, MATERIAL<=4, TYPE<=6) [RHS<=0]` | #4775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4572 `REL-L <- (LANES<=0.6, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #4556, #4744 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #4558 `REL-L <- (LENGTH<=20, LOCATION<=2, SPAN<=5, TYPE<=4) [RHS<=0]` | #4559, #4624, #4635, #4702, #4723, #4814 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4731 `REL-L <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #4567 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #4796 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #4616 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #4755 `REL-L <- (CLEAR-G<=6, LENGTH<=20, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #4619 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #4622 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #4736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4818 `REL-L <- (LANES<=0.6, LENGTH<=20, LOCATION<=4, TYPE<=5) [RHS<=0]` | #4665, #4730, #4747, #4748, #4758, #4772, #4773, #4819 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4809 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #4810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4971 `TYPE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, RIVER<=1, T-OR-D<=6) [RHS<=6]` | #4825 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4909 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #4829, #4842, #4890, #4969, #4974, #4993 | condizione ridondante × 6 |
| RHS=TYPE, soglia 6 | #4838 `TYPE <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=2) [RHS<=6]` | #4839, #4849, #4850, #4871, #4875, #4920, #4978 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4992 `TYPE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, REL-L<=1, RIVER<=1) [RHS<=6]` | #4845 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4932 `TYPE <- (ERECTED<=0, LANES<=0.6, REL-L<=0) [RHS<=6]` | #4855, #4859, #4891, #4899, #4912, #4958 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4881 `TYPE <- (ID<=1, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #4913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4887 `TYPE <- (ID<=1, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #4901, #4902, #4908, #4949, #4970, #4976, #4995 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #5001 `TYPE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, REL-L<=1, RIVER<=1, T-OR-D<=6) [RHS<=5]` | #5028 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #5047 `TYPE <- (CLEAR-G<=6, ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=5, REL-L<=1) [RHS<=5]` | #5014, #5036 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #5027 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0, RIVER<=6) [RHS<=5]` | #5042 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #5032 `TYPE <- (CLEAR-G<=6, ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=6) [RHS<=5]` | #5046 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #5160 `TYPE <- (ID<=2, LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0, RIVER<=6) [RHS<=0]` | #5267 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 3229 | `MATERIAL <- (T-OR-D<=6) [RHS<=5]` | 488 |
| 3233 | `MATERIAL <- (SPAN<=6) [RHS<=5]` | 574 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 74.86%; il minimo è 74.86%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5381 a 3842 regole riduce il termine quadratico di circa **2.0 volte** ((5381/3842)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 3441 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_42_2/soglia_6/rfd_potate_bridges_42_2_soglia_6.csv`
