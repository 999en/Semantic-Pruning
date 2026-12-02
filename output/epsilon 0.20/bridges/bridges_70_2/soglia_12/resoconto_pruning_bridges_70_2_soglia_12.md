# Potatura semantica delle RFD — bridges_70_2, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_bridges.csv`
- Dataset: `bridges_70_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 14711 |
| RFD dopo il pruning | 11775 |
| RFD rimosse | 2936 |
| Riduzione | 20.0% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 11775 |
| Cluster con più di una RFD | 582 |
| Cluster da una sola RFD | 11193 |
| RFD con donor set vuoto (non fuse) | 10962 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.56x |

## Lettura del risultato

La riduzione è 20.0% (2936 regole su 14711). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 582 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 4 regole; rappresentante scelta: #8768 `T-OR-D <- (LANES<=1.2, LENGTH<=120, RIVER<=1, TYPE<=5) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 8486 | `T-OR-D <- (ID<=2, LANES<=1.2, LENGTH<=120, RIVER<=11, TYPE<=5) [RHS<=0]` | 5 | 12 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 8768 | `T-OR-D <- (LANES<=1.2, LENGTH<=120, RIVER<=1, TYPE<=5) [RHS<=0]` | 4 | 12 | 0.0000 | 0.0000 | **rappresentante** |

La regola #8486 ha 5 attributi LHS contro 4 di #8768, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=LOCATION, soglia RHS=7. Cluster di 26 regole; rappresentante scelta: #3157 `LOCATION <- (LENGTH<=110, PURPOSE<=6, REL-L<=0, RIVER<=1, TYPE<=5) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3157 | `LOCATION <- (LENGTH<=110, PURPOSE<=6, REL-L<=0, RIVER<=1, TYPE<=5) [RHS<=7]` | 5 | 4 | 1.6000 | 0.0000 | **rappresentante** |
| 3158 | `LOCATION <- (LENGTH<=40, PURPOSE<=6, REL-L<=0, RIVER<=11, TYPE<=5) [RHS<=7]` | 5 | 4 | 1.6000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 3344 | `LOCATION <- (LANES<=1.2, LENGTH<=110, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=7]` | 5 | 6 | 4.9667 | 0.2000 | sbilanciata (somma distanze 4.9667 contro 1.6000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #3157 ha la somma di distanze minima (1.6000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #3344 (4.9667). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 12 | #2614 `LOCATION <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=7) [RHS<=12]` | #2507 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2508 `LOCATION <- (LANES<=1.2, LENGTH<=80, RIVER<=1, T-OR-D<=12) [RHS<=12]` | #2660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2509 `LOCATION <- (CLEAR-G<=12, ERECTED<=4, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=12]` | #2520, #2551, #2555, #2556, #2710, #2780, #2781 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 12 | #2731 `LOCATION <- (LENGTH<=70, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=12]` | #2510, #2511, #2514, #2533, #2586, #2603, #2643, #2739, #2759, #2775 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 12 | #2537 `LOCATION <- (ERECTED<=12, LENGTH<=70, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=12]` | #2512, #2513, #2605, #2606, #2675, #2676, #2677, #2678 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 12 | #2545 `LOCATION <- (LENGTH<=120, PURPOSE<=6, REL-L<=0, RIVER<=1, TYPE<=4) [RHS<=12]` | #2515, #2544, #2576, #2624, #2723, #2744, #2748 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 12 | #2572 `LOCATION <- (LANES<=1.2, LENGTH<=80, RIVER<=1, TYPE<=5) [RHS<=12]` | #2516, #2534, #2608, #2631, #2654, #2655 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 12 | #2517 `LOCATION <- (LENGTH<=80, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=12]` | #2557, #2580, #2640, #2653, #2674, #2681, #2690, #2752 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2518 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=110, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=12]` | #2632, #2704, #2734, #2763 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2577 `LOCATION <- (LANES<=1.2, LENGTH<=80, RIVER<=11, T-OR-D<=12, TYPE<=5) [RHS<=12]` | #2519, #2602, #2645, #2762 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 12 | #2697 `LOCATION <- (ERECTED<=7, LENGTH<=100, RIVER<=1, SPAN<=5) [RHS<=12]` | #2522, #2531, #2535, #2536, #2538, #2540, #2561, #2573, #2575, #2583, #2584, #2594, #2615, #2685, #2699 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2599 `LOCATION <- (LANES<=1.2, LENGTH<=110, PURPOSE<=6, RIVER<=1, T-OR-D<=12) [RHS<=12]` | #2523, #2598, #2600, #2620, #2622, #2641, #2652, #2705, #2735, #2749 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=LOCATION, soglia 12 | #2646 `LOCATION <- (ERECTED<=3, LENGTH<=120, REL-L<=0, TYPE<=5) [RHS<=12]` | #2524, #2525, #2554, #2558, #2569, #2571, #2609, #2667, #2760 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 12 | #2532 `LOCATION <- (ID<=1, LENGTH<=70, REL-L<=0, RIVER<=12, TYPE<=3) [RHS<=12]` | #2724, #2750, #2773 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #2592 `LOCATION <- (ERECTED<=1, LANES<=1.2, LENGTH<=120, TYPE<=4) [RHS<=12]` | #2539, #2559, #2574, #2638, #2657, #2698, #2728 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2725 `LOCATION <- (LENGTH<=20, PURPOSE<=6, RIVER<=11, SPAN<=5, T-OR-D<=12) [RHS<=12]` | #2542 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2709 `LOCATION <- (ERECTED<=7, LENGTH<=100, REL-L<=1, RIVER<=1) [RHS<=12]` | #2547 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2715 `LOCATION <- (ERECTED<=7, ID<=1, LENGTH<=120, RIVER<=1) [RHS<=12]` | #2550 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2579 `LOCATION <- (ERECTED<=1, LENGTH<=120, REL-L<=12, SPAN<=5, TYPE<=5) [RHS<=12]` | #2560, #2593, #2635, #2687, #2727 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2562 `LOCATION <- (ID<=2, LENGTH<=80, REL-L<=1, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=12]` | #2633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2564 `LOCATION <- (CLEAR-G<=12, ID<=2, LENGTH<=40, REL-L<=0, T-OR-D<=12, TYPE<=6) [RHS<=12]` | #2565, #2610 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #2566 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5) [RHS<=12]` | #2567, #2650 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2673 `LOCATION <- (LENGTH<=120, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=12]` | #2568, #2712 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2585 `LOCATION <- (ERECTED<=7, LENGTH<=110, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #2616, #2629, #2686, #2726 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2618 `LOCATION <- (ERECTED<=7, LENGTH<=120, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=12]` | #2587, #2619, #2662 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2637 `LOCATION <- (ERECTED<=1, LENGTH<=120, SPAN<=5, TYPE<=4) [RHS<=12]` | #2589, #2683, #2721, #2741 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 12 | #2590 `LOCATION <- (ERECTED<=5, LENGTH<=110, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=12]` | #2628, #2639, #2708 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2601 `LOCATION <- (CLEAR-G<=12, LENGTH<=10, RIVER<=11, SPAN<=5) [RHS<=12]` | #2702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2612 `LOCATION <- (LANES<=1.2, LENGTH<=110, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=12]` | #2761 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2617 `LOCATION <- (ERECTED<=1, LANES<=1.2, RIVER<=1, TYPE<=4) [RHS<=12]` | #2664, #2707, #2745 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 12 | #2642 `LOCATION <- (CLEAR-G<=12, ID<=2, LENGTH<=70, RIVER<=11, SPAN<=3, TYPE<=6) [RHS<=12]` | #2644, #2694, #2720 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2665 `LOCATION <- (ERECTED<=6, LANES<=1.2, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #2682, #2784 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2746 `LOCATION <- (ERECTED<=7, LANES<=1.2, LENGTH<=120, RIVER<=1) [RHS<=12]` | #2666 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2680 `LOCATION <- (ID<=2, LENGTH<=80, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=12]` | #2700, #2718, #2730, #2751, #2753, #2756, #2782 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #2689 `LOCATION <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, RIVER<=12, SPAN<=5, TYPE<=4) [RHS<=12]` | #2691, #2706, #2717 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #2711 `LOCATION <- (CLEAR-G<=12, LENGTH<=80, MATERIAL<=4, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=12]` | #2692, #2693, #2713 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #2732 `LOCATION <- (LANES<=1.2, LENGTH<=50, PURPOSE<=6, RIVER<=11, TYPE<=5) [RHS<=12]` | #2703, #2755 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2714 `LOCATION <- (LANES<=1.2, LENGTH<=120, PURPOSE<=6, REL-L<=1, RIVER<=1) [RHS<=12]` | #2758 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2733 `LOCATION <- (LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=12]` | #2783 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2736 `LOCATION <- (CLEAR-G<=12, ID<=2, LENGTH<=90, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=12]` | #2737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2772 `LOCATION <- (LENGTH<=100, REL-L<=1, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=12]` | #2738, #2771 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=LOCATION, soglia 12 | #2768 `LOCATION <- (CLEAR-G<=12, ID<=2, LANES<=1.2, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=12]` | #2774 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2786 `LOCATION <- (CLEAR-G<=12, LENGTH<=30, PURPOSE<=6, REL-L<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #2891 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2841 `LOCATION <- (LENGTH<=40, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=11]` | #2787, #2861, #2885 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2842 `LOCATION <- (ERECTED<=6, ID<=1, LENGTH<=120, RIVER<=1) [RHS<=11]` | #2788, #2789, #2790, #2799, #2814, #2823, #2824, #2825, #2843, #2860, #2916 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2855 `LOCATION <- (LENGTH<=50, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=11]` | #2791, #2793, #2796, #2817, #2845, #2875, #2877, #2918, #2919, #2921 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 11 | #2792 `LOCATION <- (ID<=1, LENGTH<=90, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #2878, #2920 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #2830 `LOCATION <- (ERECTED<=7, LENGTH<=90, RIVER<=1, SPAN<=5) [RHS<=11]` | #2794, #2795, #2809, #2810, #2811, #2812, #2813, #2815, #2818, #2819, #2820, #2821, #2822, #2835, #2853, #2854, #2866, #2867, #2879, #2880, #2894, #2903, #2905 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2797 `LOCATION <- (ID<=1, LANES<=1.2, PURPOSE<=6, REL-L<=12, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=11]` | #2881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2871 `LOCATION <- (LANES<=1.2, LENGTH<=40, MATERIAL<=4, REL-L<=0, TYPE<=6) [RHS<=11]` | #2801, #2802, #2857, #2883, #2901, #2906 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2897 `LOCATION <- (LENGTH<=50, REL-L<=1, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=11]` | #2803, #2851 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #2804 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=11]` | #2828, #2872, #2884 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2850 `LOCATION <- (ERECTED<=6, LANES<=1.2, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=11]` | #2806, #2827, #2840, #2852, #2856, #2868, #2869, #2882, #2907, #2908, #2914, #2915 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 11 | #2807 `LOCATION <- (CLEAR-G<=12, ID<=1, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=11]` | #2870 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2898 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, PURPOSE<=6, REL-L<=0, SPAN<=5, TYPE<=6) [RHS<=11]` | #2816 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2826 `LOCATION <- (ERECTED<=12, ID<=1, LANES<=1.2, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=11]` | #2899 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2829 `LOCATION <- (LANES<=1.2, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=11]` | #2892 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2839 `LOCATION <- (ERECTED<=12, ID<=1, LANES<=1.2, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=11]` | #2896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2849 `LOCATION <- (ERECTED<=5, LANES<=1.2, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=11]` | #2912 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2863 `LOCATION <- (ID<=1, LENGTH<=100, RIVER<=11, TYPE<=5) [RHS<=11]` | #2864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2911 `LOCATION <- (ERECTED<=6, LANES<=1.2, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=11]` | #2873, #2902 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #2910 `LOCATION <- (ERECTED<=7, LANES<=1.2, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=11]` | #2874 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2876 `LOCATION <- (ID<=2, LENGTH<=40, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=11]` | #2917, #2922 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #2966 `LOCATION <- (ERECTED<=5, LANES<=1.2, MATERIAL<=4, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=10]` | #2924, #2925, #2938, #2939, #2942, #2944, #2945, #2949, #2950, #2963, #2967, #2968 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #2957 `LOCATION <- (ERECTED<=1, LENGTH<=120, REL-L<=1, TYPE<=5) [RHS<=10]` | #2930, #2934, #2936, #2952, #2956, #2960 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 10 | #2932 `LOCATION <- (CLEAR-G<=12, ID<=1, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=10]` | #2970 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #2964 `LOCATION <- (ID<=1, LANES<=1.2, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=10]` | #2940, #2946 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 9 | #2987 `LOCATION <- (LANES<=1.2, LENGTH<=50, RIVER<=1) [RHS<=9]` | #2981 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 9 | #2989 `LOCATION <- (ERECTED<=3, LANES<=1.2, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=9]` | #2991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #2995 `LOCATION <- (CLEAR-G<=12, ERECTED<=3, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #2996, #3025, #3026, #3068 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #3039 `LOCATION <- (ERECTED<=2, LENGTH<=120, REL-L<=0, TYPE<=5) [RHS<=8]` | #2998, #3000, #3002, #3007, #3008, #3010, #3011, #3018, #3022, #3027, #3032, #3033, #3037, #3044, #3047, #3051, #3052, #3054, #3062, #3077, #3083, #3087 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #2999 `LOCATION <- (LANES<=1.2, LENGTH<=50, RIVER<=1, T-OR-D<=12) [RHS<=8]` | #3049 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #3001 `LOCATION <- (LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=8]` | #3006, #3012, #3019, #3028, #3038, #3043, #3055, #3059, #3060, #3067, #3074, #3075, #3080 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 8 | #3004 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=8]` | #3009, #3017, #3034, #3046, #3057, #3058, #3064, #3085 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=LOCATION, soglia 8 | #3013 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=8]` | #3031, #3045, #3056, #3073, #3078, #3079, #3081, #3082, #3086, #3088, #3089, #3091 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 8 | #3015 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=70, PURPOSE<=6, TYPE<=3) [RHS<=8]` | #3016, #3063 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 8 | #3023 `LOCATION <- (LANES<=1.2, LENGTH<=50, RIVER<=11, TYPE<=5) [RHS<=8]` | #3035, #3069, #3071 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 8 | #3030 `LOCATION <- (LANES<=1.2, LENGTH<=70, MATERIAL<=4, REL-L<=0, TYPE<=5) [RHS<=8]` | #3024, #3066 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=LOCATION, soglia 8 | #3029 `LOCATION <- (ID<=1, LENGTH<=90, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #3053 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #3036 `LOCATION <- (LANES<=1.2, LENGTH<=40, PURPOSE<=6, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=8]` | #3061 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #3040 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=8]` | #3070 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3434 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=40, PURPOSE<=6) [RHS<=7]` | #3093, #3094, #3101, #3128, #3139, #3168, #3171, #3197, #3287, #3359, #3367, #3369, #3413, #3423 | condizione ridondante × 14 |
| RHS=LOCATION, soglia 7 | #3119 `LOCATION <- (ID<=1, LENGTH<=80, MATERIAL<=4, RIVER<=11, TYPE<=5) [RHS<=7]` | #3095, #3124, #3138, #3141, #3169, #3180, #3270, #3331, #3332, #3333, #3334, #3336, #3354, #3360, #3368, #3422, #3428 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=LOCATION, soglia 7 | #3234 `LOCATION <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=7]` | #3096, #3113, #3122, #3132, #3363 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 7 | #3099 `LOCATION <- (LANES<=1.2, LENGTH<=40, RIVER<=1, T-OR-D<=12) [RHS<=7]` | #3289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3100 `LOCATION <- (LANES<=1.2, LENGTH<=20, RIVER<=11, T-OR-D<=12) [RHS<=7]` | #3290 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3279 `LOCATION <- (ERECTED<=7, LENGTH<=30, RIVER<=1) [RHS<=7]` | #3103, #3105, #3109, #3148, #3179, #3212, #3265, #3375, #3415 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 7 | #3236 `LOCATION <- (LENGTH<=100, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=7]` | #3106, #3107, #3108, #3222, #3227, #3237, #3394, #3409, #3432 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=LOCATION, soglia 7 | #3111 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=110, RIVER<=11, TYPE<=5) [RHS<=7]` | #3118, #3121, #3146, #3147, #3218, #3436, #3437 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #3157 `LOCATION <- (LENGTH<=110, PURPOSE<=6, REL-L<=0, RIVER<=1, TYPE<=5) [RHS<=7]` | #3112, #3114, #3140, #3155, #3158, #3159, #3187, #3195, #3209, #3219, #3245, #3246, #3247, #3291, #3299, #3300, #3301, #3321, #3322, #3341, #3344, #3382, #3383, #3390, #3391 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=LOCATION, soglia 7 | #3117 `LOCATION <- (LENGTH<=40, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #3126, #3149, #3163, #3176, #3192, #3257, #3288, #3315, #3347, #3351, #3387, #3398, #3406, #3420 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3151 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=40, RIVER<=11) [RHS<=7]` | #3120, #3144, #3172, #3252 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #3123 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #3175, #3249, #3253, #3411 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #3127 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=100, REL-L<=0, SPAN<=5) [RHS<=7]` | #3365 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3129 `LOCATION <- (LANES<=1.2, LENGTH<=120, PURPOSE<=6, REL-L<=0, RIVER<=1, T-OR-D<=12) [RHS<=7]` | #3196, #3223, #3310, #3349 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #3134 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, REL-L<=1) [RHS<=7]` | #3248, #3251, #3401 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3135 `LOCATION <- (LENGTH<=50, MATERIAL<=4, REL-L<=1, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=7]` | #3213, #3224, #3242, #3273, #3277, #3278, #3308, #3309, #3312, #3313, #3320, #3350, #3371, #3372, #3386, #3430 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LOCATION, soglia 7 | #3145 `LOCATION <- (ID<=2, LENGTH<=80, REL-L<=0, RIVER<=11, TYPE<=5) [RHS<=7]` | #3156, #3186, #3208, #3220, #3221, #3226, #3250, #3258, #3339, #3370, #3376, #3396 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=LOCATION, soglia 7 | #3152 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=110, RIVER<=1) [RHS<=7]` | #3262 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3160 `LOCATION <- (CLEAR-G<=12, ID<=2, LANES<=1.2, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=7]` | #3238 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3164 `LOCATION <- (LANES<=1.2, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | #3165, #3170, #3217, #3228, #3340, #3408 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=LOCATION, soglia 7 | #3417 `LOCATION <- (LENGTH<=100, REL-L<=0, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=7]` | #3178, #3194, #3316, #3400 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #3184 `LOCATION <- (LANES<=1.2, LENGTH<=40, RIVER<=11, TYPE<=5) [RHS<=7]` | #3216, #3281, #3342 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #3198 `LOCATION <- (LANES<=1.2, LENGTH<=40, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=7]` | #3266, #3318, #3364, #3397, #3403, #3426 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 7 | #3201 `LOCATION <- (ERECTED<=5, LENGTH<=90, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=7]` | #3203, #3232, #3233, #3239, #3240, #3254, #3255, #3259, #3260, #3381 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3348 `LOCATION <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6, REL-L<=1, RIVER<=12, SPAN<=5, TYPE<=6) [RHS<=7]` | #3207, #3324 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #3230 `LOCATION <- (ERECTED<=12, LENGTH<=30, RIVER<=11, TYPE<=6) [RHS<=7]` | #3388, #3389 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #3268 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=40, PURPOSE<=6, TYPE<=4) [RHS<=7]` | #3325 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3280 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=70, PURPOSE<=6, T-OR-D<=12) [RHS<=7]` | #3402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3302 `LOCATION <- (ID<=2, LENGTH<=40, REL-L<=0, RIVER<=11, T-OR-D<=12, TYPE<=6) [RHS<=7]` | #3303 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3317 `LOCATION <- (ID<=1, LENGTH<=90, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=7]` | #3314, #3374, #3377 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #3319 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, REL-L<=12, SPAN<=5) [RHS<=7]` | #3421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3323 `LOCATION <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6, RIVER<=12, SPAN<=5, TYPE<=5) [RHS<=7]` | #3337, #3356, #3410, #3433 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3460 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=60, REL-L<=0, SPAN<=5) [RHS<=6]` | #3451, #3505, #3527, #3604, #3706, #3708, #3711, #3807, #3842, #3867, #3869 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 6 | #3466 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=6]` | #3502, #3559, #3560, #3585 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 6 | #3500 `LOCATION <- (LANES<=1.2, LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=6]` | #3467, #3475, #3487, #3488, #3501, #3518, #3538, #3544, #3547, #3572, #3586, #3588, #3655, #3690, #3692, #3709, #3718, #3728, #3732, #3759, #3770, #3793, #3795, #3800, #3819, #3822, #3824, #3831, #3870, #3883, #3884, #3885, #3886, #3887 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3524 `LOCATION <- (ID<=2, LENGTH<=100, REL-L<=0, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=6]` | #3476, #3530, #3569, #3704, #3707, #3740, #3743, #3788, #3808, #3841, #3843, #3894, #3895 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3658 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #3485, #3495, #3503, #3548, #3561, #3620, #3631, #3636, #3650, #3663, #3689, #3726, #3729, #3768, #3820, #3855 | condizione ridondante × 16 |
| RHS=LOCATION, soglia 6 | #3868 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=110, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=6]` | #3509, #3577, #3712, #3737, #3755, #3789, #3805, #3806, #3890, #3891 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 6 | #3871 `LOCATION <- (LENGTH<=70, REL-L<=0, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=6]` | #3511, #3528, #3543, #3546, #3549, #3582, #3587, #3609, #3688, #3691, #3693, #3713, #3719, #3731, #3733, #3734, #3760, #3792, #3794, #3796, #3802, #3821, #3823, #3829, #3848 | condizione ridondante × 25 |
| RHS=LOCATION, soglia 6 | #3529 `LOCATION <- (ID<=2, LENGTH<=110, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=6]` | #3710, #3742, #3810 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 6 | #3581 `LOCATION <- (ERECTED<=3, LANES<=1.2, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #3541, #3542, #3598, #3599, #3600, #3640, #3641, #3645, #3761, #3762, #3763, #3799, #3876, #3877 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LOCATION, soglia 6 | #3610 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, PURPOSE<=6, REL-L<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #3589, #3757 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3832 `LOCATION <- (ERECTED<=10, LANES<=1.2, LENGTH<=90, RIVER<=1) [RHS<=6]` | #3627 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #3722 `LOCATION <- (LANES<=1.2, LENGTH<=70, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #3723, #3830, #3844 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3727 `LOCATION <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6, RIVER<=12, SPAN<=5, TYPE<=4) [RHS<=6]` | #3730, #3747, #3756, #3839, #3857 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #3898 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=70, PURPOSE<=6, RIVER<=12, SPAN<=5) [RHS<=5]` | #3991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #4031 `LOCATION <- (LANES<=1.2, LENGTH<=40, PURPOSE<=6, SPAN<=5, TYPE<=3) [RHS<=5]` | #3899, #3918, #3972, #4003, #4016, #4054, #4055, #4065, #4066 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 5 | #3950 `LOCATION <- (LANES<=1.2, LENGTH<=40, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=5]` | #3903, #4018, #4032 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #4035 `LOCATION <- (CLEAR-G<=12, LENGTH<=30, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=5]` | #3916, #3978 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 5 | #3919 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=40, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=5]` | #3993 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #4020 `LOCATION <- (ERECTED<=2, LANES<=1.2, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=5]` | #3935, #3936, #3937, #3938, #3939, #3952, #3960, #3983, #3984, #4036, #4037, #4039 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 5 | #4072 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=10, PURPOSE<=6, TYPE<=5) [RHS<=5]` | #4073 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #4075 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=4]` | #4158, #4231, #4256 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #4127 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=70, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=4]` | #4100, #4101, #4196, #4281, #4302, #4313 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #4128 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=40, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=4]` | #4280, #4301, #4312 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 3 | #4466 `LOCATION <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=0, RIVER<=11) [RHS<=3]` | #4387, #4416 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 3 | #4459 `LOCATION <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=30, PURPOSE<=6, T-OR-D<=12) [RHS<=3]` | #4444, #4460 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 2 | #4549 `LOCATION <- (CLEAR-G<=12, ERECTED<=2, LENGTH<=30, PURPOSE<=6, T-OR-D<=12) [RHS<=2]` | #4551, #4721 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 8 | #4839 `PURPOSE <- (T-OR-D<=12) [RHS<=8]` | #4840, #4843, #4844, #4845, #4847, #4848 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 7 | #4858 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, RIVER<=11, T-OR-D<=12) [RHS<=7]` | #4851, #4877, #4895, #4922, #4936, #4962 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5007 `PURPOSE <- (LENGTH<=40, REL-L<=0, TYPE<=5) [RHS<=7]` | #4852, #4862, #4934, #4956 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #4853 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #4854, #4892, #4987 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4856 `PURPOSE <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=120, TYPE<=5) [RHS<=7]` | #4912, #4943, #4944, #4955 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 7 | #4857 `PURPOSE <- (ERECTED<=0, ID<=1) [RHS<=7]` | #4901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5014 `PURPOSE <- (ERECTED<=6, LOCATION<=12, SPAN<=3) [RHS<=7]` | #4859, #4931, #4945 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #4875 `PURPOSE <- (ERECTED<=2, LOCATION<=12, MATERIAL<=2) [RHS<=7]` | #4861, #4903, #4919, #4940, #4967, #4970, #4975, #5001 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4872 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #4914, #4941, #4953, #4978, #5006 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4873 `PURPOSE <- (ERECTED<=3, LOCATION<=7, MATERIAL<=4) [RHS<=7]` | #4878, #4881, #4918, #4926, #4929, #4960, #4968, #4971, #5000 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #4874 `PURPOSE <- (ERECTED<=4, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #4879, #4969 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4958 `PURPOSE <- (CLEAR-G<=12, ERECTED<=2, LOCATION<=12) [RHS<=7]` | #4880, #4927, #4985, #5027 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #4897 `PURPOSE <- (LENGTH<=20, LOCATION<=12, MATERIAL<=2) [RHS<=7]` | #4947, #5025 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #4899 `PURPOSE <- (LENGTH<=90, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #4904, #4949 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4900 `PURPOSE <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=12, TYPE<=5) [RHS<=7]` | #4972, #4973, #4992 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #5028 `PURPOSE <- (ERECTED<=1, SPAN<=5) [RHS<=7]` | #4905, #4906 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4942 `PURPOSE <- (CLEAR-G<=12, ERECTED<=1) [RHS<=7]` | #4908, #4920, #5020 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #5024 `PURPOSE <- (ERECTED<=6, RIVER<=11, SPAN<=3) [RHS<=7]` | #4909, #4961, #5010 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #4999 `PURPOSE <- (ERECTED<=3, MATERIAL<=4, RIVER<=11, T-OR-D<=12) [RHS<=7]` | #4911, #4954, #4963, #4998 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4915 `PURPOSE <- (ERECTED<=2, RIVER<=11, TYPE<=7) [RHS<=7]` | #4925, #4957, #4991, #4996 | sbilanciata × 4 |
| RHS=PURPOSE, soglia 7 | #4921 `PURPOSE <- (ERECTED<=4, RIVER<=11, T-OR-D<=12, TYPE<=5) [RHS<=7]` | #5003, #5017 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #5023 `PURPOSE <- (ERECTED<=4, RIVER<=11, SPAN<=5) [RHS<=7]` | #4935 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4976 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #4939, #4952 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4979 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #5008 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #5013 `PURPOSE <- (ERECTED<=4, LOCATION<=12, SPAN<=5) [RHS<=7]` | #4994 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #5033 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #5034, #5035, #5036, #5037, #5039, #5041, #5042, #5043, #5044, #5045, #5046, #5047, #5048, #5049, #5050, #5051, #5052, #5053, #5054, #5055, #5056, #5057, #5058, #5059, #5060, #5061, #5062, #5063, #5064, #5065, #5066, #5067, #5068, #5069, #5070, #5071, #5072 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=PURPOSE, soglia 4 | #5073 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #5074, #5075, #5076, #5077, #5078, #5080, #5081, #5082, #5083, #5084, #5085, #5086, #5087, #5088, #5090, #5091, #5092, #5093, #5094, #5095, #5096, #5097, #5098, #5099, #5100, #5102, #5103 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 0 | #5113 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=120, LOCATION<=4) [RHS<=0]` | #5178, #5179, #5194, #5205, #5428, #5429, #5579, #5632, #5706, #5725 | condizione ridondante × 10 |
| RHS=PURPOSE, soglia 0 | #5130 `PURPOSE <- (LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=0]` | #5313, #5379, #5520, #5787 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5133 `PURPOSE <- (ERECTED<=0, LANES<=1.2, REL-L<=0, T-OR-D<=12) [RHS<=0]` | #5191, #5284, #5402, #5546, #5738 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5136 `PURPOSE <- (ERECTED<=0, ID<=1, LANES<=1.2, MATERIAL<=4) [RHS<=0]` | #5154, #5164, #5250, #5375, #5387, #5467, #5468, #5528, #5547, #5616, #5666, #5667, #5689, #5739 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #5189 `PURPOSE <- (ERECTED<=12, ID<=1, LANES<=0.9, LENGTH<=120, LOCATION<=5) [RHS<=0]` | #5768 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #5243 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=120, LOCATION<=5, SPAN<=5) [RHS<=0]` | #5302, #5766 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #5490 `PURPOSE <- (ERECTED<=8, LANES<=0.9, LENGTH<=120, LOCATION<=5) [RHS<=0]` | #5249, #5312, #5650, #5682 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #5256 `PURPOSE <- (CLEAR-G<=12, LANES<=0.9, LOCATION<=0, REL-L<=12) [RHS<=0]` | #5552, #5562 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5348 `PURPOSE <- (ID<=1, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #5279, #5334, #5339, #5362, #5365, #5391, #5417, #5418, #5456, #5457, #5471, #5537, #5538, #5662, #5678, #5679, #5780 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5376 `PURPOSE <- (CLEAR-G<=12, ID<=1, LANES<=0.9, LENGTH<=120, LOCATION<=5) [RHS<=0]` | #5572 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5612 `PURPOSE <- (ERECTED<=6, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=12, T-OR-D<=12) [RHS<=0]` | #5407, #5411, #5544 | condizione ridondante × 3 |
| RHS=LENGTH, soglia 20 | #5982 `LENGTH <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=12) [RHS<=20]` | #5968 | condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #6218 `LANES <- (CLEAR-G<=12, ERECTED<=9, LENGTH<=70, LOCATION<=6) [RHS<=1]` | #6220, #6298, #6355, #6406, #6426, #6427, #6428, #6435, #6492, #6494 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #7317 `LANES <- (CLEAR-G<=12, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #6535, #6582, #6613, #6614, #6639, #6640, #6835, #6903, #7114, #7232, #7262, #7408, #7418, #7462, #7577 | condizione ridondante × 15 |
| RHS=LANES, soglia 0 | #7180 `LANES <- (CLEAR-G<=12, ERECTED<=9, LENGTH<=90, LOCATION<=6, TYPE<=5) [RHS<=0]` | #6560, #6570, #6597, #6598, #6609, #6669, #6712, #6970, #6971, #6972, #6973, #6975, #7064, #7166, #7167, #7168, #7169, #7181, #7182, #7183, #7235, #7236, #7237, #7238, #7239, #7243, #7244, #7245, #7288, #7299, #7314, #7315, #7344, #7373, #7410, #7412, #7415, #7438, #7439, #7440, #7441, #7487, #7599, #7602, #7703, #7705, #7706 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=LANES, soglia 0 | #6978 `LANES <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #7117 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7816 `CLEAR-G <- (ERECTED<=11, LENGTH<=40, PURPOSE<=7, TYPE<=5) [RHS<=0]` | #7732, #7831, #8046, #8153, #8221, #8387 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #7733 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #7895, #8345 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #7734 `CLEAR-G <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #7766, #7767, #7800, #7874, #7919, #7972, #8069, #8326 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7737 `CLEAR-G <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #8185 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8016 `CLEAR-G <- (ERECTED<=7, LENGTH<=10, LOCATION<=12) [RHS<=0]` | #7738, #7741, #7787, #7803, #7810, #7840, #7856, #7886, #7890, #7943, #7947, #7960, #7988, #7989, #8044, #8104, #8111, #8114, #8126, #8157, #8230, #8265, #8293, #8298, #8301, #8323, #8385, #8424 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7739 `CLEAR-G <- (LENGTH<=30, LOCATION<=7, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #7797, #7799, #8145 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #8015 `CLEAR-G <- (ERECTED<=2, LENGTH<=70, LOCATION<=12) [RHS<=0]` | #7742, #7756, #7761, #7762, #7779, #7793, #7808, #7826, #7857, #7873, #7877, #7922, #7924, #7927, #7931, #7944, #7949, #7954, #7955, #7957, #8005, #8080, #8093, #8096, #8098, #8125, #8178, #8347, #8353, #8391 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #7984 `CLEAR-G <- (ERECTED<=12, ID<=1, LENGTH<=50, RIVER<=1) [RHS<=0]` | #7743, #7828, #7835, #7910, #7985, #7986, #8032, #8053, #8115, #8138, #8159, #8161 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #7746 `CLEAR-G <- (ID<=1, LENGTH<=40, RIVER<=11, SPAN<=5) [RHS<=0]` | #7776, #7790, #7795, #7825, #7918, #7945, #7970, #7987, #8260, #8294, #8418, #8419 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #7878 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #7758, #7759, #7805, #7813, #7879, #7953, #8059, #8253, #8299 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7763 `CLEAR-G <- (ERECTED<=7, LENGTH<=50, RIVER<=1) [RHS<=0]` | #7764, #7765, #7784, #7785, #7788, #7844, #7866, #7871, #7913, #7915, #7916, #7923, #7939, #7940, #7950, #7951, #7997, #7999, #8001, #8006, #8018, #8019, #8042, #8051, #8052, #8067, #8146, #8163, #8165, #8167, #8170, #8173, #8192, #8194, #8196, #8197, #8198, #8213, #8214, #8215, #8255, #8295, #8364, #8365, #8367, #8370, #8432 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #7846 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | #7769, #7781, #7794, #7798, #7832, #7859, #7860, #7865, #7882, #7948, #8028, #8038, #8048, #8049, #8078, #8084, #8089, #8128, #8182, #8222, #8229, #8238, #8257, #8258, #8309, #8327, #8332, #8333, #8362, #8399, #8414 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=CLEAR-G, soglia 0 | #8087 `CLEAR-G <- (LENGTH<=40, LOCATION<=12, REL-L<=0, TYPE<=7) [RHS<=0]` | #7770, #7772, #7791, #7864, #8076, #8088 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8274 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #7771, #7780, #7801, #8075, #8329, #8350 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #7849 `CLEAR-G <- (LENGTH<=30, MATERIAL<=4, RIVER<=1, TYPE<=5) [RHS<=0]` | #7777, #8310, #8334 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7815 `CLEAR-G <- (ERECTED<=12, LENGTH<=30, PURPOSE<=7, TYPE<=6) [RHS<=0]` | #7778, #7964, #8373 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8017 `CLEAR-G <- (ERECTED<=7, LENGTH<=70, LOCATION<=3) [RHS<=0]` | #7782, #7783, #7843, #7914, #7967, #8000, #8095, #8164, #8193, #8219 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8123 `CLEAR-G <- (ERECTED<=11, LENGTH<=40, LOCATION<=12, PURPOSE<=7) [RHS<=0]` | #7786, #7966, #7996 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #8250 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #7796, #7820, #7845, #7848, #7961, #8002, #8160, #8303 | condizione ridondante × 8 |
| RHS=CLEAR-G, soglia 0 | #7842 `CLEAR-G <- (ERECTED<=11, LENGTH<=70, LOCATION<=12, REL-L<=0) [RHS<=0]` | #7807, #7909, #8109, #8131, #8168, #8169, #8171, #8179, #8263, #8268, #8277, #8410 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=CLEAR-G, soglia 0 | #7932 `CLEAR-G <- (LANES<=1.2, LENGTH<=70, LOCATION<=7, REL-L<=0, TYPE<=7) [RHS<=0]` | #7809, #7876, #7936, #7977, #7978, #8011 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #7905 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #7823, #7830, #7894, #8045, #8047, #8220, #8223, #8311, #8335, #8344, #8346, #8384, #8388 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7906 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #7824, #7880, #8422 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #7829 `CLEAR-G <- (LANES<=1.2, LENGTH<=40, MATERIAL<=4, T-OR-D<=12, TYPE<=6) [RHS<=0]` | #8206, #8289 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7833 `CLEAR-G <- (ERECTED<=12, LENGTH<=40, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #7834 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8402 `CLEAR-G <- (LENGTH<=70, REL-L<=1, SPAN<=3, TYPE<=3) [RHS<=0]` | #7858, #7907, #7920, #8022, #8201 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #8336 `CLEAR-G <- (ERECTED<=11, LENGTH<=40, REL-L<=0) [RHS<=0]` | #7870, #8203, #8204, #8278, #8315, #8372 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #7891 `CLEAR-G <- (LENGTH<=40, LOCATION<=12, SPAN<=3, TYPE<=4) [RHS<=0]` | #7917, #7929, #7975, #8037, #8202, #8403 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #8359 `CLEAR-G <- (LENGTH<=10, LOCATION<=7, MATERIAL<=4, PURPOSE<=6) [RHS<=0]` | #7898, #8033, #8060, #8142, #8269, #8319, #8404, #8421 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8134 `CLEAR-G <- (ERECTED<=12, LANES<=1.2, LOCATION<=1, TYPE<=5) [RHS<=0]` | #7899, #7956, #7983, #8149, #8150, #8228, #8358 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #7982 `CLEAR-G <- (LANES<=1.2, LENGTH<=40, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=0]` | #7900, #8004, #8290 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #7921 `CLEAR-G <- (ID<=2, LENGTH<=20, MATERIAL<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #8288, #8406 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #7928 `CLEAR-G <- (ID<=1, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #7974, #8210 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #8120 `CLEAR-G <- (ERECTED<=3, LENGTH<=70, LOCATION<=12, PURPOSE<=7) [RHS<=0]` | #7938, #8383 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #7958 `CLEAR-G <- (LANES<=1.2, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #8183, #8374 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #8008 `CLEAR-G <- (LENGTH<=30, LOCATION<=12, MATERIAL<=2, T-OR-D<=12) [RHS<=0]` | #7962, #8139, #8177, #8187, #8380 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #8413 `CLEAR-G <- (ERECTED<=12, LENGTH<=30, REL-L<=12, TYPE<=6) [RHS<=0]` | #7965 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8121 `CLEAR-G <- (ERECTED<=12, LENGTH<=70, LOCATION<=3, PURPOSE<=7) [RHS<=0]` | #7971 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #7976 `CLEAR-G <- (LANES<=1.2, LOCATION<=1, MATERIAL<=4, REL-L<=12, TYPE<=5) [RHS<=0]` | #8184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8009 `CLEAR-G <- (LENGTH<=70, LOCATION<=2, MATERIAL<=4, T-OR-D<=12) [RHS<=0]` | #8122, #8352, #8366 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8010 `CLEAR-G <- (LENGTH<=30, LOCATION<=3, MATERIAL<=4, T-OR-D<=12) [RHS<=0]` | #8176, #8216, #8247 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #8420 `CLEAR-G <- (ID<=1, LENGTH<=40, LOCATION<=8, SPAN<=5) [RHS<=0]` | #8023, #8034, #8186, #8394 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #8071 `CLEAR-G <- (LENGTH<=20, LOCATION<=12, SPAN<=3, T-OR-D<=12, TYPE<=7) [RHS<=0]` | #8175, #8233, #8236, #8256 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #8129 `CLEAR-G <- (LENGTH<=70, LOCATION<=12, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #8148, #8296, #8348 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #8130 `CLEAR-G <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #8368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8279 `CLEAR-G <- (ERECTED<=12, LENGTH<=70, RIVER<=11, TYPE<=5) [RHS<=0]` | #8180, #8181, #8205, #8242, #8262, #8264, #8280, #8281, #8284, #8286, #8287, #8297, #8308, #8371, #8411 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #8207 `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, RIVER<=11, T-OR-D<=12) [RHS<=0]` | #8211, #8212 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #8271 `CLEAR-G <- (LENGTH<=40, LOCATION<=12, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #8273, #8328, #8349 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8304 `CLEAR-G <- (ID<=1, LENGTH<=50, MATERIAL<=4, RIVER<=1) [RHS<=0]` | #8305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8435 `T-OR-D <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #8433, #8445, #8446, #8466, #8473, #8507, #8529, #8542, #8554, #8561, #8599, #8666, #8709, #8909 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #8434 `T-OR-D <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8750, #8751, #8776, #8891 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #8454 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=4, PURPOSE<=6, REL-L<=12, TYPE<=5) [RHS<=0]` | #8436, #8438, #8442, #8443, #8456, #8470, #8478, #8586, #8791, #8973, #9031, #9033 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #9081 `T-OR-D <- (ID<=1, LENGTH<=10, LOCATION<=7) [RHS<=0]` | #8440, #8495, #8638, #8839, #8866, #8989, #9088, #9089 | condizione ridondante × 8 |
| RHS=T-OR-D, soglia 0 | #8444 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #8441, #8455, #8481, #8530, #8596, #8748 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #8447 `T-OR-D <- (ERECTED<=12, LENGTH<=20, SPAN<=5) [RHS<=0]` | #8493, #8906 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8450 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=12) [RHS<=0]` | #8448, #8497, #8736 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8457 `T-OR-D <- (LANES<=1.2, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #8449 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8451 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #8471, #8476, #8484, #8494, #8502, #8527, #8585, #8594, #8650, #8944 | condizione ridondante × 10 |
| RHS=T-OR-D, soglia 0 | #8452 `T-OR-D <- (LENGTH<=0, LOCATION<=12, TYPE<=5) [RHS<=0]` | #8453, #8477, #8485, #8570, #8654, #8684, #8719, #8766, #8841, #8852, #8994, #9040 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8458 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=120, LOCATION<=7) [RHS<=0]` | #8609, #8626, #8663, #8677 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8541 `T-OR-D <- (CLEAR-G<=12, LENGTH<=30, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #8459, #8462, #8463, #8482, #8489, #8509, #8573, #8574, #8577, #8664, #8727, #8931, #8939, #8951, #8953 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8567 `T-OR-D <- (ERECTED<=7, ID<=1, LENGTH<=70, TYPE<=5) [RHS<=0]` | #8460, #8968 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8464 `T-OR-D <- (CLEAR-G<=12, ERECTED<=7, LENGTH<=120, LOCATION<=12, TYPE<=6) [RHS<=0]` | #8465, #8472, #8491, #8498, #8510, #8551, #8589, #8657, #8691, #8969 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8467 `T-OR-D <- (ERECTED<=12, LENGTH<=20, RIVER<=11) [RHS<=0]` | #8605, #8661, #8737, #9082 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9053 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=50, SPAN<=5) [RHS<=0]` | #8468, #8723, #8735, #8747 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8746 `T-OR-D <- (ERECTED<=11, LANES<=1.2, LOCATION<=0) [RHS<=0]` | #8480, #8718, #8817, #8933, #8996, #9030, #9070 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8584 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=10, RIVER<=12, TYPE<=5) [RHS<=0]` | #8483, #8490, #8501, #8532, #8749, #8943 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8768 `T-OR-D <- (LANES<=1.2, LENGTH<=120, RIVER<=1, TYPE<=5) [RHS<=0]` | #8486, #8583, #8734 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8544 `T-OR-D <- (ERECTED<=4, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #8487, #8526, #8611, #8707, #8767, #8769, #8884, #8889, #8911, #8914, #8918, #8984 | condizione ridondante × 9; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9083 `T-OR-D <- (CLEAR-G<=12, LENGTH<=20, TYPE<=4) [RHS<=0]` | #8488, #8546, #8741, #8771, #8919, #9084 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8492 `T-OR-D <- (ERECTED<=9, ID<=1, LANES<=1.2, LENGTH<=120) [RHS<=0]` | #8698, #8816, #8877 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8496 `T-OR-D <- (ID<=2, LENGTH<=30, SPAN<=5, TYPE<=4) [RHS<=0]` | #8499, #8511, #8525, #8536, #8582, #8667, #8704, #8745, #8796, #8901, #8972 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #8500 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=6, REL-L<=12, RIVER<=12) [RHS<=0]` | #8512, #8523, #8618, #8621, #8694, #8971 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8945 `T-OR-D <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=80, LOCATION<=4, TYPE<=6) [RHS<=0]` | #8503, #8681 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8524 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #8505, #8635, #8740, #9054 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8506 `T-OR-D <- (ERECTED<=12, ID<=1, LENGTH<=120, LOCATION<=12, TYPE<=5) [RHS<=0]` | #8762, #9005 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #9086 `T-OR-D <- (LENGTH<=0, LOCATION<=12, PURPOSE<=6) [RHS<=0]` | #8508, #8964 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8513 `T-OR-D <- (CLEAR-G<=12, LENGTH<=40, LOCATION<=5, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #8869, #8917, #8929, #9017 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8538 `T-OR-D <- (LENGTH<=10, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #8514, #8597, #8598, #8685, #8849, #8854, #8896, #8898 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8515 `T-OR-D <- (CLEAR-G<=12, ERECTED<=2, LANES<=1.2, LOCATION<=4, REL-L<=1) [RHS<=0]` | #8528, #8557, #8636, #8903, #9076 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #8537 `T-OR-D <- (CLEAR-G<=12, ERECTED<=2, LANES<=1.2, LOCATION<=1) [RHS<=0]` | #8516, #8558, #8639, #8843, #9020 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8781 `T-OR-D <- (ERECTED<=5, LENGTH<=30, TYPE<=5) [RHS<=0]` | #8519, #8520, #8521, #8533, #8535, #8550, #8562, #8566, #8601, #8658, #8711, #8784, #8856, #8857, #8882, #8936, #9035, #9094 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8522 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=120, SPAN<=5, TYPE<=5) [RHS<=0]` | #8595, #8814 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8534 `T-OR-D <- (ERECTED<=5, LENGTH<=120, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #8549, #8560, #8578, #8591, #8603, #8671, #8731, #9001 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8620 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=3, PURPOSE<=5, REL-L<=1) [RHS<=0]` | #8539, #8688, #8993 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8540 `T-OR-D <- (CLEAR-G<=12, LENGTH<=20, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8600, #8845, #8956 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8545 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #8627 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8547 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=7, SPAN<=5, TYPE<=4) [RHS<=0]` | #8992 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8555 `T-OR-D <- (ERECTED<=5, LENGTH<=120, LOCATION<=12, REL-L<=1) [RHS<=0]` | #8548, #8556, #8629, #8986 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8552 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=120, LOCATION<=12, SPAN<=5) [RHS<=0]` | #8593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8571 `T-OR-D <- (ERECTED<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #8553, #8641, #8642, #8643, #8670, #8672, #8673, #8697, #9065 | condizione ridondante × 9 |
| RHS=T-OR-D, soglia 0 | #8559 `T-OR-D <- (LENGTH<=40, MATERIAL<=4, RIVER<=1, TYPE<=5) [RHS<=0]` | #8576, #8590, #8665, #8692, #8883 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8563 `T-OR-D <- (ERECTED<=11, ID<=1, LOCATION<=4, REL-L<=1, RIVER<=12, SPAN<=5) [RHS<=0]` | #8564, #8623, #8863, #8934, #8935 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #8568 `T-OR-D <- (ERECTED<=4, ID<=1, LENGTH<=120, TYPE<=5) [RHS<=0]` | #8628, #8808, #8838, #9016 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8569 `T-OR-D <- (ERECTED<=12, LENGTH<=50, REL-L<=1, RIVER<=12, TYPE<=5) [RHS<=0]` | #8602, #8662, #8712, #9000, #9051 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #8572 `T-OR-D <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=40) [RHS<=0]` | #8610 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8705 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=1) [RHS<=0]` | #8575, #8606, #8668, #8669, #8674, #8773, #8832, #8940 | condizione ridondante × 8 |
| RHS=T-OR-D, soglia 0 | #8579 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=4, TYPE<=6) [RHS<=0]` | #8695, #8871, #8872, #8873, #8915, #9052 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #8580 `T-OR-D <- (ERECTED<=5, LENGTH<=120, LOCATION<=12, TYPE<=6) [RHS<=0]` | #8607, #8679, #8928, #8941, #9049 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8581 `T-OR-D <- (ERECTED<=11, LENGTH<=50, LOCATION<=12, TYPE<=6) [RHS<=0]` | #8614, #8722, #8760, #8876, #8952, #9098 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #8587 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=12, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=0]` | #8646, #8793, #8924 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8588 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=7, PURPOSE<=6, REL-L<=12, TYPE<=4) [RHS<=0]` | #8683, #8792 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8785 `T-OR-D <- (CLEAR-G<=12, ID<=1, LENGTH<=40, LOCATION<=12) [RHS<=0]` | #8592, #8703, #8879, #9011 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8608 `T-OR-D <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #8640, #8758, #8821, #8916, #9059 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8612 `T-OR-D <- (ERECTED<=7, LENGTH<=120, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=0]` | #8613, #8696, #9057, #9092, #9093 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8786 `T-OR-D <- (ERECTED<=2, LOCATION<=4, REL-L<=1, TYPE<=5) [RHS<=0]` | #8619, #8678, #8720, #8800, #8805, #9069 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #8675 `T-OR-D <- (ERECTED<=4, LENGTH<=80, REL-L<=1, RIVER<=12) [RHS<=0]` | #8622, #8680, #8833, #8979 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8624 `T-OR-D <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=0]` | #8794 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8706 `T-OR-D <- (LANES<=1.2, LENGTH<=10, LOCATION<=4) [RHS<=0]` | #8625, #8867 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8630 `T-OR-D <- (ERECTED<=9, ID<=1, LENGTH<=50, REL-L<=1, RIVER<=12) [RHS<=0]` | #8631, #8632, #8761 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8637 `T-OR-D <- (LANES<=1.2, LOCATION<=0, REL-L<=1, SPAN<=12) [RHS<=0]` | #8815, #8853 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #9062 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=4) [RHS<=0]` | #8644, #8651, #8757, #9068 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8649 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=1) [RHS<=0]` | #9047 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8652 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=12, REL-L<=1, TYPE<=4) [RHS<=0]` | #8732, #9074 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8653 `T-OR-D <- (LENGTH<=0, TYPE<=4) [RHS<=0]` | #9071 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8689 `T-OR-D <- (LENGTH<=40, RIVER<=1, TYPE<=4) [RHS<=0]` | #8655, #8770, #8790, #8822, #8842, #9060 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #8755 `T-OR-D <- (CLEAR-G<=12, LENGTH<=40, LOCATION<=2, SPAN<=5) [RHS<=0]` | #8656, #8828, #8983 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8682 `T-OR-D <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=80, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #8862, #8870, #8957, #8958 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8690 `T-OR-D <- (LENGTH<=0, RIVER<=11, TYPE<=5) [RHS<=0]` | #8987 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8693 `T-OR-D <- (ERECTED<=3, LOCATION<=7, PURPOSE<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #8812, #8826, #8888, #8970 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8955 `T-OR-D <- (ID<=1, LENGTH<=40, PURPOSE<=7, RIVER<=11) [RHS<=0]` | #8699 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8701 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=50, REL-L<=0) [RHS<=0]` | #8700, #8702, #8778, #8868, #8878, #8930 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8829 `T-OR-D <- (LENGTH<=40, LOCATION<=2, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #8708, #8860, #8947 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8959 `T-OR-D <- (ERECTED<=3, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #8710, #8721, #8806, #8859, #8864, #8865, #8885, #8890, #8913, #8982, #8991, #9085 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=T-OR-D, soglia 0 | #8713 `T-OR-D <- (ERECTED<=4, LANES<=1.2, LOCATION<=3, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #8954 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8714 `T-OR-D <- (ERECTED<=3, LANES<=1.2, LOCATION<=2, PURPOSE<=6, REL-L<=12) [RHS<=0]` | #8874, #9014 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8724 `T-OR-D <- (LENGTH<=10, LOCATION<=4, SPAN<=5) [RHS<=0]` | #8715, #8850, #9019 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8716 `T-OR-D <- (ERECTED<=12, ID<=1, LENGTH<=50, RIVER<=11) [RHS<=0]` | #9041 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9087 `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #8717, #8894 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8725 `T-OR-D <- (ERECTED<=12, LENGTH<=20, LOCATION<=12) [RHS<=0]` | #8978 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8726 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=2) [RHS<=0]` | #8775, #8900, #8999, #9096, #9097 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #8728 `T-OR-D <- (ERECTED<=0, LOCATION<=3, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #9045 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8729 `T-OR-D <- (ERECTED<=4, LOCATION<=1, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #8804, #8985 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8787 `T-OR-D <- (ERECTED<=2, LOCATION<=7, REL-L<=1, TYPE<=4) [RHS<=0]` | #8733, #8880, #8881 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8754 `T-OR-D <- (LANES<=1.2, LENGTH<=10, PURPOSE<=6, RIVER<=12) [RHS<=0]` | #8738, #8851, #8895, #8897, #9055 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8739 `T-OR-D <- (LANES<=1.2, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #8788, #8827 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8922 `T-OR-D <- (CLEAR-G<=12, ERECTED<=4, LENGTH<=120, REL-L<=1) [RHS<=0]` | #8742, #8753, #8834, #8905, #8910, #9072, #9078 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #8904 `T-OR-D <- (LANES<=1.2, LENGTH<=80, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #8743, #9073 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8995 `T-OR-D <- (ERECTED<=0, LOCATION<=2, PURPOSE<=6) [RHS<=0]` | #8744, #8847, #8950 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8752 `T-OR-D <- (CLEAR-G<=12, ERECTED<=3, ID<=2, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #9075 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8756 `T-OR-D <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=4, SPAN<=5) [RHS<=0]` | #8830, #8932 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8977 `T-OR-D <- (ERECTED<=2, LOCATION<=1, TYPE<=5) [RHS<=0]` | #8759, #8997, #9028 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8765 `T-OR-D <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | #9079 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8774 `T-OR-D <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=100, RIVER<=11, TYPE<=6) [RHS<=0]` | #8875, #8893 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8780 `T-OR-D <- (ERECTED<=1, LENGTH<=120, TYPE<=6) [RHS<=0]` | #8965, #8980, #8981, #9008, #9009, #9010, #9022, #9102 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8782 `T-OR-D <- (ERECTED<=3, LENGTH<=120, TYPE<=5) [RHS<=0]` | #9007, #9021, #9080, #9103 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8801 `T-OR-D <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6, REL-L<=0, RIVER<=12) [RHS<=0]` | #8795, #8925, #8926, #8927 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8946 `T-OR-D <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, LOCATION<=3, TYPE<=6) [RHS<=0]` | #8811 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #9058 `T-OR-D <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, LOCATION<=2) [RHS<=0]` | #8813, #8819, #8974, #9100 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8818 `T-OR-D <- (ERECTED<=3, ID<=1, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #9018, #9048 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8820 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=2, SPAN<=5) [RHS<=0]` | #8921, #9067 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #9061 `T-OR-D <- (LENGTH<=10, LOCATION<=5, RIVER<=1, TYPE<=5) [RHS<=0]` | #8831 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8835 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=50, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8846, #9077 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8840 `T-OR-D <- (ID<=2, LENGTH<=30, RIVER<=12, TYPE<=4) [RHS<=0]` | #8960, #8961, #8988, #9044 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #8844 `T-OR-D <- (ERECTED<=4, LENGTH<=120, REL-L<=1, SPAN<=5) [RHS<=0]` | #9099 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8990 `T-OR-D <- (LENGTH<=40, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=0]` | #8848 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #9101 `T-OR-D <- (LANES<=1.2, LENGTH<=40, LOCATION<=7, TYPE<=5) [RHS<=0]` | #8861 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #9006 `T-OR-D <- (ERECTED<=12, LENGTH<=30, REL-L<=1) [RHS<=0]` | #8899, #8962, #8966, #8967 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8920 `T-OR-D <- (LANES<=1.2, LENGTH<=120, REL-L<=1, TYPE<=4) [RHS<=0]` | #8902, #9066 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8937 `T-OR-D <- (ERECTED<=12, LENGTH<=120, RIVER<=11, TYPE<=4) [RHS<=0]` | #9026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8975 `T-OR-D <- (ERECTED<=0, LOCATION<=3, TYPE<=5) [RHS<=0]` | #8938, #9042, #9095 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8942 `T-OR-D <- (ERECTED<=12, LENGTH<=50, RIVER<=11, TYPE<=6) [RHS<=0]` | #9025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9043 `T-OR-D <- (CLEAR-G<=12, LENGTH<=40, RIVER<=11, TYPE<=5) [RHS<=0]` | #8948 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8949 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=10, RIVER<=12, TYPE<=5) [RHS<=0]` | #9024 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #9027 `T-OR-D <- (ERECTED<=1, ID<=1, LANES<=1.2, SPAN<=5, TYPE<=4) [RHS<=0]` | #9064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9032 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=4, PURPOSE<=5, REL-L<=1, RIVER<=12, TYPE<=6) [RHS<=0]` | #9050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #9107 `MATERIAL <- (T-OR-D<=12) [RHS<=5]` | #9108, #9111 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9127 `MATERIAL <- (ID<=1, LENGTH<=30, RIVER<=11, SPAN<=5) [RHS<=3]` | #9168, #9176, #9206, #9283, #9284, #9305, #9316, #9329, #9351, #9400, #9414, #9415, #9417, #9418, #9434, #9443, #9448, #9485, #9500, #9528, #9529, #9531, #9532, #9533 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 3 | #9539 `MATERIAL <- (ERECTED<=12, LENGTH<=0) [RHS<=3]` | #9128, #9403, #9536 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9430 `MATERIAL <- (ID<=1, LENGTH<=40, LOCATION<=10, PURPOSE<=7, SPAN<=5) [RHS<=3]` | #9129 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9132 `MATERIAL <- (CLEAR-G<=12, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #9146, #9224, #9331, #9364, #9534 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9133 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=1) [RHS<=3]` | #9318, #9427, #9475, #9502 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #9217 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #9141, #9159, #9345, #9424, #9511 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #9312 `MATERIAL <- (CLEAR-G<=12, LENGTH<=30, LOCATION<=6, SPAN<=5) [RHS<=3]` | #9142, #9218, #9317, #9408, #9481 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #9147 `MATERIAL <- (ERECTED<=12, LENGTH<=70, PURPOSE<=6, RIVER<=11) [RHS<=3]` | #9143, #9144, #9145, #9171, #9180, #9181, #9183, #9184, #9190, #9201, #9242, #9247, #9261, #9263, #9286, #9325, #9330, #9341, #9349, #9354, #9387, #9392, #9435, #9458, #9463, #9473, #9498, #9501, #9519 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=MATERIAL, soglia 3 | #9282 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=3]` | #9150, #9383 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9151 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=1, TYPE<=6) [RHS<=3]` | #9319, #9428, #9482, #9483, #9503 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #9402 `MATERIAL <- (ERECTED<=3, LANES<=1.2, LENGTH<=80) [RHS<=3]` | #9152, #9255, #9333, #9378, #9520 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #9360 `MATERIAL <- (ERECTED<=12, ID<=1, LENGTH<=110, LOCATION<=10) [RHS<=3]` | #9162 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9163 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, SPAN<=5) [RHS<=3]` | #9459 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9469 `MATERIAL <- (ERECTED<=10, LENGTH<=40, REL-L<=0) [RHS<=3]` | #9175, #9251 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9310 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=6, SPAN<=3) [RHS<=3]` | #9177, #9208, #9416 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9189 `MATERIAL <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, REL-L<=0) [RHS<=3]` | #9233, #9332, #9507, #9509 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9353 `MATERIAL <- (ERECTED<=10, LENGTH<=110, REL-L<=0, SPAN<=5) [RHS<=3]` | #9191, #9246, #9287, #9480, #9525 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9198 `MATERIAL <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=3) [RHS<=3]` | #9210, #9302, #9327, #9337, #9365, #9366, #9490, #9508 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9199 `MATERIAL <- (ERECTED<=12, LENGTH<=120, REL-L<=0, RIVER<=11, TYPE<=7) [RHS<=3]` | #9479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9219 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=3]` | #9231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9220 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, PURPOSE<=6, RIVER<=11, SPAN<=3, TYPE<=7) [RHS<=3]` | #9384 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9506 `MATERIAL <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, LOCATION<=8) [RHS<=3]` | #9226, #9239, #9253, #9269, #9276, #9367, #9368, #9369, #9421, #9437 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 3 | #9249 `MATERIAL <- (ERECTED<=12, LENGTH<=70, REL-L<=0, RIVER<=11) [RHS<=3]` | #9232, #9244, #9257, #9270, #9288, #9326, #9343, #9350, #9385, #9390, #9405, #9422, #9461, #9464, #9474, #9486, #9488, #9489, #9523 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 3 | #9346 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #9237, #9275, #9423, #9425 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #9240 `MATERIAL <- (LANES<=1.2, LENGTH<=90, LOCATION<=12, REL-L<=0, TYPE<=7) [RHS<=3]` | #9371, #9389, #9438, #9496 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9492 `MATERIAL <- (CLEAR-G<=12, LENGTH<=50, PURPOSE<=6, REL-L<=12, SPAN<=3) [RHS<=3]` | #9254, #9442, #9493 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #9256 `MATERIAL <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=20) [RHS<=3]` | #9280, #9281, #9468 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #9311 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=2, SPAN<=5) [RHS<=3]` | #9273, #9274 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9279 `MATERIAL <- (ERECTED<=12, LOCATION<=1, PURPOSE<=6, TYPE<=12) [RHS<=3]` | #9338, #9426, #9514 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #9295 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=30) [RHS<=3]` | #9357 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9540 `MATERIAL <- (ERECTED<=5, LENGTH<=30) [RHS<=3]` | #9328 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9518 `MATERIAL <- (LENGTH<=110, LOCATION<=7, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=3]` | #9370, #9495 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9404 `MATERIAL <- (ERECTED<=12, LANES<=0.9, LENGTH<=120) [RHS<=3]` | #9491 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9412 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=7, REL-L<=0, SPAN<=5) [RHS<=3]` | #9445 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9441 `MATERIAL <- (ERECTED<=12, LENGTH<=120, PURPOSE<=6, REL-L<=12, RIVER<=11, TYPE<=7) [RHS<=3]` | #9477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9499 `MATERIAL <- (ERECTED<=7, LENGTH<=120, LOCATION<=11, PURPOSE<=6, RIVER<=11) [RHS<=3]` | #9542 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9756 `MATERIAL <- (LENGTH<=120, PURPOSE<=6, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=0]` | #9546, #9575, #9576, #9611, #9637, #9711, #9750, #9764, #9765, #9775, #9776, #9778, #9779, #9782, #9787, #9788, #9790, #9819, #9821, #9850, #9859, #9878, #9902, #9927, #9964, #9965, #9966, #9974, #10017, #10045, #10046, #10061, #10063, #10065, #10070, #10087, #10117, #10129, #10130, #10132, #10133, #10154, #10167, #10192, #10193, #10200, #10210, #10211, #10253, #10254, #10255, #10264, #10265, #10282, #10283, #10285 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 19 |
| RHS=MATERIAL, soglia 0 | #9645 `MATERIAL <- (ERECTED<=12, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #9550, #9578, #9593, #9595, #9597, #9601, #9648, #9651, #9656, #9706, #9725, #9766, #9777, #9789, #9793, #9835, #9837, #9856, #9886, #9926, #9968, #9972, #9979, #10014, #10062, #10068, #10074, #10077, #10079, #10094, #10138, #10175, #10191, #10196, #10199, #10213, #10224, #10247, #10263, #10284, #10312 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #9552 `MATERIAL <- (ERECTED<=12, ID<=1, LENGTH<=110, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #10233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9554 `MATERIAL <- (ERECTED<=0, LENGTH<=120, SPAN<=3) [RHS<=0]` | #9826, #10073, #10217 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9555 `MATERIAL <- (ERECTED<=1, LENGTH<=110, SPAN<=3) [RHS<=0]` | #9827, #10301 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9694 `MATERIAL <- (ERECTED<=12, LENGTH<=120, REL-L<=0, RIVER<=11, TYPE<=5) [RHS<=0]` | #9562, #10277 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9563 `MATERIAL <- (CLEAR-G<=12, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #9564, #9938, #9939, #10051, #10093, #10270 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #9618 `MATERIAL <- (ID<=1, LENGTH<=30, SPAN<=5, TYPE<=3) [RHS<=0]` | #9571, #9577, #9621, #9628, #9666, #9716, #9717, #9738, #9748, #9768, #9774, #9794, #9816, #9854, #9861, #9862, #9863, #9900, #9911, #9912, #9916, #9937, #10003, #10004, #10005, #10089, #10106, #10107, #10108, #10142, #10187, #10275, #10279 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9574 `MATERIAL <- (ERECTED<=1, LENGTH<=120, RIVER<=11) [RHS<=0]` | #9607, #9633, #9701, #9868, #10080, #10140, #10259, #10310 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10298 `MATERIAL <- (ERECTED<=10, LENGTH<=80, REL-L<=0, TYPE<=5) [RHS<=0]` | #9579, #9684, #9884, #9978, #10276, #10278 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #9728 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=12, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #9592, #9942, #10057, #10119, #10246 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9959 `MATERIAL <- (ERECTED<=1, LENGTH<=110, TYPE<=5) [RHS<=0]` | #9605, #9885 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #10071 `MATERIAL <- (LANES<=1.2, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #9610, #9715, #10269 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9612 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #9658, #9663 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9757 `MATERIAL <- (LENGTH<=110, PURPOSE<=6, REL-L<=0, RIVER<=11, TYPE<=5) [RHS<=0]` | #9614, #9820, #9823, #9925, #10049, #10050, #10086, #10131 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 0 | #10113 `MATERIAL <- (ERECTED<=2, LANES<=1.2, LENGTH<=80) [RHS<=0]` | #9615, #9963, #10232 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #9617 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=1, TYPE<=5) [RHS<=0]` | #9729, #9730, #9783, #9784, #9944, #10054, #10056, #10058, #10214, #10230 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 0 | #9624 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=4, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #9627 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9625 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, LOCATION<=12, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #9975, #9977 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9654 `MATERIAL <- (ERECTED<=1, LOCATION<=7, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #9634, #9655 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9644 `MATERIAL <- (ERECTED<=10, LENGTH<=110, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #10309 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9646 `MATERIAL <- (ERECTED<=4, LENGTH<=110, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #10272, #10311 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9653 `MATERIAL <- (ERECTED<=12, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #9704, #9713, #9741, #9767, #9780, #9792, #9828, #9829, #9836, #9838, #9879, #9889, #9907, #9967, #9971, #9973, #9992, #10016, #10064, #10069, #10092, #10144, #10190, #10194, #10197, #10212, #10215, #10226, #10228, #10248, #10261, #10273, #10287, #10288, #10289, #10295 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #9661 `MATERIAL <- (ERECTED<=12, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #9712, #9733, #9753, #10173, #10290 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #10182 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #9698, #9873 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9699 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #9908, #10227 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #10040 `MATERIAL <- (ERECTED<=12, LANES<=0.9, LENGTH<=120, TYPE<=5) [RHS<=0]` | #9718, #9719 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9751 `MATERIAL <- (LANES<=1.2, LENGTH<=120, PURPOSE<=6, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=0]` | #9858, #10047 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9752 `MATERIAL <- (LANES<=1.2, LENGTH<=120, PURPOSE<=6, REL-L<=12, RIVER<=11, TYPE<=4) [RHS<=0]` | #9928, #10048 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=MATERIAL, soglia 0 | #10299 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, TYPE<=5) [RHS<=0]` | #9754 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9804 `MATERIAL <- (ERECTED<=6, LANES<=1.2, LENGTH<=120, REL-L<=12, SPAN<=3) [RHS<=0]` | #9758, #9807, #9851, #10011 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9806 `MATERIAL <- (ERECTED<=12, LANES<=0.9, LENGTH<=120, REL-L<=1, SPAN<=5) [RHS<=0]` | #9759, #9888, #9921 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9958 `MATERIAL <- (ERECTED<=0, LENGTH<=120, TYPE<=5) [RHS<=0]` | #9763, #9785, #10258 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #9770 `MATERIAL <- (ERECTED<=6, LANES<=0.9, LENGTH<=120, REL-L<=12) [RHS<=0]` | #10038, #10041 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9772 `MATERIAL <- (ERECTED<=7, LANES<=0.9, LENGTH<=120, REL-L<=1) [RHS<=0]` | #10007, #10149 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9801 `MATERIAL <- (LANES<=1.2, LENGTH<=120, REL-L<=12, SPAN<=5, TYPE<=3) [RHS<=0]` | #9860 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10183 `MATERIAL <- (ERECTED<=0, LOCATION<=12, PURPOSE<=6) [RHS<=0]` | #9803 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9818 `MATERIAL <- (LANES<=1.2, LOCATION<=0, REL-L<=0, TYPE<=3) [RHS<=0]` | #9983, #9987, #10072, #10118 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10291 `MATERIAL <- (LENGTH<=20, REL-L<=12, SPAN<=3, TYPE<=3) [RHS<=0]` | #9825 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9834 `MATERIAL <- (CLEAR-G<=12, ERECTED<=4, LENGTH<=110, PURPOSE<=6) [RHS<=0]` | #9990 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10165 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=30, TYPE<=5) [RHS<=0]` | #9843, #9844, #9930 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #9874 `MATERIAL <- (ERECTED<=12, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #10128 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9875 `MATERIAL <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=0]` | #9986 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10111 `MATERIAL <- (ERECTED<=2, LANES<=0.9, LENGTH<=120) [RHS<=0]` | #9901, #10244, #10245 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #10042 `MATERIAL <- (ERECTED<=12, LANES<=1.2, LENGTH<=40, TYPE<=5) [RHS<=0]` | #9981, #10162, #10163, #10303 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9988 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #10206, #10307 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #10006 `MATERIAL <- (ERECTED<=12, LANES<=1.2, LENGTH<=120, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #10095, #10148 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #10043 `MATERIAL <- (ERECTED<=12, LANES<=1.2, LENGTH<=120, TYPE<=3) [RHS<=0]` | #10012 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10026 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, RIVER<=12, TYPE<=5) [RHS<=0]` | #10075 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10112 `MATERIAL <- (ERECTED<=1, LANES<=1.2, LENGTH<=120) [RHS<=0]` | #10302 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10126 `MATERIAL <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, TYPE<=5) [RHS<=0]` | #10300 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10198 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #10145 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10216 `MATERIAL <- (CLEAR-G<=12, ERECTED<=6, ID<=1, LENGTH<=110, PURPOSE<=6) [RHS<=0]` | #10234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10252 `MATERIAL <- (ERECTED<=12, LANES<=1.2, LENGTH<=120, RIVER<=11, TYPE<=5) [RHS<=0]` | #10308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10316 `SPAN <- (CLEAR-G<=12, LANES<=0.9, LOCATION<=0, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #10329, #10381, #10386, #10410, #10412, #10425, #10487, #10505 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #10384 `SPAN <- (ERECTED<=12, ID<=1, LOCATION<=3, MATERIAL<=2, PURPOSE<=3, REL-L<=0) [RHS<=6]` | #10317, #10370, #10399, #10416, #10419, #10421, #10422, #10447, #10452, #10465, #10480 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #10340 `SPAN <- (LENGTH<=40, LOCATION<=12, REL-L<=0) [RHS<=6]` | #10319, #10387 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10324 `SPAN <- (ERECTED<=4, LANES<=1.2, LOCATION<=1) [RHS<=6]` | #10432, #10433 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10325 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=1) [RHS<=6]` | #10508 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10330 `SPAN <- (LENGTH<=40, PURPOSE<=6, RIVER<=11) [RHS<=6]` | #10374, #10375, #10411, #10517, #10518 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #10443 `SPAN <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=12) [RHS<=6]` | #10332, #10382, #10383, #10392, #10448, #10483 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10333 `SPAN <- (ERECTED<=4, LANES<=1.2, LOCATION<=3, MATERIAL<=2, REL-L<=12) [RHS<=6]` | #10343, #10350, #10372, #10407, #10485, #10495 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10334 `SPAN <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #10353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10337 `SPAN <- (ERECTED<=12, LENGTH<=80, RIVER<=12) [RHS<=6]` | #10356, #10455 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #10427 `SPAN <- (LENGTH<=120, LOCATION<=1) [RHS<=6]` | #10338, #10428 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10349 `SPAN <- (ERECTED<=9, LENGTH<=90, TYPE<=5) [RHS<=6]` | #10467 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10395 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=2, RIVER<=12, T-OR-D<=12) [RHS<=6]` | #10351, #10371, #10406, #10484 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #10379 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #10355, #10391, #10456 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #10446 `SPAN <- (ID<=1, LOCATION<=3, PURPOSE<=3, REL-L<=0, RIVER<=11, TYPE<=7) [RHS<=6]` | #10363, #10423, #10450 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #10385 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #10390 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10404 `SPAN <- (ERECTED<=4, LANES<=1.2, LOCATION<=2, T-OR-D<=12) [RHS<=6]` | #10408, #10420, #10491, #10492, #10526 | condizione ridondante × 5 |
| RHS=SPAN, soglia 6 | #10437 `SPAN <- (ERECTED<=6, LANES<=1.2, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #10441 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10469 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=3, REL-L<=1, RIVER<=12) [RHS<=6]` | #10470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10478 `SPAN <- (ID<=1, LANES<=1.2, LOCATION<=1, PURPOSE<=6, TYPE<=7) [RHS<=6]` | #10489 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10481 `SPAN <- (LENGTH<=120, LOCATION<=2, RIVER<=12) [RHS<=6]` | #10512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10502 `SPAN <- (ERECTED<=4, LANES<=1.2, LOCATION<=3, REL-L<=1) [RHS<=6]` | #10503, #10509 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10524 `SPAN <- (ERECTED<=9, LENGTH<=80) [RHS<=6]` | #10525 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 4 | #10532 `SPAN <- (ERECTED<=2, LENGTH<=70, REL-L<=1) [RHS<=4]` | #10529, #10531, #10534 | condizione ridondante × 3 |
| RHS=SPAN, soglia 0 | #10725 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=0, TYPE<=7) [RHS<=0]` | #10548, #10549, #10601, #10607, #10684, #10686, #10822, #10843, #10920, #10934 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10942 `SPAN <- (ERECTED<=2, LENGTH<=10) [RHS<=0]` | #10558, #10579, #10592, #10593, #10608, #10622, #10623, #10696, #10728, #10734, #10762, #10763, #10795, #10815, #10816, #10817, #10850, #10852, #10865, #10884, #10907 | condizione ridondante × 21 |
| RHS=SPAN, soglia 0 | #10943 `SPAN <- (ERECTED<=3, LENGTH<=0) [RHS<=0]` | #10580, #10660, #10853, #10894, #10930 | condizione ridondante × 5 |
| RHS=SPAN, soglia 0 | #10760 `SPAN <- (CLEAR-G<=12, ID<=1, LENGTH<=0, LOCATION<=12) [RHS<=0]` | #10584, #10893 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10591 `SPAN <- (CLEAR-G<=12, ERECTED<=6, LANES<=1.2, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #10652, #10691, #10692, #10753, #10764, #10787, #10858 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #10676 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=12, T-OR-D<=12) [RHS<=0]` | #10819, #10902 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #10887 `SPAN <- (CLEAR-G<=12, ID<=1, LENGTH<=0, TYPE<=5) [RHS<=0]` | #10751, #10775 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #10854 `SPAN <- (ERECTED<=7, LANES<=0.9, LENGTH<=0) [RHS<=0]` | #10908 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10946 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #11137, #11148 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #10947 `REL-L <- (CLEAR-G<=12, LENGTH<=10, RIVER<=11) [RHS<=2]` | #10948, #10959, #10964, #10974, #10979, #10995, #10996, #11051, #11052, #11140, #11237 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 2 | #10950 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11018 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=11, SPAN<=12) [RHS<=2]` | #10951, #10981, #11003, #11023, #11074 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #11068 `REL-L <- (ID<=1, LENGTH<=120, TYPE<=4) [RHS<=2]` | #10956 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10960 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #10961, #10966, #11016, #11077, #11241 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11120 `REL-L <- (LANES<=1.2, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #10962, #11030, #11159 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #10963 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #10965, #11188, #11226 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10976 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #10973, #11012, #11044, #11049, #11072, #11165, #11216 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #11058 `REL-L <- (LENGTH<=110, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #10975, #10977, #11013, #11035, #11085, #11099, #11168, #11185, #11194 | condizione ridondante × 9 |
| RHS=REL-L, soglia 2 | #11096 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #10978, #10983, #11056, #11078, #11107, #11117, #11129, #11207, #11208 | condizione ridondante × 9 |
| RHS=REL-L, soglia 2 | #10980 `REL-L <- (ERECTED<=12, LENGTH<=70, PURPOSE<=7, RIVER<=11) [RHS<=2]` | #11021, #11025, #11031, #11111, #11145, #11162, #11167, #11183, #11184 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11138 `REL-L <- (ERECTED<=12, RIVER<=11, SPAN<=12, TYPE<=4) [RHS<=2]` | #10984, #11079 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #10994 `REL-L <- (ERECTED<=8, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #10987 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10988 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=12, T-OR-D<=12, TYPE<=7) [RHS<=2]` | #10992, #11106 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11020 `REL-L <- (ERECTED<=12, SPAN<=5, TYPE<=4) [RHS<=2]` | #10990, #11037 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11046 `REL-L <- (ERECTED<=2, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=2]` | #10991, #11087 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11133 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #10998, #11040 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11109 `REL-L <- (CLEAR-G<=12, LANES<=1.2, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #10999 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11094 `REL-L <- (ERECTED<=12, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #11001, #11213, #11218 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11009 `REL-L <- (ERECTED<=2, LOCATION<=12, PURPOSE<=6, SPAN<=12) [RHS<=2]` | #11231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11014 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #11097, #11171 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11015 `REL-L <- (LENGTH<=30, LOCATION<=12, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #11066, #11153, #11186 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #11214 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=12, SPAN<=12) [RHS<=2]` | #11019, #11116 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11205 `REL-L <- (ERECTED<=0, LOCATION<=4) [RHS<=2]` | #11022, #11192, #11193, #11228, #11229 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #11038 `REL-L <- (CLEAR-G<=12, LENGTH<=70, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #11201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11041 `REL-L <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #11042, #11172, #11236 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11134 `REL-L <- (LANES<=1.2, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #11055, #11197, #11235 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11071 `REL-L <- (LENGTH<=40, RIVER<=11, TYPE<=5) [RHS<=2]` | #11057, #11170 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11127 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=110, LOCATION<=12) [RHS<=2]` | #11065, #11150, #11230 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11130 `REL-L <- (CLEAR-G<=12, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #11067, #11131 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11121 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=2]` | #11075 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11105 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=11, SPAN<=12) [RHS<=2]` | #11227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11108 `REL-L <- (ID<=1, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #11146 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11112 `REL-L <- (CLEAR-G<=12, LENGTH<=20, SPAN<=5, T-OR-D<=12, TYPE<=7) [RHS<=2]` | #11200 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11175 `REL-L <- (ERECTED<=9, LOCATION<=12, MATERIAL<=4, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11173 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11174 `REL-L <- (ERECTED<=12, LOCATION<=11, MATERIAL<=4, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11177 `REL-L <- (LENGTH<=70, LOCATION<=12, MATERIAL<=4, RIVER<=11) [RHS<=2]` | #11195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11182 `REL-L <- (ERECTED<=6, ID<=1, LANES<=1.2, LOCATION<=12, T-OR-D<=12) [RHS<=2]` | #11222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11189 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=12, PURPOSE<=6, T-OR-D<=12) [RHS<=2]` | #11203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11247 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11405, #11608 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11368 `REL-L <- (ERECTED<=12, LANES<=1.2, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #11250, #11251, #11389, #11420, #11421, #11422, #11455, #11456, #11506, #11507, #11563, #11571, #11574, #11575, #11577, #11670, #11671, #11707, #11708, #11709 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 1 | #11417 `REL-L <- (ID<=1, LENGTH<=0, TYPE<=5) [RHS<=1]` | #11295, #11416, #11490, #11532, #11647 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #11316 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=11, SPAN<=12, TYPE<=5) [RHS<=1]` | #11318, #11319, #11424, #11425, #11542, #11545, #11618, #11620 | condizione ridondante × 8 |
| RHS=REL-L, soglia 1 | #11589 `REL-L <- (ERECTED<=0, LANES<=1.2, LOCATION<=4, T-OR-D<=12) [RHS<=1]` | #11320, #11458, #11492, #11523, #11594, #11648 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11609 `REL-L <- (ERECTED<=1, ID<=1, LANES<=1.2, LOCATION<=12, T-OR-D<=12) [RHS<=1]` | #11332, #11377 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11401 `REL-L <- (ID<=1, LENGTH<=120, PURPOSE<=6, RIVER<=12, TYPE<=4) [RHS<=1]` | #11489 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11531 `REL-L <- (LENGTH<=0, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=1]` | #11429, #11459, #11580, #11593, #11604 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #11444 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=1]` | #11543, #11578, #11579 | condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #11975 `REL-L <- (ID<=1, LENGTH<=40, PURPOSE<=6, RIVER<=12, TYPE<=5) [RHS<=0]` | #11717, #11875, #12016, #12017, #12026, #12144, #12344 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #11731 `REL-L <- (ID<=1, LENGTH<=0, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #11876, #12024, #12081, #12089, #12091, #12343, #12360 | condizione ridondante × 7 |
| RHS=REL-L, soglia 0 | #11749 `REL-L <- (ERECTED<=0, LOCATION<=7, PURPOSE<=6, SPAN<=5, T-OR-D<=12) [RHS<=0]` | #12146, #12187 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #12210 `REL-L <- (LENGTH<=0, PURPOSE<=6, SPAN<=3, TYPE<=5) [RHS<=0]` | #12082, #12090, #12293, #12345, #12352, #12407 | condizione ridondante × 6 |
| RHS=REL-L, soglia 0 | #12532 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #12342, #12533 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #12557 `TYPE <- (ERECTED<=6, LOCATION<=12) [RHS<=8]` | #12574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #12559 `TYPE <- (T-OR-D<=12) [RHS<=8]` | #12562, #12575 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #12564 `TYPE <- (ID<=1, LOCATION<=3, REL-L<=0) [RHS<=8]` | #12567 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #12566 `TYPE <- (ERECTED<=12, ID<=2, LOCATION<=12) [RHS<=8]` | #12573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12628 `TYPE <- (LANES<=1.2, LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=11) [RHS<=7]` | #12576, #12629, #12630, #12647, #12715, #12784, #12964, #12965 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #12618 `TYPE <- (CLEAR-G<=12, LENGTH<=70, REL-L<=0, RIVER<=1) [RHS<=7]` | #12578, #12652, #12671, #12685, #12696, #12698, #12733, #12782, #12828, #12946 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #12838 `TYPE <- (LENGTH<=30, LOCATION<=12, MATERIAL<=2) [RHS<=7]` | #12580, #12610, #12932, #12991 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #12581 `TYPE <- (ID<=1, LENGTH<=120, RIVER<=11, SPAN<=5) [RHS<=7]` | #12708, #12735, #12954, #12955, #12970 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12703 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=7]` | #12582, #12704, #12729, #12730, #12731, #12795 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12681 `TYPE <- (LENGTH<=70, LOCATION<=12, PURPOSE<=6, REL-L<=0) [RHS<=7]` | #12584, #12596, #12682, #12723, #12756, #12761, #12793, #12936, #12961 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 7 | #12595 `TYPE <- (ERECTED<=11, LENGTH<=70, RIVER<=11) [RHS<=7]` | #12590, #12604, #12606, #12726, #12760, #12785, #12786, #12790, #12818, #12826, #12831, #12853, #12868, #12971, #13005, #13019 | condizione ridondante × 16 |
| RHS=TYPE, soglia 7 | #12597 `TYPE <- (LANES<=1.2, LENGTH<=30, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #12880 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12602 `TYPE <- (ERECTED<=0, PURPOSE<=6, T-OR-D<=12) [RHS<=7]` | #12827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12605 `TYPE <- (ERECTED<=6, LENGTH<=110, PURPOSE<=7, RIVER<=11) [RHS<=7]` | #12654, #12713, #12843, #12856, #12870, #12871, #12887, #12889 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 7 | #12767 `TYPE <- (ERECTED<=12, LENGTH<=100, LOCATION<=12, MATERIAL<=2) [RHS<=7]` | #12609, #12702, #12771, #12841, #12845, #12857, #12998, #13001, #13002, #13006, #13007, #13030 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 7 | #12837 `TYPE <- (LENGTH<=70, LOCATION<=10, MATERIAL<=2) [RHS<=7]` | #12611, #12621, #12699, #12718, #12992 | condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #12612 `TYPE <- (CLEAR-G<=12, ID<=1, LENGTH<=40, PURPOSE<=6) [RHS<=7]` | #12691, #12746, #12959 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12693 `TYPE <- (LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=7]` | #12614, #12747, #12884, #12944, #12945 | condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #12678 `TYPE <- (ERECTED<=0, PURPOSE<=6, RIVER<=11) [RHS<=7]` | #12616, #12645, #12653, #12676, #12791, #12825, #12879, #12925, #12963 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12617 `TYPE <- (CLEAR-G<=12, LENGTH<=40, REL-L<=0, RIVER<=11) [RHS<=7]` | #12670, #12709, #12861, #12881, #12922, #12980 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12989 `TYPE <- (LENGTH<=100, LOCATION<=12, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #12620 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12855 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, RIVER<=11) [RHS<=7]` | #12625, #12891, #12941, #12950 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12643 `TYPE <- (ERECTED<=7, LOCATION<=1, REL-L<=0, SPAN<=5) [RHS<=7]` | #12710 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12840 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=7]` | #12649, #12734, #12918, #12933 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12650 `TYPE <- (LENGTH<=100, MATERIAL<=2, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #12737, #12877, #12878 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12651 `TYPE <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #12736, #12778, #12789, #12917, #12953, #12978, #13003 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #13029 `TYPE <- (ERECTED<=2, LENGTH<=80) [RHS<=7]` | #12657, #12658, #12743, #12779, #12780, #12781, #12830, #12834, #12835, #12836, #12930, #12931, #12994, #12995 | condizione ridondante × 14 |
| RHS=TYPE, soglia 7 | #12686 `TYPE <- (ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #12725, #12804, #13017 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #12758 `TYPE <- (LANES<=1.2, LENGTH<=100, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=7]` | #12695, #12783, #12910 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12714 `TYPE <- (ERECTED<=11, LENGTH<=100, RIVER<=11, SPAN<=5) [RHS<=7]` | #12744, #12745, #12766, #12769, #12844, #12850, #12858, #12859, #12999 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 7 | #12719 `TYPE <- (ID<=1, LENGTH<=100, LOCATION<=12, MATERIAL<=4) [RHS<=7]` | #12863, #12952, #13024 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12797 `TYPE <- (ERECTED<=0, LANES<=0.9, LOCATION<=12) [RHS<=7]` | #12763, #12935 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12788 `TYPE <- (CLEAR-G<=12, ID<=1, LENGTH<=40, REL-L<=12, SPAN<=5) [RHS<=7]` | #12988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12860 `TYPE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #12883 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12888 `TYPE <- (ERECTED<=12, LENGTH<=100, MATERIAL<=2, RIVER<=11) [RHS<=7]` | #12872, #12890, #12982 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12996 `TYPE <- (ERECTED<=12, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=7]` | #13011, #13012 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13105 `TYPE <- (LANES<=1.2, LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=6]` | #13031, #13106, #13107, #13110, #13121, #13122, #13214, #13294, #13505, #13625, #13626 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #13042 `TYPE <- (ID<=1, LANES<=1.2, LENGTH<=100, MATERIAL<=4, RIVER<=11) [RHS<=6]` | #13248, #13338, #13339, #13360, #13504, #13634 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #13067 `TYPE <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=6]` | #13069, #13082, #13083, #13087, #13099, #13118, #13147, #13162, #13178, #13179, #13185, #13224, #13247, #13270, #13311, #13342, #13391, #13419, #13544, #13562, #13611 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #13245 `TYPE <- (CLEAR-G<=12, ERECTED<=2, LENGTH<=20) [RHS<=6]` | #13088, #13197, #13251, #13343, #13437, #13595, #13636 | condizione ridondante × 7 |
| RHS=TYPE, soglia 6 | #13127 `TYPE <- (ERECTED<=0, ID<=2, REL-L<=0, T-OR-D<=12) [RHS<=6]` | #13198, #13304, #13317, #13359, #13370, #13413, #13644 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #13381 `TYPE <- (LENGTH<=20, LOCATION<=3, MATERIAL<=4) [RHS<=6]` | #13134, #13192, #13195, #13284, #13431, #13459, #13503, #13527, #13551, #13623 | condizione ridondante × 10 |
| RHS=TYPE, soglia 6 | #13153 `TYPE <- (ERECTED<=11, LENGTH<=120, LOCATION<=6, SPAN<=3, T-OR-D<=12) [RHS<=6]` | #13155, #13292, #13578, #13581, #13610, #13619 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #13271 `TYPE <- (LANES<=1.2, LENGTH<=100, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=6]` | #13191, #13295 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13206 `TYPE <- (ERECTED<=0, LANES<=1.2, REL-L<=0) [RHS<=6]` | #13508 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13275 `TYPE <- (ID<=1, LOCATION<=1, REL-L<=0, SPAN<=5) [RHS<=6]` | #13302 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13421 `TYPE <- (ID<=1, LENGTH<=20, REL-L<=1, SPAN<=5) [RHS<=6]` | #13300, #13422 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13618 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, RIVER<=1, T-OR-D<=12) [RHS<=6]` | #13369, #13432, #13567 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #13549 `TYPE <- (LANES<=1.2, LENGTH<=20, MATERIAL<=4, RIVER<=11) [RHS<=6]` | #13607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13792 `TYPE <- (LANES<=1.2, LENGTH<=80, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=5]` | #13651, #13691, #13714, #13787, #13802 | condizione ridondante × 5 |
| RHS=TYPE, soglia 5 | #13657 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1) [RHS<=5]` | #13656, #13662, #13663, #13664, #13690, #13722, #13723, #13724, #13735, #13750, #13760, #13762, #13775, #13778, #13781, #13782, #13783, #13784, #13790, #13816, #13817, #13818 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=TYPE, soglia 5 | #13732 `TYPE <- (ERECTED<=12, ID<=1, LANES<=0.9, LOCATION<=1, SPAN<=5) [RHS<=5]` | #13801 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #13834 `TYPE <- (LANES<=0.9, LENGTH<=80, MATERIAL<=4, REL-L<=1, RIVER<=1, T-OR-D<=12) [RHS<=5]` | #13755, #13835 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #14253 `TYPE <- (ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #13876, #13921, #14067, #14074, #14140, #14174, #14175, #14228, #14229, #14310, #14340, #14350, #14353, #14358, #14360, #14361, #14402, #14434, #14441, #14452, #14453, #14486, #14504, #14547, #14596, #14597, #14638 | condizione ridondante × 27 |
| RHS=TYPE, soglia 0 | #14196 `TYPE <- (ERECTED<=7, ID<=1, LANES<=0.9, LOCATION<=1, SPAN<=5) [RHS<=0]` | #13975, #14197, #14542 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #14325 `TYPE <- (CLEAR-G<=12, ERECTED<=2, LENGTH<=60, T-OR-D<=12) [RHS<=0]` | #14357, #14546 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #14359 `TYPE <- (ERECTED<=6, ID<=1, LOCATION<=1, REL-L<=0, SPAN<=5) [RHS<=0]` | #14637 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 4838 | `PURPOSE <- (RIVER<=12) [RHS<=8]` | 375 |
| 4844 | `PURPOSE <- (REL-L<=12) [RHS<=8]` | 470 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 72.13%; il minimo è 72.13%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 14711 a 11775 regole riduce il termine quadratico di circa **1.6 volte** ((14711/11775)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 10962 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_70_2/soglia_12/rfd_potate_bridges_70_2_soglia_12.csv`
