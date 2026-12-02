# Potatura semantica delle RFD — bridges_28_3, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_bridges.csv`
- Dataset: `bridges_28_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5381 |
| RFD dopo il pruning | 4547 |
| RFD rimosse | 834 |
| Riduzione | 15.5% |
| Gruppi (RHS, soglia RHS) | 38 |
| Cluster totali | 4547 |
| Cluster con più di una RFD | 133 |
| Cluster da una sola RFD | 4414 |
| RFD con donor set vuoto (non fuse) | 4350 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.40x |

## Lettura del risultato

La riduzione è 15.5% (834 regole su 5381). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 133 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=CLEAR-G, soglia RHS=0. Cluster di 6 regole; rappresentante scelta: #2639 `CLEAR-G <- (LENGTH<=60, LOCATION<=6, MATERIAL<=2, SPAN<=5) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 2563 | `CLEAR-G <- (LENGTH<=60, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | 4 | 7 | 0.5714 | 0.1429 | sbilanciata (somma distanze 0.5714 contro 0.4286) |
| 2639 | `CLEAR-G <- (LENGTH<=60, LOCATION<=6, MATERIAL<=2, SPAN<=5) [RHS<=0]` | 4 | 7 | 0.4286 | 0.0000 | **rappresentante** |
| 2753 | `CLEAR-G <- (LENGTH<=60, LOCATION<=6, MATERIAL<=2, SPAN<=5, T-OR-D<=6) [RHS<=0]` | 5 | 7 | 0.4286 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #2753 ha 5 attributi LHS contro 4 di #2639, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=CLEAR-G, soglia RHS=0. Cluster di 6 regole; rappresentante scelta: #2472 `CLEAR-G <- (LENGTH<=30, MATERIAL<=4, RIVER<=1, TYPE<=5) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 2472 | `CLEAR-G <- (LENGTH<=30, MATERIAL<=4, RIVER<=1, TYPE<=5) [RHS<=0]` | 4 | 5 | 0.2000 | 0.0000 | **rappresentante** |
| 2504 | `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, REL-L<=1, RIVER<=6) [RHS<=0]` | 4 | 4 | 1.0000 | 0.2000 | sbilanciata (somma distanze 1.0000 contro 0.2000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #2472 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #2504 (1.0000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=PURPOSE, soglia 6 | #1395 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, TYPE<=6) [RHS<=6]` | #1409 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1720 `PURPOSE <- (ERECTED<=6, LOCATION<=1, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #1446, #1447, #1511, #1538, #1539, #1626, #1656, #1812 | condizione ridondante × 8 |
| RHS=PURPOSE, soglia 0 | #1466 `PURPOSE <- (ERECTED<=0, ID<=1, LANES<=0.6, MATERIAL<=4) [RHS<=0]` | #1485, #1595, #1638, #1641, #1654, #1676 | condizione ridondante × 6 |
| RHS=PURPOSE, soglia 0 | #1481 `PURPOSE <- (ERECTED<=2, ID<=1, LANES<=0.6, LOCATION<=4, MATERIAL<=2) [RHS<=0]` | #1639, #1653, #1667, #1678, #1764, #1804, #1805 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1826 `PURPOSE <- (ID<=1, LENGTH<=60, LOCATION<=0) [RHS<=0]` | #1496, #1546, #1590, #1702 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #1651 `PURPOSE <- (ERECTED<=5, ID<=1, LANES<=0.6, LOCATION<=5, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #1652, #1666, #1803 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #2132 `LANES <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LOCATION<=6, TYPE<=6) [RHS<=0]` | #2031, #2032, #2100, #2355 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #2051 `LANES <- (CLEAR-G<=6, ERECTED<=6, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2040, #2066, #2131, #2291, #2367 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #2202 `LANES <- (ERECTED<=6, LENGTH<=20, TYPE<=5) [RHS<=0]` | #2204, #2231 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2392 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #2391, #2461, #2462, #2706, #2707, #2708, #2764, #2780, #2787 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2393 `CLEAR-G <- (LENGTH<=60, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2397, #2610, #2615, #2616, #2674, #2742, #2775, #2776 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #2394 `CLEAR-G <- (LENGTH<=40, LOCATION<=6, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2396, #2411, #2414, #2419, #2422, #2436, #2444, #2464, #2481, #2485, #2491, #2499, #2506, #2520, #2539, #2551, #2555, #2561, #2564, #2565, #2596, #2611, #2613, #2618, #2619, #2627, #2636, #2648, #2662, #2667, #2668, #2669, #2670, #2675, #2681, #2682, #2683, #2684, #2711, #2712, #2718, #2722, #2723, #2729, #2732, #2738, #2743, #2774, #2791, #2825 | condizione ridondante × 41; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=CLEAR-G, soglia 0 | #2631 `CLEAR-G <- (LENGTH<=10, LOCATION<=6, MATERIAL<=2) [RHS<=0]` | #2395, #2488, #2490, #2598, #2632, #2796 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2442 `CLEAR-G <- (LANES<=0.6, LENGTH<=0, MATERIAL<=4) [RHS<=0]` | #2398, #2399, #2400, #2401, #2402, #2410, #2431, #2440, #2445, #2450, #2452, #2465, #2466, #2467, #2470, #2473, #2476, #2479, #2492, #2493, #2502, #2507, #2509, #2517, #2524, #2525, #2529, #2531, #2533, #2534, #2537, #2558, #2571, #2593, #2599, #2601, #2602, #2603, #2606, #2612, #2623, #2624, #2625, #2633, #2641, #2645, #2646, #2650, #2655, #2658, #2659, #2660, #2677, #2710, #2725, #2728, #2755, #2758, #2759, #2769, #2783, #2794, #2816, #2820, #2822, #2823, #2835 | condizione ridondante × 62; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #2745 `CLEAR-G <- (ID<=1, LANES<=0.6, LOCATION<=1, REL-L<=0) [RHS<=0]` | #2403, #2408, #2412, #2458, #2478, #2629, #2638, #2804 | condizione ridondante × 8 |
| RHS=CLEAR-G, soglia 0 | #2841 `CLEAR-G <- (ERECTED<=6, LENGTH<=0) [RHS<=0]` | #2406, #2413, #2475, #2560, #2607, #2620, #2628, #2654, #2656, #2737, #2782, #2818 | condizione ridondante × 12 |
| RHS=CLEAR-G, soglia 0 | #2415 `CLEAR-G <- (ERECTED<=5, LENGTH<=60, RIVER<=1) [RHS<=0]` | #2428, #2573, #2651, #2661, #2685, #2698, #2699, #2700, #2701, #2703, #2760, #2761, #2798 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2416 `CLEAR-G <- (ERECTED<=6, LENGTH<=50, RIVER<=1) [RHS<=0]` | #2417, #2513, #2522, #2566, #2592, #2621, #2802 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2614 `CLEAR-G <- (LENGTH<=60, LOCATION<=6, REL-L<=0, TYPE<=4) [RHS<=0]` | #2418, #2427, #2439, #2480, #2482, #2577, #2687, #2744, #2762, #2773, #2792, #2819 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #2622 `CLEAR-G <- (ERECTED<=6, LENGTH<=40, TYPE<=5) [RHS<=0]` | #2420, #2425, #2437, #2457, #2498, #2514, #2521, #2550, #2554, #2567, #2597, #2605, #2644, #2733, #2741, #2801, #2803 | condizione ridondante × 17 |
| RHS=CLEAR-G, soglia 0 | #2438 `CLEAR-G <- (ID<=1, LENGTH<=60, SPAN<=5, TYPE<=3) [RHS<=0]` | #2421, #2433, #2456, #2477, #2483, #2486, #2510, #2528, #2548, #2559, #2580, #2581, #2657, #2673, #2695, #2784, #2799, #2830, #2833 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #2693 `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, RIVER<=6, T-OR-D<=6) [RHS<=0]` | #2426 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2511 `CLEAR-G <- (ID<=2, LENGTH<=20, MATERIAL<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #2429, #2579, #2608, #2678, #2715, #2824 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2639 `CLEAR-G <- (LENGTH<=60, LOCATION<=6, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #2430, #2495, #2563, #2753, #2790 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #2469 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | #2432, #2543, #2591 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #2512 `CLEAR-G <- (ERECTED<=6, LANES<=0.6, LENGTH<=40, REL-L<=1) [RHS<=0]` | #2434, #2446, #2546, #2587, #2594, #2814, #2836 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2837 `CLEAR-G <- (LANES<=0.6, LENGTH<=40, LOCATION<=4, TYPE<=4) [RHS<=0]` | #2435, #2443, #2497, #2500, #2519, #2526, #2547, #2552, #2553, #2562, #2576, #2586, #2595, #2663, #2704, #2716, #2734, #2736, #2746, #2747, #2748, #2750, #2751, #2754, #2767, #2771, #2800 | condizione ridondante × 27 |
| RHS=CLEAR-G, soglia 0 | #2649 `CLEAR-G <- (ID<=1, LOCATION<=0, TYPE<=3) [RHS<=0]` | #2441, #2448, #2578, #2652, #2806 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #2724 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #2451, #2471, #2757 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #2781 `CLEAR-G <- (ERECTED<=6, LENGTH<=40, REL-L<=0) [RHS<=0]` | #2453, #2468, #2484, #2516, #2530, #2557, #2584, #2626, #2634, #2637, #2653, #2692, #2713, #2717, #2721, #2726, #2730, #2770, #2829 | condizione ridondante × 19 |
| RHS=CLEAR-G, soglia 0 | #2503 `CLEAR-G <- (LENGTH<=60, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #2454, #2494, #2508, #2588, #2590, #2786, #2788, #2810, #2813 | condizione ridondante × 9 |
| RHS=CLEAR-G, soglia 0 | #2472 `CLEAR-G <- (LENGTH<=30, MATERIAL<=4, RIVER<=1, TYPE<=5) [RHS<=0]` | #2455, #2504, #2505, #2589, #2812 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2459 `CLEAR-G <- (LANES<=0.6, LENGTH<=60, MATERIAL<=4, T-OR-D<=6, TYPE<=5) [RHS<=0]` | #2527, #2688, #2689, #2690 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #2460 `CLEAR-G <- (LANES<=0.6, LENGTH<=40, MATERIAL<=4, T-OR-D<=6, TYPE<=6) [RHS<=0]` | #2647, #2691, #2752, #2842 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2821 `CLEAR-G <- (LENGTH<=60, REL-L<=1, SPAN<=3, TYPE<=3) [RHS<=0]` | #2463, #2545, #2686, #2777, #2778 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #2600 `CLEAR-G <- (LENGTH<=60, LOCATION<=1, REL-L<=0) [RHS<=0]` | #2518, #2535, #2630, #2679, #2680, #2719, #2789, #2838 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2568 `CLEAR-G <- (LENGTH<=30, LOCATION<=6, MATERIAL<=2, T-OR-D<=6) [RHS<=0]` | #2523, #2538, #2666, #2676, #2793, #2807, #2809 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #2694 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, RIVER<=1, T-OR-D<=6) [RHS<=0]` | #2540, #2541, #2544, #2697 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #2795 `CLEAR-G <- (LENGTH<=60, LOCATION<=1, MATERIAL<=4, PURPOSE<=6) [RHS<=0]` | #2549, #2609, #2709, #2768, #2797, #2805 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #2569 `CLEAR-G <- (LENGTH<=60, LOCATION<=2, MATERIAL<=4, T-OR-D<=6) [RHS<=0]` | #2640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2570 `CLEAR-G <- (LENGTH<=30, LOCATION<=3, MATERIAL<=4, T-OR-D<=6) [RHS<=0]` | #2665, #2731 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2572 `CLEAR-G <- (ERECTED<=3, LENGTH<=60, LOCATION<=6) [RHS<=0]` | #2574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2834 `CLEAR-G <- (LANES<=0.6, LENGTH<=30, LOCATION<=1, TYPE<=6) [RHS<=0]` | #2671, #2672, #2714, #2772 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #2749 `CLEAR-G <- (ID<=1, LANES<=0.6, LOCATION<=1, MATERIAL<=4, T-OR-D<=6) [RHS<=0]` | #2828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2763 `CLEAR-G <- (LENGTH<=20, REL-L<=0, RIVER<=6, TYPE<=6) [RHS<=0]` | #2779 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2843 `T-OR-D <- (CLEAR-G<=6, ID<=1, LANES<=0.6, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #3038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3014 `T-OR-D <- (LANES<=0.6, LENGTH<=60, SPAN<=5, TYPE<=5) [RHS<=0]` | #2844, #2885, #2886, #2897, #2970, #2998, #2999, #3026, #3027, #3054, #3055, #3100, #3106, #3108, #3119, #3120, #3129, #3130, #3147, #3148, #3162, #3221 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #2848 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #2852, #3139 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2857 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=4, PURPOSE<=6, REL-L<=6, TYPE<=5) [RHS<=0]` | #2935, #3074, #3157 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2858 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=6, PURPOSE<=6, REL-L<=6, TYPE<=4) [RHS<=0]` | #2936, #3158 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2902 `T-OR-D <- (CLEAR-G<=6, ERECTED<=0, LANES<=0.6, LOCATION<=2) [RHS<=0]` | #2864, #2887, #2888, #2890, #2893, #2894, #2895, #2896, #2903, #2921, #3017, #3018, #3041, #3043, #3069, #3070, #3121, #3125, #3137, #3142, #3169, #3181, #3187, #3188, #3225 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=T-OR-D, soglia 0 | #2908 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=6, SPAN<=6) [RHS<=0]` | #2865, #2866, #2867, #2868, #2876, #2880, #2882, #2931, #2934, #2948, #2949, #2950, #2951, #2952, #2986, #3023, #3024, #3025, #3103, #3104, #3201 | condizione ridondante × 21 |
| RHS=T-OR-D, soglia 0 | #2870 `T-OR-D <- (ID<=1, LANES<=0.6, PURPOSE<=6, REL-L<=1, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=0]` | #3105 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2916 `T-OR-D <- (ERECTED<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=0]` | #2875, #2919, #2932, #2933, #2971, #2975, #2977, #2987, #2988, #3057, #3059, #3086, #3131, #3152, #3203 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #2892 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #2884, #2991, #2992, #3156 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #2898 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=0) [RHS<=0]` | #3193 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2954 `T-OR-D <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=6, TYPE<=4) [RHS<=0]` | #2905, #2973, #2982, #3191 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3033 `T-OR-D <- (CLEAR-G<=6, LENGTH<=40, LOCATION<=2, SPAN<=5) [RHS<=0]` | #2913, #3062, #3199, #3206 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3150 `T-OR-D <- (ERECTED<=3, LOCATION<=3, PURPOSE<=6, SPAN<=6, TYPE<=5) [RHS<=0]` | #2920, #2972, #3012, #3067, #3195 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #2924 `T-OR-D <- (ERECTED<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #2947, #2966, #2968, #3036, #3094, #3143, #3144, #3146, #3176, #3177, #3180, #3189 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #3015 `T-OR-D <- (CLEAR-G<=6, ID<=1, LENGTH<=10) [RHS<=0]` | #2925, #3035, #3116, #3117, #3153, #3215 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #2993 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #2953, #3089 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3213 `T-OR-D <- (CLEAR-G<=6, LENGTH<=20, TYPE<=4) [RHS<=0]` | #2955, #3214 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2959 `T-OR-D <- (LANES<=0.6, LOCATION<=0, REL-L<=1, SPAN<=6) [RHS<=0]` | #3060, #3081 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2969 `T-OR-D <- (LENGTH<=0, TYPE<=4) [RHS<=0]` | #2963, #3197 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2964 `T-OR-D <- (ERECTED<=2, ID<=1, LANES<=0.6, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=0]` | #3044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3196 `T-OR-D <- (ERECTED<=1, ID<=1, LANES<=0.6, REL-L<=0, TYPE<=4) [RHS<=0]` | #2965 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3085 `T-OR-D <- (LANES<=0.6, LENGTH<=50, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #2981, #3122, #3124 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #3154 `T-OR-D <- (CLEAR-G<=6, ID<=2, LENGTH<=30, TYPE<=4) [RHS<=0]` | #2994 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3042 `T-OR-D <- (ERECTED<=2, LOCATION<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #3087, #3202, #3226 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #3050 `T-OR-D <- (CLEAR-G<=6, LENGTH<=30, SPAN<=5, TYPE<=5) [RHS<=0]` | #3185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3051 `T-OR-D <- (ERECTED<=0, ID<=1, LANES<=0.6, TYPE<=4) [RHS<=0]` | #3092, #3123, #3140, #3170, #3182 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #3084 `T-OR-D <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #3186 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3141 `T-OR-D <- (ERECTED<=3, LOCATION<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #3088, #3093, #3212 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #3102 `T-OR-D <- (ERECTED<=1, LANES<=0.6, SPAN<=5, TYPE<=4) [RHS<=0]` | #3179 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #3229 `MATERIAL <- (T-OR-D<=6) [RHS<=5]` | #3233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #3240 `MATERIAL <- (CLEAR-G<=6, ID<=1, LOCATION<=2) [RHS<=5]` | #3237 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3245 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60) [RHS<=3]` | #3347 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3300 `MATERIAL <- (ERECTED<=6, LANES<=0.6, LENGTH<=60) [RHS<=3]` | #3246, #3250, #3265, #3266, #3272, #3308, #3312, #3314, #3332, #3333, #3334, #3350, #3355, #3357, #3360 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #3255 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, SPAN<=3) [RHS<=3]` | #3285, #3287, #3296, #3306, #3327, #3329, #3336, #3358 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3274 `MATERIAL <- (CLEAR-G<=6, LENGTH<=40, PURPOSE<=6, REL-L<=6, TYPE<=6) [RHS<=3]` | #3277, #3305, #3321, #3344 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3276 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #3304, #3346 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3303 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, RIVER<=6, SPAN<=3) [RHS<=3]` | #3343 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3371 `MATERIAL <- (ERECTED<=1, LENGTH<=60, SPAN<=3) [RHS<=0]` | #3384, #3387, #3395, #3406, #3413, #3423, #3435, #3439, #3441, #3448, #3453, #3458, #3470, #3483, #3486, #3496, #3501, #3509, #3511, #3515, #3519, #3520, #3527, #3537, #3540, #3546, #3556, #3569, #3575, #3577, #3580, #3586, #3596, #3598, #3618, #3622, #3635, #3638, #3640, #3643, #3653, #3655, #3657, #3661, #3667, #3674, #3676, #3679 | condizione ridondante × 42; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=MATERIAL, soglia 0 | #3418 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3393, #3444, #3463, #3467, #3476, #3489, #3491, #3493, #3500, #3503, #3548, #3549, #3589, #3592, #3611, #3659 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3408 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #3680 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3455 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #3469, #3473, #3506, #3513, #3564, #3579, #3599, #3604, #3607, #3633, #3636, #3639, #3648 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #3739 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #3687, #3690, #3691, #3706, #3707, #3708, #3740, #3770 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3700 `SPAN <- (LENGTH<=40, PURPOSE<=6, RIVER<=6) [RHS<=6]` | #3719, #3730, #3844 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3705 `SPAN <- (ERECTED<=3, ID<=1, LANES<=0.6, MATERIAL<=2, PURPOSE<=6, REL-L<=6, RIVER<=6) [RHS<=6]` | #3785 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3717 `SPAN <- (ERECTED<=6, LANES<=0.6, LOCATION<=3, PURPOSE<=6, RIVER<=6, T-OR-D<=6) [RHS<=6]` | #3759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3718 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=6) [RHS<=6]` | #3720, #3817, #3847 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #3721 `SPAN <- (ERECTED<=2, ID<=1, LANES<=0.6, PURPOSE<=6, REL-L<=6, RIVER<=6) [RHS<=6]` | #3797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3735 `SPAN <- (CLEAR-G<=6, LOCATION<=0, PURPOSE<=6, T-OR-D<=6, TYPE<=4) [RHS<=6]` | #3736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3763 `SPAN <- (ID<=1, LOCATION<=3, MATERIAL<=2, PURPOSE<=3, REL-L<=0, RIVER<=6) [RHS<=6]` | #3748, #3786, #3787, #3815 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #3771 `SPAN <- (LENGTH<=20, LOCATION<=2) [RHS<=6]` | #3816, #3841 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3772 `SPAN <- (ERECTED<=4, ID<=1, LANES<=0.6, PURPOSE<=6, RIVER<=6, T-OR-D<=6, TYPE<=5) [RHS<=6]` | #3820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3795 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #3788 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3791 `SPAN <- (LANES<=0.6, LOCATION<=0, MATERIAL<=2, T-OR-D<=6) [RHS<=6]` | #3793 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4110 `REL-L <- (LANES<=0.6, LOCATION<=0, MATERIAL<=4) [RHS<=2]` | #4088, #4142 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4091 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4176 `REL-L <- (ERECTED<=6, ID<=1, SPAN<=5, TYPE<=4) [RHS<=2]` | #4093, #4094, #4108, #4113, #4143, #4172, #4184, #4224 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4096 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=6, SPAN<=6) [RHS<=2]` | #4225 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4230 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #4097, #4121, #4194, #4206 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #4100 `REL-L <- (CLEAR-G<=6, LANES<=0.6, RIVER<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4122 `REL-L <- (CLEAR-G<=6, LENGTH<=10, SPAN<=5, TYPE<=6) [RHS<=2]` | #4102, #4123, #4165 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4106 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4177, #4197 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4116 `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4128, #4198 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4160 `REL-L <- (ERECTED<=6, SPAN<=5, TYPE<=4) [RHS<=2]` | #4124, #4136, #4137, #4182, #4221 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #4141 `REL-L <- (ERECTED<=6, LOCATION<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4145, #4147, #4234 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4188 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=6) [RHS<=2]` | #4149 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4215 `REL-L <- (CLEAR-G<=6, LENGTH<=60, RIVER<=6, TYPE<=5) [RHS<=2]` | #4151, #4204, #4236 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #4152 `REL-L <- (ERECTED<=2, LOCATION<=6, PURPOSE<=6, SPAN<=6) [RHS<=2]` | #4156, #4229, #4239 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #4189 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=6) [RHS<=2]` | #4153 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4227 `REL-L <- (ERECTED<=5, LOCATION<=3, SPAN<=6) [RHS<=2]` | #4154 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4159 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=6, SPAN<=6) [RHS<=2]` | #4214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4228 `REL-L <- (ERECTED<=2, LOCATION<=4, SPAN<=6) [RHS<=2]` | #4196, #4201 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #4266 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=6, T-OR-D<=6, TYPE<=5) [RHS<=1]` | #4243, #4252, #4256, #4257, #4258, #4275, #4288, #4307, #4334, #4341, #4355, #4364, #4376, #4407, #4426, #4444 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #4248 `REL-L <- (CLEAR-G<=6, ERECTED<=6, ID<=1, LANES<=0.6, RIVER<=6, T-OR-D<=6, TYPE<=4) [RHS<=1]` | #4403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4264 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=3, T-OR-D<=6, TYPE<=4) [RHS<=1]` | #4278, #4298, #4312, #4313, #4314, #4324, #4326, #4333, #4363, #4375, #4392, #4443, #4470 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #4265 `REL-L <- (ERECTED<=4, ID<=1, LOCATION<=4, T-OR-D<=6, TYPE<=5) [RHS<=1]` | #4280, #4300, #4340, #4351, #4401, #4428 | condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #4410 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=1, TYPE<=5) [RHS<=1]` | #4267, #4425 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #4445 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=6, SPAN<=6, TYPE<=5) [RHS<=1]` | #4297, #4301, #4302, #4319, #4325, #4329, #4330, #4331, #4354, #4374, #4391, #4417, #4418, #4420, #4430 | condizione ridondante × 15 |
| RHS=REL-L, soglia 1 | #4437 `REL-L <- (CLEAR-G<=6, ERECTED<=6, ID<=1, LANES<=0.6, LOCATION<=1) [RHS<=1]` | #4342 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4343 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=6, T-OR-D<=6, TYPE<=4) [RHS<=1]` | #4356, #4371, #4377, #4442, #4447 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #4487 `REL-L <- (ERECTED<=6, ID<=1, LANES<=0.6, LOCATION<=2, MATERIAL<=4, T-OR-D<=6) [RHS<=0]` | #4514, #4682, #4775 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #4526 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=1, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #4710, #4727, #4745 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4644 `REL-L <- (CLEAR-G<=6, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #4771 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4857 `TYPE <- (CLEAR-G<=6, ID<=1, LENGTH<=20, LOCATION<=6) [RHS<=6]` | #4825, #4845, #4871, #4942, #4959, #4971, #4978, #4984, #4992 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #4881 `TYPE <- (ID<=1, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #4861, #4913, #4976 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #5001 `TYPE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, REL-L<=1, RIVER<=1, T-OR-D<=6) [RHS<=5]` | #5028 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #5030 `TYPE <- (CLEAR-G<=6, ID<=1, LOCATION<=0, MATERIAL<=2, T-OR-D<=6) [RHS<=5]` | #5032, #5046, #5049 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5209 `TYPE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=0, REL-L<=1, RIVER<=6) [RHS<=0]` | #5081, #5082, #5140, #5168, #5220, #5270, #5348, #5368 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 3227 | `MATERIAL <- (LANES<=0.6) [RHS<=5]` | 58 |
| 3233 | `MATERIAL <- (SPAN<=6) [RHS<=5]` | 88 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 64.47%; il minimo è 64.47%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5381 a 4547 regole riduce il termine quadratico di circa **1.4 volte** ((5381/4547)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 4350 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_28_3/soglia_6/rfd_potate_bridges_28_3_soglia_6.csv`
