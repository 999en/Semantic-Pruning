# Potatura semantica delle RFD — bridges_42_4, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_bridges.csv`
- Dataset: `bridges_42_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 8961 |
| RFD dopo il pruning | 6587 |
| RFD rimosse | 2374 |
| Riduzione | 26.5% |
| Gruppi (RHS, soglia RHS) | 47 |
| Cluster totali | 6587 |
| Cluster con più di una RFD | 287 |
| Cluster da una sola RFD | 6300 |
| RFD con donor set vuoto (non fuse) | 6123 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.85x |

## Lettura del risultato

La riduzione è 26.5% (2374 regole su 8961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 287 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 5 regole; rappresentante scelta: #2546 `PURPOSE <- (ERECTED<=6, RIVER<=9, SPAN<=3) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 2440 | `PURPOSE <- (ERECTED<=6, RIVER<=9, SPAN<=5, TYPE<=7) [RHS<=7]` | 4 | 13 | 0.1538 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 2546 | `PURPOSE <- (ERECTED<=6, RIVER<=9, SPAN<=3) [RHS<=7]` | 3 | 13 | 0.1538 | 0.0000 | **rappresentante** |

La regola #2440 ha 4 attributi LHS contro 3 di #2546, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=SPAN, soglia RHS=6. Cluster di 4 regole; rappresentante scelta: #6063 `SPAN <- (LENGTH<=40, LOCATION<=9, REL-L<=0) [RHS<=6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6063 | `SPAN <- (LENGTH<=40, LOCATION<=9, REL-L<=0) [RHS<=6]` | 3 | 5 | 0.2000 | 0.0000 | **rappresentante** |
| 6198 | `SPAN <- (LENGTH<=40, REL-L<=0, TYPE<=5) [RHS<=6]` | 3 | 5 | 0.6000 | 0.2000 | sbilanciata (somma distanze 0.6000 contro 0.2000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #6063 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #6198 (0.6000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 9 | #1191 `LOCATION <- (ERECTED<=1, LANES<=0.9, MATERIAL<=4, REL-L<=0, RIVER<=1) [RHS<=9]` | #1189 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1225 `LOCATION <- (ERECTED<=0, LANES<=0.9, REL-L<=0, RIVER<=1) [RHS<=8]` | #1199 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1202 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #1205, #1206, #1209, #1213, #1214, #1215, #1216, #1218, #1219, #1220, #1222, #1227, #1230, #1231, #1232, #1235, #1238, #1243, #1244, #1245, #1247, #1248, #1249, #1250, #1251, #1252, #1254, #1255, #1256, #1257, #1258, #1259, #1262, #1263 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 8 | #1237 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=9, TYPE<=5) [RHS<=8]` | #1204, #1212, #1217, #1228 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 8 | #1261 `LOCATION <- (LANES<=0.9, LENGTH<=40, PURPOSE<=6, RIVER<=9, SPAN<=5, TYPE<=6) [RHS<=8]` | #1221 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1287 `LOCATION <- (LENGTH<=40, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #1279, #1289, #1297, #1318, #1321, #1328, #1333, #1359, #1369, #1394, #1407, #1421, #1437, #1456, #1457, #1467, #1476 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1330 `LOCATION <- (ID<=1, LANES<=0.9, LENGTH<=40, RIVER<=9) [RHS<=7]` | #1288, #1331, #1344, #1397, #1429, #1430 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 7 | #1380 `LOCATION <- (LANES<=0.9, LENGTH<=40, RIVER<=9, TYPE<=5) [RHS<=7]` | #1363, #1365, #1390, #1419, #1440, #1478 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 6 | #1492 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #1485, #1500, #1531, #1555, #1557, #1566, #1574, #1582, #1603, #1653, #1666, #1675, #1696, #1712, #1716, #1746, #1761 | condizione ridondante × 17 |
| RHS=LOCATION, soglia 6 | #1719 `LOCATION <- (ERECTED<=3, LANES<=0.9, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=6]` | #1768, #1769 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 5 | #1888 `LOCATION <- (LANES<=0.9, LENGTH<=40, PURPOSE<=6, SPAN<=5, TYPE<=3) [RHS<=5]` | #1776, #1793, #1795, #1838, #1856, #1863, #1874, #1911, #1921, #1922 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 5 | #1830 `LOCATION <- (LANES<=0.9, LENGTH<=20, REL-L<=1, RIVER<=9) [RHS<=5]` | #1815, #1853, #1864 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 8 | #2393 `PURPOSE <- (T-OR-D<=9) [RHS<=8]` | #2394, #2397, #2398, #2399, #2401, #2402 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 7 | #2417 `PURPOSE <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=7]` | #2403, #2488 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2520 `PURPOSE <- (ERECTED<=2, REL-L<=0, RIVER<=9) [RHS<=7]` | #2404, #2482, #2517 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #2405 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #2415, #2436, #2443, #2470, #2491, #2503, #2531, #2548 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #2406 `PURPOSE <- (LENGTH<=40, SPAN<=5, TYPE<=4) [RHS<=7]` | #2408, #2434, #2435, #2452, #2457, #2464, #2528 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #2553 `PURPOSE <- (ERECTED<=6, LENGTH<=0) [RHS<=7]` | #2407, #2437, #2448, #2471, #2541 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 7 | #2410 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #2442, #2465, #2496 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2412 `PURPOSE <- (ERECTED<=3, LENGTH<=90, SPAN<=5) [RHS<=7]` | #2413, #2419, #2433, #2485, #2510, #2518, #2540 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2414 `PURPOSE <- (ERECTED<=6, LENGTH<=90, SPAN<=3) [RHS<=7]` | #2439, #2447, #2515, #2530 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #2449 `PURPOSE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #2416, #2432, #2444, #2514 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2422 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #2492 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2423 `PURPOSE <- (ERECTED<=3, LOCATION<=7, MATERIAL<=4) [RHS<=7]` | #2424, #2427, #2428 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2524 `PURPOSE <- (ERECTED<=2, ID<=1, RIVER<=9) [RHS<=7]` | #2426, #2476 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2429 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #2438, #2527 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2546 `PURPOSE <- (ERECTED<=6, RIVER<=9, SPAN<=3) [RHS<=7]` | #2440, #2455, #2495, #2534 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #2446 `PURPOSE <- (LENGTH<=20, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #2483, #2547 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #2536 `PURPOSE <- (ERECTED<=6, LOCATION<=9, SPAN<=5) [RHS<=7]` | #2454, #2472 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2545 `PURPOSE <- (ERECTED<=4, RIVER<=9, SPAN<=5) [RHS<=7]` | #2456, #2497, #2525, #2526 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #2505 `PURPOSE <- (ERECTED<=3, LOCATION<=9, TYPE<=7) [RHS<=7]` | #2459, #2487, #2493 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #2460 `PURPOSE <- (ERECTED<=2, RIVER<=9, TYPE<=7) [RHS<=7]` | #2467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2481 `PURPOSE <- (CLEAR-G<=9, ERECTED<=1) [RHS<=7]` | #2463, #2539 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #2466 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #2533 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2508 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=4) [RHS<=7]` | #2468, #2480, #2502, #2522 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #2474 `PURPOSE <- (LENGTH<=20, MATERIAL<=4, RIVER<=9, TYPE<=5) [RHS<=7]` | #2479, #2504, #2523 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #2475 `PURPOSE <- (ERECTED<=4, ID<=1, RIVER<=9, SPAN<=5) [RHS<=7]` | #2477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2509 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #2478, #2513, #2516, #2521, #2552 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2551 `PURPOSE <- (ERECTED<=2, LENGTH<=80) [RHS<=7]` | #2486, #2490, #2506, #2511, #2529, #2532, #2543, #2544 | condizione ridondante × 8 |
| RHS=PURPOSE, soglia 7 | #2500 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #2501, #2519 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 6 | #2554 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #2567, #2568, #2572, #2576 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #2581 `PURPOSE <- (ERECTED<=2, LOCATION<=2, MATERIAL<=4, T-OR-D<=9, TYPE<=6) [RHS<=6]` | #2555, #2556, #2558, #2561, #2563, #2564, #2565, #2566, #2569, #2586, #2589, #2590 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #2583 `PURPOSE <- (ERECTED<=3, LOCATION<=1, MATERIAL<=4, T-OR-D<=9, TYPE<=6) [RHS<=6]` | #2557, #2562, #2578, #2579, #2580, #2584, #2591 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 6 | #2570 `PURPOSE <- (ERECTED<=2, LOCATION<=2, REL-L<=0, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #2559, #2571, #2585 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #2573 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, TYPE<=7) [RHS<=6]` | #2575, #2587 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 6 | #2582 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=2, T-OR-D<=9, TYPE<=6) [RHS<=6]` | #2577 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 4 | #2592 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #2596, #2607, #2608, #2613, #2617 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 4 | #2593 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #2595, #2609, #2611, #2612, #2618 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 4 | #2604 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, TYPE<=5) [RHS<=4]` | #2594, #2598, #2601, #2614 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 4 | #2599 `PURPOSE <- (ERECTED<=1, LOCATION<=2, REL-L<=0, T-OR-D<=9) [RHS<=4]` | #2597, #2600, #2605, #2616, #2621 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #2603 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #2610, #2619 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #2658 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2622, #2628, #2629, #2633, #2634, #2635, #2660, #2672, #2676, #2680, #2682, #2696, #2698, #2702, #2703, #2704, #2708, #2726, #2736, #2745, #2753, #2756, #2793, #2797, #2799, #2813, #2831, #2836, #2841, #2843, #2845, #2864, #2867, #2869, #2877, #2896, #2911, #2917, #2925, #2953, #2966, #2976, #2980, #2988, #3008, #3047, #3065, #3088, #3091, #3116, #3128, #3143 | condizione ridondante × 51; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #3135 `PURPOSE <- (ERECTED<=0, LENGTH<=90) [RHS<=0]` | #2623, #2624, #2625, #2627, #2641, #2642, #2643, #2644, #2655, #2657, #2662, #2663, #2671, #2679, #2701, #2711, #2759, #2776, #2779, #2812, #2835, #2840, #2879, #2905, #2908, #2930, #2952, #2970, #2982, #2987, #2995, #3010, #3013, #3016, #3020, #3036, #3044, #3046, #3049, #3086, #3114, #3122, #3129, #3131 | condizione ridondante × 44 |
| RHS=PURPOSE, soglia 0 | #2646 `PURPOSE <- (ERECTED<=6, LENGTH<=0, RIVER<=9) [RHS<=0]` | #2626, #2630, #2632, #2638, #2640, #2647, #2649, #2653, #2654, #2667, #2668, #2675, #2687, #2688, #2689, #2693, #2707, #2712, #2714, #2716, #2718, #2720, #2730, #2732, #2734, #2739, #2741, #2742, #2746, #2748, #2749, #2750, #2752, #2758, #2761, #2764, #2766, #2768, #2769, #2771, #2772, #2780, #2782, #2784, #2788, #2796, #2801, #2803, #2804, #2805, #2806, #2809, #2810, #2817, #2818, #2819, #2824, #2827, #2830, #2846, #2847, #2852, #2858, #2860, #2861, #2862, #2872, #2875, #2882, #2885, #2888, #2894, #2899, #2901, #2912, #2914, #2921, #2923, #2927, #2928, #2929, #2933, #2934, #2935, #2946, #2950, #2957, #2960, #2962, #2972, #2991, #2998, #3001, #3003, #3004, #3005, #3009, #3027, #3030, #3033, #3037, #3040, #3043, #3050, #3053, #3054, #3055, #3056, #3057, #3058, #3089, #3090, #3093, #3098, #3099, #3100, #3101, #3107, #3111, #3118, #3123, #3126, #3132, #3133 | condizione ridondante × 119; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 0 | #2800 `PURPOSE <- (ERECTED<=6, LENGTH<=20, RIVER<=9, SPAN<=5) [RHS<=0]` | #2631, #2648, #2652, #2665, #2669, #2710, #2713, #2715, #2717, #2719, #2721, #2731, #2743, #2751, #2760, #2765, #2781, #2783, #2785, #2802, #2808, #2822, #2854, #2871, #2874, #2876, #2884, #2886, #2891, #2898, #2900, #2904, #2913, #2920, #2922, #2926, #2942, #2949, #2958, #2984, #3000, #3026, #3052, #3097, #3105 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #2859 `PURPOSE <- (ERECTED<=1, LENGTH<=90, LOCATION<=5) [RHS<=0]` | #2636, #2684, #2757, #2789, #2881, #2931, #2945, #2973, #2992, #2993, #3032, #3067, #3085, #3115, #3137 | condizione ridondante × 15 |
| RHS=PURPOSE, soglia 0 | #2857 `PURPOSE <- (ERECTED<=3, LENGTH<=80, LOCATION<=5) [RHS<=0]` | #2637, #2699, #2700, #2733, #2738, #2773, #2829, #2848, #2849, #2850, #2851, #2893, #2895, #3002, #3025, #3061, #3079, #3104, #3113, #3140, #3142, #3145 | condizione ridondante × 22 |
| RHS=PURPOSE, soglia 0 | #2645 `PURPOSE <- (ERECTED<=0, LANES<=0.9, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #2656, #2659, #2670, #2678, #2695, #2706, #2724, #2747, #2775, #2778, #2794, #2826, #2839, #2878, #2883, #2906, #2909, #2924, #2940, #2941, #2969, #2981, #2985, #2994, #3007, #3012, #3015, #3018, #3023, #3024, #3039, #3045, #3048, #3074, #3087, #3120, #3127, #3130, #3134, #3139, #3141 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #2651 `PURPOSE <- (ERECTED<=1, ID<=1, LOCATION<=5, REL-L<=0, SPAN<=9) [RHS<=0]` | #2729, #2762, #2948, #2956, #3038 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #2792 `PURPOSE <- (ERECTED<=2, LOCATION<=5, REL-L<=0, SPAN<=3, T-OR-D<=9) [RHS<=0]` | #2661, #2674, #2681, #2690, #2697, #2725, #2727, #2744, #2755, #2811, #2815, #2834, #2838, #2842, #2844, #2863, #2866, #2868, #2890, #2897, #2918, #2936, #2963, #2968, #2977, #2986, #2990, #3021, #3060, #3066, #3109 | condizione ridondante × 31 |
| RHS=PURPOSE, soglia 0 | #2823 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=9, T-OR-D<=9) [RHS<=0]` | #2673, #2694, #2705, #2735, #2774, #2777, #2790, #2814, #2837, #2865, #2889, #2907, #2910, #2938, #2967, #2974, #2983, #2989, #2996, #3011, #3014, #3017, #3035, #3041 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2723 `PURPOSE <- (ERECTED<=3, LENGTH<=90, LOCATION<=5, REL-L<=0) [RHS<=0]` | #2686, #2691, #2737, #2763, #2786, #2795, #2798, #2821, #2855, #2880, #2916, #2932, #2954, #2971, #3028, #3059, #3080, #3117, #3138 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #3081 `PURPOSE <- (ERECTED<=3, LENGTH<=20, REL-L<=0) [RHS<=0]` | #2947, #2955, #2959, #2961, #2964, #2975, #2997, #2999, #3006, #3019, #3029, #3031, #3034, #3042, #3051, #3062, #3063, #3064, #3069, #3070, #3071, #3075, #3076, #3077, #3078, #3082, #3084, #3092, #3102, #3110, #3112, #3119, #3124, #3144 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 20 | #3229 `LENGTH <- (ERECTED<=4, LANES<=0.9, LOCATION<=1, MATERIAL<=4, T-OR-D<=9, TYPE<=6) [RHS<=20]` | #3217, #3258, #3272, #3284 | condizione ridondante × 4 |
| RHS=LENGTH, soglia 0 | #3300 `LENGTH <- (ERECTED<=9, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #3328, #3353 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LENGTH, soglia 0 | #3313 `LENGTH <- (ERECTED<=5, ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=2, T-OR-D<=9) [RHS<=0]` | #3302, #3317, #3330, #3331, #3332, #3338, #3352, #3368, #3384, #3385, #3402, #3406, #3413 | condizione ridondante × 13 |
| RHS=LANES, soglia 0 | #4115 `LANES <- (ERECTED<=1, LENGTH<=30) [RHS<=0]` | #3430, #3771, #3849, #3882, #3942 | condizione ridondante × 5 |
| RHS=LANES, soglia 0 | #4059 `LANES <- (ERECTED<=1, LENGTH<=90, SPAN<=5, TYPE<=5) [RHS<=0]` | #3432, #3442, #3443, #3444, #3476, #3483, #3495, #3503, #3523, #3524, #3537, #3546, #3576, #3578, #3596, #3600, #3614, #3632, #3647, #3649, #3666, #3678, #3682, #3697, #3719, #3725, #3727, #3729, #3752, #3754, #3776, #3788, #3810, #3829, #3842, #3855, #3873, #3874, #3890, #3891, #3899, #3900, #3916, #3928, #3940, #3950, #3960, #3992, #4017, #4024, #4047, #4049, #4084, #4098, #4112, #4114 | condizione ridondante × 56 |
| RHS=LANES, soglia 0 | #3448 `LANES <- (ERECTED<=6, LENGTH<=20, SPAN<=5) [RHS<=0]` | #3435, #3450, #3451, #3461, #3465, #3466, #3475, #3481, #3484, #3485, #3486, #3491, #3492, #3493, #3500, #3501, #3502, #3512, #3543, #3551, #3552, #3553, #3556, #3584, #3586, #3595, #3602, #3604, #3608, #3609, #3610, #3611, #3621, #3622, #3638, #3640, #3651, #3654, #3669, #3670, #3689, #3691, #3694, #3695, #3699, #3704, #3706, #3734, #3742, #3747, #3769, #3793, #3794, #3796, #3797, #3798, #3803, #3807, #3816, #3819, #3820, #3821, #3822, #3826, #3853, #3854, #3856, #3862, #3864, #3866, #3880, #3887, #3895, #3896, #3908, #3924, #3934, #3943, #3944, #3965, #3996, #4055, #4057, #4058, #4060, #4065, #4066, #4067, #4068, #4110, #4117, #4118, #4120 | condizione ridondante × 87; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LANES, soglia 0 | #3557 `LANES <- (ERECTED<=7, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3436, #3437, #3439, #3457, #3469, #3478, #3534, #3563, #3564, #3565, #3591, #3616, #3617, #3631, #3637, #3650, #3739, #3740, #3741, #3760, #3766, #3824, #3845, #3851, #3858, #3885, #3931, #3932, #3990, #4026, #4029, #4032 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3449 `LANES <- (ERECTED<=1, LENGTH<=90, SPAN<=3) [RHS<=0]` | #3438, #3440, #3462, #3474, #3477, #3489, #3499, #3526, #3554, #3559, #3571, #3580, #3588, #3590, #3628, #3641, #3643, #3667, #3668, #3692, #3770, #3772, #3791, #3806, #3813, #3850, #3857, #3901, #3949, #4003, #4006, #4010, #4028, #4051, #4070, #4083, #4088, #4101 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LANES, soglia 0 | #3447 `LANES <- (LENGTH<=0, MATERIAL<=4, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=0]` | #3599, #3652, #3784, #3785, #3799, #3985, #3986 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #3601 `LANES <- (ERECTED<=9, LENGTH<=90, LOCATION<=3, TYPE<=5) [RHS<=0]` | #3452, #3456, #3458, #3479, #3541, #3589, #3592, #3594, #3624, #3653, #3655, #3688, #3690, #3693, #3696, #3705, #3707, #3708, #3709, #3710, #3732, #3738, #3743, #3744, #3762, #3763, #3764, #3767, #3800, #3817, #3823, #3830, #3863, #3865, #3879, #3881, #3884, #3886, #3913, #3914, #3935, #3936, #3957, #3964, #3966, #3977, #3978, #3981, #4031, #4053, #4054, #4056, #4119 | condizione ridondante × 48; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 0 | #3746 `LANES <- (ERECTED<=0, LENGTH<=90, LOCATION<=9) [RHS<=0]` | #3453, #3455, #3459, #3480, #3494, #3496, #3497, #3509, #3510, #3520, #3521, #3529, #3531, #3536, #3539, #3567, #3569, #3574, #3575, #3577, #3579, #3585, #3598, #3603, #3606, #3612, #3623, #3642, #3644, #3646, #3648, #3659, #3662, #3674, #3675, #3680, #3683, #3702, #3716, #3717, #3718, #3722, #3726, #3728, #3730, #3735, #3750, #3755, #3768, #3777, #3778, #3779, #3780, #3781, #3787, #3795, #3832, #3833, #3837, #3838, #3867, #3868, #3870, #3876, #3877, #3883, #3888, #3892, #3897, #3898, #3902, #3903, #3906, #3907, #3910, #3915, #3919, #3923, #3929, #3939, #3945, #3946, #3953, #3954, #3955, #3958, #3961, #3962, #3998, #3999, #4001, #4002, #4018, #4019, #4030, #4034, #4035, #4037, #4038, #4048, #4069, #4071, #4072, #4079, #4080, #4081, #4085, #4103, #4113 | condizione ridondante × 107; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #4008 `LANES <- (ERECTED<=2, LENGTH<=70, REL-L<=0) [RHS<=0]` | #3467, #3488, #3490, #3572, #3626, #3676, #3677, #3712, #3925, #3926, #3972, #4020, #4022, #4023, #4064, #4087 | condizione ridondante × 16 |
| RHS=LANES, soglia 0 | #3470 `LANES <- (CLEAR-G<=9, ERECTED<=5, LENGTH<=90, LOCATION<=9, TYPE<=4) [RHS<=0]` | #3471, #3472, #3505, #3550 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #3970 `LANES <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=70, LOCATION<=9, MATERIAL<=2) [RHS<=0]` | #3504, #3549, #4073, #4074 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3513 `LANES <- (CLEAR-G<=9, ID<=1, LENGTH<=0, LOCATION<=9, PURPOSE<=7) [RHS<=0]` | #3714 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3645 `LANES <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #3515, #3516, #3633 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #3518 `LANES <- (CLEAR-G<=9, LENGTH<=40, LOCATION<=1, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #3613, #3918, #4042 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3844 `LANES <- (ERECTED<=5, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=0]` | #3527, #3528, #3533, #3629, #3636, #3737, #3759, #3761, #3765, #3809, #3825, #3852, #3859, #3922, #3989, #4014, #4016, #4025, #4076, #4078, #4090, #4109 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #4007 `LANES <- (ERECTED<=6, LENGTH<=0, REL-L<=0) [RHS<=0]` | #3535, #3555, #3570, #3593, #3634, #3685, #3715, #3802, #3831, #4036, #4086, #4102, #4111 | condizione ridondante × 13 |
| RHS=LANES, soglia 0 | #3542 `LANES <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=90, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #3912 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3804 `LANES <- (ERECTED<=1, ID<=1, LENGTH<=70, MATERIAL<=4) [RHS<=0]` | #3547, #3560, #3790, #3984, #4095 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3758 `LANES <- (ERECTED<=7, LENGTH<=70, PURPOSE<=7, REL-L<=0, SPAN<=5) [RHS<=0]` | #3630, #3731, #3983, #4075, #4077 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #3658 `LANES <- (ERECTED<=5, LENGTH<=90, PURPOSE<=6, REL-L<=0, SPAN<=9, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #3975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3686 `LANES <- (ID<=1, LENGTH<=0, TYPE<=5) [RHS<=0]` | #3808, #3827 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #3843 `LANES <- (LENGTH<=0, PURPOSE<=6, SPAN<=3, TYPE<=6) [RHS<=0]` | #3889 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4198 `CLEAR-G <- (LENGTH<=0, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #4122, #4144, #4361, #4470, #4588 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #4123 `CLEAR-G <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #4147, #4156, #4165, #4182, #4325, #4347, #4376, #4421, #4501, #4589, #4677 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4139 `CLEAR-G <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=0]` | #4124, #4126, #4127, #4128, #4129, #4146, #4179, #4180, #4199, #4200, #4225, #4226, #4227, #4230, #4231, #4232, #4273, #4326, #4328, #4346, #4348, #4349, #4362, #4363, #4364, #4377, #4403, #4420, #4423, #4436, #4450, #4451, #4453, #4500, #4509, #4511, #4531, #4532, #4535, #4536, #4569, #4570, #4574, #4584, #4590, #4614, #4659, #4660, #4664, #4666, #4691, #4694 | condizione ridondante × 47; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #4597 `CLEAR-G <- (ID<=1, LANES<=0.9, LOCATION<=1, REL-L<=0) [RHS<=0]` | #4135, #4601 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4159 `CLEAR-G <- (ERECTED<=9, LOCATION<=0, MATERIAL<=4) [RHS<=0]` | #4160, #4195, #4288, #4338, #4393, #4414, #4625, #4662, #4704 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #4275 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #4163, #4203, #4265, #4322, #4323, #4329, #4396, #4603 | condizione ridondante × 8 |
| RHS=CLEAR-G, soglia 0 | #4719 `CLEAR-G <- (LANES<=0.9, LENGTH<=40, LOCATION<=4, TYPE<=4) [RHS<=0]` | #4175, #4176, #4188, #4189, #4193, #4205, #4207, #4208, #4269, #4270, #4271, #4272, #4287, #4295, #4296, #4298, #4332, #4334, #4391, #4406, #4407, #4427, #4428, #4446, #4527, #4528, #4539, #4540, #4553, #4554, #4555, #4567, #4568, #4575, #4578, #4598, #4599, #4600, #4605, #4610, #4617, #4618, #4626, #4627, #4632, #4661 | condizione ridondante × 46 |
| RHS=CLEAR-G, soglia 0 | #4224 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | #4177, #4238, #4239, #4240, #4375, #4378, #4398, #4399, #4404, #4405, #4492, #4510, #4512, #4513, #4514, #4548, #4549, #4655, #4657 | condizione ridondante × 19 |
| RHS=CLEAR-G, soglia 0 | #4385 `CLEAR-G <- (LOCATION<=0, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #4185, #4192, #4479 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #4724 `CLEAR-G <- (ERECTED<=9, LENGTH<=0) [RHS<=0]` | #4187, #4212, #4285, #4646 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #4264 `CLEAR-G <- (LENGTH<=40, MATERIAL<=4, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #4284, #4320, #4700 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4312 `CLEAR-G <- (ID<=1, LENGTH<=0, MATERIAL<=4) [RHS<=0]` | #4290, #4448, #4645 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4547 `CLEAR-G <- (ERECTED<=9, LANES<=0.9, LOCATION<=1, T-OR-D<=9) [RHS<=0]` | #4580, #4594 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4604 `CLEAR-G <- (LENGTH<=50, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=1) [RHS<=0]` | #4559, #4682 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4934 `T-OR-D <- (LANES<=0.9, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #4725, #4762, #4768, #4774, #4776, #4780, #4789, #4833, #4878, #4879, #4880, #4882, #4893, #4901, #4916, #4917, #4938, #4943, #4948, #4949, #4959, #4983, #4984, #5001, #5027, #5045, #5053, #5066, #5069, #5071, #5073, #5081, #5097, #5098, #5099, #5104, #5129, #5175, #5176, #5186, #5194 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=T-OR-D, soglia 0 | #4738 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #4727, #4816, #4902, #5010, #5110, #5161 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4735 `T-OR-D <- (ERECTED<=9, LENGTH<=20, SPAN<=5) [RHS<=0]` | #4730, #4749, #4820, #4848, #4908, #4915, #4956, #4994, #5003, #5012, #5059, #5076, #5135, #5143, #5153, #5189 | condizione ridondante × 16 |
| RHS=T-OR-D, soglia 0 | #4737 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=9) [RHS<=0]` | #4864, #4865, #4923, #4955, #4988, #5017, #5019, #5133, #5140, #5178 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4739 `T-OR-D <- (LENGTH<=0, LOCATION<=9, TYPE<=5) [RHS<=0]` | #4740, #4872, #4903, #4973, #5111, #5162 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #5193 `T-OR-D <- (ERECTED<=9, LENGTH<=10) [RHS<=0]` | #4747, #4748, #4811, #4813, #4829, #4831, #4891, #4900, #4925, #4926, #4961, #5058, #5080, #5086, #5124, #5127, #5128 | condizione ridondante × 17 |
| RHS=T-OR-D, soglia 0 | #5049 `T-OR-D <- (ERECTED<=0, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #4751 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4755 `T-OR-D <- (ERECTED<=3, LANES<=0.9, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #4757, #4797, #4862, #4883, #4884, #4898, #4963, #5004, #5028, #5051, #5139, #5183 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4765 `T-OR-D <- (CLEAR-G<=9, LENGTH<=40, LOCATION<=9, TYPE<=5) [RHS<=0]` | #5148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4773 `T-OR-D <- (ID<=1, LENGTH<=30, REL-L<=1) [RHS<=0]` | #4935 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5126 `T-OR-D <- (ERECTED<=4, LENGTH<=80, REL-L<=1) [RHS<=0]` | #4812, #4830, #4890, #4922, #4985, #4987, #5018, #5070, #5079 | condizione ridondante × 9 |
| RHS=T-OR-D, soglia 0 | #4818 `T-OR-D <- (CLEAR-G<=9, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #5159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4871 `T-OR-D <- (ERECTED<=9, LANES<=0.9, LENGTH<=90, REL-L<=1) [RHS<=0]` | #5024 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4875 `T-OR-D <- (ERECTED<=0, ID<=1, LOCATION<=4) [RHS<=0]` | #4877, #5142, #5145, #5150, #5151, #5152 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4876 `T-OR-D <- (ERECTED<=6, ID<=1, LOCATION<=0) [RHS<=0]` | #5039, #5101 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5179 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=4) [RHS<=0]` | #4886, #5040, #5103 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #5068 `T-OR-D <- (LANES<=0.9, LENGTH<=90, REL-L<=1, TYPE<=4) [RHS<=0]` | #4895, #5044 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4927 `T-OR-D <- (LENGTH<=10, LOCATION<=4, SPAN<=5) [RHS<=0]` | #4957, #5002, #5065, #5134, #5171 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #4936 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=9, REL-L<=1) [RHS<=0]` | #4964 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4976 `T-OR-D <- (CLEAR-G<=9, LENGTH<=30, SPAN<=5, TYPE<=5) [RHS<=0]` | #5156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #5202 `MATERIAL <- (T-OR-D<=9) [RHS<=5]` | #5203, #5206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #5210 `MATERIAL <- (ERECTED<=9, ID<=2, LOCATION<=9) [RHS<=5]` | #5217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #5214 `MATERIAL <- (CLEAR-G<=9, ID<=1, LOCATION<=2) [RHS<=5]` | #5211 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #5213 `MATERIAL <- (ID<=2, LOCATION<=0, PURPOSE<=6) [RHS<=5]` | #5215 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5222 `MATERIAL <- (CLEAR-G<=9, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #5369, #5447 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5224 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=8) [RHS<=3]` | #5274 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5273 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #5229, #5460 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5306 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=40, REL-L<=0) [RHS<=3]` | #5232, #5246, #5304, #5309, #5323, #5324, #5333, #5373, #5375, #5376, #5393, #5406, #5407, #5410, #5411, #5413, #5425, #5426, #5465, #5467, #5468 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=MATERIAL, soglia 3 | #5252 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=3]` | #5233, #5259, #5263, #5278, #5285, #5328, #5347, #5350, #5351, #5354, #5370, #5371, #5437, #5448, #5449, #5470 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5335 `MATERIAL <- (CLEAR-G<=9, LENGTH<=30, LOCATION<=6, SPAN<=5) [RHS<=3]` | #5247 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5261 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #5296, #5409, #5440 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5266 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #5287 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5282 `MATERIAL <- (CLEAR-G<=9, LENGTH<=30, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #5363 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5283 `MATERIAL <- (ID<=1, LENGTH<=90, LOCATION<=9, REL-L<=0, T-OR-D<=9) [RHS<=3]` | #5318, #5385, #5394, #5395, #5430 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5389 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=3]` | #5286, #5390 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5344 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=3]` | #5289, #5365, #5381, #5408, #5450 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #5308 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=9, PURPOSE<=6, RIVER<=9, TYPE<=6) [RHS<=3]` | #5402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5312 `MATERIAL <- (ERECTED<=9, LOCATION<=1, PURPOSE<=6, TYPE<=9) [RHS<=3]` | #5356, #5455 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5337 `MATERIAL <- (LENGTH<=20, LOCATION<=9, REL-L<=0) [RHS<=3]` | #5367, #5374, #5380, #5458 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5349 `MATERIAL <- (LANES<=0.9, LENGTH<=20, PURPOSE<=6, RIVER<=9, TYPE<=7) [RHS<=3]` | #5420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5361 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=3]` | #5362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5654 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, REL-L<=1, SPAN<=5) [RHS<=0]` | #5489, #5581, #5666, #5688, #5716, #5777, #5833, #5841, #5879, #5900, #5928, #5985, #6011, #6027 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=MATERIAL, soglia 0 | #5490 `MATERIAL <- (CLEAR-G<=9, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #6010 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5940 `MATERIAL <- (LENGTH<=80, LOCATION<=7, PURPOSE<=6, REL-L<=0, SPAN<=5) [RHS<=0]` | #5508, #5554, #5655, #5656, #5658, #5793, #5796, #5859, #5870, #5896, #5897, #5948, #5949 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #6008 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #5509, #5534, #5556, #5615, #5642, #5644, #5645, #5648, #5715, #5732, #5733, #5735, #5783, #5804, #5821, #5857, #5874, #5875, #5876, #5914, #5946, #6019, #6020, #6021 | condizione ridondante × 24 |
| RHS=MATERIAL, soglia 0 | #5687 `MATERIAL <- (LANES<=0.9, LOCATION<=0, REL-L<=0, TYPE<=3) [RHS<=0]` | #5522, #5613, #5786, #5787, #5807, #5811, #5858, #5864, #5865, #5884, #5901, #6009 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5523 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #5531, #5714, #5829 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #5536 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=6, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #5830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5544 `MATERIAL <- (ID<=1, LENGTH<=80, LOCATION<=9, PURPOSE<=7, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #5853, #5931, #5933, #6006 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5557 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5994, #5995 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5943 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #5558, #5727 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5908 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, TYPE<=5) [RHS<=0]` | #5608, #5668, #5917, #5937, #6036 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5616 `MATERIAL <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5617, #5823, #5923 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5620 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=9, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #5660, #5690, #5691, #5877, #5902 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5643 `MATERIAL <- (CLEAR-G<=9, LENGTH<=30, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #5822 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5657 `MATERIAL <- (CLEAR-G<=9, LENGTH<=80, LOCATION<=7, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #5661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5966 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #5993 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #6032 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, TYPE<=5) [RHS<=0]` | #6003 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6074 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=9) [RHS<=6]` | #6040, #6047, #6077, #6132, #6149, #6186, #6220 | condizione ridondante × 7 |
| RHS=SPAN, soglia 6 | #6062 `SPAN <- (LENGTH<=90, LOCATION<=3, REL-L<=0) [RHS<=6]` | #6041, #6044, #6129 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #6042 `SPAN <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6121, #6190, #6206 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6043 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, PURPOSE<=6, REL-L<=9, RIVER<=9) [RHS<=6]` | #6081, #6157 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6063 `SPAN <- (LENGTH<=40, LOCATION<=9, REL-L<=0) [RHS<=6]` | #6045, #6100, #6198 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=SPAN, soglia 6 | #6048 `SPAN <- (ERECTED<=1, ID<=1, LANES<=0.9, LOCATION<=5, PURPOSE<=6, T-OR-D<=9) [RHS<=6]` | #6059, #6078, #6152, #6165, #6171 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6082 `SPAN <- (ERECTED<=0, RIVER<=9) [RHS<=6]` | #6049, #6064, #6193, #6196 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #6050 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=1) [RHS<=6]` | #6201, #6211 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6051 `SPAN <- (ID<=1, LENGTH<=50, PURPOSE<=6) [RHS<=6]` | #6052, #6162 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6139 `SPAN <- (ERECTED<=5, ID<=1, LANES<=0.9, LOCATION<=3, REL-L<=1) [RHS<=6]` | #6053 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6216 `SPAN <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6) [RHS<=6]` | #6054, #6089 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6104 `SPAN <- (ERECTED<=1, LOCATION<=5, PURPOSE<=3, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6056, #6096, #6097, #6207 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #6057 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=3, MATERIAL<=2, REL-L<=9) [RHS<=6]` | #6213 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6058 `SPAN <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #6071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6163 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #6060, #6107, #6113, #6181, #6202, #6212 | condizione ridondante × 6 |
| RHS=SPAN, soglia 6 | #6065 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=3, PURPOSE<=6, T-OR-D<=9) [RHS<=6]` | #6194, #6195 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6119 `SPAN <- (ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, TYPE<=7) [RHS<=6]` | #6066, #6191, #6200 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6068 `SPAN <- (ERECTED<=3, LOCATION<=2, REL-L<=0, TYPE<=4) [RHS<=6]` | #6090, #6122, #6140, #6146, #6167 | condizione ridondante × 5 |
| RHS=SPAN, soglia 6 | #6072 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=7, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6117, #6118 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6073 `SPAN <- (ERECTED<=6, LANES<=0.9, LOCATION<=3, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6116, #6166 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6083 `SPAN <- (ERECTED<=3, LOCATION<=7, PURPOSE<=3, REL-L<=0, RIVER<=9) [RHS<=6]` | #6079, #6105, #6123, #6125, #6126, #6143, #6144, #6161, #6170, #6176, #6177, #6183, #6189 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=SPAN, soglia 6 | #6179 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=3, REL-L<=1, RIVER<=9) [RHS<=6]` | #6085, #6208 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6182 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=4, REL-L<=1, RIVER<=9) [RHS<=6]` | #6086 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6087 `SPAN <- (ID<=1, LENGTH<=90, LOCATION<=9, PURPOSE<=6) [RHS<=6]` | #6151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6217 `SPAN <- (LENGTH<=90, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #6088, #6120, #6185, #6214 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=SPAN, soglia 6 | #6095 `SPAN <- (CLEAR-G<=9, LOCATION<=0, PURPOSE<=5, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6187 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=3, MATERIAL<=2, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6101 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6102 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6103 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6106 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=2, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6153 `SPAN <- (ID<=1, LOCATION<=3, PURPOSE<=3, REL-L<=0, RIVER<=9, TYPE<=7) [RHS<=6]` | #6109, #6154 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6114 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=2, T-OR-D<=9) [RHS<=6]` | #6204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6203 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=3, REL-L<=1) [RHS<=6]` | #6128, #6209, #6223 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #6130 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=3, PURPOSE<=6, REL-L<=9, RIVER<=9, TYPE<=4) [RHS<=6]` | #6131, #6159 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6136 `SPAN <- (LENGTH<=20, LOCATION<=2) [RHS<=6]` | #6192 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6145 `SPAN <- (ERECTED<=6, LANES<=0.9, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #6148 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6150 `SPAN <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=9) [RHS<=6]` | #6155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6221 `SPAN <- (ERECTED<=3, LENGTH<=90) [RHS<=6]` | #6222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 4 | #6226 `SPAN <- (ERECTED<=1, ID<=1, LENGTH<=70) [RHS<=4]` | #6225 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #6283 `SPAN <- (ERECTED<=0, ID<=1, LANES<=0.9, LOCATION<=8) [RHS<=0]` | #6252, #6267, #6268, #6279, #6326, #6365, #6388, #6420, #6495, #6499 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #6253 `SPAN <- (ERECTED<=0, LENGTH<=90, RIVER<=9) [RHS<=0]` | #6254, #6307, #6344, #6350, #6366, #6374, #6376, #6377, #6378, #6395, #6428, #6461, #6527 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 6 |
| RHS=SPAN, soglia 0 | #6270 `SPAN <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=1, PURPOSE<=7) [RHS<=0]` | #6343, #6469 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #6276 `SPAN <- (CLEAR-G<=9, ERECTED<=6, LANES<=0.9, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #6316, #6318, #6319, #6322, #6324, #6354, #6355, #6403, #6494 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=SPAN, soglia 0 | #6385 `SPAN <- (ERECTED<=3, LOCATION<=1, REL-L<=0, T-OR-D<=9, TYPE<=4) [RHS<=0]` | #6281, #6399, #6401, #6521 | condizione ridondante × 4 |
| RHS=SPAN, soglia 0 | #6419 `SPAN <- (ERECTED<=1, ID<=1, LENGTH<=70, MATERIAL<=4) [RHS<=0]` | #6288, #6415, #6534 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6303 `SPAN <- (ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, TYPE<=5) [RHS<=0]` | #6304, #6349, #6371, #6405, #6460, #6489, #6490, #6503, #6530 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6342 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=9, T-OR-D<=9) [RHS<=0]` | #6458 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6484 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=1, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #6414, #6432, #6532 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6548 `SPAN <- (ERECTED<=1, LENGTH<=30) [RHS<=0]` | #6438, #6479 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6554 `REL-L <- (LENGTH<=60, LOCATION<=9, MATERIAL<=4, TYPE<=6) [RHS<=2]` | #6565, #6624 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6555 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6732 `REL-L <- (ID<=1, LANES<=0.9, MATERIAL<=4, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6557 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6561 `REL-L <- (LENGTH<=30, LOCATION<=9, TYPE<=5) [RHS<=2]` | #6563, #6590, #6612, #6686, #6747, #6759, #6768 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6562 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #6572, #6591, #6592, #6604, #6609, #6613, #6627, #6646, #6666, #6678, #6679, #6682, #6707, #6724, #6726, #6750, #6790 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 2 | #6566 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #6568 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6570 `REL-L <- (ERECTED<=7, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6569, #6581, #6595, #6623, #6642, #6725, #6754, #6756, #6757, #6762, #6791 | condizione ridondante × 11 |
| RHS=REL-L, soglia 2 | #6575 `REL-L <- (LENGTH<=40, RIVER<=9, SPAN<=5, T-OR-D<=9, TYPE<=7) [RHS<=2]` | #6600 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6578 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6576, #6610, #6637, #6662 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #6713 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=9) [RHS<=2]` | #6577, #6599, #6648, #6649, #6659, #6702 | condizione ridondante × 6 |
| RHS=REL-L, soglia 2 | #6683 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #6579, #6667, #6734, #6748 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #6717 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6580, #6633 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6693 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6) [RHS<=2]` | #6584, #6643, #6760, #6780, #6781, #6808 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6585 `REL-L <- (ERECTED<=9, MATERIAL<=4, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6691, #6782, #6799 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #6605 `REL-L <- (LENGTH<=10, MATERIAL<=2, SPAN<=5) [RHS<=2]` | #6586, #6703 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6587 `REL-L <- (LENGTH<=20, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=2]` | #6783 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6593 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=9, MATERIAL<=2, SPAN<=9) [RHS<=2]` | #6701, #6795 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6625 `REL-L <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #6597 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6601 `REL-L <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #6644, #6647, #6688, #6700, #6716, #6741, #6811 | condizione ridondante × 7 |
| RHS=REL-L, soglia 2 | #6602 `REL-L <- (ERECTED<=7, ID<=1, RIVER<=9, SPAN<=9, TYPE<=7) [RHS<=2]` | #6664 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6681 `REL-L <- (ERECTED<=9, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #6603, #6689, #6709, #6718, #6733, #6797 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6736 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #6606, #6620 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6656 `REL-L <- (ERECTED<=1, ID<=1, LOCATION<=9, T-OR-D<=9) [RHS<=2]` | #6616, #6786 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6619 `REL-L <- (ERECTED<=7, ID<=1, MATERIAL<=2, RIVER<=9, SPAN<=9) [RHS<=2]` | #6758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6663 `REL-L <- (LENGTH<=20, MATERIAL<=2, SPAN<=5, T-OR-D<=9) [RHS<=2]` | #6622 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6676 `REL-L <- (ERECTED<=7, LENGTH<=30, LOCATION<=9) [RHS<=2]` | #6629, #6696, #6705, #6729, #6785 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6660 `REL-L <- (ID<=1, LENGTH<=90, TYPE<=4) [RHS<=2]` | #6630 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6721 `REL-L <- (LENGTH<=30, LOCATION<=9, MATERIAL<=4) [RHS<=2]` | #6636, #6746, #6812 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6645 `REL-L <- (ID<=1, LENGTH<=90, LOCATION<=9, MATERIAL<=4) [RHS<=2]` | #6738, #6770 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6723 `REL-L <- (ERECTED<=9, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6668, #6737 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6680 `REL-L <- (ERECTED<=4, LENGTH<=90, LOCATION<=9) [RHS<=2]` | #6670, #6671 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6672 `REL-L <- (LANES<=0.9, LOCATION<=9, MATERIAL<=4, PURPOSE<=6, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6764 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6739 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #6673, #6771, #6806 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6720 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #6685, #6731, #6743, #6761, #6765, #6784, #6792 | condizione ridondante × 7 |
| RHS=REL-L, soglia 2 | #6695 `REL-L <- (CLEAR-G<=9, LANES<=0.9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6699 `REL-L <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=9, RIVER<=9) [RHS<=2]` | #6774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6712 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=2]` | #6775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6727 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6740 `REL-L <- (ERECTED<=5, LOCATION<=4, MATERIAL<=4, T-OR-D<=9) [RHS<=2]` | #6742, #6787 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6749 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, TYPE<=7) [RHS<=2]` | #6807 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6751 `REL-L <- (LENGTH<=70, LOCATION<=9, MATERIAL<=4, RIVER<=9) [RHS<=2]` | #6769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6766 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=9) [RHS<=2]` | #6800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6767 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=9) [RHS<=2]` | #6801 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6825 `REL-L <- (LENGTH<=20, LOCATION<=6, TYPE<=4) [RHS<=1]` | #6816, #6849, #6878, #6891, #6893, #6894, #6895, #6907, #6946, #6963, #6966, #6975, #6979, #7026, #7033, #7043, #7060, #7075, #7082, #7123, #7132 | condizione ridondante × 21 |
| RHS=REL-L, soglia 1 | #6871 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #6819, #6842, #6866, #6867, #6877, #7047, #7091, #7130 | condizione ridondante × 8 |
| RHS=REL-L, soglia 1 | #6915 `REL-L <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #6840 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #6929 `REL-L <- (LENGTH<=10, RIVER<=1, TYPE<=4) [RHS<=1]` | #6848, #7020, #7122, #7131 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #6859 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #6860, #6872, #6873, #6954, #6955 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7068 `REL-L <- (ERECTED<=1, ID<=1, LANES<=0.9, LOCATION<=9, T-OR-D<=9) [RHS<=1]` | #6874, #6909 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #6890 `REL-L <- (ERECTED<=9, LENGTH<=90, LOCATION<=9, TYPE<=4) [RHS<=1]` | #6892, #6900, #6906, #6908, #6976, #7071, #7073, #7079, #7083, #7084, #7137 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 1 | #7027 `REL-L <- (LENGTH<=20, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=1]` | #6925, #7063, #7074, #7090, #7117 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #6980 `REL-L <- (LENGTH<=10, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=1]` | #7118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7030 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=1]` | #7031, #7107, #7108 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7088 `REL-L <- (ERECTED<=5, LOCATION<=1, TYPE<=5) [RHS<=1]` | #7053, #7054, #7089, #7116 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7216 `REL-L <- (ERECTED<=5, LENGTH<=30, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #7146, #7166, #7167, #7168, #7169, #7170, #7213, #7218, #7219, #7220, #7225, #7241, #7242, #7243, #7248, #7250, #7251, #7255, #7256, #7257, #7258, #7259, #7260, #7266, #7268, #7280, #7281, #7287, #7289, #7292, #7293, #7295, #7298, #7303, #7304, #7311, #7314, #7339, #7344, #7345, #7370, #7377, #7380, #7384, #7403, #7404, #7412, #7413, #7432, #7445, #7446, #7468, #7475, #7476, #7477, #7479, #7481, #7488, #7489, #7497, #7509, #7513, #7514, #7515, #7516, #7527, #7528, #7538, #7539, #7544, #7547, #7549, #7552, #7553, #7554, #7555, #7556, #7557, #7562, #7563, #7569, #7576, #7580, #7581, #7585, #7587, #7591, #7592, #7607, #7609, #7621, #7623, #7624, #7628, #7629, #7630, #7647, #7648, #7649, #7656, #7666, #7669, #7670, #7676 | condizione ridondante × 95; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=REL-L, soglia 0 | #7176 `REL-L <- (ERECTED<=9, LOCATION<=0, MATERIAL<=4) [RHS<=0]` | #7301, #7593 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7186 `REL-L <- (LENGTH<=10, RIVER<=9, SPAN<=3, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #7270 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7308 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=2, MATERIAL<=4) [RHS<=0]` | #7187, #7261, #7263, #7482, #7485, #7524, #7614, #7615 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7210 `REL-L <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7211, #7226, #7227, #7312, #7313, #7505, #7506, #7542, #7567, #7568, #7606 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #7214 `REL-L <- (ERECTED<=9, LENGTH<=30, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7367 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7517 `REL-L <- (LENGTH<=20, PURPOSE<=6, SPAN<=3, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #7317, #7586 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #7683 `TYPE <- (T-OR-D<=9) [RHS<=8]` | #7686, #7699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #7694 `TYPE <- (CLEAR-G<=9, ID<=1, LOCATION<=2) [RHS<=8]` | #7691 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7845 `TYPE <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=7]` | #7701, #7738, #7749, #7769, #7771, #7773, #7782, #7795, #7802, #7804, #7812, #7827, #7840, #7883 | condizione ridondante × 14 |
| RHS=TYPE, soglia 7 | #7716 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=2) [RHS<=7]` | #7702, #7703, #7706, #7722, #7724, #7736, #7746, #7747, #7751, #7754, #7756, #7759, #7762, #7763, #7766, #7767, #7768, #7776, #7777, #7778, #7786, #7791, #7796, #7798, #7799, #7800, #7806, #7810, #7811, #7815, #7817, #7818, #7821, #7822, #7826, #7828, #7829, #7830, #7831, #7834, #7856, #7860, #7862, #7863, #7868, #7869, #7870, #7875, #7876, #7888, #7896, #7898, #7900 | condizione ridondante × 51; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7732 `TYPE <- (ERECTED<=0, PURPOSE<=6, T-OR-D<=9) [RHS<=7]` | #7864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7760 `TYPE <- (ERECTED<=0, LANES<=0.9, RIVER<=9) [RHS<=7]` | #7797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7886 `TYPE <- (ERECTED<=5, LENGTH<=90, MATERIAL<=2) [RHS<=7]` | #7764, #7783, #7814 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #7824 `TYPE <- (LENGTH<=90, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=7]` | #7809, #7820, #7833, #7836, #7838, #7859, #7866, #7873, #7882, #7899 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #7919 `TYPE <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=2) [RHS<=6]` | #7911, #7915, #7916, #7917, #7927, #7931, #7932, #7936, #7941, #7943, #7946, #7948, #7964, #7970, #7975, #7977, #7982, #7985, #7987, #7988, #7992, #8019, #8024, #8033, #8037, #8039, #8053, #8062, #8066, #8070, #8073, #8083, #8090, #8100, #8102, #8105, #8122, #8128, #8137, #8138, #8139, #8140, #8144, #8148, #8150, #8152, #8154, #8159, #8160, #8164, #8165, #8167, #8168, #8174, #8194, #8201, #8202, #8203, #8205, #8206 | condizione ridondante × 59; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7995 `TYPE <- (ERECTED<=0, LANES<=0.9, REL-L<=0) [RHS<=6]` | #7953, #8076 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #7981 `TYPE <- (ERECTED<=0, PURPOSE<=6, REL-L<=1, RIVER<=9) [RHS<=6]` | #8003, #8051 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #8010 `TYPE <- (ERECTED<=0, ID<=1, LANES<=0.9) [RHS<=6]` | #8081 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8125 `TYPE <- (ERECTED<=0, LANES<=0.9, PURPOSE<=6, T-OR-D<=9) [RHS<=6]` | #8143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8265 `TYPE <- (LANES<=0.9, LENGTH<=90, LOCATION<=4, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #8224, #8225, #8232, #8238, #8241, #8242, #8243, #8246, #8250, #8259, #8264, #8266, #8267, #8271, #8273, #8275, #8282, #8283, #8289, #8294, #8298, #8299, #8307, #8311, #8315, #8327, #8328 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 5 | #8252 `TYPE <- (ERECTED<=0, PURPOSE<=6, REL-L<=1, RIVER<=1) [RHS<=5]` | #8274, #8326 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #8592 `TYPE <- (LANES<=0.9, LENGTH<=70, LOCATION<=3, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #8344, #8357, #8397, #8405, #8408, #8412, #8417, #8435, #8436, #8480, #8481, #8492, #8493, #8499, #8546, #8560, #8576, #8624, #8629, #8633, #8636, #8671, #8684, #8685, #8734, #8740, #8767, #8776, #8777, #8796, #8814, #8815, #8824, #8830, #8844, #8863, #8895, #8935 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #8643 `TYPE <- (ERECTED<=0, PURPOSE<=6, RIVER<=1, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #8349 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=TYPE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 7680 | `TYPE <- (LANES<=0.9) [RHS<=8]` | 224 |
| 7699 | `TYPE <- (MATERIAL<=9) [RHS<=8]` | 392 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 68.35%; il minimo è 68.35%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 8961 a 6587 regole riduce il termine quadratico di circa **1.9 volte** ((8961/6587)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 6123 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_42_4/soglia_9/rfd_potate_bridges_42_4_soglia_9.csv`
