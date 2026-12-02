# Potatura semantica delle RFD — bridges_42_1, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_bridges.csv`
- Dataset: `bridges_42_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 14711 |
| RFD dopo il pruning | 10349 |
| RFD rimosse | 4362 |
| Riduzione | 29.7% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 10349 |
| Cluster con più di una RFD | 584 |
| Cluster da una sola RFD | 9765 |
| RFD con donor set vuoto (non fuse) | 9562 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.02x |

## Lettura del risultato

La riduzione è 29.7% (4362 regole su 14711). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 584 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 2 regole; rappresentante scelta: #4998 `PURPOSE <- (ERECTED<=4, MATERIAL<=2, RIVER<=11, T-OR-D<=12) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4963 | `PURPOSE <- (CLEAR-G<=12, ERECTED<=4, MATERIAL<=2, RIVER<=11, T-OR-D<=12) [RHS<=7]` | 5 | 16 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 4998 | `PURPOSE <- (ERECTED<=4, MATERIAL<=2, RIVER<=11, T-OR-D<=12) [RHS<=7]` | 4 | 16 | 0.0000 | 0.0000 | **rappresentante** |

La regola #4963 ha 5 attributi LHS contro 4 di #4998, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=PURPOSE, soglia RHS=8. Cluster di 8 regole; rappresentante scelta: #4839 `PURPOSE <- (T-OR-D<=12) [RHS<=8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4838 | `PURPOSE <- (RIVER<=12) [RHS<=8]` | 1 | 719 | 0.7215 | 0.0934 | sbilanciata (somma distanze 0.7215 contro 0.0934) |
| 4839 | `PURPOSE <- (T-OR-D<=12) [RHS<=8]` | 1 | 696 | 0.0934 | 0.0000 | **rappresentante** |
| 4845 | `PURPOSE <- (CLEAR-G<=12) [RHS<=8]` | 1 | 679 | 0.1178 | 0.0000 | sbilanciata (somma distanze 0.1178 contro 0.0934) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #4839 ha la somma di distanze minima (0.0934). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #4838 (0.7215). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 12 | #2614 `LOCATION <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=7) [RHS<=12]` | #2507, #2604, #2613, #2689, #2754 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 12 | #2508 `LOCATION <- (LANES<=1.2, LENGTH<=80, RIVER<=1, T-OR-D<=12) [RHS<=12]` | #2720 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2647 `LOCATION <- (ERECTED<=4, LENGTH<=110, REL-L<=0, TYPE<=5) [RHS<=12]` | #2509, #2512, #2513, #2520, #2524, #2530, #2531, #2536, #2538, #2539, #2540, #2547, #2548, #2549, #2554, #2555, #2559, #2560, #2571, #2573, #2582, #2583, #2584, #2585, #2588, #2590, #2593, #2594, #2605, #2615, #2616, #2618, #2619, #2628, #2629, #2633, #2635, #2638, #2661, #2663, #2665, #2675, #2676, #2678, #2682, #2683, #2686, #2697, #2698, #2699, #2709, #2710, #2721, #2726, #2727, #2728, #2743, #2746, #2766, #2767, #2776, #2781 | condizione ridondante × 56; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LOCATION, soglia 12 | #2510 `LOCATION <- (ID<=2, LENGTH<=70, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=12]` | #2602, #2603, #2643, #2644, #2654, #2691, #2751, #2756 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 12 | #2702 `LOCATION <- (LENGTH<=10, RIVER<=11, SPAN<=5, T-OR-D<=12) [RHS<=12]` | #2511, #2514, #2517, #2533, #2534, #2557, #2562, #2586, #2623, #2681, #2719, #2731, #2739, #2759 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2515 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=12]` | #2608, #2624, #2717, #2768, #2774 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #2521 `LOCATION <- (LENGTH<=20, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=12]` | #2516, #2572, #2576, #2577, #2625, #2627, #2645, #2679, #2694, #2703, #2723, #2732 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2518 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=110, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=12]` | #2704, #2763, #2783 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #2519 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=12]` | #2706, #2762 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2611 `LOCATION <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=100, REL-L<=0) [RHS<=12]` | #2522, #2525, #2546, #2550, #2558, #2569, #2587, #2634, #2657, #2662, #2666, #2708, #2765, #2778 | condizione ridondante × 14 |
| RHS=LOCATION, soglia 12 | #2660 `LOCATION <- (LANES<=1.2, LENGTH<=80, RIVER<=1, SPAN<=5) [RHS<=12]` | #2523, #2598, #2641, #2652, #2729 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 12 | #2526 `LOCATION <- (CLEAR-G<=12, ERECTED<=4, LENGTH<=80, REL-L<=0, TYPE<=6) [RHS<=12]` | #2527, #2553, #2570, #2606, #2701, #2764 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2747 `LOCATION <- (ERECTED<=12, LANES<=1.2, LENGTH<=120, RIVER<=1) [RHS<=12]` | #2529, #2535 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2648 `LOCATION <- (ERECTED<=7, LENGTH<=70, REL-L<=0, TYPE<=5) [RHS<=12]` | #2537, #2543, #2630, #2636, #2649, #2671, #2672, #2677, #2740 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2650 `LOCATION <- (ID<=2, LENGTH<=20, RIVER<=11, SPAN<=5) [RHS<=12]` | #2541, #2542, #2695, #2725 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 12 | #2545 `LOCATION <- (LENGTH<=120, PURPOSE<=6, REL-L<=0, RIVER<=1, TYPE<=4) [RHS<=12]` | #2544, #2714, #2733, #2734, #2748 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2592 `LOCATION <- (ERECTED<=1, LANES<=1.2, LENGTH<=120, TYPE<=4) [RHS<=12]` | #2551, #2556, #2561, #2579, #2589, #2617, #2626, #2637, #2639, #2646, #2664, #2667, #2668, #2670, #2685, #2687, #2707, #2715, #2741, #2745, #2780, #2784 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=LOCATION, soglia 12 | #2552 `LOCATION <- (LANES<=1.2, LENGTH<=110, REL-L<=1, RIVER<=1) [RHS<=12]` | #2761 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2563 `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=90, REL-L<=0, T-OR-D<=12, TYPE<=5) [RHS<=12]` | #2770, #2773, #2785 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #2696 `LOCATION <- (CLEAR-G<=12, LENGTH<=10, REL-L<=0, TYPE<=7) [RHS<=12]` | #2564, #2565, #2607, #2610, #2658, #2716 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 12 | #2566 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5) [RHS<=12]` | #2601, #2688, #2711, #2782 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 12 | #2567 `LOCATION <- (LENGTH<=0, RIVER<=11, SPAN<=5) [RHS<=12]` | #2722 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2737 `LOCATION <- (CLEAR-G<=12, ID<=2, LENGTH<=90, REL-L<=1, RIVER<=11, SPAN<=3, TYPE<=6) [RHS<=12]` | #2568 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2574 `LOCATION <- (CLEAR-G<=12, ERECTED<=5, LENGTH<=120, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=12]` | #2659, #2760 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #2771 `LOCATION <- (LENGTH<=110, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=12]` | #2580, #2640, #2673, #2690, #2712, #2736, #2738, #2758, #2772, #2775 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2591 `LOCATION <- (LENGTH<=10, REL-L<=0, RIVER<=11) [RHS<=12]` | #2757 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2599 `LOCATION <- (LANES<=1.2, LENGTH<=110, PURPOSE<=6, RIVER<=1, T-OR-D<=12) [RHS<=12]` | #2600, #2612, #2620, #2735, #2744 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=LOCATION, soglia 12 | #2609 `LOCATION <- (CLEAR-G<=12, ERECTED<=4, ID<=1, LENGTH<=120, REL-L<=0, RIVER<=12, TYPE<=7) [RHS<=12]` | #2742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2622 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=110, PURPOSE<=6, REL-L<=12, SPAN<=5, TYPE<=6) [RHS<=12]` | #2705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2631 `LOCATION <- (LENGTH<=90, PURPOSE<=6, RIVER<=1, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=12]` | #2692, #2693, #2713, #2753 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 12 | #2653 `LOCATION <- (LENGTH<=120, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=12]` | #2632, #2752 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2755 `LOCATION <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, SPAN<=3, T-OR-D<=12, TYPE<=6) [RHS<=12]` | #2642, #2655 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2651 `LOCATION <- (LENGTH<=0, MATERIAL<=4, PURPOSE<=6, SPAN<=5, TYPE<=7) [RHS<=12]` | #2684, #2777 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2749 `LOCATION <- (LANES<=1.2, LENGTH<=120, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #2674 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2680 `LOCATION <- (ID<=2, LENGTH<=80, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=12]` | #2700, #2730 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #2786 `LOCATION <- (CLEAR-G<=12, LENGTH<=30, PURPOSE<=6, REL-L<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #2891 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2841 `LOCATION <- (LENGTH<=40, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=11]` | #2787, #2861 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2842 `LOCATION <- (ERECTED<=6, ID<=1, LENGTH<=120, RIVER<=1) [RHS<=11]` | #2788, #2789, #2790, #2797, #2806, #2807, #2826, #2827, #2839, #2840, #2858, #2860, #2870, #2890, #2893, #2896, #2899, #2900, #2907, #2912, #2913, #2914, #2915 | condizione ridondante × 23 |
| RHS=LOCATION, soglia 11 | #2855 `LOCATION <- (LENGTH<=50, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=11]` | #2791, #2796, #2817, #2846, #2851, #2878, #2897 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 11 | #2833 `LOCATION <- (ERECTED<=1, LANES<=1.2, REL-L<=1, RIVER<=1) [RHS<=11]` | #2792, #2805, #2816, #2869, #2881 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 11 | #2793 `LOCATION <- (ID<=2, LENGTH<=50, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=11]` | #2875, #2876, #2877, #2919, #2921, #2922 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 11 | #2830 `LOCATION <- (ERECTED<=7, LENGTH<=90, RIVER<=1, SPAN<=5) [RHS<=11]` | #2794, #2798, #2808, #2809, #2811, #2812, #2813, #2814, #2815, #2819, #2821, #2836, #2837, #2847, #2848, #2849, #2850, #2852, #2853, #2856, #2866, #2867, #2868, #2873, #2879, #2882, #2888, #2894, #2895, #2902, #2903, #2905, #2908, #2910, #2911 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 11 | #2835 `LOCATION <- (ERECTED<=7, LENGTH<=70, REL-L<=1, RIVER<=1) [RHS<=11]` | #2795, #2810, #2820, #2822 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 11 | #2799 `LOCATION <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=90, RIVER<=11, SPAN<=5) [RHS<=11]` | #2823, #2916 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2883 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, REL-L<=0, TYPE<=6) [RHS<=11]` | #2801, #2904 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #2802 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=40, PURPOSE<=6, REL-L<=1, TYPE<=6) [RHS<=11]` | #2886, #2901 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2804 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=11]` | #2865 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2918 `LOCATION <- (CLEAR-G<=12, ID<=2, LENGTH<=50, RIVER<=11, SPAN<=3, TYPE<=6) [RHS<=11]` | #2828, #2872 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #2829 `LOCATION <- (LANES<=1.2, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=11]` | #2892 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2880 `LOCATION <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=50, REL-L<=1, RIVER<=11, TYPE<=6) [RHS<=11]` | #2832 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2887 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=110, REL-L<=0, SPAN<=5, TYPE<=6) [RHS<=11]` | #2859, #2898 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #2863 `LOCATION <- (ID<=1, LENGTH<=100, RIVER<=11, TYPE<=5) [RHS<=11]` | #2864, #2874 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2884 `LOCATION <- (CLEAR-G<=12, LENGTH<=50, PURPOSE<=6, SPAN<=3, T-OR-D<=12, TYPE<=6) [RHS<=11]` | #2885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2923 `LOCATION <- (LANES<=1.2, LENGTH<=30, MATERIAL<=4, PURPOSE<=6, T-OR-D<=12, TYPE<=6) [RHS<=11]` | #2917 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #2931 `LOCATION <- (ERECTED<=0, LANES<=1.2, RIVER<=1) [RHS<=10]` | #2924, #2928, #2932, #2933, #2936, #2939, #2942, #2948, #2950, #2953, #2957, #2958, #2959, #2960, #2962, #2964, #2965, #2969, #2970, #2973, #2974, #2975 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 10 | #2935 `LOCATION <- (ERECTED<=6, LENGTH<=120, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=10]` | #2925, #2926, #2927, #2937, #2938, #2941, #2945, #2951, #2954, #2955, #2963, #2967, #2968, #2976, #2979 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 10 | #2929 `LOCATION <- (CLEAR-G<=12, ERECTED<=0, LENGTH<=120, RIVER<=11) [RHS<=10]` | #2943, #2947, #2956, #2978 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #2961 `LOCATION <- (ERECTED<=5, LENGTH<=110, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=10]` | #2930, #2934, #2944, #2949, #2966 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 10 | #2940 `LOCATION <- (ID<=3, LENGTH<=120, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=10]` | #2946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #2952 `LOCATION <- (CLEAR-G<=12, ERECTED<=5, LENGTH<=120, PURPOSE<=6, REL-L<=1, SPAN<=5, TYPE<=6) [RHS<=10]` | #2971 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #2972 `LOCATION <- (ID<=2, LANES<=1.2, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=10]` | #2977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 9 | #2990 `LOCATION <- (ERECTED<=1, LANES<=1.2, MATERIAL<=4, REL-L<=0, RIVER<=1) [RHS<=9]` | #2980, #2982, #2985, #2988, #2989, #2991, #2992, #2994 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 9 | #2987 `LOCATION <- (LANES<=1.2, LENGTH<=50, RIVER<=1) [RHS<=9]` | #2981, #2984 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 8 | #3039 `LOCATION <- (ERECTED<=2, LENGTH<=120, REL-L<=0, TYPE<=5) [RHS<=8]` | #2995, #2996, #2998, #3003, #3011, #3020, #3021, #3025, #3026, #3027, #3044, #3048, #3050, #3052, #3068, #3090 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #2999 `LOCATION <- (LANES<=1.2, LENGTH<=50, RIVER<=1, T-OR-D<=12) [RHS<=8]` | #3070 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #3010 `LOCATION <- (CLEAR-G<=12, ERECTED<=2, LENGTH<=120, REL-L<=0, TYPE<=6) [RHS<=8]` | #3000, #3018, #3037, #3087 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 8 | #3001 `LOCATION <- (LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=8]` | #3012, #3017, #3019, #3028, #3053, #3055, #3067, #3069, #3074, #3080, #3081, #3089, #3091 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #3002 `LOCATION <- (CLEAR-G<=12, ERECTED<=5, LENGTH<=120, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=8]` | #3007, #3076 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #3004 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=8]` | #3057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #3006 `LOCATION <- (CLEAR-G<=12, ID<=2, LANES<=1.2, LENGTH<=50, PURPOSE<=6, REL-L<=12, T-OR-D<=12, TYPE<=6) [RHS<=8]` | #3082 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #3008 `LOCATION <- (CLEAR-G<=12, ERECTED<=5, ID<=1, LENGTH<=120, PURPOSE<=6, REL-L<=0, TYPE<=7) [RHS<=8]` | #3014, #3054 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 8 | #3013 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=8]` | #3009, #3064, #3073, #3085, #3086 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 8 | #3015 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=70, PURPOSE<=6, TYPE<=3) [RHS<=8]` | #3063 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #3083 `LOCATION <- (CLEAR-G<=12, ERECTED<=5, LENGTH<=120, REL-L<=0, SPAN<=5, TYPE<=6) [RHS<=8]` | #3022, #3032, #3033 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 8 | #3023 `LOCATION <- (LANES<=1.2, LENGTH<=50, RIVER<=11, TYPE<=5) [RHS<=8]` | #3024, #3030, #3038, #3071 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 8 | #3065 `LOCATION <- (ERECTED<=0, LANES<=1.2, REL-L<=0, RIVER<=1) [RHS<=8]` | #3029, #3041, #3047, #3051, #3077 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 8 | #3040 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=8]` | #3031 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #3043 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #3034, #3035, #3046, #3058, #3060, #3061, #3079 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 8 | #3036 `LOCATION <- (LANES<=1.2, LENGTH<=40, PURPOSE<=6, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=8]` | #3056, #3075 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #3042 `LOCATION <- (ID<=1, LENGTH<=10, RIVER<=11) [RHS<=8]` | #3084 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #3045 `LOCATION <- (CLEAR-G<=12, ID<=2, LENGTH<=50, PURPOSE<=6, SPAN<=3, T-OR-D<=12, TYPE<=6) [RHS<=8]` | #3059, #3078 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #3049 `LOCATION <- (LANES<=1.2, LENGTH<=50, RIVER<=1, SPAN<=5) [RHS<=8]` | #3088 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #3062 `LOCATION <- (CLEAR-G<=12, ERECTED<=5, ID<=1, LENGTH<=120, PURPOSE<=6, TYPE<=5) [RHS<=8]` | #3092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3093 `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=100, PURPOSE<=6, RIVER<=12, TYPE<=4) [RHS<=7]` | #3138 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3434 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=40, PURPOSE<=6) [RHS<=7]` | #3094, #3139 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #3111 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=110, RIVER<=11, TYPE<=5) [RHS<=7]` | #3095, #3118, #3121, #3146, #3218, #3332, #3334, #3336, #3354, #3369, #3436, #3437 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LOCATION, soglia 7 | #3234 `LOCATION <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=7]` | #3096, #3122, #3132, #3199, #3328, #3348, #3350, #3363 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3260 `LOCATION <- (CLEAR-G<=12, ERECTED<=7, LENGTH<=70, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=7]` | #3098, #3285 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3165 `LOCATION <- (LANES<=1.2, LENGTH<=50, REL-L<=1, RIVER<=1) [RHS<=7]` | #3099, #3192, #3220, #3221, #3302 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=LOCATION, soglia 7 | #3100 `LOCATION <- (LANES<=1.2, LENGTH<=20, RIVER<=11, T-OR-D<=12) [RHS<=7]` | #3164, #3170, #3210, #3217, #3228, #3340 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3225 `LOCATION <- (CLEAR-G<=12, ERECTED<=2, LENGTH<=100, REL-L<=0) [RHS<=7]` | #3101, #3128, #3130, #3131, #3133, #3136, #3178, #3180, #3211, #3244, #3262, #3263, #3264, #3271, #3295, #3296, #3306, #3307, #3338, #3359, #3360 | condizione ridondante × 21 |
| RHS=LOCATION, soglia 7 | #3102 `LOCATION <- (LANES<=1.2, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #3143, #3145, #3156, #3158, #3184, #3186, #3187, #3188, #3205, #3208, #3209, #3219, #3226, #3258, #3266, #3303, #3325, #3341, #3342, #3370, #3404 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3375 `LOCATION <- (LENGTH<=30, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #3103, #3109, #3117, #3135, #3148, #3149, #3150, #3167, #3174, #3179, #3189, #3213, #3243, #3273, #3275, #3277, #3278, #3286, #3308, #3309, #3312, #3314, #3315, #3356, #3358, #3371, #3373, #3380, #3384, #3386, #3415, #3430, #3438 | condizione ridondante × 33 |
| RHS=LOCATION, soglia 7 | #3104 `LOCATION <- (ID<=2, LENGTH<=20, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=7]` | #3105, #3323, #3398, #3399 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3376 `LOCATION <- (ID<=2, LANES<=1.2, LENGTH<=90, REL-L<=0, RIVER<=1) [RHS<=7]` | #3106, #3107, #3160, #3238, #3394, #3414, #3432 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3236 `LOCATION <- (LENGTH<=100, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=7]` | #3108, #3129, #3155, #3157, #3159, #3204, #3206, #3222, #3227, #3237, #3291, #3299, #3300, #3301, #3344, #3382, #3390, #3409 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3298 `LOCATION <- (LANES<=1.2, LENGTH<=30, MATERIAL<=4, PURPOSE<=6, RIVER<=12, T-OR-D<=12, TYPE<=6) [RHS<=7]` | #3110, #3176, #3326, #3364 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3268 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=40, PURPOSE<=6, TYPE<=4) [RHS<=7]` | #3112, #3125, #3195, #3216, #3245, #3246, #3247, #3321, #3322, #3405 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 7 | #3173 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=7]` | #3113, #3114, #3140, #3214, #3215, #3269, #3396, #3418, #3419 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #3279 `LOCATION <- (ERECTED<=7, LENGTH<=30, RIVER<=1) [RHS<=7]` | #3115, #3116, #3153, #3154, #3203, #3232, #3233, #3254, #3255, #3381, #3385 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 7 | #3151 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=40, RIVER<=11) [RHS<=7]` | #3119, #3120, #3124, #3287, #3331, #3333, #3367, #3368 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 7 | #3152 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=110, RIVER<=1) [RHS<=7]` | #3123, #3147, #3223 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #3231 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=30, PURPOSE<=6, RIVER<=12, T-OR-D<=12, TYPE<=6) [RHS<=7]` | #3126, #3272, #3352, #3406 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3127 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=100, REL-L<=0, SPAN<=5) [RHS<=7]` | #3248, #3249, #3251, #3252, #3253, #3411 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 7 | #3134 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, REL-L<=1) [RHS<=7]` | #3319, #3421 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #3388 `LOCATION <- (ERECTED<=11, LANES<=1.2, LENGTH<=90, RIVER<=1) [RHS<=7]` | #3142, #3256 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #3161 `LOCATION <- (CLEAR-G<=12, ERECTED<=11, LANES<=1.2, LENGTH<=70, PURPOSE<=6, T-OR-D<=12, TYPE<=6) [RHS<=7]` | #3190, #3191, #3235, #3239, #3240, #3284 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LOCATION, soglia 7 | #3230 `LOCATION <- (ERECTED<=12, LENGTH<=30, RIVER<=11, TYPE<=6) [RHS<=7]` | #3162, #3202, #3261, #3276, #3361, #3362, #3389, #3424, #3425 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3198 `LOCATION <- (LANES<=1.2, LENGTH<=40, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=7]` | #3163, #3288, #3318, #3403, #3420 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 7 | #3366 `LOCATION <- (CLEAR-G<=12, ERECTED<=3, LANES<=1.2, LENGTH<=70, PURPOSE<=6) [RHS<=7]` | #3166, #3297, #3393, #3407 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3177 `LOCATION <- (CLEAR-G<=12, ID<=2, LENGTH<=50, MATERIAL<=4, PURPOSE<=6, REL-L<=1, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=7]` | #3320, #3392 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #3377 `LOCATION <- (CLEAR-G<=12, ID<=2, LENGTH<=70, REL-L<=0, RIVER<=12, SPAN<=5, TYPE<=6) [RHS<=7]` | #3181, #3182, #3207, #3224, #3324, #3435 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 7 | #3402 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=70, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #3183 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3185 `LOCATION <- (ID<=1, LENGTH<=70, PURPOSE<=6, T-OR-D<=12, TYPE<=3) [RHS<=7]` | #3327 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3416 `LOCATION <- (LENGTH<=110, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #3194, #3310, #3349, #3372, #3401, #3417 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3400 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=110, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=7]` | #3196, #3242, #3365 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #3201 `LOCATION <- (ERECTED<=5, LENGTH<=90, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=7]` | #3259, #3311, #3355 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3212 `LOCATION <- (ID<=2, LENGTH<=30, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=7]` | #3257, #3265, #3281, #3351, #3397 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #3241 `LOCATION <- (CLEAR-G<=12, ERECTED<=11, LENGTH<=90, PURPOSE<=6, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=7]` | #3283 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3329 `LOCATION <- (CLEAR-G<=12, LENGTH<=10, REL-L<=0, TYPE<=6) [RHS<=7]` | #3250, #3282, #3395, #3408 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #3267 `LOCATION <- (LANES<=1.2, LENGTH<=20, MATERIAL<=4, PURPOSE<=6, T-OR-D<=12, TYPE<=6) [RHS<=7]` | #3339, #3343, #3383, #3431 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3289 `LOCATION <- (LANES<=1.2, LENGTH<=40, RIVER<=1, SPAN<=5) [RHS<=7]` | #3387, #3426 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #3290 `LOCATION <- (LANES<=1.2, LENGTH<=20, RIVER<=11, SPAN<=5) [RHS<=7]` | #3347, #3357, #3412, #3433 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #3292 `LOCATION <- (ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, RIVER<=11, TYPE<=5) [RHS<=7]` | #3294, #3316, #3317 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 7 | #3337 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=40, PURPOSE<=6, RIVER<=12, SPAN<=5, TYPE<=6) [RHS<=7]` | #3410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3345 `LOCATION <- (LANES<=1.2, LENGTH<=20, PURPOSE<=6, REL-L<=1, RIVER<=11) [RHS<=7]` | #3391 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3413 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, TYPE<=4) [RHS<=7]` | #3353 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3427 `LOCATION <- (CLEAR-G<=12, ERECTED<=2, ID<=1, LENGTH<=100, REL-L<=0) [RHS<=7]` | #3374, #3379 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 6 | #3566 `LOCATION <- (ERECTED<=1, LANES<=1.2, LENGTH<=90, TYPE<=4) [RHS<=6]` | #3440, #3441, #3446, #3452, #3455, #3456, #3486, #3502, #3510, #3516, #3522, #3540, #3541, #3542, #3546, #3549, #3555, #3597, #3599, #3605, #3619, #3622, #3630, #3633, #3635, #3640, #3642, #3645, #3667, #3680, #3683, #3685, #3686, #3687, #3694, #3711, #3717, #3732, #3736, #3743, #3746, #3761, #3763, #3765, #3769, #3787, #3799, #3814, #3821, #3822, #3824, #3834, #3835, #3846, #3859, #3862, #3866, #3874, #3876, #3877, #3878, #3882 | condizione ridondante × 56; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LOCATION, soglia 6 | #3751 `LOCATION <- (ERECTED<=6, LENGTH<=120, REL-L<=0, RIVER<=1) [RHS<=6]` | #3442, #3443, #3449, #3453, #3454, #3458, #3471, #3473, #3480, #3481, #3482, #3515, #3520, #3521, #3550, #3558, #3565, #3571, #3578, #3580, #3592, #3593, #3602, #3603, #3617, #3621, #3628, #3629, #3653, #3668, #3670, #3696, #3697, #3698, #3700, #3701, #3702, #3721, #3773, #3775, #3778, #3779, #3780, #3781, #3783, #3784, #3825, #3826, #3828, #3832, #3836 | condizione ridondante × 50; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3579 `LOCATION <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=80, REL-L<=0, RIVER<=11, TYPE<=6) [RHS<=6]` | #3444, #3445, #3584, #3861 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3590 `LOCATION <- (CLEAR-G<=12, ERECTED<=1, LENGTH<=100, REL-L<=1) [RHS<=6]` | #3448, #3459, #3463, #3465, #3474, #3490, #3491, #3494, #3498, #3506, #3507, #3534, #3569, #3583, #3618, #3625, #3669, #3677, #3714, #3720, #3749, #3817, #3841, #3844, #3845, #3863, #3872, #3879, #3880, #3891, #3896 | condizione ridondante × 31 |
| RHS=LOCATION, soglia 6 | #3798 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #3450, #3462, #3467, #3468, #3469, #3484, #3485, #3487, #3495, #3500, #3501, #3519, #3526, #3528, #3543, #3548, #3582, #3613, #3615, #3650, #3655, #3657, #3676, #3688, #3689, #3690, #3691, #3692, #3693, #3705, #3706, #3708, #3709, #3713, #3722, #3734, #3741, #3747, #3760, #3768, #3770, #3792, #3793, #3794, #3795, #3796, #3800, #3802, #3820, #3829, #3830, #3831, #3850, #3852, #3854, #3857, #3867, #3870, #3871, #3884, #3885, #3893 | condizione ridondante × 61; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3604 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, REL-L<=0, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=6]` | #3451, #3532, #3533, #3586, #3587, #3719, #3807, #3838, #3842 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3660 `LOCATION <- (ERECTED<=5, LENGTH<=30, RIVER<=1) [RHS<=6]` | #3457, #3472, #3477, #3478, #3479, #3483, #3513, #3535, #3536, #3537, #3551, #3552, #3570, #3573, #3596, #3601, #3626, #3627, #3644, #3647, #3648, #3649, #3651, #3652, #3654, #3666, #3671, #3678, #3699, #3703, #3715, #3750, #3771, #3772, #3774, #3776, #3777, #3782, #3816, #3827, #3837 | condizione ridondante × 41 |
| RHS=LOCATION, soglia 6 | #3460 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=60, REL-L<=0, SPAN<=5) [RHS<=6]` | #3664, #3731 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 6 | #3673 `LOCATION <- (CLEAR-G<=12, ERECTED<=8, LANES<=1.2, LENGTH<=120, REL-L<=0, TYPE<=6) [RHS<=6]` | #3461, #3497, #3512, #3523, #3531, #3803, #3818, #3860 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3591 `LOCATION <- (CLEAR-G<=12, ERECTED<=2, LENGTH<=60, REL-L<=0) [RHS<=6]` | #3464, #3511, #3612, #3637, #3638, #3646, #3748, #3790, #3881 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 6 | #3643 `LOCATION <- (ERECTED<=1, LENGTH<=100, REL-L<=1, TYPE<=5) [RHS<=6]` | #3466, #3492, #3514, #3517, #3530, #3553, #3559, #3581, #3598, #3600, #3616, #3632, #3639, #3641, #3665, #3679, #3681, #3704, #3712, #3735, #3738, #3752, #3762, #3786, #3791, #3811, #3868, #3895 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3524 `LOCATION <- (ID<=2, LENGTH<=100, REL-L<=0, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=6]` | #3476, #3499, #3529, #3538, #3560, #3611, #3707, #3710, #3718, #3737, #3740, #3742, #3755, #3804, #3805, #3808, #3810, #3843, #3883, #3886, #3887, #3894 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3575 `LOCATION <- (LENGTH<=70, REL-L<=0, SPAN<=5, T-OR-D<=12, TYPE<=3) [RHS<=6]` | #3488, #3503, #3539, #3614, #3636, #3659, #3716, #3723, #3739, #3744, #3759, #3767, #3849, #3851, #3853, #3855, #3864 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3489 `LOCATION <- (CLEAR-G<=12, ERECTED<=5, ID<=1, LENGTH<=120, REL-L<=0, RIVER<=11) [RHS<=6]` | #3672, #3815, #3847 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #3724 `LOCATION <- (CLEAR-G<=12, LENGTH<=30, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=6]` | #3518, #3562, #3576, #3589, #3595, #3609, #3610, #3663, #3727, #3730, #3757, #3839, #3848 | condizione ridondante × 13 |
| RHS=LOCATION, soglia 6 | #3658 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #3545, #3561, #3620, #3631, #3725, #3726, #3729, #3756, #3758, #3797 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 6 | #3788 `LOCATION <- (CLEAR-G<=12, ID<=2, LANES<=1.2, LENGTH<=110, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=6]` | #3572 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #3577 `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=100, REL-L<=0, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=6]` | #3585, #3588, #3789, #3806, #3890, #3892 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 6 | #3662 `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=100, PURPOSE<=6, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=6]` | #3728 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #4070 `LOCATION <- (ID<=2, LENGTH<=0, MATERIAL<=4, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=5]` | #3897, #4001 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 5 | #4032 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=60, PURPOSE<=6, SPAN<=5) [RHS<=5]` | #3898 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #3988 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=5]` | #3899, #3904, #3909, #3911, #3917, #3918, #3925, #3929, #3940, #3944, #3953, #3969, #3972, #3973, #3981, #3985, #3991, #3999, #4000, #4003, #4008, #4009, #4011, #4016, #4026, #4030, #4031, #4034, #4048, #4049, #4050, #4052, #4053, #4054, #4055, #4061, #4065, #4066, #4067, #4069, #4071 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #3930 `LOCATION <- (ERECTED<=0, ID<=1, RIVER<=1, SPAN<=5) [RHS<=5]` | #3901, #3907, #3908, #3910, #3920, #3922, #3923, #3924, #3926, #3933, #3934, #3935, #3936, #3937, #3938, #3939, #3952, #3959, #3960, #3961, #3962, #3974, #3976, #3982, #3983, #3984, #3989, #3995, #4002, #4005, #4006, #4010, #4014, #4018, #4020, #4036, #4037, #4038, #4039, #4040, #4042, #4056, #4059 | condizione ridondante × 41; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #3905 `LOCATION <- (LANES<=1.2, LENGTH<=20, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=5]` | #3912, #3941, #3950, #3964, #3993, #4013 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=LOCATION, soglia 5 | #3906 `LOCATION <- (LANES<=1.2, LENGTH<=10, RIVER<=11) [RHS<=5]` | #3957 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #3954 `LOCATION <- (CLEAR-G<=12, LENGTH<=10, REL-L<=0, TYPE<=5) [RHS<=5]` | #3913, #3916, #4021, #4022, #4024, #4072, #4073 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 5 | #3914 `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=20, REL-L<=0, TYPE<=7) [RHS<=5]` | #3947, #3968, #3975, #3977, #4019 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #4045 `LOCATION <- (LENGTH<=10, REL-L<=0, RIVER<=11, TYPE<=6) [RHS<=5]` | #3915, #3943 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 5 | #3945 `LOCATION <- (CLEAR-G<=12, LENGTH<=20, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=5]` | #3919 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #4028 `LOCATION <- (LANES<=1.2, LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=5]` | #3921, #3949, #3966, #3967, #3992, #3996, #4012, #4015, #4017, #4044, #4074 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #3931 `LOCATION <- (CLEAR-G<=12, ERECTED<=5, LENGTH<=120, MATERIAL<=4, PURPOSE<=6, REL-L<=0, SPAN<=5, TYPE<=6) [RHS<=5]` | #3986 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #3965 `LOCATION <- (CLEAR-G<=12, ERECTED<=12, ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=11) [RHS<=5]` | #3932 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #4035 `LOCATION <- (CLEAR-G<=12, LENGTH<=30, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=5]` | #3946, #3978, #4023, #4057, #4058, #4062, #4063 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 5 | #4027 `LOCATION <- (ERECTED<=12, LANES<=1.2, LENGTH<=120, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=5]` | #3956 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #4051 `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=10, RIVER<=11) [RHS<=5]` | #3971 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #4075 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=4]` | #4144 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #4091 `LOCATION <- (ERECTED<=5, LENGTH<=110, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=4]` | #4076, #4077, #4078, #4080, #4085, #4095, #4103, #4106, #4114, #4115, #4116, #4117, #4118, #4136, #4137, #4138, #4139, #4140, #4143, #4151, #4155, #4164, #4173, #4174, #4176, #4179, #4193, #4197, #4211, #4213, #4214, #4218, #4220, #4229, #4237, #4242, #4243, #4245, #4249, #4252, #4269, #4270, #4272, #4273, #4275, #4284, #4286, #4291, #4292, #4294, #4295, #4296, #4297, #4298, #4305, #4309, #4318, #4320, #4322, #4324, #4330, #4332, #4336, #4340, #4341, #4350, #4352 | condizione ridondante × 60; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=LOCATION, soglia 4 | #4087 `LOCATION <- (ERECTED<=12, LENGTH<=20, RIVER<=11) [RHS<=4]` | #4079, #4084, #4086, #4093, #4097, #4098, #4099, #4109, #4110, #4113, #4122, #4123, #4124, #4125, #4126, #4129, #4141, #4142, #4146, #4152, #4154, #4159, #4160, #4161, #4162, #4163, #4167, #4171, #4172, #4177, #4183, #4185, #4194, #4199, #4201, #4202, #4204, #4206, #4208, #4212, #4216, #4223, #4224, #4225, #4230, #4232, #4233, #4235, #4236, #4239, #4240, #4241, #4244, #4246, #4247, #4248, #4263, #4264, #4266, #4271, #4282, #4283, #4288, #4289, #4290, #4293, #4299, #4306, #4307, #4308, #4310, #4316, #4317, #4319, #4321, #4323, #4325, #4326, #4327, #4328, #4329, #4333, #4334, #4335, #4337, #4338, #4339, #4346, #4353, #4354, #4355 | condizione ridondante × 90; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #4081 `LOCATION <- (ERECTED<=5, ID<=1, LENGTH<=110, PURPOSE<=6, TYPE<=5) [RHS<=4]` | #4082, #4088, #4089, #4158, #4200, #4257, #4301 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #4083 `LOCATION <- (ERECTED<=7, ID<=1, LENGTH<=70, PURPOSE<=6, TYPE<=5) [RHS<=4]` | #4250 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #4092 `LOCATION <- (ERECTED<=7, LENGTH<=70, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=4]` | #4094, #4105, #4130, #4145, #4147, #4153, #4166, #4175, #4178, #4184, #4195, #4203, #4205, #4207, #4209, #4215, #4227, #4253, #4262, #4348 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 4 | #4132 `LOCATION <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=70, PURPOSE<=6, RIVER<=11) [RHS<=4]` | #4096, #4168, #4182, #4190, #4279 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 4 | #4102 `LOCATION <- (CLEAR-G<=12, ERECTED<=7, LENGTH<=70, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=4]` | #4104, #4121, #4165, #4186, #4198, #4210, #4219, #4221, #4315, #4331 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 4 | #4344 `LOCATION <- (CLEAR-G<=12, ERECTED<=1, LENGTH<=110, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #4107, #4119, #4120, #4131, #4156, #4157, #4187, #4189, #4192, #4251, #4261, #4265, #4274, #4277, #4303, #4311, #4314, #4342, #4345 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #4148 `LOCATION <- (ERECTED<=6, ID<=1, LENGTH<=120, PURPOSE<=6, RIVER<=1) [RHS<=4]` | #4111, #4112, #4134, #4135, #4191, #4231, #4238, #4268, #4285, #4343 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 4 | #4133 `LOCATION <- (CLEAR-G<=12, ERECTED<=5, ID<=1, LENGTH<=120, PURPOSE<=6, RIVER<=11) [RHS<=4]` | #4188 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #4169 `LOCATION <- (CLEAR-G<=12, LENGTH<=0, REL-L<=0, TYPE<=6) [RHS<=4]` | #4267 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #4170 `LOCATION <- (LANES<=1.2, LENGTH<=0, REL-L<=0, RIVER<=11) [RHS<=4]` | #4226, #4258, #4300, #4304 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #4180 `LOCATION <- (CLEAR-G<=12, ERECTED<=8, LANES<=1.2, LENGTH<=100, PURPOSE<=6, REL-L<=1, TYPE<=6) [RHS<=4]` | #4181, #4217, #4287 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #4222 `LOCATION <- (LENGTH<=0, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=4]` | #4228, #4254, #4347, #4349, #4351 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 4 | #4280 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=70, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=4]` | #4312 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #4281 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=4]` | #4313 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 3 | #4432 `LOCATION <- (CLEAR-G<=12, ERECTED<=0, LENGTH<=70) [RHS<=3]` | #4356, #4361, #4381, #4398, #4407, #4413, #4423, #4426, #4431, #4438, #4439, #4440, #4444, #4450, #4451, #4452, #4460, #4489, #4490, #4500, #4505, #4506, #4520, #4524 | condizione ridondante × 24 |
| RHS=LOCATION, soglia 3 | #4371 `LOCATION <- (ERECTED<=0, LENGTH<=100, RIVER<=1) [RHS<=3]` | #4357, #4373, #4377, #4378, #4389, #4418, #4419, #4435, #4455, #4456, #4468, #4494, #4496, #4529 | condizione ridondante × 14 |
| RHS=LOCATION, soglia 3 | #4461 `LOCATION <- (LENGTH<=0, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=3]` | #4360, #4368, #4385, #4401, #4404, #4416, #4427, #4462, #4471, #4484, #4518, #4522, #4523, #4531 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LOCATION, soglia 3 | #4375 `LOCATION <- (LANES<=1.2, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=3]` | #4364, #4387, #4405, #4409, #4414, #4436, #4445, #4453, #4463, #4464, #4466, #4480, #4481, #4488, #4497, #4503, #4504, #4510, #4511, #4512, #4515 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LOCATION, soglia 3 | #4370 `LOCATION <- (ERECTED<=11, LENGTH<=0, RIVER<=11) [RHS<=3]` | #4365, #4367, #4379, #4390, #4392, #4403, #4411, #4421, #4424, #4467, #4472, #4476, #4479, #4502, #4517, #4532, #4534 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #4366 `LOCATION <- (CLEAR-G<=12, ERECTED<=0, LENGTH<=100, RIVER<=11) [RHS<=3]` | #4393, #4394, #4395, #4396, #4397, #4430, #4441, #4483, #4485, #4486, #4487, #4499, #4501, #4521, #4528 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #4406 `LOCATION <- (CLEAR-G<=12, LENGTH<=0, REL-L<=0, SPAN<=5, TYPE<=6) [RHS<=3]` | #4410, #4507 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 3 | #4412 `LOCATION <- (CLEAR-G<=12, LENGTH<=0, REL-L<=0, TYPE<=5) [RHS<=3]` | #4429, #4470, #4492, #4493, #4533 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 3 | #4482 `LOCATION <- (CLEAR-G<=12, ERECTED<=5, ID<=1, LENGTH<=120, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=3]` | #4498 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 3 | #4491 `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=0, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #4526 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #4561 `LOCATION <- (ERECTED<=0, LENGTH<=100, TYPE<=5) [RHS<=2]` | #4536, #4539, #4543, #4553, #4555, #4556, #4559, #4567, #4577, #4578, #4579, #4580, #4581, #4584, #4587, #4588, #4592, #4601, #4602, #4616, #4621, #4625, #4628, #4629, #4638, #4639, #4648, #4650, #4651, #4658, #4668, #4669, #4675, #4678, #4689, #4692, #4694, #4695, #4701, #4704, #4705, #4706, #4708, #4710, #4712, #4720 | condizione ridondante × 46 |
| RHS=LOCATION, soglia 2 | #4570 `LOCATION <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=110, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=2]` | #4541, #4542, #4591, #4612, #4623, #4671, #4686 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 2 | #4711 `LOCATION <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=60, PURPOSE<=6, REL-L<=1) [RHS<=2]` | #4551, #4575, #4613, #4615, #4619, #4631, #4634, #4644, #4656, #4664, #4670, #4680, #4685, #4713, #4721 | condizione ridondante × 15 |
| RHS=LOCATION, soglia 2 | #4562 `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=0, REL-L<=0, TYPE<=7) [RHS<=2]` | #4574, #4608, #4635, #4653, #4655, #4687, #4718 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 2 | #4590 `LOCATION <- (CLEAR-G<=12, ERECTED<=5, ID<=1, LENGTH<=120, PURPOSE<=6, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=2]` | #4622, #4703 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 2 | #4642 `LOCATION <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4632, #4643, #4657, #4673, #4700, #4709, #4717 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 1 | #4722 `LOCATION <- (CLEAR-G<=12, ERECTED<=0, LENGTH<=100, TYPE<=5) [RHS<=1]` | #4729, #4740, #4751, #4755, #4757, #4771, #4772, #4773, #4798 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 1 | #4723 `LOCATION <- (CLEAR-G<=12, ERECTED<=0, LENGTH<=70, TYPE<=6) [RHS<=1]` | #4752, #4766, #4787, #4791, #4792, #4794 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 1 | #4727 `LOCATION <- (CLEAR-G<=12, ERECTED<=0, LENGTH<=120, REL-L<=0) [RHS<=1]` | #4724, #4728, #4730, #4731, #4737, #4738, #4739, #4741, #4743, #4756, #4764, #4765, #4779, #4785, #4786, #4788, #4793, #4797 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 0 | #4823 `LOCATION <- (CLEAR-G<=12, ERECTED<=0, ID<=1, LENGTH<=70) [RHS<=0]` | #4801 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 0 | #4807 `LOCATION <- (CLEAR-G<=12, ERECTED<=0, ID<=1, LENGTH<=120, REL-L<=12) [RHS<=0]` | #4802, #4803, #4808, #4809, #4817, #4821, #4822, #4828 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 0 | #4829 `LOCATION <- (CLEAR-G<=12, ERECTED<=0, ID<=1, LENGTH<=120, TYPE<=5) [RHS<=0]` | #4804, #4811, #4818 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 8 | #4839 `PURPOSE <- (T-OR-D<=12) [RHS<=8]` | #4838, #4840, #4843, #4844, #4845, #4847, #4848 | sbilanciata × 7 |
| RHS=PURPOSE, soglia 7 | #5014 `PURPOSE <- (ERECTED<=6, LOCATION<=12, SPAN<=3) [RHS<=7]` | #4850, #4859, #4909, #4916, #4931, #4945, #4961, #5010, #5024 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4991 `PURPOSE <- (ERECTED<=2, REL-L<=0, RIVER<=11) [RHS<=7]` | #4851, #4988 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4852 `PURPOSE <- (LENGTH<=20, LOCATION<=12, MATERIAL<=4, TYPE<=5) [RHS<=7]` | #4900, #4973, #4992 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #4853 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #4888, #4892, #5009 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #4854 `PURPOSE <- (LENGTH<=40, SPAN<=5, TYPE<=4) [RHS<=7]` | #4855 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #5002 `PURPOSE <- (ERECTED<=12, LENGTH<=120, SPAN<=3, TYPE<=5) [RHS<=7]` | #4856, #4912 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #4895 `PURPOSE <- (ERECTED<=3, RIVER<=11, SPAN<=12, TYPE<=7) [RHS<=7]` | #4858, #4922, #4962 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4960 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, LOCATION<=9) [RHS<=7]` | #4861, #4878, #4914, #4985 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #4864 `PURPOSE <- (ERECTED<=6, LENGTH<=40, SPAN<=5) [RHS<=7]` | #4862, #4890, #4990 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #4863 `PURPOSE <- (ERECTED<=3, LENGTH<=120, SPAN<=5) [RHS<=7]` | #4885, #4889, #4907, #4989 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4865 `PURPOSE <- (ERECTED<=6, LENGTH<=120, SPAN<=3) [RHS<=7]` | #4891, #4986 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4867 `PURPOSE <- (LENGTH<=90, LOCATION<=1, TYPE<=4) [RHS<=7]` | #4868, #4870, #4871, #4883, #4884, #4896, #4899, #4904, #4949, #5016 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #5030 `PURPOSE <- (ERECTED<=2, LENGTH<=80) [RHS<=7]` | #4869, #4946 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4872 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #4875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4873 `PURPOSE <- (ERECTED<=3, LOCATION<=7, MATERIAL<=4) [RHS<=7]` | #5006 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4874 `PURPOSE <- (ERECTED<=4, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #4879, #4924 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4877 `PURPOSE <- (ERECTED<=3, ID<=1, RIVER<=11, T-OR-D<=12) [RHS<=7]` | #4936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5000 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=9, REL-L<=0) [RHS<=7]` | #4880, #4927, #5001, #5027 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4881 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #4918, #4929 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4886 `PURPOSE <- (ERECTED<=12, LENGTH<=40, TYPE<=5) [RHS<=7]` | #4980, #5021 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4887 `PURPOSE <- (ERECTED<=12, LENGTH<=120, TYPE<=3) [RHS<=7]` | #4943, #4955 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4893 `PURPOSE <- (ERECTED<=6, RIVER<=11, SPAN<=5, TYPE<=7) [RHS<=7]` | #4964 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4901 `PURPOSE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #5019 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4976 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #4902, #4952 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4978 `PURPOSE <- (ERECTED<=3, LOCATION<=9, TYPE<=7) [RHS<=7]` | #4903, #4953, #4967 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #4905 `PURPOSE <- (ERECTED<=1, ID<=1, MATERIAL<=4) [RHS<=7]` | #4906 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4957 `PURPOSE <- (ERECTED<=2, MATERIAL<=4, RIVER<=11) [RHS<=7]` | #4911, #4999 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4915 `PURPOSE <- (ERECTED<=2, RIVER<=11, TYPE<=7) [RHS<=7]` | #4925 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4920 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #4942 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4921 `PURPOSE <- (ERECTED<=4, RIVER<=11, T-OR-D<=12, TYPE<=5) [RHS<=7]` | #5003 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4926 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, ID<=1, LOCATION<=9) [RHS<=7]` | #4939, #4941, #4971 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4979 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #4934 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4935 `PURPOSE <- (ERECTED<=4, ID<=1, RIVER<=11, SPAN<=5) [RHS<=7]` | #4937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4938 `PURPOSE <- (ERECTED<=12, ID<=1, LENGTH<=120, TYPE<=3) [RHS<=7]` | #4940 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4944 `PURPOSE <- (ERECTED<=12, LENGTH<=120, LOCATION<=9, TYPE<=5) [RHS<=7]` | #5022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4958 `PURPOSE <- (CLEAR-G<=12, ERECTED<=2, LOCATION<=12) [RHS<=7]` | #4975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4998 `PURPOSE <- (ERECTED<=4, MATERIAL<=2, RIVER<=11, T-OR-D<=12) [RHS<=7]` | #4963 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4968 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #4969 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4970 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=12, MATERIAL<=4) [RHS<=7]` | #4993, #4994, #4995 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #5008 `PURPOSE <- (LENGTH<=40, REL-L<=1, TYPE<=4) [RHS<=7]` | #4972, #4997 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4981 `PURPOSE <- (ERECTED<=3, LENGTH<=120, REL-L<=0) [RHS<=7]` | #5004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4983 `PURPOSE <- (ID<=1, LENGTH<=40, MATERIAL<=2) [RHS<=7]` | #4987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #5033 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #5037, #5048, #5071 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #5063 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=2, T-OR-D<=12, TYPE<=6) [RHS<=6]` | #5034, #5040, #5046, #5047, #5058, #5070 | condizione ridondante × 6 |
| RHS=PURPOSE, soglia 6 | #5045 `PURPOSE <- (ERECTED<=4, LOCATION<=4, MATERIAL<=2, REL-L<=0, T-OR-D<=12, TYPE<=6) [RHS<=6]` | #5035 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #5052 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, T-OR-D<=12, TYPE<=6) [RHS<=6]` | #5039, #5066 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 6 | #5051 `PURPOSE <- (ERECTED<=2, LOCATION<=2, REL-L<=0, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #5055 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #5073 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #5074, #5088, #5090, #5091, #5093, #5095, #5099, #5100 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #5085 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, TYPE<=5) [RHS<=4]` | #5075, #5079, #5081, #5082, #5086, #5096, #5098 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #5077 `PURPOSE <- (ERECTED<=4, LOCATION<=4, MATERIAL<=4, REL-L<=0, T-OR-D<=12, TYPE<=5) [RHS<=4]` | #5089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #5078 `PURPOSE <- (ERECTED<=1, LOCATION<=4, REL-L<=0, RIVER<=9, T-OR-D<=12) [RHS<=4]` | #5103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #5080 `PURPOSE <- (ERECTED<=1, LOCATION<=2, REL-L<=0, T-OR-D<=12) [RHS<=4]` | #5102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5131 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=12, TYPE<=5) [RHS<=0]` | #5104, #5110, #5133, #5162, #5191, #5460, #5468, #5506, #5689, #5739, #5843 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5163 `PURPOSE <- (CLEAR-G<=12, ERECTED<=2, LANES<=1.2, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #5105, #5211, #5242, #5461, #5566, #5604 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5610 `PURPOSE <- (ERECTED<=12, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=5, T-OR-D<=12) [RHS<=0]` | #5106, #5253, #5318, #5325, #5372, #5405, #5446, #5449, #5451, #5481, #5483, #5503, #5505, #5586, #5587, #5655, #5661, #5805, #5809, #5810 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5132 `PURPOSE <- (ERECTED<=12, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #5114, #5142, #5176, #5185, #5193, #5198, #5215, #5216, #5217, #5218, #5220, #5221, #5249, #5270, #5271, #5272, #5277, #5290, #5304, #5309, #5312, #5314, #5333, #5338, #5349, #5350, #5354, #5355, #5356, #5368, #5380, #5381, #5382, #5383, #5388, #5398, #5420, #5421, #5423, #5424, #5425, #5427, #5430, #5466, #5484, #5488, #5489, #5490, #5549, #5563, #5564, #5568, #5597, #5599, #5625, #5631, #5639, #5650, #5651, #5663, #5681, #5682, #5684, #5695, #5703, #5709, #5713, #5720, #5723, #5724, #5726, #5727, #5730, #5748, #5757, #5789, #5790, #5815, #5836 | condizione ridondante × 60; a parità di distanza, si tiene la prima nell'ordine del file × 19 |
| RHS=PURPOSE, soglia 0 | #5140 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=5, REL-L<=0, SPAN<=3) [RHS<=0]` | #5115, #5116, #5118, #5119, #5120, #5122, #5123, #5141, #5155, #5156, #5180, #5200, #5210, #5212, #5241, #5258, #5259, #5267, #5268, #5292, #5293, #5295, #5296, #5299, #5300, #5345, #5346, #5347, #5384, #5385, #5386, #5453, #5454, #5494, #5495, #5496, #5497, #5499, #5584, #5600, #5601, #5611, #5613, #5615, #5722, #5734, #5735, #5770, #5821 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 0 | #5186 `PURPOSE <- (CLEAR-G<=12, ERECTED<=1, LANES<=1.2, LOCATION<=4, REL-L<=0) [RHS<=0]` | #5121, #5294, #5556, #5619, #5736 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5125 `PURPOSE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=20, LOCATION<=4, RIVER<=11) [RHS<=0]` | #5262, #5485, #5532, #5732 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #5139 `PURPOSE <- (ERECTED<=1, ID<=1, LOCATION<=5, REL-L<=0, SPAN<=12) [RHS<=0]` | #5257, #5301, #5342, #5559, #5620, #5690 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #5143 `PURPOSE <- (ERECTED<=0, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #5147, #5149, #5152, #5161, #5165, #5170, #5172, #5223, #5225, #5239, #5447, #5448, #5450, #5475, #5476, #5482, #5507, #5514, #5529, #5578, #5605, #5645, #5646, #5654, #5691, #5693, #5694, #5697, #5761, #5811, #5816, #5817, #5819 | condizione ridondante × 33 |
| RHS=PURPOSE, soglia 0 | #5145 `PURPOSE <- (ERECTED<=0, LOCATION<=12, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #5298, #5702 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #5153 `PURPOSE <- (ERECTED<=0, MATERIAL<=4, RIVER<=12, TYPE<=4) [RHS<=0]` | #5818 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #5154 `PURPOSE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=12) [RHS<=0]` | #5375 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #5387 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=9, T-OR-D<=12) [RHS<=0]` | #5164, #5240, #5463, #5467, #5528, #5534, #5546, #5547, #5606, #5616, #5640, #5666, #5667, #5683, #5795, #5820, #5822 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5351 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, REL-L<=1, TYPE<=7) [RHS<=0]` | #5167, #5302, #5352, #5396 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5209 `PURPOSE <- (CLEAR-G<=12, ERECTED<=11, LANES<=1.2, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=5) [RHS<=0]` | #5181, #5183, #5214 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5814 `PURPOSE <- (ID<=1, LENGTH<=90, LOCATION<=0) [RHS<=0]` | #5184, #5291, #5364, #5459, #5577, #5801, #5823 | condizione ridondante × 7 |
| RHS=PURPOSE, soglia 0 | #5796 `PURPOSE <- (ERECTED<=1, LOCATION<=5, REL-L<=0, SPAN<=12, TYPE<=5) [RHS<=0]` | #5192, #5512, #5513, #5798, #5841, #5842 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #5535 `PURPOSE <- (ERECTED<=1, LOCATION<=4, REL-L<=0, TYPE<=4) [RHS<=0]` | #5201, #5340, #5464, #5465, #5536, #5554, #5570, #5571, #5704, #5721, #5760 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5621 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, SPAN<=12, TYPE<=5) [RHS<=0]` | #5224, #5226, #5227, #5251, #5254, #5319, #5374, #5408, #5410, #5413, #5414 | condizione ridondante × 11 |
| RHS=PURPOSE, soglia 0 | #5256 `PURPOSE <- (CLEAR-G<=12, LANES<=0.9, LOCATION<=0, REL-L<=12) [RHS<=0]` | #5562 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5278 `PURPOSE <- (LANES<=0.9, LENGTH<=20, REL-L<=0, T-OR-D<=12, TYPE<=7) [RHS<=0]` | #5283, #5303, #5359, #5508, #5767 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #5326 `PURPOSE <- (LANES<=1.2, LENGTH<=20, LOCATION<=4, MATERIAL<=2) [RHS<=0]` | #5791, #5837 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5328 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #5834 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5469 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=4, REL-L<=12, SPAN<=5) [RHS<=0]` | #5509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5550 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #5510 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #5569 `PURPOSE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=70, LOCATION<=4, REL-L<=1) [RHS<=0]` | #5518, #5766 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #5835 `PURPOSE <- (LANES<=0.9, LENGTH<=120, LOCATION<=3, TYPE<=4) [RHS<=0]` | #5582, #5674, #5754 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #5670 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, SPAN<=5, TYPE<=7) [RHS<=0]` | #5753, #5831 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LENGTH, soglia 0 | #6006 `LENGTH <- (ERECTED<=12, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=12) [RHS<=0]` | #6039, #6073 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #6171 `LANES <- (ERECTED<=11, LENGTH<=20, SPAN<=5) [RHS<=1]` | #6204, #6223, #6224, #6225, #6245, #6250, #6257, #6258, #6263, #6324, #6335, #6336, #6339, #6398, #6399, #6409, #6437, #6449, #6450, #6485, #6496, #6510 | condizione ridondante × 22 |
| RHS=LANES, soglia 1 | #6277 `LANES <- (ERECTED<=12, ID<=1, LENGTH<=40, LOCATION<=10) [RHS<=1]` | #6172, #6180, #6181, #6191, #6202, #6207, #6212, #6214, #6216, #6246, #6248, #6253, #6278, #6325, #6372, #6374, #6386, #6465, #6471, #6474, #6479, #6514 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 1 | #6232 `LANES <- (ERECTED<=11, LENGTH<=20, LOCATION<=7) [RHS<=1]` | #6173, #6176, #6178, #6196, #6198, #6219, #6233, #6236, #6256, #6264, #6281, #6284, #6292, #6296, #6297, #6299, #6308, #6312, #6313, #6321, #6332, #6334, #6342, #6356, #6377, #6378, #6379, #6380, #6381, #6383, #6387, #6388, #6397, #6425, #6432, #6433, #6434, #6459, #6461, #6505, #6512 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LANES, soglia 1 | #6230 `LANES <- (ERECTED<=12, LENGTH<=110, LOCATION<=1) [RHS<=1]` | #6174, #6188, #6195, #6217, #6227, #6228, #6234, #6238, #6240, #6241, #6242, #6280, #6291, #6293, #6320, #6384, #6390, #6392, #6410, #6422, #6445, #6446, #6453, #6460, #6464 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LANES, soglia 1 | #6362 `LANES <- (ID<=1, LENGTH<=0, REL-L<=0) [RHS<=1]` | #6182, #6194, #6201, #6209, #6213, #6255, #6261, #6273, #6288, #6290, #6300, #6303, #6305, #6306, #6310, #6323, #6330, #6331, #6337, #6338, #6344, #6347, #6352, #6354, #6363, #6365, #6368, #6376, #6400, #6404, #6405, #6426, #6473, #6506, #6507, #6524 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 1 | #6275 `LANES <- (ERECTED<=11, ID<=3, LENGTH<=40, LOCATION<=6) [RHS<=1]` | #6183, #6184, #6186, #6316, #6317, #6348, #6353, #6428, #6435, #6443, #6444, #6455, #6457, #6466, #6472, #6487, #6488, #6492, #6493, #6509, #6526 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 1 | #6231 `LANES <- (ERECTED<=9, LENGTH<=40, LOCATION<=6) [RHS<=1]` | #6185, #6218, #6229, #6439, #6467, #6486, #6494 | condizione ridondante × 7 |
| RHS=LANES, soglia 1 | #6511 `LANES <- (ERECTED<=11, LENGTH<=80, LOCATION<=6, SPAN<=3) [RHS<=1]` | #6192, #6193, #6205, #6206, #6249, #6251, #6252, #6254, #6260, #6270, #6311, #6333, #6361, #6391, #6393, #6403, #6469, #6475, #6480, #6482, #6489, #6491, #6501, #6513, #6515, #6528 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 1 | #6210 `LANES <- (ID<=1, LENGTH<=40, LOCATION<=4, MATERIAL<=4) [RHS<=1]` | #6259, #6262, #6271, #6289, #6301, #6302, #6304, #6307, #6309, #6340, #6343, #6349, #6355, #6364, #6406, #6427, #6520 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 1 | #6220 `LANES <- (CLEAR-G<=12, ERECTED<=4, LENGTH<=70, LOCATION<=10) [RHS<=1]` | #6221, #6298 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #6525 `LANES <- (ID<=1, LENGTH<=0, LOCATION<=7) [RHS<=1]` | #6358, #6366, #6401, #6442, #6500, #6508 | condizione ridondante × 6 |
| RHS=LANES, soglia 1 | #6395 `LANES <- (ID<=1, LENGTH<=0, MATERIAL<=4, SPAN<=5) [RHS<=1]` | #6359, #6367, #6402, #6415, #6452, #6495, #6504, #6516, #6517 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6477 `LANES <- (CLEAR-G<=12, ERECTED<=9, ID<=1, LOCATION<=1, REL-L<=0, TYPE<=4) [RHS<=1]` | #6375, #6429 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #6873 `LANES <- (ERECTED<=9, LENGTH<=40, LOCATION<=6, PURPOSE<=7) [RHS<=0]` | #6530, #6560, #6596, #6757, #6890, #6892, #6970, #6972, #7067, #7104, #7106, #7107, #7166, #7220, #7442, #7469, #7474, #7558, #7563, #7703 | condizione ridondante × 20 |
| RHS=LANES, soglia 0 | #7130 `LANES <- (LENGTH<=40, LOCATION<=0, PURPOSE<=6) [RHS<=0]` | #6534, #6610, #6699, #6701, #6777, #7003, #7072, #7084, #7085, #7086, #7090, #7091, #7118, #7131, #7160, #7191, #7241, #7264, #7265, #7296, #7437, #7488, #7583 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #6952 `LANES <- (CLEAR-G<=12, ERECTED<=1, LOCATION<=4, SPAN<=12, TYPE<=5) [RHS<=0]` | #6535, #6664, #6835, #7002, #7387, #7483, #7517, #7539, #7716 | condizione ridondante × 9 |
| RHS=LANES, soglia 0 | #6537 `LANES <- (CLEAR-G<=12, ERECTED<=9, ID<=1, LOCATION<=1, PURPOSE<=7, REL-L<=0, TYPE<=4) [RHS<=0]` | #6667, #6840 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #6874 `LANES <- (ERECTED<=11, LENGTH<=30, LOCATION<=12, PURPOSE<=6) [RHS<=0]` | #6538, #6540, #6569, #6570, #6574, #6578, #6655, #6656, #6709, #6717, #6719, #6739, #6740, #6743, #6747, #6751, #6767, #6769, #6801, #6825, #6848, #6849, #6851, #6860, #6862, #6879, #6883, #6905, #7017, #7037, #7057, #7069, #7070, #7092, #7094, #7095, #7097, #7098, #7103, #7141, #7172, #7174, #7235, #7237, #7281, #7310, #7326, #7344, #7360, #7363, #7365, #7366, #7373, #7413, #7414, #7415, #7438, #7440, #7451, #7453, #7470, #7472, #7555, #7559, #7560, #7561, #7562, #7573, #7610, #7662, #7706, #7713 | condizione ridondante × 70; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #6951 `LANES <- (CLEAR-G<=12, ERECTED<=1, LOCATION<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #6547, #6750, #6828, #6997, #7150, #7213, #7234, #7263, #7388, #7409, #7484, #7536, #7699, #7702, #7731 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #7449 `LANES <- (ERECTED<=12, LENGTH<=10, TYPE<=5) [RHS<=0]` | #6549, #6553, #6554, #6555, #6556, #6559, #6562, #6567, #6572, #6573, #6575, #6576, #6577, #6579, #6580, #6581, #6583, #6585, #6592, #6601, #6612, #6620, #6624, #6625, #6641, #6642, #6643, #6644, #6645, #6647, #6648, #6650, #6654, #6661, #6662, #6669, #6670, #6672, #6673, #6674, #6682, #6691, #6712, #6716, #6720, #6723, #6731, #6741, #6744, #6748, #6760, #6761, #6763, #6770, #6771, #6784, #6814, #6815, #6821, #6822, #6837, #6838, #6839, #6842, #6846, #6852, #6853, #6854, #6856, #6863, #6871, #6875, #6876, #6884, #6902, #6904, #6932, #6933, #6934, #6936, #6941, #6942, #6944, #6947, #6955, #6956, #6958, #6961, #6964, #6969, #6981, #6982, #6983, #6984, #6989, #7000, #7001, #7006, #7008, #7010, #7018, #7038, #7041, #7042, #7065, #7068, #7071, #7076, #7081, #7087, #7101, #7102, #7120, #7132, #7134, #7140, #7147, #7153, #7155, #7156, #7165, #7184, #7190, #7198, #7199, #7200, #7224, #7226, #7227, #7238, #7239, #7243, #7244, #7245, #7255, #7266, #7272, #7274, #7275, #7278, #7289, #7290, #7292, #7294, #7295, #7300, #7302, #7308, #7311, #7321, #7323, #7324, #7345, #7356, #7357, #7358, #7359, #7362, #7376, #7377, #7394, #7397, #7399, #7400, #7401, #7403, #7410, #7411, #7412, #7441, #7446, #7454, #7460, #7461, #7471, #7473, #7476, #7477, #7478, #7479, #7480, #7481, #7487, #7500, #7501, #7507, #7519, #7520, #7521, #7523, #7524, #7525, #7545, #7546, #7547, #7554, #7566, #7567, #7575, #7587, #7589, #7596, #7598, #7599, #7600, #7611, #7613, #7616, #7617, #7618, #7639, #7643, #7663, #7664, #7704, #7719, #7720, #7722, #7723, #7724, #7725, #7727 | condizione ridondante × 222 |
| RHS=LANES, soglia 0 | #6729 `LANES <- (ID<=1, LENGTH<=0, LOCATION<=12, MATERIAL<=2) [RHS<=0]` | #6561, #6600, #6616, #6628, #6629, #6630, #6631, #6632, #6637, #6710, #6752, #6774, #6923, #6976, #6979, #6980, #7029, #7164, #7193, #7208, #7284, #7286, #7329, #7379, #7430, #7489, #7490, #7491, #7492, #7493, #7527, #7528, #7625, #7661 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LANES, soglia 0 | #7317 `LANES <- (CLEAR-G<=12, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #6582, #6613, #6614, #6639, #6640, #6903, #7114, #7232, #7262, #7408, #7418, #7462, #7577 | condizione ridondante × 13 |
| RHS=LANES, soglia 0 | #6597 `LANES <- (CLEAR-G<=12, ERECTED<=7, LENGTH<=70, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=0]` | #6598, #6975, #7064, #7299, #7314, #7315 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #7494 `LANES <- (ID<=1, LENGTH<=40, LOCATION<=4, PURPOSE<=6) [RHS<=0]` | #6599, #6609, #7024, #7108, #7169, #7209, #7248, #7297, #7298, #7333, #7334, #7337, #7604, #7605, #7627, #7635 | condizione ridondante × 16 |
| RHS=LANES, soglia 0 | #6730 `LANES <- (ID<=1, LENGTH<=40, LOCATION<=4, MATERIAL<=2) [RHS<=0]` | #6638, #6711, #6772, #6775, #6937, #7327, #7355, #7621, #7660 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #6737 `LANES <- (ID<=1, LENGTH<=0, TYPE<=5) [RHS<=0]` | #6696, #6713, #6773, #6776, #6938, #6939, #6988, #7031, #7083, #7110, #7116, #7163, #7171, #7247, #7343, #7475, #7636, #7714 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #6700 `LANES <- (LENGTH<=20, LOCATION<=2, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #6803, #7089, #7119 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #6714 `LANES <- (CLEAR-G<=12, ERECTED<=1, ID<=1, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #6992, #7161, #7162, #7406 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #6755 `LANES <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=30, LOCATION<=12) [RHS<=0]` | #6756, #6978, #7117 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #6831 `LANES <- (LENGTH<=40, LOCATION<=4, PURPOSE<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #6832, #6833, #6968, #7028, #7287, #7455 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #6893 `LANES <- (LENGTH<=0, PURPOSE<=6, SPAN<=3, TYPE<=6) [RHS<=0]` | #6953 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #7205 `LANES <- (CLEAR-G<=12, ERECTED<=1, LOCATION<=12, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=0]` | #6926, #6931, #7383, #7444, #7445, #7531, #7532, #7534, #7656, #7658, #7665 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #7307 `LANES <- (ID<=1, LENGTH<=0, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #6940, #6998, #7033, #7109, #7111, #7151, #7170, #7210, #7285, #7328, #7463, #7626, #7688 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #7338 `LANES <- (CLEAR-G<=12, ERECTED<=1, ID<=1, LOCATION<=12, MATERIAL<=4, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #7246, #7443 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #7336 `LANES <- (ID<=1, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #7580, #7637 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #7607 `LANES <- (LENGTH<=0, LOCATION<=11, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #7608, #7653 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8431 `CLEAR-G <- (ERECTED<=11, LENGTH<=0) [RHS<=0]` | #7733, #7806, #7819, #7834, #8007, #8029, #8136, #8245, #8270, #8337, #8382 | condizione ridondante × 11 |
| RHS=CLEAR-G, soglia 0 | #7734 `CLEAR-G <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #7737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8063 `CLEAR-G <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #7735, #7738, #7739, #7757, #7771, #7821, #7822, #7847, #7863, #7878, #7905, #7908, #7912, #7991, #7992, #7994, #8030, #8045, #8047, #8111, #8112, #8114, #8174, #8175, #8251, #8272, #8274, #8310, #8351, #8359, #8361, #8396, #8398 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #8113 `CLEAR-G <- (LENGTH<=70, LOCATION<=1, MATERIAL<=4) [RHS<=0]` | #7740, #7766, #7891, #7917, #7920, #7972, #7993, #8027, #8069, #8083, #8091, #8130, #8266, #8326, #8331, #8332 | condizione ridondante × 16 |
| RHS=CLEAR-G, soglia 0 | #7763 `CLEAR-G <- (ERECTED<=7, LENGTH<=50, RIVER<=1) [RHS<=0]` | #7742, #7765, #7782, #7784, #7951, #8006, #8042, #8093, #8197, #8277, #8278, #8279, #8422 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7751 `CLEAR-G <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=0]` | #8077, #8090 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #8271 `CLEAR-G <- (LENGTH<=40, LOCATION<=12, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #7758, #7770, #7896 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #7879 `CLEAR-G <- (LENGTH<=40, LOCATION<=12, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #7759 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #7761 `CLEAR-G <- (ERECTED<=12, LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #7768, #7924 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7769 `CLEAR-G <- (LENGTH<=70, LOCATION<=12, MATERIAL<=2, REL-L<=0, TYPE<=4) [RHS<=0]` | #7907 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8273 `CLEAR-G <- (LENGTH<=50, LOCATION<=12, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #7772, #8076, #8182, #8350 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #7846 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | #7778, #7798, #7964, #7970, #8025, #8026 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #8349 `CLEAR-G <- (LENGTH<=50, LOCATION<=12, MATERIAL<=2, REL-L<=1, RIVER<=12) [RHS<=0]` | #7780, #7801, #7864 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #7996 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #7786 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #7921 `CLEAR-G <- (ID<=2, LENGTH<=20, MATERIAL<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #7787, #8033, #8406 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8084 `CLEAR-G <- (LENGTH<=70, LOCATION<=12, REL-L<=0, TYPE<=4) [RHS<=0]` | #7790, #7791, #8089, #8399 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8362 `CLEAR-G <- (ID<=1, LENGTH<=70, REL-L<=0, TYPE<=3) [RHS<=0]` | #7794, #7858, #7859, #7860, #7948, #7987, #8229 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #8250 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #7796, #7797, #7799, #7820, #7824, #7848, #7849, #7904, #7906, #7961, #7965, #7971, #7973, #7974, #8046, #8048, #8049, #8055, #8162, #8166, #8177, #8207, #8208, #8211, #8212, #8239, #8290, #8291, #8303, #8380, #8387 | condizione ridondante × 31 |
| RHS=CLEAR-G, soglia 0 | #8336 `CLEAR-G <- (ERECTED<=11, LENGTH<=40, REL-L<=0) [RHS<=0]` | #7833 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8014 `CLEAR-G <- (ERECTED<=7, LENGTH<=80, LOCATION<=1) [RHS<=0]` | #7867, #7872, #7899, #7911, #7956, #7998, #8050, #8119, #8134, #8358, #8363, #8374 | condizione ridondante × 12 |
| RHS=CLEAR-G, soglia 0 | #8008 `CLEAR-G <- (LENGTH<=30, LOCATION<=12, MATERIAL<=2, T-OR-D<=12) [RHS<=0]` | #8075, #8186, #8187, #8265 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8226 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=0]` | #8056, #8057, #8227 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8088 `CLEAR-G <- (LENGTH<=50, LOCATION<=7, REL-L<=0, TYPE<=7) [RHS<=0]` | #8078, #8079, #8221, #8222, #8309, #8311 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #8085 `CLEAR-G <- (LENGTH<=70, LOCATION<=2, REL-L<=0, TYPE<=7) [RHS<=0]` | #8223, #8397 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #8087 `CLEAR-G <- (LENGTH<=40, LOCATION<=12, REL-L<=0, TYPE<=7) [RHS<=0]` | #8220 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8129 `CLEAR-G <- (LENGTH<=70, LOCATION<=12, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #8148, #8348 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8451 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #8433, #8435, #8445, #8446, #8494, #8515, #8528, #8559, #8655, #8689, #8842, #9060 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8434 `T-OR-D <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8442, #8443, #8586, #8750, #8751, #8891, #8892, #9032 | condizione ridondante × 3; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8455 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=9, PURPOSE<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #8436, #8438, #8478, #8616, #8683, #8814 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8439 `T-OR-D <- (ERECTED<=7, ID<=1, LENGTH<=120, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #8437, #8517, #8518, #8687, #8824, #9031 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #8467 `T-OR-D <- (ERECTED<=12, LENGTH<=20, RIVER<=11) [RHS<=0]` | #8440, #8597, #8598, #8638, #8661, #8716, #8717, #8738, #8866, #8978, #9088, #9089 | condizione ridondante × 12 |
| RHS=T-OR-D, soglia 0 | #8441 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #8530, #8600, #9086 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #8444 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #8627, #8987 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #9091 `T-OR-D <- (ERECTED<=12, LENGTH<=10) [RHS<=0]` | #8447, #8572, #8740 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8724 `T-OR-D <- (LENGTH<=10, LOCATION<=4, SPAN<=5) [RHS<=0]` | #8448, #8633, #8758 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8457 `T-OR-D <- (LANES<=1.2, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #8449, #8634, #8916 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8450 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=12) [RHS<=0]` | #8610 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8452 `T-OR-D <- (LENGTH<=0, LOCATION<=12, TYPE<=5) [RHS<=0]` | #8453, #8690, #9061 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8454 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=4, PURPOSE<=6, REL-L<=12, TYPE<=5) [RHS<=0]` | #8595, #8845, #8993 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8456 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=7, PURPOSE<=6, REL-L<=12, TYPE<=4) [RHS<=0]` | #8497, #8846 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8458 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=120, LOCATION<=7) [RHS<=0]` | #8609, #8626, #8663 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8975 `T-OR-D <- (ERECTED<=0, LOCATION<=3, TYPE<=5) [RHS<=0]` | #8459, #8482, #8525, #8536, #8664, #8728, #8744, #8745, #8759, #8760, #8811, #8900, #8947, #8985, #8995, #9026 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8783 `T-OR-D <- (ERECTED<=12, LENGTH<=20, TYPE<=4) [RHS<=0]` | #8460, #8461, #8485, #8565, #8567, #8570, #8592, #8630, #8631, #8635, #8654, #8700, #8807, #8809, #8841, #9034 | condizione ridondante × 16 |
| RHS=T-OR-D, soglia 0 | #8726 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=2) [RHS<=0]` | #8462, #8574, #8577, #8874, #8939, #8949, #8951, #8953, #9096 | condizione ridondante × 9 |
| RHS=T-OR-D, soglia 0 | #8579 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=4, TYPE<=6) [RHS<=0]` | #8463, #8727, #9052 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8580 `T-OR-D <- (ERECTED<=5, LENGTH<=120, LOCATION<=12, TYPE<=6) [RHS<=0]` | #8464, #8465, #8466, #8513, #8722 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #8906 `T-OR-D <- (ID<=1, LENGTH<=30, SPAN<=5) [RHS<=0]` | #8468, #8492, #8493, #8735, #8816 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #8469 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=3, REL-L<=1, SPAN<=5) [RHS<=0]` | #8539, #8563, #8564, #8588, #8623, #8659, #8791, #9013 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8535 `T-OR-D <- (ERECTED<=11, LENGTH<=30, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #8471, #8500, #8516, #8542, #8558, #8578, #8618, #8619, #8711, #8714, #8786, #8788, #8961, #9069, #9102 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #8537 `T-OR-D <- (CLEAR-G<=12, ERECTED<=2, LANES<=1.2, LOCATION<=1) [RHS<=0]` | #8472, #8473, #8491, #8498, #8507, #8519, #8557, #8576, #8589, #8590, #8591, #8621, #8622, #8639, #8658, #8665, #8691, #8692, #8693, #8734, #8812, #8813, #8861, #8888, #8893, #8983, #8984, #9068, #9095 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8534 `T-OR-D <- (ERECTED<=5, LENGTH<=120, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #8476, #8490, #8510, #8521, #8594, #8667, #8822, #9067 | condizione ridondante × 8 |
| RHS=T-OR-D, soglia 0 | #8547 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=7, SPAN<=5, TYPE<=4) [RHS<=0]` | #8477, #8596, #8684, #8994 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #9039 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=2, SPAN<=12) [RHS<=0]` | #8479, #8645, #8660, #8703, #8836, #9012, #9046, #9047 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8481 `T-OR-D <- (ID<=2, LENGTH<=20, MATERIAL<=4, RIVER<=11, TYPE<=5) [RHS<=0]` | #8748 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #9058 `T-OR-D <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, LOCATION<=2) [RHS<=0]` | #8483, #8486, #8749 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8585 `T-OR-D <- (LANES<=1.2, LENGTH<=70, LOCATION<=12, RIVER<=12, TYPE<=5) [RHS<=0]` | #8484, #8882, #8903 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8781 `T-OR-D <- (ERECTED<=5, LENGTH<=30, TYPE<=5) [RHS<=0]` | #8487, #8496, #8553, #8566, #8569, #8636, #8644, #8675, #8733, #8769, #8784, #8856, #8920, #8938, #8988, #9008, #9028, #9044, #9051 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8771 `T-OR-D <- (LANES<=1.2, LENGTH<=10, RIVER<=12, TYPE<=5) [RHS<=0]` | #8488, #8593, #8766 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8533 `T-OR-D <- (ERECTED<=7, LENGTH<=120, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #8489, #8509, #8520, #8556, #8602, #8666, #8707, #9066, #9094 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8977 `T-OR-D <- (ERECTED<=2, LOCATION<=1, TYPE<=5) [RHS<=0]` | #8499, #8512, #8527, #8544, #8561, #8603, #8629, #8652, #8668, #8669, #8671, #8721, #8729, #8753, #8800, #8801, #8806, #8828, #8833, #8834, #8864, #8870, #8885, #8890, #8901, #8910, #8911, #8936, #8937, #8948, #8950, #8957, #8962, #8969, #8971, #8972, #8979, #8982, #8997, #9001, #9022, #9042 | condizione ridondante × 41; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8943 `T-OR-D <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, LOCATION<=10, TYPE<=5) [RHS<=0]` | #8501, #8678 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8944 `T-OR-D <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, LOCATION<=12, TYPE<=5) [RHS<=0]` | #8502, #8679, #8681 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8945 `T-OR-D <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=80, LOCATION<=4, TYPE<=6) [RHS<=0]` | #8503, #8548, #8742, #8743, #8862, #8904, #8929, #9073, #9075 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=T-OR-D, soglia 0 | #8524 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #8505, #8702, #8919, #9083 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8506 `T-OR-D <- (ERECTED<=12, ID<=1, LENGTH<=120, LOCATION<=12, TYPE<=5) [RHS<=0]` | #8794 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8741 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=12, REL-L<=1) [RHS<=0]` | #8508, #8776, #8835, #8879, #9071 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8541 `T-OR-D <- (CLEAR-G<=12, LENGTH<=30, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #8511, #8526, #8560, #8599, #8709, #8970, #9045 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #8849 `T-OR-D <- (ERECTED<=12, ID<=1, LENGTH<=120, LOCATION<=4) [RHS<=0]` | #8514, #8762, #8898, #9019 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8739 `T-OR-D <- (LANES<=1.2, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #8523, #8694, #8827 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8682 `T-OR-D <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=80, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #8529 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8550 `T-OR-D <- (ERECTED<=12, LENGTH<=30, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8532, #8704, #8931 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8538 `T-OR-D <- (LENGTH<=10, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #8685, #8854, #9041 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8546 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=12, SPAN<=3, TYPE<=4) [RHS<=0]` | #8868 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8549 `T-OR-D <- (ERECTED<=7, LENGTH<=80, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8582, #8819, #8980, #8981 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8820 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=2, SPAN<=5) [RHS<=0]` | #8551, #8757 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8552 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=120, LOCATION<=12, SPAN<=5) [RHS<=0]` | #8615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8554 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=4, REL-L<=1) [RHS<=0]` | #8607, #8674, #8883 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8555 `T-OR-D <- (ERECTED<=5, LENGTH<=120, LOCATION<=12, REL-L<=1) [RHS<=0]` | #8752, #8965 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8562 `T-OR-D <- (LENGTH<=40, LOCATION<=7, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #8656, #8731, #8847, #8954 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9084 `T-OR-D <- (CLEAR-G<=12, LENGTH<=10, TYPE<=5) [RHS<=0]` | #8568, #8719, #8808, #8968 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8774 `T-OR-D <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=100, RIVER<=11, TYPE<=6) [RHS<=0]` | #8573 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8575 `T-OR-D <- (ERECTED<=9, LENGTH<=120, LOCATION<=12, TYPE<=5) [RHS<=0]` | #8712, #8713, #8755, #8832, #8843, #8848, #8875, #8974, #9020, #9024 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8581 `T-OR-D <- (ERECTED<=11, LENGTH<=50, LOCATION<=12, TYPE<=6) [RHS<=0]` | #8614, #8869, #8928, #8941, #8942, #8952 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8768 `T-OR-D <- (LANES<=1.2, LENGTH<=120, RIVER<=1, TYPE<=5) [RHS<=0]` | #8583, #8584, #8946, #9100 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8587 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=12, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=0]` | #8793 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8601 `T-OR-D <- (LENGTH<=40, LOCATION<=12, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #9057 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8765 `T-OR-D <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | #8605, #8706, #8763, #8764, #8867, #8932, #9087 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=T-OR-D, soglia 0 | #8725 `T-OR-D <- (ERECTED<=12, LENGTH<=20, LOCATION<=12) [RHS<=0]` | #8608, #8640, #8715, #8851, #9077 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #8611 `T-OR-D <- (LENGTH<=40, LOCATION<=12, SPAN<=5, TYPE<=4) [RHS<=0]` | #9085 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8612 `T-OR-D <- (ERECTED<=7, LENGTH<=120, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=0]` | #8613, #8773, #8873, #8927, #9023, #9092, #9093 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8620 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=3, PURPOSE<=5, REL-L<=1) [RHS<=0]` | #8624, #8686, #8688, #8792 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8637 `T-OR-D <- (LANES<=1.2, LOCATION<=0, REL-L<=1, SPAN<=12) [RHS<=0]` | #8815 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9009 `T-OR-D <- (ERECTED<=7, LENGTH<=70, REL-L<=0) [RHS<=0]` | #8641, #8670, #8708, #8860, #8967 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #9010 `T-OR-D <- (ERECTED<=7, LENGTH<=50, REL-L<=1) [RHS<=0]` | #8642, #8643, #8672, #8673, #8697, #8918, #8922, #8966 | condizione ridondante × 8 |
| RHS=T-OR-D, soglia 0 | #8646 `T-OR-D <- (ERECTED<=2, ID<=1, LANES<=1.2, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=0]` | #8825 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8650 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=7, REL-L<=1, TYPE<=5) [RHS<=0]` | #8914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8653 `T-OR-D <- (LENGTH<=0, TYPE<=4) [RHS<=0]` | #9029 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8657 `T-OR-D <- (LANES<=1.2, LENGTH<=120, REL-L<=1, SPAN<=5, TYPE<=5) [RHS<=0]` | #8889 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9006 `T-OR-D <- (ERECTED<=12, LENGTH<=30, REL-L<=1) [RHS<=0]` | #8662, #8796, #9021 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8805 `T-OR-D <- (LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=0]` | #8680, #8720, #8880, #8881, #8915, #8999 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8872 `T-OR-D <- (ERECTED<=7, LENGTH<=120, LOCATION<=12, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #8695, #8795, #8871, #8925, #8926 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #8908 `T-OR-D <- (ERECTED<=5, LANES<=1.2, LENGTH<=20) [RHS<=0]` | #8698, #8747 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8850 `T-OR-D <- (ERECTED<=5, ID<=1, LENGTH<=120, LOCATION<=12) [RHS<=0]` | #8699, #8737, #8896 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8859 `T-OR-D <- (LANES<=1.2, LENGTH<=40, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8710 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #9053 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=50, SPAN<=5) [RHS<=0]` | #8723, #8877 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #9011 `T-OR-D <- (CLEAR-G<=12, ID<=1, LENGTH<=40, RIVER<=11) [RHS<=0]` | #8736 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8746 `T-OR-D <- (ERECTED<=11, LANES<=1.2, LOCATION<=0) [RHS<=0]` | #8907, #9070 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8754 `T-OR-D <- (LANES<=1.2, LENGTH<=10, PURPOSE<=6, RIVER<=12) [RHS<=0]` | #9059 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8756 `T-OR-D <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=4, SPAN<=5) [RHS<=0]` | #8830, #8897 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8921 `T-OR-D <- (LANES<=1.2, LENGTH<=50, REL-L<=1, TYPE<=5) [RHS<=0]` | #8767 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8770 `T-OR-D <- (LANES<=1.2, LENGTH<=50, RIVER<=11, TYPE<=5) [RHS<=0]` | #9043, #9101 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #9015 `T-OR-D <- (ERECTED<=1, ID<=1, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=0]` | #8779 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8780 `T-OR-D <- (ERECTED<=1, LENGTH<=120, TYPE<=6) [RHS<=0]` | #8913, #9025 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8782 `T-OR-D <- (ERECTED<=3, LENGTH<=120, TYPE<=5) [RHS<=0]` | #8844, #8857, #9035, #9080 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #9081 `T-OR-D <- (ID<=1, LENGTH<=10, LOCATION<=7) [RHS<=0]` | #8785, #8839, #8955, #8989, #9082 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8787 `T-OR-D <- (ERECTED<=2, LOCATION<=7, REL-L<=1, TYPE<=4) [RHS<=0]` | #8940, #9097, #9103 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8790 `T-OR-D <- (LENGTH<=40, LOCATION<=12, REL-L<=1, TYPE<=5) [RHS<=0]` | #8990 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8798 `T-OR-D <- (ERECTED<=6, ID<=1, LANES<=1.2, LOCATION<=12, SPAN<=5, TYPE<=4) [RHS<=0]` | #8799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8802 `T-OR-D <- (ERECTED<=1, ID<=1, LENGTH<=120) [RHS<=0]` | #8838 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8804 `T-OR-D <- (LANES<=1.2, LENGTH<=50, PURPOSE<=6, RIVER<=11, TYPE<=5) [RHS<=0]` | #9000 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8823 `T-OR-D <- (ERECTED<=6, ID<=1, LOCATION<=12, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #8973, #9033, #9040 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8826 `T-OR-D <- (LANES<=1.2, LENGTH<=120, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=0]` | #8902, #8905 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #8831 `T-OR-D <- (ID<=1, LANES<=1.2, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=0]` | #8894 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8837 `T-OR-D <- (ERECTED<=1, ID<=1, LOCATION<=12, REL-L<=0, TYPE<=4) [RHS<=0]` | #9016 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9062 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=4) [RHS<=0]` | #8840, #8991 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8858 `T-OR-D <- (ERECTED<=5, LANES<=1.2, LENGTH<=120, TYPE<=6) [RHS<=0]` | #9049 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8865 `T-OR-D <- (CLEAR-G<=12, ERECTED<=3, LOCATION<=7, SPAN<=5, TYPE<=4) [RHS<=0]` | #8884, #8958 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8876 `T-OR-D <- (ERECTED<=11, LENGTH<=70, LOCATION<=12, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #8917, #9098 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8895 `T-OR-D <- (ERECTED<=12, ID<=1, LENGTH<=120, LOCATION<=8, PURPOSE<=6) [RHS<=0]` | #9005, #9055 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #9037 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=2, SPAN<=5) [RHS<=0]` | #8912 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #9027 `T-OR-D <- (ERECTED<=1, ID<=1, LANES<=1.2, SPAN<=5, TYPE<=4) [RHS<=0]` | #8923 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8959 `T-OR-D <- (ERECTED<=3, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #8960, #9076 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #9065 `T-OR-D <- (LENGTH<=40, LOCATION<=4, REL-L<=1, SPAN<=5) [RHS<=0]` | #8986, #9014, #9078 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #9072 `T-OR-D <- (ID<=2, LANES<=1.2, LENGTH<=120, LOCATION<=3, SPAN<=5, TYPE<=6) [RHS<=0]` | #9074 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #9107 `MATERIAL <- (T-OR-D<=12) [RHS<=5]` | #9108, #9111 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9297 `MATERIAL <- (ID<=1, LENGTH<=120, LOCATION<=7, REL-L<=0) [RHS<=3]` | #9125, #9165, #9173, #9197, #9229, #9320, #9322, #9356, #9357, #9393, #9395, #9413, #9478, #9484, #9504 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9530 `MATERIAL <- (ID<=1, LENGTH<=120, LOCATION<=2, SPAN<=5) [RHS<=3]` | #9129, #9167, #9168, #9169, #9196, #9206, #9207, #9276, #9289, #9307, #9316, #9351, #9367, #9368, #9369, #9370, #9394, #9443, #9444, #9448, #9463, #9474, #9500 | condizione ridondante × 23 |
| RHS=MATERIAL, soglia 3 | #9132 `MATERIAL <- (CLEAR-G<=12, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #9146, #9198, #9210, #9224, #9302, #9327, #9337, #9364, #9365, #9490, #9507, #9508, #9509 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9133 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=1) [RHS<=3]` | #9134, #9294, #9314, #9512 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9259 `MATERIAL <- (ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0) [RHS<=3]` | #9139, #9140, #9150, #9154, #9155, #9164, #9219, #9222, #9226, #9237, #9242, #9253, #9268, #9273, #9290, #9292, #9293, #9325, #9355, #9371, #9373, #9374, #9375, #9376, #9390, #9398, #9406, #9432, #9437, #9439, #9446, #9447 | condizione ridondante × 32 |
| RHS=MATERIAL, soglia 3 | #9217 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #9141, #9330, #9345, #9347, #9423, #9496, #9511 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 3 | #9163 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, SPAN<=5) [RHS<=3]` | #9142, #9317 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9151 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=1, TYPE<=6) [RHS<=3]` | #9321, #9505 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9159 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, LOCATION<=6, PURPOSE<=6, TYPE<=6) [RHS<=3]` | #9208, #9220, #9225, #9231, #9241, #9245, #9269, #9275, #9291, #9306, #9346, #9372, #9383, #9384, #9407, #9424, #9425, #9445, #9471, #9495, #9518, #9519 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=MATERIAL, soglia 3 | #9531 `MATERIAL <- (ID<=1, LENGTH<=70, LOCATION<=7, SPAN<=5) [RHS<=3]` | #9176, #9305, #9414, #9415, #9418 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #9310 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=6, SPAN<=3) [RHS<=3]` | #9177, #9282, #9411, #9412 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #9540 `MATERIAL <- (ERECTED<=5, LENGTH<=30) [RHS<=3]` | #9187, #9265, #9266, #9277 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #9189 `MATERIAL <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, REL-L<=0) [RHS<=3]` | #9332 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9313 `MATERIAL <- (LENGTH<=70, LOCATION<=1, REL-L<=0) [RHS<=3]` | #9194, #9363, #9482 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9353 `MATERIAL <- (ERECTED<=10, LENGTH<=110, REL-L<=0, SPAN<=5) [RHS<=3]` | #9200, #9246, #9287, #9480, #9524 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9233 `MATERIAL <- (LANES<=1.2, LOCATION<=0, REL-L<=0, SPAN<=5) [RHS<=3]` | #9331, #9366, #9534 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9239 `MATERIAL <- (LANES<=1.2, LENGTH<=120, LOCATION<=11, REL-L<=0, TYPE<=7) [RHS<=3]` | #9421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9466 `MATERIAL <- (ERECTED<=4, LENGTH<=110, REL-L<=0) [RHS<=3]` | #9250, #9334 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9256 `MATERIAL <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=20) [RHS<=3]` | #9262, #9263, #9458 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9272 `MATERIAL <- (ID<=1, LOCATION<=0, REL-L<=0) [RHS<=3]` | #9544 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9299 `MATERIAL <- (ID<=1, LENGTH<=120, LOCATION<=1, REL-L<=1) [RHS<=3]` | #9323 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9558 `MATERIAL <- (LENGTH<=120, LOCATION<=0, TYPE<=3) [RHS<=0]` | #9616, #9617, #9948, #9951, #9953, #10028, #10120, #10292, #10306 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9563 `MATERIAL <- (CLEAR-G<=12, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #9564, #9610, #9715, #9938, #9939, #10051, #10071, #10072, #10093, #10269, #10270 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #10125 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #9575, #9576, #9836, #9838, #10192, #10193, #10194, #10200, #10210, #10211 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #9644 `MATERIAL <- (ERECTED<=10, LENGTH<=110, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #9579, #9662, #9695, #9696, #9978, #10176, #10272, #10296, #10309 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9723 `MATERIAL <- (LENGTH<=20, LOCATION<=3, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #9590, #9591, #9726, #9755, #9882, #9982, #10008, #10281, #10286 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10237 `MATERIAL <- (ID<=1, LENGTH<=110, REL-L<=0, TYPE<=3) [RHS<=0]` | #9609, #9697 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9651 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #9624, #9625, #9627, #9725, #9753, #9756, #9757, #9764, #9765, #9856, #9879, #10009, #10013, #10049, #10050, #10086, #10087, #10133, #10134, #10144, #10253, #10254, #10255, #10282, #10283, #10284, #10285 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9628 `MATERIAL <- (ID<=1, LANES<=1.2, LENGTH<=120, SPAN<=5, TYPE<=3) [RHS<=0]` | #9768, #9801, #9831, #9858, #9860, #9862, #9863, #9895, #9911, #10047, #10048, #10191, #10196, #10212, #10275 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=MATERIAL, soglia 0 | #9834 `MATERIAL <- (CLEAR-G<=12, ERECTED<=4, LENGTH<=110, PURPOSE<=6) [RHS<=0]` | #9680, #9990, #10216 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #10037 `MATERIAL <- (ID<=1, LENGTH<=120, LOCATION<=4, TYPE<=5) [RHS<=0]` | #9683, #9716, #9717, #9731, #9732, #10089, #10096, #10097, #10110, #10124 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 0 | #9789 `MATERIAL <- (LANES<=1.2, LENGTH<=120, LOCATION<=4, REL-L<=12, TYPE<=4) [RHS<=0]` | #9713, #9790, #10130, #10138 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9728 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=12, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #10057, #10119, #10145, #10246 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9818 `MATERIAL <- (LANES<=1.2, LOCATION<=0, REL-L<=0, TYPE<=3) [RHS<=0]` | #9983, #9987, #10118 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9830 `MATERIAL <- (ERECTED<=0, REL-L<=0, RIVER<=12) [RHS<=0]` | #10307 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9839 `MATERIAL <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=30, LOCATION<=12) [RHS<=0]` | #9842, #10128 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #10023 `MATERIAL <- (ERECTED<=6, LENGTH<=110, REL-L<=0, SPAN<=5) [RHS<=0]` | #9884, #9885, #10278, #10297 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10338 `SPAN <- (LENGTH<=120, LOCATION<=2, REL-L<=1) [RHS<=6]` | #10315, #10318, #10339, #10481, #10512 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10340 `SPAN <- (LENGTH<=40, LOCATION<=12, REL-L<=0) [RHS<=6]` | #10319, #10387 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10443 `SPAN <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=12) [RHS<=6]` | #10332, #10382, #10383, #10392, #10448, #10483 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10334 `SPAN <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #10353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10336 `SPAN <- (ERECTED<=12, LENGTH<=90, RIVER<=1) [RHS<=6]` | #10372, #10485, #10510 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10337 `SPAN <- (ERECTED<=12, LENGTH<=80, RIVER<=12) [RHS<=6]` | #10356, #10455 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #10349 `SPAN <- (ERECTED<=9, LENGTH<=90, TYPE<=5) [RHS<=6]` | #10472, #10514 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10355 `SPAN <- (ERECTED<=12, ID<=1, LENGTH<=90) [RHS<=6]` | #10456, #10468 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #10385 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #10394, #10495, #10511, #10525 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10390 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=12) [RHS<=6]` | #10504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10391 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=12, T-OR-D<=12) [RHS<=6]` | #10467, #10496 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #10412 `SPAN <- (LOCATION<=0, MATERIAL<=4, PURPOSE<=7, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #10453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 4 | #10532 `SPAN <- (ERECTED<=2, LENGTH<=70, REL-L<=1) [RHS<=4]` | #10529, #10531, #10534 | condizione ridondante × 3 |
| RHS=SPAN, soglia 0 | #10536 `SPAN <- (ERECTED<=12, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=12) [RHS<=0]` | #10601, #10639, #10768 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #10715 `SPAN <- (ERECTED<=2, LENGTH<=70, LOCATION<=12) [RHS<=0]` | #10556, #10583, #10622, #10626, #10632, #10675, #10693, #10775, #10808, #10823, #10865, #10877, #10930 | condizione ridondante × 13 |
| RHS=SPAN, soglia 0 | #10676 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=12, T-OR-D<=12) [RHS<=0]` | #10819, #10902 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11027 `REL-L <- (LENGTH<=120, LOCATION<=0) [RHS<=2]` | #10946, #10947, #10978, #11015, #11036, #11051, #11052, #11115, #11137, #11148, #11170, #11207 | condizione ridondante × 12 |
| RHS=REL-L, soglia 2 | #11139 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #10948, #11043, #11141, #11143, #11177, #11194, #11195, #11226 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11058 `REL-L <- (LENGTH<=110, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #10949, #10973, #10975, #10976, #10977, #10998, #10999, #11012, #11013, #11035, #11044, #11084, #11099, #11168, #11190, #11223 | condizione ridondante × 16 |
| RHS=REL-L, soglia 2 | #10950 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11206 `REL-L <- (ID<=1, LENGTH<=70, MATERIAL<=4, PURPOSE<=6) [RHS<=2]` | #10952, #11010, #11151 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #10955 `REL-L <- (ID<=1, LENGTH<=70, RIVER<=11, SPAN<=5) [RHS<=2]` | #11149, #11239 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11068 `REL-L <- (ID<=1, LENGTH<=120, TYPE<=4) [RHS<=2]` | #10956, #10982 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #10960 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #10961, #11016, #11241 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10962 `REL-L <- (LANES<=1.2, LENGTH<=40, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #11030 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10963 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #10965, #11113, #11201 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10966 `REL-L <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=70, RIVER<=11) [RHS<=2]` | #11077, #11103 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #10970 `REL-L <- (ID<=2, LENGTH<=40, RIVER<=11, SPAN<=5, TYPE<=7) [RHS<=2]` | #11147, #11169 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11158 `REL-L <- (ID<=1, LENGTH<=120, LOCATION<=12, TYPE<=5) [RHS<=2]` | #10971, #11039, #11059, #11176 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #11056 `REL-L <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, T-OR-D<=12) [RHS<=2]` | #10974, #10995 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11096 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #10983, #11107 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11146 `REL-L <- (ID<=1, LENGTH<=70, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #10989, #11101, #11178, #11233 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #11020 `REL-L <- (ERECTED<=12, SPAN<=5, TYPE<=4) [RHS<=2]` | #10990, #10991, #11037, #11046, #11121 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #11066 `REL-L <- (LENGTH<=30, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #10996 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10997 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, PURPOSE<=6, RIVER<=11) [RHS<=2]` | #11085 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11057 `REL-L <- (LENGTH<=20, MATERIAL<=2, PURPOSE<=7, T-OR-D<=12) [RHS<=2]` | #11028, #11073 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11032 `REL-L <- (ID<=2, LENGTH<=40, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=2]` | #11098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11120 `REL-L <- (LANES<=1.2, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #11041, #11172, #11236 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11133 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #11042, #11067, #11130, #11131, #11200 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #11053 `REL-L <- (ID<=1, LENGTH<=120, LOCATION<=12, MATERIAL<=4) [RHS<=2]` | #11196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11134 `REL-L <- (LANES<=1.2, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #11055 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11127 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=110, LOCATION<=12) [RHS<=2]` | #11065, #11202, #11230 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11165 `REL-L <- (LENGTH<=70, MATERIAL<=4, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #11072 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11093 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=120, RIVER<=11, SPAN<=5) [RHS<=2]` | #11150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11109 `REL-L <- (CLEAR-G<=12, LANES<=1.2, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11129 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=12) [RHS<=2]` | #11117 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11119 `REL-L <- (LANES<=1.2, LOCATION<=0, MATERIAL<=4) [RHS<=2]` | #11140, #11153, #11186, #11240 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11215 `REL-L <- (LENGTH<=70, LOCATION<=6, MATERIAL<=4, PURPOSE<=6) [RHS<=2]` | #11185 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11191 `REL-L <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #11187 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11235 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #11197 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11312 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #11313, #11314, #11330, #11331, #11439, #11440, #11669 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11333 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=7, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #11334, #11555 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11384 `REL-L <- (CLEAR-G<=12, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #11429, #11459, #11580, #11593, #11604 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #11401 `REL-L <- (ID<=1, LENGTH<=120, PURPOSE<=6, RIVER<=12, TYPE<=4) [RHS<=1]` | #11489, #11490 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11512 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, SPAN<=5) [RHS<=1]` | #11405, #11608 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11431 `REL-L <- (LENGTH<=60, LOCATION<=3, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #11430, #11432, #11433, #11564, #11565, #11605, #11706 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11552 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=1]` | #11553, #11663, #11664 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #12016 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=120, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #11717, #11875, #11876, #12024, #12026, #12360 | condizione ridondante × 6 |
| RHS=REL-L, soglia 0 | #11813 `REL-L <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #11730, #11814, #12281, #12282, #12283, #12340, #12427, #12537 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #11904 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=120, LOCATION<=6, TYPE<=4) [RHS<=0]` | #11775, #11789, #11831, #11906, #12103, #12142, #12143, #12284, #12448, #12449 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 0 | #12376 `REL-L <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=60, LOCATION<=3, TYPE<=5) [RHS<=0]` | #11790, #11853, #11854, #11981, #11983, #11984, #12377 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #11977 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=2, MATERIAL<=4) [RHS<=0]` | #11830, #11856, #12328 | condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #12229 `REL-L <- (ID<=1, LENGTH<=40, LOCATION<=4, TYPE<=5) [RHS<=0]` | #11857, #12081, #12089, #12091, #12343, #12344 | condizione ridondante × 6 |
| RHS=REL-L, soglia 0 | #11973 `REL-L <- (ID<=1, LENGTH<=120, PURPOSE<=6, RIVER<=12, TYPE<=3) [RHS<=0]` | #11974, #11976, #12227, #12379, #12459, #12488 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #11975 `REL-L <- (ID<=1, LENGTH<=40, PURPOSE<=6, RIVER<=12, TYPE<=5) [RHS<=0]` | #12017, #12144 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #12057 `REL-L <- (ID<=1, LENGTH<=120, LOCATION<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #12059, #12165 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #12407 `REL-L <- (CLEAR-G<=12, LENGTH<=20, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #12082, #12342, #12532, #12533 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #12154 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=60, LOCATION<=2) [RHS<=0]` | #12228, #12231, #12329, #12383, #12386, #12387, #12535 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #12444 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=60, LOCATION<=3, SPAN<=5, TYPE<=5) [RHS<=0]` | #12445 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #12557 `TYPE <- (ERECTED<=6, LOCATION<=12) [RHS<=8]` | #12574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #12559 `TYPE <- (T-OR-D<=12) [RHS<=8]` | #12562, #12575 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #12566 `TYPE <- (ERECTED<=12, ID<=2, LOCATION<=12) [RHS<=8]` | #12573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #12570 `TYPE <- (CLEAR-G<=12, ID<=1, LOCATION<=2) [RHS<=8]` | #12567 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12679 `TYPE <- (LANES<=1.2, LOCATION<=0, MATERIAL<=4, SPAN<=12) [RHS<=7]` | #12577, #12608, #12697, #12700, #12832 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12591 `TYPE <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=0) [RHS<=7]` | #12578, #12585, #12592, #12593, #12599, #12600, #12601, #12617, #12618, #12633, #12634, #12635, #12663, #12664, #12671, #12673, #12675, #12680, #12683, #12692, #12694, #12696, #12701, #12724, #12733, #12764, #12778, #12782, #12789, #12798, #12806, #12807, #12809, #12810, #12811, #12816, #12817, #12838, #12839, #12840, #12862, #12901, #12908, #12909, #12918, #12919, #12920, #12921, #12932, #12937, #12938, #12939, #12943, #12956, #12983, #12984, #12985, #13027 | condizione ridondante × 48; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=TYPE, soglia 7 | #12594 `TYPE <- (ERECTED<=6, LENGTH<=80, RIVER<=11) [RHS<=7]` | #12589, #12590, #12595, #12605, #12636, #12638, #12639, #12654, #12708, #12719, #12750, #12751, #12754, #12759, #12760, #12766, #12767, #12769, #12771, #12774, #12775, #12819, #12823, #12841, #12843, #12845, #12858, #12874, #12875, #12876, #12888, #12890, #12897, #12954, #12967, #12968, #12970, #12982, #12987, #13006, #13013 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #12837 `TYPE <- (LENGTH<=70, LOCATION<=10, MATERIAL<=2) [RHS<=7]` | #12614, #12615, #12672, #12674, #12685, #12693, #12718, #12723, #12747, #12808, #12828, #12829, #12907, #12933, #12936, #12953 | condizione ridondante × 16 |
| RHS=TYPE, soglia 7 | #12646 `TYPE <- (LOCATION<=0, REL-L<=0, SPAN<=5, T-OR-D<=12) [RHS<=7]` | #13004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12780 `TYPE <- (ERECTED<=5, LENGTH<=100, PURPOSE<=6) [RHS<=7]` | #12658, #12931, #12973, #12995 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12703 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=7]` | #12704, #12725, #12729, #12730, #12731, #12804 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=TYPE, soglia 7 | #12912 `TYPE <- (ERECTED<=12, LANES<=1.2, LOCATION<=1, SPAN<=5) [RHS<=7]` | #12710, #12883 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12815 `TYPE <- (LANES<=1.2, LOCATION<=0, MATERIAL<=2) [RHS<=7]` | #12942 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12835 `TYPE <- (ERECTED<=6, ID<=1, LENGTH<=100, REL-L<=12) [RHS<=7]` | #12852, #12871, #12887, #12889, #12947, #12955, #12981 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12853 `TYPE <- (ERECTED<=12, ID<=1, LENGTH<=60, MATERIAL<=2) [RHS<=7]` | #12886 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13177 `TYPE <- (LENGTH<=0, LOCATION<=0) [RHS<=6]` | #13034, #13057, #13058, #13059, #13066, #13100, #13114, #13115, #13150, #13151, #13152, #13186, #13187, #13202, #13204, #13284, #13324, #13347, #13349, #13350, #13366, #13367, #13373, #13380, #13381, #13382, #13395, #13397, #13483, #13494, #13495, #13496, #13497, #13498, #13515, #13517, #13519, #13520, #13545, #13546, #13632 | condizione ridondante × 41 |
| RHS=TYPE, soglia 6 | #13142 `TYPE <- (ERECTED<=11, LENGTH<=70, LOCATION<=5, REL-L<=1) [RHS<=6]` | #13039, #13040, #13041, #13111, #13112, #13193, #13225, #13235, #13240, #13241, #13272, #13276, #13282, #13325, #13330, #13332, #13414, #13423, #13426, #13455, #13456, #13528, #13529, #13530, #13586, #13603 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=TYPE, soglia 6 | #13044 `TYPE <- (ID<=2, LANES<=1.2, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #13256, #13301, #13375, #13441 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #13120 `TYPE <- (CLEAR-G<=12, ERECTED<=12, ID<=1, LANES<=1.2, LENGTH<=60, MATERIAL<=2) [RHS<=6]` | #13374 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13734 `TYPE <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=0, MATERIAL<=2) [RHS<=5]` | #13652, #13682, #13731, #13736, #13798, #13799, #13800, #13807, #13811, #13812, #13813, #13824, #13825 | condizione ridondante × 13 |
| RHS=TYPE, soglia 0 | #14108 `TYPE <- (LENGTH<=70, LOCATION<=0, REL-L<=0) [RHS<=0]` | #13861, #13899, #13900, #13937, #13998, #14000, #14052, #14068, #14069, #14106, #14109, #14117, #14120, #14121, #14143, #14191, #14194, #14210, #14211, #14219, #14220, #14224, #14225, #14248, #14249, #14250, #14428, #14429, #14435, #14448, #14503, #14506, #14522, #14523, #14524, #14529, #14549, #14550, #14553, #14609, #14630, #14640, #14649, #14650 | condizione ridondante × 41; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #13872 `TYPE <- (CLEAR-G<=12, ERECTED<=7, LENGTH<=70, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #13875, #14421, #14432, #14437, #14556, #14564, #14632 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #14297 `TYPE <- (CLEAR-G<=12, ID<=2, LANES<=0.9, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #14591 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 4843 | `PURPOSE <- (SPAN<=12) [RHS<=8]` | 588 |
| 4849 | `PURPOSE <- (LANES<=1.2) [RHS<=8]` | 352 |

Copertura: Cov(A→B) = 58.81%, Cov(B→A) = 100.00%; il minimo è 58.81%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 14711 a 10349 regole riduce il termine quadratico di circa **2.0 volte** ((14711/10349)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 9562 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_42_1/soglia_12/rfd_potate_bridges_42_1_soglia_12.csv`
