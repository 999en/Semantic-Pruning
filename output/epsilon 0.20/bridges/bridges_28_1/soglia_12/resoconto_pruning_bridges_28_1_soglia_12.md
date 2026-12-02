# Potatura semantica delle RFD — bridges_28_1, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_bridges.csv`
- Dataset: `bridges_28_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 14711 |
| RFD dopo il pruning | 12600 |
| RFD rimosse | 2111 |
| Riduzione | 14.3% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 12600 |
| Cluster con più di una RFD | 325 |
| Cluster da una sola RFD | 12275 |
| RFD con donor set vuoto (non fuse) | 12114 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.36x |

## Lettura del risultato

La riduzione è 14.3% (2111 regole su 14711). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 325 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 4 regole; rappresentante scelta: #5014 `PURPOSE <- (ERECTED<=6, LOCATION<=12, SPAN<=3) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4859 | `PURPOSE <- (CLEAR-G<=12, ERECTED<=6, LOCATION<=12, SPAN<=5) [RHS<=7]` | 4 | 19 | 0.0526 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 5014 | `PURPOSE <- (ERECTED<=6, LOCATION<=12, SPAN<=3) [RHS<=7]` | 3 | 21 | 0.0476 | 0.0000 | **rappresentante** |

La regola #4859 ha 4 attributi LHS contro 3 di #5014, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 6 regole; rappresentante scelta: #5026 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4897 | `PURPOSE <- (LENGTH<=20, LOCATION<=12, MATERIAL<=2) [RHS<=7]` | 3 | 4 | 0.2000 | 0.0000 | sbilanciata (somma distanze 0.2000 contro 0.1667) |
| 5007 | `PURPOSE <- (LENGTH<=40, REL-L<=0, TYPE<=5) [RHS<=7]` | 3 | 6 | 0.9000 | 0.1667 | sbilanciata (somma distanze 0.9000 contro 0.1667) |
| 5026 | `PURPOSE <- (LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=7]` | 3 | 5 | 0.1667 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #5026 ha la somma di distanze minima (0.1667). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #5007 (0.9000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 12 | #2507 `LOCATION <- (CLEAR-G<=12, LENGTH<=20, PURPOSE<=6, REL-L<=1, SPAN<=5, TYPE<=7) [RHS<=12]` | #2716 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2508 `LOCATION <- (LANES<=1.2, LENGTH<=80, RIVER<=1, T-OR-D<=12) [RHS<=12]` | #2552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2731 `LOCATION <- (LENGTH<=70, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=12]` | #2510, #2511, #2517, #2562, #2586, #2681, #2738, #2771, #2772 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 12 | #2514 `LOCATION <- (LENGTH<=70, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=4) [RHS<=12]` | #2533, #2711, #2782 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2515 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=12]` | #2608, #2624, #2717, #2718, #2768, #2774 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #2572 `LOCATION <- (LANES<=1.2, LENGTH<=80, RIVER<=1, TYPE<=5) [RHS<=12]` | #2516, #2544, #2545, #2565, #2576, #2577, #2599, #2600, #2610, #2612, #2620, #2627, #2645, #2694, #2703, #2714, #2723, #2732, #2733, #2734, #2735, #2744, #2748 | condizione ridondante × 23 |
| RHS=LOCATION, soglia 12 | #2518 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=110, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=12]` | #2519, #2622, #2704, #2706, #2762, #2763, #2783 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2665 `LOCATION <- (ERECTED<=6, LANES<=1.2, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #2520, #2555, #2710 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #2652 `LOCATION <- (LANES<=1.2, LENGTH<=110, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #2523, #2580, #2598, #2631, #2640, #2641, #2653, #2673, #2674, #2693, #2705, #2712, #2713, #2739, #2749, #2758, #2759, #2775 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #2532 `LOCATION <- (ID<=1, LENGTH<=70, REL-L<=0, RIVER<=12, TYPE<=3) [RHS<=12]` | #2595, #2597, #2626, #2656, #2724, #2750 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2534 `LOCATION <- (LENGTH<=70, PURPOSE<=6, REL-L<=12, SPAN<=5, T-OR-D<=12, TYPE<=3) [RHS<=12]` | #2690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2725 `LOCATION <- (LENGTH<=20, PURPOSE<=6, RIVER<=11, SPAN<=5, T-OR-D<=12) [RHS<=12]` | #2542 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2563 `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=90, REL-L<=0, T-OR-D<=12, TYPE<=5) [RHS<=12]` | #2769, #2785 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2566 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5) [RHS<=12]` | #2567, #2650 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2573 `LOCATION <- (ERECTED<=12, LENGTH<=100, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=12]` | #2575, #2605, #2606, #2633 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 12 | #2601 `LOCATION <- (CLEAR-G<=12, LENGTH<=10, RIVER<=11, SPAN<=5) [RHS<=12]` | #2702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2602 `LOCATION <- (ID<=2, LENGTH<=70, RIVER<=1, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=12]` | #2604, #2644, #2680, #2736 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #2603 `LOCATION <- (ID<=2, LENGTH<=70, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=12]` | #2642, #2643, #2730 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2614 `LOCATION <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=7) [RHS<=12]` | #2754 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2617 `LOCATION <- (ERECTED<=1, LANES<=1.2, RIVER<=1, TYPE<=4) [RHS<=12]` | #2707, #2745 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #2632 `LOCATION <- (LENGTH<=100, PURPOSE<=6, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=12]` | #2752, #2753 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2756 `LOCATION <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=12]` | #2654, #2689, #2691, #2751 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=LOCATION, soglia 12 | #2660 `LOCATION <- (LANES<=1.2, LENGTH<=80, RIVER<=1, SPAN<=5) [RHS<=12]` | #2729, #2737 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2755 `LOCATION <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, SPAN<=3, T-OR-D<=12, TYPE<=6) [RHS<=12]` | #2700 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2720 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=80, RIVER<=11, T-OR-D<=12, TYPE<=6) [RHS<=12]` | #2761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2770 `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=100, PURPOSE<=7, REL-L<=0, T-OR-D<=12, TYPE<=5) [RHS<=12]` | #2773 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2786 `LOCATION <- (CLEAR-G<=12, LENGTH<=30, PURPOSE<=6, REL-L<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #2886, #2891 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2855 `LOCATION <- (LENGTH<=50, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=11]` | #2787, #2791, #2793, #2797, #2803, #2851, #2861, #2865, #2889, #2897 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 11 | #2792 `LOCATION <- (ID<=1, LENGTH<=90, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #2887, #2920 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #2796 `LOCATION <- (LENGTH<=50, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=4) [RHS<=11]` | #2817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2801 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=11]` | #2802, #2845, #2901 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2833 `LOCATION <- (ERECTED<=1, LANES<=1.2, REL-L<=1, RIVER<=1) [RHS<=11]` | #2805, #2858, #2893 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 11 | #2807 `LOCATION <- (CLEAR-G<=12, ID<=1, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=11]` | #2816 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2841 `LOCATION <- (LENGTH<=40, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=11]` | #2828, #2884 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=LOCATION, soglia 11 | #2829 `LOCATION <- (LANES<=1.2, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=11]` | #2883, #2892 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #2863 `LOCATION <- (ID<=1, LENGTH<=100, RIVER<=11, TYPE<=5) [RHS<=11]` | #2838, #2864 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2853 `LOCATION <- (ERECTED<=11, LENGTH<=90, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=11]` | #2854, #2879, #2905 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 11 | #2857 `LOCATION <- (LANES<=1.2, LENGTH<=40, MATERIAL<=4, PURPOSE<=6, REL-L<=1, TYPE<=6) [RHS<=11]` | #2917 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2875 `LOCATION <- (ID<=2, LENGTH<=50, RIVER<=1, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=11]` | #2878, #2921 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 11 | #2876 `LOCATION <- (ID<=2, LENGTH<=40, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=11]` | #2918, #2922 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 11 | #2877 `LOCATION <- (ID<=2, LENGTH<=50, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=11]` | #2919 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2881 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=11]` | #2898, #2909 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 10 | #2932 `LOCATION <- (CLEAR-G<=12, ID<=1, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=10]` | #2965 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #2964 `LOCATION <- (ID<=1, LANES<=1.2, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=10]` | #2940, #2946 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 10 | #2972 `LOCATION <- (ID<=2, LANES<=1.2, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=10]` | #2977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #3001 `LOCATION <- (LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=8]` | #3019, #3028, #3029, #3035, #3036, #3043, #3053, #3055, #3060, #3069, #3074, #3075, #3080, #3090 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 8 | #3004 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=8]` | #3064, #3085 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 8 | #3040 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=8]` | #3006, #3031, #3082 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 8 | #3012 `LOCATION <- (LENGTH<=50, PURPOSE<=6, REL-L<=12, SPAN<=5, T-OR-D<=12, TYPE<=3) [RHS<=8]` | #3067, #3091 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 8 | #3013 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=8]` | #3056, #3088 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #3017 `LOCATION <- (LENGTH<=50, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=8]` | #3034 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #3023 `LOCATION <- (LANES<=1.2, LENGTH<=50, RIVER<=11, TYPE<=5) [RHS<=8]` | #3024, #3038, #3066, #3071 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 8 | #3030 `LOCATION <- (LANES<=1.2, LENGTH<=70, MATERIAL<=4, REL-L<=0, TYPE<=5) [RHS<=8]` | #3070 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #3045 `LOCATION <- (CLEAR-G<=12, ID<=2, LENGTH<=50, PURPOSE<=6, SPAN<=3, T-OR-D<=12, TYPE<=6) [RHS<=8]` | #3078 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #3079 `LOCATION <- (CLEAR-G<=12, LENGTH<=50, PURPOSE<=6, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=8]` | #3046, #3057, #3058 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=LOCATION, soglia 8 | #3059 `LOCATION <- (CLEAR-G<=12, ID<=2, LENGTH<=50, PURPOSE<=6, RIVER<=11, SPAN<=3, TYPE<=6) [RHS<=8]` | #3061, #3081, #3089 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 7 | #3093 `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=100, PURPOSE<=6, RIVER<=12, TYPE<=4) [RHS<=7]` | #3134, #3138, #3229, #3248, #3249, #3251, #3253, #3280, #3353, #3411, #3413, #3421 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 6 |
| RHS=LOCATION, soglia 7 | #3434 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=40, PURPOSE<=6) [RHS<=7]` | #3094, #3139 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #3123 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #3095, #3101, #3128, #3168, #3175, #3180, #3185, #3197, #3331, #3332, #3334, #3336, #3354, #3359, #3368, #3369, #3422 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LOCATION, soglia 7 | #3269 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=10, PURPOSE<=6, TYPE<=7) [RHS<=7]` | #3096, #3113, #3122, #3132, #3215, #3231, #3272, #3352, #3363 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 7 | #3098 `LOCATION <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=80, MATERIAL<=4, REL-L<=0, RIVER<=11, TYPE<=6) [RHS<=7]` | #3241, #3283 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #3099 `LOCATION <- (LANES<=1.2, LENGTH<=40, RIVER<=1, T-OR-D<=12) [RHS<=7]` | #3165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3100 `LOCATION <- (LANES<=1.2, LENGTH<=20, RIVER<=11, T-OR-D<=12) [RHS<=7]` | #3290 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3164 `LOCATION <- (LANES<=1.2, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | #3106, #3107, #3160, #3238, #3250, #3376, #3394, #3408, #3414, #3432 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 7 | #3236 `LOCATION <- (LENGTH<=100, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=7]` | #3108, #3143, #3145, #3209, #3219, #3222, #3227, #3237, #3258, #3303, #3339, #3396, #3409 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3109 `LOCATION <- (LENGTH<=30, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=4) [RHS<=7]` | #3148, #3174 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3111 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=110, RIVER<=11, TYPE<=5) [RHS<=7]` | #3118, #3119, #3121, #3141, #3146, #3147, #3169, #3171, #3218, #3360, #3436, #3437 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 6 |
| RHS=LOCATION, soglia 7 | #3268 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=40, PURPOSE<=6, TYPE<=4) [RHS<=7]` | #3112, #3114, #3125, #3126, #3140, #3195, #3216, #3245, #3246, #3247, #3321, #3322, #3405, #3406, #3419 | condizione ridondante × 15 |
| RHS=LOCATION, soglia 7 | #3117 `LOCATION <- (LENGTH<=40, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #3135, #3150, #3177, #3181, #3182, #3183, #3189, #3196, #3199, #3223, #3224, #3242, #3273, #3277, #3288, #3308, #3309, #3310, #3312, #3315, #3319, #3320, #3349, #3350, #3356, #3357, #3371, #3372, #3387, #3392, #3401, #3402, #3412, #3420, #3430, #3435 | condizione ridondante × 36 |
| RHS=LOCATION, soglia 7 | #3151 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=40, RIVER<=11) [RHS<=7]` | #3120, #3144, #3172 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #3124 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=40, PURPOSE<=6, RIVER<=11) [RHS<=7]` | #3270, #3287, #3327, #3333, #3367, #3423, #3428, #3439 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #3127 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=100, REL-L<=0, SPAN<=5) [RHS<=7]` | #3317, #3365, #3374, #3377 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3157 `LOCATION <- (LENGTH<=110, PURPOSE<=6, REL-L<=0, RIVER<=1, TYPE<=5) [RHS<=7]` | #3129, #3155, #3159, #3186, #3187, #3204, #3206, #3208, #3226, #3291, #3299, #3300, #3301, #3344, #3370, #3382, #3390, #3431 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 7 | #3149 `LOCATION <- (LENGTH<=40, PURPOSE<=6, REL-L<=12, SPAN<=5, T-OR-D<=12, TYPE<=3) [RHS<=7]` | #3347, #3433 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #3152 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=110, RIVER<=1) [RHS<=7]` | #3252, #3262 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #3184 `LOCATION <- (LANES<=1.2, LENGTH<=40, RIVER<=11, TYPE<=5) [RHS<=7]` | #3156, #3158, #3176, #3205, #3266, #3325, #3341, #3342, #3364, #3383, #3391 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 7 | #3192 `LOCATION <- (LANES<=1.2, LENGTH<=40, RIVER<=11, T-OR-D<=12, TYPE<=6) [RHS<=7]` | #3170, #3217, #3220, #3221, #3228, #3302, #3340 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3416 `LOCATION <- (LENGTH<=110, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #3178, #3194, #3213, #3278, #3313, #3316, #3330, #3386, #3400, #3417 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3198 `LOCATION <- (LANES<=1.2, LENGTH<=40, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=7]` | #3286, #3314, #3318 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #3337 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=40, PURPOSE<=6, RIVER<=12, SPAN<=5, TYPE<=6) [RHS<=7]` | #3207, #3324, #3410 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3234 `LOCATION <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=7]` | #3399 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3257 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=7]` | #3351 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3323 `LOCATION <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6, RIVER<=12, SPAN<=5, TYPE<=5) [RHS<=7]` | #3281, #3397, #3398 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3578 `LOCATION <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=100, REL-L<=0, RIVER<=11, TYPE<=5) [RHS<=6]` | #3443, #3445, #3531, #3570, #3579, #3621, #3670, #3721 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #3722 `LOCATION <- (LANES<=1.2, LENGTH<=70, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #3451, #3460, #3499, #3509, #3577, #3604, #3614, #3616, #3706, #3711, #3712, #3737, #3739, #3755, #3789, #3805, #3806, #3807, #3842, #3844, #3867, #3868, #3890, #3891 | condizione ridondante × 24 |
| RHS=LOCATION, soglia 6 | #3658 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #3466, #3484, #3487, #3488, #3501, #3502, #3532, #3533, #3538, #3544, #3546, #3547, #3548, #3549, #3559, #3560, #3572, #3585, #3586, #3587, #3588, #3609, #3611, #3632, #3633, #3634, #3635, #3655, #3662, #3664, #3688, #3689, #3690, #3691, #3692, #3693, #3718, #3719, #3728, #3731, #3732, #3733, #3734, #3759, #3760, #3767, #3768, #3770, #3792, #3793, #3794, #3795, #3796, #3800, #3802, #3804, #3819, #3820, #3821, #3822, #3823, #3824, #3829, #3838, #3840, #3849, #3850, #3851, #3852, #3853, #3854, #3856, #3858, #3864, #3883, #3884, #3885, #3886, #3887, #3892 | condizione ridondante × 80 |
| RHS=LOCATION, soglia 6 | #3500 `LOCATION <- (LANES<=1.2, LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=6]` | #3467, #3475, #3476, #3511, #3518, #3524, #3528, #3529, #3530, #3543, #3569, #3575, #3576, #3582, #3674, #3676, #3704, #3707, #3709, #3710, #3713, #3716, #3740, #3742, #3743, #3744, #3788, #3808, #3810, #3831, #3841, #3843, #3848, #3870, #3871, #3894, #3895 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 6 | #3503 `LOCATION <- (LENGTH<=40, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=6]` | #3495, #3620, #3636, #3726, #3747, #3855 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #3723 `LOCATION <- (LANES<=1.2, LENGTH<=50, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=6]` | #3505, #3527, #3615, #3675, #3708, #3741, #3830, #3869 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 6 | #3727 `LOCATION <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6, RIVER<=12, SPAN<=5, TYPE<=4) [RHS<=6]` | #3561, #3756, #3839 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3562 `LOCATION <- (CLEAR-G<=12, LENGTH<=50, PURPOSE<=6, REL-L<=1, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=6]` | #3589, #3663, #3730, #3757 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #3631 `LOCATION <- (ID<=2, LENGTH<=40, PURPOSE<=6, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=6]` | #3650, #3729, #3857 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #4031 `LOCATION <- (LANES<=1.2, LENGTH<=40, PURPOSE<=6, SPAN<=5, TYPE<=3) [RHS<=5]` | #3898, #3899, #3903, #3918, #3950, #3972, #3991, #3993, #4003, #4016, #4018, #4032, #4047, #4054, #4055, #4065, #4066 | condizione ridondante × 17 |
| RHS=LOCATION, soglia 5 | #3912 `LOCATION <- (LENGTH<=10, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=5]` | #3941, #3944, #3953, #3964, #4013, #4023, #4057, #4058 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #4072 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=10, PURPOSE<=6, TYPE<=5) [RHS<=5]` | #3916, #3978, #4024, #4073 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #4127 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=70, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=4]` | #4075, #4100, #4101, #4128, #4158, #4196, #4231, #4256, #4259, #4260, #4276, #4280, #4281, #4301, #4302, #4312, #4313 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 4 | #4117 `LOCATION <- (ERECTED<=11, LENGTH<=100, PURPOSE<=6, REL-L<=1, RIVER<=11, T-OR-D<=12, TYPE<=5) [RHS<=4]` | #4118, #4164, #4218, #4220, #4221, #4309 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LOCATION, soglia 3 | #4466 `LOCATION <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=0, RIVER<=11) [RHS<=3]` | #4387, #4416 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 8 | #4839 `PURPOSE <- (T-OR-D<=12) [RHS<=8]` | #4840, #4843, #4844, #4845, #4847, #4848 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 7 | #4864 `PURPOSE <- (ERECTED<=6, LENGTH<=40, SPAN<=5) [RHS<=7]` | #4850, #4907 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4851 `PURPOSE <- (ERECTED<=3, REL-L<=0, RIVER<=11, SPAN<=12) [RHS<=7]` | #4895, #4922, #4929, #4953, #4988 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #5026 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #4852, #4862, #4897, #4956, #5007 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #4853 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #4888 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4854 `PURPOSE <- (LENGTH<=40, SPAN<=5, TYPE<=4) [RHS<=7]` | #4855 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4856 `PURPOSE <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=120, TYPE<=5) [RHS<=7]` | #4912 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4962 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, RIVER<=11, SPAN<=12) [RHS<=7]` | #4858, #4914 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #5014 `PURPOSE <- (ERECTED<=6, LOCATION<=12, SPAN<=3) [RHS<=7]` | #4859, #4945, #4964 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #4861 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, LOCATION<=12, SPAN<=12) [RHS<=7]` | #4903, #4967, #4985 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #4863 `PURPOSE <- (ERECTED<=3, LENGTH<=120, SPAN<=5) [RHS<=7]` | #4989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4865 `PURPOSE <- (ERECTED<=6, LENGTH<=120, SPAN<=3) [RHS<=7]` | #4891, #4986 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4866 `PURPOSE <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=7]` | #4898, #4950 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4867 `PURPOSE <- (LENGTH<=90, LOCATION<=1, TYPE<=4) [RHS<=7]` | #4868, #4870, #4871, #4883, #4884, #4896 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4872 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #4873, #4878, #4911, #5006 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4874 `PURPOSE <- (ERECTED<=4, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #4879, #4890 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4875 `PURPOSE <- (ERECTED<=2, LOCATION<=12, MATERIAL<=2) [RHS<=7]` | #4975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4974 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=4) [RHS<=7]` | #4877, #4935, #4936, #4937, #4971 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 7 | #4880 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=12, REL-L<=0, SPAN<=12) [RHS<=7]` | #5027 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4881 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #4978 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4889 `PURPOSE <- (ERECTED<=3, ID<=1, LENGTH<=120) [RHS<=7]` | #4946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4892 `PURPOSE <- (LENGTH<=40, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=7]` | #4951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5024 `PURPOSE <- (ERECTED<=6, RIVER<=11, SPAN<=3) [RHS<=7]` | #4893, #4961, #5010 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #4899 `PURPOSE <- (LENGTH<=90, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #4949 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #5025 `PURPOSE <- (LENGTH<=20, MATERIAL<=2, REL-L<=12) [RHS<=7]` | #4900, #4934, #4947, #4992 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #5013 `PURPOSE <- (ERECTED<=4, LOCATION<=12, SPAN<=5) [RHS<=7]` | #4902 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #5029 `PURPOSE <- (ERECTED<=1, LENGTH<=120) [RHS<=7]` | #4905, #5030 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5032 `PURPOSE <- (ERECTED<=6, LENGTH<=0) [RHS<=7]` | #4916, #5022 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4991 `PURPOSE <- (ERECTED<=2, REL-L<=0, RIVER<=11) [RHS<=7]` | #4918 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4920 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #4942 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5023 `PURPOSE <- (ERECTED<=4, RIVER<=11, SPAN<=5) [RHS<=7]` | #4921, #4952, #5003 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #4923 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #5009 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4924 `PURPOSE <- (ERECTED<=4, LOCATION<=12, MATERIAL<=2, T-OR-D<=12) [RHS<=7]` | #5021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4925 `PURPOSE <- (CLEAR-G<=12, ERECTED<=2, RIVER<=11) [RHS<=7]` | #4957, #4999 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4926 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, ID<=1, LOCATION<=9) [RHS<=7]` | #4993 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4939 `PURPOSE <- (ERECTED<=4, ID<=1, LOCATION<=9, TYPE<=5) [RHS<=7]` | #4941, #5000 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #4940 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=12, TYPE<=7) [RHS<=7]` | #5001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4944 `PURPOSE <- (ERECTED<=12, LENGTH<=120, LOCATION<=9, TYPE<=5) [RHS<=7]` | #4943, #4997 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4955 `PURPOSE <- (ERECTED<=12, LENGTH<=120, RIVER<=11, TYPE<=5) [RHS<=7]` | #4980 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4998 `PURPOSE <- (ERECTED<=4, MATERIAL<=2, RIVER<=11, T-OR-D<=12) [RHS<=7]` | #4963 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4984 `PURPOSE <- (ERECTED<=1, LOCATION<=1) [RHS<=7]` | #4969 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #5008 `PURPOSE <- (LENGTH<=40, REL-L<=1, TYPE<=4) [RHS<=7]` | #4972 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4979 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #4973 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4983 `PURPOSE <- (ID<=1, LENGTH<=40, MATERIAL<=2) [RHS<=7]` | #4987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5031 `PURPOSE <- (ERECTED<=3, LENGTH<=10) [RHS<=7]` | #4990 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4994 `PURPOSE <- (ERECTED<=4, ID<=1, LOCATION<=12, SPAN<=5) [RHS<=7]` | #4995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5020 `PURPOSE <- (ERECTED<=1, MATERIAL<=2) [RHS<=7]` | #5028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #5045 `PURPOSE <- (ERECTED<=4, LOCATION<=4, MATERIAL<=2, REL-L<=0, T-OR-D<=12, TYPE<=6) [RHS<=6]` | #5035 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #5052 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, T-OR-D<=12, TYPE<=6) [RHS<=6]` | #5039 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #5051 `PURPOSE <- (ERECTED<=2, LOCATION<=2, REL-L<=0, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #5055, #5066 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 4 | #5085 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, TYPE<=5) [RHS<=4]` | #5075, #5079, #5082 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 4 | #5086 `PURPOSE <- (ERECTED<=1, LOCATION<=4, REL-L<=0, TYPE<=5) [RHS<=4]` | #5081, #5098, #5103 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 4 | #5087 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=3, REL-L<=0, TYPE<=5) [RHS<=4]` | #5096 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #5203 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=0) [RHS<=0]` | #5109, #5113, #5138, #5159, #5207, #5243, #5244, #5245, #5260, #5279, #5285, #5286, #5287, #5315, #5334, #5339, #5348, #5361, #5362, #5363, #5365, #5369, #5376, #5377, #5378, #5391, #5417, #5418, #5456, #5457, #5458, #5469, #5471, #5492, #5509, #5511, #5533, #5537, #5538, #5539, #5551, #5553, #5572, #5573, #5576, #5624, #5643, #5677, #5680, #5745, #5759, #5764, #5765, #5786, #5803, #5821 | condizione ridondante × 56 |
| RHS=PURPOSE, soglia 0 | #5134 `PURPOSE <- (ERECTED<=6, LENGTH<=0, RIVER<=11) [RHS<=0]` | #5111, #5112, #5132, #5193, #5215, #5217, #5218, #5224, #5227, #5252, #5254, #5271, #5281, #5290, #5333, #5357, #5367, #5380, #5382, #5406, #5412, #5415, #5420, #5421, #5424, #5436, #5443, #5445, #5449, #5466, #5483, #5489, #5529, #5564, #5578, #5625, #5639, #5651, #5709, #5756, #5757, #5783, #5815, #5824, #5826 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5270 `PURPOSE <- (ERECTED<=9, LENGTH<=90, LOCATION<=5, TYPE<=5) [RHS<=0]` | #5114, #5117, #5176, #5185, #5206, #5368, #5484, #5540, #5541, #5549, #5568, #5580, #5664, #5705, #5707, #5724, #5727, #5729, #5730, #5769, #5782, #5827 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5536 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, TYPE<=4) [RHS<=0]` | #5118, #5120, #5122, #5123, #5192, #5201, #5295, #5296, #5345, #5346, #5370, #5464, #5512, #5513, #5581, #5600, #5601, #5734, #5735, #5797, #5798, #5842 | condizione ridondante × 22 |
| RHS=PURPOSE, soglia 0 | #5140 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=5, REL-L<=0, SPAN<=3) [RHS<=0]` | #5119, #5141, #5258, #5259, #5292, #5293, #5299, #5300, #5340, #5554, #5570, #5704, #5721 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5535 `PURPOSE <- (ERECTED<=1, LOCATION<=4, REL-L<=0, TYPE<=4) [RHS<=0]` | #5121, #5186, #5347, #5465, #5619, #5736, #5760, #5796, #5841 | condizione ridondante × 9 |
| RHS=PURPOSE, soglia 0 | #5684 `PURPOSE <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, REL-L<=1) [RHS<=0]` | #5124, #5125, #5142, #5470, #5518, #5531, #5532, #5569, #5597, #5753, #5766, #5767, #5785, #5791, #5793 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5130 `PURPOSE <- (LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=0]` | #5126, #5263, #5330, #5353, #5397, #5401, #5595, #5598, #5687, #5794, #5840 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5269 `PURPOSE <- (ERECTED<=12, LENGTH<=120, LOCATION<=1, TYPE<=5) [RHS<=0]` | #5129, #5150, #5151, #5318, #5322, #5324, #5325, #5419, #5501, #5515, #5516, #5517, #5555, #5623, #5655, #5660, #5661, #5805, #5807, #5809, #5810 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5829 `PURPOSE <- (ERECTED<=0, LENGTH<=120) [RHS<=0]` | #5136, #5375 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #5137 `PURPOSE <- (LANES<=1.2, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #5327, #5329, #5358, #5685, #5743, #5744 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 0 | #5145 `PURPOSE <- (ERECTED<=0, LOCATION<=12, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #5640, #5702 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #5326 `PURPOSE <- (LANES<=1.2, LENGTH<=20, LOCATION<=4, MATERIAL<=2) [RHS<=0]` | #5167, #5261, #5262, #5276, #5280, #5283, #5297, #5302, #5303, #5304, #5305, #5314, #5328, #5338, #5349, #5350, #5351, #5352, #5354, #5355, #5356, #5388, #5396, #5398, #5485, #5486, #5508, #5631, #5703, #5711, #5713, #5717, #5720, #5723, #5731, #5732, #5733, #5740, #5746, #5747, #5748, #5789, #5790, #5834, #5835, #5836, #5837 | condizione ridondante × 42; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 0 | #5272 `PURPOSE <- (ERECTED<=9, LENGTH<=120, LOCATION<=4, TYPE<=5) [RHS<=0]` | #5178, #5197, #5198, #5205, #5216, #5219, #5220, #5221, #5226, #5249, #5253, #5282, #5309, #5310, #5311, #5312, #5366, #5374, #5381, #5383, #5408, #5414, #5416, #5423, #5425, #5427, #5428, #5429, #5430, #5442, #5444, #5448, #5450, #5482, #5487, #5488, #5490, #5563, #5574, #5599, #5633, #5650, #5663, #5681, #5682, #5706, #5725, #5726, #5728, #5768, #5788, #5825, #5828 | condizione ridondante × 47; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 0 | #5184 `PURPOSE <- (ID<=1, LOCATION<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #5291 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #5400 `PURPOSE <- (LANES<=1.2, LENGTH<=80, LOCATION<=0) [RHS<=0]` | #5256, #5264, #5313, #5332, #5379, #5520, #5552, #5562, #5596, #5686, #5688, #5787, #5838 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5331 `PURPOSE <- (LANES<=1.2, LENGTH<=40, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #5265, #5839 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5695 `PURPOSE <- (LANES<=1.2, LENGTH<=20, REL-L<=0, TYPE<=5) [RHS<=0]` | #5277, #5278, #5359, #5360 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #5288 `PURPOSE <- (LANES<=0.9, LENGTH<=0, LOCATION<=12, REL-L<=1, SPAN<=5) [RHS<=0]` | #5289 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5560 `PURPOSE <- (LANES<=1.2, LENGTH<=10, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=0]` | #5335, #5336, #5337, #5431, #5432, #5477, #5478, #5582, #5609, #5617, #5626, #5670, #5672, #5674, #5675, #5676, #5754, #5831, #5832 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=PURPOSE, soglia 0 | #5814 `PURPOSE <- (ID<=1, LENGTH<=90, LOCATION<=0) [RHS<=0]` | #5364, #5459, #5577, #5801, #5823 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 0 | #5550 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #5510, #5530, #5594, #5662, #5678, #5708, #5752, #5802, #5813 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5557 `PURPOSE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=0, RIVER<=11) [RHS<=0]` | #5792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5561 `PURPOSE <- (LANES<=0.9, LENGTH<=0, RIVER<=11, SPAN<=5, TYPE<=7) [RHS<=0]` | #5671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5780 `PURPOSE <- (ID<=1, LENGTH<=20, REL-L<=0, TYPE<=5) [RHS<=0]` | #5618, #5673, #5679, #5750, #5812 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 0 | #5712 `PURPOSE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=90, LOCATION<=1, TYPE<=5) [RHS<=0]` | #5718, #5719 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LENGTH, soglia 0 | #6006 `LENGTH <- (ERECTED<=12, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=12) [RHS<=0]` | #6039, #6073 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #6173 `LANES <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=20, RIVER<=11) [RHS<=1]` | #6219, #6270, #6299, #6324, #6333, #6480, #6482, #6489, #6491 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 1 | #6441 `LANES <- (CLEAR-G<=12, ERECTED<=5, LOCATION<=1, REL-L<=0, SPAN<=12, T-OR-D<=12) [RHS<=1]` | #6189, #6190, #6416, #6453, #6484 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6194 `LANES <- (CLEAR-G<=12, ID<=1, LOCATION<=0, REL-L<=12, T-OR-D<=12) [RHS<=1]` | #6352, #6504 | condizione ridondante × 2 |
| RHS=LANES, soglia 1 | #6218 `LANES <- (CLEAR-G<=12, ERECTED<=9, LENGTH<=70, LOCATION<=6) [RHS<=1]` | #6355, #6406, #6426, #6427, #6428 | condizione ridondante × 5 |
| RHS=LANES, soglia 1 | #6220 `LANES <- (CLEAR-G<=12, ERECTED<=4, LENGTH<=70, LOCATION<=10) [RHS<=1]` | #6298, #6494 | condizione ridondante × 2 |
| RHS=LANES, soglia 1 | #6221 `LANES <- (CLEAR-G<=12, ERECTED<=5, LENGTH<=30, LOCATION<=12) [RHS<=1]` | #6493 | condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #6525 `LANES <- (ID<=1, LENGTH<=0, LOCATION<=7) [RHS<=1]` | #6261, #6273, #6288, #6323 | condizione ridondante × 4 |
| RHS=LANES, soglia 1 | #6321 `LANES <- (ERECTED<=11, LENGTH<=10, REL-L<=0) [RHS<=1]` | #6264, #6265, #6362 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6308 `LANES <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=10, REL-L<=0) [RHS<=1]` | #6505 | condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #6435 `LANES <- (CLEAR-G<=12, ERECTED<=12, ID<=3, LENGTH<=70, LOCATION<=11, MATERIAL<=4) [RHS<=1]` | #6492 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6442 `LANES <- (CLEAR-G<=12, ID<=1, LOCATION<=1, REL-L<=0, SPAN<=5, T-OR-D<=12) [RHS<=1]` | #6495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #7317 `LANES <- (CLEAR-G<=12, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #6535, #6582, #6613, #6614, #6835, #7114, #7232, #7262, #7408, #7418, #7577 | condizione ridondante × 11 |
| RHS=LANES, soglia 0 | #7180 `LANES <- (CLEAR-G<=12, ERECTED<=9, LENGTH<=90, LOCATION<=6, TYPE<=5) [RHS<=0]` | #6560, #6570, #6597, #6598, #6609, #6669, #6712, #6970, #6971, #6972, #6973, #6975, #7064, #7166, #7167, #7168, #7169, #7181, #7182, #7183, #7235, #7236, #7237, #7238, #7239, #7243, #7244, #7245, #7288, #7299, #7314, #7315, #7344, #7373, #7410, #7412, #7438, #7439, #7440, #7441, #7487, #7599, #7602, #7703, #7705, #7706 | condizione ridondante × 39; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=LANES, soglia 0 | #6635 `LANES <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #6724, #6963, #7026 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #7328 `LANES <- (CLEAR-G<=12, ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, T-OR-D<=12) [RHS<=0]` | #6637, #6638 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #6639 `LANES <- (CLEAR-G<=12, ERECTED<=0, ID<=1, LOCATION<=12, T-OR-D<=12, TYPE<=6) [RHS<=0]` | #6903 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #6640 `LANES <- (CLEAR-G<=12, ERECTED<=0, ID<=1, LOCATION<=9, T-OR-D<=12, TYPE<=7) [RHS<=0]` | #7462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #6648 `LANES <- (ERECTED<=11, LENGTH<=10, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #6662, #7475 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #6714 `LANES <- (CLEAR-G<=12, ERECTED<=1, ID<=1, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #6734, #6992, #7161, #7162, #7246, #7338, #7406, #7443 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #6737 `LANES <- (ID<=1, LENGTH<=0, TYPE<=5) [RHS<=0]` | #6772, #7208, #7247, #7343, #7492 | condizione ridondante × 5 |
| RHS=LANES, soglia 0 | #6755 `LANES <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=30, LOCATION<=12) [RHS<=0]` | #6756, #6978, #7117 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #7461 `LANES <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=20, PURPOSE<=7, RIVER<=11) [RHS<=0]` | #6770, #6771, #7414, #7554, #7704 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #7034 `LANES <- (ERECTED<=12, LOCATION<=0, PURPOSE<=5) [RHS<=0]` | #6829, #7465 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #7120 `LANES <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=10, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #7224 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #7513 `LANES <- (CLEAR-G<=12, ERECTED<=3, LOCATION<=1, REL-L<=0, SPAN<=12, T-OR-D<=12) [RHS<=0]` | #7381, #7529, #7590 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7733 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #7732, #7777, #7824, #7831, #7849, #7895, #7904, #7906, #7971, #8046, #8207, #8221, #8310, #8334, #8345, #8383, #8387 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #8096 `CLEAR-G <- (ERECTED<=12, LENGTH<=40, TYPE<=4) [RHS<=0]` | #7734, #7737, #7816, #7843, #7844, #7869, #7870, #7873, #7997, #8000, #8001, #8098, #8121, #8123, #8146, #8185, #8186 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7773 `CLEAR-G <- (ERECTED<=12, LOCATION<=0, MATERIAL<=4) [RHS<=0]` | #7747, #7760, #7774, #7811, #7814, #7897, #7926, #8024, #8031, #8064, #8127, #8134, #8141, #8147, #8188, #8240, #8261, #8276, #8282, #8283, #8302, #8375, #8408 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #7905 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #7786, #7823, #7830, #7894, #8045, #8047, #8220, #8223, #8311, #8335, #8344, #8346, #8384, #8388 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8208 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, RIVER<=1, T-OR-D<=12) [RHS<=0]` | #7938 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8035 `CLEAR-G <- (LOCATION<=0, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #7958, #7959 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #8129 `CLEAR-G <- (LENGTH<=70, LOCATION<=12, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #8148, #8296 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #8228 `CLEAR-G <- (LANES<=1.2, LOCATION<=1, PURPOSE<=6, REL-L<=12, TYPE<=3) [RHS<=0]` | #8358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8593 `T-OR-D <- (CLEAR-G<=12, ID<=1, LENGTH<=40, REL-L<=1, RIVER<=12) [RHS<=0]` | #8723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #9107 `MATERIAL <- (T-OR-D<=12) [RHS<=5]` | #9108, #9111 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9297 `MATERIAL <- (ID<=1, LENGTH<=120, LOCATION<=7, REL-L<=0) [RHS<=3]` | #9124, #9129, #9139, #9140, #9154, #9164, #9165, #9167, #9168, #9169, #9206, #9207, #9229, #9260, #9284, #9298, #9306, #9322, #9351, #9356, #9357, #9373, #9375, #9376, #9377, #9414, #9415, #9417, #9418, #9430, #9431, #9433, #9443, #9444, #9446, #9462, #9478, #9484, #9485, #9500, #9528, #9531, #9532 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 3 | #9259 `MATERIAL <- (ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0) [RHS<=3]` | #9132, #9210, #9245, #9364, #9366, #9507 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #9134 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=8) [RHS<=3]` | #9194, #9195, #9218, #9273, #9274, #9424, #9482, #9483 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 3 | #9217 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #9141, #9159, #9275, #9347, #9423, #9425, #9511 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 3 | #9147 `MATERIAL <- (ERECTED<=12, LENGTH<=70, PURPOSE<=6, RIVER<=11) [RHS<=3]` | #9157, #9209, #9230, #9249, #9251, #9344, #9477, #9479, #9480 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9148 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=110, REL-L<=0, TYPE<=7) [RHS<=3]` | #9173, #9227, #9289, #9293 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9149 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=3]` | #9268 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9282 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=3]` | #9150, #9220, #9330, #9406 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9420 `MATERIAL <- (ID<=1, LENGTH<=40, REL-L<=0, RIVER<=11) [RHS<=3]` | #9166, #9221, #9223, #9290, #9307, #9408, #9413, #9471 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 3 | #9407 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=3]` | #9171, #9219 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9469 `MATERIAL <- (ERECTED<=10, LENGTH<=40, REL-L<=0) [RHS<=3]` | #9175, #9190, #9247, #9335, #9523, #9525 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #9310 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=6, SPAN<=3) [RHS<=3]` | #9177, #9208, #9231, #9237, #9371, #9411, #9412, #9416, #9445, #9461, #9473, #9495, #9496, #9518 | condizione ridondante × 14 |
| RHS=MATERIAL, soglia 3 | #9353 `MATERIAL <- (ERECTED<=10, LENGTH<=110, REL-L<=0, SPAN<=5) [RHS<=3]` | #9179, #9246, #9287, #9288, #9333, #9354, #9497 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9199 `MATERIAL <- (ERECTED<=12, LENGTH<=120, REL-L<=0, RIVER<=11, TYPE<=7) [RHS<=3]` | #9441, #9541 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9334 `MATERIAL <- (ERECTED<=6, ID<=1, LENGTH<=110, REL-L<=0) [RHS<=3]` | #9200, #9419, #9524 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9201 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #9254, #9442, #9492 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9296 `MATERIAL <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120) [RHS<=3]` | #9226, #9239, #9240, #9253, #9269, #9276, #9367, #9368, #9369, #9370, #9389, #9421, #9437, #9438, #9506 | condizione ridondante × 15 |
| RHS=MATERIAL, soglia 3 | #9522 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, TYPE<=7) [RHS<=3]` | #9228 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9538 `MATERIAL <- (ERECTED<=7, LENGTH<=20) [RHS<=3]` | #9256, #9280, #9281, #9328, #9468, #9540 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9271 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=40, REL-L<=0) [RHS<=3]` | #9292 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9398 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=110, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #9291, #9526 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9331 `MATERIAL <- (CLEAR-G<=12, LOCATION<=0, REL-L<=0, SPAN<=5, TYPE<=7) [RHS<=3]` | #9534 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9346 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #9384 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9508 `MATERIAL <- (CLEAR-G<=12, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=3, TYPE<=7) [RHS<=3]` | #9365, #9509 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9372 `MATERIAL <- (LENGTH<=110, PURPOSE<=6, REL-L<=0, RIVER<=11, T-OR-D<=12, TYPE<=6) [RHS<=3]` | #9383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9476 `MATERIAL <- (CLEAR-G<=12, ERECTED<=12, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=3]` | #9513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10126 `MATERIAL <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, TYPE<=5) [RHS<=0]` | #9546, #9611, #9637, #9750, #9751, #9752, #9775, #9787, #9788, #9790, #9801, #9819, #9850, #9858, #9859, #9860, #9878, #9902, #10017, #10046, #10047, #10048, #10059, #10060, #10061, #10063, #10065, #10117, #10129, #10130, #10154, #10300 | condizione ridondante × 32 |
| RHS=MATERIAL, soglia 0 | #9551 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #9988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9644 `MATERIAL <- (ERECTED<=10, LENGTH<=110, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #9552, #9580, #9645, #9979, #10295, #10298 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #9553 `MATERIAL <- (ID<=1, LENGTH<=110, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #9565, #9566, #9588, #9671, #9716, #9737, #9810, #9845, #9880, #9915, #10035, #10084, #10097, #10151, #10218, #10220 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9560 `MATERIAL <- (LENGTH<=20, LOCATION<=2, TYPE<=4) [RHS<=0]` | #9591, #9624, #9626, #9686, #9687, #9766, #9767, #10230, #10286, #10287, #10288, #10289 | condizione ridondante × 12 |
| RHS=MATERIAL, soglia 0 | #10171 `MATERIAL <- (ERECTED<=11, LENGTH<=70, PURPOSE<=7, REL-L<=0, RIVER<=11) [RHS<=0]` | #9562, #9733, #10173, #10175, #10276, #10277, #10278 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9563 `MATERIAL <- (CLEAR-G<=12, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #9700, #10027, #10269, #10270 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9570 `MATERIAL <- (LENGTH<=40, PURPOSE<=6, RIVER<=11, SPAN<=3, TYPE<=4) [RHS<=0]` | #9589, #9672, #9717, #9731, #9732, #9768, #9799, #9800, #9862, #9895, #9943, #9961, #10052, #10089, #10124, #10178, #10219, #10221 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=MATERIAL, soglia 0 | #9725 `MATERIAL <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #9575, #9576, #9648, #9656, #9711, #9756, #9764, #9765, #9776, #9777, #9778, #9779, #9782, #9836, #9837, #9838, #9879, #9926, #9927, #9928, #9964, #9965, #9966, #9968, #9974, #9975, #9977, #10045, #10199, #10200 | condizione ridondante × 30 |
| RHS=MATERIAL, soglia 0 | #9661 `MATERIAL <- (ERECTED<=12, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #9578, #9632, #9681, #9883, #9884, #9886, #10273 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #9581 `MATERIAL <- (ERECTED<=2, ID<=1, LOCATION<=7, REL-L<=0, SPAN<=3) [RHS<=0]` | #9582, #10186 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9724 `MATERIAL <- (LENGTH<=40, LOCATION<=12, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #9609, #9636, #9683, #9744, #9831, #9863, #9914, #9969, #10053, #10096, #10150, #10179, #10237 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10313 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #9612, #9642, #9647, #9658, #9663, #9834, #9843, #9874, #9875, #9956, #9986, #9990, #10128, #10216, #10272 | condizione ridondante × 15 |
| RHS=MATERIAL, soglia 0 | #9613 `MATERIAL <- (ID<=1, LENGTH<=70, PURPOSE<=7, REL-L<=0, RIVER<=11, T-OR-D<=12) [RHS<=0]` | #10115, #10116, #10157 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #9856 `MATERIAL <- (LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=11, T-OR-D<=12) [RHS<=0]` | #9614, #9820, #9823, #10131 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #9625 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, LOCATION<=12, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #9627, #10087, #10133, #10134 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9639 `MATERIAL <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=5) [RHS<=0]` | #9641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9824 `MATERIAL <- (ID<=1, LENGTH<=40, PURPOSE<=7, REL-L<=0, RIVER<=11) [RHS<=0]` | #9650, #9690, #9822, #9833, #9984, #10002 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #9651 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #10247, #10248 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9662 `MATERIAL <- (ERECTED<=6, LENGTH<=110, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #9680, #9695, #9696, #10176, #10297 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10296 `MATERIAL <- (ERECTED<=10, LENGTH<=110, REL-L<=0, TYPE<=3) [RHS<=0]` | #9673, #9684, #9978 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #9741 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #10049 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9745 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=70, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #9891, #9892, #9896, #10159 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #9753 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #10009 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10299 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, TYPE<=5) [RHS<=0]` | #9754, #10008 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9757 `MATERIAL <- (LENGTH<=110, PURPOSE<=6, REL-L<=0, RIVER<=11, TYPE<=5) [RHS<=0]` | #9925, #10050, #10086 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #9830 `MATERIAL <- (ERECTED<=0, REL-L<=0, RIVER<=12) [RHS<=0]` | #10206 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10290 `MATERIAL <- (LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=0]` | #10068, #10069, #10070, #10074, #10125, #10132, #10144, #10167, #10190, #10192, #10193, #10194, #10197, #10210, #10211, #10213, #10215, #10253, #10254, #10255, #10264, #10265, #10282, #10283, #10285 | condizione ridondante × 25 |
| RHS=MATERIAL, soglia 0 | #10198 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #10246 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10354 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=11) [RHS<=6]` | #10314, #10350, #10358, #10359, #10400, #10407, #10454, #10457, #10482 | condizione ridondante × 9 |
| RHS=SPAN, soglia 6 | #10338 `SPAN <- (LENGTH<=120, LOCATION<=2, REL-L<=1) [RHS<=6]` | #10315, #10318, #10319, #10339, #10340, #10387, #10481, #10497, #10512 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #10316 `SPAN <- (CLEAR-G<=12, LANES<=0.9, LOCATION<=0, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #10329, #10366, #10380, #10386, #10426, #10487, #10505 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #10519 `SPAN <- (LENGTH<=20, PURPOSE<=6) [RHS<=6]` | #10330, #10357 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10392 `SPAN <- (ERECTED<=1, LOCATION<=5, PURPOSE<=3, REL-L<=0, T-OR-D<=12) [RHS<=6]` | #10332, #10382, #10383, #10483 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #10334 `SPAN <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #10353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10368 `SPAN <- (ERECTED<=3, LOCATION<=7, PURPOSE<=3, REL-L<=0, RIVER<=11) [RHS<=6]` | #10335, #10408, #10417, #10445, #10506 | condizione ridondante × 5 |
| RHS=SPAN, soglia 6 | #10522 `SPAN <- (ERECTED<=1, LENGTH<=120) [RHS<=6]` | #10336, #10515, #10516 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #10337 `SPAN <- (ERECTED<=12, LENGTH<=80, RIVER<=12) [RHS<=6]` | #10356 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10341 `SPAN <- (ERECTED<=0, LOCATION<=12, RIVER<=12) [RHS<=6]` | #10449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10355 `SPAN <- (ERECTED<=12, ID<=1, LENGTH<=90) [RHS<=6]` | #10456, #10468, #10510 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #10517 `SPAN <- (LENGTH<=40, LOCATION<=12, PURPOSE<=6) [RHS<=6]` | #10375 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10381 `SPAN <- (CLEAR-G<=12, LOCATION<=0, PURPOSE<=5, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #10425 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10390 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=12) [RHS<=6]` | #10504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10391 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=12, T-OR-D<=12) [RHS<=6]` | #10467, #10496 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #10451 `SPAN <- (LANES<=0.9, LOCATION<=0, MATERIAL<=2, T-OR-D<=12) [RHS<=6]` | #10412, #10489 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10424 `SPAN <- (ERECTED<=4, ID<=1, LANES<=1.2, PURPOSE<=6, RIVER<=11, T-OR-D<=12, TYPE<=5) [RHS<=6]` | #10486 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10442 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=6]` | #10521 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10443 `SPAN <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=12) [RHS<=6]` | #10448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10523 `SPAN <- (ERECTED<=3, LENGTH<=90) [RHS<=6]` | #10524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10536 `SPAN <- (ERECTED<=12, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=12) [RHS<=0]` | #10601, #10639, #10768 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #10676 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=12, T-OR-D<=12) [RHS<=0]` | #10819, #10902 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #10714 `SPAN <- (CLEAR-G<=12, ERECTED<=2, ID<=1, LANES<=1.2, LOCATION<=12, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=0]` | #10824, #10885, #10940 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #10950 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11109, #11179, #11181 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #10963 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #11201 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10964 `REL-L <- (CLEAR-G<=12, LENGTH<=30, LOCATION<=12) [RHS<=2]` | #10965, #10966, #11077, #11103, #11113 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11073 `REL-L <- (LENGTH<=20, MATERIAL<=2, SPAN<=5, T-OR-D<=12) [RHS<=2]` | #10972, #11028, #11165 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11041 `REL-L <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #11042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11127 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=110, LOCATION<=12) [RHS<=2]` | #11065, #11093, #11150 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11130 `REL-L <- (CLEAR-G<=12, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #11067, #11131, #11172, #11236 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11143 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, RIVER<=11) [RHS<=2]` | #11226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11202 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=110, RIVER<=11) [RHS<=2]` | #11230 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #12557 `TYPE <- (ERECTED<=6, LOCATION<=12) [RHS<=8]` | #12573, #12574 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #12559 `TYPE <- (T-OR-D<=12) [RHS<=8]` | #12562, #12575 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #12699 `TYPE <- (LANES<=1.2, LENGTH<=70, LOCATION<=12, MATERIAL<=4) [RHS<=7]` | #12576, #12580, #12611, #12625, #12628, #12629, #12630, #12641, #12715, #12756, #12783, #12784, #12813, #12855, #12865, #12866, #12924, #12941, #12950, #12964, #12965, #13018 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #12579 `TYPE <- (ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #12577, #12697, #12791, #12879 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12618 `TYPE <- (CLEAR-G<=12, LENGTH<=70, REL-L<=0, RIVER<=1) [RHS<=7]` | #12578, #12584, #12600, #12601, #12609, #12635, #12652, #12663, #12671, #12675, #12681, #12682, #12684, #12692, #12696, #12698, #12701, #12702, #12733, #12778, #12782, #12787, #12789, #12806, #12817, #12862, #12909, #12917, #12920, #12921, #12943, #12945, #12957, #12978, #13002, #13003 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 7 | #12594 `TYPE <- (ERECTED<=6, LENGTH<=80, RIVER<=11) [RHS<=7]` | #12589, #12590, #12595, #12605, #12636, #12638, #12639, #12654, #12708, #12719, #12750, #12751, #12754, #12759, #12760, #12766, #12767, #12769, #12771, #12774, #12775, #12818, #12819, #12823, #12835, #12841, #12843, #12845, #12852, #12858, #12871, #12874, #12875, #12876, #12887, #12888, #12889, #12890, #12897, #12947, #12954, #12955, #12967, #12968, #12970, #12981, #12982, #12987, #13006, #13013 | condizione ridondante × 47; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #12860 `TYPE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #12602, #12626, #12644, #12648, #12678, #12741, #12763, #12797, #12892, #12905, #12935, #12962 | condizione ridondante × 12 |
| RHS=TYPE, soglia 7 | #12837 `TYPE <- (LENGTH<=70, LOCATION<=10, MATERIAL<=2) [RHS<=7]` | #12614, #12615, #12672, #12674, #12685, #12693, #12718, #12723, #12747, #12808, #12828, #12829, #12907, #12933, #12936, #12953 | condizione ridondante × 16 |
| RHS=TYPE, soglia 7 | #12650 `TYPE <- (LENGTH<=100, MATERIAL<=2, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #12620, #12621, #12651, #12690, #12736, #12737, #12877, #12878, #12884, #12944, #12946, #12989, #12992, #13023 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 7 | #12827 `TYPE <- (ERECTED<=0, ID<=1, PURPOSE<=6) [RHS<=7]` | #12642, #12913 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13105 `TYPE <- (LANES<=1.2, LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=6]` | #13031, #13043, #13089, #13106, #13107, #13110, #13134, #13192, #13214, #13294, #13295, #13351, #13459, #13551, #13567, #13596, #13618, #13625, #13626 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=TYPE, soglia 6 | #13142 `TYPE <- (ERECTED<=11, LENGTH<=70, LOCATION<=5, REL-L<=1) [RHS<=6]` | #13039, #13040, #13041, #13111, #13112, #13193, #13225, #13235, #13240, #13241, #13272, #13276, #13282, #13325, #13330, #13332, #13414, #13423, #13426, #13455, #13456, #13528, #13529, #13530, #13586, #13603 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=TYPE, soglia 6 | #13206 `TYPE <- (ERECTED<=0, LANES<=1.2, REL-L<=0) [RHS<=6]` | #13082, #13083, #13116, #13127, #13178, #13179, #13207, #13222, #13223, #13247, #13318, #13359, #13410, #13442, #13452, #13508, #13594, #13612, #13630, #13631 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13243 `TYPE <- (ERECTED<=0, ID<=1, LANES<=1.2) [RHS<=6]` | #13099, #13198, #13261, #13293, #13304, #13317, #13342, #13370, #13413 | condizione ridondante × 9 |
| RHS=TYPE, soglia 6 | #13419 `TYPE <- (ID<=1, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #13160, #13162, #13176, #13302, #13346, #13376, #13599, #13644 | condizione ridondante × 8 |
| RHS=TYPE, soglia 6 | #13617 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=8, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=6]` | #13623 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13657 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1) [RHS<=5]` | #13649, #13656, #13711, #13739, #13746, #13759, #13762, #13773, #13775, #13791, #13810 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13651 `TYPE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=80, REL-L<=1, RIVER<=1, T-OR-D<=12) [RHS<=5]` | #13659, #13691, #13703, #13733, #13774, #13802, #13834, #13835 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 5 | #13690 `TYPE <- (ERECTED<=0, REL-L<=0, RIVER<=1, T-OR-D<=12) [RHS<=5]` | #13662, #13663, #13680, #13697, #13702, #13710, #13722, #13724, #13725, #13726, #13748, #13760, #13768, #13772, #13778, #13784, #13786, #13794, #13831, #13832 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 5 | #13821 `TYPE <- (LENGTH<=70, LOCATION<=11, PURPOSE<=6, REL-L<=0, RIVER<=11, T-OR-D<=12) [RHS<=5]` | #13708, #13823 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #13727 `TYPE <- (LENGTH<=70, LOCATION<=11, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=11, T-OR-D<=12) [RHS<=5]` | #13822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #14067 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1, T-OR-D<=12) [RHS<=0]` | #13855, #13876, #13921, #14034, #14074, #14140, #14174, #14218, #14228, #14229, #14340, #14350, #14351, #14352, #14353, #14400, #14452 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 8 |
| RHS=TYPE, soglia 0 | #13872 `TYPE <- (CLEAR-G<=12, ERECTED<=7, LENGTH<=70, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #13875, #14421, #14432, #14437, #14556, #14564, #14632 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #14012 `TYPE <- (CLEAR-G<=12, ID<=2, LANES<=0.9, LENGTH<=70, REL-L<=1, RIVER<=1, T-OR-D<=12) [RHS<=0]` | #13962, #14349, #14372, #14394, #14395 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #14555 `TYPE <- (ID<=2, LENGTH<=70, LOCATION<=11, PURPOSE<=6, REL-L<=0, RIVER<=11, T-OR-D<=12) [RHS<=0]` | #14347 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 4838 | `PURPOSE <- (RIVER<=12) [RHS<=8]` | 483 |
| 4844 | `PURPOSE <- (REL-L<=12) [RHS<=8]` | 485 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 77.94%; il minimo è 77.94%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 14711 a 12600 regole riduce il termine quadratico di circa **1.4 volte** ((14711/12600)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 12114 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_28_1/soglia_12/rfd_potate_bridges_28_1_soglia_12.csv`
