# Potatura semantica delle RFD — bridges_14_4, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_bridges.csv`
- Dataset: `bridges_14_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 14711 |
| RFD dopo il pruning | 12496 |
| RFD rimosse | 2215 |
| Riduzione | 15.1% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 12496 |
| Cluster con più di una RFD | 244 |
| Cluster da una sola RFD | 12252 |
| RFD con donor set vuoto (non fuse) | 12138 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.39x |

## Lettura del risultato

La riduzione è 15.1% (2215 regole su 14711). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 244 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=LOCATION, soglia RHS=8. Cluster di 4 regole; rappresentante scelta: #3040 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3006 | `LOCATION <- (CLEAR-G<=12, ID<=2, LANES<=1.2, LENGTH<=50, PURPOSE<=6, REL-L<=12, T-OR-D<=12, TYPE<=6) [RHS<=8]` | 8 | 10 | 0.0000 | 0.0000 | condizione ridondante (3 attributo/i in più del rappresentante) |
| 3040 | `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=8]` | 5 | 10 | 0.0000 | 0.0000 | **rappresentante** |

La regola #3006 ha 8 attributi LHS contro 5 di #3040, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=CLEAR-G, soglia RHS=0. Cluster di 10 regole; rappresentante scelta: #7964 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=12) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 7964 | `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=12) [RHS<=0]` | 5 | 6 | 0.3333 | 0.0000 | **rappresentante** |
| 7965 | `CLEAR-G <- (LENGTH<=40, MATERIAL<=4, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=0]` | 5 | 6 | 0.3333 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 7971 | `CLEAR-G <- (LENGTH<=30, MATERIAL<=4, RIVER<=11, T-OR-D<=12, TYPE<=7) [RHS<=0]` | 5 | 6 | 1.3333 | 0.1667 | sbilanciata (somma distanze 1.3333 contro 0.3333) |
| 8187 | `CLEAR-G <- (LENGTH<=30, LOCATION<=12, MATERIAL<=4, T-OR-D<=12, TYPE<=7) [RHS<=0]` | 5 | 6 | 1.3333 | 0.1667 | sbilanciata (somma distanze 1.3333 contro 0.3333) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #7964 ha la somma di distanze minima (0.3333). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #7971 (1.3333). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 12 | #2507 `LOCATION <- (CLEAR-G<=12, LENGTH<=20, PURPOSE<=6, REL-L<=1, SPAN<=5, TYPE<=7) [RHS<=12]` | #2754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2647 `LOCATION <- (ERECTED<=4, LENGTH<=110, REL-L<=0, TYPE<=5) [RHS<=12]` | #2509, #2524, #2526, #2527, #2529, #2530, #2531, #2539, #2543, #2549, #2553, #2554, #2570, #2571, #2574, #2590, #2648, #2649, #2661, #2671, #2672, #2698, #2743, #2760, #2764, #2767, #2781 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 12 | #2731 `LOCATION <- (LENGTH<=70, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=12]` | #2510, #2511, #2514, #2523, #2533, #2598, #2602, #2603, #2642, #2643, #2644, #2694, #2705, #2759 | condizione ridondante × 14 |
| RHS=LOCATION, soglia 12 | #2747 `LOCATION <- (ERECTED<=12, LANES<=1.2, LENGTH<=120, RIVER<=1) [RHS<=12]` | #2512, #2544, #2605, #2606, #2612, #2638, #2675, #2677, #2684, #2722, #2777 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 12 | #2676 `LOCATION <- (ERECTED<=12, LENGTH<=120, REL-L<=1, RIVER<=1, TYPE<=5) [RHS<=12]` | #2513, #2576, #2633, #2761 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 12 | #2608 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, PURPOSE<=6, T-OR-D<=12, TYPE<=5) [RHS<=12]` | #2515, #2624, #2717, #2718, #2768, #2774 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2572 `LOCATION <- (LANES<=1.2, LENGTH<=80, RIVER<=1, TYPE<=5) [RHS<=12]` | #2516, #2557, #2577, #2599, #2620, #2720, #2732, #2733, #2734, #2735, #2775 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 12 | #2517 `LOCATION <- (LENGTH<=80, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=12]` | #2534, #2600, #2641, #2652, #2680, #2681, #2703, #2711, #2730, #2749, #2782 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2518 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=110, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=12]` | #2519, #2622, #2654, #2689, #2691, #2704, #2706, #2751, #2756, #2762, #2763, #2783 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 12 | #2665 `LOCATION <- (ERECTED<=6, LANES<=1.2, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #2520 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2521 `LOCATION <- (LENGTH<=20, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=12]` | #2541, #2542, #2607, #2613, #2650, #2658, #2679, #2695, #2719, #2725, #2757 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #2532 `LOCATION <- (ID<=1, LENGTH<=70, REL-L<=0, RIVER<=12, TYPE<=3) [RHS<=12]` | #2563, #2595, #2596, #2597, #2626, #2656, #2724, #2785 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2697 `LOCATION <- (ERECTED<=7, LENGTH<=100, RIVER<=1, SPAN<=5) [RHS<=12]` | #2535, #2536, #2537, #2538, #2540, #2548, #2559, #2573, #2575, #2583, #2584, #2615, #2659, #2699 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2545 `LOCATION <- (LENGTH<=120, PURPOSE<=6, REL-L<=0, RIVER<=1, TYPE<=4) [RHS<=12]` | #2568, #2673, #2712, #2744, #2748, #2758 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 12 | #2709 `LOCATION <- (ERECTED<=7, LENGTH<=100, REL-L<=1, RIVER<=1) [RHS<=12]` | #2547, #2555, #2593, #2616, #2686 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 12 | #2715 `LOCATION <- (ERECTED<=7, ID<=1, LENGTH<=120, RIVER<=1) [RHS<=12]` | #2550, #2662 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2585 `LOCATION <- (ERECTED<=7, LENGTH<=110, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #2560, #2564, #2578, #2604, #2627, #2628, #2629, #2630, #2635, #2636, #2682, #2721, #2723, #2728, #2766, #2776 | condizione ridondante × 16 |
| RHS=LOCATION, soglia 12 | #2683 `LOCATION <- (ERECTED<=6, LANES<=1.2, LENGTH<=110, PURPOSE<=6, TYPE<=4) [RHS<=12]` | #2562, #2594, #2726 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #2565 `LOCATION <- (CLEAR-G<=12, ID<=2, LENGTH<=50, REL-L<=0, T-OR-D<=12, TYPE<=5) [RHS<=12]` | #2610 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2566 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5) [RHS<=12]` | #2591, #2601, #2623, #2688, #2696, #2702 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2653 `LOCATION <- (LENGTH<=120, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=12]` | #2580, #2631, #2632, #2674, #2690, #2692, #2693, #2713, #2752, #2753 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 12 | #2582 `LOCATION <- (ERECTED<=7, LENGTH<=120, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #2625, #2701, #2740 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #2586 `LOCATION <- (LANES<=1.2, LENGTH<=80, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=12]` | #2640, #2645, #2655, #2700, #2739, #2755 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 12 | #2588 `LOCATION <- (ERECTED<=6, LENGTH<=120, MATERIAL<=4, RIVER<=1, SPAN<=5) [RHS<=12]` | #2714 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2618 `LOCATION <- (ERECTED<=7, LENGTH<=120, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=12]` | #2619, #2710, #2727 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2660 `LOCATION <- (LANES<=1.2, LENGTH<=80, RIVER<=1, SPAN<=5) [RHS<=12]` | #2729 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2664 `LOCATION <- (ERECTED<=1, LANES<=1.2, RIVER<=1, SPAN<=12) [RHS<=12]` | #2707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2746 `LOCATION <- (ERECTED<=7, LANES<=1.2, LENGTH<=120, RIVER<=1) [RHS<=12]` | #2678 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2771 `LOCATION <- (LENGTH<=110, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=12]` | #2736, #2737, #2738, #2772 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2786 `LOCATION <- (CLEAR-G<=12, LENGTH<=30, PURPOSE<=6, REL-L<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #2886, #2891 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2811 `LOCATION <- (ERECTED<=7, LENGTH<=120, REL-L<=1, RIVER<=1, TYPE<=7) [RHS<=11]` | #2787, #2794, #2800, #2812, #2852, #2854, #2868, #2882, #2892, #2905 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2788 `LOCATION <- (ERECTED<=7, ID<=1, LENGTH<=120, RIVER<=1, TYPE<=7) [RHS<=11]` | #2789, #2900 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 11 | #2855 `LOCATION <- (LENGTH<=50, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=11]` | #2791, #2793, #2796, #2817, #2875, #2877, #2918, #2919, #2921 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 11 | #2862 `LOCATION <- (ID<=1, LENGTH<=40, RIVER<=11, TYPE<=6) [RHS<=11]` | #2792, #2920 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #2810 `LOCATION <- (ERECTED<=12, LENGTH<=50, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=11]` | #2795, #2857, #2871, #2880, #2917 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2808 `LOCATION <- (ERECTED<=7, LENGTH<=100, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=11]` | #2798, #2832, #2847, #2848, #2859, #2878, #2906 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 11 | #2883 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, REL-L<=0, TYPE<=6) [RHS<=11]` | #2801 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2833 `LOCATION <- (ERECTED<=1, LANES<=1.2, REL-L<=1, RIVER<=1) [RHS<=11]` | #2805, #2899, #2912, #2913 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 11 | #2858 `LOCATION <- (ERECTED<=1, ID<=1, LANES<=1.2, PURPOSE<=6, RIVER<=1) [RHS<=11]` | #2806, #2896 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #2830 `LOCATION <- (ERECTED<=7, LENGTH<=90, RIVER<=1, SPAN<=5) [RHS<=11]` | #2809, #2813, #2815, #2818, #2819, #2820, #2821, #2822, #2835, #2837, #2853, #2866, #2867, #2879, #2888, #2894, #2903 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 11 | #2836 `LOCATION <- (ERECTED<=4, LENGTH<=120, REL-L<=1, RIVER<=1) [RHS<=11]` | #2814, #2841, #2846, #2856, #2865, #2873, #2887, #2898, #2902, #2904, #2908 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 11 | #2884 `LOCATION <- (CLEAR-G<=12, LENGTH<=50, PURPOSE<=6, SPAN<=3, T-OR-D<=12, TYPE<=6) [RHS<=11]` | #2828, #2872 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #2845 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, PURPOSE<=6, REL-L<=12, T-OR-D<=12, TYPE<=6) [RHS<=11]` | #2901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2849 `LOCATION <- (ERECTED<=5, LANES<=1.2, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=11]` | #2850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2897 `LOCATION <- (LENGTH<=50, REL-L<=1, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=11]` | #2851, #2861, #2876, #2895, #2922, #2923 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 11 | #2863 `LOCATION <- (ID<=1, LENGTH<=100, RIVER<=11, TYPE<=5) [RHS<=11]` | #2864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2910 `LOCATION <- (ERECTED<=7, LANES<=1.2, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=11]` | #2911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #2935 `LOCATION <- (ERECTED<=6, LENGTH<=120, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=10]` | #2925, #2926, #2927, #2930, #2934, #2937, #2938, #2941, #2944, #2949, #2951, #2952, #2954, #2955, #2961, #2963, #2968, #2971, #2976, #2979 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 10 | #2940 `LOCATION <- (ID<=3, LENGTH<=120, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=10]` | #2946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #2974 `LOCATION <- (ERECTED<=1, LANES<=1.2, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=10]` | #2958, #2975 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 10 | #2966 `LOCATION <- (ERECTED<=5, LANES<=1.2, MATERIAL<=4, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=10]` | #2967 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #2972 `LOCATION <- (ID<=2, LANES<=1.2, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=10]` | #2977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 9 | #2990 `LOCATION <- (ERECTED<=1, LANES<=1.2, MATERIAL<=4, REL-L<=0, RIVER<=1) [RHS<=9]` | #2982, #2989, #2991, #2992 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 9 | #2986 `LOCATION <- (LANES<=1.2, LENGTH<=20, RIVER<=11) [RHS<=9]` | #2993 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #3001 `LOCATION <- (LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=8]` | #3012, #3017, #3028, #3035, #3045, #3055, #3056, #3060, #3067, #3071, #3073, #3078, #3086, #3088, #3089, #3091 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #3030 `LOCATION <- (LANES<=1.2, LENGTH<=70, MATERIAL<=4, REL-L<=0, TYPE<=5) [RHS<=8]` | #3002, #3007, #3022, #3032, #3076, #3083 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 8 | #3004 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=8]` | #3046, #3057, #3058, #3064, #3079, #3085 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 8 | #3040 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=8]` | #3006, #3031, #3082 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 8 | #3023 `LOCATION <- (LANES<=1.2, LENGTH<=50, RIVER<=11, TYPE<=5) [RHS<=8]` | #3009, #3038, #3070, #3075, #3081 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 8 | #3043 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #3013, #3019, #3034, #3059, #3069, #3074, #3080 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #3020 `LOCATION <- (ID<=1, LENGTH<=110, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #3021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #3066 `LOCATION <- (LANES<=1.2, LENGTH<=120, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=8]` | #3024, #3033, #3036, #3053, #3061 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 7 | #3096 `LOCATION <- (CLEAR-G<=12, LENGTH<=20, PURPOSE<=6, REL-L<=1, SPAN<=5, TYPE<=6) [RHS<=7]` | #3113, #3122, #3132, #3215, #3231, #3272, #3352, #3399 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #3099 `LOCATION <- (LANES<=1.2, LENGTH<=40, RIVER<=1, T-OR-D<=12) [RHS<=7]` | #3098, #3102, #3143, #3156, #3167, #3226, #3238, #3275, #3308, #3339, #3355, #3364, #3383, #3392, #3412, #3431 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3279 `LOCATION <- (ERECTED<=7, LENGTH<=30, RIVER<=1) [RHS<=7]` | #3100, #3103, #3105, #3108, #3109, #3129, #3148, #3155, #3162, #3170, #3179, #3188, #3194, #3198, #3209, #3212, #3227, #3230, #3235, #3242, #3265, #3285, #3290, #3325, #3328, #3344, #3361, #3365, #3375, #3386, #3394, #3400, #3415, #3425 | condizione ridondante × 34 |
| RHS=LOCATION, soglia 7 | #3289 `LOCATION <- (LANES<=1.2, LENGTH<=40, RIVER<=1, SPAN<=5) [RHS<=7]` | #3104, #3107, #3110, #3115, #3116, #3142, #3149, #3153, #3158, #3163, #3174, #3182, #3190, #3196, #3201, #3203, #3210, #3224, #3233, #3240, #3254, #3256, #3259, #3261, #3273, #3282, #3284, #3309, #3311, #3326, #3341, #3345, #3350, #3356, #3362, #3371, #3381, #3385, #3388, #3395, #3409, #3424, #3430 | condizione ridondante × 42; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3164 `LOCATION <- (LANES<=1.2, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | #3106, #3160, #3376, #3414 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #3112 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=7]` | #3125, #3245, #3322, #3405 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #3396 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, REL-L<=0, TYPE<=5) [RHS<=7]` | #3114, #3140, #3246, #3250, #3408, #3419 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 7 | #3117 `LOCATION <- (LENGTH<=40, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #3135, #3145, #3150, #3154, #3161, #3173, #3181, #3189, #3191, #3199, #3202, #3205, #3214, #3217, #3219, #3220, #3221, #3232, #3239, #3241, #3255, #3257, #3260, #3267, #3277, #3278, #3286, #3291, #3302, #3303, #3312, #3314, #3315, #3318, #3342, #3347, #3351, #3357, #3370, #3373, #3377, #3387, #3391, #3404, #3418, #3426, #3433, #3435 | condizione ridondante × 44; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 7 | #3118 `LOCATION <- (ID<=1, LENGTH<=100, MATERIAL<=4, RIVER<=11, TYPE<=4) [RHS<=7]` | #3119, #3120, #3121, #3144, #3146, #3147, #3218, #3313, #3316, #3317, #3330, #3374, #3436, #3437 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LOCATION, soglia 7 | #3268 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=40, PURPOSE<=6, TYPE<=4) [RHS<=7]` | #3126, #3195, #3216, #3247, #3321, #3406 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 7 | #3236 `LOCATION <- (LENGTH<=100, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=7]` | #3157, #3159, #3204, #3206, #3222, #3237, #3299, #3300, #3301, #3310, #3349, #3372, #3382, #3390, #3401, #3416, #3417 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3184 `LOCATION <- (LANES<=1.2, LENGTH<=40, RIVER<=11, TYPE<=5) [RHS<=7]` | #3176, #3177, #3186, #3187, #3192, #3208, #3213, #3228, #3258, #3266, #3276, #3283, #3288, #3298, #3320, #3340, #3358, #3380, #3389, #3403, #3420, #3432 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3323 `LOCATION <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6, RIVER<=12, SPAN<=5, TYPE<=5) [RHS<=7]` | #3207, #3281, #3324, #3337, #3348, #3397, #3398, #3410 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3234 `LOCATION <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=7]` | #3269, #3363 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #3660 `LOCATION <- (ERECTED<=5, LENGTH<=30, RIVER<=1) [RHS<=6]` | #3442, #3443, #3444, #3445, #3449, #3451, #3453, #3454, #3457, #3458, #3461, #3462, #3469, #3471, #3472, #3473, #3476, #3477, #3478, #3479, #3480, #3481, #3482, #3483, #3485, #3488, #3497, #3500, #3503, #3512, #3513, #3515, #3519, #3520, #3521, #3523, #3526, #3531, #3533, #3535, #3536, #3537, #3539, #3543, #3548, #3550, #3551, #3552, #3558, #3565, #3570, #3571, #3573, #3574, #3578, #3579, #3580, #3582, #3584, #3587, #3592, #3593, #3595, #3596, #3602, #3603, #3604, #3611, #3617, #3621, #3627, #3628, #3629, #3644, #3648, #3651, #3653, #3657, #3666, #3670, #3673, #3678, #3690, #3693, #3696, #3697, #3698, #3699, #3700, #3701, #3702, #3703, #3715, #3721, #3724, #3729, #3737, #3750, #3751, #3759, #3767, #3770, #3772, #3774, #3776, #3778, #3780, #3782, #3784, #3788, #3793, #3795, #3797, #3803, #3816, #3818, #3825, #3826, #3827, #3828, #3829, #3830, #3831, #3832, #3837, #3848, #3850, #3852, #3854, #3860, #3861, #3883, #3885, #3893, #3894 | condizione ridondante × 135 |
| RHS=LOCATION, soglia 6 | #3575 `LOCATION <- (LENGTH<=70, REL-L<=0, SPAN<=5, T-OR-D<=12, TYPE<=3) [RHS<=6]` | #3467, #3484, #3487, #3495, #3501, #3518, #3528, #3532, #3538, #3545, #3572, #3576, #3586, #3609, #3614, #3615, #3620, #3631, #3650, #3655, #3658, #3676, #3689, #3692, #3706, #3708, #3709, #3713, #3716, #3726, #3734, #3739, #3741, #3744, #3758, #3760, #3768, #3792, #3794, #3796, #3800, #3804, #3807, #3838, #3842, #3849, #3851, #3853, #3857, #3870, #3871, #3884 | condizione ridondante × 49; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 6 | #3722 `LOCATION <- (LANES<=1.2, LENGTH<=70, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #3499, #3723, #3755, #3867 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3524 `LOCATION <- (ID<=2, LENGTH<=100, REL-L<=0, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=6]` | #3509, #3529, #3560, #3707, #3710, #3718, #3740, #3742, #3808, #3810, #3843, #3886, #3887 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3527 `LOCATION <- (ID<=1, LENGTH<=40, REL-L<=0, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=6]` | #3530, #3569, #3577, #3616, #3674, #3675, #3704, #3711, #3712, #3743, #3806, #3841, #3844 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3727 `LOCATION <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6, RIVER<=12, SPAN<=5, TYPE<=4) [RHS<=6]` | #3561, #3562, #3589, #3610, #3663, #3730, #3756, #3757, #3839 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3581 `LOCATION <- (ERECTED<=3, LANES<=1.2, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #3600, #3645 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3601 `LOCATION <- (ERECTED<=12, LANES<=1.2, LENGTH<=50, REL-L<=1, RIVER<=1) [RHS<=6]` | #3613, #3626, #3636, #3647, #3649, #3652, #3654, #3659, #3668, #3671, #3688, #3691, #3705, #3719, #3747, #3771, #3773, #3775, #3777, #3779, #3781, #3783, #3802, #3805, #3820, #3836, #3855, #3864 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 5 | #3957 `LOCATION <- (LANES<=1.2, LENGTH<=20, REL-L<=1, RIVER<=11) [RHS<=5]` | #3897, #3899, #3904, #3905, #3909, #3913, #3918, #3921, #3925, #3929, #3931, #3940, #3943, #3944, #3945, #3946, #3949, #3950, #3953, #3956, #3964, #3967, #3969, #3972, #3973, #3981, #3985, #3986, #3991, #3992, #3993, #3996, #3999, #4000, #4001, #4003, #4008, #4009, #4011, #4012, #4013, #4015, #4016, #4017, #4021, #4022, #4023, #4026, #4027, #4028, #4030, #4031, #4034, #4041, #4044, #4048, #4050, #4052, #4054, #4055, #4057, #4058, #4061, #4062, #4063, #4065, #4066, #4067, #4069, #4071, #4074 | condizione ridondante × 68; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 5 | #4035 `LOCATION <- (CLEAR-G<=12, LENGTH<=30, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=5]` | #3916, #3978, #4024, #4073 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #4042 `LOCATION <- (ERECTED<=1, ID<=1, LANES<=1.2, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=5]` | #3952, #4020, #4039, #4040 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 4 | #4087 `LOCATION <- (ERECTED<=12, LENGTH<=20, RIVER<=11) [RHS<=4]` | #4076, #4077, #4078, #4079, #4080, #4084, #4085, #4091, #4092, #4093, #4094, #4095, #4097, #4098, #4099, #4102, #4103, #4104, #4105, #4106, #4109, #4110, #4113, #4114, #4115, #4116, #4117, #4118, #4121, #4122, #4124, #4126, #4129, #4130, #4136, #4137, #4138, #4139, #4140, #4141, #4142, #4143, #4145, #4146, #4147, #4151, #4152, #4154, #4155, #4159, #4160, #4161, #4162, #4163, #4164, #4165, #4166, #4167, #4172, #4174, #4176, #4178, #4179, #4180, #4181, #4183, #4184, #4186, #4193, #4194, #4195, #4197, #4199, #4201, #4202, #4203, #4204, #4205, #4207, #4209, #4210, #4211, #4213, #4214, #4216, #4217, #4218, #4220, #4221, #4224, #4225, #4227, #4228, #4229, #4230, #4232, #4233, #4235, #4236, #4237, #4239, #4241, #4242, #4243, #4244, #4245, #4246, #4247, #4248, #4249, #4252, #4253, #4262, #4264, #4266, #4269, #4270, #4272, #4275, #4282, #4283, #4284, #4286, #4287, #4289, #4291, #4292, #4294, #4295, #4296, #4297, #4298, #4299, #4305, #4306, #4307, #4308, #4309, #4310, #4315, #4316, #4317, #4318, #4319, #4320, #4321, #4322, #4323, #4324, #4325, #4326, #4328, #4330, #4331, #4332, #4333, #4334, #4335, #4336, #4337, #4339, #4340, #4341, #4348, #4350, #4352, #4353, #4354, #4355 | condizione ridondante × 168; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #4153 `LOCATION <- (ERECTED<=12, LANES<=1.2, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=4]` | #4171, #4173, #4175, #4177, #4185, #4198, #4206, #4208, #4215, #4219, #4223, #4240, #4254, #4263, #4271, #4273, #4288, #4290, #4293, #4327, #4329, #4338, #4347, #4349, #4351 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 8 | #4839 `PURPOSE <- (T-OR-D<=12) [RHS<=8]` | #4838, #4840, #4843, #4844, #4845, #4847, #4848 | sbilanciata × 7 |
| RHS=PURPOSE, soglia 7 | #4850 `PURPOSE <- (ERECTED<=6, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=7]` | #4851, #4988 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #4853 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #4862, #4892, #4987, #5007 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #4854 `PURPOSE <- (LENGTH<=40, SPAN<=5, TYPE<=4) [RHS<=7]` | #4888 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4960 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, LOCATION<=9) [RHS<=7]` | #4858, #4861, #4878, #4895, #4903, #4911, #4914, #4922, #4953, #4962, #4967, #4978, #4985, #4999 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5013 `PURPOSE <- (ERECTED<=4, LOCATION<=12, SPAN<=5) [RHS<=7]` | #4859, #4874, #4879, #4924, #4931, #4945, #4964, #5012, #5014 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4865 `PURPOSE <- (ERECTED<=6, LENGTH<=120, SPAN<=3) [RHS<=7]` | #4891, #4907, #4986 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #4866 `PURPOSE <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=7]` | #4900, #4992 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4872 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #4875, #4958, #4975 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #4873 `PURPOSE <- (ERECTED<=3, LOCATION<=7, MATERIAL<=4) [RHS<=7]` | #5006 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4877 `PURPOSE <- (ERECTED<=3, ID<=1, RIVER<=11, T-OR-D<=12) [RHS<=7]` | #4926, #4936, #4941, #4968, #4971 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 7 | #5000 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=9, REL-L<=0) [RHS<=7]` | #4880, #5027 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4881 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #4916, #4918, #4929 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #5030 `PURPOSE <- (ERECTED<=2, LENGTH<=80) [RHS<=7]` | #4885, #4889, #4989, #5004 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #5023 `PURPOSE <- (ERECTED<=4, RIVER<=11, SPAN<=5) [RHS<=7]` | #4893, #4909, #4961, #4963, #4998, #5010, #5024 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4976 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #4894, #4902, #4921, #4952, #5003 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 7 | #4901 `PURPOSE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #4908, #4991, #5019 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4905 `PURPOSE <- (ERECTED<=1, ID<=1, MATERIAL<=4) [RHS<=7]` | #4939, #5017 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4915 `PURPOSE <- (ERECTED<=2, RIVER<=11, TYPE<=7) [RHS<=7]` | #4925, #4957 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #4920 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #4942, #5020, #5028 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #4996 `PURPOSE <- (ERECTED<=2, ID<=1, RIVER<=11) [RHS<=7]` | #4927, #4940, #4970 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #4935 `PURPOSE <- (ERECTED<=4, ID<=1, RIVER<=11, SPAN<=5) [RHS<=7]` | #4937, #4954, #4969, #4993, #4994, #4995 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #4956 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=11) [RHS<=7]` | #5009 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5008 `PURPOSE <- (LENGTH<=40, REL-L<=1, TYPE<=4) [RHS<=7]` | #4972 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4979 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #4973 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #5054 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, TYPE<=7) [RHS<=6]` | #5046, #5049, #5058, #5063, #5068 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #5073 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #5074, #5083, #5084, #5089, #5090, #5091, #5092, #5093, #5095, #5097, #5099, #5100, #5101 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5484 `PURPOSE <- (ERECTED<=9, LENGTH<=90, LOCATION<=5, MATERIAL<=2, T-OR-D<=12) [RHS<=0]` | #5114, #5117, #5185, #5368, #5568, #5729, #5730 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5144 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #5115, #5146, #5147, #5149, #5155, #5156, #5160, #5166, #5170, #5172, #5225, #5229, #5231, #5233, #5235, #5236, #5237, #5238, #5241, #5267, #5306, #5307, #5308, #5319, #5385, #5386, #5410, #5433, #5473, #5475, #5476, #5494, #5495, #5496, #5497, #5499, #5500, #5507, #5514, #5521, #5522, #5523, #5524, #5525, #5526, #5527, #5575, #5621, #5622, #5627, #5629, #5630, #5636, #5637, #5645, #5646, #5654, #5656, #5692, #5700, #5701, #5762, #5763, #5764, #5774, #5776, #5777, #5778, #5779, #5816, #5817, #5821 | condizione ridondante × 71; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5387 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=9, T-OR-D<=12) [RHS<=0]` | #5164, #5689, #5738 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #5302 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=5, MATERIAL<=4, REL-L<=1, T-OR-D<=12) [RHS<=0]` | #5766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5550 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #5469, #5510, #5708 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #5551 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #5509, #5511, #5765 | condizione ridondante × 3 |
| RHS=LENGTH, soglia 0 | #6006 `LENGTH <- (ERECTED<=12, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=12) [RHS<=0]` | #6039 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6218 `LANES <- (CLEAR-G<=12, ERECTED<=9, LENGTH<=70, LOCATION<=6) [RHS<=1]` | #6355, #6406, #6426, #6427, #6428 | condizione ridondante × 5 |
| RHS=LANES, soglia 1 | #6220 `LANES <- (CLEAR-G<=12, ERECTED<=4, LENGTH<=70, LOCATION<=10) [RHS<=1]` | #6298, #6435, #6492, #6494 | condizione ridondante × 4 |
| RHS=LANES, soglia 1 | #6221 `LANES <- (CLEAR-G<=12, ERECTED<=5, LENGTH<=30, LOCATION<=12) [RHS<=1]` | #6493 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #7317 `LANES <- (CLEAR-G<=12, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #6535, #6582, #6613, #6614, #6639, #6640, #6835, #6903, #7114, #7232, #7262, #7408, #7418, #7462, #7577 | condizione ridondante × 15 |
| RHS=LANES, soglia 0 | #7180 `LANES <- (CLEAR-G<=12, ERECTED<=9, LENGTH<=90, LOCATION<=6, TYPE<=5) [RHS<=0]` | #6560, #6570, #6597, #6598, #6609, #6669, #6712, #6970, #6971, #6972, #6973, #6975, #7064, #7166, #7167, #7168, #7169, #7181, #7182, #7183, #7235, #7236, #7237, #7238, #7239, #7243, #7244, #7245, #7288, #7299, #7314, #7315, #7344, #7373, #7410, #7412, #7415, #7438, #7439, #7440, #7441, #7487, #7599, #7602, #7703, #7705, #7706 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=LANES, soglia 0 | #6635 `LANES <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #6724, #6963, #7026 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #6714 `LANES <- (CLEAR-G<=12, ERECTED<=1, ID<=1, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #6734, #6992, #7161, #7162, #7246, #7338, #7406, #7443 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #6755 `LANES <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=30, LOCATION<=12) [RHS<=0]` | #6756, #6978, #7117 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #8097 `CLEAR-G <- (ERECTED<=12, LENGTH<=30, TYPE<=5) [RHS<=0]` | #7733, #7742, #7761, #7762, #7768, #7794, #7816, #7825, #7857, #7877, #7880, #7894, #7910, #7919, #7924, #7927, #7944, #7954, #7972, #8098, #8110, #8168, #8171, #8203, #8204, #8205, #8268, #8280, #8345, #8371, #8401, #8412 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7734 `CLEAR-G <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #7737, #7739, #7798, #7799, #7826, #7846, #7849, #7935, #7970, #8008, #8028, #8185, #8186, #8208, #8212, #8284, #8285, #8286, #8426 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=CLEAR-G, soglia 0 | #7753 `CLEAR-G <- (LENGTH<=20, LOCATION<=0, TYPE<=7) [RHS<=0]` | #7736, #7738, #7796, #7813, #7820, #7848, #7850, #7851, #7852, #7854, #7911, #7933, #7961, #7980, #7990, #8104, #8113, #8114, #8117, #8266, #8269, #8301, #8318, #8319, #8323, #8324, #8354, #8355, #8359, #8360, #8423, #8424, #8428 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7746 `CLEAR-G <- (ID<=1, LENGTH<=40, RIVER<=11, SPAN<=5) [RHS<=0]` | #7741, #7743, #7781, #7810, #7835, #7840, #7898, #7914, #7915, #7943, #7945, #7960, #7984, #7985, #7987, #7988, #7989, #8023, #8032, #8034, #8053, #8103, #8115, #8138, #8142, #8152, #8157, #8161, #8164, #8165, #8210, #8230, #8260, #8293, #8294, #8304, #8305, #8308, #8366, #8367, #8394, #8404, #8418, #8419, #8420 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=CLEAR-G, soglia 0 | #7818 `CLEAR-G <- (ERECTED<=3, ID<=1, LANES<=1.2, LOCATION<=1) [RHS<=0]` | #7747, #7760, #7897, #8024, #8064, #8127, #8134, #8188, #8224, #8240, #8261, #8276, #8282, #8283, #8408 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #7763 `CLEAR-G <- (ERECTED<=7, LENGTH<=50, RIVER<=1) [RHS<=0]` | #7764, #7871, #8006, #8019, #8052, #8192, #8193, #8215 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7964 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=12) [RHS<=0]` | #7778, #7965, #7971, #8177, #8187, #8216, #8217, #8259, #8380 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=CLEAR-G, soglia 0 | #7782 `CLEAR-G <- (ERECTED<=12, LENGTH<=70, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #7783, #7784, #7785, #7786, #7788, #7844, #7866, #7913, #7916, #7923, #7939, #7940, #7950, #7951, #7962, #7966, #7967, #8001, #8051, #8067, #8122, #8123, #8139, #8163, #8173, #8198, #8213, #8214, #8219, #8255, #8295, #8348, #8352, #8364, #8365, #8383, #8429, #8432 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 17 |
| RHS=CLEAR-G, soglia 0 | #8431 `CLEAR-G <- (ERECTED<=11, LENGTH<=0) [RHS<=0]` | #7789, #7800, #7806, #7819, #7834, #7917, #7920, #7921, #7928, #7952, #7955, #8093, #8094, #8096, #8099, #8136, #8153, #8169, #8201, #8245, #8278, #8281, #8337, #8338, #8344, #8346, #8353, #8372, #8382, #8402, #8422 | condizione ridondante × 31 |
| RHS=CLEAR-G, soglia 0 | #7791 `CLEAR-G <- (LENGTH<=50, LOCATION<=12, REL-L<=0, T-OR-D<=12, TYPE<=7) [RHS<=0]` | #7907, #8288, #8414 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #7856 `CLEAR-G <- (ERECTED<=12, ID<=1, LENGTH<=30, TYPE<=6) [RHS<=0]` | #7795, #7918, #8128 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #7815 `CLEAR-G <- (ERECTED<=12, LENGTH<=30, PURPOSE<=7, TYPE<=6) [RHS<=0]` | #7895, #8146, #8167, #8206, #8370, #8373, #8413 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #7828 `CLEAR-G <- (LANES<=1.2, LENGTH<=70, MATERIAL<=4, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #8297 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8003 `CLEAR-G <- (LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=1, T-OR-D<=12) [RHS<=0]` | #7830, #8220 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8004 `CLEAR-G <- (LENGTH<=40, PURPOSE<=6, REL-L<=0, RIVER<=11, T-OR-D<=12) [RHS<=0]` | #7831, #8221 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7874 `CLEAR-G <- (ID<=1, LENGTH<=70, RIVER<=1, SPAN<=5, T-OR-D<=12) [RHS<=0]` | #8257, #8258 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7958 `CLEAR-G <- (LANES<=1.2, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #7976 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8010 `CLEAR-G <- (LENGTH<=30, LOCATION<=3, MATERIAL<=4, T-OR-D<=12) [RHS<=0]` | #8247 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8095 `CLEAR-G <- (ERECTED<=7, LENGTH<=30, TYPE<=6) [RHS<=0]` | #8170 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8289 `CLEAR-G <- (LANES<=1.2, LENGTH<=70, LOCATION<=12, MATERIAL<=4, T-OR-D<=12) [RHS<=0]` | #8306, #8307 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #8561 `T-OR-D <- (CLEAR-G<=12, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #9057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8593 `T-OR-D <- (CLEAR-G<=12, ID<=1, LENGTH<=40, REL-L<=1, RIVER<=12) [RHS<=0]` | #8723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #9107 `MATERIAL <- (T-OR-D<=12) [RHS<=5]` | #9108, #9111 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #9114 `MATERIAL <- (ID<=2, LOCATION<=2, REL-L<=0) [RHS<=5]` | #9118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #9119 `MATERIAL <- (CLEAR-G<=12, ID<=1, LOCATION<=2) [RHS<=5]` | #9116 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9538 `MATERIAL <- (ERECTED<=7, LENGTH<=20) [RHS<=3]` | #9128, #9256, #9280, #9281, #9288, #9403, #9468, #9536, #9539 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9189 `MATERIAL <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, REL-L<=0) [RHS<=3]` | #9132, #9224, #9332, #9364, #9507 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #9133 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=1) [RHS<=3]` | #9177, #9310, #9311, #9312, #9506 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #9217 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #9141, #9159, #9275, #9347, #9423, #9424, #9425, #9511 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 3 | #9147 `MATERIAL <- (ERECTED<=12, LENGTH<=70, PURPOSE<=6, RIVER<=11) [RHS<=3]` | #9226, #9382, #9441, #9541 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9271 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=40, REL-L<=0) [RHS<=3]` | #9148 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9402 `MATERIAL <- (ERECTED<=3, LANES<=1.2, LENGTH<=80) [RHS<=3]` | #9152, #9255, #9333, #9378, #9520, #9535 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #9163 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, SPAN<=5) [RHS<=3]` | #9254, #9442, #9459, #9492, #9493 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #9406 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, PURPOSE<=6, RIVER<=11, SPAN<=3) [RHS<=3]` | #9219, #9220, #9290, #9291, #9292, #9293, #9407, #9471 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9522 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, TYPE<=7) [RHS<=3]` | #9228 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9404 `MATERIAL <- (ERECTED<=12, LANES<=0.9, LENGTH<=120) [RHS<=3]` | #9234, #9491, #9513 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9346 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #9384 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9645 `MATERIAL <- (ERECTED<=12, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #9546, #9580, #9718, #9719, #9750, #9751, #9752, #9878, #9888, #9981, #10040, #10042, #10043, #10148, #10175, #10252, #10308, #10312 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #9554 `MATERIAL <- (ERECTED<=0, LENGTH<=120, SPAN<=3) [RHS<=0]` | #9555, #9615, #9826, #9827, #9834, #9901, #9963, #9988, #9990, #10011, #10038, #10041, #10073, #10111, #10112, #10113, #10206, #10216, #10217, #10232, #10234, #10245, #10301, #10302, #10307 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=MATERIAL, soglia 0 | #9987 `MATERIAL <- (CLEAR-G<=12, LOCATION<=0, REL-L<=0, TYPE<=4) [RHS<=0]` | #9563, #9564, #9938, #9939, #9983, #10118, #10270 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #9609 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=110, REL-L<=0, TYPE<=5) [RHS<=0]` | #9678, #9745, #9845, #9931, #10115, #10116, #10229 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #9753 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #9611, #9819, #10009, #10010, #10117, #10126, #10300 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=MATERIAL, soglia 0 | #9612 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #9843, #9844, #9930, #10157, #10158, #10159, #10165 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9624 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=4, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #9625, #9627, #10013, #10087, #10133, #10134 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #10299 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, TYPE<=5) [RHS<=0]` | #9651, #9754, #10008 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #9874 `MATERIAL <- (ERECTED<=12, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #9658, #9659, #9759, #9770, #9771, #9772, #9804, #9805, #9806, #9808, #9813, #9851, #9875, #9885, #9886, #9887, #9921, #10007, #10022, #10149, #10204, #10272 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9728 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=12, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #9729, #9730, #9783, #9784, #9794, #9852, #9853, #10119, #10187, #10188, #10189 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #9774 `MATERIAL <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=20, REL-L<=12, SPAN<=5) [RHS<=0]` | #9741, #9775, #9825, #9902, #10247, #10248, #10249 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10006 `MATERIAL <- (ERECTED<=12, LANES<=1.2, LENGTH<=120, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #10273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10198 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #10145, #10246 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10451 `SPAN <- (LANES<=0.9, LOCATION<=0, MATERIAL<=2, T-OR-D<=12) [RHS<=6]` | #10316, #10329, #10366, #10386, #10487, #10489, #10505 | condizione ridondante × 7 |
| RHS=SPAN, soglia 6 | #10379 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #10319, #10336, #10337, #10340, #10349, #10387, #10456, #10468, #10497, #10514, #10522 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10324 `SPAN <- (ERECTED<=4, LANES<=1.2, LOCATION<=1) [RHS<=6]` | #10325, #10328, #10346, #10371, #10376, #10401, #10413, #10420, #10433, #10435, #10461, #10494, #10508, #10526 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10515 `SPAN <- (ERECTED<=3, LENGTH<=120, PURPOSE<=6) [RHS<=6]` | #10327, #10364, #10373, #10516 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10330 `SPAN <- (LENGTH<=40, PURPOSE<=6, RIVER<=11) [RHS<=6]` | #10357 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10432 `SPAN <- (ERECTED<=5, ID<=1, LANES<=0.9, LOCATION<=3, REL-L<=1) [RHS<=6]` | #10331 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10443 `SPAN <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=12) [RHS<=6]` | #10332, #10382, #10383, #10392, #10448, #10483 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10404 `SPAN <- (ERECTED<=4, LANES<=1.2, LOCATION<=2, T-OR-D<=12) [RHS<=6]` | #10333, #10395, #10470, #10502, #10503, #10509 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #10334 `SPAN <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #10353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10351 `SPAN <- (ERECTED<=6, LANES<=1.2, LOCATION<=3, PURPOSE<=6, RIVER<=12, T-OR-D<=12) [RHS<=6]` | #10389, #10406, #10460 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10523 `SPAN <- (ERECTED<=3, LENGTH<=90) [RHS<=6]` | #10355, #10356, #10455, #10510, #10524 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10372 `SPAN <- (ERECTED<=4, LANES<=1.2, LOCATION<=4, RIVER<=11, T-OR-D<=12, TYPE<=5) [RHS<=6]` | #10495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10518 `SPAN <- (LENGTH<=120, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #10374, #10411 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10381 `SPAN <- (CLEAR-G<=12, LOCATION<=0, PURPOSE<=5, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #10425 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10390 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=12) [RHS<=6]` | #10504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10412 `SPAN <- (LOCATION<=0, MATERIAL<=4, PURPOSE<=7, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #10453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10467 `SPAN <- (ID<=1, LENGTH<=90, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #10496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10469 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=3, REL-L<=1, RIVER<=12) [RHS<=6]` | #10484 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10472 `SPAN <- (ERECTED<=4, LANES<=1.2, LOCATION<=4, REL-L<=1, RIVER<=11) [RHS<=6]` | #10485 | condizione ridondante × 1 |
| RHS=SPAN, soglia 4 | #10530 `SPAN <- (ERECTED<=1, ID<=1, LENGTH<=70) [RHS<=4]` | #10528, #10529, #10531, #10532, #10533, #10534 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10536 `SPAN <- (ERECTED<=12, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=12) [RHS<=0]` | #10601, #10639, #10768 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #10727 `SPAN <- (ERECTED<=3, LOCATION<=1, REL-L<=0, T-OR-D<=12, TYPE<=4) [RHS<=0]` | #10551, #10647, #10745, #10746, #10747, #10748, #10764, #10786, #10787, #10788, #10858, #10859, #10860, #10906, #10925 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=SPAN, soglia 0 | #10715 `SPAN <- (ERECTED<=2, LENGTH<=70, LOCATION<=12) [RHS<=0]` | #10556, #10557, #10558, #10582, #10583, #10608, #10622, #10624, #10625, #10626, #10632, #10637, #10654, #10669, #10675, #10693, #10766, #10774, #10775, #10808, #10815, #10823, #10825, #10826, #10827, #10851, #10865, #10876, #10877, #10895, #10923, #10929, #10930, #10931 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #10850 `SPAN <- (ERECTED<=2, LANES<=1.2, LENGTH<=80) [RHS<=0]` | #10579, #10592, #10659, #10660, #10734, #10739, #10816, #10852, #10907 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10676 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=12, T-OR-D<=12) [RHS<=0]` | #10819, #10902 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10946 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #11062, #11137, #11148 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10950 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10988 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=12, T-OR-D<=12, TYPE<=7) [RHS<=2]` | #10951, #11116, #11189 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #10994 `REL-L <- (ERECTED<=8, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #10953, #10954, #10984, #11079, #11136, #11157, #11171, #11174, #11175, #11180, #11210 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10963 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #10965, #11113 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10966 `REL-L <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=70, RIVER<=11) [RHS<=2]` | #11077, #11103 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11129 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=12) [RHS<=2]` | #10972, #10974, #10995, #10996, #11028, #11056, #11057, #11066, #11072, #11073, #11086, #11104, #11117, #11165 | condizione ridondante × 14 |
| RHS=REL-L, soglia 2 | #10982 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=2]` | #10997, #11031, #11128 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10987 `REL-L <- (ERECTED<=8, ID<=1, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11075, #11087, #11166, #11173 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10993 `REL-L <- (ERECTED<=12, LOCATION<=3, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11135 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11204 `REL-L <- (ERECTED<=5, LOCATION<=1) [RHS<=2]` | #11014, #11193, #11231 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11063 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=7, T-OR-D<=12) [RHS<=2]` | #11019, #11222 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11038 `REL-L <- (CLEAR-G<=12, LENGTH<=70, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #11201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11041 `REL-L <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #11042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11127 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=110, LOCATION<=12) [RHS<=2]` | #11065, #11202, #11230 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11130 `REL-L <- (CLEAR-G<=12, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #11067, #11131, #11172, #11236 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11093 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=120, RIVER<=11, SPAN<=5) [RHS<=2]` | #11150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11109 `REL-L <- (CLEAR-G<=12, LANES<=1.2, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11143 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, RIVER<=11) [RHS<=2]` | #11226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11192 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=12) [RHS<=2]` | #11160 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11512 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, SPAN<=5) [RHS<=1]` | #11247, #11405, #11608 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #11641 `REL-L <- (ERECTED<=5, LOCATION<=1, TYPE<=5) [RHS<=1]` | #11288, #11289, #11290, #11319, #11359, #11361, #11362, #11436, #11437, #11566, #11567, #11588, #11618, #11620, #11677 | condizione ridondante × 15 |
| RHS=REL-L, soglia 1 | #11666 `REL-L <- (ERECTED<=11, LOCATION<=0) [RHS<=1]` | #11643 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #11762 `REL-L <- (ERECTED<=12, LOCATION<=0, MATERIAL<=4) [RHS<=0]` | #11804, #11964, #12391, #12415, #12428, #12430, #12447, #12521 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #12138 `REL-L <- (CLEAR-G<=12, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #12426, #12427 | condizione ridondante × 2 |
| RHS=TYPE, soglia 8 | #12559 `TYPE <- (T-OR-D<=12) [RHS<=8]` | #12562, #12575 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #12566 `TYPE <- (ERECTED<=12, ID<=2, LOCATION<=12) [RHS<=8]` | #12573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #12570 `TYPE <- (CLEAR-G<=12, ID<=1, LOCATION<=2) [RHS<=8]` | #12567 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #13028 `TYPE <- (ERECTED<=1, LENGTH<=120) [RHS<=7]` | #12583, #12602, #12657, #12658, #12779, #12780, #12781, #12827, #12830, #12831, #12834, #12835, #12867, #12869, #12994, #12995, #12996, #13005, #13029 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12593 `TYPE <- (CLEAR-G<=12, LENGTH<=30, LOCATION<=8) [RHS<=7]` | #12590, #12600, #12601, #12604, #12614, #12615, #12617, #12618, #12633, #12635, #12663, #12664, #12671, #12673, #12674, #12675, #12685, #12692, #12696, #12701, #12726, #12733, #12749, #12751, #12752, #12778, #12782, #12806, #12807, #12808, #12817, #12828, #12829, #12833, #12862, #12901, #12907, #12908, #12909, #12915, #12920, #12921, #12943, #12947, #12966, #12968, #13013, #13027 | condizione ridondante × 48 |
| RHS=TYPE, soglia 7 | #12748 `TYPE <- (CLEAR-G<=12, ERECTED<=8, LENGTH<=120, LOCATION<=2) [RHS<=7]` | #12623, #12753, #12822, #12842, #12848, #12873, #12969, #13008, #13009 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #12791 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #12879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13056 `TYPE <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=20, RIVER<=11) [RHS<=6]` | #13039, #13040, #13051, #13052, #13220, #13259, #13423, #13424, #13426, #13428, #13429, #13435, #13436, #13445, #13447, #13569, #13635 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13087 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #13160, #13162, #13176, #13224, #13270, #13275, #13419, #13644 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #13416 `TYPE <- (ERECTED<=12, ID<=1, LENGTH<=120, LOCATION<=3) [RHS<=6]` | #13095 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13371 `TYPE <- (ERECTED<=0, ID<=1, LENGTH<=120) [RHS<=6]` | #13129, #13146, #13193, #13229, #13250, #13298, #13321, #13370, #13378, #13379, #13403, #13406, #13413, #13450, #13571, #13572, #13577, #13601, #13615, #13616 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 5 | #13803 `TYPE <- (CLEAR-G<=12, ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=12) [RHS<=5]` | #13685, #13728, #13743, #13826 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #13859 `TYPE <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=40, LOCATION<=12, PURPOSE<=7, REL-L<=1) [RHS<=0]` | #13860, #14043, #14199, #14438 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=TYPE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 12556 | `TYPE <- (LANES<=1.2) [RHS<=8]` | 86 |
| 12559 | `TYPE <- (T-OR-D<=12) [RHS<=8]` | 101 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 24.72%; il minimo è 24.72%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 14711 a 12496 regole riduce il termine quadratico di circa **1.4 volte** ((14711/12496)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 12138 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_14_4/soglia_12/rfd_potate_bridges_14_4_soglia_12.csv`
