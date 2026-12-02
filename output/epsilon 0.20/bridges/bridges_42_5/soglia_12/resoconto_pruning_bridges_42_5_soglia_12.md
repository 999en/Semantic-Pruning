# Potatura semantica delle RFD — bridges_42_5, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_bridges.csv`
- Dataset: `bridges_42_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 14711 |
| RFD dopo il pruning | 12144 |
| RFD rimosse | 2567 |
| Riduzione | 17.4% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 12144 |
| Cluster con più di una RFD | 381 |
| Cluster da una sola RFD | 11763 |
| RFD con donor set vuoto (non fuse) | 11631 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.47x |

## Lettura del risultato

La riduzione è 17.4% (2567 regole su 14711). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 381 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=REL-L, soglia RHS=2. Cluster di 3 regole; rappresentante scelta: #10963 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=6) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 10963 | `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=6) [RHS<=2]` | 3 | 10 | 0.1000 | 0.0000 | **rappresentante** |
| 10965 | `REL-L <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=4) [RHS<=2]` | 3 | 9 | 0.2000 | 0.1000 | sbilanciata (somma distanze 0.2000 contro 0.1000) |
| 11113 | `REL-L <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=12, RIVER<=11) [RHS<=2]` | 4 | 10 | 0.1000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #11113 ha 4 attributi LHS contro 3 di #10963, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=TYPE, soglia RHS=7. Cluster di 25 regole; rappresentante scelta: #12699 `TYPE <- (LANES<=1.2, LENGTH<=70, LOCATION<=12, MATERIAL<=4) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 12699 | `TYPE <- (LANES<=1.2, LENGTH<=70, LOCATION<=12, MATERIAL<=4) [RHS<=7]` | 4 | 6 | 1.5190 | 0.0000 | **rappresentante** |
| 12855 | `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, RIVER<=11) [RHS<=7]` | 4 | 7 | 3.5952 | 0.1429 | sbilanciata (somma distanze 3.5952 contro 1.5190) |
| 13018 | `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, LOCATION<=12) [RHS<=7]` | 4 | 7 | 3.5952 | 0.1429 | sbilanciata (somma distanze 3.5952 contro 1.5190) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #12699 ha la somma di distanze minima (1.5190). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #12855 (3.5952). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 12 | #2567 `LOCATION <- (LENGTH<=0, RIVER<=11, SPAN<=5) [RHS<=12]` | #2507, #2534, #2541, #2542, #2580, #2614, #2631, #2632, #2653, #2689, #2690, #2693, #2713, #2725, #2752, #2754 | condizione ridondante × 16 |
| RHS=LOCATION, soglia 12 | #2508 `LOCATION <- (LANES<=1.2, LENGTH<=80, RIVER<=1, T-OR-D<=12) [RHS<=12]` | #2599 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2509 `LOCATION <- (CLEAR-G<=12, ERECTED<=4, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=12]` | #2781 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2731 `LOCATION <- (LENGTH<=70, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=12]` | #2510, #2511, #2514, #2533, #2562, #2602, #2603, #2643, #2644, #2736, #2738, #2771, #2772 | condizione ridondante × 13 |
| RHS=LOCATION, soglia 12 | #2675 `LOCATION <- (ERECTED<=12, LENGTH<=90, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=12]` | #2512, #2575, #2606, #2642 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 12 | #2676 `LOCATION <- (ERECTED<=12, LENGTH<=120, REL-L<=1, RIVER<=1, TYPE<=5) [RHS<=12]` | #2513, #2605, #2633 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #2665 `LOCATION <- (ERECTED<=6, LANES<=1.2, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #2520, #2555, #2710 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #2646 `LOCATION <- (ERECTED<=3, LENGTH<=120, REL-L<=0, TYPE<=5) [RHS<=12]` | #2524, #2525, #2554, #2558, #2560, #2569, #2571, #2579, #2609, #2635, #2760 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 12 | #2697 `LOCATION <- (ERECTED<=7, LENGTH<=100, RIVER<=1, SPAN<=5) [RHS<=12]` | #2535, #2536, #2537, #2538, #2540, #2548, #2573, #2583, #2584, #2615, #2677, #2699 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2698 `LOCATION <- (ERECTED<=4, LENGTH<=120, RIVER<=1, SPAN<=5) [RHS<=12]` | #2539, #2574, #2657 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #2590 `LOCATION <- (ERECTED<=5, LENGTH<=110, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=12]` | #2543, #2578, #2628, #2630, #2655 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 12 | #2709 `LOCATION <- (ERECTED<=7, LENGTH<=100, REL-L<=1, RIVER<=1) [RHS<=12]` | #2547 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2715 `LOCATION <- (ERECTED<=7, ID<=1, LENGTH<=120, RIVER<=1) [RHS<=12]` | #2550 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2564 `LOCATION <- (CLEAR-G<=12, ID<=2, LENGTH<=40, REL-L<=0, T-OR-D<=12, TYPE<=6) [RHS<=12]` | #2565, #2610 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #2566 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5) [RHS<=12]` | #2601, #2650, #2688, #2702 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 12 | #2637 `LOCATION <- (ERECTED<=1, LENGTH<=120, SPAN<=5, TYPE<=4) [RHS<=12]` | #2589, #2667, #2741 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #2591 `LOCATION <- (LENGTH<=10, REL-L<=0, RIVER<=11) [RHS<=12]` | #2757 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2600 `LOCATION <- (LANES<=1.2, LENGTH<=120, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=12) [RHS<=12]` | #2735 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2696 `LOCATION <- (CLEAR-G<=12, LENGTH<=10, REL-L<=0, TYPE<=7) [RHS<=12]` | #2613, #2623, #2658, #2679 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 12 | #2618 `LOCATION <- (ERECTED<=7, LENGTH<=120, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=12]` | #2662 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2695 `LOCATION <- (LENGTH<=20, PURPOSE<=6, REL-L<=12, RIVER<=1, SPAN<=5) [RHS<=12]` | #2654, #2691, #2751, #2756 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 12 | #2678 `LOCATION <- (ERECTED<=7, LENGTH<=100, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=12]` | #2737 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2682 `LOCATION <- (CLEAR-G<=12, ERECTED<=7, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=12]` | #2776 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2746 `LOCATION <- (ERECTED<=7, LANES<=1.2, LENGTH<=120, RIVER<=1) [RHS<=12]` | #2714, #2747, #2766 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2720 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=80, RIVER<=11, T-OR-D<=12, TYPE<=6) [RHS<=12]` | #2718, #2761, #2769 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2786 `LOCATION <- (CLEAR-G<=12, LENGTH<=30, PURPOSE<=6, REL-L<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #2885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2863 `LOCATION <- (ID<=1, LENGTH<=100, RIVER<=11, TYPE<=5) [RHS<=11]` | #2788, #2799, #2823, #2864, #2920 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2836 `LOCATION <- (ERECTED<=4, LENGTH<=120, REL-L<=1, RIVER<=1) [RHS<=11]` | #2790, #2792, #2814, #2824, #2825, #2842, #2843, #2860, #2916 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 11 | #2855 `LOCATION <- (LENGTH<=50, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=11]` | #2791, #2793, #2796, #2817, #2851, #2875, #2877, #2897, #2919, #2921 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 11 | #2794 `LOCATION <- (ERECTED<=11, ID<=2, LENGTH<=100, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=11]` | #2879, #2905 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 11 | #2830 `LOCATION <- (ERECTED<=7, LENGTH<=90, RIVER<=1, SPAN<=5) [RHS<=11]` | #2795, #2809, #2810, #2813, #2815, #2818, #2819, #2820, #2821, #2822, #2835, #2837, #2853, #2866, #2867, #2894, #2903 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 11 | #2808 `LOCATION <- (ERECTED<=7, LENGTH<=100, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=11]` | #2798, #2848, #2900 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2883 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, REL-L<=0, TYPE<=6) [RHS<=11]` | #2801, #2845, #2892, #2906 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 11 | #2807 `LOCATION <- (CLEAR-G<=12, ID<=1, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=11]` | #2816 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2811 `LOCATION <- (ERECTED<=7, LENGTH<=120, REL-L<=1, RIVER<=1, TYPE<=7) [RHS<=11]` | #2880 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2812 `LOCATION <- (ERECTED<=9, LENGTH<=100, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=11]` | #2854, #2918 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #2849 `LOCATION <- (ERECTED<=5, LANES<=1.2, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=11]` | #2850, #2852, #2868, #2882, #2910, #2911 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2908 `LOCATION <- (CLEAR-G<=12, ERECTED<=4, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #2856 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2871 `LOCATION <- (LANES<=1.2, LENGTH<=40, MATERIAL<=4, REL-L<=0, TYPE<=6) [RHS<=11]` | #2878 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2902 `LOCATION <- (CLEAR-G<=12, ERECTED<=5, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #2873 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2876 `LOCATION <- (ID<=2, LENGTH<=40, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=11]` | #2922 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2907 `LOCATION <- (CLEAR-G<=12, ERECTED<=2, REL-L<=1, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=11]` | #2914, #2915 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 11 | #2923 `LOCATION <- (LANES<=1.2, LENGTH<=30, MATERIAL<=4, PURPOSE<=6, T-OR-D<=12, TYPE<=6) [RHS<=11]` | #2917 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #2951 `LOCATION <- (ERECTED<=11, LANES<=1.2, LENGTH<=120, REL-L<=1, RIVER<=1) [RHS<=10]` | #2926, #2976 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 10 | #2957 `LOCATION <- (ERECTED<=1, LENGTH<=120, REL-L<=1, TYPE<=5) [RHS<=10]` | #2930, #2934, #2936, #2952, #2956, #2960 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 10 | #2932 `LOCATION <- (CLEAR-G<=12, ID<=1, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=10]` | #2965 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #2966 `LOCATION <- (ERECTED<=5, LANES<=1.2, MATERIAL<=4, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=10]` | #2944, #2945, #2949, #2967 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 9 | #2986 `LOCATION <- (LANES<=1.2, LENGTH<=20, RIVER<=11) [RHS<=9]` | #2984, #2987 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #3039 `LOCATION <- (ERECTED<=2, LENGTH<=120, REL-L<=0, TYPE<=5) [RHS<=8]` | #2998, #3000, #3002, #3007, #3008, #3010, #3011, #3018, #3022, #3027, #3032, #3033, #3037, #3044, #3047, #3051, #3052, #3054, #3062, #3077, #3083, #3087 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #3070 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, RIVER<=11, T-OR-D<=12, TYPE<=6) [RHS<=8]` | #3006, #3082 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 8 | #3043 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #3012, #3028, #3034, #3035, #3057, #3060, #3061 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 8 | #3045 `LOCATION <- (CLEAR-G<=12, ID<=2, LENGTH<=50, PURPOSE<=6, SPAN<=3, T-OR-D<=12, TYPE<=6) [RHS<=8]` | #3078 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #3079 `LOCATION <- (CLEAR-G<=12, LENGTH<=50, PURPOSE<=6, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=8]` | #3046, #3058, #3069 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #3104 `LOCATION <- (ID<=2, LENGTH<=20, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=7]` | #3096, #3132, #3149, #3150, #3234, #3257, #3356, #3357, #3363, #3373, #3399 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3099 `LOCATION <- (LANES<=1.2, LENGTH<=40, RIVER<=1, T-OR-D<=12) [RHS<=7]` | #3100, #3110, #3176, #3192, #3267, #3298, #3326, #3364 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3262 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=110, RIVER<=11) [RHS<=7]` | #3101, #3125, #3128, #3134, #3175, #3180, #3246, #3248, #3249, #3250, #3251, #3252, #3253, #3280, #3359, #3360, #3405, #3408, #3411, #3421 | condizione ridondante × 20 |
| RHS=LOCATION, soglia 7 | #3375 `LOCATION <- (LENGTH<=30, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #3103, #3105, #3109, #3148, #3179, #3212, #3265, #3415 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 7 | #3201 `LOCATION <- (ERECTED<=5, LENGTH<=90, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=7]` | #3115, #3116, #3153, #3154, #3190, #3191, #3203, #3232, #3233, #3239, #3240, #3254, #3255, #3259, #3260, #3381 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3236 `LOCATION <- (LENGTH<=100, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=7]` | #3145, #3220, #3221, #3302, #3303 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 7 | #3279 `LOCATION <- (ERECTED<=7, LENGTH<=30, RIVER<=1) [RHS<=7]` | #3230 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3323 `LOCATION <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6, RIVER<=12, SPAN<=5, TYPE<=5) [RHS<=7]` | #3281, #3348, #3351, #3371, #3397, #3398, #3430 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #3798 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #3450, #3462, #3519, #3526, #3545, #3548, #3561, #3562, #3589, #3620, #3631, #3658, #3663, #3725, #3726, #3727, #3729, #3730, #3756, #3757, #3758, #3759, #3793, #3796, #3797, #3839, #3849, #3851, #3852, #3884 | condizione ridondante × 30 |
| RHS=LOCATION, soglia 6 | #3602 `LOCATION <- (ERECTED<=12, LANES<=1.2, LENGTH<=120, REL-L<=0, RIVER<=1) [RHS<=6]` | #3698, #3778 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #3988 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=5]` | #3909, #3911, #3912, #3925, #3941, #3944, #3946, #3969, #3978, #3979, #3981, #3985, #3999, #4000, #4011, #4013, #4023, #4026, #4030, #4035, #4048, #4049, #4050, #4057, #4058, #4061, #4062, #4063 | condizione ridondante × 28 |
| RHS=LOCATION, soglia 5 | #4027 `LOCATION <- (ERECTED<=12, LANES<=1.2, LENGTH<=120, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=5]` | #3956 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #4076 `LOCATION <- (ERECTED<=7, LENGTH<=120, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=4]` | #4213, #4269, #4295 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #4087 `LOCATION <- (ERECTED<=12, LENGTH<=20, RIVER<=11) [RHS<=4]` | #4183, #4230 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 3 | #4365 `LOCATION <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=0, RIVER<=11) [RHS<=3]` | #4424 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 3 | #4461 `LOCATION <- (LENGTH<=0, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=3]` | #4368, #4404, #4471, #4507 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 8 | #4839 `PURPOSE <- (T-OR-D<=12) [RHS<=8]` | #4840, #4843, #4844, #4845, #4847, #4848 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 7 | #5024 `PURPOSE <- (ERECTED<=6, RIVER<=11, SPAN<=3) [RHS<=7]` | #4850, #4893, #4895, #4963, #4998 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 7 | #4851 `PURPOSE <- (ERECTED<=3, REL-L<=0, RIVER<=11, SPAN<=12) [RHS<=7]` | #4858, #4911, #4999 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #4897 `PURPOSE <- (LENGTH<=20, LOCATION<=12, MATERIAL<=2) [RHS<=7]` | #4852, #5025 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #4853 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #4854, #4888 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #5013 `PURPOSE <- (ERECTED<=4, LOCATION<=12, SPAN<=5) [RHS<=7]` | #4859, #4902, #4931, #4945 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #4872 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #4861, #4873, #4880, #4926, #4927, #4958, #4960, #4968, #4970, #4985, #5006 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #4862 `PURPOSE <- (LENGTH<=40, MATERIAL<=4, REL-L<=1, TYPE<=5) [RHS<=7]` | #4956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4866 `PURPOSE <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=7]` | #4898, #4950 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4948 `PURPOSE <- (LENGTH<=20, LOCATION<=0) [RHS<=7]` | #4868, #4870, #5016 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #4875 `PURPOSE <- (ERECTED<=2, LOCATION<=12, MATERIAL<=2) [RHS<=7]` | #4939, #4969, #4976 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4925 `PURPOSE <- (CLEAR-G<=12, ERECTED<=2, RIVER<=11) [RHS<=7]` | #4877, #4878, #4914, #4957, #4971, #4996 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #4881 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #4918, #4919, #4936, #5000, #5001, #5027 | condizione ridondante × 6 |
| RHS=PURPOSE, soglia 7 | #4892 `PURPOSE <- (LENGTH<=40, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=7]` | #5009 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4894 `PURPOSE <- (ERECTED<=12, RIVER<=11, SPAN<=12, TYPE<=5) [RHS<=7]` | #4910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4899 `PURPOSE <- (LENGTH<=90, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #4904, #4949 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4900 `PURPOSE <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=12, TYPE<=5) [RHS<=7]` | #4992 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4975 `PURPOSE <- (ERECTED<=2, LOCATION<=12, TYPE<=7) [RHS<=7]` | #4903, #4940, #4941, #4978 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4920 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #4905, #4906, #4908, #4942, #5020 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #4909 `PURPOSE <- (ERECTED<=6, MATERIAL<=4, RIVER<=11, SPAN<=5) [RHS<=7]` | #4921, #5003 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4915 `PURPOSE <- (ERECTED<=2, RIVER<=11, TYPE<=7) [RHS<=7]` | #4953 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #5014 `PURPOSE <- (ERECTED<=6, LOCATION<=12, SPAN<=3) [RHS<=7]` | #4916, #4924, #4964 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #5023 `PURPOSE <- (ERECTED<=4, RIVER<=11, SPAN<=5) [RHS<=7]` | #4922, #4961, #5010 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #4923 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #5026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4991 `PURPOSE <- (ERECTED<=2, REL-L<=0, RIVER<=11) [RHS<=7]` | #4929 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4932 `PURPOSE <- (ERECTED<=12, LOCATION<=12, MATERIAL<=2, SPAN<=12) [RHS<=7]` | #4965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4947 `PURPOSE <- (LENGTH<=20, MATERIAL<=2, RIVER<=11) [RHS<=7]` | #4934 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4952 `PURPOSE <- (ERECTED<=4, LOCATION<=9, RIVER<=11, TYPE<=5) [RHS<=7]` | #4954 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4962 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, RIVER<=11, SPAN<=12) [RHS<=7]` | #4988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5008 `PURPOSE <- (LENGTH<=40, REL-L<=1, TYPE<=4) [RHS<=7]` | #4972 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4979 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #4973 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #5033 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #5035, #5040, #5045, #5047, #5048, #5049, #5054, #5056, #5068, #5070 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #5084 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #5077, #5088, #5092 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5348 `PURPOSE <- (ID<=1, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #5109, #5159, #5260, #5361, #5362, #5365, #5391, #5417, #5418, #5533, #5537, #5538, #5576, #5662, #5678, #5679, #5745, #5752, #5780, #5813 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 0 | #5113 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=120, LOCATION<=4) [RHS<=0]` | #5572 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #5155 `PURPOSE <- (ERECTED<=2, ID<=1, LANES<=1.2, LOCATION<=4, MATERIAL<=2) [RHS<=0]` | #5115, #5163, #5223, #5224, #5226, #5227, #5241, #5242, #5290, #5473, #5566, #5575, #5604, #5636, #5637, #5641, #5692 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5328 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #5124, #5261, #5793, #5834 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=PURPOSE, soglia 0 | #5684 `PURPOSE <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, REL-L<=1) [RHS<=0]` | #5125, #5597, #5791 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5400 `PURPOSE <- (LANES<=1.2, LENGTH<=80, LOCATION<=0) [RHS<=0]` | #5126, #5256, #5401, #5552, #5553, #5562, #5595, #5686, #5794 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5132 `PURPOSE <- (ERECTED<=12, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #5197, #5219, #5249, #5310, #5311, #5367, #5380, #5381, #5382, #5383, #5421, #5487, #5489, #5625, #5633, #5639, #5650, #5651, #5664, #5728, #5827, #5828 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 0 | #5532 `PURPOSE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=20, LOCATION<=6, T-OR-D<=12) [RHS<=0]` | #5142, #5531, #5767, #5785 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5396 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #5167, #5351, #5518, #5569 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=PURPOSE, soglia 0 | #5207 `PURPOSE <- (CLEAR-G<=12, ID<=1, LENGTH<=10, RIVER<=11, TYPE<=5) [RHS<=0]` | #5285, #5286, #5315, #5377, #5594, #5643, #5680, #5759, #5802, #5803 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #5332 `PURPOSE <- (LANES<=1.2, LENGTH<=70, LOCATION<=1, MATERIAL<=2) [RHS<=0]` | #5243, #5264, #5364, #5459, #5577, #5618, #5673, #5712, #5718, #5719, #5801 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5326 `PURPOSE <- (LANES<=1.2, LENGTH<=20, LOCATION<=4, MATERIAL<=2) [RHS<=0]` | #5262, #5265, #5331, #5355, #5398, #5836, #5837, #5839 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #5283 `PURPOSE <- (LANES<=0.9, LENGTH<=20, LOCATION<=12, REL-L<=0, T-OR-D<=12) [RHS<=0]` | #5276, #5280, #5303, #5304, #5338, #5350, #5356, #5388, #5485, #5508, #5631, #5703, #5720, #5732, #5740, #5746, #5747, #5748, #5789, #5790 | a parità di distanza, si tiene la prima nell'ordine del file × 11; condizione ridondante × 9 |
| RHS=PURPOSE, soglia 0 | #5695 `PURPOSE <- (LANES<=1.2, LENGTH<=20, REL-L<=0, TYPE<=5) [RHS<=0]` | #5277, #5278 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #5287 `PURPOSE <- (CLEAR-G<=12, ID<=1, LENGTH<=10, LOCATION<=12, TYPE<=5) [RHS<=0]` | #5378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5297 `PURPOSE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=10, RIVER<=11, TYPE<=5) [RHS<=0]` | #5314, #5711, #5713, #5723 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5352 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #5302, #5349 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=PURPOSE, soglia 0 | #5717 `PURPOSE <- (LANES<=1.2, LENGTH<=10, LOCATION<=12, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #5305, #5486, #5731, #5733 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5560 `PURPOSE <- (LANES<=1.2, LENGTH<=10, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=0]` | #5335, #5336, #5337, #5431, #5432, #5477, #5478, #5609, #5617, #5626, #5672, #5675 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5835 `PURPOSE <- (LANES<=0.9, LENGTH<=120, LOCATION<=3, TYPE<=4) [RHS<=0]` | #5354 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #5359 `PURPOSE <- (LANES<=0.9, LENGTH<=20, REL-L<=0, SPAN<=5, T-OR-D<=12) [RHS<=0]` | #5360 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5363 `PURPOSE <- (ID<=1, LENGTH<=10, LOCATION<=12, MATERIAL<=2) [RHS<=0]` | #5539, #5573 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #5550 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #5469, #5510, #5511, #5551, #5708 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5509 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=2, MATERIAL<=2, SPAN<=12, T-OR-D<=12) [RHS<=0]` | #5765 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #5557 `PURPOSE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=0, RIVER<=11) [RHS<=0]` | #5792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5674 `PURPOSE <- (LANES<=0.9, LENGTH<=120, LOCATION<=4, SPAN<=5, TYPE<=4) [RHS<=0]` | #5582, #5676, #5754, #5832 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5687 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=1, REL-L<=12) [RHS<=0]` | #5596 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #5831 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #5670, #5753 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 0 | #5812 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=120, LOCATION<=5, REL-L<=0) [RHS<=0]` | #5764 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 20 | #5935 `LENGTH <- (ERECTED<=4, LANES<=1.2, LOCATION<=1, MATERIAL<=4, T-OR-D<=12, TYPE<=6) [RHS<=20]` | #5977 | condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #6440 `LANES <- (CLEAR-G<=12, ERECTED<=12, LOCATION<=1, REL-L<=0, SPAN<=5, T-OR-D<=12) [RHS<=1]` | #6189, #6441, #6453, #6454 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6194 `LANES <- (CLEAR-G<=12, ID<=1, LOCATION<=0, REL-L<=12, T-OR-D<=12) [RHS<=1]` | #6352, #6442 | condizione ridondante × 2 |
| RHS=LANES, soglia 1 | #6406 `LANES <- (CLEAR-G<=12, ID<=1, LENGTH<=70, LOCATION<=4, T-OR-D<=12) [RHS<=1]` | #6355, #6426, #6427 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #7317 `LANES <- (CLEAR-G<=12, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #6535, #6582, #6614, #6640, #6903, #7232, #7408, #7462 | condizione ridondante × 8 |
| RHS=LANES, soglia 0 | #7169 `LANES <- (CLEAR-G<=12, ID<=1, LENGTH<=70, LOCATION<=4, PURPOSE<=7, T-OR-D<=12) [RHS<=0]` | #6609 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #6613 `LANES <- (CLEAR-G<=12, ERECTED<=0, ID<=2, LOCATION<=12, REL-L<=0, T-OR-D<=12) [RHS<=0]` | #6639, #6835, #7114, #7262, #7418, #7577 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #6635 `LANES <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #6724, #6963, #7026 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #7327 `LANES <- (CLEAR-G<=12, ID<=1, LOCATION<=0, PURPOSE<=7, REL-L<=12, T-OR-D<=12) [RHS<=0]` | #6637, #6638, #6998 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #7256 `LANES <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=2, REL-L<=0, T-OR-D<=12) [RHS<=0]` | #6664, #6791, #6899, #7047, #7150, #7515, #7516, #7517, #7531, #7532, #7533, #7534 | condizione ridondante × 12 |
| RHS=LANES, soglia 0 | #6714 `LANES <- (CLEAR-G<=12, ERECTED<=1, ID<=1, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #6992, #7338 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #7513 `LANES <- (CLEAR-G<=12, ERECTED<=3, LOCATION<=1, REL-L<=0, SPAN<=12, T-OR-D<=12) [RHS<=0]` | #6869, #7005, #7148, #7149, #7384, #7385, #7407, #7514, #7529, #7530 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #6978 `LANES <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #7117 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #7246 `LANES <- (CLEAR-G<=12, ERECTED<=1, ID<=1, MATERIAL<=4, PURPOSE<=6, REL-L<=1, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=0]` | #7443 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7996 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #7732, #7786, #7823, #7830, #7831, #7938, #8004, #8220, #8352 | condizione ridondante × 9 |
| RHS=CLEAR-G, soglia 0 | #7733 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #8345 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8168 `CLEAR-G <- (ERECTED<=12, LANES<=0.9, LENGTH<=70, TYPE<=5) [RHS<=0]` | #7742, #7828, #7880, #7927, #8297 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #7746 `CLEAR-G <- (ID<=1, LENGTH<=40, RIVER<=11, SPAN<=5) [RHS<=0]` | #7810, #7874, #7960, #7975, #8034, #8210, #8238, #8304, #8305, #8414 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #7879 `CLEAR-G <- (LENGTH<=40, LOCATION<=12, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #7758, #7759, #7770, #7772, #7780, #7791, #7801, #7864, #8075, #8076, #8087, #8177, #8271, #8273, #8288, #8349, #8350 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #8431 `CLEAR-G <- (ERECTED<=11, LENGTH<=0) [RHS<=0]` | #7761, #7762, #7789, #7795, #7800, #7806, #7819, #7825, #7856, #7857, #7877, #7894, #7917, #7918, #7919, #7920, #7921, #7924, #7944, #7952, #7954, #7955, #7972, #8093, #8094, #8096, #8099, #8110, #8128, #8136, #8153, #8169, #8201, #8203, #8204, #8205, #8245, #8268, #8278, #8281, #8298, #8337, #8338, #8344, #8346, #8353, #8370, #8371, #8372, #8373, #8382, #8401, #8402, #8412 | condizione ridondante × 54 |
| RHS=CLEAR-G, soglia 0 | #7878 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #7771, #7779, #7781, #7805, #7809, #7835, #7876, #7907, #7932, #7936, #7945, #7948, #7953, #7977, #7978, #7987, #8011, #8037, #8038, #8059, #8088, #8103, #8138, #8142, #8143, #8175, #8191, #8233, #8256, #8257, #8258, #8259, #8274, #8293, #8294, #8299, #8308, #8313, #8328, #8391, #8394, #8418, #8419, #8420, #8429 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=CLEAR-G, soglia 0 | #7774 `CLEAR-G <- (ERECTED<=12, LOCATION<=0, REL-L<=0) [RHS<=0]` | #7814, #7897, #7926, #8024, #8031, #8127, #8141, #8147, #8261, #8276, #8282, #8302, #8375 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #8250 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #7777, #7787, #7796, #7820, #7822, #7848, #7904, #7961, #7973, #8030, #8033, #8078, #8145, #8236, #8303, #8310, #8334 | condizione ridondante × 17 |
| RHS=CLEAR-G, soglia 0 | #7964 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=12) [RHS<=0]` | #7778, #7965 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7794 `CLEAR-G <- (ID<=1, LENGTH<=70, MATERIAL<=4, RIVER<=12, TYPE<=5) [RHS<=0]` | #7910 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8095 `CLEAR-G <- (ERECTED<=7, LENGTH<=30, TYPE<=6) [RHS<=0]` | #7815, #7816, #8097, #8098, #8146, #8167, #8170, #8171, #8280, #8413 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7906 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #7824, #7896, #7974, #8046, #8239, #8290, #8291, #8387 | condizione ridondante × 8 |
| RHS=CLEAR-G, soglia 0 | #7834 `CLEAR-G <- (ERECTED<=11, LENGTH<=30, PURPOSE<=7, REL-L<=1) [RHS<=0]` | #7895, #8206, #8422 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #7899 `CLEAR-G <- (ERECTED<=12, LANES<=1.2, LOCATION<=1, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #7956, #7976, #7983, #8068, #8228, #8408 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=CLEAR-G, soglia 0 | #7905 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #8003, #8045, #8221, #8383 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #7958 `CLEAR-G <- (LANES<=1.2, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #8149, #8358 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #8008 `CLEAR-G <- (LENGTH<=30, LOCATION<=12, MATERIAL<=2, T-OR-D<=12) [RHS<=0]` | #7971, #8071, #8187, #8207, #8208, #8211, #8212, #8265 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #8134 `CLEAR-G <- (ERECTED<=12, LANES<=1.2, LOCATION<=1, TYPE<=5) [RHS<=0]` | #8064, #8183, #8184, #8343 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #8306 `CLEAR-G <- (LANES<=1.2, LENGTH<=70, MATERIAL<=4, RIVER<=1, T-OR-D<=12) [RHS<=0]` | #8117, #8216, #8217, #8307 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8129 `CLEAR-G <- (LENGTH<=70, LOCATION<=12, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #8148, #8296, #8329, #8348 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #8188 `CLEAR-G <- (ERECTED<=12, LANES<=1.2, LOCATION<=1, REL-L<=0, T-OR-D<=12) [RHS<=0]` | #8150, #8240 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8224 `CLEAR-G <- (ERECTED<=12, LANES<=0.9, LOCATION<=1, T-OR-D<=12) [RHS<=0]` | #8374 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8546 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=12, SPAN<=3, TYPE<=4) [RHS<=0]` | #8436, #8437, #8438, #8442, #8455, #8456, #8477, #8478, #8479, #8539, #8586, #8596, #8683, #8684, #8791, #8814, #8846, #8930, #8994, #9013, #9040 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8574 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=10, TYPE<=5) [RHS<=0]` | #8463, #8464, #8465, #8575, #8577, #8612, #8613, #8695, #8727, #8773, #8795, #8871, #8872, #8873, #8874, #8875, #8925, #8926, #8927, #8939, #8940, #8949, #8951, #8953, #9023, #9024, #9092, #9093, #9096, #9097 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #8647 `T-OR-D <- (ERECTED<=0, ID<=1, LOCATION<=4) [RHS<=0]` | #8469, #8563, #8649, #8934, #9036, #9037, #9039, #9046, #9047, #9048 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8894 `T-OR-D <- (CLEAR-G<=12, ID<=1, LANES<=1.2, PURPOSE<=6, RIVER<=11, SPAN<=12, TYPE<=4) [RHS<=0]` | #8497 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8783 `T-OR-D <- (ERECTED<=12, LENGTH<=20, TYPE<=4) [RHS<=0]` | #8535, #8540, #8541, #8550, #8569, #8625, #8644, #8670, #8672, #8673, #8697, #8784, #8801, #8828, #8938, #8981, #8991, #9006, #9062, #9094 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8545 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #8623, #8863 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8547 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=7, SPAN<=5, TYPE<=4) [RHS<=0]` | #8588, #8659, #8687, #8799, #8824, #8831, #8868, #8973, #9004, #9033 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8561 `T-OR-D <- (CLEAR-G<=12, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #9057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8774 `T-OR-D <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=100, RIVER<=11, TYPE<=6) [RHS<=0]` | #8573, #8775 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8617 `T-OR-D <- (ERECTED<=0, ID<=1, SPAN<=12, TYPE<=4) [RHS<=0]` | #8803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9015 `T-OR-D <- (ERECTED<=1, ID<=1, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=0]` | #8624, #8660 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8645 `T-OR-D <- (ERECTED<=2, ID<=1, LANES<=1.2, RIVER<=11, SPAN<=12, TYPE<=4) [RHS<=0]` | #8779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9084 `T-OR-D <- (CLEAR-G<=12, LENGTH<=10, TYPE<=5) [RHS<=0]` | #8796 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #9083 `T-OR-D <- (CLEAR-G<=12, LENGTH<=20, TYPE<=4) [RHS<=0]` | #8974, #8980, #9044, #9095 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 5 | #9105 `MATERIAL <- (ERECTED<=6, LOCATION<=12) [RHS<=5]` | #9123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #9106 `MATERIAL <- (ERECTED<=12, LOCATION<=0) [RHS<=5]` | #9112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #9107 `MATERIAL <- (T-OR-D<=12) [RHS<=5]` | #9108, #9111 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #9115 `MATERIAL <- (ERECTED<=12, ID<=2, LOCATION<=12) [RHS<=5]` | #9122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #9119 `MATERIAL <- (CLEAR-G<=12, ID<=1, LOCATION<=2) [RHS<=5]` | #9116 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9138 `MATERIAL <- (ERECTED<=12, LOCATION<=0, REL-L<=0) [RHS<=3]` | #9238, #9272 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9583 `MATERIAL <- (ERECTED<=6, LOCATION<=0, REL-L<=0) [RHS<=0]` | #9620, #9665, #9786, #9947, #10028, #10091, #10152 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #10354 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=11) [RHS<=6]` | #10314, #10442, #10520, #10521 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #10339 `SPAN <- (LENGTH<=120, LOCATION<=3, REL-L<=0) [RHS<=6]` | #10315, #10318 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10316 `SPAN <- (CLEAR-G<=12, LANES<=0.9, LOCATION<=0, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #10329, #10380, #10386, #10426, #10487 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10373 `SPAN <- (ID<=1, LENGTH<=120, LOCATION<=12, PURPOSE<=6) [RHS<=6]` | #10317, #10421 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10365 `SPAN <- (ERECTED<=0, RIVER<=11) [RHS<=6]` | #10323, #10341, #10396, #10397, #10403, #10458, #10473 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10324 `SPAN <- (ERECTED<=4, LANES<=1.2, LOCATION<=1) [RHS<=6]` | #10394 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10325 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=1) [RHS<=6]` | #10328, #10371, #10372, #10395, #10420, #10432, #10433, #10434, #10435, #10436, #10449, #10469, #10470, #10494, #10495, #10508, #10526 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10326 `SPAN <- (ID<=1, LENGTH<=50, PURPOSE<=6) [RHS<=6]` | #10456 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10392 `SPAN <- (ERECTED<=1, LOCATION<=5, PURPOSE<=3, REL-L<=0, T-OR-D<=12) [RHS<=6]` | #10332, #10382, #10383, #10483 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #10358 `SPAN <- (ERECTED<=3, ID<=1, LANES<=1.2, PURPOSE<=6, REL-L<=1, RIVER<=11) [RHS<=6]` | #10335, #10359, #10486 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10428 `SPAN <- (LENGTH<=20, LOCATION<=2) [RHS<=6]` | #10336, #10510, #10525 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10524 `SPAN <- (ERECTED<=9, LENGTH<=80) [RHS<=6]` | #10337, #10356, #10455 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #10481 `SPAN <- (LENGTH<=120, LOCATION<=2, RIVER<=12) [RHS<=6]` | #10338, #10512 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10349 `SPAN <- (ERECTED<=9, LENGTH<=90, TYPE<=5) [RHS<=6]` | #10355, #10514 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10368 `SPAN <- (ERECTED<=3, LOCATION<=7, PURPOSE<=3, REL-L<=0, RIVER<=11) [RHS<=6]` | #10350, #10360, #10407, #10408 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #10374 `SPAN <- (ID<=3, LENGTH<=120, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #10363, #10411, #10423, #10446, #10450 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10381 `SPAN <- (CLEAR-G<=12, LOCATION<=0, PURPOSE<=5, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #10425 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10387 `SPAN <- (LENGTH<=40, REL-L<=0, RIVER<=11) [RHS<=6]` | #10390, #10504 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #10391 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=12, T-OR-D<=12) [RHS<=6]` | #10467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10419 `SPAN <- (ID<=1, LOCATION<=3, MATERIAL<=2, PURPOSE<=3, REL-L<=0, RIVER<=11) [RHS<=6]` | #10399, #10447, #10480 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10404 `SPAN <- (ERECTED<=4, LANES<=1.2, LOCATION<=2, T-OR-D<=12) [RHS<=6]` | #10472, #10502, #10503 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10518 `SPAN <- (LENGTH<=120, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #10422, #10452 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10443 `SPAN <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=12) [RHS<=6]` | #10448, #10471, #10501 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10548 `SPAN <- (ID<=1, LANES<=1.2, LOCATION<=1, PURPOSE<=6, REL-L<=1, TYPE<=7) [RHS<=0]` | #10549, #10822, #10843 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #10898 `SPAN <- (ERECTED<=0, LOCATION<=1) [RHS<=0]` | #10588, #10603, #10605, #10644, #10649, #10657, #10663, #10666, #10680, #10736, #10745, #10747, #10757, #10758, #10773, #10785, #10787, #10789, #10840, #10841, #10855, #10858, #10860, #10871, #10879, #10880, #10901, #10944 | condizione ridondante × 28 |
| RHS=SPAN, soglia 0 | #10725 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=0, TYPE<=7) [RHS<=0]` | #10601, #10630, #10683, #10684, #10933, #10934, #10935 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #10606 `SPAN <- (CLEAR-G<=12, ERECTED<=0, LANES<=1.2, LOCATION<=2) [RHS<=0]` | #10685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10607 `SPAN <- (ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=4, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #10686, #10920 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #10737 `SPAN <- (ERECTED<=1, LANES<=1.2, LOCATION<=1) [RHS<=0]` | #10676, #10735, #10746, #10764, #10783, #10786, #10788, #10819, #10857, #10859, #10867, #10882, #10902 | condizione ridondante × 13 |
| RHS=SPAN, soglia 0 | #10875 `SPAN <- (CLEAR-G<=12, ERECTED<=4, LOCATION<=0) [RHS<=0]` | #10687, #10688, #10689, #10734 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #10950 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11018 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=11, SPAN<=12) [RHS<=2]` | #10951, #10981, #11003, #11023, #11074 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #11087 `REL-L <- (ERECTED<=8, ID<=1, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #10952, #11075, #11121, #11151, #11166 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10994 `REL-L <- (ERECTED<=8, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #10953, #10954, #11084, #11136, #11174, #11175, #11180, #11188, #11190 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11120 `REL-L <- (LANES<=1.2, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #10962, #11030 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #10963 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #10965, #11113 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10966 `REL-L <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=70, RIVER<=11) [RHS<=2]` | #11077 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10987 `REL-L <- (ERECTED<=8, ID<=1, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #10971, #11010, #11039, #11173, #11176 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11066 `REL-L <- (LENGTH<=30, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #10972, #10995, #10996, #11072, #11104, #11165 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11078 `REL-L <- (LENGTH<=10, MATERIAL<=2, PURPOSE<=7) [RHS<=2]` | #10973, #10975, #10976, #10977, #10978, #10979, #10998, #11040, #11044, #11133 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11056 `REL-L <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, T-OR-D<=12) [RHS<=2]` | #10974, #11057 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11107 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6) [RHS<=2]` | #10983 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11138 `REL-L <- (ERECTED<=12, RIVER<=11, SPAN<=12, TYPE<=4) [RHS<=2]` | #10984, #10991, #10999, #11079, #11157, #11171, #11210 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11214 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=12, SPAN<=12) [RHS<=2]` | #10988, #10992, #11009, #11019, #11106, #11116, #11189, #11203, #11231 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=REL-L, soglia 2 | #11146 `REL-L <- (ID<=1, LENGTH<=70, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #10989, #11161, #11213 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11020 `REL-L <- (ERECTED<=12, SPAN<=5, TYPE<=4) [RHS<=2]` | #10990, #11233 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #10993 `REL-L <- (ERECTED<=12, LOCATION<=3, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11011, #11135, #11223 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11031 `REL-L <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #10997 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11243 `REL-L <- (ERECTED<=2, LENGTH<=60) [RHS<=2]` | #11000, #11001, #11004, #11005, #11017, #11033, #11036, #11045, #11060, #11069, #11094, #11095, #11101, #11102, #11108, #11122, #11125, #11132, #11152, #11206, #11217, #11218, #11224, #11225 | condizione ridondante × 24 |
| RHS=REL-L, soglia 2 | #11156 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #11008, #11024 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11014 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #11097, #11222 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11022 `REL-L <- (ERECTED<=0, PURPOSE<=6, RIVER<=11) [RHS<=2]` | #11076 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11073 `REL-L <- (LENGTH<=20, MATERIAL<=2, SPAN<=5, T-OR-D<=12) [RHS<=2]` | #11028, #11086 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11068 `REL-L <- (ID<=1, LENGTH<=120, TYPE<=4) [RHS<=2]` | #11035 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11037 `REL-L <- (ERECTED<=12, ID<=1, SPAN<=5, TYPE<=4) [RHS<=2]` | #11178 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11038 `REL-L <- (CLEAR-G<=12, LENGTH<=70, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #11201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11041 `REL-L <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #11042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11048 `REL-L <- (ERECTED<=0, ID<=1, LOCATION<=12) [RHS<=2]` | #11199 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11127 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=110, LOCATION<=12) [RHS<=2]` | #11065, #11202, #11230 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11172 `REL-L <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=20, TYPE<=7) [RHS<=2]` | #11067, #11236 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11216 `REL-L <- (CLEAR-G<=12, LENGTH<=70, RIVER<=11, TYPE<=5) [RHS<=2]` | #11085, #11197, #11235 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11093 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=120, RIVER<=11, SPAN<=5) [RHS<=2]` | #11150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11103 `REL-L <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=20, TYPE<=7) [RHS<=2]` | #11212 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11105 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=11, SPAN<=12) [RHS<=2]` | #11227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11109 `REL-L <- (CLEAR-G<=12, LANES<=1.2, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11129 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=12) [RHS<=2]` | #11117 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11130 `REL-L <- (CLEAR-G<=12, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #11131 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11137 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, SPAN<=12) [RHS<=2]` | #11148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11143 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, RIVER<=11) [RHS<=2]` | #11226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11192 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=12) [RHS<=2]` | #11160, #11164, #11228 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11193 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=12) [RHS<=2]` | #11229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11204 `REL-L <- (ERECTED<=5, LOCATION<=1) [RHS<=2]` | #11221 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11207 `REL-L <- (ID<=2, LENGTH<=30, MATERIAL<=4, PURPOSE<=6) [RHS<=2]` | #11208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11247 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11405, #11608 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11329 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #11248, #11283, #11321, #11322, #11335, #11483, #11582, #11597, #11646, #11697 | condizione ridondante × 10 |
| RHS=REL-L, soglia 1 | #11470 `REL-L <- (ERECTED<=5, ID<=1, LANES<=1.2, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=1]` | #11249, #11408, #11409, #11472, #11514, #11569 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11316 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=11, SPAN<=12, TYPE<=5) [RHS<=1]` | #11253, #11310, #11311, #11318, #11319, #11392, #11393, #11394, #11395, #11424, #11425, #11427, #11444, #11496, #11497, #11542, #11543, #11545, #11578, #11579, #11598, #11599, #11618, #11620, #11695, #11696 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11262 `REL-L <- (ERECTED<=2, ID<=1, LANES<=1.2, LOCATION<=5, MATERIAL<=2, T-OR-D<=12) [RHS<=1]` | #11309, #11349, #11350, #11466, #11704 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11406 `REL-L <- (ERECTED<=0, ID<=1, LOCATION<=9, T-OR-D<=12) [RHS<=1]` | #11272, #11286, #11320, #11332, #11377, #11404, #11458, #11491, #11492, #11522, #11523, #11609, #11619, #11648, #11672 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11654 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=8, SPAN<=5, TYPE<=5) [RHS<=1]` | #11275, #11276, #11399, #11412, #11413, #11437, #11485, #11486, #11488, #11567, #11656, #11657 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11641 `REL-L <- (ERECTED<=5, LOCATION<=1, TYPE<=5) [RHS<=1]` | #11278, #11306, #11325, #11449, #11530, #11570, #11590, #11595, #11596, #11631, #11642 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11282 `REL-L <- (LENGTH<=0, MATERIAL<=4, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #11281, #11384 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11312 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #11313, #11314, #11330, #11331, #11439, #11440, #11669 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11460 `REL-L <- (CLEAR-G<=12, ERECTED<=2, LANES<=1.2, LENGTH<=20) [RHS<=1]` | #11398, #11526, #11527, #11529, #11607, #11668, #11703 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #11722 `REL-L <- (ERECTED<=0, ID<=1, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=0]` | #11739, #11749, #11877, #12005, #12023, #12098, #12146, #12152, #12153, #12187, #12348, #12349, #12410 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #11813 `REL-L <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #11730, #11790, #11814, #11853, #11854, #11981, #11983, #11984, #12281, #12282, #12283, #12340, #12375, #12376, #12377, #12444, #12445, #12537 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #11805 `REL-L <- (CLEAR-G<=12, ERECTED<=5, LANES<=1.2, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #11948, #11949, #11986, #12071, #12119, #12147, #12276, #12277, #12323, #12339, #12420, #12422, #12525, #12530 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 5 |
| RHS=REL-L, soglia 0 | #11997 `REL-L <- (CLEAR-G<=12, ERECTED<=1, LENGTH<=20) [RHS<=0]` | #11967, #11978, #12095, #12123, #12204, #12325, #12362, #12425, #12456, #12519, #12522, #12523 | condizione ridondante × 12 |
| RHS=REL-L, soglia 0 | #12138 `REL-L <- (CLEAR-G<=12, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #12426 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #12557 `TYPE <- (ERECTED<=6, LOCATION<=12) [RHS<=8]` | #12574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #12559 `TYPE <- (T-OR-D<=12) [RHS<=8]` | #12562, #12575 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #12570 `TYPE <- (CLEAR-G<=12, ID<=1, LOCATION<=2) [RHS<=8]` | #12567 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #12569 `TYPE <- (ID<=2, LOCATION<=0, PURPOSE<=6) [RHS<=8]` | #12571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12699 `TYPE <- (LANES<=1.2, LENGTH<=70, LOCATION<=12, MATERIAL<=4) [RHS<=7]` | #12576, #12580, #12610, #12611, #12615, #12621, #12641, #12651, #12736, #12783, #12784, #12813, #12855, #12865, #12866, #12877, #12878, #12884, #12907, #12941, #12950, #12991, #12992, #13018 | condizione ridondante × 17; sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12728 `TYPE <- (ID<=1, LENGTH<=20, MATERIAL<=2) [RHS<=7]` | #12577, #12691, #12792, #12798, #12863, #12922, #13024 | condizione ridondante × 7 |
| RHS=TYPE, soglia 7 | #12578 `TYPE <- (LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=7]` | #12582, #12647, #12671, #12729, #12730 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #12579 `TYPE <- (ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #12709, #12746, #12791, #12794, #12861, #12879, #12960 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12581 `TYPE <- (ID<=1, LENGTH<=120, RIVER<=11, SPAN<=5) [RHS<=7]` | #12596, #12612, #12619, #12622, #12623, #12670, #12686, #12708, #12717, #12719, #12725, #12732, #12735, #12788, #12822, #12823, #12824, #12854, #12882, #12954, #12955, #12959, #12970, #12980, #12987, #12988, #13017, #13026 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 13 |
| RHS=TYPE, soglia 7 | #12837 `TYPE <- (LENGTH<=70, LOCATION<=10, MATERIAL<=2) [RHS<=7]` | #12584, #12600, #12601, #12620, #12633, #12635, #12650, #12652, #12673, #12674, #12675, #12681, #12682, #12692, #12715, #12718, #12737, #12758, #12787, #12812, #12814, #12817, #12829, #12864, #12933, #12943, #12944, #12945, #12946, #12951, #12952, #12989 | condizione ridondante × 32 |
| RHS=TYPE, soglia 7 | #12809 `TYPE <- (LENGTH<=120, LOCATION<=0, REL-L<=0) [RHS<=7]` | #12585, #12599, #12608, #12679, #12680, #12689, #12697, #12700, #12724, #12810, #12811, #12815, #12816, #12839, #12937, #12938, #12942, #12984, #12985, #12990 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 7 | #12587 `TYPE <- (ERECTED<=12, LENGTH<=30, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #12637, #12656, #12666, #12668, #12669, #12722, #12738, #12740, #12757, #12888, #12899, #12904, #12915, #12949, #12982 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 7 | #12595 `TYPE <- (ERECTED<=11, LENGTH<=70, RIVER<=11) [RHS<=7]` | #12590, #12604, #12606, #12624, #12662, #12677, #12714, #12790, #12802, #12842, #12846, #12850, #12872, #12890, #12896, #12897, #12927, #12966, #12968, #12996, #13007, #13008, #13010 | condizione ridondante × 23 |
| RHS=TYPE, soglia 7 | #12591 `TYPE <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=0) [RHS<=7]` | #12598, #13022 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12592 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=2) [RHS<=7]` | #12634 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12838 `TYPE <- (LENGTH<=30, LOCATION<=12, MATERIAL<=2) [RHS<=7]` | #12597, #12683, #12932, #12939 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #12936 `TYPE <- (LENGTH<=100, LOCATION<=12, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #12603, #12628, #12672, #12723, #12755, #12965, #12983 | condizione ridondante × 7 |
| RHS=TYPE, soglia 7 | #12698 `TYPE <- (LENGTH<=100, PURPOSE<=6, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=7]` | #12609, #12695, #12701, #12731, #12742, #12909, #12921, #12957, #13002 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 7 | #12618 `TYPE <- (CLEAR-G<=12, LENGTH<=70, REL-L<=0, RIVER<=1) [RHS<=7]` | #12614, #12617, #12629, #12630, #12640, #12685, #12756, #12828, #12953, #12964 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=TYPE, soglia 7 | #12643 `TYPE <- (ERECTED<=7, LOCATION<=1, REL-L<=0, SPAN<=5) [RHS<=7]` | #12616, #12645, #12710, #12883 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12688 `TYPE <- (CLEAR-G<=12, LENGTH<=100, LOCATION<=4, PURPOSE<=6) [RHS<=7]` | #12625, #12923, #12924, #12940 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #12753 `TYPE <- (CLEAR-G<=12, ERECTED<=8, LENGTH<=120, LOCATION<=4) [RHS<=7]` | #12632, #12639, #12655, #12744, #12760, #12765, #12803, #12844, #12848, #12857, #12873, #12875, #12906, #12969, #13009 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=TYPE, soglia 7 | #12646 `TYPE <- (LOCATION<=0, REL-L<=0, SPAN<=5, T-OR-D<=12) [RHS<=7]` | #12687, #12711, #12761, #12793, #12804, #12832, #12881, #12961, #13004 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #12649 `TYPE <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, RIVER<=11) [RHS<=7]` | #12734, #12908 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12806 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=10, SPAN<=3) [RHS<=7]` | #12663, #12862 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12807 `TYPE <- (CLEAR-G<=12, LENGTH<=30, LOCATION<=12, SPAN<=5) [RHS<=7]` | #12664, #12891, #12916 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12917 `TYPE <- (CLEAR-G<=12, LENGTH<=100, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=7]` | #12684, #12978 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12690 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=8, PURPOSE<=6) [RHS<=7]` | #12808, #13023 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12693 `TYPE <- (LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=7]` | #12747 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12918 `TYPE <- (LENGTH<=20, MATERIAL<=2, RIVER<=1) [RHS<=7]` | #12694, #12764, #12789 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12901 `TYPE <- (CLEAR-G<=12, LENGTH<=20, RIVER<=11, SPAN<=5) [RHS<=7]` | #12696, #12733, #12782, #12910 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #12702 `TYPE <- (LENGTH<=100, LOCATION<=12, MATERIAL<=4, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #12900, #12979, #13003 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12703 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=7]` | #12704, #12795, #12977 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12868 `TYPE <- (ERECTED<=11, LENGTH<=100, REL-L<=0, SPAN<=5) [RHS<=7]` | #12726, #12785, #12786, #13011, #13012 | condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #12751 `TYPE <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=100, LOCATION<=11) [RHS<=7]` | #12745, #12801, #12821, #12833, #12845, #12858, #12893, #12947, #13001 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #12774 `TYPE <- (ERECTED<=11, LENGTH<=80, LOCATION<=5) [RHS<=7]` | #12749, #12752, #12769, #12776, #12799, #12831, #12849, #12895, #12929, #12998, #13000, #13021 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12762 `TYPE <- (ERECTED<=6, LANES<=1.2, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #12914 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12767 `TYPE <- (ERECTED<=12, LENGTH<=100, LOCATION<=12, MATERIAL<=2) [RHS<=7]` | #13030 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12777 `TYPE <- (ERECTED<=12, LENGTH<=80, LOCATION<=3) [RHS<=7]` | #12768, #12770, #12902, #12997 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #12775 `TYPE <- (ERECTED<=10, LENGTH<=80, LOCATION<=7) [RHS<=7]` | #12826, #12847, #12859, #12928, #13005 | condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #12919 `TYPE <- (LENGTH<=0, MATERIAL<=2, RIVER<=11) [RHS<=7]` | #12956, #13027 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12920 `TYPE <- (CLEAR-G<=12, LENGTH<=90, LOCATION<=12, REL-L<=1, SPAN<=3) [RHS<=7]` | #12934 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12999 `TYPE <- (ERECTED<=10, LENGTH<=120, LOCATION<=12, SPAN<=5) [RHS<=7]` | #13013 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13294 `TYPE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=100, REL-L<=1, RIVER<=1) [RHS<=6]` | #13031, #13043, #13065, #13117, #13295, #13340, #13351, #13352, #13355, #13401, #13402, #13567, #13596, #13618 | condizione ridondante × 8; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #13324 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, REL-L<=1, SPAN<=5) [RHS<=6]` | #13034, #13121, #13122, #13191, #13204, #13233, #13494, #13495, #13496, #13553 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #13153 `TYPE <- (ERECTED<=11, LENGTH<=120, LOCATION<=6, SPAN<=3, T-OR-D<=12) [RHS<=6]` | #13039, #13040, #13073, #13149, #13154, #13155, #13157, #13164, #13240, #13285, #13287, #13308, #13354, #13460, #13461, #13467, #13469, #13482, #13526, #13528, #13529, #13589, #13590, #13593, #13635 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=TYPE, soglia 6 | #13215 `TYPE <- (ID<=1, LENGTH<=70, LOCATION<=4, MATERIAL<=4) [RHS<=6]` | #13042, #13093, #13094, #13132, #13234, #13248, #13276, #13296, #13338, #13339, #13360, #13361, #13404, #13440, #13504, #13506, #13507, #13535, #13568, #13582, #13603, #13634, #13641 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #13177 `TYPE <- (LENGTH<=0, LOCATION<=0) [RHS<=6]` | #13044, #13047, #13080, #13081, #13091, #13150, #13151, #13152, #13186, #13196, #13244, #13256, #13350, #13366, #13367, #13375, #13382, #13411, #13412, #13441, #13483, #13500, #13501, #13502, #13602, #13608, #13629 | condizione ridondante × 27 |
| RHS=TYPE, soglia 6 | #13349 `TYPE <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=6]` | #13048, #13062, #13115, #13148, #13172, #13195, #13213, #13373, #13381, #13515, #13546, #13607 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13049 `TYPE <- (ID<=1, LENGTH<=20, RIVER<=11, SPAN<=5) [RHS<=6]` | #13053, #13070, #13087, #13088, #13092, #13095, #13159, #13176, #13211, #13218, #13239, #13277, #13312, #13346, #13363, #13390, #13421, #13534, #13570, #13599, #13637 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=TYPE, soglia 6 | #13050 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=4, PURPOSE<=6, T-OR-D<=12) [RHS<=6]` | #13617 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13061 `TYPE <- (ERECTED<=11, LENGTH<=20, RIVER<=11) [RHS<=6]` | #13051, #13052, #13055, #13056, #13125, #13133, #13136, #13137, #13138, #13139, #13141, #13142, #13144, #13158, #13190, #13199, #13219, #13220, #13235, #13236, #13237, #13238, #13258, #13259, #13262, #13263, #13265, #13266, #13267, #13268, #13269, #13279, #13280, #13288, #13289, #13290, #13291, #13335, #13337, #13405, #13434, #13439, #13445, #13446, #13447, #13454, #13455, #13457, #13473, #13474, #13477, #13478, #13479, #13493, #13536, #13537, #13538, #13559, #13565, #13586, #13588, #13609 | condizione ridondante × 58; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 6 | #13180 `TYPE <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=2, PURPOSE<=6) [RHS<=6]` | #13054, #13485, #13511, #13627 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13057 `TYPE <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=2) [RHS<=6]` | #13347, #13520 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13058 `TYPE <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=3) [RHS<=6]` | #13114, #13392, #13486, #13517, #13519, #13628 | condizione ridondante × 6 |
| RHS=TYPE, soglia 6 | #13066 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=3, RIVER<=11, T-OR-D<=12) [RHS<=6]` | #13395 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13067 `TYPE <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=6]` | #13083, #13118, #13127, #13198, #13247, #13304, #13611 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13069 `TYPE <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=6]` | #13147 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13105 `TYPE <- (LANES<=1.2, LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=6]` | #13075, #13089, #13090, #13110, #13183, #13253, #13545 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13171 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #13096, #13097, #13098, #13106, #13107, #13134, #13192, #13214, #13254, #13255, #13271, #13299, #13341, #13431, #13459, #13503, #13527, #13533, #13547, #13551, #13623, #13625, #13626 | condizione ridondante × 23 |
| RHS=TYPE, soglia 6 | #13497 `TYPE <- (CLEAR-G<=12, LENGTH<=90, LOCATION<=3, REL-L<=1, SPAN<=3) [RHS<=6]` | #13100, #13203, #13505, #13513 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #13414 `TYPE <- (ERECTED<=12, ID<=1, LENGTH<=70, LOCATION<=6) [RHS<=6]` | #13101, #13102, #13104, #13112, #13113, #13156, #13163, #13184, #13242, #13309, #13409, #13417, #13418, #13470, #13530, #13554 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #13108 `TYPE <- (CLEAR-G<=12, LENGTH<=100, LOCATION<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=12) [RHS<=6]` | #13368, #13432 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13109 `TYPE <- (ID<=1, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #13162, #13210, #13217, #13232, #13270, #13300, #13313, #13353, #13364, #13393, #13422, #13550, #13604, #13642 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13509 `TYPE <- (ID<=1, LOCATION<=0, SPAN<=12) [RHS<=6]` | #13160, #13209, #13216, #13224, #13275, #13302, #13315, #13362, #13376, #13419, #13560, #13638 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13380 `TYPE <- (LENGTH<=60, LOCATION<=2, MATERIAL<=4) [RHS<=6]` | #13161, #13182, #13187, #13194, #13252, #13484, #13548, #13606, #13639 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13331 `TYPE <- (ERECTED<=12, LENGTH<=80, LOCATION<=3, T-OR-D<=12) [RHS<=6]` | #13167, #13325, #13326, #13327, #13425 | condizione ridondante × 5 |
| RHS=TYPE, soglia 6 | #13330 `TYPE <- (ERECTED<=10, LENGTH<=70, LOCATION<=6, T-OR-D<=12) [RHS<=6]` | #13168, #13170, #13188, #13249, #13310, #13333, #13435, #13472, #13531, #13597 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13173 `TYPE <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #13202 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13175 `TYPE <- (CLEAR-G<=12, LENGTH<=100, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #13481, #13498 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13284 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, T-OR-D<=12) [RHS<=6]` | #13499, #13549 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #13314 `TYPE <- (ID<=1, LENGTH<=120, LOCATION<=1, REL-L<=1) [RHS<=6]` | #13301, #13356, #13365, #13399, #13510, #13561, #13632, #13643 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 6 | #13332 `TYPE <- (ERECTED<=11, LENGTH<=70, LOCATION<=5, T-OR-D<=12) [RHS<=6]` | #13329, #13334, #13372, #13423, #13424, #13426, #13428, #13429, #13436, #13569 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13397 `TYPE <- (LENGTH<=70, LOCATION<=2, MATERIAL<=4, SPAN<=5) [RHS<=6]` | #13552, #13584, #13644 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13776 `TYPE <- (LENGTH<=70, LOCATION<=4, PURPOSE<=6, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=5]` | #13645, #13652, #13671, #13672, #13708, #13714, #13755, #13777, #13779, #13780, #13789, #13793 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13646 `TYPE <- (ID<=1, LANES<=1.2, LOCATION<=0, MATERIAL<=2) [RHS<=5]` | #13665, #13667, #13685, #13688, #13707, #13736, #13741, #13744, #13747, #13766, #13803, #13806, #13819, #13820, #13826 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13687 `TYPE <- (ID<=1, LENGTH<=110, LOCATION<=2, MATERIAL<=2) [RHS<=5]` | #13647, #13666, #13679, #13728, #13740, #13743, #13745, #13757, #13788, #13805, #13830 | condizione ridondante × 11 |
| RHS=TYPE, soglia 5 | #13648 `TYPE <- (ERECTED<=6, ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #13650, #13827 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 5 | #13721 `TYPE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=80, LOCATION<=4, REL-L<=1) [RHS<=5]` | #13651, #13670, #13703, #13712, #13774, #13822 | condizione ridondante × 6 |
| RHS=TYPE, soglia 5 | #13686 `TYPE <- (LANES<=1.2, LENGTH<=70, LOCATION<=1, MATERIAL<=2) [RHS<=5]` | #13658, #13661, #13682, #13693, #13695, #13696, #13734, #13749, #13764, #13796, #13797, #13798, #13799, #13800, #13807, #13812, #13813, #13814, #13824, #13825 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13660 `TYPE <- (LANES<=1.2, LENGTH<=110, LOCATION<=4, MATERIAL<=2, REL-L<=1, RIVER<=11) [RHS<=5]` | #13659, #13691, #13709, #13811, #13835 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13692 `TYPE <- (LANES<=1.2, LENGTH<=90, LOCATION<=4, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #13675, #13676, #13677, #13678, #13694, #13700, #13701, #13727, #13733, #13742, #13763, #13767, #13787, #13792, #13795, #13802, #13808, #13821, #13823, #13834 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 5 | #13690 `TYPE <- (ERECTED<=0, REL-L<=0, RIVER<=1, T-OR-D<=12) [RHS<=5]` | #13760, #13784 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #13729 `TYPE <- (CLEAR-G<=12, LENGTH<=40, LOCATION<=11, PURPOSE<=6, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=5]` | #13730, #13731 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 4 | #13847 `TYPE <- (ID<=1, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #13839, #13842, #13843, #13844, #13846, #13848 | condizione ridondante × 6 |
| RHS=TYPE, soglia 4 | #13841 `TYPE <- (LANES<=0.9, LENGTH<=0, REL-L<=0, SPAN<=5) [RHS<=4]` | #13849 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #14503 `TYPE <- (LENGTH<=0, LOCATION<=0, SPAN<=5) [RHS<=0]` | #13854, #13863, #13864, #13873, #13896, #13897, #13898, #13899, #13911, #13919, #13924, #13951, #13954, #13976, #13977, #13981, #13998, #13999, #14005, #14007, #14008, #14009, #14010, #14011, #14017, #14020, #14023, #14025, #14044, #14068, #14069, #14110, #14111, #14112, #14113, #14154, #14155, #14204, #14205, #14210, #14220, #14223, #14237, #14239, #14246, #14248, #14250, #14254, #14255, #14256, #14257, #14258, #14267, #14268, #14269, #14270, #14272, #14290, #14311, #14318, #14319, #14320, #14321, #14322, #14327, #14331, #14332, #14333, #14334, #14339, #14354, #14365, #14366, #14375, #14377, #14421, #14425, #14426, #14428, #14433, #14439, #14447, #14448, #14455, #14456, #14458, #14459, #14461, #14462, #14464, #14473, #14484, #14489, #14490, #14514, #14522, #14524, #14536, #14537, #14538, #14539, #14543, #14549, #14550, #14554, #14556, #14557, #14558, #14559, #14560, #14568, #14575, #14607, #14610, #14624, #14625, #14626, #14627, #14631, #14632, #14643, #14644, #14648, #14651, #14658, #14659, #14668, #14673, #14674, #14675, #14676, #14702, #14706 | condizione ridondante × 132; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #14013 `TYPE <- (LANES<=0.9, LENGTH<=0, MATERIAL<=4, REL-L<=0, SPAN<=5) [RHS<=0]` | #13856, #13861, #14249, #14291, #14323, #14429, #14505, #14510, #14520, #14545, #14645, #14693 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #13857 `TYPE <- (ERECTED<=12, ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #13862, #13922, #13948, #14374, #14660 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #13874 `TYPE <- (LANES<=1.2, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #13867, #13868, #13902, #13925, #13926, #13938, #13950, #13965, #14004, #14029, #14031, #14065, #14106, #14190, #14225, #14241, #14243, #14280, #14378, #14492, #14494, #14525, #14527, #14570, #14571, #14608, #14609, #14613, #14641, #14678 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #13870 `TYPE <- (ERECTED<=12, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #13912, #13913, #13915, #13958, #13979, #13994, #13995, #13996, #14006, #14050, #14081, #14089, #14138, #14207, #14231, #14232, #14251, #14341, #14416, #14417, #14418, #14474, #14476, #14478, #14479, #14481, #14507, #14509, #14531, #14581, #14582, #14587, #14602, #14604, #14708, #14710 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #14164 `TYPE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=70, LOCATION<=3, REL-L<=1) [RHS<=0]` | #13877, #13878, #13939, #13940, #14060, #14079, #14114, #14115, #14165, #14166, #14298, #14420, #14553, #14640 | condizione ridondante × 11; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #13966 `TYPE <- (LENGTH<=0, LOCATION<=11, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #13900, #13906, #13907, #13908, #13933, #13949, #13963, #14026, #14027, #14030, #14032, #14033, #14066, #14121, #14191, #14240, #14242, #14244, #14363, #14364, #14379, #14440, #14493, #14563, #14615, #14650, #14655, #14689, #14690, #14691, #14692 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #14108 `TYPE <- (LENGTH<=70, LOCATION<=0, REL-L<=0) [RHS<=0]` | #13903, #13904, #13909, #13937, #13964, #13967, #13983, #13984, #14019, #14028, #14052, #14109, #14120, #14143, #14219, #14245, #14282, #14297, #14442, #14444, #14528, #14562, #14591, #14614, #14616, #14617, #14649, #14669 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #13997 `TYPE <- (CLEAR-G<=12, LENGTH<=0, LOCATION<=11, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #13918, #14000, #14193, #14194, #14195, #14347, #14629, #14630 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #14362 `TYPE <- (CLEAR-G<=12, LENGTH<=0, LOCATION<=8, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #13962, #14012, #14118, #14119, #14238, #14326, #14639 | condizione ridondante × 7 |
| RHS=TYPE, soglia 0 | #14018 `TYPE <- (ID<=2, LANES<=1.2, LENGTH<=70, LOCATION<=4, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #13968, #13969, #13970, #14061, #14289, #14349, #14355, #14372, #14376, #14394, #14395, #14460, #14463, #14513, #14555, #14606 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 0 | #13985 `TYPE <- (LANES<=1.2, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #14062, #14224, #14281, #14309, #14443, #14526 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #14446 `TYPE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #14078 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #14523 `TYPE <- (LENGTH<=20, LOCATION<=3, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #14117, #14211, #14259, #14292, #14427, #14436, #14506, #14511, #14628, #14677 | condizione ridondante × 10 |
| RHS=TYPE, soglia 0 | #14486 `TYPE <- (ERECTED<=0, LOCATION<=2, REL-L<=0, T-OR-D<=12) [RHS<=0]` | #14229, #14452 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #14271 `TYPE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=10, LOCATION<=2, SPAN<=5) [RHS<=0]` | #14435, #14611, #14612 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #14453 `TYPE <- (ERECTED<=1, LOCATION<=1, REL-L<=0, SPAN<=12, T-OR-D<=12) [RHS<=0]` | #14434 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 4838 | `PURPOSE <- (RIVER<=12) [RHS<=8]` | 319 |
| 4845 | `PURPOSE <- (CLEAR-G<=12) [RHS<=8]` | 388 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 75.52%; il minimo è 75.52%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 14711 a 12144 regole riduce il termine quadratico di circa **1.5 volte** ((14711/12144)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 11631 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_42_5/soglia_12/rfd_potate_bridges_42_5_soglia_12.csv`
