# Potatura semantica delle RFD — bridges_70_4, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_bridges.csv`
- Dataset: `bridges_70_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 8961 |
| RFD dopo il pruning | 6679 |
| RFD rimosse | 2282 |
| Riduzione | 25.5% |
| Gruppi (RHS, soglia RHS) | 47 |
| Cluster totali | 6679 |
| Cluster con più di una RFD | 406 |
| Cluster da una sola RFD | 6273 |
| RFD con donor set vuoto (non fuse) | 6051 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.80x |

## Lettura del risultato

La riduzione è 25.5% (2282 regole su 8961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 406 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=TYPE, soglia RHS=7. Cluster di 5 regole; rappresentante scelta: #7746 `TYPE <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 7746 | `TYPE <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | 3 | 11 | 0.0833 | 0.0000 | **rappresentante** |
| 7798 | `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | 4 | 10 | 0.0909 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #7798 ha 4 attributi LHS contro 3 di #7746, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=CLEAR-G, soglia RHS=0. Cluster di 45 regole; rappresentante scelta: #4224 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4224 | `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | 4 | 5 | 0.0000 | 0.0000 | **rappresentante** |
| 4249 | `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | 4 | 8 | 1.0667 | 0.0000 | sbilanciata (somma distanze 1.0667 contro 0.0000) |
| 4274 | `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | 4 | 6 | 1.2667 | 0.0000 | sbilanciata (somma distanze 1.2667 contro 0.0000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #4224 ha la somma di distanze minima (0.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #4274 (1.2667). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=PURPOSE, soglia 8 | #2393 `PURPOSE <- (T-OR-D<=9) [RHS<=8]` | #2394, #2397, #2398, #2399, #2401, #2402 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 7 | #2403 `PURPOSE <- (ERECTED<=6, REL-L<=0, RIVER<=9, SPAN<=5) [RHS<=7]` | #2517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2552 `PURPOSE <- (ERECTED<=3, LENGTH<=10) [RHS<=7]` | #2404, #2419, #2470 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #2405 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #2436 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2446 `PURPOSE <- (LENGTH<=20, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #2407, #2415, #2474, #2483, #2491, #2531 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #2423 `PURPOSE <- (ERECTED<=3, LOCATION<=7, MATERIAL<=4) [RHS<=7]` | #2410, #2442, #2496 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #2553 `PURPOSE <- (ERECTED<=6, LENGTH<=0) [RHS<=7]` | #2413, #2414, #2439, #2515 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #2416 `PURPOSE <- (LENGTH<=90, LOCATION<=1, TYPE<=4) [RHS<=7]` | #2417, #2443, #2444, #2447, #2485, #2533 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #2493 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, LOCATION<=9) [RHS<=7]` | #2424, #2505 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #2426 `PURPOSE <- (ERECTED<=3, ID<=1, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #2475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2545 `PURPOSE <- (ERECTED<=4, RIVER<=9, SPAN<=5) [RHS<=7]` | #2427, #2428, #2456, #2465, #2487, #2497, #2525, #2526 | condizione ridondante × 8 |
| RHS=PURPOSE, soglia 7 | #2437 `PURPOSE <- (ERECTED<=3, ID<=1, LENGTH<=90) [RHS<=7]` | #2459, #2540 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2546 `PURPOSE <- (ERECTED<=6, RIVER<=9, SPAN<=3) [RHS<=7]` | #2440, #2454, #2495, #2534 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #2448 `PURPOSE <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=9, TYPE<=5) [RHS<=7]` | #2503, #2504, #2523 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #2467 `PURPOSE <- (CLEAR-G<=9, ERECTED<=2, RIVER<=9) [RHS<=7]` | #2460, #2492 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #2463 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #2481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2520 `PURPOSE <- (ERECTED<=2, REL-L<=0, RIVER<=9) [RHS<=7]` | #2464, #2486, #2528 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #2466 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #2535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2468 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, ID<=1, LOCATION<=9) [RHS<=7]` | #2480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2511 `PURPOSE <- (ERECTED<=3, LENGTH<=90, REL-L<=0) [RHS<=7]` | #2476, #2502, #2508, #2518 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2536 `PURPOSE <- (ERECTED<=6, LOCATION<=9, SPAN<=5) [RHS<=7]` | #2498 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2500 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #2501 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2509 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #2532 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #2554 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #2567, #2568, #2572, #2573, #2574, #2587, #2588 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 6 | #2570 `PURPOSE <- (ERECTED<=2, LOCATION<=2, REL-L<=0, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #2555, #2556, #2557, #2558, #2559, #2561, #2562, #2563, #2564, #2565, #2566, #2569, #2571, #2577, #2578, #2579, #2581, #2582, #2583, #2584, #2585, #2586, #2589, #2590, #2591 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=PURPOSE, soglia 4 | #2592 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #2594, #2595, #2596, #2598, #2601, #2604, #2607, #2608, #2612, #2613, #2614, #2617 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #2593 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #2597, #2599, #2600, #2605, #2609, #2611, #2616, #2618, #2621 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #2658 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2622, #2623, #2624, #2625, #2628, #2633, #2634, #2635, #2641, #2642, #2643, #2660, #2661, #2672, #2678, #2680, #2681, #2682, #2686, #2690, #2691, #2695, #2696, #2697, #2698, #2701, #2702, #2703, #2704, #2708, #2711, #2725, #2726, #2727, #2735, #2736, #2745, #2753, #2755, #2756, #2774, #2776, #2777, #2778, #2779, #2786, #2792, #2793, #2811, #2812, #2814, #2835, #2837, #2841, #2844, #2845, #2865, #2868, #2869, #2877, #2878, #2880, #2890, #2896, #2897, #2906, #2907, #2908, #2909, #2911, #2916, #2925, #2932, #2936, #2938, #2952, #2953, #2963, #2966, #2968, #2969, #2970, #2976, #2977, #2980, #2983, #2985, #2986, #2987, #2988, #2989, #2990, #2996, #3008, #3013, #3014, #3015, #3016, #3017, #3018, #3021, #3046, #3047, #3059, #3060, #3065, #3066, #3088, #3109, #3116, #3117, #3120, #3128, #3138 | condizione ridondante × 113; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2644 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=9, TYPE<=5) [RHS<=0]` | #2627, #2636, #2655, #2657, #2662, #2663, #2671, #2673, #2684, #2705, #2724, #2747, #2759, #2789, #2794, #2823, #2839, #2881, #2883, #2889, #2905, #2910, #2924, #2930, #2931, #2940, #2941, #2945, #2967, #2981, #2982, #2992, #2993, #2994, #2995, #3007, #3010, #3011, #3012, #3020, #3023, #3024, #3039, #3044, #3048, #3067, #3085, #3087, #3114, #3122, #3129, #3131, #3134, #3139 | condizione ridondante × 47; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=PURPOSE, soglia 0 | #2744 `PURPOSE <- (ERECTED<=5, LOCATION<=5, MATERIAL<=4, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #2629, #2674, #2813, #2815, #2834, #2836, #2838, #2842, #2843, #2863, #2864, #2866, #2867 | condizione ridondante × 13 |
| RHS=PURPOSE, soglia 0 | #2630 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=4) [RHS<=0]` | #2769, #2817, #2818, #2819, #3084, #3118, #3119 | condizione ridondante × 7 |
| RHS=PURPOSE, soglia 0 | #2942 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #2631, #2712, #2716, #2717, #2718, #2765, #2822, #2884, #2899, #2901, #2904, #2914, #2920, #2921, #2922, #2923, #3052, #3097, #3098, #3100, #3101, #3132 | condizione ridondante × 22 |
| RHS=PURPOSE, soglia 0 | #3113 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, LOCATION<=3) [RHS<=0]` | #2637 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2946 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=0, RIVER<=9) [RHS<=0]` | #2638, #2654, #2885, #2917, #2928, #2954, #3092, #3111 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2639 `PURPOSE <- (LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=0]` | #2767, #2820, #2919, #3108 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2645 `PURPOSE <- (ERECTED<=0, LANES<=0.9, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #2656, #2659, #2670, #2679, #2694, #2706, #2757, #2775, #2790, #2826, #2840, #2879, #3036, #3041, #3045, #3049, #3074, #3086, #3115, #3127, #3130, #3137 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #2647 `PURPOSE <- (ERECTED<=3, LENGTH<=20, RIVER<=9) [RHS<=0]` | #2723, #2829, #2830, #2857, #2860, #2862, #2959, #2960, #3002, #3081 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #2652 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=5, REL-L<=0, SPAN<=3) [RHS<=0]` | #2653, #2730, #2731, #2760, #2761, #2947, #2955, #3051 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #2751 `PURPOSE <- (LANES<=0.9, LENGTH<=0, LOCATION<=9, REL-L<=1, SPAN<=5) [RHS<=0]` | #2752, #2927, #3091 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2913 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=2, MATERIAL<=2, SPAN<=9, T-OR-D<=9) [RHS<=0]` | #3089 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2943 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #2915, #3133 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #3034 `PURPOSE <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, REL-L<=1) [RHS<=0]` | #2975, #3107, #3112 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #3142 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=3, TYPE<=7) [RHS<=0]` | #3025 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 80 | #3171 `LENGTH <- (ERECTED<=0, LANES<=0.9, LOCATION<=2, PURPOSE<=6) [RHS<=80]` | #3148, #3149, #3150, #3151, #3152, #3153, #3154, #3155, #3156, #3159, #3160, #3164, #3165, #3166, #3168, #3169, #3173, #3175, #3177, #3178, #3180, #3181, #3185, #3186, #3187, #3189, #3190, #3191 | condizione ridondante × 28 |
| RHS=LENGTH, soglia 80 | #3158 `LENGTH <- (ERECTED<=0, ID<=1, LANES<=0.9, LOCATION<=4, MATERIAL<=4) [RHS<=80]` | #3162, #3163, #3167, #3170, #3172, #3174, #3176, #3179, #3183, #3184, #3188 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LENGTH, soglia 30 | #3209 `LENGTH <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=4, PURPOSE<=6, SPAN<=5) [RHS<=30]` | #3210 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 20 | #3218 `LENGTH <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=2, PURPOSE<=6, TYPE<=6) [RHS<=20]` | #3211, #3213, #3214, #3216, #3219, #3222, #3224, #3226, #3228, #3231, #3232, #3234, #3235, #3236, #3238, #3239, #3241, #3243, #3245, #3246, #3247, #3249, #3251, #3254, #3255, #3257, #3259, #3261, #3262, #3263, #3264, #3266, #3270, #3273, #3274, #3275, #3276, #3277, #3278, #3279, #3281, #3282, #3283, #3285, #3286, #3287, #3289, #3290, #3291, #3294, #3297 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=LENGTH, soglia 20 | #3240 `LENGTH <- (CLEAR-G<=9, ERECTED<=2, LOCATION<=1, REL-L<=0, TYPE<=4) [RHS<=20]` | #3215, #3217, #3221, #3223, #3225, #3227, #3229, #3242, #3244, #3256, #3258, #3267, #3272, #3284, #3288, #3292, #3295, #3296, #3298 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LENGTH, soglia 20 | #3237 `LENGTH <- (CLEAR-G<=9, ERECTED<=1, LANES<=0.9, LOCATION<=1, REL-L<=0) [RHS<=20]` | #3248, #3250, #3260, #3293 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LENGTH, soglia 0 | #3325 `LENGTH <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LOCATION<=4, PURPOSE<=6) [RHS<=0]` | #3299, #3306, #3316, #3335, #3339, #3342, #3343, #3350, #3369, #3370, #3371, #3372, #3374, #3377, #3387, #3388, #3390, #3391, #3392, #3397, #3404, #3414, #3419, #3425 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3711 `LANES <- (ID<=1, LENGTH<=90, LOCATION<=0, T-OR-D<=9) [RHS<=0]` | #3441, #3446, #3545, #3612, #3632, #3657, #3662, #3773, #3828, #3883, #3917, #3933, #3956, #3991, #4043, #4072 | condizione ridondante × 16 |
| RHS=LANES, soglia 0 | #4030 `LANES <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=4, TYPE<=5) [RHS<=0]` | #3442, #3443, #3476, #3494, #3495, #3536, #3546, #3596, #3642, #3646, #3647, #3648, #3727, #3728, #3729, #3842, #3897, #3898, #3899, #3900, #3902, #3906, #3928, #3938, #3939, #3940, #3955, #3999, #4001, #4002, #4048, #4049, #4070, #4071, #4098, #4112, #4113, #4114 | condizione ridondante × 38 |
| RHS=LANES, soglia 0 | #3487 `LANES <- (ID<=1, LENGTH<=90, LOCATION<=1, MATERIAL<=2, T-OR-D<=9) [RHS<=0]` | #3454, #3515, #3516, #3519, #3525, #3531, #3532, #3540, #3544, #3597, #3613, #3656, #3661, #3665, #3717, #3789, #3836, #3888, #3918, #3937, #3969, #3997, #4027, #4044 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #4040 `LANES <- (LENGTH<=80, LOCATION<=1, PURPOSE<=6, T-OR-D<=9, TYPE<=4) [RHS<=0]` | #3455, #3941, #3982, #4045 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #3471 `LANES <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=90, LOCATION<=6, TYPE<=5) [RHS<=0]` | #3764, #3823, #3859, #4016 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #4116 `LANES <- (ERECTED<=3, LENGTH<=10) [RHS<=0]` | #3473, #3567, #3568, #3677, #3701, #3702, #3749, #3751, #3801, #3837, #3909, #3911, #4009 | condizione ridondante × 13 |
| RHS=LANES, soglia 0 | #3521 `LANES <- (CLEAR-G<=9, ERECTED<=1, LOCATION<=7, REL-L<=0, TYPE<=4) [RHS<=0]` | #3497, #3539, #3929, #4069 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #3673 `LANES <- (ID<=1, LENGTH<=40, LOCATION<=4, MATERIAL<=2) [RHS<=0]` | #3507, #3562, #3599, #3784, #3799, #3848, #3860, #3968, #3993 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3542 `LANES <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=90, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #3658, #3912, #3975 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #3556 `LANES <- (ERECTED<=9, LENGTH<=10, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #3570, #3827 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3994 `LANES <- (ERECTED<=9, LOCATION<=0, PURPOSE<=5) [RHS<=0]` | #3782, #3814, #4092 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #3839 `LANES <- (ERECTED<=3, ID<=1, LENGTH<=70, LOCATION<=9) [RHS<=0]` | #3927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #4033 `LANES <- (LENGTH<=70, LOCATION<=0, PURPOSE<=6, T-OR-D<=9) [RHS<=0]` | #4041 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4121 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=9, SPAN<=5) [RHS<=0]` | #4132, #4133, #4153, #4178, #4191, #4251, #4302, #4379, #4442, #4443, #4498, #4516, #4607 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #4123 `CLEAR-G <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #4147, #4203, #4275, #4329, #4421, #4589, #4603 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4125 `CLEAR-G <- (LENGTH<=90, LOCATION<=1, MATERIAL<=4, TYPE<=6) [RHS<=0]` | #4229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4140 `CLEAR-G <- (LENGTH<=20, LOCATION<=0, TYPE<=7) [RHS<=0]` | #4127, #4199, #4226, #4228, #4230, #4231, #4326, #4345, #4363, #4364, #4453, #4500, #4574, #4659, #4660, #4664 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4134 `CLEAR-G <- (ID<=1, LENGTH<=40, RIVER<=9, SPAN<=5) [RHS<=0]` | #4166, #4290, #4342, #4388, #4565, #4576, #4577, #4615, #4616, #4679, #4713 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #4450 `CLEAR-G <- (LENGTH<=10, LOCATION<=7, MATERIAL<=2) [RHS<=0]` | #4146, #4200, #4273, #4328, #4362, #4451, #4531, #4532, #4535, #4536, #4569, #4570, #4584, #4614, #4666 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4224 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | #4148, #4155, #4165, #4173, #4177, #4202, #4240, #4249, #4265, #4274, #4277, #4325, #4358, #4375, #4376, #4378, #4397, #4398, #4399, #4404, #4405, #4422, #4430, #4435, #4492, #4512, #4514, #4545, #4546, #4548, #4549, #4559, #4591, #4592, #4602, #4604, #4619, #4621, #4655, #4656, #4683, #4690, #4692, #4693 | condizione ridondante × 36; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #4149 `CLEAR-G <- (ERECTED<=7, LENGTH<=50, RIVER<=1) [RHS<=0]` | #4150, #4151, #4167, #4168, #4169, #4220, #4221, #4222, #4223, #4243, #4244, #4245, #4309, #4310, #4311, #4360, #4369, #4370, #4372, #4447, #4460, #4461, #4518, #4519, #4520, #4595, #4596, #4645 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=CLEAR-G, soglia 0 | #4260 `CLEAR-G <- (LENGTH<=40, LOCATION<=9, SPAN<=3, TYPE<=4) [RHS<=0]` | #4152, #4161, #4204, #4319, #4415 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4154 `CLEAR-G <- (LANES<=0.9, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #4208, #4530 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4434 `CLEAR-G <- (LENGTH<=50, LOCATION<=7, REL-L<=0, TYPE<=7) [RHS<=0]` | #4156, #4157, #4158, #4174, #4182, #4239, #4395, #4396, #4424, #4433, #4543, #4544 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #4259 `CLEAR-G <- (LENGTH<=10, LOCATION<=5, SPAN<=3, TYPE<=7) [RHS<=0]` | #4162, #4193, #4194, #4255, #4335, #4394, #4417, #4462, #4491, #4643, #4681 | condizione ridondante × 11 |
| RHS=CLEAR-G, soglia 0 | #4322 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=9) [RHS<=0]` | #4163, #4323, #4501, #4677 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=CLEAR-G, soglia 0 | #4171 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=0]` | #4209, #4637, #4654 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4189 `CLEAR-G <- (LANES<=0.9, LENGTH<=50, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=0]` | #4176, #4186, #4190, #4205, #4270, #4271, #4272, #4287, #4293, #4294, #4297, #4298, #4332, #4336, #4391, #4427, #4474, #4539, #4553, #4554, #4555, #4568, #4575, #4578, #4581, #4583, #4605, #4611, #4626, #4661 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=CLEAR-G, soglia 0 | #4181 `CLEAR-G <- (ID<=1, LENGTH<=70, SPAN<=5, TYPE<=3) [RHS<=0]` | #4214, #4282, #4320, #4390, #4506, #4515, #4517, #4551, #4608, #4624, #4698, #4699 | condizione ridondante × 12 |
| RHS=CLEAR-G, soglia 0 | #4439 `CLEAR-G <- (ERECTED<=7, LENGTH<=30, TYPE<=6) [RHS<=0]` | #4196, #4493, #4707 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #4198 `CLEAR-G <- (LENGTH<=0, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #4361 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4411 `CLEAR-G <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #4201, #4269, #4289, #4295, #4296, #4337, #4444, #4445, #4446, #4533, #4556, #4566, #4572, #4582, #4627, #4628, #4630, #4631, #4632, #4717, #4718, #4719 | condizione ridondante × 22 |
| RHS=CLEAR-G, soglia 0 | #4207 `CLEAR-G <- (LANES<=0.9, LENGTH<=70, MATERIAL<=4, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #4304, #4527, #4528, #4529 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #4281 `CLEAR-G <- (ID<=1, LENGTH<=40, MATERIAL<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #4210, #4308, #4465, #4638 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4351 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #4211, #4321, #4441, #4466, #4480, #4523, #4524, #4635, #4642, #4697 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4646 `CLEAR-G <- (ERECTED<=9, LENGTH<=10, REL-L<=1) [RHS<=0]` | #4212, #4285, #4401, #4537, #4706 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #4667 `CLEAR-G <- (ID<=1, LENGTH<=70, REL-L<=0, TYPE<=3) [RHS<=0]` | #4233, #4234, #4299, #4412 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #4235 `CLEAR-G <- (ERECTED<=9, ID<=1, LENGTH<=30, TYPE<=6) [RHS<=0]` | #4448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4305 `CLEAR-G <- (ID<=1, LENGTH<=40, LOCATION<=7, MATERIAL<=4) [RHS<=0]` | #4247, #4380, #4534, #4579, #4712, #4714 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4440 `CLEAR-G <- (ERECTED<=9, LENGTH<=40, TYPE<=5) [RHS<=0]` | #4248, #4478, #4481 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #4250 `CLEAR-G <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #4347, #4359, #4381, #4510, #4682 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #4261 `CLEAR-G <- (LENGTH<=0, LOCATION<=9, SPAN<=3, TYPE<=7) [RHS<=0]` | #4350, #4389, #4408, #4409, #4416, #4456, #4463, #4471, #4503, #4558, #4560, #4561, #4562, #4586, #4640 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4696 `CLEAR-G <- (LENGTH<=70, REL-L<=1, SPAN<=3, TYPE<=3) [RHS<=0]` | #4263, #4280, #4283, #4327, #4525, #4650, #4652 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #4264 `CLEAR-G <- (LENGTH<=40, MATERIAL<=4, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #4651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4387 `CLEAR-G <- (ID<=1, LENGTH<=70, LOCATION<=7, REL-L<=0) [RHS<=0]` | #4276, #4291, #4330, #4384, #4688, #4708 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #4307 `CLEAR-G <- (ID<=1, LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #4425, #4467 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4333 `CLEAR-G <- (LANES<=0.9, LENGTH<=70, LOCATION<=7, MATERIAL<=4, REL-L<=0) [RHS<=0]` | #4313, #4365, #4407, #4428, #4502, #4504, #4505, #4598, #4610, #4617, #4722 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #4593 `CLEAR-G <- (ERECTED<=3, LANES<=0.9, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #4316, #4338 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4317 `CLEAR-G <- (LANES<=0.9, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #4550 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4343 `CLEAR-G <- (ID<=1, LENGTH<=70, LOCATION<=4, MATERIAL<=4, RIVER<=1) [RHS<=0]` | #4344, #4552 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4385 `CLEAR-G <- (LOCATION<=0, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #4432, #4437 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4547 `CLEAR-G <- (ERECTED<=9, LANES<=0.9, LOCATION<=1, T-OR-D<=9) [RHS<=0]` | #4414 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4590 `CLEAR-G <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #4420 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4452 `CLEAR-G <- (LENGTH<=70, LOCATION<=1, MATERIAL<=4) [RHS<=0]` | #4511, #4585, #4665 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #4484 `CLEAR-G <- (ID<=1, LENGTH<=40, LOCATION<=4, TYPE<=5) [RHS<=0]` | #4648 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4494 `CLEAR-G <- (ERECTED<=9, LANES<=0.9, LENGTH<=70, TYPE<=5) [RHS<=0]` | #4671, #4672, #4673 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4657 `CLEAR-G <- (LENGTH<=70, LOCATION<=4, MATERIAL<=2, REL-L<=1, RIVER<=9) [RHS<=0]` | #4513 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4526 `CLEAR-G <- (LENGTH<=70, REL-L<=0, SPAN<=5, T-OR-D<=9, TYPE<=3) [RHS<=0]` | #4636, #4644, #4701 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4538 `CLEAR-G <- (ERECTED<=9, LANES<=0.9, LENGTH<=40, RIVER<=9) [RHS<=0]` | #4705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4594 `CLEAR-G <- (ERECTED<=9, ID<=1, LANES<=0.9, LOCATION<=1, T-OR-D<=9) [RHS<=0]` | #4662 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4609 `CLEAR-G <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #4641, #4658, #4680 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4727 `T-OR-D <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #4725, #4762, #4776, #4819, #4844, #4852, #4943, #4948, #5098, #5120 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #4800 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=6, SPAN<=9) [RHS<=0]` | #4726, #4733, #4734, #4751, #4752, #4753, #4769, #4771, #4777, #4778, #4786, #4788, #4854, #4856, #4857, #4858, #4859, #4860, #4899, #4911, #4918, #4919, #4920, #4921, #4932, #4945, #4946, #4947, #5005, #5041, #5042, #5043, #5090, #5142, #5145, #5150, #5151, #5152 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #4730 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=9, SPAN<=5) [RHS<=0]` | #4747, #4886, #5065, #5103, #5134, #5171, #5189, #5190 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4731 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=9) [RHS<=0]` | #4842, #4853, #5035, #5182, #5187, #5188 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4735 `T-OR-D <- (ERECTED<=9, LENGTH<=20, SPAN<=5) [RHS<=0]` | #4915, #5002 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4737 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=9) [RHS<=0]` | #4773, #5178 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4738 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #4768, #4833, #4879, #4983, #5077, #5161 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #4739 `T-OR-D <- (LENGTH<=0, LOCATION<=9, TYPE<=5) [RHS<=0]` | #4740, #4774, #4846, #4944, #5099, #5147 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4745 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=7) [RHS<=0]` | #4849, #4894 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4748 `T-OR-D <- (ERECTED<=9, LENGTH<=20, RIVER<=9) [RHS<=0]` | #4811, #4813, #4829, #4831, #4848, #4864, #4865, #4891, #4900, #4923, #4925, #4926, #4955, #5003, #5017, #5019, #5058, #5124, #5133, #5140 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #5143 `T-OR-D <- (ERECTED<=9, ID<=1, LOCATION<=2, SPAN<=5) [RHS<=0]` | #4749, #4820, #5076 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4757 `T-OR-D <- (ID<=1, LANES<=0.9, PURPOSE<=6, REL-L<=1, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=0]` | #5051 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4863 `T-OR-D <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #4760, #4775, #4796, #4816, #4872, #4880, #4892, #4896, #4912, #4984, #5016, #5081, #5097 | condizione ridondante × 9; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4764 `T-OR-D <- (ERECTED<=9, ID<=1, LANES<=0.9, LENGTH<=90) [RHS<=0]` | #4779 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4765 `T-OR-D <- (CLEAR-G<=9, LENGTH<=40, LOCATION<=9, TYPE<=5) [RHS<=0]` | #4789, #4847, #5063 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4766 `T-OR-D <- (ID<=2, LENGTH<=30, SPAN<=5, TYPE<=4) [RHS<=0]` | #5156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4783 `T-OR-D <- (CLEAR-G<=9, LENGTH<=40, LOCATION<=5, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #4767, #4806, #4893, #5082 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4934 `T-OR-D <- (LANES<=0.9, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #4780, #4882, #4901, #5129 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #4782 `T-OR-D <- (CLEAR-G<=9, ERECTED<=2, LOCATION<=7, REL-L<=9, TYPE<=4) [RHS<=0]` | #5030 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4791 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, RIVER<=9) [RHS<=0]` | #4843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4965 `T-OR-D <- (ERECTED<=1, LENGTH<=90, TYPE<=6) [RHS<=0]` | #4792, #4793, #5078, #5079, #5191 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #4862 `T-OR-D <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=9, TYPE<=4) [RHS<=0]` | #4797 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4952 `T-OR-D <- (CLEAR-G<=9, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | #4798 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4903 `T-OR-D <- (LENGTH<=0, RIVER<=9, TYPE<=5) [RHS<=0]` | #4799, #4878, #4949, #5071, #5162 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #4999 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=2, SPAN<=5) [RHS<=0]` | #4809, #5000 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4812 `T-OR-D <- (ERECTED<=5, LENGTH<=90, LOCATION<=9, REL-L<=1) [RHS<=0]` | #4890, #4922, #5018 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4814 `T-OR-D <- (ERECTED<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=0]` | #4815, #4883, #5028 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4817 `T-OR-D <- (CLEAR-G<=9, ERECTED<=3, LOCATION<=7, PURPOSE<=6, REL-L<=9, TYPE<=4) [RHS<=0]` | #5085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4966 `T-OR-D <- (ERECTED<=5, LENGTH<=30, TYPE<=5) [RHS<=0]` | #4821, #5025, #5109 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #5125 `T-OR-D <- (ERECTED<=3, LENGTH<=90, REL-L<=1) [RHS<=0]` | #4822, #4823, #4985, #4986, #4987, #5177 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #4826 `T-OR-D <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=40) [RHS<=0]` | #4910, #5172 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5138 `T-OR-D <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=7, TYPE<=4) [RHS<=0]` | #4836, #4906, #4954, #4990 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #4845 `T-OR-D <- (LENGTH<=40, LOCATION<=0) [RHS<=0]` | #4982, #5064, #5146 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4850 `T-OR-D <- (LENGTH<=40, LOCATION<=9, SPAN<=5, TYPE<=4) [RHS<=0]` | #5011, #5020, #5033 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4855 `T-OR-D <- (ERECTED<=0, ID<=1, SPAN<=9, TYPE<=4) [RHS<=0]` | #4960 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5181 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=2, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #4861, #5159 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4867 `T-OR-D <- (LANES<=0.9, LOCATION<=0, REL-L<=1, SPAN<=9) [RHS<=0]` | #4993, #5021, #5158 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #5183 `T-OR-D <- (ERECTED<=3, LANES<=0.9, RIVER<=9, SPAN<=5, TYPE<=4) [RHS<=0]` | #4884 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5194 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=7, TYPE<=4) [RHS<=0]` | #4895, #4942, #5119 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4898 `T-OR-D <- (ERECTED<=9, ID<=1, LANES<=0.9, PURPOSE<=6, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=0]` | #5139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4902 `T-OR-D <- (LENGTH<=40, RIVER<=1, TYPE<=4) [RHS<=0]` | #5010, #5027, #5083, #5111, #5148, #5195 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #4908 `T-OR-D <- (ERECTED<=7, ID<=1, LENGTH<=90, SPAN<=5) [RHS<=0]` | #5135, #5153 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4913 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=1) [RHS<=0]` | #5091 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4914 `T-OR-D <- (LANES<=0.9, LENGTH<=10, LOCATION<=4) [RHS<=0]` | #4916, #4917, #4931, #5057, #5165, #5166 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #4927 `T-OR-D <- (LENGTH<=10, LOCATION<=4, SPAN<=5) [RHS<=0]` | #4956, #4957, #5059 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4935 `T-OR-D <- (CLEAR-G<=9, ID<=1, LENGTH<=10) [RHS<=0]` | #4936, #5040 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5026 `T-OR-D <- (LANES<=0.9, LENGTH<=40, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #4959, #5044, #5045, #5066, #5068, #5069, #5104, #5186 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #5080 `T-OR-D <- (ERECTED<=9, LENGTH<=50, RIVER<=9, TYPE<=6) [RHS<=0]` | #4961 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4962 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=4, PURPOSE<=6, REL-L<=1, RIVER<=9) [RHS<=0]` | #5032, #5089 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #5179 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=4) [RHS<=0]` | #4964, #5123 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4970 `T-OR-D <- (ERECTED<=2, LOCATION<=7, REL-L<=1, TYPE<=4) [RHS<=0]` | #5169 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4973 `T-OR-D <- (LENGTH<=40, LOCATION<=9, REL-L<=1, TYPE<=5) [RHS<=0]` | #5067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5127 `T-OR-D <- (ERECTED<=7, LENGTH<=70, REL-L<=0) [RHS<=0]` | #4988, #5128 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4994 `T-OR-D <- (ERECTED<=9, ID<=1, LENGTH<=90, RIVER<=9, SPAN<=5) [RHS<=0]` | #5086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5008 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=9, REL-L<=0, TYPE<=4) [RHS<=0]` | #5060 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5009 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=7, PURPOSE<=7) [RHS<=0]` | #5088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5052 `T-OR-D <- (ID<=1, LENGTH<=30, SPAN<=5) [RHS<=0]` | #5012 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5196 `T-OR-D <- (LANES<=0.9, LENGTH<=40, LOCATION<=7, TYPE<=5) [RHS<=0]` | #5022 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5126 `T-OR-D <- (ERECTED<=4, LENGTH<=80, REL-L<=1) [RHS<=0]` | #5070 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5092 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #5149 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5163 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=4) [RHS<=0]` | #5110, #5184, #5185 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #5202 `MATERIAL <- (T-OR-D<=9) [RHS<=5]` | #5203, #5206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5220 `MATERIAL <- (ERECTED<=9, LENGTH<=20, SPAN<=5) [RHS<=3]` | #5387 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5222 `MATERIAL <- (CLEAR-G<=9, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #5369, #5447 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5269 `MATERIAL <- (LENGTH<=0, LOCATION<=9, SPAN<=3, TYPE<=7) [RHS<=3]` | #5225, #5235, #5309, #5338, #5346, #5373, #5411, #5423, #5435, #5444 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5227 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #5245, #5436 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5229 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=8, PURPOSE<=6, REL-L<=9) [RHS<=3]` | #5286, #5287, #5296, #5308, #5388, #5389, #5402, #5409, #5440, #5460 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 3 | #5268 `MATERIAL <- (LENGTH<=10, LOCATION<=5, SPAN<=3, TYPE<=7) [RHS<=3]` | #5230, #5242, #5271, #5299, #5300, #5339, #5372, #5424, #5425, #5426, #5428, #5430 | condizione ridondante × 12 |
| RHS=MATERIAL, soglia 3 | #5231 `MATERIAL <- (ERECTED<=9, LENGTH<=70, PURPOSE<=6, RIVER<=9) [RHS<=3]` | #5329, #5378 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5303 `MATERIAL <- (CLEAR-G<=9, ERECTED<=4, LENGTH<=90, LOCATION<=9) [RHS<=3]` | #5232, #5244, #5283, #5323, #5375, #5413 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5252 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=3]` | #5233, #5259, #5263, #5278, #5285, #5328, #5347, #5354, #5370, #5371, #5448 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5475 `MATERIAL <- (ERECTED<=7, LENGTH<=20) [RHS<=3]` | #5234, #5297, #5315, #5418, #5477 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #5273 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #5238, #5266, #5363, #5390, #5441 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #5324 `MATERIAL <- (ID<=1, LENGTH<=40, LOCATION<=9, REL-L<=0) [RHS<=3]` | #5241, #5376, #5383, #5400 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5334 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=2, SPAN<=5) [RHS<=3]` | #5247 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5302 `MATERIAL <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=90, LOCATION<=6) [RHS<=3]` | #5249, #5264, #5352, #5368, #5384 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5416 `MATERIAL <- (ERECTED<=4, LENGTH<=90, REL-L<=0) [RHS<=3]` | #5250, #5260, #5262, #5294, #5344, #5355, #5443 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 3 | #5310 `MATERIAL <- (ERECTED<=4, LENGTH<=80, LOCATION<=9) [RHS<=3]` | #5251, #5275, #5295, #5311, #5379, #5417, #5419 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #5399 `MATERIAL <- (CLEAR-G<=9, ERECTED<=6, LENGTH<=90, REL-L<=0) [RHS<=3]` | #5253, #5454 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5471 `MATERIAL <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, TYPE<=7) [RHS<=3]` | #5280, #5289, #5305, #5349, #5374, #5381, #5401, #5408, #5420, #5458 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 3 | #5306 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=40, REL-L<=0) [RHS<=3]` | #5284, #5353 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5336 `MATERIAL <- (LENGTH<=70, LOCATION<=1, REL-L<=0) [RHS<=3]` | #5301, #5320, #5325, #5461 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5312 `MATERIAL <- (ERECTED<=9, LOCATION<=1, PURPOSE<=6, TYPE<=9) [RHS<=3]` | #5356, #5357, #5403, #5455 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 3 | #5314 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, REL-L<=0, RIVER<=9, SPAN<=5) [RHS<=3]` | #5393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5316 `MATERIAL <- (ERECTED<=9, LENGTH<=30, PURPOSE<=6) [RHS<=3]` | #5322, #5433 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5364 `MATERIAL <- (ERECTED<=9, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=3]` | #5317, #5377 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5337 `MATERIAL <- (LENGTH<=20, LOCATION<=9, REL-L<=0) [RHS<=3]` | #5367 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5350 `MATERIAL <- (CLEAR-G<=9, LOCATION<=0, REL-L<=0, SPAN<=5, TYPE<=7) [RHS<=3]` | #5351, #5437, #5449, #5470 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5446 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, LOCATION<=8) [RHS<=3]` | #5361, #5362 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5481 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #5664, #5812, #5973 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5482 `MATERIAL <- (ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #5524, #5544, #5555, #5576, #5623, #5677, #5681, #5693, #5743, #5859, #5870, #5948, #5949, #5991 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5490 `MATERIAL <- (CLEAR-G<=9, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #5491, #6010 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5629 `MATERIAL <- (LENGTH<=0, LOCATION<=9, SPAN<=3, TYPE<=5) [RHS<=0]` | #5493, #5495, #5511, #5525, #5562, #5606, #5625, #5632, #5633, #5700, #5701, #5716, #5717, #5757, #5760, #5761, #5764, #5765, #5773, #5774, #5793, #5795, #5800, #5801, #5835, #5854, #5855, #5862, #5888, #5898, #5913, #5940, #5960, #5962, #5964, #5967, #5968, #5969, #6005, #6024 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=MATERIAL, soglia 0 | #5631 `MATERIAL <- (LENGTH<=40, LOCATION<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #5494, #5536, #5626, #5758, #5759, #5827, #5899, #5909, #5917, #5963 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 0 | #5496 `MATERIAL <- (ERECTED<=6, LENGTH<=0, RIVER<=9) [RHS<=0]` | #5519, #5520, #5550, #5565, #5566, #5594, #5601, #5602, #5603, #5604, #5605, #5722, #5813, #5814, #5816, #5818, #5831, #5832, #5866, #5867, #5868, #5872, #5885, #5886, #5915, #5916, #5919, #5952, #5954, #6029 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5497 `MATERIAL <- (ERECTED<=3, LENGTH<=30, RIVER<=9) [RHS<=0]` | #5720, #5721, #5970 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #5567 `MATERIAL <- (ERECTED<=6, LENGTH<=90, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #5500, #5529 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5551 `MATERIAL <- (ERECTED<=9, LENGTH<=90, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #5501, #5750, #5825, #6002 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5502 `MATERIAL <- (ERECTED<=2, ID<=1, LOCATION<=7, REL-L<=0, SPAN<=3) [RHS<=0]` | #5503, #5956 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5505 `MATERIAL <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=0]` | #5569, #5775, #5834, #5979 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #5510 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=8, PURPOSE<=7, REL-L<=1) [RHS<=0]` | #5554, #5622, #5659, #5660, #5662, #5877, #5924 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5650 `MATERIAL <- (ERECTED<=7, LANES<=0.9, LENGTH<=90, REL-L<=1) [RHS<=0]` | #5512, #5513, #5514, #5515, #5516, #5517, #5752, #5815, #5817, #5953, #6004 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #5518 `MATERIAL <- (ERECTED<=6, LENGTH<=90, PURPOSE<=6, RIVER<=9) [RHS<=0]` | #5614, #5824, #5925 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #5687 `MATERIAL <- (LANES<=0.9, LOCATION<=0, REL-L<=0, TYPE<=3) [RHS<=0]` | #5522, #5613, #5786, #5787, #5807, #5811, #5858, #5864, #5865, #5901 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5523 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #5549, #5553, #5563, #5568, #5704, #5850 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5534 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=9, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #5641 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5541 `MATERIAL <- (ERECTED<=1, LOCATION<=9, PURPOSE<=6, RIVER<=9, SPAN<=5) [RHS<=0]` | #5542 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5543 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=0, REL-L<=1) [RHS<=0]` | #5766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5546 `MATERIAL <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=5) [RHS<=0]` | #5548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5552 `MATERIAL <- (ERECTED<=4, LENGTH<=90, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #5740, #6035 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #6008 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #5556, #5607, #5615, #5670, #5672, #5735, #5778, #5783, #5853, #5946, #5977, #6006, #6038 | condizione ridondante × 13 |
| RHS=MATERIAL, soglia 0 | #5557 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5823 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5558 `MATERIAL <- (ERECTED<=9, LOCATION<=1, PURPOSE<=6, SPAN<=9) [RHS<=0]` | #5727, #5982 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5560 `MATERIAL <- (ERECTED<=1, LOCATION<=7, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #5561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5564 `MATERIAL <- (ERECTED<=9, LENGTH<=30, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #5751, #5871 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5971 `MATERIAL <- (ERECTED<=3, LENGTH<=90, REL-L<=0) [RHS<=0]` | #5578, #5583, #5598, #5684, #5702, #5845 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #5839 `MATERIAL <- (ERECTED<=6, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=0]` | #5586, #5736, #5737, #5738, #5803, #5873, #6030, #6031 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5943 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #5595, #5819 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #6036 `MATERIAL <- (LANES<=0.9, LENGTH<=40, LOCATION<=4, TYPE<=4) [RHS<=0]` | #5608, #5668, #5779, #5806, #5907, #5936, #5937, #5984 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 0 | #5616 `MATERIAL <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5617, #5639, #5645, #5648, #5666, #5667, #5715, #5732, #5733, #5857, #5881, #5883, #5904, #5912, #5923, #5930, #6003, #6020, #6021 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5620 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=9, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #5621, #5663, #5902, #5993 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5644 `MATERIAL <- (LENGTH<=20, PURPOSE<=7, REL-L<=0, RIVER<=9, TYPE<=7) [RHS<=0]` | #5640, #5711, #5805, #5879, #5882, #5892, #5911, #5928, #5935, #6019 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #5642 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #5822, #5908, #6033 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #6032 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, TYPE<=5) [RHS<=0]` | #5643 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5695 `MATERIAL <- (CLEAR-G<=9, ERECTED<=1, LENGTH<=90) [RHS<=0]` | #5651, #5652, #5699, #5849 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #5678 `MATERIAL <- (LANES<=0.9, LENGTH<=90, REL-L<=9, SPAN<=5, TYPE<=3) [RHS<=0]` | #5830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5788 `MATERIAL <- (ERECTED<=6, LENGTH<=0, TYPE<=7) [RHS<=0]` | #5679, #5739, #5790, #5792, #5838, #5840, #5851, #5972, #6001 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #5718 `MATERIAL <- (ERECTED<=9, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #5719, #5767, #5910, #5992 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5724 `MATERIAL <- (ERECTED<=1, LENGTH<=90, LOCATION<=9) [RHS<=0]` | #5893 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5754 `MATERIAL <- (ERECTED<=6, ID<=1, LANES<=0.9, LENGTH<=90, REL-L<=9) [RHS<=0]` | #5980 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5755 `MATERIAL <- (ERECTED<=7, ID<=1, LANES<=0.9, LENGTH<=20, REL-L<=9) [RHS<=0]` | #6013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5789 `MATERIAL <- (ERECTED<=3, LENGTH<=30, TYPE<=7) [RHS<=0]` | #5809, #5894, #5987 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5826 `MATERIAL <- (LANES<=0.9, LENGTH<=20, RIVER<=9, SPAN<=5, TYPE<=7) [RHS<=0]` | #5796, #5797, #5890, #6012 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #5863 `MATERIAL <- (LENGTH<=70, PURPOSE<=6, REL-L<=9, SPAN<=3, TYPE<=3) [RHS<=0]` | #5802, #5856 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5884 `MATERIAL <- (LANES<=0.9, LOCATION<=1, PURPOSE<=6, REL-L<=0, TYPE<=3) [RHS<=0]` | #6009 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6099 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #6041, #6044, #6045, #6062, #6063, #6100 | condizione ridondante × 6 |
| RHS=SPAN, soglia 6 | #6173 `SPAN <- (ID<=1, LENGTH<=90, TYPE<=5) [RHS<=6]` | #6042, #6066, #6109, #6112, #6119, #6127, #6131, #6153, #6154, #6184, #6191, #6200 | condizione ridondante × 12 |
| RHS=SPAN, soglia 6 | #6043 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, PURPOSE<=6, REL-L<=9, RIVER<=9) [RHS<=6]` | #6081, #6129, #6157 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6047 `SPAN <- (ERECTED<=6, ID<=1, LANES<=0.9, LOCATION<=3, PURPOSE<=6, T-OR-D<=9) [RHS<=6]` | #6055, #6084, #6170 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6082 `SPAN <- (ERECTED<=0, RIVER<=9) [RHS<=6]` | #6048, #6049, #6064, #6150, #6155, #6171, #6193, #6196 | condizione ridondante × 8 |
| RHS=SPAN, soglia 6 | #6050 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=1) [RHS<=6]` | #6211 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6051 `SPAN <- (ID<=1, LENGTH<=50, PURPOSE<=6) [RHS<=6]` | #6052, #6162, #6172 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=SPAN, soglia 6 | #6054 `SPAN <- (LENGTH<=40, PURPOSE<=6, RIVER<=9) [RHS<=6]` | #6089, #6216 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6057 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=3, MATERIAL<=2, REL-L<=9) [RHS<=6]` | #6065, #6194, #6213 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #6058 `SPAN <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #6071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6078 `SPAN <- (ERECTED<=2, ID<=1, LANES<=0.9, PURPOSE<=6, REL-L<=9, RIVER<=9) [RHS<=6]` | #6059, #6110, #6152, #6165 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6060 `SPAN <- (ERECTED<=9, LENGTH<=90, RIVER<=1) [RHS<=6]` | #6212 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6136 `SPAN <- (LENGTH<=20, LOCATION<=2) [RHS<=6]` | #6061, #6185, #6214 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #6070 `SPAN <- (ERECTED<=9, LENGTH<=90, TYPE<=5) [RHS<=6]` | #6086, #6128, #6209, #6223 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #6072 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=7, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6117, #6118 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6073 `SPAN <- (ERECTED<=6, LANES<=0.9, LOCATION<=3, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6101, #6116, #6166, #6187 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6222 `SPAN <- (ERECTED<=9, LENGTH<=80) [RHS<=6]` | #6075 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6085 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=3, RIVER<=9, T-OR-D<=9, TYPE<=5) [RHS<=6]` | #6208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6215 `SPAN <- (ID<=1, LENGTH<=90, LOCATION<=4) [RHS<=6]` | #6087, #6151 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6217 `SPAN <- (LENGTH<=90, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #6088, #6120, #6192 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #6094 `SPAN <- (CLEAR-G<=9, LOCATION<=0, PURPOSE<=7, T-OR-D<=9, TYPE<=4) [RHS<=6]` | #6095, #6133, #6134 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #6102 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6103 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6106 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=2, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6114 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=2, T-OR-D<=9) [RHS<=6]` | #6204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6121 `SPAN <- (LOCATION<=0, MATERIAL<=4, PURPOSE<=7, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6130, #6159, #6174, #6190, #6206 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6139 `SPAN <- (ERECTED<=5, ID<=1, LANES<=0.9, LOCATION<=3, REL-L<=1) [RHS<=6]` | #6140, #6146 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6145 `SPAN <- (ERECTED<=6, LANES<=0.9, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #6148, #6201 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6198 `SPAN <- (LENGTH<=40, REL-L<=0, TYPE<=5) [RHS<=6]` | #6158 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6203 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=3, REL-L<=1) [RHS<=6]` | #6182 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6195 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=3, PURPOSE<=6, REL-L<=9) [RHS<=6]` | #6188 | condizione ridondante × 1 |
| RHS=SPAN, soglia 4 | #6231 `SPAN <- (ERECTED<=0, LENGTH<=90) [RHS<=4]` | #6224 | condizione ridondante × 1 |
| RHS=SPAN, soglia 4 | #6226 `SPAN <- (ERECTED<=1, ID<=1, LENGTH<=70) [RHS<=4]` | #6225 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #6536 `SPAN <- (ID<=1, LENGTH<=90, LOCATION<=0) [RHS<=0]` | #6233, #6234, #6237, #6242, #6243, #6247, #6256, #6264, #6269, #6270, #6271, #6272, #6286, #6287, #6292, #6293, #6294, #6299, #6302, #6303, #6304, #6305, #6312, #6328, #6331, #6335, #6336, #6337, #6338, #6343, #6347, #6349, #6359, #6362, #6371, #6383, #6386, #6389, #6390, #6402, #6404, #6405, #6410, #6429, #6435, #6436, #6437, #6454, #6455, #6460, #6467, #6469, #6474, #6477, #6487, #6489, #6490, #6500, #6501, #6503, #6504, #6505, #6506, #6507, #6509, #6522, #6528, #6530, #6535, #6537, #6540, #6541, #6542 | condizione ridondante × 72; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6283 `SPAN <- (ERECTED<=0, ID<=1, LANES<=0.9, LOCATION<=8) [RHS<=0]` | #6252, #6267, #6268, #6279, #6326, #6342, #6365, #6388, #6420, #6458, #6495, #6499 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=SPAN, soglia 0 | #6255 `SPAN <- (ERECTED<=6, LENGTH<=0, RIVER<=9) [RHS<=0]` | #6258, #6265, #6290, #6291, #6375, #6396, #6413, #6426, #6456, #6468, #6513, #6523 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #6276 `SPAN <- (CLEAR-G<=9, ERECTED<=6, LANES<=0.9, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #6316, #6318, #6319, #6322, #6324, #6354, #6355, #6403, #6414, #6432, #6484, #6494, #6532 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=SPAN, soglia 0 | #6514 `SPAN <- (ERECTED<=0, LOCATION<=1) [RHS<=0]` | #6282, #6329, #6348, #6517 | condizione ridondante × 4 |
| RHS=SPAN, soglia 0 | #6548 `SPAN <- (ERECTED<=1, LENGTH<=30) [RHS<=0]` | #6415, #6438, #6479, #6534 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #6552 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #6719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6553 `REL-L <- (CLEAR-G<=9, LENGTH<=10, RIVER<=9) [RHS<=2]` | #6567, #6631 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6555 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6737 `REL-L <- (ERECTED<=8, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6556, #6557, #6585, #6668, #6745, #6782 | condizione ridondante × 6 |
| RHS=REL-L, soglia 2 | #6559 `REL-L <- (ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6687, #6718, #6779 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6566 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #6568, #6699, #6744, #6774 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6578 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6576, #6577, #6584, #6598, #6637 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6667 `REL-L <- (LENGTH<=10, MATERIAL<=2, PURPOSE<=7) [RHS<=2]` | #6579, #6580, #6633, #6649, #6717, #6780, #6781 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6583 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=2]` | #6728 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6595 `REL-L <- (ERECTED<=8, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6588, #6589, #6675, #6724, #6763, #6795 | condizione ridondante × 6 |
| RHS=REL-L, soglia 2 | #6638 `REL-L <- (ERECTED<=2, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=2]` | #6592, #6706 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6813 `REL-L <- (ERECTED<=0, LENGTH<=70) [RHS<=2]` | #6614, #6682, #6710, #6814 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6634 `REL-L <- (CLEAR-G<=9, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #6635, #6702 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6650 `REL-L <- (LENGTH<=90, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #6648 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6808 `REL-L <- (LENGTH<=30, LOCATION<=9, PURPOSE<=6) [RHS<=2]` | #6659, #6760 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6683 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #6693 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6713 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=9) [RHS<=2]` | #6805 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6714 `REL-L <- (CLEAR-G<=9, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #6715, #6749, #6773 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6720 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #6721, #6722, #6748, #6751, #6769 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6727 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6821 `REL-L <- (CLEAR-G<=9, ERECTED<=9, ID<=1, LANES<=0.9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=1]` | #6857, #6858, #6863, #6864 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6841 `REL-L <- (LENGTH<=0, MATERIAL<=4, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #6840, #6915 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6995 `REL-L <- (ERECTED<=0, LENGTH<=70, TYPE<=6) [RHS<=1]` | #6882, #7000, #7018 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #7012 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, SPAN<=5) [RHS<=1]` | #6927, #7067 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #7161 `REL-L <- (ERECTED<=9, ID<=1, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #7304, #7379, #7381, #7384, #7474, #7476, #7477 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #7416 `REL-L <- (CLEAR-G<=9, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #7605, #7606 | condizione ridondante × 2 |
| RHS=TYPE, soglia 8 | #7683 `TYPE <- (T-OR-D<=9) [RHS<=8]` | #7686, #7699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7907 `TYPE <- (ERECTED<=2, LENGTH<=80) [RHS<=7]` | #7700, #7711, #7712, #7713, #7719, #7740, #7752, #7765, #7855, #7865, #7871, #7885, #7886, #7887, #7891, #7901, #7902, #7903 | condizione ridondante × 18 |
| RHS=TYPE, soglia 7 | #7702 `TYPE <- (ID<=3, LENGTH<=70, MATERIAL<=2, RIVER<=9, SPAN<=5) [RHS<=7]` | #7898 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7703 `TYPE <- (LENGTH<=90, MATERIAL<=2, REL-L<=1, RIVER<=9, SPAN<=5) [RHS<=7]` | #7900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7836 `TYPE <- (LANES<=0.9, LENGTH<=70, MATERIAL<=4, RIVER<=9) [RHS<=7]` | #7706, #7759, #7820 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #7707 `TYPE <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #7774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7708 `TYPE <- (ID<=1, LENGTH<=90, RIVER<=9, SPAN<=5) [RHS<=7]` | #7837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7709 `TYPE <- (ERECTED<=0, LANES<=0.9, LOCATION<=9) [RHS<=7]` | #7760 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7720 `TYPE <- (ERECTED<=6, LENGTH<=80, RIVER<=9) [RHS<=7]` | #7714, #7721, #7744, #7793, #7848, #7852, #7853, #7854, #7880, #7881 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 7 | #7722 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=9, SPAN<=3) [RHS<=7]` | #7811, #7834 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7815 `TYPE <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2, RIVER<=1) [RHS<=7]` | #7724, #7768, #7776, #7777, #7786, #7838, #7862, #7863, #7896 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=TYPE, soglia 7 | #7884 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=90, MATERIAL<=2) [RHS<=7]` | #7725, #7889 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7803 `TYPE <- (ERECTED<=2, LANES<=0.9, LENGTH<=90) [RHS<=7]` | #7730, #7731, #7739, #7748, #7770, #7783, #7787, #7835, #7849, #7851, #7897 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7733 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=7]` | #7846 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7826 `TYPE <- (LANES<=0.9, LENGTH<=70, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #7736, #7800, #7888 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7737 `TYPE <- (ERECTED<=0, ID<=1, PURPOSE<=6) [RHS<=7]` | #7864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7832 `TYPE <- (LANES<=0.9, LOCATION<=0, REL-L<=0, SPAN<=9) [RHS<=7]` | #7738, #7823 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7742 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=40, PURPOSE<=6) [RHS<=7]` | #7750, #7758 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7743 `TYPE <- (ERECTED<=6, ID<=1, LENGTH<=90, REL-L<=9) [RHS<=7]` | #7877, #7893 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7746 `TYPE <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #7798, #7818, #7868, #7870 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #7751 `TYPE <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, RIVER<=1) [RHS<=7]` | #7778 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7857 `TYPE <- (ID<=1, LENGTH<=20, MATERIAL<=2) [RHS<=7]` | #7755, #7780, #7781, #7788, #7819, #7825, #7841, #7843, #7858, #7867, #7905 | condizione ridondante × 11 |
| RHS=TYPE, soglia 7 | #7824 `TYPE <- (LENGTH<=90, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=7]` | #7756, #7791, #7809, #7873 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #7762 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, LOCATION<=9, REL-L<=1) [RHS<=7]` | #7866 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7763 `TYPE <- (LANES<=0.9, LENGTH<=90, MATERIAL<=4, REL-L<=1, RIVER<=9) [RHS<=7]` | #7899 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7764 `TYPE <- (ERECTED<=5, LENGTH<=90, REL-L<=9, SPAN<=5) [RHS<=7]` | #7874, #7878 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7766 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=9, REL-L<=0) [RHS<=7]` | #7810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7767 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=2, REL-L<=1) [RHS<=7]` | #7822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7773 `TYPE <- (ERECTED<=9, LOCATION<=1, PURPOSE<=6, SPAN<=9) [RHS<=7]` | #7802 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7807 `TYPE <- (LENGTH<=20, MATERIAL<=2, RIVER<=1) [RHS<=7]` | #7775, #7861 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7796 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=9, REL-L<=1, SPAN<=3) [RHS<=7]` | #7799 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7883 `TYPE <- (ERECTED<=6, LANES<=0.9, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #7804 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7806 `TYPE <- (CLEAR-G<=9, LENGTH<=90, PURPOSE<=6, RIVER<=9, SPAN<=5) [RHS<=7]` | #7875, #7876 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #7808 `TYPE <- (LENGTH<=0, MATERIAL<=2, RIVER<=9) [RHS<=7]` | #7839 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7813 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=90, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #7850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7814 `TYPE <- (CLEAR-G<=9, ERECTED<=5, LENGTH<=90, REL-L<=9) [RHS<=7]` | #7892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7817 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=4, PURPOSE<=6) [RHS<=7]` | #7869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7828 `TYPE <- (LENGTH<=90, MATERIAL<=2, PURPOSE<=6, REL-L<=1, RIVER<=9) [RHS<=7]` | #7830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7829 `TYPE <- (LENGTH<=90, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=9) [RHS<=7]` | #7831 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7859 `TYPE <- (LANES<=0.9, LENGTH<=90, MATERIAL<=2, REL-L<=0, SPAN<=5) [RHS<=7]` | #7860 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8200 `TYPE <- (ERECTED<=7, ID<=1, LENGTH<=60, REL-L<=1, SPAN<=5) [RHS<=6]` | #7909 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #7918 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=1) [RHS<=6]` | #7910, #7932, #7937, #7938, #7939, #7940, #7969, #7970, #7979, #7988, #8000, #8001, #8008, #8042, #8061, #8086, #8217, #8219 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 6 | #8073 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, LOCATION<=4, T-OR-D<=9) [RHS<=6]` | #7911, #7987, #8062, #8128, #8144, #8160, #8167, #8174, #8202 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #7914 `TYPE <- (ID<=1, LENGTH<=20, RIVER<=9, SPAN<=5) [RHS<=6]` | #7935, #7968, #7976, #8002, #8040, #8096, #8218 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #8033 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, T-OR-D<=9) [RHS<=6]` | #7915, #7946, #8100 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #8122 `TYPE <- (LENGTH<=70, LOCATION<=4, MATERIAL<=4, PURPOSE<=6, T-OR-D<=9) [RHS<=6]` | #7916, #8201, #8203 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=TYPE, soglia 6 | #8206 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, LOCATION<=2) [RHS<=6]` | #7917, #7971, #8065 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #7923 `TYPE <- (ERECTED<=9, LENGTH<=20, RIVER<=9) [RHS<=6]` | #7958, #7959, #7960, #7961, #8005, #8015, #8016, #8017, #8025, #8026, #8031, #8034, #8035, #8036, #8056, #8058, #8087, #8114, #8132, #8175, #8179, #8181 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 6 | #7927 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=3, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #7964 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #7943 `TYPE <- (LANES<=0.9, LENGTH<=90, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=6]` | #7936, #7985, #8019, #8037, #8070, #8105, #8205 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #8024 `TYPE <- (LANES<=0.9, LENGTH<=90, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=6]` | #7941, #8165 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7945 `TYPE <- (ID<=1, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #8145 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7947 `TYPE <- (CLEAR-G<=9, LENGTH<=30, LOCATION<=3, REL-L<=1) [RHS<=6]` | #8053 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #7948 `TYPE <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=3, REL-L<=0) [RHS<=6]` | #8083, #8148 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7975 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #7992, #8159, #8168 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #8102 `TYPE <- (LENGTH<=70, LOCATION<=2, MATERIAL<=4, SPAN<=5) [RHS<=6]` | #7977, #8152 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7983 `TYPE <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=8, PURPOSE<=6) [RHS<=6]` | #7978, #8195 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8013 `TYPE <- (ERECTED<=0, REL-L<=0, RIVER<=9) [RHS<=6]` | #7981, #8076 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #8090 `TYPE <- (LENGTH<=60, LOCATION<=2, MATERIAL<=4) [RHS<=6]` | #7982, #8194 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #8092 `TYPE <- (LENGTH<=70, LOCATION<=1, MATERIAL<=4) [RHS<=6]` | #7984, #8192, #8196 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #8078 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=20, LOCATION<=9) [RHS<=6]` | #7997, #8009 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #8178 `TYPE <- (ERECTED<=3, LENGTH<=60, REL-L<=0) [RHS<=6]` | #8006 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8010 `TYPE <- (ERECTED<=0, ID<=1, LANES<=0.9) [RHS<=6]` | #8081, #8125, #8143 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #8018 `TYPE <- (ID<=2, LANES<=0.9, LOCATION<=0, REL-L<=0, SPAN<=9) [RHS<=6]` | #8124 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8028 `TYPE <- (ID<=1, LENGTH<=70, LOCATION<=9, MATERIAL<=4, RIVER<=9) [RHS<=6]` | #8142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8046 `TYPE <- (ID<=1, LENGTH<=70, LOCATION<=4, REL-L<=0) [RHS<=6]` | #8048, #8120, #8133 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8047 `TYPE <- (ID<=1, LENGTH<=20, LOCATION<=9, REL-L<=0) [RHS<=6]` | #8146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8069 `TYPE <- (LENGTH<=70, LOCATION<=1, REL-L<=0) [RHS<=6]` | #8049, #8057, #8121, #8157, #8215 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8077 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=70, LOCATION<=4) [RHS<=6]` | #8079, #8104, #8108, #8116, #8140, #8161, #8190, #8212 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #8118 `TYPE <- (ID<=1, LENGTH<=20, REL-L<=1, SPAN<=5) [RHS<=6]` | #8080 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8089 `TYPE <- (ERECTED<=6, ID<=1, LENGTH<=60, REL-L<=1) [RHS<=6]` | #8113, #8115, #8156 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8098 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, RIVER<=9) [RHS<=6]` | #8207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8099 `TYPE <- (ID<=1, LENGTH<=0, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #8119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8138 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=3, REL-L<=1, SPAN<=3) [RHS<=6]` | #8139, #8164 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #8265 `TYPE <- (LANES<=0.9, LENGTH<=90, LOCATION<=4, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #8224, #8225, #8232, #8264, #8266, #8275, #8289, #8327, #8328 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 5 | #8258 `TYPE <- (LANES<=0.9, LENGTH<=70, LOCATION<=1, MATERIAL<=2) [RHS<=5]` | #8231, #8235, #8236, #8237, #8244, #8260, #8261, #8288, #8308, #8312, #8313, #8321, #8333 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8267 `TYPE <- (LANES<=0.9, LENGTH<=80, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=5]` | #8238, #8242, #8250, #8271, #8283, #8298, #8315 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 5 | #8259 `TYPE <- (LANES<=0.9, LENGTH<=50, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=1) [RHS<=5]` | #8241, #8243, #8246, #8282 | condizione ridondante × 4 |
| RHS=TYPE, soglia 5 | #8274 `TYPE <- (ERECTED<=0, LANES<=0.9, RIVER<=1, T-OR-D<=9) [RHS<=5]` | #8245, #8300, #8322 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8270 `TYPE <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6, REL-L<=0, RIVER<=9) [RHS<=5]` | #8272, #8297 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #8307 `TYPE <- (LENGTH<=70, LOCATION<=9, PURPOSE<=6, REL-L<=0, RIVER<=9, T-OR-D<=9) [RHS<=5]` | #8273 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #8278 `TYPE <- (CLEAR-G<=9, ID<=1, LOCATION<=0, MATERIAL<=2, T-OR-D<=9) [RHS<=5]` | #8325 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8281 `TYPE <- (CLEAR-G<=9, LENGTH<=40, LOCATION<=7, PURPOSE<=6, REL-L<=1, RIVER<=9) [RHS<=5]` | #8293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8294 `TYPE <- (LENGTH<=70, LOCATION<=9, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=9, T-OR-D<=9) [RHS<=5]` | #8311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8318 `TYPE <- (ID<=1, LENGTH<=80, LOCATION<=1, PURPOSE<=6, REL-L<=9) [RHS<=5]` | #8309, #8319, #8331 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 4 | #8340 `TYPE <- (ID<=1, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #8339 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #8576 `TYPE <- (ID<=2, LANES<=0.9, LENGTH<=70, LOCATION<=4, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #8344, #8435, #8436, #8480, #8493, #8560, #8624, #8636, #8935 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8361 `TYPE <- (LENGTH<=20, LOCATION<=6, MATERIAL<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8354, #8501, #8690, #8723, #8764, #8765, #8766, #8823, #8836, #8849, #8886 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8615 `TYPE <- (LENGTH<=0, LOCATION<=2, MATERIAL<=2, T-OR-D<=9) [RHS<=0]` | #8362, #8397, #8675, #8695, #8767, #8914 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8496 `TYPE <- (LENGTH<=20, LOCATION<=6, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #8378, #8443, #8478, #8532, #8543, #8544, #8545, #8550, #8571, #8585, #8590, #8630, #8632, #8678, #8679, #8680, #8691, #8737, #8739, #8740, #8778, #8786, #8793, #8811, #8812, #8813, #8828, #8829, #8838, #8864, #8865, #8907, #8930, #8932 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8427 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=0, REL-L<=1) [RHS<=0]` | #8676 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8620 `TYPE <- (ERECTED<=3, LENGTH<=10, LOCATION<=2) [RHS<=0]` | #8460, #8462, #8464, #8465, #8467, #8470, #8471, #8509, #8556, #8557, #8574, #8709, #8710, #8749, #8769, #8771, #8878, #8880, #8881, #8882, #8911 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #8498 `TYPE <- (CLEAR-G<=9, LENGTH<=0, LOCATION<=2, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #8874, #8875 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #8792 `TYPE <- (ID<=2, LENGTH<=40, LOCATION<=7, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=9) [RHS<=0]` | #8837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8809 `TYPE <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=60, REL-L<=1) [RHS<=0]` | #8879 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=TYPE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 7680 | `TYPE <- (LANES<=0.9) [RHS<=8]` | 294 |
| 7683 | `TYPE <- (T-OR-D<=9) [RHS<=8]` | 783 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 46.96%; il minimo è 46.96%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 8961 a 6679 regole riduce il termine quadratico di circa **1.8 volte** ((8961/6679)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 6051 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_70_4/soglia_9/rfd_potate_bridges_70_4_soglia_9.csv`
