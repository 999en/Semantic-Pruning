# Potatura semantica delle RFD — bridges_56_3, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_bridges.csv`
- Dataset: `bridges_56_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5381 |
| RFD dopo il pruning | 4058 |
| RFD rimosse | 1323 |
| Riduzione | 24.6% |
| Gruppi (RHS, soglia RHS) | 38 |
| Cluster totali | 4058 |
| Cluster con più di una RFD | 230 |
| Cluster da una sola RFD | 3828 |
| RFD con donor set vuoto (non fuse) | 3712 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.76x |

## Lettura del risultato

La riduzione è 24.6% (1323 regole su 5381). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 230 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=REL-L, soglia RHS=2. Cluster di 2 regole; rappresentante scelta: #4125 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4125 | `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | 3 | 9 | 0.0000 | 0.0000 | **rappresentante** |
| 4179 | `REL-L <- (CLEAR-G<=6, LENGTH<=30, PURPOSE<=6, TYPE<=5) [RHS<=2]` | 4 | 8 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #4179 ha 4 attributi LHS contro 3 di #4125, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=CLEAR-G, soglia RHS=0. Cluster di 58 regole; rappresentante scelta: #2614 `CLEAR-G <- (LENGTH<=60, LOCATION<=6, REL-L<=0, TYPE<=4) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 2469 | `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | 4 | 6 | 9.3667 | 0.2000 | sbilanciata (somma distanze 9.3667 contro 2.0000) |
| 2614 | `CLEAR-G <- (LENGTH<=60, LOCATION<=6, REL-L<=0, TYPE<=4) [RHS<=0]` | 4 | 4 | 2.0000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #2614 ha la somma di distanze minima (2.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #2469 (9.3667). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 6 | #774 `LOCATION <- (LENGTH<=40, MATERIAL<=2, PURPOSE<=6, REL-L<=6, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #748, #862, #886 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #750 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #787 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #835 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #757 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #782 `LOCATION <- (LANES<=0.6, LENGTH<=60, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #783, #826, #852, #863, #896 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #834 `LOCATION <- (LENGTH<=20, PURPOSE<=6, REL-L<=6, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #811, #847 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1038 `LOCATION <- (CLEAR-G<=6, LENGTH<=30, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=5]` | #938, #1027 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 5 | #1049 `LOCATION <- (LANES<=0.6, LENGTH<=20, REL-L<=1, RIVER<=6) [RHS<=5]` | #1013 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #1380 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #1382, #1383, #1384, #1385, #1386, #1388, #1389, #1390, #1391, #1392, #1393, #1394, #1395, #1396, #1397, #1401, #1403, #1404, #1407, #1408, #1409, #1411 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=PURPOSE, soglia 4 | #1413 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #1414, #1415, #1417, #1418, #1419, #1420, #1421, #1422, #1423, #1424, #1425, #1426, #1427, #1429, #1431, #1433, #1434, #1435, #1436, #1437, #1438, #1440, #1441 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 0 | #1460 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=6, TYPE<=5) [RHS<=0]` | #1442, #1445, #1454, #1455, #1471, #1472, #1473, #1474, #1475, #1476, #1477, #1478, #1479, #1481, #1482, #1483, #1485, #1486, #1492, #1493, #1494, #1497, #1499, #1504, #1509, #1510, #1515, #1516, #1545, #1551, #1604, #1633, #1635, #1636, #1637, #1641, #1642, #1644, #1645, #1657, #1662, #1671, #1672, #1673, #1681, #1684, #1689, #1691, #1692, #1695, #1707, #1709, #1716, #1717, #1726, #1727, #1728, #1730, #1731, #1739, #1740, #1746, #1752, #1757, #1759, #1760, #1761, #1769, #1793, #1794, #1795, #1796, #1809, #1823, #1829, #1833, #1840 | condizione ridondante × 65; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=PURPOSE, soglia 0 | #1456 `PURPOSE <- (ERECTED<=0, LANES<=0.6, REL-L<=0, T-OR-D<=6) [RHS<=0]` | #1466, #1480, #1487, #1595, #1601, #1608, #1638, #1665, #1676, #1741, #1783 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 0 | #1817 `PURPOSE <- (ERECTED<=0, LANES<=0.6, MATERIAL<=4, REL-L<=6, TYPE<=5) [RHS<=0]` | #1754, #1763, #1828, #1830, #1839, #1841 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=LENGTH, soglia 50 | #1845 `LENGTH <- (ID<=1, LOCATION<=0, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=50]` | #1842, #1843, #1844, #1847, #1848, #1849, #1850, #1851, #1852 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2051 `LANES <- (CLEAR-G<=6, ERECTED<=6, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2040, #2066, #2131, #2291, #2367 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #2272 `LANES <- (CLEAR-G<=6, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #2369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2392 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #2391, #2395, #2419, #2462, #2471, #2589, #2668, #2738 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2393 `CLEAR-G <- (LENGTH<=60, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2397, #2413, #2436, #2519, #2520, #2552, #2560, #2596, #2616, #2665, #2674, #2681, #2722, #2747, #2792, #2818 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2394 `CLEAR-G <- (LENGTH<=40, LOCATION<=6, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2396, #2435, #2460, #2472, #2544, #2568, #2675, #2676, #2694, #2697, #2748, #2761 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=CLEAR-G, soglia 0 | #2657 `CLEAR-G <- (ID<=1, LENGTH<=60, LOCATION<=3, TYPE<=5) [RHS<=0]` | #2398, #2399, #2433, #2440, #2466, #2476, #2477, #2479, #2486, #2502, #2507, #2524, #2533, #2534, #2537, #2603, #2612, #2623, #2624, #2633, #2646, #2650, #2673, #2784, #2799, #2816 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2406 `CLEAR-G <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=0]` | #2473, #2475, #2557, #2794, #2835, #2836, #2837 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #2453 `CLEAR-G <- (LENGTH<=20, PURPOSE<=6, REL-L<=0, RIVER<=6) [RHS<=0]` | #2414, #2426, #2429, #2443, #2488, #2511, #2555, #2579, #2598, #2678, #2703, #2743, #2779, #2824 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2415 `CLEAR-G <- (ERECTED<=5, LENGTH<=60, RIVER<=1) [RHS<=0]` | #2416, #2417, #2468, #2529, #2530, #2566, #2573, #2574, #2582, #2600, #2621, #2628, #2651, #2655, #2656, #2659, #2699, #2700, #2701 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=CLEAR-G, soglia 0 | #2613 `CLEAR-G <- (LENGTH<=50, LOCATION<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #2418, #2439, #2481, #2588, #2706 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #2491 `CLEAR-G <- (LENGTH<=40, LOCATION<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #2420, #2425, #2495, #2513, #2523, #2605, #2636, #2691, #2718, #2809 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2422 `CLEAR-G <- (LANES<=0.6, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #2446, #2541, #2812 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #2614 `CLEAR-G <- (LENGTH<=60, LOCATION<=6, REL-L<=0, TYPE<=4) [RHS<=0]` | #2427, #2432, #2437, #2444, #2454, #2457, #2459, #2469, #2482, #2498, #2499, #2500, #2506, #2514, #2521, #2526, #2540, #2543, #2550, #2551, #2553, #2554, #2564, #2576, #2577, #2586, #2590, #2591, #2595, #2597, #2618, #2619, #2663, #2682, #2688, #2689, #2704, #2708, #2711, #2712, #2716, #2723, #2729, #2732, #2734, #2746, #2751, #2752, #2754, #2760, #2762, #2764, #2767, #2791, #2800, #2807, #2813 | condizione ridondante × 54; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #2572 `CLEAR-G <- (ERECTED<=3, LENGTH<=60, LOCATION<=6) [RHS<=0]` | #2428, #2465, #2467, #2525, #2592, #2602, #2620, #2622, #2654, #2658, #2661, #2662, #2698, #2741 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2563 `CLEAR-G <- (LENGTH<=60, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #2430, #2463, #2494, #2508, #2527, #2545, #2639, #2670, #2686, #2690, #2753, #2773, #2777, #2790, #2810, #2842 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2631 `CLEAR-G <- (LENGTH<=10, LOCATION<=6, MATERIAL<=2) [RHS<=0]` | #2434, #2451, #2497, #2516, #2561, #2565, #2594, #2611, #2625, #2626, #2627, #2634, #2666, #2685, #2724, #2726, #2730, #2733, #2750, #2755, #2757, #2771, #2796 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2442 `CLEAR-G <- (LANES<=0.6, LENGTH<=0, MATERIAL<=4) [RHS<=0]` | #2531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2449 `CLEAR-G <- (ERECTED<=3, ID<=1, LANES<=0.6, LOCATION<=1) [RHS<=0]` | #2458, #2496, #2575, #2638, #2642, #2702, #2705, #2735, #2739 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #2490 `CLEAR-G <- (LENGTH<=10, LOCATION<=5, SPAN<=3, TYPE<=6) [RHS<=0]` | #2455, #2504, #2505, #2538, #2546, #2547, #2562, #2584, #2587, #2608, #2637, #2647, #2713, #2715, #2717, #2721, #2736, #2814 | condizione ridondante × 16; sbilanciata × 2 |
| RHS=CLEAR-G, soglia 0 | #2819 `CLEAR-G <- (LENGTH<=60, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=0]` | #2461, #2539, #2567, #2648, #2667, #2669, #2683, #2684, #2687, #2774, #2778, #2780, #2786, #2788, #2821, #2825 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2569 `CLEAR-G <- (LENGTH<=60, LOCATION<=2, MATERIAL<=4, T-OR-D<=6) [RHS<=0]` | #2480, #2607, #2610, #2615, #2742 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2485 `CLEAR-G <- (LENGTH<=60, LOCATION<=6, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #2503, #2744, #2793 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2601 `CLEAR-G <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #2493, #2660 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2517 `CLEAR-G <- (ID<=1, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #2641 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2528 `CLEAR-G <- (ID<=1, LENGTH<=60, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #2548, #2558, #2559, #2581, #2830 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2549 `CLEAR-G <- (LANES<=0.6, LOCATION<=1, MATERIAL<=4, REL-L<=6, TYPE<=5) [RHS<=0]` | #2805 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2632 `CLEAR-G <- (LENGTH<=10, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #2570, #2731 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2630 `CLEAR-G <- (LENGTH<=60, LOCATION<=1, MATERIAL<=4) [RHS<=0]` | #2710, #2728, #2781, #2782, #2827 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2640 `CLEAR-G <- (LENGTH<=60, LOCATION<=3, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #2775, #2776 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2671 `CLEAR-G <- (LANES<=0.6, LOCATION<=1, REL-L<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #2672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2763 `CLEAR-G <- (LENGTH<=20, REL-L<=0, RIVER<=6, TYPE<=6) [RHS<=0]` | #2692, #2707, #2787 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #2693 `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, RIVER<=6, T-OR-D<=6) [RHS<=0]` | #2696, #2769, #2770 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #2758 `CLEAR-G <- (ID<=1, LENGTH<=50, MATERIAL<=4, RIVER<=1) [RHS<=0]` | #2695 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2843 `T-OR-D <- (CLEAR-G<=6, ID<=1, LANES<=0.6, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #2953, #3038, #3089 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #2854 `T-OR-D <- (LENGTH<=40, LOCATION<=6, TYPE<=4) [RHS<=0]` | #2845, #2878 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2848 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #3009, #3034, #3065, #3206 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #3099 `T-OR-D <- (ID<=1, LENGTH<=30, SPAN<=5) [RHS<=0]` | #2852, #2883, #2925, #2944, #3205 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #2857 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=4, PURPOSE<=6, REL-L<=6, TYPE<=5) [RHS<=0]` | #2858, #2935, #2936, #3074 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2995 `T-OR-D <- (LANES<=0.6, LENGTH<=60, LOCATION<=1) [RHS<=0]` | #2860, #2941, #2943, #3114, #3199 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #2966 `T-OR-D <- (ERECTED<=0, ID<=1, LOCATION<=4) [RHS<=0]` | #2864, #2921, #3180, #3181, #3189 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #3097 `T-OR-D <- (ERECTED<=0, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #2866 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2870 `T-OR-D <- (ID<=1, LANES<=0.6, PURPOSE<=6, REL-L<=1, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=0]` | #3105 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2892 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #2884, #2991, #2992 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #2887 `T-OR-D <- (CLEAR-G<=6, ERECTED<=2, LANES<=0.6, LOCATION<=4, REL-L<=1) [RHS<=0]` | #2888, #2895 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2946 `T-OR-D <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #2891, #3113, #3200, #3211 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2902 `T-OR-D <- (CLEAR-G<=6, ERECTED<=0, LANES<=0.6, LOCATION<=2) [RHS<=0]` | #2893, #2896, #3017, #3121, #3136, #3137 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #2898 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=0) [RHS<=0]` | #3210 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2968 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=1) [RHS<=0]` | #2903, #3182, #3187, #3188 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #2910 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #3157 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2918 `T-OR-D <- (LENGTH<=40, MATERIAL<=4, RIVER<=1, TYPE<=5) [RHS<=0]` | #2963, #3050, #3155, #3185, #3204 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #2920 `T-OR-D <- (CLEAR-G<=6, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #3195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2969 `T-OR-D <- (LENGTH<=0, TYPE<=4) [RHS<=0]` | #2955, #2994, #3030, #3117, #3154, #3213 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #3085 `T-OR-D <- (LANES<=0.6, LENGTH<=50, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #2981, #3100, #3108, #3118, #3119 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #3116 `T-OR-D <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=50, TYPE<=4) [RHS<=0]` | #3035, #3215 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3060 `T-OR-D <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, SPAN<=6) [RHS<=0]` | #3081 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3198 `T-OR-D <- (LANES<=0.6, LENGTH<=0) [RHS<=0]` | #3214 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #3229 `MATERIAL <- (T-OR-D<=6) [RHS<=5]` | #3233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3245 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60) [RHS<=3]` | #3279, #3330 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3255 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, SPAN<=3) [RHS<=3]` | #3287 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3262 `MATERIAL <- (LENGTH<=40, LOCATION<=1, SPAN<=5, T-OR-D<=6, TYPE<=6) [RHS<=3]` | #3306, #3337 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3264 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #3286, #3316 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3278 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, SPAN<=5) [RHS<=3]` | #3296, #3352, #3354 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3374 `MATERIAL <- (LENGTH<=40, LOCATION<=1, TYPE<=4) [RHS<=0]` | #3451, #3458, #3536, #3604, #3635 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #3389 `MATERIAL <- (ERECTED<=6, LOCATION<=0, REL-L<=0) [RHS<=0]` | #3472, #3572, #3612, #3616 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3391 `MATERIAL <- (ERECTED<=0, LOCATION<=6, REL-L<=0) [RHS<=0]` | #3440, #3497, #3626 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #3401 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=1, TYPE<=5) [RHS<=0]` | #3453, #3539, #3634, #3649 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3480 `MATERIAL <- (LANES<=0.6, LENGTH<=20, REL-L<=0, RIVER<=6) [RHS<=0]` | #3468, #3469, #3479, #3495, #3513, #3555, #3579, #3599, #3607 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 0 | #3605 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, TYPE<=5) [RHS<=0]` | #3611, #3683 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3718 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=6) [RHS<=6]` | #3686, #3689, #3701, #3720, #3749, #3762, #3763, #3785, #3797, #3817 | condizione ridondante × 10 |
| RHS=SPAN, soglia 6 | #3707 `SPAN <- (LENGTH<=60, LOCATION<=3, REL-L<=0) [RHS<=6]` | #3687, #3690 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3708 `SPAN <- (LENGTH<=40, LOCATION<=6, REL-L<=0) [RHS<=6]` | #3691, #3740 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=SPAN, soglia 6 | #3694 `SPAN <- (ERECTED<=0, LANES<=0.6, LOCATION<=6) [RHS<=6]` | #3692, #3697, #3709, #3737, #3743, #3782, #3788, #3821, #3843 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3695 `SPAN <- (ERECTED<=5, LANES<=0.6, LOCATION<=1) [RHS<=6]` | #3779, #3839 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3780 `SPAN <- (ERECTED<=5, ID<=1, LANES<=0.6, LOCATION<=2, T-OR-D<=6) [RHS<=6]` | #3696, #3705, #3765 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #3712 `SPAN <- (ERECTED<=1, LOCATION<=4, REL-L<=0, TYPE<=4) [RHS<=6]` | #3699, #3703, #3713, #3714, #3731, #3732, #3733, #3798 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #3806 `SPAN <- (ERECTED<=1, LOCATION<=5, PURPOSE<=3, REL-L<=0, TYPE<=5) [RHS<=6]` | #3702, #3722, #3754, #3820 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #3770 `SPAN <- (LENGTH<=60, LOCATION<=1) [RHS<=6]` | #3706, #3771, #3816, #3841 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=SPAN, soglia 6 | #3710 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=3, PURPOSE<=6, T-OR-D<=6) [RHS<=6]` | #3717, #3744, #3759, #3778, #3822, #3823, #3840 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3725 `SPAN <- (ERECTED<=3, LOCATION<=6, PURPOSE<=3, REL-L<=0, RIVER<=6) [RHS<=6]` | #3716, #3760, #3761, #3818, #3819 | condizione ridondante × 5 |
| RHS=SPAN, soglia 6 | #3789 `SPAN <- (ERECTED<=0, LOCATION<=6, TYPE<=5) [RHS<=6]` | #3721, #3747, #3814, #3848 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #3724 `SPAN <- (ERECTED<=0, RIVER<=6) [RHS<=6]` | #3738, #3772, #3802, #3824 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #3750 `SPAN <- (ERECTED<=3, LOCATION<=3, MATERIAL<=4, REL-L<=0, TYPE<=4) [RHS<=6]` | #3726, #3764, #3838 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3850 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=3, REL-L<=6, TYPE<=5) [RHS<=6]` | #3727, #3837 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3734 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #3794 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3741 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=6) [RHS<=6]` | #3835 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3842 `SPAN <- (ID<=1, LENGTH<=60, LOCATION<=4) [RHS<=6]` | #3742, #3828 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3753 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=2, T-OR-D<=6) [RHS<=6]` | #3745, #3810, #3811, #3813, #3833, #3834 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #3795 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #3746, #3752, #3775, #3781, #3799, #3812, #3832 | condizione ridondante × 7 |
| RHS=SPAN, soglia 6 | #3786 `SPAN <- (ID<=1, LOCATION<=3, PURPOSE<=3, REL-L<=0, RIVER<=6, TYPE<=6) [RHS<=6]` | #3766, #3767, #3787 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3773 `SPAN <- (ERECTED<=5, ID<=1, LANES<=0.6, LOCATION<=3, REL-L<=1) [RHS<=6]` | #3774, #3777, #3801 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3783 `SPAN <- (CLEAR-G<=6, ERECTED<=0, LOCATION<=6) [RHS<=6]` | #3809, #3847 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #3943 `SPAN <- (ERECTED<=0, LOCATION<=2, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #3858, #3867, #3876, #3895, #3919, #3923, #3958, #3965, #3980, #4018, #4028, #4069 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #3861 `SPAN <- (ERECTED<=0, LANES<=0.6, LOCATION<=2) [RHS<=0]` | #3872, #3877, #3889, #3893, #3897, #3916, #3925, #3957, #3971, #3982, #4001, #4002, #4005, #4031, #4038 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=SPAN, soglia 0 | #3892 `SPAN <- (ERECTED<=0, LOCATION<=6, REL-L<=0, TYPE<=4) [RHS<=0]` | #3868, #3874, #3896, #3920, #3938, #3951, #3963, #3972, #3993, #4019, #4044, #4087 | condizione ridondante × 12 |
| RHS=SPAN, soglia 0 | #3875 `SPAN <- (ERECTED<=2, LANES<=0.6, LOCATION<=2, MATERIAL<=2, REL-L<=6) [RHS<=0]` | #3869, #3932, #3988, #4041, #4067 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #3912 `SPAN <- (ERECTED<=0, ID<=1, LANES<=0.6, RIVER<=6) [RHS<=0]` | #3884, #3903, #4080 | condizione ridondante × 3 |
| RHS=SPAN, soglia 0 | #3979 `SPAN <- (ERECTED<=3, LOCATION<=1, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #3887, #3922, #3990, #4045, #4046, #4049, #4068 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #4071 `SPAN <- (ID<=1, LENGTH<=0, LOCATION<=1) [RHS<=0]` | #3891, #3941, #4007, #4016, #4020 | condizione ridondante × 5 |
| RHS=SPAN, soglia 0 | #3944 `SPAN <- (ERECTED<=0, ID<=1, LANES<=0.6, LOCATION<=6) [RHS<=0]` | #3904, #3997 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #3931 `SPAN <- (ERECTED<=2, ID<=1, LOCATION<=3, MATERIAL<=4, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #3984, #4065, #4079, #4086 | condizione ridondante × 4 |
| RHS=SPAN, soglia 0 | #3950 `SPAN <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LOCATION<=6) [RHS<=0]` | #3959, #3974, #4010, #4037, #4077 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #4088 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #4130, #4142 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4089 `REL-L <- (ID<=2, LENGTH<=60, MATERIAL<=4, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #4231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4092 `REL-L <- (LENGTH<=40, PURPOSE<=6, RIVER<=6, SPAN<=5, T-OR-D<=6) [RHS<=2]` | #4167 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4216 `REL-L <- (ERECTED<=6, LANES<=0.6, LENGTH<=60, PURPOSE<=6) [RHS<=2]` | #4093 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4095 `REL-L <- (ID<=1, LENGTH<=60, RIVER<=6, SPAN<=5) [RHS<=2]` | #4112, #4117, #4140, #4169, #4178 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4230 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #4097, #4111, #4121, #4129 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #4208 `REL-L <- (ID<=1, LENGTH<=60, TYPE<=4) [RHS<=2]` | #4099 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4102 `REL-L <- (CLEAR-G<=6, LENGTH<=20, SPAN<=5, T-OR-D<=6, TYPE<=6) [RHS<=2]` | #4195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4103 `REL-L <- (LENGTH<=0, LOCATION<=6, TYPE<=6) [RHS<=2]` | #4210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4105 `REL-L <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #4151 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4106 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4177, #4197 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4107 `REL-L <- (ERECTED<=6, LENGTH<=60, RIVER<=6) [RHS<=2]` | #4118, #4119, #4120, #4127, #4134, #4141, #4158, #4217, #4233 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 2 | #4109 `REL-L <- (LANES<=0.6, LENGTH<=30, RIVER<=6, TYPE<=6) [RHS<=2]` | #4242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4166 `REL-L <- (LENGTH<=60, LOCATION<=0) [RHS<=2]` | #4110, #4220 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4115 `REL-L <- (LENGTH<=10, RIVER<=6, SPAN<=5, TYPE<=6) [RHS<=2]` | #4131, #4132, #4213 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4116 `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4122 `REL-L <- (CLEAR-G<=6, LENGTH<=10, SPAN<=5, TYPE<=6) [RHS<=2]` | #4123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4125 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4179 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4126 `REL-L <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4192, #4236 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4133 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #4157 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4144 `REL-L <- (LANES<=0.6, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #4165, #4175 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4153 `REL-L <- (ID<=1, LANES<=0.6, LOCATION<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4145 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4146 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #4148 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4188 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=6) [RHS<=2]` | #4149, #4218, #4238 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4227 `REL-L <- (ERECTED<=5, LOCATION<=3, SPAN<=6) [RHS<=2]` | #4154, #4214 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4161 `REL-L <- (ERECTED<=0, PURPOSE<=6, RIVER<=6) [RHS<=2]` | #4156, #4239 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4173 `REL-L <- (ID<=2, LENGTH<=20, MATERIAL<=2, SPAN<=5) [RHS<=2]` | #4212 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4232 `REL-L <- (LENGTH<=30, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #4180, #4207 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4183 `REL-L <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #4181 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4185 `REL-L <- (LANES<=0.6, LENGTH<=60, MATERIAL<=4, RIVER<=6) [RHS<=2]` | #4224 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4202 `REL-L <- (ERECTED<=5, LOCATION<=1) [RHS<=2]` | #4186 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4187 `REL-L <- (ERECTED<=0, ID<=1, LOCATION<=6) [RHS<=2]` | #4191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4222 `REL-L <- (ERECTED<=3, LENGTH<=60, MATERIAL<=2) [RHS<=2]` | #4200, #4237 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4223 `REL-L <- (ERECTED<=6, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #4201 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4211 `REL-L <- (LENGTH<=40, RIVER<=6, TYPE<=5) [RHS<=2]` | #4215 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4369 `REL-L <- (ERECTED<=3, LENGTH<=30, TYPE<=5) [RHS<=1]` | #4243, #4254, #4256, #4257, #4264, #4267, #4299, #4327, #4342, #4388, #4400, #4401, #4417, #4418, #4424, #4425 | condizione ridondante × 16 |
| RHS=REL-L, soglia 1 | #4249 `REL-L <- (LENGTH<=20, LOCATION<=6, TYPE<=4) [RHS<=1]` | #4244, #4261, #4271, #4274, #4290, #4291, #4292, #4318, #4322, #4337, #4359, #4387, #4395, #4460 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4372 `REL-L <- (LENGTH<=0, LOCATION<=2, MATERIAL<=2) [RHS<=1]` | #4246, #4320, #4427, #4463 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #4287 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #4247, #4309 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #4343 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=6, T-OR-D<=6, TYPE<=4) [RHS<=1]` | #4248, #4334 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #4250 `REL-L <- (LENGTH<=10, LOCATION<=5, TYPE<=5) [RHS<=1]` | #4251, #4269, #4461, #4464, #4467 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=REL-L, soglia 1 | #4253 `REL-L <- (ID<=1, LANES<=0.6, LENGTH<=30, LOCATION<=2) [RHS<=1]` | #4386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4462 `REL-L <- (LENGTH<=20, LOCATION<=0, RIVER<=1, TYPE<=5) [RHS<=1]` | #4255, #4305, #4335 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #4323 `REL-L <- (LENGTH<=0, RIVER<=6, TYPE<=4) [RHS<=1]` | #4262, #4277, #4396 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #4263 `REL-L <- (CLEAR-G<=6, ERECTED<=0, LANES<=0.6, TYPE<=4) [RHS<=1]` | #4406, #4438 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4295 `REL-L <- (ERECTED<=6, ID<=1, LENGTH<=20, TYPE<=5) [RHS<=1]` | #4265, #4301, #4329, #4333, #4340, #4341, #4363, #4420, #4428, #4430 | condizione ridondante × 10 |
| RHS=REL-L, soglia 1 | #4296 `REL-L <- (ERECTED<=6, ID<=1, LENGTH<=60, TYPE<=4) [RHS<=1]` | #4266, #4300, #4302, #4330, #4331, #4355, #4371, #4391, #4422 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4286 `REL-L <- (CLEAR-G<=6, ERECTED<=5, LANES<=0.6, LOCATION<=1) [RHS<=1]` | #4278, #4312, #4314, #4324, #4326, #4374, #4375, #4377, #4378, #4437, #4442, #4443, #4445, #4446, #4447 | condizione ridondante × 15 |
| RHS=REL-L, soglia 1 | #4282 `REL-L <- (ERECTED<=0, ID<=1, T-OR-D<=6, TYPE<=5) [RHS<=1]` | #4283, #4308 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #4352 `REL-L <- (ERECTED<=3, LANES<=0.6, LOCATION<=1) [RHS<=1]` | #4285, #4339, #4385, #4410, #4435, #4436 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #4361 `REL-L <- (LANES<=0.6, LENGTH<=10, RIVER<=6, TYPE<=5) [RHS<=1]` | #4303, #4304, #4473 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4346 `REL-L <- (ID<=1, LANES<=0.6, LOCATION<=1, TYPE<=4) [RHS<=1]` | #4465 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4389 `REL-L <- (LENGTH<=0, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=1]` | #4348, #4405, #4416 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #4356 `REL-L <- (ERECTED<=4, ID<=1, LANES<=0.6, LOCATION<=6, T-OR-D<=6, TYPE<=5) [RHS<=1]` | #4351, #4403 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #4398 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=1]` | #4365, #4450 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #4483 `REL-L <- (LENGTH<=60, LOCATION<=0, TYPE<=4) [RHS<=0]` | #4474, #4475, #4480, #4484, #4485, #4518, #4519, #4526, #4536, #4537, #4538, #4573, #4579, #4591, #4598, #4669, #4670, #4681, #4774, #4789, #4820 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #4606 `REL-L <- (ERECTED<=6, LENGTH<=10, LOCATION<=2) [RHS<=0]` | #4476, #4478, #4487, #4490, #4491, #4494, #4503, #4513, #4521, #4522, #4523, #4527, #4529, #4530, #4534, #4543, #4544, #4545, #4552, #4554, #4600, #4614, #4627, #4694, #4698, #4701, #4712, #4713, #4716, #4740, #4741, #4750, #4752, #4794 | condizione ridondante × 34 |
| RHS=REL-L, soglia 0 | #4493 `REL-L <- (ID<=1, LANES<=0.6, LOCATION<=1, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #4509, #4706, #4786 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4510 `REL-L <- (ERECTED<=3, ID<=1, LANES<=0.6, LOCATION<=1, MATERIAL<=4) [RHS<=0]` | #4514, #4775, #4807 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4695 `REL-L <- (ID<=1, LENGTH<=40, LOCATION<=4, TYPE<=5) [RHS<=0]` | #4535, #4542, #4549, #4580, #4647, #4648, #4661, #4737, #4777 | condizione ridondante × 9 |
| RHS=REL-L, soglia 0 | #4556 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=10, RIVER<=6, TYPE<=5) [RHS<=0]` | #4616, #4744 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #4572 `REL-L <- (LANES<=0.6, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #4796 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4581 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=2, MATERIAL<=4) [RHS<=0]` | #4660, #4696, #4754 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4592 `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=60, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #4593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4630 `REL-L <- (ERECTED<=3, ID<=1, LANES<=0.6, LOCATION<=2, MATERIAL<=4, SPAN<=6) [RHS<=0]` | #4603, #4654, #4784, #4801 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #4610 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #4621, #4725 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #4760 `REL-L <- (ERECTED<=0, ID<=1, MATERIAL<=4, SPAN<=6, TYPE<=4) [RHS<=0]` | #4615, #4761 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4818 `REL-L <- (LANES<=0.6, LENGTH<=20, LOCATION<=4, TYPE<=5) [RHS<=0]` | #4665, #4730, #4745, #4747, #4748, #4758, #4772, #4773, #4812, #4819 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4809 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #4810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4821 `TYPE <- (ID<=1, LENGTH<=60, LOCATION<=4, REL-L<=0) [RHS<=6]` | #4856, #4911, #4935, #4940, #4959, #4977, #4996 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #4990 `TYPE <- (LENGTH<=0, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #4822, #4823, #4826, #4854, #4864, #4888, #4900, #4914, #4937 | condizione ridondante × 9 |
| RHS=TYPE, soglia 6 | #4939 `TYPE <- (ERECTED<=1, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #4824, #4855, #4858, #4870, #4885, #4910, #4918 | condizione ridondante × 7 |
| RHS=TYPE, soglia 6 | #4842 `TYPE <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=6]` | #4825, #4829, #4845, #4850, #4969, #4971, #4992 | condizione ridondante × 3; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4952 `TYPE <- (ID<=1, LENGTH<=0, MATERIAL<=2) [RHS<=6]` | #4827, #4830, #4834, #4835, #4840, #4848, #4857, #4862, #4869, #4872, #4873, #4874, #4876, #4889, #4907, #4925, #4933, #4941, #4954, #4956, #4957, #4984, #4989, #4997 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4838 `TYPE <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=2) [RHS<=6]` | #4849, #4875, #4904, #4921 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #4839 `TYPE <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=3) [RHS<=6]` | #4882, #4920 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #4843 `TYPE <- (LENGTH<=60, LOCATION<=1, REL-L<=0) [RHS<=6]` | #4863, #4897, #4968 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #4867 `TYPE <- (LENGTH<=20, LOCATION<=3, MATERIAL<=4) [RHS<=6]` | #4844, #4866, #4883, #4919, #4985 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=TYPE, soglia 6 | #4846 `TYPE <- (LANES<=0.6, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #4906, #4927, #4934, #4938, #4964 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 6 | #4851 `TYPE <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=6]` | #4853, #4859, #4878, #4884, #4896, #4930, #4962, #4967 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #4861 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #4908 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4909 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #4868, #4879, #4890, #4923, #4924, #4936, #4974, #4993 | condizione ridondante × 8 |
| RHS=TYPE, soglia 6 | #4871 `TYPE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=20, RIVER<=6) [RHS<=6]` | #4916, #4978 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4877 `TYPE <- (ERECTED<=0, ID<=1, PURPOSE<=6, RIVER<=6) [RHS<=6]` | #4891, #4928 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #4881 `TYPE <- (ID<=1, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #4913, #4926, #4942, #4973, #4998, #4999 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4886 `TYPE <- (LANES<=0.6, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #4917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4887 `TYPE <- (ID<=1, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #4902, #4976, #4995 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4901 `TYPE <- (CLEAR-G<=6, ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=6]` | #4949, #4970 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #4903 `TYPE <- (LENGTH<=0, LOCATION<=0) [RHS<=6]` | #4979 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4963 `TYPE <- (LENGTH<=60, LOCATION<=2, MATERIAL<=4, PURPOSE<=6) [RHS<=6]` | #4994 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #5000 `TYPE <- (ID<=1, LANES<=0.6, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #5044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #5034 `TYPE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, LOCATION<=4, REL-L<=1) [RHS<=5]` | #5001, #5028 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #5003 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1) [RHS<=5]` | #5002, #5005, #5006, #5012, #5013, #5015, #5016, #5017, #5018, #5019, #5021, #5022, #5035, #5038, #5039, #5040, #5041, #5048, #5052 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=TYPE, soglia 5 | #5023 `TYPE <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, MATERIAL<=4, REL-L<=1) [RHS<=5]` | #5004, #5007, #5010, #5020, #5024, #5026, #5027, #5042, #5045, #5051 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 5 | #5032 `TYPE <- (CLEAR-G<=6, ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=6) [RHS<=5]` | #5014, #5047 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #5030 `TYPE <- (CLEAR-G<=6, ID<=1, LOCATION<=0, MATERIAL<=2, T-OR-D<=6) [RHS<=5]` | #5049 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #5046 `TYPE <- (CLEAR-G<=6, ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=6, T-OR-D<=6) [RHS<=5]` | #5036 | condizione ridondante × 1 |
| RHS=TYPE, soglia 4 | #5056 `TYPE <- (ID<=1, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #5053, #5054, #5055, #5059 | condizione ridondante × 4 |
| RHS=TYPE, soglia 4 | #5057 `TYPE <- (LANES<=0.6, LENGTH<=0, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #5058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5101 `TYPE <- (ID<=2, LANES<=0.6, LENGTH<=60, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=0]` | #5061, #5075, #5135, #5158, #5160, #5179, #5216, #5267, #5347 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 0 | #5332 `TYPE <- (ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #5062, #5067, #5079, #5080, #5083, #5084, #5112, #5136, #5139, #5152, #5153, #5184, #5211, #5215, #5218, #5252, #5289, #5290, #5309, #5313, #5314, #5356, #5375 | condizione ridondante × 23 |
| RHS=TYPE, soglia 0 | #5373 `TYPE <- (ID<=1, LENGTH<=60, LOCATION<=0) [RHS<=0]` | #5063, #5065, #5070, #5086, #5088, #5099, #5100, #5115, #5126, #5127, #5133, #5134, #5146, #5154, #5155, #5159, #5161, #5170, #5176, #5180, #5186, #5187, #5188, #5242, #5246, #5272, #5273, #5288, #5298, #5301, #5312, #5317, #5328, #5329, #5330, #5334, #5338, #5354, #5355, #5371 | condizione ridondante × 40 |
| RHS=TYPE, soglia 0 | #5066 `TYPE <- (ERECTED<=6, ID<=1, LANES<=0.6, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #5069, #5339 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #5132 `TYPE <- (LENGTH<=20, LOCATION<=6, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5071, #5096, #5097, #5128, #5138, #5189, #5190, #5193, #5194, #5212, #5213, #5275 | condizione ridondante × 12 |
| RHS=TYPE, soglia 0 | #5078 `TYPE <- (LANES<=0.6, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #5105, #5156, #5169, #5191, #5295, #5296, #5310 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #5085 `TYPE <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=6, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #5081, #5082, #5209, #5220, #5236, #5268, #5269, #5270, #5348 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 0 | #5092 `TYPE <- (LENGTH<=60, LOCATION<=3, MATERIAL<=2, REL-L<=1, RIVER<=6, T-OR-D<=6) [RHS<=0]` | #5237 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5143 `TYPE <- (LANES<=0.6, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #5094, #5104, #5124, #5137, #5259, #5323, #5368 | condizione ridondante × 7 |
| RHS=TYPE, soglia 0 | #5234 `TYPE <- (LENGTH<=60, LOCATION<=0, REL-L<=0) [RHS<=0]` | #5095, #5102, #5107, #5130, #5140, #5144, #5178, #5201, #5225, #5243, #5251, #5287, #5294, #5308, #5349 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5157 `TYPE <- (ID<=1, LENGTH<=60, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #5125, #5162, #5271, #5302, #5303 | condizione ridondante × 5 |
| RHS=TYPE, soglia 0 | #5131 `TYPE <- (CLEAR-G<=6, LENGTH<=0, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #5292, #5337 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5145 `TYPE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #5171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5367 `TYPE <- (CLEAR-G<=6, ID<=2, LANES<=0.6, LENGTH<=60, LOCATION<=4, REL-L<=1) [RHS<=0]` | #5168 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #5208 `TYPE <- (LENGTH<=0, LOCATION<=0, SPAN<=5) [RHS<=0]` | #5232, #5235, #5245, #5261, #5262, #5293, #5299, #5320, #5333, #5336, #5352, #5370, #5374, #5377 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5297 `TYPE <- (LANES<=0.6, LENGTH<=20, LOCATION<=4, REL-L<=0) [RHS<=0]` | #5226, #5244, #5318, #5319, #5321, #5325, #5335, #5364, #5365 | condizione ridondante × 9 |
| RHS=TYPE, soglia 0 | #5353 `TYPE <- (LENGTH<=0, LOCATION<=2, MATERIAL<=2, PURPOSE<=6) [RHS<=0]` | #5362, #5372 | condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 3229 | `MATERIAL <- (T-OR-D<=6) [RHS<=5]` | 169 |
| 3230 | `MATERIAL <- (TYPE<=6) [RHS<=5]` | 163 |

Copertura: Cov(A→B) = 59.24%, Cov(B→A) = 66.43%; il minimo è 59.24%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5381 a 4058 regole riduce il termine quadratico di circa **1.8 volte** ((5381/4058)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 3712 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_56_3/soglia_6/rfd_potate_bridges_56_3_soglia_6.csv`
