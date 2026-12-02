# Potatura semantica delle RFD — bridges_56_5, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_bridges.csv`
- Dataset: `bridges_56_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 14711 |
| RFD dopo il pruning | 10238 |
| RFD rimosse | 4473 |
| Riduzione | 30.4% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 10238 |
| Cluster con più di una RFD | 806 |
| Cluster da una sola RFD | 9432 |
| RFD con donor set vuoto (non fuse) | 9072 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.06x |

## Lettura del risultato

La riduzione è 30.4% (4473 regole su 14711). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 806 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 4 regole; rappresentante scelta: #8769 `T-OR-D <- (LANES<=1.2, LENGTH<=50, RIVER<=12, TYPE<=4) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 8487 | `T-OR-D <- (ID<=2, LANES<=1.2, LENGTH<=70, RIVER<=12, TYPE<=4) [RHS<=0]` | 5 | 14 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 8769 | `T-OR-D <- (LANES<=1.2, LENGTH<=50, RIVER<=12, TYPE<=4) [RHS<=0]` | 4 | 14 | 0.0000 | 0.0000 | **rappresentante** |
| 8918 | `T-OR-D <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, TYPE<=4) [RHS<=0]` | 4 | 13 | 0.0000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |

La regola #8487 ha 5 attributi LHS contro 4 di #8769, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=LOCATION, soglia RHS=6. Cluster di 16 regole; rappresentante scelta: #3474 `LOCATION <- (CLEAR-G<=12, ERECTED<=2, LENGTH<=110, REL-L<=0, TYPE<=6) [RHS<=6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3474 | `LOCATION <- (CLEAR-G<=12, ERECTED<=2, LENGTH<=110, REL-L<=0, TYPE<=6) [RHS<=6]` | 5 | 4 | 0.2000 | 0.0000 | **rappresentante** |
| 3677 | `LOCATION <- (CLEAR-G<=12, ERECTED<=3, LANES<=1.2, LENGTH<=90, RIVER<=11) [RHS<=6]` | 5 | 6 | 2.2000 | 0.2000 | sbilanciata (somma distanze 2.2000 contro 0.2000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #3474 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #3677 (2.2000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 12 | #2567 `LOCATION <- (LENGTH<=0, RIVER<=11, SPAN<=5) [RHS<=12]` | #2507, #2688 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2508 `LOCATION <- (LANES<=1.2, LENGTH<=80, RIVER<=1, T-OR-D<=12) [RHS<=12]` | #2517, #2660, #2681, #2729 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2646 `LOCATION <- (ERECTED<=3, LENGTH<=120, REL-L<=0, TYPE<=5) [RHS<=12]` | #2509, #2512, #2513, #2518, #2520, #2524, #2530, #2531, #2536, #2538, #2539, #2544, #2545, #2547, #2548, #2549, #2551, #2554, #2556, #2559, #2560, #2571, #2573, #2589, #2593, #2605, #2616, #2619, #2629, #2635, #2640, #2675, #2678, #2704, #2709, #2712, #2714, #2726, #2728, #2748, #2758, #2763, #2776, #2781, #2783, #2784 | condizione ridondante × 45; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2731 `LOCATION <- (LENGTH<=70, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=12]` | #2510, #2511, #2514, #2533, #2603, #2643 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 12 | #2649 `LOCATION <- (ERECTED<=7, LENGTH<=40, REL-L<=0, TYPE<=6) [RHS<=12]` | #2515, #2537, #2564, #2608, #2624, #2672, #2717, #2732, #2768 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 12 | #2572 `LOCATION <- (LANES<=1.2, LENGTH<=80, RIVER<=1, TYPE<=5) [RHS<=12]` | #2516, #2577, #2586, #2680, #2711, #2782 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 12 | #2519 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=12]` | #2578, #2700, #2706, #2718, #2762 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 12 | #2522 `LOCATION <- (CLEAR-G<=12, ERECTED<=1, LANES<=1.2, LENGTH<=100, REL-L<=12) [RHS<=12]` | #2708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2697 `LOCATION <- (ERECTED<=7, LENGTH<=100, RIVER<=1, SPAN<=5) [RHS<=12]` | #2523, #2529, #2540, #2555, #2583, #2584, #2585, #2588, #2599, #2641, #2652, #2663, #2665, #2698, #2699, #2710, #2746 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=LOCATION, soglia 12 | #2611 `LOCATION <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=100, REL-L<=0) [RHS<=12]` | #2525, #2558, #2568, #2659, #2737, #2760 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 12 | #2526 `LOCATION <- (CLEAR-G<=12, ERECTED<=4, LENGTH<=80, REL-L<=0, TYPE<=6) [RHS<=12]` | #2527, #2553, #2570, #2604, #2606, #2701, #2764 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2621 `LOCATION <- (ERECTED<=3, LENGTH<=40, REL-L<=0) [RHS<=12]` | #2534, #2543, #2562, #2648, #2654, #2677, #2689, #2691, #2740, #2751, #2756, #2777 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 12 | #2535 `LOCATION <- (ERECTED<=12, LENGTH<=120, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=12]` | #2582, #2626, #2749 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #2541 `LOCATION <- (ID<=2, LENGTH<=20, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=12]` | #2542, #2695, #2725, #2754 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #2778 `LOCATION <- (CLEAR-G<=12, ERECTED<=4, ID<=1, LENGTH<=100, REL-L<=0) [RHS<=12]` | #2546, #2569, #2587, #2634, #2662, #2765, #2769 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 12 | #2552 `LOCATION <- (LANES<=1.2, LENGTH<=110, REL-L<=1, RIVER<=1) [RHS<=12]` | #2761 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2592 `LOCATION <- (ERECTED<=1, LANES<=1.2, LENGTH<=120, TYPE<=4) [RHS<=12]` | #2561, #2579, #2617, #2637, #2687 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #2667 `LOCATION <- (ERECTED<=3, ID<=1, LENGTH<=120, REL-L<=0, TYPE<=5) [RHS<=12]` | #2563, #2600, #2668, #2670, #2770, #2773, #2785 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2684 `LOCATION <- (ERECTED<=12, LANES<=1.2, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=12]` | #2565, #2610, #2630, #2671, #2722, #2759, #2774 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2566 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5) [RHS<=12]` | #2601, #2614, #2636, #2702 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 12 | #2574 `LOCATION <- (CLEAR-G<=12, ERECTED<=5, LENGTH<=120, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=12]` | #2575, #2622, #2655, #2692, #2705, #2753, #2755 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=LOCATION, soglia 12 | #2647 `LOCATION <- (ERECTED<=4, LENGTH<=110, REL-L<=0, TYPE<=5) [RHS<=12]` | #2580, #2590, #2594, #2615, #2618, #2628, #2632, #2633, #2639, #2661, #2676, #2682, #2683, #2685, #2686, #2690, #2721, #2727, #2741, #2743, #2752, #2767, #2771, #2772, #2780 | condizione ridondante × 25 |
| RHS=LOCATION, soglia 12 | #2657 `LOCATION <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=120, RIVER<=11, SPAN<=5) [RHS<=12]` | #2598, #2666 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2602 `LOCATION <- (ID<=2, LENGTH<=70, RIVER<=1, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=12]` | #2644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2696 `LOCATION <- (CLEAR-G<=12, LENGTH<=10, REL-L<=0, TYPE<=7) [RHS<=12]` | #2607, #2658 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2609 `LOCATION <- (CLEAR-G<=12, ERECTED<=4, ID<=1, LENGTH<=120, REL-L<=0, RIVER<=12, TYPE<=7) [RHS<=12]` | #2742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2612 `LOCATION <- (LANES<=1.2, LENGTH<=110, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=12]` | #2736, #2738 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2631 `LOCATION <- (LENGTH<=90, PURPOSE<=6, RIVER<=1, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=12]` | #2693, #2713 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2733 `LOCATION <- (LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=12]` | #2638, #2734, #2744, #2775 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=LOCATION, soglia 12 | #2642 `LOCATION <- (CLEAR-G<=12, ID<=2, LENGTH<=70, RIVER<=11, SPAN<=3, TYPE<=6) [RHS<=12]` | #2720, #2730 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2653 `LOCATION <- (LENGTH<=120, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=12]` | #2766 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2664 `LOCATION <- (ERECTED<=1, LANES<=1.2, RIVER<=1, SPAN<=12) [RHS<=12]` | #2707, #2745 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #2747 `LOCATION <- (ERECTED<=12, LANES<=1.2, LENGTH<=120, RIVER<=1) [RHS<=12]` | #2673, #2674, #2735 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 11 | #2835 `LOCATION <- (ERECTED<=7, LENGTH<=70, REL-L<=1, RIVER<=1) [RHS<=11]` | #2786, #2795, #2810, #2822, #2851, #2897 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 11 | #2842 `LOCATION <- (ERECTED<=6, ID<=1, LENGTH<=120, RIVER<=1) [RHS<=11]` | #2788, #2792, #2808, #2860 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 11 | #2789 `LOCATION <- (ERECTED<=12, ID<=1, LENGTH<=120, RIVER<=1, TYPE<=6) [RHS<=11]` | #2798, #2848 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #2790 `LOCATION <- (ERECTED<=5, ID<=1, LENGTH<=120, RIVER<=11, TYPE<=5) [RHS<=11]` | #2805, #2816, #2827, #2840, #2858, #2874, #2899, #2914 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 11 | #2855 `LOCATION <- (LENGTH<=50, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=11]` | #2791, #2793, #2796, #2817, #2877, #2919 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 11 | #2836 `LOCATION <- (ERECTED<=4, LENGTH<=120, REL-L<=1, RIVER<=1) [RHS<=11]` | #2794, #2809, #2811, #2812, #2813, #2814, #2815, #2819, #2821, #2837, #2849, #2850, #2852, #2853, #2856, #2866, #2867, #2868, #2869, #2873, #2879, #2882, #2888, #2894, #2895, #2902, #2903, #2905, #2907, #2908, #2909, #2910, #2911 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2847 `LOCATION <- (ERECTED<=7, LENGTH<=120, MATERIAL<=4, REL-L<=1, RIVER<=1, TYPE<=7) [RHS<=11]` | #2797, #2881 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #2799 `LOCATION <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=90, RIVER<=11, SPAN<=5) [RHS<=11]` | #2800, #2854, #2859, #2898 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 11 | #2883 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, REL-L<=0, TYPE<=6) [RHS<=11]` | #2801, #2828, #2832, #2865, #2880 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 11 | #2834 `LOCATION <- (ERECTED<=3, LENGTH<=40, REL-L<=1, RIVER<=11) [RHS<=11]` | #2802, #2820, #2901 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 11 | #2804 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=11]` | #2845, #2872, #2884 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2912 `LOCATION <- (ERECTED<=6, ID<=1, LANES<=1.2, RIVER<=1, SPAN<=5) [RHS<=11]` | #2806, #2826, #2839 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 11 | #2807 `LOCATION <- (CLEAR-G<=12, ID<=1, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=11]` | #2870, #2896 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #2818 `LOCATION <- (ERECTED<=11, LENGTH<=90, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #2900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2823 `LOCATION <- (CLEAR-G<=12, ERECTED<=6, ID<=1, LENGTH<=100, RIVER<=11) [RHS<=11]` | #2916, #2920 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #2824 `LOCATION <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=70, RIVER<=11) [RHS<=11]` | #2906 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2829 `LOCATION <- (LANES<=1.2, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=11]` | #2887, #2892 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #2830 `LOCATION <- (ERECTED<=7, LENGTH<=90, RIVER<=1, SPAN<=5) [RHS<=11]` | #2831 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2843 `LOCATION <- (ERECTED<=7, ID<=1, LENGTH<=70, RIVER<=1) [RHS<=11]` | #2844, #2862 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 11 | #2863 `LOCATION <- (ID<=1, LENGTH<=100, RIVER<=11, TYPE<=5) [RHS<=11]` | #2864, #2893, #2913, #2915 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2875 `LOCATION <- (ID<=2, LENGTH<=50, RIVER<=1, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=11]` | #2876, #2918, #2921, #2922 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=LOCATION, soglia 10 | #2951 `LOCATION <- (ERECTED<=11, LANES<=1.2, LENGTH<=120, REL-L<=1, RIVER<=1) [RHS<=10]` | #2924, #2925, #2926, #2927, #2928, #2932, #2936, #2937, #2940, #2941, #2946, #2954, #2955, #2960, #2966, #2970, #2976, #2979 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 10 | #2929 `LOCATION <- (CLEAR-G<=12, ERECTED<=0, LENGTH<=120, RIVER<=11) [RHS<=10]` | #2943, #2947 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #2961 `LOCATION <- (ERECTED<=5, LENGTH<=110, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=10]` | #2930, #2934, #2944, #2949, #2958, #2964, #2974 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #2931 `LOCATION <- (ERECTED<=0, LANES<=1.2, RIVER<=1) [RHS<=10]` | #2935, #2939, #2945, #2950, #2957, #2959, #2963, #2967, #2969, #2975 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 10 | #2973 `LOCATION <- (ERECTED<=0, LENGTH<=120, TYPE<=5) [RHS<=10]` | #2933, #2938, #2942, #2948, #2953, #2962, #2965, #2968 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 10 | #2956 `LOCATION <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=120, PURPOSE<=6, REL-L<=1) [RHS<=10]` | #2952, #2971, #2978 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 10 | #2972 `LOCATION <- (ID<=2, LANES<=1.2, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=10]` | #2977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 9 | #2990 `LOCATION <- (ERECTED<=1, LANES<=1.2, MATERIAL<=4, REL-L<=0, RIVER<=1) [RHS<=9]` | #2980, #2982, #2985, #2988, #2989, #2991, #2992, #2994 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 9 | #2987 `LOCATION <- (LANES<=1.2, LENGTH<=50, RIVER<=1) [RHS<=9]` | #2981, #2984 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 8 | #3052 `LOCATION <- (ERECTED<=1, ID<=1, LENGTH<=120, TYPE<=4) [RHS<=8]` | #2995, #2996, #2998, #3020, #3021, #3041, #3047, #3048, #3050, #3051, #3090 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 8 | #2999 `LOCATION <- (LANES<=1.2, LENGTH<=50, RIVER<=1, T-OR-D<=12) [RHS<=8]` | #3001, #3049, #3056, #3088, #3091 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #3010 `LOCATION <- (CLEAR-G<=12, ERECTED<=2, LENGTH<=120, REL-L<=0, TYPE<=6) [RHS<=8]` | #3000, #3018, #3022, #3032, #3033, #3037, #3083 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 8 | #3039 `LOCATION <- (ERECTED<=2, LENGTH<=120, REL-L<=0, TYPE<=5) [RHS<=8]` | #3002, #3007, #3011, #3026, #3027, #3044, #3066, #3076, #3077 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 8 | #3065 `LOCATION <- (ERECTED<=0, LANES<=1.2, REL-L<=0, RIVER<=1) [RHS<=8]` | #3003, #3025 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 8 | #3040 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=8]` | #3004, #3019, #3031, #3080 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #3064 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, PURPOSE<=6, RIVER<=12, SPAN<=5, TYPE<=6) [RHS<=8]` | #3006, #3009, #3045, #3059, #3078, #3082, #3085, #3086 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #3008 `LOCATION <- (CLEAR-G<=12, ERECTED<=5, ID<=1, LENGTH<=120, PURPOSE<=6, REL-L<=0, TYPE<=7) [RHS<=8]` | #3014, #3054 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 8 | #3043 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #3012, #3028, #3034, #3046, #3057, #3058, #3069, #3079 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 8 | #3013 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=8]` | #3070, #3073 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #3023 `LOCATION <- (LANES<=1.2, LENGTH<=50, RIVER<=11, TYPE<=5) [RHS<=8]` | #3055, #3067, #3089 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 8 | #3029 `LOCATION <- (ID<=1, LENGTH<=90, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #3068 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #3035 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=8]` | #3060, #3061 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 8 | #3042 `LOCATION <- (ID<=1, LENGTH<=10, RIVER<=11) [RHS<=8]` | #3084 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #3062 `LOCATION <- (CLEAR-G<=12, ERECTED<=5, ID<=1, LENGTH<=120, PURPOSE<=6, TYPE<=5) [RHS<=8]` | #3092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3146 `LOCATION <- (ID<=1, LENGTH<=110, REL-L<=0, RIVER<=1, TYPE<=5) [RHS<=7]` | #3093, #3138, #3147, #3223, #3294, #3332, #3334, #3336, #3432 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 7 | #3095 `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=120, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=7]` | #3142, #3238, #3353, #3354 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3096 `LOCATION <- (CLEAR-G<=12, LENGTH<=20, PURPOSE<=6, REL-L<=1, SPAN<=5, TYPE<=6) [RHS<=7]` | #3373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3250 `LOCATION <- (CLEAR-G<=12, ID<=2, LANES<=1.2, LENGTH<=70, REL-L<=0, TYPE<=6) [RHS<=7]` | #3098, #3125, #3177, #3181, #3182, #3207, #3224, #3246, #3284, #3285, #3324, #3377, #3405, #3408, #3435 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #3099 `LOCATION <- (LANES<=1.2, LENGTH<=40, RIVER<=1, T-OR-D<=12) [RHS<=7]` | #3117, #3192, #3198, #3289, #3318, #3347, #3426, #3433 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3100 `LOCATION <- (LANES<=1.2, LENGTH<=20, RIVER<=11, T-OR-D<=12) [RHS<=7]` | #3119, #3120, #3151, #3200, #3274, #3290 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #3427 `LOCATION <- (CLEAR-G<=12, ERECTED<=2, ID<=1, LENGTH<=100, REL-L<=0) [RHS<=7]` | #3101, #3127, #3128, #3130, #3131, #3136, #3180, #3244, #3248, #3249, #3251, #3252, #3253, #3271, #3283, #3295, #3296, #3359, #3360, #3379, #3411 | condizione ridondante × 21 |
| RHS=LOCATION, soglia 7 | #3375 `LOCATION <- (LENGTH<=30, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #3103, #3105, #3109, #3148 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #3227 `LOCATION <- (LANES<=1.2, LENGTH<=110, REL-L<=0, RIVER<=11, TYPE<=5) [RHS<=7]` | #3106, #3107, #3108, #3160, #3194, #3222, #3310, #3376, #3394, #3400, #3409, #3414 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #3111 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=110, RIVER<=11, TYPE<=5) [RHS<=7]` | #3118, #3121, #3292 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3164 `LOCATION <- (LANES<=1.2, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | #3112, #3114, #3115, #3116, #3140, #3145, #3153, #3156, #3158, #3165, #3195, #3199, #3205, #3220, #3221, #3226, #3302, #3303, #3322, #3350, #3386, #3391, #3419 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3122 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=20, PURPOSE<=6, SPAN<=5, TYPE<=7) [RHS<=7]` | #3215 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3123 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #3218, #3369 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #3124 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=40, PURPOSE<=6, RIVER<=11) [RHS<=7]` | #3269, #3333, #3335, #3434 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 7 | #3230 `LOCATION <- (ERECTED<=12, LENGTH<=30, RIVER<=11, TYPE<=6) [RHS<=7]` | #3126, #3162, #3202, #3231, #3261, #3272, #3352, #3362, #3425 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 7 | #3236 `LOCATION <- (LENGTH<=100, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=7]` | #3129, #3155, #3157, #3159, #3201, #3204, #3206, #3237, #3242, #3259, #3291, #3299, #3300, #3301, #3311, #3344, #3349, #3372, #3390, #3401, #3416, #3417 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3203 `LOCATION <- (ERECTED<=7, LENGTH<=70, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=7]` | #3132, #3149, #3150, #3154, #3179, #3232, #3233, #3254, #3255, #3323, #3348, #3356, #3357, #3371, #3385, #3398, #3415, #3430 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3225 `LOCATION <- (CLEAR-G<=12, ERECTED<=2, LENGTH<=100, REL-L<=0) [RHS<=7]` | #3133, #3178, #3196, #3263, #3264, #3306, #3338 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 7 | #3152 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=110, RIVER<=1) [RHS<=7]` | #3316, #3436, #3437 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #3366 `LOCATION <- (CLEAR-G<=12, ERECTED<=3, LANES<=1.2, LENGTH<=70, PURPOSE<=6) [RHS<=7]` | #3161, #3190, #3191, #3235, #3239, #3240, #3260, #3393 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3166 `LOCATION <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=70, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #3183, #3280, #3402, #3407 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3175 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=11) [RHS<=7]` | #3319, #3421 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #3184 `LOCATION <- (LANES<=1.2, LENGTH<=40, RIVER<=11, TYPE<=5) [RHS<=7]` | #3315 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3211 `LOCATION <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=90, PURPOSE<=6, REL-L<=12, SPAN<=5) [RHS<=7]` | #3241, #3307, #3374 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3212 `LOCATION <- (ID<=2, LENGTH<=30, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=7]` | #3265 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3228 `LOCATION <- (LANES<=1.2, LENGTH<=40, REL-L<=1, RIVER<=11, TYPE<=6) [RHS<=7]` | #3214, #3216, #3245, #3247, #3268, #3273, #3282, #3321, #3381, #3396, #3418 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 7 | #3229 `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=100, PURPOSE<=6, T-OR-D<=12, TYPE<=5) [RHS<=7]` | #3413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3234 `LOCATION <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=7]` | #3363 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3256 `LOCATION <- (ERECTED<=11, LENGTH<=90, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=7]` | #3317, #3355 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #3257 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=7]` | #3281, #3351, #3397 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #3279 `LOCATION <- (ERECTED<=7, LENGTH<=30, RIVER<=1) [RHS<=7]` | #3276, #3389, #3406 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #3297 `LOCATION <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=7]` | #3320, #3392 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #3361 `LOCATION <- (ERECTED<=11, LANES<=1.2, LENGTH<=40, PURPOSE<=6, T-OR-D<=12, TYPE<=6) [RHS<=7]` | #3337, #3410, #3424 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #3388 `LOCATION <- (ERECTED<=11, LANES<=1.2, LENGTH<=90, RIVER<=1) [RHS<=7]` | #3382 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #3694 `LOCATION <- (ERECTED<=1, ID<=1, LENGTH<=110, TYPE<=4) [RHS<=6]` | #3440, #3441, #3442, #3443, #3446, #3449, #3452, #3455, #3456, #3471, #3480, #3492, #3520, #3530, #3546, #3549, #3559, #3565, #3571, #3581, #3598, #3600, #3633, #3635, #3662, #3665, #3679, #3680, #3686, #3721, #3728, #3732, #3735, #3743, #3763, #3765, #3781, #3791, #3811, #3814, #3862, #3868, #3882, #3895 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3591 `LOCATION <- (CLEAR-G<=12, ERECTED<=2, LENGTH<=60, REL-L<=0) [RHS<=6]` | #3444, #3445, #3451, #3464, #3532, #3533, #3579, #3584, #3586, #3587, #3604, #3748, #3807, #3861 | condizione ridondante × 14 |
| RHS=LOCATION, soglia 6 | #3764 `LOCATION <- (ERECTED<=7, ID<=1, LENGTH<=30, RIVER<=11) [RHS<=6]` | #3447, #3450, #3798, #3865 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3474 `LOCATION <- (CLEAR-G<=12, ERECTED<=2, LENGTH<=110, REL-L<=0, TYPE<=6) [RHS<=6]` | #3448, #3459, #3461, #3506, #3507, #3523, #3531, #3673, #3677, #3803, #3818, #3841, #3860, #3863, #3896 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=LOCATION, soglia 6 | #3642 `LOCATION <- (ERECTED<=2, LENGTH<=110, REL-L<=0, TYPE<=5) [RHS<=6]` | #3453, #3454, #3458, #3473, #3481, #3502, #3514, #3515, #3516, #3524, #3529, #3550, #3558, #3560, #3572, #3578, #3580, #3592, #3593, #3602, #3603, #3611, #3617, #3621, #3628, #3629, #3630, #3653, #3670, #3685, #3696, #3697, #3698, #3700, #3701, #3702, #3711, #3718, #3740, #3742, #3751, #3773, #3784, #3804, #3805, #3822, #3824, #3825, #3826, #3828, #3843, #3883, #3886, #3887 | condizione ridondante × 53; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3637 `LOCATION <- (CLEAR-G<=12, ERECTED<=1, ID<=1, LENGTH<=60) [RHS<=6]` | #3460, #3511, #3638, #3646, #3881 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3462 `LOCATION <- (LENGTH<=20, REL-L<=1, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=4) [RHS<=6]` | #3519, #3526 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #3590 `LOCATION <- (CLEAR-G<=12, ERECTED<=1, LENGTH<=100, REL-L<=1) [RHS<=6]` | #3463, #3465, #3497, #3512, #3669, #3749 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 6 | #3466 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=6]` | #3476, #3482, #3510, #3522, #3541, #3632, #3645, #3668, #3683, #3717, #3761, #3779, #3799, #3836 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LOCATION, soglia 6 | #3496 `LOCATION <- (ERECTED<=3, LANES<=1.2, LENGTH<=40, REL-L<=0) [RHS<=6]` | #3484, #3485, #3487, #3488, #3500, #3513, #3518, #3528, #3575, #3576, #3595, #3609, #3610, #3655, #3722, #3723, #3724, #3734, #3739, #3741, #3744, #3750, #3754, #3760, #3767, #3768, #3770, #3792, #3794, #3795, #3800, #3816, #3827, #3829, #3830, #3831, #3848, #3850, #3853, #3854, #3867, #3870, #3871, #3885, #3893 | condizione ridondante × 42; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 6 | #3566 `LOCATION <- (ERECTED<=1, LANES<=1.2, LENGTH<=90, TYPE<=4) [RHS<=6]` | #3486, #3517, #3538, #3553, #3555, #3597, #3616, #3622, #3643, #3667, #3681, #3687, #3707, #3710, #3712, #3738, #3752, #3775, #3786, #3821, #3874 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 6 | #3489 `LOCATION <- (CLEAR-G<=12, ERECTED<=5, ID<=1, LENGTH<=120, REL-L<=0, RIVER<=11) [RHS<=6]` | #3815 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #3494 `LOCATION <- (CLEAR-G<=12, ERECTED<=1, ID<=1, LENGTH<=120, RIVER<=11) [RHS<=6]` | #3490, #3491, #3498, #3534, #3577, #3583, #3585, #3714, #3789, #3806, #3817, #3845, #3872, #3880, #3890, #3891 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3736 `LOCATION <- (ERECTED<=1, ID<=1, LENGTH<=120, MATERIAL<=4, TYPE<=4) [RHS<=6]` | #3499, #3521, #3540, #3599, #3605, #3619, #3639, #3640, #3641, #3704, #3737, #3755, #3762, #3778, #3780, #3787, #3788, #3808, #3810, #3835, #3846, #3894 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3504 `LOCATION <- (CLEAR-G<=12, ERECTED<=1, LENGTH<=30) [RHS<=6]` | #3608, #3745 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #3509 `LOCATION <- (CLEAR-G<=12, ID<=2, LENGTH<=100, REL-L<=0, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=6]` | #3569, #3720 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #3832 `LOCATION <- (ERECTED<=10, LANES<=1.2, LENGTH<=90, RIVER<=1) [RHS<=6]` | #3542, #3876 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 6 | #3545 `LOCATION <- (ID<=2, LENGTH<=20, PURPOSE<=6, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=6]` | #3758, #3797 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3606 `LOCATION <- (ERECTED<=2, LENGTH<=40, REL-L<=0) [RHS<=6]` | #3548, #3551, #3552, #3561, #3562, #3563, #3589, #3601, #3607, #3620, #3626, #3631, #3644, #3658, #3663, #3666, #3678, #3699, #3703, #3725, #3726, #3727, #3729, #3730, #3756, #3757, #3759, #3793, #3796, #3839, #3849, #3851, #3852, #3884 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3801 `LOCATION <- (ERECTED<=1, LENGTH<=30, TYPE<=6) [RHS<=6]` | #3567, #3568, #3623, #3624, #3753 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 6 | #3618 `LOCATION <- (CLEAR-G<=12, ERECTED<=12, ID<=1, LENGTH<=100, MATERIAL<=4, RIVER<=11, TYPE<=6) [RHS<=6]` | #3588, #3625, #3733, #3844, #3879, #3892 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3596 `LOCATION <- (ERECTED<=5, LENGTH<=30, RIVER<=11, TYPE<=6) [RHS<=6]` | #3627 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #3612 `LOCATION <- (CLEAR-G<=12, ERECTED<=1, LENGTH<=60, SPAN<=5) [RHS<=6]` | #3790 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3660 `LOCATION <- (ERECTED<=5, LENGTH<=30, RIVER<=1) [RHS<=6]` | #3661, #3833 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #3664 `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=70, PURPOSE<=6, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=6]` | #3719, #3731, #3838, #3842 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3672 `LOCATION <- (CLEAR-G<=12, ERECTED<=12, ID<=1, LANES<=1.2, LENGTH<=120, RIVER<=11) [RHS<=6]` | #3847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3746 `LOCATION <- (ERECTED<=1, LENGTH<=90, RIVER<=1, SPAN<=5) [RHS<=6]` | #3769, #3783, #3834, #3878 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 6 | #3866 `LOCATION <- (ERECTED<=12, ID<=1, LANES<=1.2, LENGTH<=120, RIVER<=1) [RHS<=6]` | #3877 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #4032 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=60, PURPOSE<=6, SPAN<=5) [RHS<=5]` | #3898 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #3976 `LOCATION <- (ERECTED<=0, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=5]` | #3901, #3907, #3922, #3926, #3934, #3937, #3952, #3961, #3995, #4010, #4018, #4036, #4039, #4042, #4059 | condizione ridondante × 15 |
| RHS=LOCATION, soglia 5 | #3906 `LOCATION <- (LANES<=1.2, LENGTH<=10, RIVER<=11) [RHS<=5]` | #3902, #3905, #3948, #3971, #3977, #3997, #4004, #4015, #4019, #4051 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 5 | #3930 `LOCATION <- (ERECTED<=0, ID<=1, RIVER<=1, SPAN<=5) [RHS<=5]` | #3908, #3920, #3924, #3935, #3938, #3959, #3962, #3974, #3982, #3989, #4002, #4038 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #3909 `LOCATION <- (LENGTH<=30, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=5]` | #3925, #3944, #3946, #3969, #3978, #3985, #3999, #4011, #4030, #4035, #4057, #4061, #4063 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #3910 `LOCATION <- (ERECTED<=12, ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=1) [RHS<=5]` | #3923, #3933, #3936, #3939, #3960, #3984, #4006 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #3988 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=5]` | #3911, #3979, #3981, #4000, #4013, #4026, #4048, #4049, #4050 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 5 | #3970 `LOCATION <- (ERECTED<=12, ID<=1, LENGTH<=20, RIVER<=11) [RHS<=5]` | #3912, #3941 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 5 | #4031 `LOCATION <- (LANES<=1.2, LENGTH<=40, PURPOSE<=6, SPAN<=5, TYPE<=3) [RHS<=5]` | #3919, #3950, #3972, #3991, #4065, #4066 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 5 | #3931 `LOCATION <- (CLEAR-G<=12, ERECTED<=5, LENGTH<=120, MATERIAL<=4, PURPOSE<=6, REL-L<=0, SPAN<=5, TYPE<=6) [RHS<=5]` | #3986 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #4005 `LOCATION <- (ERECTED<=0, ID<=1, LANES<=1.2, MATERIAL<=4, SPAN<=12, TYPE<=4) [RHS<=5]` | #3956, #3983, #4014, #4020, #4027, #4037, #4040, #4056 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #3965 `LOCATION <- (CLEAR-G<=12, ERECTED<=12, ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=11) [RHS<=5]` | #4047 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #4058 `LOCATION <- (LENGTH<=20, PURPOSE<=6, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=5]` | #4023, #4062 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 4 | #4133 `LOCATION <- (CLEAR-G<=12, ERECTED<=5, ID<=1, LENGTH<=120, PURPOSE<=6, RIVER<=11) [RHS<=4]` | #4075, #4144, #4188 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 4 | #4091 `LOCATION <- (ERECTED<=5, LENGTH<=110, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=4]` | #4076, #4077, #4078, #4080, #4085, #4103, #4106, #4114, #4115, #4116, #4117, #4118, #4138, #4140, #4143, #4151, #4155, #4164, #4174, #4176, #4193, #4197, #4211, #4213, #4214, #4218, #4220, #4237, #4242, #4243, #4245, #4249, #4252, #4269, #4270, #4272, #4275, #4284, #4286, #4291, #4292, #4294, #4295, #4296, #4297, #4298, #4305, #4309, #4320, #4322, #4324, #4332, #4336, #4340, #4341, #4350, #4352 | condizione ridondante × 52; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LOCATION, soglia 4 | #4122 `LOCATION <- (ERECTED<=7, LENGTH<=30, PURPOSE<=6, TYPE<=4) [RHS<=4]` | #4079, #4084, #4093, #4098, #4099, #4110, #4113, #4124, #4141, #4142, #4152, #4159, #4160, #4163, #4167, #4185, #4194, #4201, #4224, #4225, #4232, #4233, #4239, #4240, #4241, #4244, #4246, #4254, #4263, #4264, #4282, #4283, #4290, #4293, #4299, #4306, #4307, #4308, #4316, #4317, #4319, #4321, #4323, #4333, #4337, #4351, #4354, #4355 | condizione ridondante × 47; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #4081 `LOCATION <- (ERECTED<=5, ID<=1, LENGTH<=110, PURPOSE<=6, TYPE<=5) [RHS<=4]` | #4082, #4095, #4231, #4281, #4313 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #4083 `LOCATION <- (ERECTED<=7, ID<=1, LENGTH<=70, PURPOSE<=6, TYPE<=5) [RHS<=4]` | #4207, #4250 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 4 | #4087 `LOCATION <- (ERECTED<=12, LENGTH<=20, RIVER<=11) [RHS<=4]` | #4090, #4108, #4127, #4128, #4147, #4149, #4150, #4162, #4166, #4205, #4209, #4234, #4236, #4248, #4255, #4266, #4278, #4326, #4335 | condizione ridondante × 19 |
| RHS=LOCATION, soglia 4 | #4148 `LOCATION <- (ERECTED<=6, ID<=1, LENGTH<=120, PURPOSE<=6, RIVER<=1) [RHS<=4]` | #4088, #4089, #4111, #4112, #4137, #4139, #4158, #4173, #4257, #4268, #4330 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 4 | #4092 `LOCATION <- (ERECTED<=7, LENGTH<=70, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=4]` | #4105, #4145, #4153, #4175, #4184, #4195, #4206, #4253, #4262, #4271, #4327, #4349 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #4132 `LOCATION <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=70, PURPOSE<=6, RIVER<=11) [RHS<=4]` | #4096, #4168, #4182, #4190, #4279, #4280, #4312 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 4 | #4102 `LOCATION <- (CLEAR-G<=12, ERECTED<=7, LENGTH<=70, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=4]` | #4104, #4121, #4186, #4219, #4221, #4315 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #4107 `LOCATION <- (CLEAR-G<=12, ERECTED<=1, ID<=1, LENGTH<=110, PURPOSE<=6, REL-L<=12) [RHS<=4]` | #4120, #4192, #4251, #4277, #4311 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #4154 `LOCATION <- (ERECTED<=5, LANES<=1.2, LENGTH<=40, PURPOSE<=6, TYPE<=6) [RHS<=4]` | #4109, #4146, #4161, #4204, #4235, #4247, #4325, #4334, #4348, #4353 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 4 | #4131 `LOCATION <- (CLEAR-G<=12, ERECTED<=6, ID<=1, LENGTH<=100, PURPOSE<=6, RIVER<=11) [RHS<=4]` | #4119, #4189, #4256, #4261, #4274, #4342 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 4 | #4179 `LOCATION <- (ERECTED<=10, LANES<=1.2, LENGTH<=90, PURPOSE<=6, RIVER<=1) [RHS<=4]` | #4134, #4135, #4136, #4229, #4285, #4318 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #4156 `LOCATION <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=110, PURPOSE<=6, REL-L<=0, RIVER<=12) [RHS<=4]` | #4157, #4180, #4181, #4217, #4287, #4303, #4314 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #4210 `LOCATION <- (CLEAR-G<=12, ERECTED<=5, LANES<=1.2, LENGTH<=70, PURPOSE<=6, TYPE<=6) [RHS<=4]` | #4165, #4198, #4331 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #4344 `LOCATION <- (CLEAR-G<=12, ERECTED<=1, LENGTH<=110, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #4187, #4265, #4345 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #4191 `LOCATION <- (ERECTED<=12, ID<=1, LENGTH<=120, PURPOSE<=6, RIVER<=1, T-OR-D<=12, TYPE<=6) [RHS<=4]` | #4200, #4273 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 4 | #4238 `LOCATION <- (ERECTED<=12, ID<=1, LENGTH<=120, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=4]` | #4301, #4343 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 3 | #4398 `LOCATION <- (CLEAR-G<=12, ERECTED<=6, ID<=1, LENGTH<=70, PURPOSE<=6, RIVER<=11) [RHS<=3]` | #4356, #4361, #4381, #4407, #4413, #4423, #4426, #4438, #4439, #4444, #4460, #4506 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 3 | #4371 `LOCATION <- (ERECTED<=0, LENGTH<=100, RIVER<=1) [RHS<=3]` | #4357, #4377, #4418, #4455 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 3 | #4535 `LOCATION <- (ERECTED<=0, LENGTH<=30) [RHS<=3]` | #4362, #4372, #4433, #4495 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 3 | #4369 `LOCATION <- (ERECTED<=3, LENGTH<=20, RIVER<=11) [RHS<=3]` | #4363, #4383, #4384, #4388, #4391, #4399, #4400, #4422, #4434, #4437, #4454, #4473, #4474, #4477, #4478, #4526, #4530 | condizione ridondante × 17 |
| RHS=LOCATION, soglia 3 | #4366 `LOCATION <- (CLEAR-G<=12, ERECTED<=0, LENGTH<=100, RIVER<=11) [RHS<=3]` | #4393, #4394, #4396, #4397, #4485, #4486, #4501 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #4461 `LOCATION <- (LENGTH<=0, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=3]` | #4368, #4404, #4471, #4507 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #4373 `LOCATION <- (ERECTED<=6, ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=1) [RHS<=3]` | #4378, #4389, #4435, #4494 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 3 | #4380 `LOCATION <- (ERECTED<=3, LENGTH<=30, PURPOSE<=6, RIVER<=11) [RHS<=3]` | #4420, #4440, #4450, #4459, #4469, #4489, #4520 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 3 | #4483 `LOCATION <- (CLEAR-G<=12, ERECTED<=6, ID<=1, LENGTH<=100, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=3]` | #4395, #4430, #4528 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 3 | #4402 `LOCATION <- (ERECTED<=3, LANES<=1.2, LENGTH<=40, PURPOSE<=6, TYPE<=6) [RHS<=3]` | #4443, #4475 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 3 | #4419 `LOCATION <- (ERECTED<=3, LANES<=1.2, LENGTH<=90, PURPOSE<=6, RIVER<=1) [RHS<=3]` | #4456, #4468 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #4431 `LOCATION <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=60, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=3]` | #4500 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 3 | #4432 `LOCATION <- (CLEAR-G<=12, ERECTED<=0, LENGTH<=70) [RHS<=3]` | #4451, #4490 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 3 | #4441 `LOCATION <- (CLEAR-G<=12, ERECTED<=3, LANES<=1.2, LENGTH<=90, PURPOSE<=6, RIVER<=11) [RHS<=3]` | #4499, #4521 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #4452 `LOCATION <- (CLEAR-G<=12, ERECTED<=3, LANES<=1.2, LENGTH<=70, PURPOSE<=6, TYPE<=6) [RHS<=3]` | #4505, #4524 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #4482 `LOCATION <- (CLEAR-G<=12, ERECTED<=5, ID<=1, LENGTH<=120, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=3]` | #4498 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 3 | #4496 `LOCATION <- (ERECTED<=3, LANES<=1.2, LENGTH<=100, PURPOSE<=6, REL-L<=1, RIVER<=1) [RHS<=3]` | #4529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #4555 `LOCATION <- (ERECTED<=3, LENGTH<=110, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=2]` | #4536, #4539, #4556, #4559, #4621, #4650, #4689 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #4570 `LOCATION <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=110, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=2]` | #4541, #4542, #4671, #4686 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 2 | #4616 `LOCATION <- (ERECTED<=0, ID<=1, LENGTH<=120, TYPE<=5) [RHS<=2]` | #4543, #4553, #4567, #4577, #4578, #4579, #4580, #4581, #4587, #4588, #4601, #4602, #4625, #4648, #4658, #4692, #4694, #4695, #4701, #4704, #4705, #4720 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #4605 `LOCATION <- (ERECTED<=3, LENGTH<=30, PURPOSE<=6, REL-L<=1) [RHS<=2]` | #4549, #4560, #4563, #4661, #4690 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 2 | #4551 `LOCATION <- (CLEAR-G<=12, ERECTED<=2, ID<=1, LENGTH<=60, PURPOSE<=6, T-OR-D<=12) [RHS<=2]` | #4575, #4615, #4619, #4631, #4644, #4664, #4680, #4721 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 2 | #4561 `LOCATION <- (ERECTED<=0, LENGTH<=100, TYPE<=5) [RHS<=2]` | #4638, #4668, #4669, #4712 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 2 | #4584 `LOCATION <- (ERECTED<=12, ID<=1, LENGTH<=120, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=2]` | #4709 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 2 | #4590 `LOCATION <- (CLEAR-G<=12, ERECTED<=5, ID<=1, LENGTH<=120, PURPOSE<=6, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=2]` | #4622, #4703 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 2 | #4591 `LOCATION <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=1, RIVER<=12, SPAN<=5) [RHS<=2]` | #4612, #4623 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #4592 `LOCATION <- (ERECTED<=3, LENGTH<=90, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=2]` | #4628, #4629, #4639, #4651, #4675, #4678, #4706, #4717 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #4596 `LOCATION <- (ERECTED<=3, LENGTH<=30, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4593, #4594, #4606, #4630, #4716, #4719 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #4711 `LOCATION <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=60, PURPOSE<=6, REL-L<=1) [RHS<=2]` | #4613, #4634, #4656, #4670, #4685, #4713 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 2 | #4642 `LOCATION <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4632, #4643, #4657, #4673, #4700, #4710 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 1 | #4722 `LOCATION <- (CLEAR-G<=12, ERECTED<=0, LENGTH<=100, TYPE<=5) [RHS<=1]` | #4729, #4740, #4751, #4755, #4757, #4771, #4772, #4773 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 1 | #4723 `LOCATION <- (CLEAR-G<=12, ERECTED<=0, LENGTH<=70, TYPE<=6) [RHS<=1]` | #4787, #4792 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 1 | #4727 `LOCATION <- (CLEAR-G<=12, ERECTED<=0, LENGTH<=120, REL-L<=0) [RHS<=1]` | #4724, #4728, #4730, #4731, #4737, #4738, #4739, #4741, #4743, #4756, #4764, #4785, #4788 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 1 | #4747 `LOCATION <- (ERECTED<=0, LENGTH<=70, TYPE<=5) [RHS<=1]` | #4725, #4726, #4732, #4733, #4742, #4748, #4754, #4759, #4762, #4767, #4774, #4775, #4776, #4777, #4778, #4783, #4795 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 1 | #4758 `LOCATION <- (ERECTED<=0, LENGTH<=30, REL-L<=1) [RHS<=1]` | #4734, #4744, #4745, #4746, #4750, #4753, #4761, #4763, #4768, #4781, #4782, #4784, #4789, #4790 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 1 | #4791 `LOCATION <- (CLEAR-G<=12, ERECTED<=0, LENGTH<=70, T-OR-D<=12) [RHS<=1]` | #4752, #4766, #4794 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 1 | #4786 `LOCATION <- (CLEAR-G<=12, ERECTED<=0, LENGTH<=100, REL-L<=12, TYPE<=6) [RHS<=1]` | #4765, #4779, #4793, #4797 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 0 | #4823 `LOCATION <- (CLEAR-G<=12, ERECTED<=0, ID<=1, LENGTH<=70) [RHS<=0]` | #4801 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 0 | #4807 `LOCATION <- (CLEAR-G<=12, ERECTED<=0, ID<=1, LENGTH<=120, REL-L<=12) [RHS<=0]` | #4802, #4803, #4808, #4809, #4817, #4821, #4822, #4828 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 0 | #4829 `LOCATION <- (CLEAR-G<=12, ERECTED<=0, ID<=1, LENGTH<=120, TYPE<=5) [RHS<=0]` | #4804, #4811, #4818 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 8 | #4839 `PURPOSE <- (T-OR-D<=12) [RHS<=8]` | #4840, #4843, #4844, #4845, #4847, #4848 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 7 | #4850 `PURPOSE <- (ERECTED<=6, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=7]` | #4891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4851 `PURPOSE <- (ERECTED<=3, REL-L<=0, RIVER<=11, SPAN<=12) [RHS<=7]` | #4988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4853 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #4888 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4855 `PURPOSE <- (LANES<=1.2, LENGTH<=40, SPAN<=5, TYPE<=5) [RHS<=7]` | #4862 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4887 `PURPOSE <- (ERECTED<=12, LENGTH<=120, TYPE<=3) [RHS<=7]` | #4856 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4895 `PURPOSE <- (ERECTED<=3, RIVER<=11, SPAN<=12, TYPE<=7) [RHS<=7]` | #4858, #4922, #4962 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5014 `PURPOSE <- (ERECTED<=6, LOCATION<=12, SPAN<=3) [RHS<=7]` | #4859, #4945, #4964, #5012 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #4960 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, LOCATION<=9) [RHS<=7]` | #4861, #4958, #4985 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #4863 `PURPOSE <- (ERECTED<=3, LENGTH<=120, SPAN<=5) [RHS<=7]` | #4946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4864 `PURPOSE <- (ERECTED<=6, LENGTH<=40, SPAN<=5) [RHS<=7]` | #4886, #4893, #4944, #4980, #4997 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4865 `PURPOSE <- (ERECTED<=6, LENGTH<=120, SPAN<=3) [RHS<=7]` | #4986 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4872 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #4873, #5006 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4874 `PURPOSE <- (ERECTED<=4, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #4931 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4996 `PURPOSE <- (ERECTED<=2, ID<=1, RIVER<=11) [RHS<=7]` | #4877, #4936 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4879 `PURPOSE <- (ERECTED<=4, LOCATION<=9, MATERIAL<=2, RIVER<=11) [RHS<=7]` | #4890, #4907 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4880 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=12, REL-L<=0, SPAN<=12) [RHS<=7]` | #5027 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4885 `PURPOSE <- (ERECTED<=3, LENGTH<=120, TYPE<=7) [RHS<=7]` | #4989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4889 `PURPOSE <- (ERECTED<=3, ID<=1, LENGTH<=120) [RHS<=7]` | #4981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4899 `PURPOSE <- (LENGTH<=90, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #4904, #4949 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4903 `PURPOSE <- (ERECTED<=3, LOCATION<=12, T-OR-D<=12, TYPE<=7) [RHS<=7]` | #4902, #4967 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5023 `PURPOSE <- (ERECTED<=4, RIVER<=11, SPAN<=5) [RHS<=7]` | #4909 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4911 `PURPOSE <- (ERECTED<=3, MATERIAL<=4, RIVER<=11, SPAN<=12) [RHS<=7]` | #4963, #4998, #4999 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4914 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, LOCATION<=9, RIVER<=11) [RHS<=7]` | #4929 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4915 `PURPOSE <- (ERECTED<=2, RIVER<=11, TYPE<=7) [RHS<=7]` | #4925 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5013 `PURPOSE <- (ERECTED<=4, LOCATION<=12, SPAN<=5) [RHS<=7]` | #4916 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4942 `PURPOSE <- (CLEAR-G<=12, ERECTED<=1) [RHS<=7]` | #4920, #5020 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #4921 `PURPOSE <- (ERECTED<=4, RIVER<=11, T-OR-D<=12, TYPE<=5) [RHS<=7]` | #5003 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4923 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #5009 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4939 `PURPOSE <- (ERECTED<=4, ID<=1, LOCATION<=9, TYPE<=5) [RHS<=7]` | #4926, #4941 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4927 `PURPOSE <- (CLEAR-G<=12, ERECTED<=2, ID<=1, LOCATION<=12) [RHS<=7]` | #4940 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4938 `PURPOSE <- (ERECTED<=12, ID<=1, LENGTH<=120, TYPE<=3) [RHS<=7]` | #4930 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4935 `PURPOSE <- (ERECTED<=4, ID<=1, RIVER<=11, SPAN<=5) [RHS<=7]` | #4971 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4947 `PURPOSE <- (LENGTH<=20, MATERIAL<=2, RIVER<=11) [RHS<=7]` | #5025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4952 `PURPOSE <- (ERECTED<=4, LOCATION<=9, RIVER<=11, TYPE<=5) [RHS<=7]` | #4953 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4957 `PURPOSE <- (ERECTED<=2, MATERIAL<=4, RIVER<=11) [RHS<=7]` | #4954 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4961 `PURPOSE <- (CLEAR-G<=12, ERECTED<=6, RIVER<=11, SPAN<=5) [RHS<=7]` | #5010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4968 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #4969, #4970 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #5008 `PURPOSE <- (LENGTH<=40, REL-L<=1, TYPE<=4) [RHS<=7]` | #4972 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4973 `PURPOSE <- (CLEAR-G<=12, LENGTH<=20, REL-L<=12, TYPE<=5) [RHS<=7]` | #4992 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4978 `PURPOSE <- (ERECTED<=3, LOCATION<=9, TYPE<=7) [RHS<=7]` | #4975, #4976 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #4983 `PURPOSE <- (ID<=1, LENGTH<=40, MATERIAL<=2) [RHS<=7]` | #4987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4993 `PURPOSE <- (ERECTED<=6, ID<=1, LOCATION<=9, SPAN<=5) [RHS<=7]` | #4994, #4995 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #5029 `PURPOSE <- (ERECTED<=1, LENGTH<=120) [RHS<=7]` | #5004, #5030 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #5052 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, T-OR-D<=12, TYPE<=6) [RHS<=6]` | #5035, #5039, #5040, #5045, #5046, #5047, #5063, #5070 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #5053 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=2, MATERIAL<=4, TYPE<=7) [RHS<=6]` | #5038, #5054, #5056, #5057, #5058, #5062, #5068 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 4 | #5073 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #5075, #5079, #5082, #5086, #5089, #5095, #5099, #5103 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #5074 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #5077, #5081, #5085, #5088, #5091, #5093, #5098, #5100 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #5083 `PURPOSE <- (ERECTED<=1, ID<=1, LOCATION<=4, MATERIAL<=4, TYPE<=7) [RHS<=4]` | #5097 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 4 | #5084 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #5092, #5101 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #5153 `PURPOSE <- (ERECTED<=0, MATERIAL<=4, RIVER<=12, TYPE<=4) [RHS<=0]` | #5110 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #5144 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #5111, #5118, #5121, #5123, #5147, #5163, #5170, #5186, #5192, #5210, #5211, #5212, #5224, #5226, #5242, #5282, #5295, #5319, #5346, #5370, #5374, #5406, #5410, #5413, #5415, #5441, #5443, #5444, #5445, #5448, #5450, #5465, #5475, #5476, #5483, #5500, #5507, #5513, #5514, #5535, #5536, #5581, #5600, #5604, #5613, #5619, #5621, #5622, #5641, #5656, #5734, #5736, #5762, #5797, #5816, #5841 | condizione ridondante × 54; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5345 `PURPOSE <- (ERECTED<=2, LOCATION<=5, REL-L<=0, SPAN<=3, T-OR-D<=12) [RHS<=0]` | #5112, #5120, #5122, #5165, #5201, #5223, #5225, #5227, #5268, #5281, #5290, #5296, #5347, #5371, #5404, #5408, #5412, #5414, #5416, #5442, #5447, #5449, #5464, #5482, #5512, #5529, #5566, #5584, #5601, #5611, #5654, #5701, #5788 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #5113 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=120, LOCATION<=4) [RHS<=0]` | #5124, #5243, #5261, #5264, #5328, #5332, #5364, #5376, #5459, #5572, #5577, #5596, #5618, #5673, #5687, #5712, #5718, #5719, #5793, #5801, #5833, #5834 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=PURPOSE, soglia 0 | #5155 `PURPOSE <- (ERECTED<=2, ID<=1, LANES<=1.2, LOCATION<=4, MATERIAL<=2) [RHS<=0]` | #5115, #5116, #5157, #5171, #5231, #5233, #5234, #5235, #5236, #5237, #5306, #5307, #5308, #5384, #5385, #5386, #5473, #5494, #5495, #5496, #5523, #5524, #5525, #5526, #5627, #5629, #5630, #5635, #5636, #5637, #5638, #5646, #5692, #5764, #5774, #5777, #5778 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5132 `PURPOSE <- (ERECTED<=12, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #5125, #5176, #5185, #5193, #5198, #5206, #5215, #5216, #5217, #5218, #5220, #5221, #5249, #5262, #5270, #5271, #5272, #5309, #5312, #5314, #5326, #5333, #5338, #5349, #5350, #5354, #5355, #5356, #5357, #5360, #5366, #5367, #5380, #5381, #5382, #5383, #5388, #5398, #5420, #5421, #5423, #5424, #5425, #5427, #5430, #5431, #5432, #5466, #5488, #5489, #5490, #5540, #5541, #5549, #5563, #5564, #5568, #5574, #5580, #5582, #5597, #5599, #5609, #5617, #5625, #5631, #5633, #5639, #5650, #5651, #5663, #5664, #5674, #5675, #5676, #5681, #5682, #5684, #5695, #5703, #5705, #5707, #5709, #5713, #5720, #5723, #5724, #5726, #5727, #5729, #5730, #5754, #5757, #5769, #5782, #5783, #5791, #5815, #5824, #5825, #5826, #5827, #5832, #5836, #5837 | condizione ridondante × 79; a parità di distanza, si tiene la prima nell'ordine del file × 26 |
| RHS=PURPOSE, soglia 0 | #5130 `PURPOSE <- (LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=0]` | #5520 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5131 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=12, TYPE<=5) [RHS<=0]` | #5154, #5375, #5468 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5133 `PURPOSE <- (ERECTED<=0, LANES<=1.2, REL-L<=0, T-OR-D<=12) [RHS<=0]` | #5136, #5402, #5467, #5528, #5739 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #5278 `PURPOSE <- (LANES<=0.9, LENGTH<=20, REL-L<=0, T-OR-D<=12, TYPE<=7) [RHS<=0]` | #5142, #5283, #5302, #5303, #5359, #5470, #5485, #5508, #5532, #5732, #5748, #5766, #5767, #5789, #5790 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 0 | #5146 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #5149, #5172, #5200, #5700, #5735, #5760, #5763, #5796, #5798, #5817, #5842 | condizione ridondante × 11 |
| RHS=PURPOSE, soglia 0 | #5156 `PURPOSE <- (ERECTED<=1, ID<=1, LANES<=1.2, LOCATION<=4, MATERIAL<=4) [RHS<=0]` | #5148 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #5499 `PURPOSE <- (ERECTED<=12, ID<=1, LANES<=1.2, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #5151, #5228, #5229, #5238, #5433, #5516, #5521, #5522, #5527, #5775, #5776, #5779 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #5387 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=9, T-OR-D<=12) [RHS<=0]` | #5164, #5689 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #5351 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, REL-L<=1, TYPE<=7) [RHS<=0]` | #5167, #5352, #5396, #5518, #5569 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #5623 `PURPOSE <- (ERECTED<=11, LOCATION<=1, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #5230, #5318, #5325, #5493, #5498, #5501, #5517, #5555, #5628, #5655, #5661, #5805, #5809, #5810 | condizione ridondante × 14 |
| RHS=PURPOSE, soglia 0 | #5256 `PURPOSE <- (CLEAR-G<=12, LANES<=0.9, LOCATION<=0, REL-L<=12) [RHS<=0]` | #5552, #5562 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5363 `PURPOSE <- (ID<=1, LENGTH<=10, LOCATION<=12, MATERIAL<=2) [RHS<=0]` | #5287, #5305, #5378, #5486, #5531, #5539, #5573, #5711, #5717, #5731, #5733 | condizione ridondante × 11 |
| RHS=PURPOSE, soglia 0 | #5313 `PURPOSE <- (LANES<=0.9, LOCATION<=0, T-OR-D<=12, TYPE<=7) [RHS<=0]` | #5379, #5787 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5550 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #5469, #5509, #5510, #5511, #5551, #5708, #5765 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=PURPOSE, soglia 0 | #5670 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, SPAN<=5, TYPE<=7) [RHS<=0]` | #5753, #5831 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 1 | #6220 `LANES <- (CLEAR-G<=12, ERECTED<=4, LENGTH<=70, LOCATION<=10) [RHS<=1]` | #6221, #6435, #6492, #6493, #6494 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #7317 `LANES <- (CLEAR-G<=12, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #6535, #6582, #6613, #6614, #6639, #6640, #6835, #7114, #7232, #7262, #7408, #7418, #7462, #7577 | condizione ridondante × 14 |
| RHS=LANES, soglia 0 | #6597 `LANES <- (CLEAR-G<=12, ERECTED<=7, LENGTH<=70, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=0]` | #6598, #6975, #7064, #7299, #7314, #7315 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #6635 `LANES <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #6724, #6963, #7026 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #6755 `LANES <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=30, LOCATION<=12) [RHS<=0]` | #6756, #7117 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7734 `CLEAR-G <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #7758, #7759, #7769, #7780, #7790, #7793, #7798, #7805, #7823, #7846, #7878, #7896, #7901, #7903, #7906, #7912, #7931, #7970, #7981, #8003, #8028, #8047, #8059, #8081, #8089, #8186, #8203, #8232, #8239, #8290, #8299, #8399 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #7735 `CLEAR-G <- (LENGTH<=0, LOCATION<=12, MATERIAL<=4, TYPE<=7) [RHS<=0]` | #7847, #7979 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #7737 `CLEAR-G <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #8185 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #7738 `CLEAR-G <- (LENGTH<=10, LOCATION<=7, MATERIAL<=4, TYPE<=7) [RHS<=0]` | #7796, #7848, #7925, #8253, #8310 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8111 `CLEAR-G <- (LENGTH<=10, LOCATION<=7, MATERIAL<=2) [RHS<=0]` | #7739, #7797, #7799, #7820, #7849, #7961, #7994, #8055, #8234, #8250, #8265, #8303 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7751 `CLEAR-G <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=0]` | #7740, #7766, #7776, #7891, #7894, #7917, #7920, #7993, #8009, #8027, #8069, #8072, #8113, #8130, #8266, #8384 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7928 `CLEAR-G <- (ID<=1, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #7743, #7744, #7745, #7779, #7781, #7794, #7795, #7810, #7836, #7858, #7859, #7860, #7862, #7882, #7898, #7907, #7910, #7929, #7941, #7942, #7945, #7948, #7954, #7955, #7960, #7975, #7987, #8037, #8038, #8054, #8065, #8080, #8101, #8102, #8103, #8116, #8128, #8138, #8142, #8143, #8151, #8182, #8189, #8190, #8191, #8210, #8229, #8238, #8304, #8305, #8308, #8313, #8362, #8369, #8391, #8414 | condizione ridondante × 49; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=CLEAR-G, soglia 0 | #8282 `CLEAR-G <- (ID<=1, LANES<=1.2, LOCATION<=1, REL-L<=0) [RHS<=0]` | #7747, #8240 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #7818 `CLEAR-G <- (ERECTED<=3, ID<=1, LANES<=1.2, LOCATION<=1) [RHS<=0]` | #7760, #7897, #8024, #8127, #8261, #8276, #8283 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7763 `CLEAR-G <- (ERECTED<=7, LENGTH<=50, RIVER<=1) [RHS<=0]` | #7764, #7765, #7775, #7816, #7817, #7833, #7834, #7842, #7843, #7845, #7869, #7870, #7871, #7873, #7880, #7881, #7924, #7949, #8005, #8006, #8016, #8017, #8019, #8021, #8052, #8094, #8095, #8096, #8097, #8098, #8121, #8165, #8168, #8169, #8170, #8171, #8192, #8193, #8194, #8215, #8277, #8278, #8279, #8280, #8281, #8287, #8410, #8422 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=CLEAR-G, soglia 0 | #7768 `CLEAR-G <- (LANES<=1.2, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #7770, #7771, #7772, #7791, #7801, #7807, #7808, #7809, #7864, #7876, #7932, #7936, #7977, #7978, #8045, #8046, #8078, #8087, #8088, #8220, #8221, #8262, #8263, #8315 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7777 `CLEAR-G <- (LENGTH<=20, RIVER<=11, SPAN<=3, T-OR-D<=12, TYPE<=7) [RHS<=0]` | #7921, #8033, #8071, #8145 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #7965 `CLEAR-G <- (LENGTH<=40, MATERIAL<=4, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=0]` | #7778, #7964, #8177, #8380 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7782 `CLEAR-G <- (ERECTED<=12, LENGTH<=70, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #7783, #7784, #7785, #7788, #7815, #7844, #7950, #7951, #8001, #8051, #8067, #8122, #8123, #8146, #8163, #8167, #8198, #8213, #8214, #8295, #8413 | a parità di distanza, si tiene la prima nell'ordine del file × 17; condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #7996 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #7786 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #7806 `CLEAR-G <- (LANES<=1.2, LENGTH<=0, MATERIAL<=4) [RHS<=0]` | #7863 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #7879 `CLEAR-G <- (LENGTH<=40, LOCATION<=12, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #7812, #7824, #7826, #7828, #7865, #7900, #7902, #7905, #7908, #7922, #7937, #7974, #7982, #8004, #8030, #8048, #8106, #8195, #8204, #8233, #8249, #8256, #8284, #8286, #8291, #8297, #8309, #8311, #8316, #8388, #8396 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #7822 `CLEAR-G <- (LENGTH<=20, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=0]` | #7813, #7904, #7973, #8104, #8105, #8117, #8269, #8319, #8320 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8112 `CLEAR-G <- (LENGTH<=0, LOCATION<=12, MATERIAL<=2) [RHS<=0]` | #7821, #7991, #8010, #8114, #8176, #8247, #8251, #8361 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7829 `CLEAR-G <- (LANES<=1.2, LENGTH<=40, MATERIAL<=4, T-OR-D<=12, TYPE<=6) [RHS<=0]` | #8289, #8306, #8307 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #8014 `CLEAR-G <- (ERECTED<=7, LENGTH<=80, LOCATION<=1) [RHS<=0]` | #7867, #7872, #7899, #7911, #7956, #7990, #7998, #8050, #8068, #8119, #8363 | condizione ridondante × 11 |
| RHS=CLEAR-G, soglia 0 | #8129 `CLEAR-G <- (LENGTH<=70, LOCATION<=12, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #7895, #7938, #8148, #8296, #8348, #8383 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #8063 `CLEAR-G <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #7934, #7935, #7980, #8079, #8425, #8426 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #7958 `CLEAR-G <- (LANES<=1.2, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #7976, #8374 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #7971 `CLEAR-G <- (LENGTH<=30, MATERIAL<=4, RIVER<=11, T-OR-D<=12, TYPE<=7) [RHS<=0]` | #8187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8084 `CLEAR-G <- (LENGTH<=70, LOCATION<=12, REL-L<=0, TYPE<=4) [RHS<=0]` | #7992, #8025, #8026, #8041, #8049, #8056, #8057, #8075, #8076, #8082, #8162, #8166, #8175, #8222, #8223, #8226, #8227, #8231, #8264, #8271, #8273, #8274, #8288, #8349, #8350, #8356, #8387, #8398 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #8008 `CLEAR-G <- (LENGTH<=30, LOCATION<=12, MATERIAL<=2, T-OR-D<=12) [RHS<=0]` | #8207, #8208, #8211, #8212, #8246, #8359 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #8029 `CLEAR-G <- (ERECTED<=12, LENGTH<=0, PURPOSE<=6) [RHS<=0]` | #8131, #8336, #8411 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8134 `CLEAR-G <- (ERECTED<=12, LANES<=1.2, LOCATION<=1, TYPE<=5) [RHS<=0]` | #8064, #8188, #8224, #8408 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8431 `CLEAR-G <- (ERECTED<=11, LENGTH<=0) [RHS<=0]` | #8164, #8245, #8337, #8412 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #8183 `CLEAR-G <- (LANES<=1.2, LOCATION<=1, REL-L<=12, SPAN<=5, TYPE<=4) [RHS<=0]` | #8184, #8343 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #8216 `CLEAR-G <- (LANES<=1.2, LENGTH<=70, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=12) [RHS<=0]` | #8217, #8259 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #8228 `CLEAR-G <- (LANES<=1.2, LOCATION<=1, PURPOSE<=6, REL-L<=12, TYPE<=3) [RHS<=0]` | #8358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8424 `CLEAR-G <- (LANES<=0.9, LENGTH<=10, LOCATION<=4, TYPE<=7) [RHS<=0]` | #8248, #8285, #8317, #8321, #8323 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #8301 `CLEAR-G <- (LANES<=1.2, LENGTH<=10, MATERIAL<=4, RIVER<=11) [RHS<=0]` | #8298 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8703 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #8434, #8454, #8456, #8595, #8776, #8845, #8993, #8994, #9079 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8451 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #8435, #8494, #8594, #8642, #8965, #8967, #9060 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #8586 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=9, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=0]` | #8436, #8438, #8442, #8791 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8437 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=12, PURPOSE<=6, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #8539, #8973, #9033 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8440 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=11, SPAN<=5) [RHS<=0]` | #8468, #8558, #8628, #8663, #8787, #8839, #9011, #9089 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #8441 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #9086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8448 `T-OR-D <- (LANES<=1.2, LENGTH<=20, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=0]` | #8757 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8457 `T-OR-D <- (LANES<=1.2, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #8449, #8600, #8970 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8524 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #8450, #8740 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8452 `T-OR-D <- (LENGTH<=0, LOCATION<=12, TYPE<=5) [RHS<=0]` | #8690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8453 `T-OR-D <- (LENGTH<=10, LOCATION<=5, TYPE<=5) [RHS<=0]` | #8538, #8640, #9061 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8455 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=9, PURPOSE<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #8684, #8814, #8846 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #9007 `T-OR-D <- (ERECTED<=3, LENGTH<=120, REL-L<=1) [RHS<=0]` | #8458, #8552, #8677, #8761, #8808 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #8542 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=6, SPAN<=12) [RHS<=0]` | #8459, #8482, #8516, #8520, #8526, #8560, #8664, #8714, #8788, #8811, #8947, #8959, #8983, #8985 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8567 `T-OR-D <- (ERECTED<=7, ID<=1, LENGTH<=70, TYPE<=5) [RHS<=0]` | #8460, #8461, #8568, #8701, #8715, #8797, #8968 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8939 `T-OR-D <- (ERECTED<=12, LENGTH<=120, RIVER<=1, TYPE<=5) [RHS<=0]` | #8462, #8652, #8775, #8936, #8937, #8951 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=T-OR-D, soglia 0 | #9009 `T-OR-D <- (ERECTED<=7, LENGTH<=70, REL-L<=0) [RHS<=0]` | #8463, #8668, #8727, #8790, #8925 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #8671 `T-OR-D <- (ERECTED<=12, LENGTH<=50, REL-L<=1, RIVER<=11) [RHS<=0]` | #8464, #8465, #8569, #8733, #9022, #9080 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8581 `T-OR-D <- (ERECTED<=11, LENGTH<=50, LOCATION<=12, TYPE<=6) [RHS<=0]` | #8466, #8722, #9052 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8467 `T-OR-D <- (ERECTED<=12, LENGTH<=20, RIVER<=11) [RHS<=0]` | #8554, #8725, #9028 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8469 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=3, REL-L<=1, SPAN<=5) [RHS<=0]` | #8563, #8616, #8686, #8934, #9002 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #8477 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=10, PURPOSE<=6, RIVER<=12, SPAN<=12, TYPE<=4) [RHS<=0]` | #8596, #9040 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8478 `T-OR-D <- (ID<=1, LANES<=1.2, PURPOSE<=6, REL-L<=1, RIVER<=11, SPAN<=12, TYPE<=4) [RHS<=0]` | #8894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8659 `T-OR-D <- (ERECTED<=12, ID<=1, REL-L<=0, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=0]` | #8479, #8687, #8823, #8824, #9003, #9004 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #9041 `T-OR-D <- (LENGTH<=10, LOCATION<=7, MATERIAL<=4, PURPOSE<=6) [RHS<=0]` | #8481, #8638, #8685, #8748, #8854 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #8486 `T-OR-D <- (ID<=2, LANES<=1.2, LENGTH<=120, RIVER<=11, TYPE<=5) [RHS<=0]` | #8483, #8501 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8562 `T-OR-D <- (LENGTH<=40, LOCATION<=7, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #8484, #8502, #8585, #8655, #8770, #8804, #8847, #8881, #8882, #8999, #9000, #9001 | condizione ridondante × 10; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8485 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=120, RIVER<=12, TYPE<=4) [RHS<=0]` | #8627, #8719, #8766, #8923 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8769 `T-OR-D <- (LANES<=1.2, LENGTH<=50, RIVER<=12, TYPE<=4) [RHS<=0]` | #8487, #8767, #8918 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9084 `T-OR-D <- (CLEAR-G<=12, LENGTH<=10, TYPE<=5) [RHS<=0]` | #8488, #8625, #8704, #8754, #8765, #8771, #8840, #8919, #8988, #9044, #9083 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=T-OR-D, soglia 0 | #8492 `T-OR-D <- (ERECTED<=9, ID<=1, LANES<=1.2, LENGTH<=120) [RHS<=0]` | #8514, #8737, #8762, #9016 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8493 `T-OR-D <- (ERECTED<=12, ID<=1, LANES<=1.2, LENGTH<=40) [RHS<=0]` | #8570, #8630, #8702, #8807, #8816, #9029 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8495 `T-OR-D <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=12, TYPE<=5) [RHS<=0]` | #8605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8496 `T-OR-D <- (ID<=2, LENGTH<=30, SPAN<=5, TYPE<=4) [RHS<=0]` | #8796 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8961 `T-OR-D <- (ERECTED<=2, LOCATION<=3, SPAN<=12, TYPE<=5) [RHS<=0]` | #8500, #8525, #8528, #8618, #8913, #8948, #8984 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #8945 `T-OR-D <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=80, LOCATION<=4, TYPE<=6) [RHS<=0]` | #8503, #8548 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8504 `T-OR-D <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=120, SPAN<=5) [RHS<=0]` | #8992 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8506 `T-OR-D <- (ERECTED<=12, ID<=1, LENGTH<=120, LOCATION<=12, TYPE<=5) [RHS<=0]` | #8633, #8778, #8924 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8576 `T-OR-D <- (ERECTED<=11, LENGTH<=70, LOCATION<=12, TYPE<=5) [RHS<=0]` | #8507, #8578, #8833, #8950 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8513 `T-OR-D <- (CLEAR-G<=12, LENGTH<=40, LOCATION<=5, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #8869 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8535 `T-OR-D <- (ERECTED<=11, LENGTH<=30, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #8519, #8603, #8736, #8830, #8874, #8953, #9054, #9095, #9096 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8960 `T-OR-D <- (ERECTED<=3, LOCATION<=7, SPAN<=5, TYPE<=4) [RHS<=0]` | #8521, #8864, #8865, #8884, #9076 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #8741 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=12, REL-L<=1) [RHS<=0]` | #8522, #8912 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8739 `T-OR-D <- (LANES<=1.2, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #8523, #8694, #8827 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8682 `T-OR-D <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=80, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #8529, #8969, #9014 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8531 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=0) [RHS<=0]` | #8676, #8987, #9081 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8541 `T-OR-D <- (CLEAR-G<=12, LENGTH<=30, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #8532, #8599, #8601, #8801, #8931, #8986, #9045 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8540 `T-OR-D <- (CLEAR-G<=12, LENGTH<=20, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8708, #8710, #8916, #8932 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8545 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #8623, #8863 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8546 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=12, SPAN<=3, TYPE<=4) [RHS<=0]` | #8831, #8868 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8549 `T-OR-D <- (ERECTED<=7, LENGTH<=80, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8615, #8732, #8819 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8724 `T-OR-D <- (LENGTH<=10, LOCATION<=4, SPAN<=5) [RHS<=0]` | #8551, #8820 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #9008 `T-OR-D <- (ERECTED<=4, LENGTH<=80, REL-L<=1) [RHS<=0]` | #8553, #8555, #8641, #8662, #8707, #8844, #8883, #8910, #8922 | condizione ridondante × 9 |
| RHS=T-OR-D, soglia 0 | #8556 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=12, REL-L<=0) [RHS<=0]` | #8643, #8843 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8557 `T-OR-D <- (ERECTED<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=0]` | #8658, #8667, #8822, #8848, #8861, #8870 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #8689 `T-OR-D <- (LENGTH<=40, RIVER<=1, TYPE<=4) [RHS<=0]` | #8559, #8842, #8990 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8783 `T-OR-D <- (ERECTED<=12, LENGTH<=20, TYPE<=4) [RHS<=0]` | #8566, #8635, #8636, #8784, #8938 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8572 `T-OR-D <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=40) [RHS<=0]` | #8610, #8660, #8735, #8838 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8574 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=10, TYPE<=5) [RHS<=0]` | #8577, #8949 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8575 `T-OR-D <- (ERECTED<=9, LENGTH<=120, LOCATION<=12, TYPE<=5) [RHS<=0]` | #8832, #8940 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #9006 `T-OR-D <- (ERECTED<=12, LENGTH<=30, REL-L<=1) [RHS<=0]` | #8579, #8952, #9068 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8580 `T-OR-D <- (ERECTED<=5, LENGTH<=120, LOCATION<=12, TYPE<=6) [RHS<=0]` | #8612, #8926 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8768 `T-OR-D <- (LANES<=1.2, LENGTH<=120, RIVER<=1, TYPE<=5) [RHS<=0]` | #8583, #8584, #8943 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8841 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=12, TYPE<=5) [RHS<=0]` | #8592, #8631, #8632, #8654, #8700, #8825, #8852, #9069 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8785 `T-OR-D <- (CLEAR-G<=12, ID<=1, LENGTH<=40, LOCATION<=12) [RHS<=0]` | #8593, #8866, #8989, #9067 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8849 `T-OR-D <- (ERECTED<=12, ID<=1, LENGTH<=120, LOCATION<=4) [RHS<=0]` | #8598, #8873, #9055 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8604 `T-OR-D <- (LENGTH<=40, LOCATION<=0) [RHS<=0]` | #8606 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8607 `T-OR-D <- (CLEAR-G<=12, LENGTH<=40, LOCATION<=2, PURPOSE<=6) [RHS<=0]` | #8639, #8829 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9087 `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #8608, #8867, #9077 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8609 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=120, RIVER<=11) [RHS<=0]` | #8626, #8661, #8717, #8837, #9088 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8611 `T-OR-D <- (LENGTH<=40, LOCATION<=12, SPAN<=5, TYPE<=4) [RHS<=0]` | #8966 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8674 `T-OR-D <- (ERECTED<=5, LENGTH<=120, REL-L<=1, RIVER<=11) [RHS<=0]` | #8613, #8614, #8696, #8927, #8928 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #8617 `T-OR-D <- (ERECTED<=0, ID<=1, SPAN<=12, TYPE<=4) [RHS<=0]` | #8803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8620 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=3, PURPOSE<=5, REL-L<=1) [RHS<=0]` | #8891, #9032 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8629 `T-OR-D <- (ERECTED<=12, ID<=2, LENGTH<=120, REL-L<=0, RIVER<=11) [RHS<=0]` | #8749, #9020 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8716 `T-OR-D <- (ERECTED<=12, ID<=1, LENGTH<=50, RIVER<=11) [RHS<=0]` | #8634, #8851, #9103 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9062 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=4) [RHS<=0]` | #8644 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8645 `T-OR-D <- (ERECTED<=2, ID<=1, LANES<=1.2, RIVER<=11, SPAN<=12, TYPE<=4) [RHS<=0]` | #8779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8955 `T-OR-D <- (ID<=1, LENGTH<=40, PURPOSE<=7, RIVER<=11) [RHS<=0]` | #8650, #8651 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8656 `T-OR-D <- (ID<=2, LENGTH<=40, PURPOSE<=6, RIVER<=12, TYPE<=4) [RHS<=0]` | #8721, #8806, #8828, #8982, #9085 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8920 `T-OR-D <- (LANES<=1.2, LENGTH<=120, REL-L<=1, TYPE<=4) [RHS<=0]` | #8657, #8889, #8914 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8669 `T-OR-D <- (ERECTED<=9, LENGTH<=120, REL-L<=0, RIVER<=11) [RHS<=0]` | #8795, #9066 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8670 `T-OR-D <- (ERECTED<=12, LENGTH<=70, REL-L<=0, RIVER<=12) [RHS<=0]` | #8673 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9010 `T-OR-D <- (ERECTED<=7, LENGTH<=50, REL-L<=1) [RHS<=0]` | #8672, #8675, #9021, #9101 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8944 `T-OR-D <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, LOCATION<=12, TYPE<=5) [RHS<=0]` | #8678, #8679 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8871 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=8, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #8695, #8876, #9098 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8698 `T-OR-D <- (ERECTED<=7, ID<=1, LENGTH<=120, SPAN<=5) [RHS<=0]` | #8763, #8809 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8810 `T-OR-D <- (ERECTED<=7, ID<=1, LENGTH<=70, REL-L<=0) [RHS<=0]` | #8699, #8878, #8879, #8978, #9005, #9015 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8706 `T-OR-D <- (LANES<=1.2, LENGTH<=10, LOCATION<=4) [RHS<=0]` | #9059 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8805 `T-OR-D <- (LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=0]` | #8720, #8880 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #9053 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=50, SPAN<=5) [RHS<=0]` | #8723, #8747 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8738 `T-OR-D <- (ERECTED<=12, ID<=1, LENGTH<=100, LOCATION<=12, SPAN<=5) [RHS<=0]` | #8764 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8905 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=3, SPAN<=5, TYPE<=6) [RHS<=0]` | #8742, #9072 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8929 `T-OR-D <- (LANES<=1.2, LENGTH<=70, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=0]` | #8743 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8756 `T-OR-D <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=4, SPAN<=5) [RHS<=0]` | #8821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8859 `T-OR-D <- (LANES<=1.2, LENGTH<=40, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8758, #8860, #8956 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8941 `T-OR-D <- (ERECTED<=5, LENGTH<=120, RIVER<=11, TYPE<=6) [RHS<=0]` | #8773 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8942 `T-OR-D <- (ERECTED<=12, LENGTH<=50, RIVER<=11, TYPE<=6) [RHS<=0]` | #8774 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8780 `T-OR-D <- (ERECTED<=1, LENGTH<=120, TYPE<=6) [RHS<=0]` | #9034 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8781 `T-OR-D <- (ERECTED<=5, LENGTH<=30, TYPE<=5) [RHS<=0]` | #8908 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8782 `T-OR-D <- (ERECTED<=3, LENGTH<=120, TYPE<=5) [RHS<=0]` | #9064 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8802 `T-OR-D <- (ERECTED<=1, ID<=1, LENGTH<=120) [RHS<=0]` | #9071 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8815 `T-OR-D <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, SPAN<=12) [RHS<=0]` | #8853, #9056 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8826 `T-OR-D <- (LANES<=1.2, LENGTH<=120, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=0]` | #8902 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8857 `T-OR-D <- (ERECTED<=12, LANES<=1.2, LENGTH<=70, TYPE<=4) [RHS<=0]` | #9035, #9051 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8904 `T-OR-D <- (LANES<=1.2, LENGTH<=80, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #8862, #9073, #9075 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8895 `T-OR-D <- (ERECTED<=12, ID<=1, LENGTH<=120, LOCATION<=8, PURPOSE<=6) [RHS<=0]` | #8897, #8898, #9019 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8903 `T-OR-D <- (LANES<=1.2, LENGTH<=70, LOCATION<=12, SPAN<=5, TYPE<=5) [RHS<=0]` | #9074 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8915 `T-OR-D <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, LOCATION<=2, PURPOSE<=6) [RHS<=0]` | #8971, #8972 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8917 `T-OR-D <- (CLEAR-G<=12, LENGTH<=40, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #9017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8980 `T-OR-D <- (ERECTED<=9, LENGTH<=80, PURPOSE<=6, REL-L<=1, RIVER<=12) [RHS<=0]` | #8981, #9023 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #9099 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=7, TYPE<=4) [RHS<=0]` | #9100 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #9107 `MATERIAL <- (T-OR-D<=12) [RHS<=5]` | #9108, #9111 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #9115 `MATERIAL <- (ERECTED<=12, ID<=2, LOCATION<=12) [RHS<=5]` | #9122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9446 `MATERIAL <- (ID<=1, LENGTH<=120, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=3]` | #9124, #9164, #9373 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9394 `MATERIAL <- (ID<=1, LENGTH<=100, LOCATION<=4, REL-L<=12, TYPE<=7) [RHS<=3]` | #9125, #9196 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9396 `MATERIAL <- (ERECTED<=12, ID<=1, LENGTH<=110, LOCATION<=11, PURPOSE<=6) [RHS<=3]` | #9126, #9136 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9127 `MATERIAL <- (ID<=1, LENGTH<=30, RIVER<=11, SPAN<=5) [RHS<=3]` | #9283, #9529 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9128 `MATERIAL <- (ERECTED<=12, LENGTH<=20, SPAN<=5) [RHS<=3]` | #9205, #9270, #9505 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9351 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=120, LOCATION<=7, SPAN<=5) [RHS<=3]` | #9129, #9168, #9316, #9443, #9448, #9500 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9130 `MATERIAL <- (LENGTH<=20, LOCATION<=0, TYPE<=7) [RHS<=3]` | #9192, #9332 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9521 `MATERIAL <- (ID<=1, LENGTH<=20, LOCATION<=1) [RHS<=3]` | #9131, #9244, #9246, #9247, #9299, #9354, #9401, #9480 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 3 | #9132 `MATERIAL <- (CLEAR-G<=12, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #9364, #9507 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9135 `MATERIAL <- (LENGTH<=0, PURPOSE<=6, RIVER<=11, SPAN<=3, TYPE<=7) [RHS<=3]` | #9155, #9432 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9138 `MATERIAL <- (ERECTED<=12, LOCATION<=0, REL-L<=0) [RHS<=3]` | #9238, #9258, #9272, #9429, #9470 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9223 `MATERIAL <- (ID<=1, LENGTH<=40, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=3]` | #9139, #9172, #9222, #9227, #9290, #9430, #9431, #9433 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #9140 `MATERIAL <- (ID<=1, LENGTH<=120, LOCATION<=7, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=3]` | #9291, #9485 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9217 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #9141, #9159, #9511 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9142 `MATERIAL <- (LENGTH<=20, RIVER<=11, SPAN<=3, T-OR-D<=12, TYPE<=7) [RHS<=3]` | #9317 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9234 `MATERIAL <- (ERECTED<=12, LANES<=1.2, LENGTH<=40, REL-L<=12) [RHS<=3]` | #9143, #9181, #9183, #9304, #9341, #9382, #9385, #9391 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9147 `MATERIAL <- (ERECTED<=12, LENGTH<=70, PURPOSE<=6, RIVER<=11) [RHS<=3]` | #9144, #9145, #9498, #9513, #9541 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #9445 `MATERIAL <- (LENGTH<=120, LOCATION<=7, PURPOSE<=6, REL-L<=0, SPAN<=5) [RHS<=3]` | #9150, #9371 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9152 `MATERIAL <- (ERECTED<=3, ID<=1, LANES<=1.2, LENGTH<=120) [RHS<=3]` | #9374 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9328 `MATERIAL <- (ERECTED<=12, ID<=1, LENGTH<=30) [RHS<=3]` | #9153, #9378 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9154 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=110, LOCATION<=11, PURPOSE<=6) [RHS<=3]` | #9166, #9225, #9292, #9355, #9375, #9377 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #9209 `MATERIAL <- (ERECTED<=12, ID<=1, LENGTH<=70, PURPOSE<=6, RIVER<=11) [RHS<=3]` | #9156, #9157, #9397, #9476 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9267 `MATERIAL <- (CLEAR-G<=12, ERECTED<=7, LENGTH<=120, LOCATION<=6) [RHS<=3]` | #9160, #9161, #9162, #9359, #9360, #9472 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9297 `MATERIAL <- (ID<=1, LENGTH<=120, LOCATION<=7, REL-L<=0) [RHS<=3]` | #9165, #9173, #9229, #9320, #9356, #9413, #9478, #9484 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 3 | #9444 `MATERIAL <- (ID<=1, LENGTH<=120, LOCATION<=7, REL-L<=1, SPAN<=5) [RHS<=3]` | #9167, #9169, #9207, #9307 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #9461 `MATERIAL <- (LENGTH<=50, LOCATION<=7, REL-L<=0, SPAN<=5, TYPE<=7) [RHS<=3]` | #9171, #9260, #9261, #9462, #9473 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9277 `MATERIAL <- (ERECTED<=4, LENGTH<=80, LOCATION<=10) [RHS<=3]` | #9175, #9187, #9252, #9380, #9456, #9467 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9528 `MATERIAL <- (ID<=1, LENGTH<=40, LOCATION<=10, SPAN<=3) [RHS<=3]` | #9176, #9206, #9284, #9305, #9414, #9415, #9417, #9418, #9531, #9532 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9310 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=6, SPAN<=3) [RHS<=3]` | #9177 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9178 `MATERIAL <- (ID<=1, LENGTH<=30, LOCATION<=12, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #9243 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9180 `MATERIAL <- (ERECTED<=12, LENGTH<=120, LOCATION<=7, REL-L<=0) [RHS<=3]` | #9184, #9191, #9199, #9200, #9285, #9350, #9387, #9436, #9524 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9278 `MATERIAL <- (ERECTED<=7, LENGTH<=80, LOCATION<=6) [RHS<=3]` | #9182, #9381, #9386 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9469 `MATERIAL <- (ERECTED<=10, LENGTH<=40, REL-L<=0) [RHS<=3]` | #9185, #9190, #9235, #9249, #9251, #9286, #9435, #9523, #9525 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 3 | #9466 `MATERIAL <- (ERECTED<=4, LENGTH<=110, REL-L<=0) [RHS<=3]` | #9186, #9204, #9236, #9248, #9250, #9264, #9265, #9266, #9419 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 3 | #9215 `MATERIAL <- (LENGTH<=0, LOCATION<=12, SPAN<=3, TYPE<=7) [RHS<=3]` | #9188, #9315, #9318, #9427, #9475, #9516, #9517 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #9211 `MATERIAL <- (LENGTH<=0, LOCATION<=0) [RHS<=3]` | #9193, #9331, #9503 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9194 `MATERIAL <- (LENGTH<=10, LOCATION<=2, PURPOSE<=7, TYPE<=6) [RHS<=3]` | #9482 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9195 `MATERIAL <- (LENGTH<=10, LOCATION<=2, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #9242, #9390, #9483 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9298 `MATERIAL <- (ID<=1, LENGTH<=40, LOCATION<=12, REL-L<=0) [RHS<=3]` | #9197, #9221, #9395, #9420, #9504, #9526 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9198 `MATERIAL <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=3) [RHS<=3]` | #9302, #9337 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9301 `MATERIAL <- (ERECTED<=11, LANES<=0.9, LOCATION<=0) [RHS<=3]` | #9202, #9203, #9279, #9338, #9339, #9340, #9388, #9426, #9454, #9455, #9514, #9515 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9208 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #9231 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9508 `MATERIAL <- (CLEAR-G<=12, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=3, TYPE<=7) [RHS<=3]` | #9210, #9365 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9214 `MATERIAL <- (LENGTH<=10, LOCATION<=5, SPAN<=3, TYPE<=7) [RHS<=3]` | #9212, #9213, #9216, #9319, #9460, #9463, #9464, #9465, #9474 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9406 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, PURPOSE<=6, RIVER<=11, SPAN<=3) [RHS<=3]` | #9219, #9220, #9407 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9226 `MATERIAL <- (LANES<=1.2, LENGTH<=120, PURPOSE<=6, REL-L<=1, RIVER<=11, TYPE<=7) [RHS<=3]` | #9389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9459 `MATERIAL <- (CLEAR-G<=12, LENGTH<=30, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #9228, #9492 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9335 `MATERIAL <- (ERECTED<=12, ID<=1, LENGTH<=40, REL-L<=0) [RHS<=3]` | #9230, #9309, #9393 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9486 `MATERIAL <- (ERECTED<=12, LENGTH<=120, LOCATION<=5, SPAN<=5) [RHS<=3]` | #9232, #9343, #9422, #9487, #9488, #9489 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #9239 `MATERIAL <- (LANES<=1.2, LENGTH<=120, LOCATION<=11, REL-L<=0, TYPE<=7) [RHS<=3]` | #9240, #9421 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9245 `MATERIAL <- (ID<=1, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=5) [RHS<=3]` | #9300 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9253 `MATERIAL <- (LANES<=1.2, LENGTH<=120, LOCATION<=12, PURPOSE<=6, REL-L<=0, SPAN<=5) [RHS<=3]` | #9326, #9501 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9254 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, REL-L<=12, SPAN<=3, T-OR-D<=12) [RHS<=3]` | #9442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9255 `MATERIAL <- (ERECTED<=1, ID<=1, LENGTH<=110, SPAN<=3) [RHS<=3]` | #9520 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9538 `MATERIAL <- (ERECTED<=7, LENGTH<=20) [RHS<=3]` | #9256, #9392, #9468 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9257 `MATERIAL <- (ERECTED<=12, LENGTH<=120, LOCATION<=6, PURPOSE<=7, SPAN<=5) [RHS<=3]` | #9288, #9344, #9352, #9477 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9262 `MATERIAL <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=120, LOCATION<=1) [RHS<=3]` | #9353, #9361, #9479 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9263 `MATERIAL <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=110, LOCATION<=6) [RHS<=3]` | #9349, #9405, #9458 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9518 `MATERIAL <- (LENGTH<=110, LOCATION<=7, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=3]` | #9269, #9330, #9372, #9383, #9437, #9438, #9495, #9496, #9519 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #9543 `MATERIAL <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, TYPE<=7) [RHS<=3]` | #9273, #9324, #9449, #9451 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #9346 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #9275, #9345, #9423, #9425 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #9276 `MATERIAL <- (LANES<=1.2, LENGTH<=120, LOCATION<=12, REL-L<=1, SPAN<=5, TYPE<=7) [RHS<=3]` | #9367, #9368, #9369, #9370 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 3 | #9282 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=3]` | #9411, #9412 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9376 `MATERIAL <- (ID<=1, LENGTH<=120, LOCATION<=7, PURPOSE<=6, REL-L<=1, TYPE<=7) [RHS<=3]` | #9293 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9313 `MATERIAL <- (LENGTH<=70, LOCATION<=1, REL-L<=0) [RHS<=3]` | #9294, #9321 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9303 `MATERIAL <- (ERECTED<=7, LANES<=1.2, LENGTH<=80, LOCATION<=12) [RHS<=3]` | #9457 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9306 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=120, LOCATION<=7, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #9471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9308 `MATERIAL <- (LENGTH<=100, LOCATION<=0, PURPOSE<=7, SPAN<=5, TYPE<=7) [RHS<=3]` | #9428, #9534 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9314 `MATERIAL <- (LENGTH<=20, LOCATION<=12, REL-L<=0) [RHS<=3]` | #9363 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9322 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=110, LOCATION<=10) [RHS<=3]` | #9357 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9366 `MATERIAL <- (CLEAR-G<=12, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=3]` | #9327, #9490 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9329 `MATERIAL <- (LANES<=1.2, LENGTH<=20, RIVER<=11, SPAN<=5, TYPE<=7) [RHS<=3]` | #9400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9347 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=3]` | #9424 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9540 `MATERIAL <- (ERECTED<=5, LENGTH<=30) [RHS<=3]` | #9402, #9535 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9403 `MATERIAL <- (ERECTED<=7, LANES<=1.2, LENGTH<=40) [RHS<=3]` | #9536, #9537 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9404 `MATERIAL <- (ERECTED<=12, LANES<=0.9, LENGTH<=120) [RHS<=3]` | #9441, #9491 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9527 `MATERIAL <- (LENGTH<=0, LOCATION<=1, PURPOSE<=6) [RHS<=3]` | #9450, #9452, #9453, #9544, #9545 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #9533 `MATERIAL <- (ID<=1, LENGTH<=20, LOCATION<=12, SPAN<=5) [RHS<=3]` | #9497 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9499 `MATERIAL <- (ERECTED<=7, LENGTH<=120, LOCATION<=11, PURPOSE<=6, RIVER<=11) [RHS<=3]` | #9542 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9878 `MATERIAL <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=80, REL-L<=1, RIVER<=11) [RHS<=0]` | #9546, #9625, #9627, #9637, #9750, #10017, #10061 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9865 `MATERIAL <- (ERECTED<=3, LENGTH<=10, LOCATION<=12) [RHS<=0]` | #9547, #9552, #9556, #9567, #9629, #9692, #10085, #10103, #10235, #10236 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 0 | #9553 `MATERIAL <- (ID<=1, LENGTH<=110, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #9548, #9565, #9566, #9613, #9623, #9636, #9650, #9671, #9672, #9749, #9799, #9800, #9811, #9824, #9896, #9945, #9984, #10035, #10052, #10084, #10150, #10179 | condizione ridondante × 22 |
| RHS=MATERIAL, soglia 0 | #10111 `MATERIAL <- (ERECTED<=2, LANES<=0.9, LENGTH<=120) [RHS<=0]` | #9550, #9562, #9759, #9760, #9806, #9809, #9883, #9886, #9901, #9921, #9978, #9979, #10113, #10245, #10302 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9551 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #9585, #9988 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9554 `MATERIAL <- (ERECTED<=0, LENGTH<=120, SPAN<=3) [RHS<=0]` | #9555, #9826, #9827, #10073, #10112, #10205, #10217 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9557 `MATERIAL <- (LENGTH<=20, LOCATION<=0, TYPE<=5) [RHS<=0]` | #9558, #9559, #9561, #9635, #9685, #9688, #9689, #9932, #9933, #9944 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #9560 `MATERIAL <- (LENGTH<=20, LOCATION<=2, TYPE<=4) [RHS<=0]` | #9590, #9687, #9982, #10230, #10286 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #9563 `MATERIAL <- (CLEAR-G<=12, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #9564, #9938, #9939, #10270 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10292 `MATERIAL <- (ID<=1, LENGTH<=120, LOCATION<=0) [RHS<=0]` | #9568, #9577, #9618, #9666, #9667, #9668, #9861, #9876, #9877, #9920, #10020, #10021, #10066, #10067, #10105, #10109, #10141, #10142, #10143, #10147, #10160 | condizione ridondante × 21 |
| RHS=MATERIAL, soglia 0 | #9872 `MATERIAL <- (LENGTH<=0, LOCATION<=0, SPAN<=5) [RHS<=0]` | #9569, #9726, #9734, #9735, #9913, #9936, #9948, #9950, #9951, #9952, #9953, #9954, #9983, #9987, #10168, #10169, #10214, #10280 | condizione ridondante × 18 |
| RHS=MATERIAL, soglia 0 | #9915 `MATERIAL <- (LENGTH<=40, LOCATION<=12, PURPOSE<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #9570, #9801, #9858, #9859, #9860, #9925, #9927, #9928, #9965, #9966, #9973, #9974, #9975, #9977, #10005, #10046, #10047, #10048, #10068, #10069, #10108, #10127, #10132, #10218, #10263, #10265 | condizione ridondante × 19; sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9571 `MATERIAL <- (LENGTH<=20, PURPOSE<=7, RIVER<=11, SPAN<=3, TYPE<=4) [RHS<=0]` | #9592, #9762, #9942, #9972 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9572 `MATERIAL <- (ERECTED<=6, LENGTH<=0, RIVER<=11) [RHS<=0]` | #9866, #9955, #10204 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #9573 `MATERIAL <- (ERECTED<=3, LENGTH<=30, RIVER<=11) [RHS<=0]` | #9630, #9956, #10029, #10082, #10083, #10101, #10128 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9574 `MATERIAL <- (ERECTED<=1, LENGTH<=120, RIVER<=11) [RHS<=0]` | #9699 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9737 `MATERIAL <- (LENGTH<=40, LOCATION<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #9575, #9576, #9656, #9744, #9835, #9836, #9837, #9838, #9914, #9926, #9943, #9968, #9969, #10190, #10192, #10193, #10194, #10197, #10199, #10200, #10210, #10211, #10213, #10215, #10290 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9661 `MATERIAL <- (ERECTED<=12, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #9578, #9593, #9594, #9598, #9621, #9733, #9772, #9889, #10007 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9662 `MATERIAL <- (ERECTED<=6, LENGTH<=110, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #9579, #9596, #9599, #9600, #9602, #9603, #9684, #9694, #9695, #9696, #9707, #10016, #10092, #10140, #10174, #10176, #10296, #10297 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #9645 `MATERIAL <- (ERECTED<=12, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #9580, #9595, #9597, #9601, #9857, #9888, #10006, #10042, #10043, #10076, #10077, #10079, #10148, #10175, #10252, #10273, #10308, #10312 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9581 `MATERIAL <- (ERECTED<=2, ID<=1, LOCATION<=7, REL-L<=0, SPAN<=3) [RHS<=0]` | #9903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9639 `MATERIAL <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=5) [RHS<=0]` | #9582, #9633, #9634, #9641, #9653, #9655, #9904, #10186 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #9583 `MATERIAL <- (ERECTED<=6, LOCATION<=0, REL-L<=0) [RHS<=0]` | #9620, #9665, #9786, #9818, #9947, #10028, #10091, #10135, #10139, #10152 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #9628 `MATERIAL <- (ID<=1, LANES<=1.2, LENGTH<=120, SPAN<=5, TYPE<=3) [RHS<=0]` | #9588, #9589, #9746, #9747, #9768, #9831, #9833, #9862, #9863, #9891, #9892, #9895, #9911, #9941, #10002, #10177, #10220, #10275 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #9604 `MATERIAL <- (ERECTED<=11, LENGTH<=20, PURPOSE<=7, RIVER<=11) [RHS<=0]` | #9606, #9642, #9710, #10081, #10227, #10257, #10261 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #9605 `MATERIAL <- (ERECTED<=6, LENGTH<=110, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #9607, #9608, #9647, #9803, #9909, #9991, #9992, #10080, #10226, #10256, #10260, #10272, #10310 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #9609 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=110, REL-L<=0, TYPE<=5) [RHS<=0]` | #9678 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10071 `MATERIAL <- (LANES<=1.2, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #9610, #9715, #10269 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10117 `MATERIAL <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=80, REL-L<=1, TYPE<=7) [RHS<=0]` | #9611, #9819, #10010, #10300 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9612 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #9658, #9843, #9930 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10167 `MATERIAL <- (LENGTH<=80, LOCATION<=7, PURPOSE<=6, REL-L<=0, SPAN<=5) [RHS<=0]` | #9614, #9711, #9823, #9964, #10045, #10131, #10264 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #9616 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=0, TYPE<=5) [RHS<=0]` | #9617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10203 `MATERIAL <- (ERECTED<=3, LENGTH<=110, REL-L<=0) [RHS<=0]` | #9619, #9631, #9703, #9773, #9814, #9815, #9906, #10031, #10033 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 0 | #9622 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=80, LOCATION<=3, PURPOSE<=7) [RHS<=0]` | #10266 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9640 `MATERIAL <- (ERECTED<=1, LOCATION<=7, REL-L<=0, SPAN<=5) [RHS<=0]` | #9654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9960 `MATERIAL <- (ERECTED<=5, LENGTH<=30, TYPE<=5) [RHS<=0]` | #9643, #9644, #9646, #9907, #9908, #9995, #9999, #10137, #10171, #10172, #10173, #10225, #10295, #10298, #10309, #10311 | condizione ridondante × 16 |
| RHS=MATERIAL, soglia 0 | #9776 `MATERIAL <- (CLEAR-G<=12, LENGTH<=80, LOCATION<=12, PURPOSE<=7, REL-L<=0, SPAN<=5) [RHS<=0]` | #9648, #9777, #9779, #9820 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10267 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #9649, #9723, #9755, #9795, #9849, #9882, #9949, #9980, #10090, #10121, #10153, #10161, #10166, #10281, #10305 | condizione ridondante × 15 |
| RHS=MATERIAL, soglia 0 | #9961 `MATERIAL <- (ID<=1, LENGTH<=120, PURPOSE<=6, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=0]` | #9657, #10159, #10219, #10221 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9659 `MATERIAL <- (ERECTED<=12, LENGTH<=30, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #9660, #9817, #9890, #10149, #10208 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9875 `MATERIAL <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=0]` | #9663, #9834, #10244 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #10165 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=30, TYPE<=5) [RHS<=0]` | #9669, #9670, #9679, #9681, #9682, #9844, #9924, #9985, #10034 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 0 | #9673 `MATERIAL <- (ERECTED<=12, ID<=1, LENGTH<=110, REL-L<=0, TYPE<=5) [RHS<=0]` | #9680, #9934, #9935 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #9674 `MATERIAL <- (ERECTED<=3, LENGTH<=110, LOCATION<=12, REL-L<=0) [RHS<=0]` | #9675, #10232, #10234 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10237 `MATERIAL <- (ID<=1, LENGTH<=110, REL-L<=0, TYPE<=3) [RHS<=0]` | #9683, #9697, #9716, #9717, #9732, #10089, #10096, #10097, #10124 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 0 | #9686 `MATERIAL <- (LENGTH<=40, LOCATION<=2, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #9766, #9767, #9793, #10062, #10287, #10288, #10289 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #10037 `MATERIAL <- (ID<=1, LENGTH<=120, LOCATION<=4, TYPE<=5) [RHS<=0]` | #9690, #10110, #10262 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #10024 `MATERIAL <- (ERECTED<=5, LENGTH<=30, REL-L<=12, SPAN<=5) [RHS<=0]` | #9701, #9758, #9797, #9804, #9807, #9808, #9812, #9851, #9885, #10011, #10301 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=MATERIAL, soglia 0 | #9864 `MATERIAL <- (ERECTED<=3, LENGTH<=80, LOCATION<=7) [RHS<=0]` | #9704, #9720, #9721, #9722, #9839, #9923, #9986, #10099, #10100, #10104, #10202 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9706 `MATERIAL <- (ERECTED<=12, LENGTH<=120, LOCATION<=6, TYPE<=5) [RHS<=0]` | #9718, #10094, #10095 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #9708 `MATERIAL <- (ERECTED<=5, LENGTH<=110, LOCATION<=10, TYPE<=4) [RHS<=0]` | #9709, #9802, #9842, #9993, #9996, #9998, #10015, #10039, #10259 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #9724 `MATERIAL <- (LENGTH<=40, LOCATION<=12, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #9712, #9713, #9725, #9751, #9756, #9757, #9764, #9765, #9787, #9788, #9789, #9790, #9792, #9850, #9856, #9879, #9880, #9981, #10049, #10050, #10059, #10060, #10063, #10064, #10065, #10086, #10129, #10130, #10144, #10154, #10162, #10163, #10253, #10254, #10255, #10282, #10283, #10284, #10285, #10303 | condizione ridondante × 38; sbilanciata × 2 |
| RHS=MATERIAL, soglia 0 | #10040 `MATERIAL <- (ERECTED<=12, LANES<=0.9, LENGTH<=120, TYPE<=5) [RHS<=0]` | #9719 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9728 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=12, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #10119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9729 `MATERIAL <- (CLEAR-G<=12, LENGTH<=30, LOCATION<=3, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #9780, #9784, #9970, #10191, #10196, #10212 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9730 `MATERIAL <- (CLEAR-G<=12, LENGTH<=80, LOCATION<=1, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #9783 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9731 `MATERIAL <- (ID<=1, LENGTH<=110, REL-L<=0, RIVER<=11, TYPE<=5) [RHS<=0]` | #10250 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9736 `MATERIAL <- (LENGTH<=40, LOCATION<=2, SPAN<=5, TYPE<=4) [RHS<=0]` | #9738, #9739, #9740, #9742, #9743, #9916, #9919, #9937, #9967, #10058, #10195, #10201, #10291 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 0 | #9741 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #10247 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9745 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=70, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #9845, #10116 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10022 `MATERIAL <- (ERECTED<=6, LENGTH<=20, REL-L<=12, SPAN<=5) [RHS<=0]` | #9748, #9813, #9894, #9912 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #10138 `MATERIAL <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, LOCATION<=4, TYPE<=5) [RHS<=0]` | #9752, #10088 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9753 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #10009 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9917 `MATERIAL <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6, SPAN<=3, TYPE<=7) [RHS<=0]` | #9761, #9900, #9918, #9971, #10003, #10056, #10106, #10271 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #9769 `MATERIAL <- (ERECTED<=3, LANES<=1.2, LENGTH<=80, REL-L<=12) [RHS<=0]` | #9899, #9990, #10041 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9770 `MATERIAL <- (ERECTED<=6, LANES<=0.9, LENGTH<=120, REL-L<=12) [RHS<=0]` | #10014, #10038 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9771 `MATERIAL <- (ERECTED<=7, LANES<=0.9, LENGTH<=20, REL-L<=12) [RHS<=0]` | #10216 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9774 `MATERIAL <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=20, REL-L<=12, SPAN<=5) [RHS<=0]` | #9825 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9775 `MATERIAL <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=80, REL-L<=1, SPAN<=5) [RHS<=0]` | #9902 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9778 `MATERIAL <- (CLEAR-G<=12, LENGTH<=80, LOCATION<=7, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #9782, #9821, #10074 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9958 `MATERIAL <- (ERECTED<=0, LENGTH<=120, TYPE<=5) [RHS<=0]` | #9785, #9959, #10026 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9794 `MATERIAL <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=20, RIVER<=11, SPAN<=5) [RHS<=0]` | #9853, #10187, #10188 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9796 `MATERIAL <- (ERECTED<=6, LENGTH<=20, RIVER<=11, SPAN<=5) [RHS<=0]` | #9887, #9893, #9962, #10231, #10251 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9798 `MATERIAL <- (ID<=1, LENGTH<=20, PURPOSE<=6, RIVER<=11, TYPE<=7) [RHS<=0]` | #9816, #9854, #9922, #10279 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #9805 `MATERIAL <- (ERECTED<=12, LANES<=0.9, LENGTH<=20, REL-L<=12, SPAN<=5) [RHS<=0]` | #9963 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10178 `MATERIAL <- (ID<=1, LENGTH<=40, LOCATION<=12, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #9810, #9855, #10025, #10053, #10151, #10293 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9830 `MATERIAL <- (ERECTED<=0, REL-L<=0, RIVER<=12) [RHS<=0]` | #10206, #10307 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9841 `MATERIAL <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=120, LOCATION<=7) [RHS<=0]` | #10170 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10189 `MATERIAL <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=80, LOCATION<=1, SPAN<=5) [RHS<=0]` | #9852 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9874 `MATERIAL <- (ERECTED<=12, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #9989, #10268 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #10023 `MATERIAL <- (ERECTED<=6, LENGTH<=110, REL-L<=0, SPAN<=5) [RHS<=0]` | #9884, #10012, #10223, #10276, #10277, #10278 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #9957 `MATERIAL <- (ERECTED<=12, LENGTH<=20, TYPE<=5) [RHS<=0]` | #9994, #9997, #10078, #10136, #10228, #10258 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #10019 `MATERIAL <- (LENGTH<=20, PURPOSE<=6, SPAN<=3, TYPE<=3) [RHS<=0]` | #10004, #10055, #10107 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #10299 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, TYPE<=5) [RHS<=0]` | #10008 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10093 `MATERIAL <- (LANES<=1.2, LOCATION<=1, PURPOSE<=6, REL-L<=0, TYPE<=3) [RHS<=0]` | #10072 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10087 `MATERIAL <- (CLEAR-G<=12, LENGTH<=80, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=0]` | #10133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10115 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=80, PURPOSE<=7, REL-L<=0, TYPE<=7) [RHS<=0]` | #10229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10145 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, PURPOSE<=7, SPAN<=5, TYPE<=7) [RHS<=0]` | #10246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10304 `MATERIAL <- (LANES<=0.9, LENGTH<=40, LOCATION<=1, TYPE<=5) [RHS<=0]` | #10164, #10306 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10522 `SPAN <- (ERECTED<=1, LENGTH<=120) [RHS<=6]` | #10314, #10354, #10355, #10367, #10368, #10417, #10418, #10438, #10506, #10513, #10515, #10523 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10339 `SPAN <- (LENGTH<=120, LOCATION<=3, REL-L<=0) [RHS<=6]` | #10315, #10318 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10340 `SPAN <- (LENGTH<=40, LOCATION<=12, REL-L<=0) [RHS<=6]` | #10319 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10379 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #10326, #10456 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10327 `SPAN <- (ID<=1, LENGTH<=120, PURPOSE<=6, TYPE<=7) [RHS<=6]` | #10467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10330 `SPAN <- (LENGTH<=40, PURPOSE<=6, RIVER<=11) [RHS<=6]` | #10375, #10517 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10392 `SPAN <- (ERECTED<=1, LOCATION<=5, PURPOSE<=3, REL-L<=0, T-OR-D<=12) [RHS<=6]` | #10332, #10382, #10383, #10483 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #10403 `SPAN <- (ERECTED<=1, LANES<=1.2, LOCATION<=4, T-OR-D<=12) [RHS<=6]` | #10333, #10395, #10396, #10397, #10404, #10470, #10471, #10473, #10485, #10501, #10503 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #10334 `SPAN <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #10353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10336 `SPAN <- (ERECTED<=12, LENGTH<=90, RIVER<=1) [RHS<=6]` | #10364 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10458 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #10341 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10349 `SPAN <- (ERECTED<=9, LENGTH<=90, TYPE<=5) [RHS<=6]` | #10343, #10350, #10351, #10371, #10407, #10420, #10455, #10491, #10494, #10514 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10510 `SPAN <- (ERECTED<=9, LENGTH<=90, LOCATION<=12) [RHS<=6]` | #10372, #10394, #10406, #10511 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10373 `SPAN <- (ID<=1, LENGTH<=120, LOCATION<=12, PURPOSE<=6) [RHS<=6]` | #10496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10518 `SPAN <- (LENGTH<=120, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #10374, #10411 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10385 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #10387 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10388 `SPAN <- (ERECTED<=12, LENGTH<=120, PURPOSE<=6, TYPE<=5) [RHS<=6]` | #10408, #10460, #10492, #10495, #10526 | condizione ridondante × 5 |
| RHS=SPAN, soglia 6 | #10390 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=12) [RHS<=6]` | #10504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10391 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=12, T-OR-D<=12) [RHS<=6]` | #10444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10412 `SPAN <- (LOCATION<=0, MATERIAL<=4, PURPOSE<=7, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #10453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10425 `SPAN <- (LOCATION<=0, PURPOSE<=5, REL-L<=12, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #10426 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10427 `SPAN <- (LENGTH<=120, LOCATION<=1) [RHS<=6]` | #10428, #10481, #10512 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10443 `SPAN <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=12) [RHS<=6]` | #10448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10502 `SPAN <- (ERECTED<=4, LANES<=1.2, LOCATION<=3, REL-L<=1) [RHS<=6]` | #10469, #10472, #10484, #10509 | condizione ridondante × 4 |
| RHS=SPAN, soglia 0 | #10542 `SPAN <- (ID<=1, LENGTH<=0, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #10537, #10627, #10674, #10782, #10910 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #10736 `SPAN <- (ERECTED<=0, LANES<=0.9, LOCATION<=2) [RHS<=0]` | #10546, #10547, #10570, #10589, #10606, #10643, #10697, #10749, #10783, #10871, #10872, #10924, #10926 | condizione ridondante × 13 |
| RHS=SPAN, soglia 0 | #10563 `SPAN <- (ERECTED<=6, LENGTH<=0, RIVER<=11) [RHS<=0]` | #10566, #10575, #10612, #10613, #10716, #10743, #10763, #10780, #10817, #10828, #10853, #10897, #10909 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=SPAN, soglia 0 | #10568 `SPAN <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=0]` | #10602, #10685, #10758, #10855, #10879 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10676 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=12, T-OR-D<=12) [RHS<=0]` | #10819, #10902 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #10854 `SPAN <- (ERECTED<=7, LANES<=0.9, LENGTH<=0) [RHS<=0]` | #10908 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11139 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #10948, #11141, #11177, #11195 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #11058 `REL-L <- (LENGTH<=110, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #10949, #11013 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #10950 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10951 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #10981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10955 `REL-L <- (ID<=1, LENGTH<=70, RIVER<=11, SPAN<=5) [RHS<=2]` | #11239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10956 `REL-L <- (ID<=1, LENGTH<=120, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #11136 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10957 `REL-L <- (ID<=1, LENGTH<=30, RIVER<=11) [RHS<=2]` | #11232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10958 `REL-L <- (LENGTH<=0, LOCATION<=12, TYPE<=7) [RHS<=2]` | #11070 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10959 `REL-L <- (LENGTH<=30, LOCATION<=12, TYPE<=5) [RHS<=2]` | #11015, #11052 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #10960 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #11071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10961 `REL-L <- (LENGTH<=40, LOCATION<=12, TYPE<=4) [RHS<=2]` | #10977, #11012 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #10962 `REL-L <- (LANES<=1.2, LENGTH<=40, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #11030, #11159 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #10963 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #10965, #11113, #11201 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #10966 `REL-L <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=70, RIVER<=11) [RHS<=2]` | #11077, #11082, #11163 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10967 `REL-L <- (ERECTED<=7, LENGTH<=70, RIVER<=11) [RHS<=2]` | #11091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10968 `REL-L <- (ERECTED<=12, LENGTH<=0, RIVER<=11) [RHS<=2]` | #11089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11242 `REL-L <- (ERECTED<=0, LENGTH<=70) [RHS<=2]` | #10969, #11022, #11095, #11125, #11243 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11029 `REL-L <- (LENGTH<=30, LOCATION<=12, SPAN<=5, TYPE<=7) [RHS<=2]` | #10970 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11207 `REL-L <- (ID<=2, LENGTH<=30, MATERIAL<=4, PURPOSE<=6) [RHS<=2]` | #10973, #11215 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11057 `REL-L <- (LENGTH<=20, MATERIAL<=2, PURPOSE<=7, T-OR-D<=12) [RHS<=2]` | #10974 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10975 `REL-L <- (LENGTH<=120, MATERIAL<=4, PURPOSE<=6, TYPE<=4) [RHS<=2]` | #10976, #10998, #11016, #11044, #11168 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #11078 `REL-L <- (LENGTH<=10, MATERIAL<=2, PURPOSE<=7) [RHS<=2]` | #10978, #11130 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #10979 `REL-L <- (LENGTH<=20, MATERIAL<=4, PURPOSE<=7, TYPE<=5) [RHS<=2]` | #11067, #11208 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10980 `REL-L <- (ERECTED<=12, LENGTH<=70, PURPOSE<=7, RIVER<=11) [RHS<=2]` | #11050, #11144, #11145, #11219 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 2 | #11120 `REL-L <- (LANES<=1.2, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #10983 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11000 `REL-L <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #10985, #10986, #11007, #11036, #11045, #11102, #11118 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10988 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=12, T-OR-D<=12, TYPE<=7) [RHS<=2]` | #10987, #11203 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11094 `REL-L <- (ERECTED<=12, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #10989, #11001, #11004, #11101, #11218 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #10992 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=12, MATERIAL<=2, SPAN<=12) [RHS<=2]` | #11116 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11188 `REL-L <- (ERECTED<=12, LOCATION<=12, SPAN<=12, TYPE<=4) [RHS<=2]` | #10994, #11180 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10995 `REL-L <- (LENGTH<=20, PURPOSE<=7, RIVER<=11, T-OR-D<=12, TYPE<=7) [RHS<=2]` | #10996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11031 `REL-L <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #10997 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11002 `REL-L <- (ERECTED<=12, ID<=1, LANES<=1.2, LENGTH<=120, LOCATION<=12) [RHS<=2]` | #11100, #11198 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11003 `REL-L <- (ERECTED<=7, ID<=1, RIVER<=11, SPAN<=12, TYPE<=7) [RHS<=2]` | #11074 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11005 `REL-L <- (ERECTED<=12, LENGTH<=20, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #11033, #11162 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11006 `REL-L <- (ERECTED<=4, LENGTH<=120, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #11009, #11231 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11010 `REL-L <- (ID<=1, LANES<=1.2, LOCATION<=10, SPAN<=12, TYPE<=4) [RHS<=2]` | #11039 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11014 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #11097 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11018 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=11, SPAN<=12) [RHS<=2]` | #11063, #11222 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11214 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=12, SPAN<=12) [RHS<=2]` | #11019 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11021 `REL-L <- (ERECTED<=12, LENGTH<=120, LOCATION<=12, TYPE<=4) [RHS<=2]` | #11025, #11211 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11024 `REL-L <- (ERECTED<=0, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #11199 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11073 `REL-L <- (LENGTH<=20, MATERIAL<=2, SPAN<=5, T-OR-D<=12) [RHS<=2]` | #11028 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11191 `REL-L <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #11032, #11098, #11187 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11035 `REL-L <- (LANES<=1.2, LENGTH<=120, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #11223 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11133 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #11040 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11172 `REL-L <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=20, TYPE<=7) [RHS<=2]` | #11041, #11042, #11236 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11043 `REL-L <- (LANES<=1.2, LENGTH<=70, LOCATION<=12, MATERIAL<=4) [RHS<=2]` | #11194 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11046 `REL-L <- (ERECTED<=2, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=2]` | #11155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11048 `REL-L <- (ERECTED<=0, ID<=1, LOCATION<=12) [RHS<=2]` | #11076 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11153 `REL-L <- (LENGTH<=10, PURPOSE<=7, RIVER<=11, TYPE<=7) [RHS<=2]` | #11051 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11053 `REL-L <- (ID<=1, LENGTH<=120, LOCATION<=12, MATERIAL<=4) [RHS<=2]` | #11196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11134 `REL-L <- (LANES<=1.2, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #11055, #11197, #11235 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11127 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=110, LOCATION<=12) [RHS<=2]` | #11065, #11202, #11230 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11066 `REL-L <- (LENGTH<=30, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #11117 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11138 `REL-L <- (ERECTED<=12, RIVER<=11, SPAN<=12, TYPE<=4) [RHS<=2]` | #11079 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11080 `REL-L <- (ERECTED<=12, ID<=1, LENGTH<=110, RIVER<=11) [RHS<=2]` | #11142, #11154, #11217 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11084 `REL-L <- (LANES<=1.2, LOCATION<=11, MATERIAL<=4, PURPOSE<=6, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11241 `REL-L <- (LANES<=1.2, LENGTH<=40, LOCATION<=12, TYPE<=5) [RHS<=2]` | #11085 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11088 `REL-L <- (ERECTED<=7, LENGTH<=30, LOCATION<=12) [RHS<=2]` | #11110 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11093 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=120, RIVER<=11, SPAN<=5) [RHS<=2]` | #11150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11096 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #11107 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11103 `REL-L <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=20, TYPE<=7) [RHS<=2]` | #11152 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11105 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=11, SPAN<=12) [RHS<=2]` | #11227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11106 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=12, PURPOSE<=6, SPAN<=12) [RHS<=2]` | #11189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11108 `REL-L <- (ID<=1, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #11206 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11109 `REL-L <- (CLEAR-G<=12, LANES<=1.2, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11111 `REL-L <- (ERECTED<=12, LANES<=0.9, LENGTH<=70, LOCATION<=12) [RHS<=2]` | #11167 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11129 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=12) [RHS<=2]` | #11112 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11115 `REL-L <- (LANES<=0.9, LENGTH<=30, RIVER<=11, TYPE<=7) [RHS<=2]` | #11240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11122 `REL-L <- (ERECTED<=7, LENGTH<=20, TYPE<=7) [RHS<=2]` | #11123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11124 `REL-L <- (ERECTED<=12, LENGTH<=20, TYPE<=5) [RHS<=2]` | #11161, #11183, #11184, #11212, #11225 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11131 `REL-L <- (CLEAR-G<=12, LENGTH<=20, SPAN<=5, TYPE<=5) [RHS<=2]` | #11200 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11132 `REL-L <- (ERECTED<=11, LENGTH<=70, MATERIAL<=4, PURPOSE<=6) [RHS<=2]` | #11213 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11137 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, SPAN<=12) [RHS<=2]` | #11148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11143 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, RIVER<=11) [RHS<=2]` | #11226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11146 `REL-L <- (ID<=1, LENGTH<=70, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #11209 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11147 `REL-L <- (LANES<=1.2, LENGTH<=40, RIVER<=11, SPAN<=5, TYPE<=7) [RHS<=2]` | #11169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11160 `REL-L <- (ERECTED<=5, LOCATION<=4, MATERIAL<=4, T-OR-D<=12) [RHS<=2]` | #11164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11237 `REL-L <- (LENGTH<=30, LOCATION<=12, PURPOSE<=6) [RHS<=2]` | #11186 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11192 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=12) [RHS<=2]` | #11228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11193 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=12) [RHS<=2]` | #11229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11245 `REL-L <- (LENGTH<=10, LOCATION<=7, MATERIAL<=4, TYPE<=5) [RHS<=1]` | #11246, #11281, #11296, #11337, #11340, #11342, #11402, #11430, #11431, #11432, #11549, #11564, #11565, #11644, #11680 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 1 | #11247 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11261, #11367 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11329 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #11248, #11283, #11321, #11322, #11582, #11646 | condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #11408 `REL-L <- (ERECTED<=5, ID<=1, LANES<=1.2, LOCATION<=12, PURPOSE<=5, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11249, #11409 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11571 `REL-L <- (ERECTED<=12, LENGTH<=120, LOCATION<=10, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #11250, #11366, #11387, #11421, #11494, #11502, #11535, #11546, #11563, #11600, #11632, #11682, #11708 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11267 `REL-L <- (ERECTED<=12, ID<=2, LENGTH<=20, RIVER<=11, TYPE<=5) [RHS<=1]` | #11251, #11326, #11368, #11373, #11374, #11375, #11420, #11422, #11503, #11536, #11540, #11547, #11548, #11554, #11572, #11574, #11575, #11577, #11601, #11603, #11635, #11636, #11673, #11674, #11707, #11709 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=REL-L, soglia 1 | #11393 `REL-L <- (ERECTED<=12, ID<=1, LANES<=1.2, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=1]` | #11253, #11695 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11705 `REL-L <- (ID<=1, LENGTH<=20, LOCATION<=2) [RHS<=1]` | #11254, #11528 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11255 `REL-L <- (LENGTH<=10, LOCATION<=7, TYPE<=4) [RHS<=1]` | #11258, #11292, #11418, #11481, #11533, #11688, #11690 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11256 `REL-L <- (LENGTH<=0, LOCATION<=12, TYPE<=4) [RHS<=1]` | #11419, #11698 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11257 `REL-L <- (LENGTH<=0, LOCATION<=10, TYPE<=5) [RHS<=1]` | #11689, #11694, #11700 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #11259 `REL-L <- (LENGTH<=120, LOCATION<=0, TYPE<=4) [RHS<=1]` | #11693 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11260 `REL-L <- (LENGTH<=10, LOCATION<=5, TYPE<=5) [RHS<=1]` | #11293, #11681, #11691, #11699 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #11262 `REL-L <- (ERECTED<=2, ID<=1, LANES<=1.2, LOCATION<=5, MATERIAL<=2, T-OR-D<=12) [RHS<=1]` | #11309, #11704 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11263 `REL-L <- (ERECTED<=9, ID<=1, LENGTH<=120, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #11275, #11297, #11301, #11452, #11489, #11509, #11576 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #11346 `REL-L <- (ERECTED<=12, ID<=1, LENGTH<=120, TYPE<=4) [RHS<=1]` | #11269 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11273 `REL-L <- (ERECTED<=12, ID<=1, LOCATION<=3, PURPOSE<=6, SPAN<=12, TYPE<=4) [RHS<=1]` | #11274, #11277, #11359, #11360, #11361, #11362, #11407, #11424, #11425, #11542, #11543, #11545, #11566, #11567, #11598, #11599, #11618, #11620 | a parità di distanza, si tiene la prima nell'ordine del file × 11; condizione ridondante × 7 |
| RHS=REL-L, soglia 1 | #11354 `REL-L <- (ERECTED<=9, LENGTH<=120, LOCATION<=11, TYPE<=4) [RHS<=1]` | #11276, #11299, #11468, #11507, #11557, #11622 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11282 `REL-L <- (LENGTH<=0, MATERIAL<=4, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #11308, #11338, #11341, #11550, #11605, #11679 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #11364 `REL-L <- (LANES<=0.9, LENGTH<=40, LOCATION<=3, RIVER<=1, TYPE<=4) [RHS<=1]` | #11284, #11327, #11365, #11400, #11462, #11706 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11287 `REL-L <- (ERECTED<=12, ID<=1, LOCATION<=3, T-OR-D<=12, TYPE<=4) [RHS<=1]` | #11288, #11289, #11316, #11392, #11395, #11410, #11411, #11414, #11415, #11436, #11437, #11438, #11444, #11484, #11487, #11497, #11516, #11606, #11650, #11651, #11652, #11655, #11658, #11660, #11661 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=REL-L, soglia 1 | #11290 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=2, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11434, #11471, #11518, #11520, #11584, #11659 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11294 `REL-L <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=6, TYPE<=5) [RHS<=1]` | #11416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11295 `REL-L <- (ID<=1, LENGTH<=10, SPAN<=5, TYPE<=5) [RHS<=1]` | #11333, #11334, #11370, #11371, #11372, #11493, #11555, #11665 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #11641 `REL-L <- (ERECTED<=5, LOCATION<=1, TYPE<=5) [RHS<=1]` | #11306, #11530, #11570, #11585, #11595, #11631 | condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #11312 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #11313, #11314, #11330, #11331, #11439, #11440, #11669 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=REL-L, soglia 1 | #11534 `REL-L <- (ERECTED<=0, LENGTH<=70, T-OR-D<=12) [RHS<=1]` | #11320, #11398, #11442, #11458, #11529, #11586, #11648, #11649, #11703 | condizione ridondante × 9 |
| RHS=REL-L, soglia 1 | #11323 `REL-L <- (ID<=1, LANES<=1.2, LOCATION<=0) [RHS<=1]` | #11426 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11464 `REL-L <- (ERECTED<=3, LANES<=1.2, LOCATION<=1) [RHS<=1]` | #11324, #11325, #11590 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #11482 `REL-L <- (LANES<=1.2, LENGTH<=10, RIVER<=11, TYPE<=5) [RHS<=1]` | #11363, #11710, #11711, #11713 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=REL-L, soglia 1 | #11369 `REL-L <- (LENGTH<=10, LOCATION<=12, SPAN<=5, TYPE<=4) [RHS<=1]` | #11403, #11473, #11478 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #11611 `REL-L <- (ERECTED<=7, ID<=1, LANES<=1.2, LOCATION<=1, T-OR-D<=12) [RHS<=1]` | #11378, #11639 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11610 `REL-L <- (ERECTED<=6, ID<=1, LANES<=1.2, LOCATION<=2, T-OR-D<=12) [RHS<=1]` | #11379 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11654 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=8, SPAN<=5, TYPE<=5) [RHS<=1]` | #11394, #11412, #11427, #11496, #11513, #11519 | condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #11667 `REL-L <- (ERECTED<=0, LOCATION<=1) [RHS<=1]` | #11397, #11406, #11491, #11594, #11702 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #11401 `REL-L <- (ID<=1, LENGTH<=120, PURPOSE<=6, RIVER<=12, TYPE<=4) [RHS<=1]` | #11485, #11538 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11656 `REL-L <- (ERECTED<=1, ID<=1, LOCATION<=12, SPAN<=5, TYPE<=5) [RHS<=1]` | #11413, #11486 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11417 `REL-L <- (ID<=1, LENGTH<=0, TYPE<=5) [RHS<=1]` | #11532, #11551, #11647 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #11433 `REL-L <- (LENGTH<=120, LOCATION<=2, MATERIAL<=4, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #11429, #11459, #11604 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11465 `REL-L <- (ERECTED<=0, LANES<=1.2, LOCATION<=2) [RHS<=1]` | #11589 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11470 `REL-L <- (ERECTED<=5, ID<=1, LANES<=1.2, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=1]` | #11472, #11514 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11483 `REL-L <- (ERECTED<=0, ID<=1, RIVER<=12, TYPE<=5) [RHS<=1]` | #11597 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11657 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=12, SPAN<=5, TYPE<=4) [RHS<=1]` | #11488, #11517, #11696 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #11552 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=1]` | #11663 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11553 `REL-L <- (ID<=1, LENGTH<=120, LOCATION<=6, TYPE<=4) [RHS<=1]` | #11664 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11642 `REL-L <- (ERECTED<=11, LOCATION<=1, TYPE<=4) [RHS<=1]` | #11588, #11596, #11677 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #11666 `REL-L <- (ERECTED<=11, LOCATION<=0) [RHS<=1]` | #11643 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #12055 `REL-L <- (LENGTH<=0, LOCATION<=0, SPAN<=5) [RHS<=0]` | #11717, #11731, #11737, #11751, #11760, #11856, #11857, #11897, #11923, #11924, #11925, #11929, #11930, #11931, #11934, #11974, #11975, #11976, #12016, #12017, #12026, #12058, #12081, #12091, #12092, #12126, #12127, #12128, #12148, #12205, #12229, #12230, #12334, #12411, #12459, #12488, #12529 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #11733 `REL-L <- (LENGTH<=120, LOCATION<=0, TYPE<=3) [RHS<=0]` | #11718, #11748, #12189, #12549 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #11724 `REL-L <- (ID<=1, LANES<=1.2, LOCATION<=0, MATERIAL<=4) [RHS<=0]` | #11725, #11968, #12010, #12516 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #11825 `REL-L <- (ERECTED<=12, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #11726, #11727, #11746, #11786, #11799, #11828, #11829, #11834, #11836, #11840, #11846, #11847, #11848, #11849, #11850, #11851, #11872, #11884, #11898, #11899, #11909, #11910, #11936, #11957, #11991, #11992, #11994, #11995, #12038, #12039, #12105, #12139, #12171, #12172, #12173, #12184, #12185, #12195, #12214, #12215, #12216, #12217, #12222, #12223, #12225, #12232, #12233, #12236, #12257, #12262, #12263, #12264, #12265, #12267, #12285, #12287, #12294, #12296, #12297, #12301, #12317, #12337, #12353, #12356, #12358, #12368, #12397, #12406, #12457, #12466, #12467, #12468, #12470, #12471, #12472, #12473, #12475, #12479, #12489, #12492, #12495, #12496, #12500, #12502, #12540, #12541, #12545 | condizione ridondante × 80; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=REL-L, soglia 0 | #12282 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=3, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #11730, #12283 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #11734 `REL-L <- (LENGTH<=20, LOCATION<=1, TYPE<=4) [RHS<=0]` | #11735, #11736, #11782, #11861, #11862, #11863, #11864, #12435, #12553 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #11738 `REL-L <- (ERECTED<=7, ID<=1, LANES<=1.2, LOCATION<=2, MATERIAL<=2, T-OR-D<=12) [RHS<=0]` | #11742, #11806, #11807, #12044, #12045, #12046, #12115, #12116, #12118, #12150, #12151, #12307, #12309, #12484, #12485, #12487 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=REL-L, soglia 0 | #11865 `REL-L <- (ERECTED<=1, ID<=1, LENGTH<=120, TYPE<=4) [RHS<=0]` | #11743, #11793, #11809, #11810, #11868, #11881, #11914, #12109, #12224, #12242, #12243, #12326, #12355 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #11927 `REL-L <- (LENGTH<=10, LOCATION<=12, SPAN<=3, TYPE<=4) [RHS<=0]` | #11750, #11761, #11823, #11833, #11835, #11838, #11871, #11874, #11894, #11920, #11922, #11926, #11928, #11932, #11933, #11935, #11938, #12029, #12068, #12069, #12085, #12088, #12093, #12094, #12124, #12125, #12129, #12130, #12131, #12132, #12149, #12159, #12160, #12161, #12162, #12199, #12272, #12273, #12286, #12288, #12315, #12329, #12331, #12332, #12333, #12335, #12336, #12341, #12346, #12351, #12386, #12412, #12517, #12543 | condizione ridondante × 49; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 0 | #12211 `REL-L <- (ERECTED<=0, LENGTH<=30, T-OR-D<=12) [RHS<=0]` | #11773, #11967, #12020, #12041, #12042, #12123, #12174, #12191, #12201, #12204, #12311, #12312, #12313, #12390, #12425, #12446, #12515, #12519, #12520, #12522 | condizione ridondante × 20 |
| RHS=REL-L, soglia 0 | #12228 `REL-L <- (ID<=1, LENGTH<=120, LOCATION<=3, TYPE<=4) [RHS<=0]` | #11775, #11831, #12142, #12448 | condizione ridondante × 4 |
| RHS=REL-L, soglia 0 | #11904 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=120, LOCATION<=6, TYPE<=4) [RHS<=0]` | #11789, #12284 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #12376 `REL-L <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=60, LOCATION<=3, TYPE<=5) [RHS<=0]` | #11790, #11853, #11854, #11981, #11983, #11984, #12377 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #11808 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #12178, #12275 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #12548 `REL-L <- (LANES<=1.2, LENGTH<=20, LOCATION<=4, TYPE<=4) [RHS<=0]` | #11830, #11942, #11943, #11944, #11945, #11969, #11970, #11982, #11999, #12000, #12183, #12310, #12318, #12330, #12385, #12388, #12432, #12434, #12436, #12437, #12550, #12551 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #11843 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=10, RIVER<=11, TYPE<=5) [RHS<=0]` | #11905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #11964 `REL-L <- (ERECTED<=12, ID<=1, LOCATION<=0) [RHS<=0]` | #11870, #12096, #12097, #12314, #12391, #12428, #12430, #12447, #12509, #12521 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #11915 `REL-L <- (ERECTED<=2, LENGTH<=120, LOCATION<=9, PURPOSE<=6, T-OR-D<=12) [RHS<=0]` | #11973, #12019, #12089, #12227, #12344 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #11921 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=10, RIVER<=11, TYPE<=5) [RHS<=0]` | #11985, #12374, #12378 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #11958 `REL-L <- (LANES<=1.2, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #12552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #11977 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=2, MATERIAL<=4) [RHS<=0]` | #12059, #12143, #12231, #12449, #12538 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #12012 `REL-L <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=10, LOCATION<=2) [RHS<=0]` | #12031 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #12050 `REL-L <- (ERECTED<=12, LENGTH<=0, LOCATION<=2) [RHS<=0]` | #12013, #12032, #12051, #12052, #12303, #12304, #12306 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #12090 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #12066, #12067, #12082, #12352, #12387, #12407, #12458, #12535 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #12075 `REL-L <- (LANES<=1.2, LENGTH<=0, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #12384, #12433 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #12426 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=10, LOCATION<=2, SPAN<=5) [RHS<=0]` | #12158, #12534 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #12347 `REL-L <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #12209, #12416 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #12269 `REL-L <- (ERECTED<=12, LENGTH<=120, LOCATION<=9, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #12328, #12338, #12409, #12474, #12476, #12490, #12494, #12497, #12539 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=REL-L, soglia 0 | #12281 `REL-L <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=2, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #12537 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #12444 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=60, LOCATION<=3, SPAN<=5, TYPE<=5) [RHS<=0]` | #12445 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #12532 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #12533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #12559 `TYPE <- (T-OR-D<=12) [RHS<=8]` | #12562, #12575 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #12570 `TYPE <- (CLEAR-G<=12, ID<=1, LOCATION<=2) [RHS<=8]` | #12567 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12815 `TYPE <- (LANES<=1.2, LOCATION<=0, MATERIAL<=2) [RHS<=7]` | #12577, #12679, #12697, #12832 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #12860 `TYPE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #12626, #12644, #12905 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12963 `TYPE <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=7]` | #12676, #12791, #12825, #12925 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #12751 `TYPE <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=100, LOCATION<=11) [RHS<=7]` | #12745, #12801, #12821, #12833, #12845, #12893, #12999, #13001, #13013 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 6 | #13044 `TYPE <- (ID<=2, LANES<=1.2, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #13301, #13375 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13206 `TYPE <- (ERECTED<=0, LANES<=1.2, REL-L<=0) [RHS<=6]` | #13083, #13127, #13207, #13222, #13223, #13243, #13247, #13318, #13410, #13594, #13612 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #13562 `TYPE <- (ERECTED<=1, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #13086, #13160, #13162, #13311, #13391, #13544 | condizione ridondante × 6 |
| RHS=TYPE, soglia 5 | #13749 `TYPE <- (CLEAR-G<=12, ID<=2, LANES<=1.2, LOCATION<=0, MATERIAL<=2) [RHS<=5]` | #13814 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #14297 `TYPE <- (CLEAR-G<=12, ID<=2, LANES<=0.9, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #14591 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 4838 | `PURPOSE <- (RIVER<=12) [RHS<=8]` | 536 |
| 4839 | `PURPOSE <- (T-OR-D<=12) [RHS<=8]` | 623 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 75.28%; il minimo è 75.28%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 14711 a 10238 regole riduce il termine quadratico di circa **2.1 volte** ((14711/10238)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 9072 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_56_5/soglia_12/rfd_potate_bridges_56_5_soglia_12.csv`
