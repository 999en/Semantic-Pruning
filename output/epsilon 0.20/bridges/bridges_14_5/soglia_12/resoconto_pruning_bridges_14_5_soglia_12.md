# Potatura semantica delle RFD — bridges_14_5, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_bridges.csv`
- Dataset: `bridges_14_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 14711 |
| RFD dopo il pruning | 13244 |
| RFD rimosse | 1467 |
| Riduzione | 10.0% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 13244 |
| Cluster con più di una RFD | 249 |
| Cluster da una sola RFD | 12995 |
| RFD con donor set vuoto (non fuse) | 12881 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.23x |

## Lettura del risultato

La riduzione è 10.0% (1467 regole su 14711). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 249 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=LOCATION, soglia RHS=12. Cluster di 4 regole; rappresentante scelta: #2508 `LOCATION <- (LANES<=1.2, LENGTH<=80, RIVER<=1, T-OR-D<=12) [RHS<=12]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 2508 | `LOCATION <- (LANES<=1.2, LENGTH<=80, RIVER<=1, T-OR-D<=12) [RHS<=12]` | 4 | 10 | 0.2222 | 0.0000 | **rappresentante** |
| 2552 | `LOCATION <- (LANES<=1.2, LENGTH<=110, REL-L<=1, RIVER<=1) [RHS<=12]` | 4 | 8 | 0.2222 | 0.1111 | a parità di distanza, si tiene la prima nell'ordine del file |
| 2720 | `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=80, RIVER<=11, T-OR-D<=12, TYPE<=6) [RHS<=12]` | 6 | 10 | 0.2222 | 0.0000 | condizione ridondante (2 attributo/i in più del rappresentante) |

La regola #2720 ha 6 attributi LHS contro 4 di #2508, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=LOCATION, soglia RHS=7. Cluster di 13 regole; rappresentante scelta: #3093 `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=100, PURPOSE<=6, RIVER<=12, TYPE<=4) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3093 | `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=100, PURPOSE<=6, RIVER<=12, TYPE<=4) [RHS<=7]` | 6 | 5 | 0.2000 | 0.0000 | **rappresentante** |
| 3280 | `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=70, PURPOSE<=6, T-OR-D<=12) [RHS<=7]` | 6 | 5 | 2.4000 | 0.2000 | sbilanciata (somma distanze 2.4000 contro 0.2000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #3093 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #3280 (2.4000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 12 | #2614 `LOCATION <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=7) [RHS<=12]` | #2507, #2754 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2508 `LOCATION <- (LANES<=1.2, LENGTH<=80, RIVER<=1, T-OR-D<=12) [RHS<=12]` | #2552, #2720, #2761 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2731 `LOCATION <- (LENGTH<=70, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=12]` | #2510, #2511, #2514, #2517, #2533, #2562, #2603, #2643, #2681, #2711, #2738, #2771, #2772, #2782 | condizione ridondante × 14 |
| RHS=LOCATION, soglia 12 | #2515 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=12]` | #2608, #2624, #2717, #2768, #2774 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #2572 `LOCATION <- (LANES<=1.2, LENGTH<=80, RIVER<=1, TYPE<=5) [RHS<=12]` | #2516, #2544, #2545, #2576, #2577, #2612, #2645, #2694, #2703, #2732, #2733, #2734, #2744, #2748 | condizione ridondante × 14 |
| RHS=LOCATION, soglia 12 | #2518 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=110, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=12]` | #2622, #2704, #2763, #2783 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 12 | #2519 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=12]` | #2706, #2762 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2652 `LOCATION <- (LANES<=1.2, LENGTH<=110, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #2523, #2534, #2557, #2568, #2580, #2598, #2631, #2632, #2640, #2641, #2653, #2673, #2674, #2690, #2692, #2693, #2705, #2712, #2713, #2739, #2749, #2752, #2753, #2758, #2759, #2775 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #2532 `LOCATION <- (ID<=1, LENGTH<=70, REL-L<=0, RIVER<=12, TYPE<=3) [RHS<=12]` | #2595, #2597, #2626, #2656, #2724, #2750 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2587 `LOCATION <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=100, REL-L<=0, T-OR-D<=12) [RHS<=12]` | #2559, #2616, #2634, #2662, #2726, #2742, #2765 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 12 | #2563 `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=90, REL-L<=0, T-OR-D<=12, TYPE<=5) [RHS<=12]` | #2769, #2785 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2565 `LOCATION <- (CLEAR-G<=12, ID<=2, LENGTH<=50, REL-L<=0, T-OR-D<=12, TYPE<=5) [RHS<=12]` | #2610, #2627, #2723 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2566 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5) [RHS<=12]` | #2567, #2591, #2601, #2613, #2623, #2650, #2658, #2679, #2688, #2696, #2702, #2757 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #2599 `LOCATION <- (LANES<=1.2, LENGTH<=110, PURPOSE<=6, RIVER<=1, T-OR-D<=12) [RHS<=12]` | #2600, #2620, #2714, #2735 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=LOCATION, soglia 12 | #2602 `LOCATION <- (ID<=2, LENGTH<=70, RIVER<=1, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=12]` | #2604, #2642, #2644, #2680, #2730, #2736, #2737 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 12 | #2689 `LOCATION <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, RIVER<=12, SPAN<=5, TYPE<=4) [RHS<=12]` | #2654, #2691, #2751, #2756 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2755 `LOCATION <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, SPAN<=3, T-OR-D<=12, TYPE<=6) [RHS<=12]` | #2655, #2700 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2660 `LOCATION <- (LANES<=1.2, LENGTH<=80, RIVER<=1, SPAN<=5) [RHS<=12]` | #2729 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2770 `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=100, PURPOSE<=7, REL-L<=0, T-OR-D<=12, TYPE<=5) [RHS<=12]` | #2773 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2786 `LOCATION <- (CLEAR-G<=12, LENGTH<=30, PURPOSE<=6, REL-L<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #2891 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2841 `LOCATION <- (LENGTH<=40, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=11]` | #2787, #2797, #2803, #2828, #2861, #2872, #2881, #2884, #2889, #2909 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 11 | #2855 `LOCATION <- (LENGTH<=50, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=11]` | #2791, #2793, #2796, #2817, #2851, #2877, #2897, #2919 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 11 | #2792 `LOCATION <- (ID<=1, LENGTH<=90, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #2920 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2801 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=11]` | #2802 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2807 `LOCATION <- (CLEAR-G<=12, ID<=1, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=11]` | #2816 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2829 `LOCATION <- (LANES<=1.2, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=11]` | #2883, #2892 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #2863 `LOCATION <- (ID<=1, LENGTH<=100, RIVER<=11, TYPE<=5) [RHS<=11]` | #2838, #2864 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2845 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, PURPOSE<=6, REL-L<=12, T-OR-D<=12, TYPE<=6) [RHS<=11]` | #2901 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2871 `LOCATION <- (LANES<=1.2, LENGTH<=40, MATERIAL<=4, REL-L<=0, TYPE<=6) [RHS<=11]` | #2857, #2917 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #2875 `LOCATION <- (ID<=2, LENGTH<=50, RIVER<=1, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=11]` | #2876, #2918, #2921, #2922 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 10 | #2932 `LOCATION <- (CLEAR-G<=12, ID<=1, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=10]` | #2965 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #2964 `LOCATION <- (ID<=1, LANES<=1.2, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=10]` | #2940, #2946 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 10 | #2972 `LOCATION <- (ID<=2, LANES<=1.2, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=10]` | #2977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 9 | #2987 `LOCATION <- (LANES<=1.2, LENGTH<=50, RIVER<=1) [RHS<=9]` | #2981 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #2999 `LOCATION <- (LANES<=1.2, LENGTH<=50, RIVER<=1, T-OR-D<=12) [RHS<=8]` | #3070 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #3001 `LOCATION <- (LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=8]` | #3053, #3055, #3067, #3089, #3091 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 8 | #3004 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=8]` | #3064, #3085 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 8 | #3040 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=8]` | #3006, #3031, #3082 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 8 | #3043 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #3009, #3012, #3017, #3019, #3028, #3029, #3034, #3035, #3036, #3045, #3059, #3060, #3061, #3069, #3074, #3075, #3078, #3080, #3081, #3086, #3090 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #3049 `LOCATION <- (LANES<=1.2, LENGTH<=50, RIVER<=1, SPAN<=5) [RHS<=8]` | #3013 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #3023 `LOCATION <- (LANES<=1.2, LENGTH<=50, RIVER<=11, TYPE<=5) [RHS<=8]` | #3024, #3030, #3038, #3066, #3071 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 8 | #3057 `LOCATION <- (CLEAR-G<=12, LENGTH<=50, PURPOSE<=6, RIVER<=12, SPAN<=5, TYPE<=4) [RHS<=8]` | #3046, #3058, #3079 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #3056 `LOCATION <- (ID<=2, LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #3073, #3088 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #3093 `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=100, PURPOSE<=6, RIVER<=12, TYPE<=4) [RHS<=7]` | #3134, #3138, #3229, #3248, #3249, #3251, #3253, #3280, #3353, #3411, #3413, #3421 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 1 |
| RHS=LOCATION, soglia 7 | #3434 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=40, PURPOSE<=6) [RHS<=7]` | #3094, #3139 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #3185 `LOCATION <- (ID<=1, LENGTH<=70, PURPOSE<=6, T-OR-D<=12, TYPE<=3) [RHS<=7]` | #3095, #3168, #3197, #3331, #3332, #3334, #3336, #3354, #3368, #3369 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 7 | #3234 `LOCATION <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=7]` | #3096, #3113, #3122, #3132, #3363, #3399 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 7 | #3099 `LOCATION <- (LANES<=1.2, LENGTH<=40, RIVER<=1, T-OR-D<=12) [RHS<=7]` | #3165, #3170, #3192, #3217, #3220, #3221, #3228, #3302, #3340 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=LOCATION, soglia 7 | #3100 `LOCATION <- (LANES<=1.2, LENGTH<=20, RIVER<=11, T-OR-D<=12) [RHS<=7]` | #3110, #3267, #3298, #3326, #3343 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 7 | #3359 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=0.9, LENGTH<=100, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #3101, #3128, #3180 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #3329 `LOCATION <- (CLEAR-G<=12, LENGTH<=10, REL-L<=0, TYPE<=6) [RHS<=7]` | #3103, #3104, #3105, #3109, #3148, #3179, #3212, #3243, #3265, #3275, #3282, #3375, #3415 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3164 `LOCATION <- (LANES<=1.2, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | #3106, #3107, #3160, #3238, #3250, #3376, #3394, #3408, #3414, #3432 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 7 | #3236 `LOCATION <- (LENGTH<=100, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=7]` | #3108, #3143, #3145, #3209, #3219, #3222, #3227, #3237, #3258, #3303, #3339, #3396, #3409 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3111 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=110, RIVER<=11, TYPE<=5) [RHS<=7]` | #3118, #3119, #3121, #3141, #3146, #3147, #3169, #3171, #3218, #3436, #3437 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=LOCATION, soglia 7 | #3268 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=40, PURPOSE<=6, TYPE<=4) [RHS<=7]` | #3112, #3125, #3126, #3195, #3216, #3245, #3247, #3321, #3322, #3405, #3406 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 7 | #3114 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=7]` | #3140, #3246, #3418, #3419 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #3117 `LOCATION <- (LENGTH<=40, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #3135, #3189, #3277, #3312, #3315, #3347, #3433 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 7 | #3151 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=40, RIVER<=11) [RHS<=7]` | #3120, #3144, #3172 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #3123 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #3175, #3422 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #3124 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=40, PURPOSE<=6, RIVER<=11) [RHS<=7]` | #3270, #3287, #3327, #3333, #3367, #3423, #3428, #3439 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #3127 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=100, REL-L<=0, SPAN<=5) [RHS<=7]` | #3365 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3184 `LOCATION <- (LANES<=1.2, LENGTH<=40, RIVER<=11, TYPE<=5) [RHS<=7]` | #3129, #3155, #3156, #3157, #3158, #3159, #3176, #3186, #3187, #3204, #3205, #3206, #3208, #3226, #3266, #3291, #3299, #3300, #3301, #3325, #3341, #3342, #3344, #3364, #3370, #3382, #3383, #3390, #3391, #3431 | condizione ridondante × 30 |
| RHS=LOCATION, soglia 7 | #3271 `LOCATION <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=100, REL-L<=0, SPAN<=5) [RHS<=7]` | #3130, #3136, #3379 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #3149 `LOCATION <- (LENGTH<=40, PURPOSE<=6, REL-L<=12, SPAN<=5, T-OR-D<=12, TYPE<=3) [RHS<=7]` | #3150, #3163, #3177, #3182, #3183, #3199, #3223, #3224, #3257, #3273, #3288, #3308, #3309, #3310, #3320, #3349, #3350, #3351, #3356, #3357, #3371, #3372, #3387, #3392, #3401, #3402, #3403, #3412, #3420, #3430, #3435 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LOCATION, soglia 7 | #3152 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=110, RIVER<=1) [RHS<=7]` | #3262, #3360 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #3400 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=110, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=7]` | #3178, #3194 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #3242 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, PURPOSE<=6, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=7]` | #3196, #3319 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3289 `LOCATION <- (LANES<=1.2, LENGTH<=40, RIVER<=1, SPAN<=5) [RHS<=7]` | #3198 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3337 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=40, PURPOSE<=6, RIVER<=12, SPAN<=5, TYPE<=6) [RHS<=7]` | #3207, #3324, #3410 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3213 `LOCATION <- (LANES<=1.2, LENGTH<=70, MATERIAL<=2, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=7]` | #3313, #3316, #3330, #3386 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #3269 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=10, PURPOSE<=6, TYPE<=7) [RHS<=7]` | #3215, #3231, #3272, #3352 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #3416 `LOCATION <- (LENGTH<=110, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #3278, #3417 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3323 `LOCATION <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6, RIVER<=12, SPAN<=5, TYPE<=5) [RHS<=7]` | #3281, #3348, #3397, #3398 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3318 `LOCATION <- (ID<=2, LENGTH<=40, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=7]` | #3286, #3314, #3426 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #3317 `LOCATION <- (ID<=1, LENGTH<=90, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=7]` | #3374 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #3798 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #3450, #3462, #3468, #3469, #3519, #3526, #3539, #3595, #3613, #3657, #3659, #3705, #3724, #3893 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3722 `LOCATION <- (LANES<=1.2, LENGTH<=70, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #3451, #3460, #3499, #3604, #3616, #3711, #3712, #3737, #3755, #3805, #3844, #3867, #3868, #3891 | condizione ridondante × 14 |
| RHS=LOCATION, soglia 6 | #3658 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #3466, #3484, #3485, #3487, #3488, #3495, #3501, #3502, #3503, #3532, #3533, #3538, #3544, #3546, #3547, #3548, #3549, #3559, #3560, #3586, #3587, #3609, #3611, #3620, #3631, #3632, #3633, #3634, #3635, #3636, #3650, #3655, #3664, #3688, #3689, #3690, #3691, #3692, #3693, #3718, #3719, #3726, #3729, #3731, #3732, #3733, #3734, #3747, #3759, #3760, #3767, #3768, #3770, #3792, #3793, #3794, #3795, #3796, #3800, #3802, #3804, #3819, #3820, #3821, #3822, #3823, #3824, #3829, #3838, #3840, #3849, #3850, #3851, #3852, #3853, #3854, #3855, #3856, #3857, #3858, #3864, #3883, #3884, #3885, #3886, #3887 | condizione ridondante × 86 |
| RHS=LOCATION, soglia 6 | #3575 `LOCATION <- (LENGTH<=70, REL-L<=0, SPAN<=5, T-OR-D<=12, TYPE<=3) [RHS<=6]` | #3467, #3518, #3524, #3528, #3529, #3576, #3676, #3707, #3709, #3710, #3713, #3716, #3740, #3742, #3744, #3808, #3810, #3843, #3870, #3871 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #3500 `LOCATION <- (LANES<=1.2, LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=6]` | #3475, #3511, #3530, #3543, #3582, #3674, #3704, #3743, #3831, #3848, #3894, #3895 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 6 | #3788 `LOCATION <- (CLEAR-G<=12, ID<=2, LANES<=1.2, LENGTH<=110, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=6]` | #3476, #3569, #3841 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 6 | #3673 `LOCATION <- (CLEAR-G<=12, ERECTED<=8, LANES<=1.2, LENGTH<=120, REL-L<=0, TYPE<=6) [RHS<=6]` | #3498, #3512, #3523, #3625, #3720, #3803, #3815, #3817, #3818, #3872, #3879 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 6 | #3723 `LOCATION <- (LANES<=1.2, LENGTH<=50, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=6]` | #3505, #3527, #3675, #3830, #3869 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 6 | #3706 `LOCATION <- (ID<=2, LENGTH<=80, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #3509, #3614, #3739, #3807, #3842 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #3727 `LOCATION <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6, RIVER<=12, SPAN<=5, TYPE<=4) [RHS<=6]` | #3561, #3562, #3589, #3663, #3730, #3756, #3757, #3839 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3662 `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=100, PURPOSE<=6, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=6]` | #3572, #3585, #3588, #3728, #3892 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3577 `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=100, REL-L<=0, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=6]` | #3789, #3806, #3890 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 6 | #3708 `LOCATION <- (ID<=2, LENGTH<=40, MATERIAL<=4, REL-L<=0, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=6]` | #3615, #3741 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #4031 `LOCATION <- (LANES<=1.2, LENGTH<=40, PURPOSE<=6, SPAN<=5, TYPE<=3) [RHS<=5]` | #3898, #3899, #3903, #3918, #3950, #3972, #3991, #3993, #4003, #4016, #4018, #4032, #4054, #4055, #4065, #4066 | condizione ridondante × 16 |
| RHS=LOCATION, soglia 5 | #3954 `LOCATION <- (CLEAR-G<=12, LENGTH<=10, REL-L<=0, TYPE<=5) [RHS<=5]` | #3904, #3911, #3912, #3913, #3915, #3917, #3941, #3943, #3945, #3988, #4044, #4045, #4048, #4049, #4050, #4052, #4053, #4071 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 5 | #3906 `LOCATION <- (LANES<=1.2, LENGTH<=10, RIVER<=11) [RHS<=5]` | #4015 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #4035 `LOCATION <- (CLEAR-G<=12, LENGTH<=30, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=5]` | #3916, #3978, #4024, #4072, #4073 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #3924 `LOCATION <- (CLEAR-G<=12, ERECTED<=12, ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=12, TYPE<=4) [RHS<=5]` | #3932, #3986 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 4 | #4127 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=70, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=4]` | #4075, #4100, #4101, #4128, #4158, #4196, #4231, #4259, #4260, #4276, #4280, #4301, #4302, #4312 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 4 | #4211 `LOCATION <- (CLEAR-G<=12, ERECTED<=8, LANES<=1.2, LENGTH<=90, PURPOSE<=6, TYPE<=4) [RHS<=4]` | #4077, #4106, #4119, #4120, #4144, #4180, #4181, #4193, #4197, #4217, #4275, #4286, #4303 | condizione ridondante × 13 |
| RHS=LOCATION, soglia 4 | #4169 `LOCATION <- (CLEAR-G<=12, LENGTH<=0, REL-L<=0, TYPE<=6) [RHS<=4]` | #4222, #4304 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 4 | #4281 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=4]` | #4256, #4313 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 3 | #4412 `LOCATION <- (CLEAR-G<=12, LENGTH<=0, REL-L<=0, TYPE<=5) [RHS<=3]` | #4364, #4368, #4385, #4404, #4406, #4409, #4453, #4461, #4462, #4470, #4515, #4518, #4522, #4531 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 2 | #4642 `LOCATION <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4591, #4622, #4623, #4632, #4700, #4701, #4703, #4704, #4705 | condizione ridondante × 9 |
| RHS=LENGTH, soglia 90 | #5848 `LENGTH <- (ERECTED<=4, LANES<=1.2, LOCATION<=0) [RHS<=90]` | #5849, #5850, #5851 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 0 | #6006 `LENGTH <- (ERECTED<=12, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=12) [RHS<=0]` | #6039, #6073 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LENGTH, soglia 0 | #6061 `LENGTH <- (CLEAR-G<=12, ERECTED<=4, LANES<=1.2, LOCATION<=0) [RHS<=0]` | #6054, #6127, #6160 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6440 `LANES <- (CLEAR-G<=12, ERECTED<=12, LOCATION<=1, REL-L<=0, SPAN<=5, T-OR-D<=12) [RHS<=1]` | #6189, #6441, #6453, #6454 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6208 `LANES <- (ERECTED<=6, ID<=1, LOCATION<=0) [RHS<=1]` | #6295, #6319, #6375, #6429, #6477, #6495, #6516, #6517 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6218 `LANES <- (CLEAR-G<=12, ERECTED<=9, LENGTH<=70, LOCATION<=6) [RHS<=1]` | #6355, #6406, #6426, #6427, #6428 | condizione ridondante × 5 |
| RHS=LANES, soglia 1 | #6220 `LANES <- (CLEAR-G<=12, ERECTED<=4, LENGTH<=70, LOCATION<=10) [RHS<=1]` | #6298, #6435, #6492, #6494 | condizione ridondante × 4 |
| RHS=LANES, soglia 1 | #6221 `LANES <- (CLEAR-G<=12, ERECTED<=5, LENGTH<=30, LOCATION<=12) [RHS<=1]` | #6493 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #7180 `LANES <- (CLEAR-G<=12, ERECTED<=9, LENGTH<=90, LOCATION<=6, TYPE<=5) [RHS<=0]` | #6560, #6570, #6597, #6598, #6609, #6669, #6712, #6970, #6971, #6972, #6973, #6975, #7064, #7166, #7167, #7168, #7169, #7181, #7182, #7183, #7235, #7236, #7237, #7238, #7239, #7243, #7244, #7245, #7288, #7299, #7314, #7315, #7344, #7373, #7410, #7412, #7415, #7438, #7439, #7440, #7441, #7487, #7599, #7602, #7703, #7705, #7706 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=LANES, soglia 0 | #7256 `LANES <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=2, REL-L<=0, T-OR-D<=12) [RHS<=0]` | #6613, #6664, #6715, #6791, #6899, #7047, #7150, #7232, #7515, #7516, #7517, #7531, #7532, #7533, #7534, #7585, #7667, #7729 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #6635 `LANES <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #6724, #6963, #7026 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #6714 `LANES <- (CLEAR-G<=12, ERECTED<=1, ID<=1, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #6992, #7162, #7246, #7338, #7406, #7443 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #7161 `LANES <- (CLEAR-G<=12, ERECTED<=1, REL-L<=1, RIVER<=1, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=0]` | #6734 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #6755 `LANES <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=30, LOCATION<=12) [RHS<=0]` | #6756, #6978, #7117 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #7584 `LANES <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=1, T-OR-D<=12, TYPE<=7) [RHS<=0]` | #6869, #7005, #7148, #7149, #7231, #7384, #7385, #7407, #7513, #7514, #7529, #7530, #7586, #7716 | condizione ridondante × 14 |
| RHS=CLEAR-G, soglia 0 | #7818 `CLEAR-G <- (ERECTED<=3, ID<=1, LANES<=1.2, LOCATION<=1) [RHS<=0]` | #7827, #7897, #8024, #8064, #8127, #8188, #8224, #8261, #8282 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #7958 `CLEAR-G <- (LANES<=1.2, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #8183, #8184 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #8035 `CLEAR-G <- (LOCATION<=0, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #7959, #7976, #8149, #8150, #8228, #8358, #8374 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #8043 `CLEAR-G <- (ERECTED<=12, LANES<=0.9, LOCATION<=0) [RHS<=0]` | #8302, #8314 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #8134 `CLEAR-G <- (ERECTED<=12, LANES<=1.2, LOCATION<=1, TYPE<=5) [RHS<=0]` | #8218, #8240, #8276, #8343 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8561 `T-OR-D <- (CLEAR-G<=12, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #9057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8593 `T-OR-D <- (CLEAR-G<=12, ID<=1, LENGTH<=40, REL-L<=1, RIVER<=12) [RHS<=0]` | #8723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #9107 `MATERIAL <- (T-OR-D<=12) [RHS<=5]` | #9108, #9111 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #9115 `MATERIAL <- (ERECTED<=12, ID<=2, LOCATION<=12) [RHS<=5]` | #9122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9134 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=8) [RHS<=3]` | #9312 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9149 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=3]` | #9398 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9539 `MATERIAL <- (ERECTED<=12, LENGTH<=0) [RHS<=3]` | #9153, #9175, #9234, #9235, #9251, #9256, #9271, #9280, #9295, #9309, #9328, #9335, #9404, #9436, #9468, #9469, #9491 | condizione ridondante × 17 |
| RHS=MATERIAL, soglia 3 | #9310 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=6, SPAN<=3) [RHS<=3]` | #9177, #9506 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9201 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #9412 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9522 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, TYPE<=7) [RHS<=3]` | #9228, #9336 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9492 `MATERIAL <- (CLEAR-G<=12, LENGTH<=50, PURPOSE<=6, REL-L<=12, SPAN<=3) [RHS<=3]` | #9254, #9442, #9493 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9282 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=3]` | #9411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9406 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, PURPOSE<=6, RIVER<=11, SPAN<=3) [RHS<=3]` | #9407 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9878 `MATERIAL <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=80, REL-L<=1, RIVER<=11) [RHS<=0]` | #9546, #9637, #9776, #9777, #9779, #9820, #10017, #10074, #10248 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #10126 `MATERIAL <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, TYPE<=5) [RHS<=0]` | #9609, #9697, #9931, #10237 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10267 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #9651, #9753, #9754, #10008, #10009, #10010, #10299 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9728 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=12, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #9729, #9784, #9794, #9853, #10119, #10187, #10188 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9745 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=70, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #10159 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9774 `MATERIAL <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=20, REL-L<=12, SPAN<=5) [RHS<=0]` | #10246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9775 `MATERIAL <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=80, REL-L<=1, SPAN<=5) [RHS<=0]` | #9902 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10198 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #9819 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9821 `MATERIAL <- (CLEAR-G<=12, LENGTH<=80, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=0]` | #9823 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9830 `MATERIAL <- (ERECTED<=0, REL-L<=0, RIVER<=12) [RHS<=0]` | #10026, #10073, #10307 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #10247 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, REL-L<=1, SPAN<=3) [RHS<=0]` | #10249 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10334 `SPAN <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #10353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10381 `SPAN <- (CLEAR-G<=12, LOCATION<=0, PURPOSE<=5, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #10425 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10390 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=12) [RHS<=6]` | #10504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10391 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=12, T-OR-D<=12) [RHS<=6]` | #10467, #10496 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #10536 `SPAN <- (ERECTED<=12, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=12) [RHS<=0]` | #10601, #10639, #10768 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #10946 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #11137, #11148 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #10950 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10951 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #10952, #10971, #10981, #11059, #11061, #11106, #11166, #11189 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 2 | #11136 `REL-L <- (ERECTED<=8, LOCATION<=12, PURPOSE<=6, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #10953, #10954, #11171, #11210 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10963 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #10965, #11113, #11143, #11226 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10966 `REL-L <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=70, RIVER<=11) [RHS<=2]` | #11077, #11103 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11129 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=12) [RHS<=2]` | #10972, #10974, #10995, #10996, #11028, #11056, #11057, #11066, #11072, #11073, #11086, #11104, #11117, #11165 | condizione ridondante × 14 |
| RHS=REL-L, soglia 2 | #10987 `REL-L <- (ERECTED<=8, ID<=1, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #10988, #11010, #11039, #11087, #11203 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10992 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=12, MATERIAL<=2, SPAN<=12) [RHS<=2]` | #11116 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10993 `REL-L <- (ERECTED<=12, LOCATION<=3, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11011 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10994 `REL-L <- (ERECTED<=8, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11175 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11031 `REL-L <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #10997 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11018 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=11, SPAN<=12) [RHS<=2]` | #11003, #11023, #11074 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11047 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=1) [RHS<=2]` | #11014, #11064, #11193, #11231 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11214 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=12, SPAN<=12) [RHS<=2]` | #11019, #11182 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11037 `REL-L <- (ERECTED<=12, ID<=1, SPAN<=5, TYPE<=4) [RHS<=2]` | #11178 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11038 `REL-L <- (CLEAR-G<=12, LENGTH<=70, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #11201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11041 `REL-L <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #11042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11063 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=7, T-OR-D<=12) [RHS<=2]` | #11222 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11127 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=110, LOCATION<=12) [RHS<=2]` | #11065, #11202, #11230 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11075 `REL-L <- (ERECTED<=12, ID<=1, MATERIAL<=4, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11151, #11173, #11176 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #11138 `REL-L <- (ERECTED<=12, RIVER<=11, SPAN<=12, TYPE<=4) [RHS<=2]` | #11079, #11180, #11188 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11084 `REL-L <- (LANES<=1.2, LOCATION<=11, MATERIAL<=4, PURPOSE<=6, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11216 `REL-L <- (CLEAR-G<=12, LENGTH<=70, RIVER<=11, TYPE<=5) [RHS<=2]` | #11085, #11159, #11197, #11235 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #11093 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=120, RIVER<=11, SPAN<=5) [RHS<=2]` | #11150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11105 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=11, SPAN<=12) [RHS<=2]` | #11227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11109 `REL-L <- (CLEAR-G<=12, LANES<=1.2, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11192 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=12) [RHS<=2]` | #11160, #11164, #11228 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11204 `REL-L <- (ERECTED<=5, LOCATION<=1) [RHS<=2]` | #11221 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11512 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, SPAN<=5) [RHS<=1]` | #11247, #11405, #11608 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #11287 `REL-L <- (ERECTED<=12, ID<=1, LOCATION<=3, T-OR-D<=12, TYPE<=4) [RHS<=1]` | #11249, #11273, #11275, #11276, #11277, #11310, #11311, #11318, #11319, #11360, #11362, #11399, #11407, #11425, #11438, #11463, #11513, #11543, #11545, #11578, #11579, #11650 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11253 `REL-L <- (CLEAR-G<=12, ERECTED<=12, ID<=1, LANES<=1.2, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=1]` | #11569, #11695 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11641 `REL-L <- (ERECTED<=5, LOCATION<=1, TYPE<=5) [RHS<=1]` | #11278, #11306, #11325, #11449, #11530, #11570, #11590, #11595, #11596, #11631, #11642 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11288 `REL-L <- (ERECTED<=4, ID<=1, LOCATION<=4, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11410, #11414, #11436, #11484, #11606, #11651, #11660 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11289 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=6, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11437, #11444, #11658 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11588 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=1, TYPE<=5) [RHS<=1]` | #11290, #11359, #11361, #11566, #11567, #11618, #11620, #11677 | condizione ridondante × 8 |
| RHS=REL-L, soglia 1 | #11312 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #11313, #11314, #11330, #11331, #11439, #11440, #11669 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11392 `REL-L <- (ERECTED<=5, ID<=1, LANES<=1.2, RIVER<=11, SPAN<=12, TYPE<=4) [RHS<=1]` | #11427, #11470, #11514 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #11393 `REL-L <- (ERECTED<=12, ID<=1, LANES<=1.2, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=1]` | #11394, #11497, #11515, #11516, #11517, #11696 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11395 `REL-L <- (ERECTED<=4, ID<=1, LANES<=1.2, RIVER<=11, SPAN<=12, TYPE<=5) [RHS<=1]` | #11496 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11652 `REL-L <- (ERECTED<=12, ID<=1, LOCATION<=4, SPAN<=5, TYPE<=4) [RHS<=1]` | #11411, #11415, #11434, #11487, #11661 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11472 `REL-L <- (ERECTED<=4, ID<=1, LANES<=1.2, LOCATION<=12, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #11813 `REL-L <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #11730, #11790, #11814, #11853, #11854, #11981, #11983, #11984, #12281, #12282, #12283, #12340, #12376, #12377, #12444, #12445, #12537 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #11805 `REL-L <- (CLEAR-G<=12, ERECTED<=5, LANES<=1.2, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #11948, #11949, #11986, #12071, #12119, #12147, #12276, #12277, #12323, #12339, #12420, #12422, #12525, #12530 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 5 |
| RHS=REL-L, soglia 0 | #12138 `REL-L <- (CLEAR-G<=12, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #12426 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #12559 `TYPE <- (T-OR-D<=12) [RHS<=8]` | #12562, #12575 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #12697 `TYPE <- (LANES<=1.2, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #12577 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12578 `TYPE <- (LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=7]` | #12671, #12696, #12698, #12701, #12733, #12782, #12909, #12920, #12921, #12957 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 7 | #12593 `TYPE <- (CLEAR-G<=12, LENGTH<=30, LOCATION<=8) [RHS<=7]` | #12580, #12610, #12625, #12649, #12734, #12840, #12918, #12932, #12941, #12950 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #12581 `TYPE <- (ID<=1, LENGTH<=120, RIVER<=11, SPAN<=5) [RHS<=7]` | #13026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12936 `TYPE <- (LENGTH<=100, LOCATION<=12, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #12584, #12641, #12672, #12675, #12692, #12723, #12863, #12952 | condizione ridondante × 8 |
| RHS=TYPE, soglia 7 | #12591 `TYPE <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=0) [RHS<=7]` | #12585, #12598, #12599, #12634, #12646, #12680, #12689, #12724, #12798, #12809, #12810, #12816, #12839, #12937, #12938, #12939, #12983, #12984, #12985, #12990, #13004, #13022 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #12587 `TYPE <- (ERECTED<=12, LENGTH<=30, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #12659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12589 `TYPE <- (CLEAR-G<=12, ERECTED<=6, LENGTH<=110, RIVER<=11) [RHS<=7]` | #12604, #12605, #12654, #12713, #12714, #12744, #12745, #12750, #12751, #12754, #12766, #12767, #12769, #12771, #12833, #12841, #12843, #12844, #12845, #12850, #12856, #12857, #12858, #12859, #12870, #12871, #12872, #12887, #12888, #12889, #12890, #12947, #12967, #12968, #12982, #12998, #12999, #13001, #13006, #13007, #13013, #13030 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 21 |
| RHS=TYPE, soglia 7 | #12823 `TYPE <- (CLEAR-G<=12, ID<=1, LENGTH<=100, LOCATION<=11) [RHS<=7]` | #12596, #12622, #12732 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12600 `TYPE <- (CLEAR-G<=12, LENGTH<=100, LOCATION<=7, PURPOSE<=7, REL-L<=0) [RHS<=7]` | #12787, #12817 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12635 `TYPE <- (CLEAR-G<=12, LENGTH<=90, LOCATION<=11, REL-L<=0) [RHS<=7]` | #12601, #12682, #12756, #13024 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12684 `TYPE <- (CLEAR-G<=12, LENGTH<=100, LOCATION<=12, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #12609, #12702, #12917, #12978, #13002 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12837 `TYPE <- (LENGTH<=70, LOCATION<=10, MATERIAL<=2) [RHS<=7]` | #12611, #12615, #12621, #12699, #12718, #12907, #12924, #12992, #13018 | condizione ridondante × 9 |
| RHS=TYPE, soglia 7 | #12728 `TYPE <- (ID<=1, LENGTH<=20, MATERIAL<=2) [RHS<=7]` | #12612, #12824, #12980 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12693 `TYPE <- (LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=7]` | #12614, #12685, #12747, #12828, #12829, #12944 | condizione ridondante × 6 |
| RHS=TYPE, soglia 7 | #12678 `TYPE <- (ERECTED<=0, PURPOSE<=6, RIVER<=11) [RHS<=7]` | #12616, #12643, #12645, #12653, #12676, #12710, #12791, #12825, #12879, #12883, #12925, #12963 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12618 `TYPE <- (CLEAR-G<=12, LENGTH<=70, REL-L<=0, RIVER<=1) [RHS<=7]` | #12652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12989 `TYPE <- (LENGTH<=100, LOCATION<=12, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #12620 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12741 `TYPE <- (ERECTED<=0, LANES<=1.2, PURPOSE<=6) [RHS<=7]` | #12648, #12763, #12797, #12935 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12650 `TYPE <- (LENGTH<=100, MATERIAL<=2, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #12737, #12878, #12884 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12651 `TYPE <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #12736, #12855, #12953 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12806 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=10, SPAN<=3) [RHS<=7]` | #12663, #12778, #12789, #12862, #12943, #13003 | condizione ridondante × 6 |
| RHS=TYPE, soglia 7 | #12674 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=12, MATERIAL<=4, REL-L<=1) [RHS<=7]` | #12865 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12681 `TYPE <- (LENGTH<=70, LOCATION<=12, PURPOSE<=6, REL-L<=0) [RHS<=7]` | #12866 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12688 `TYPE <- (CLEAR-G<=12, LENGTH<=100, LOCATION<=4, PURPOSE<=6) [RHS<=7]` | #12923, #12991 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12954 `TYPE <- (ID<=1, LENGTH<=100, MATERIAL<=4, RIVER<=1) [RHS<=7]` | #12708, #12735, #12746, #12955 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12719 `TYPE <- (ID<=1, LENGTH<=100, LOCATION<=12, MATERIAL<=4) [RHS<=7]` | #12761, #13017 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12793 `TYPE <- (ID<=1, LENGTH<=100, LOCATION<=11, REL-L<=0) [RHS<=7]` | #12961 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12808 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=8, RIVER<=11) [RHS<=7]` | #12940 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12827 `TYPE <- (ERECTED<=0, ID<=1, PURPOSE<=6) [RHS<=7]` | #12962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12838 `TYPE <- (LENGTH<=30, LOCATION<=12, MATERIAL<=2) [RHS<=7]` | #12908 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12877 `TYPE <- (LENGTH<=100, LOCATION<=10, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #13023 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12922 `TYPE <- (ID<=1, LENGTH<=70, REL-L<=0, RIVER<=11) [RHS<=7]` | #12970 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13483 `TYPE <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=0, MATERIAL<=4) [RHS<=6]` | #13034, #13100, #13108, #13150, #13151, #13152, #13173, #13175, #13186, #13187, #13202, #13203, #13204, #13366, #13367, #13494, #13495, #13496, #13497, #13498, #13545, #13546, #13602 | condizione ridondante × 23 |
| RHS=TYPE, soglia 6 | #13551 `TYPE <- (LANES<=1.2, LENGTH<=70, MATERIAL<=4, RIVER<=1, T-OR-D<=12) [RHS<=6]` | #13043, #13048, #13134, #13148, #13459 | condizione ridondante × 5 |
| RHS=TYPE, soglia 6 | #13549 `TYPE <- (LANES<=1.2, LENGTH<=20, MATERIAL<=4, RIVER<=11) [RHS<=6]` | #13050, #13192, #13431, #13618 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #13058 `TYPE <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=3) [RHS<=6]` | #13181, #13284, #13381, #13503, #13519, #13567 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13392 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=20, RIVER<=11) [RHS<=6]` | #13066, #13527, #13596 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #13067 `TYPE <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=6]` | #13083, #13118, #13127, #13198, #13247, #13304, #13611 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13069 `TYPE <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=6]` | #13082, #13086, #13087, #13099, #13147, #13160, #13162, #13176, #13178, #13179, #13185, #13224, #13270, #13275, #13311, #13317, #13342, #13359, #13370, #13391, #13413, #13419, #13544, #13562, #13644 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13088 `TYPE <- (CLEAR-G<=12, ID<=1, LENGTH<=20, PURPOSE<=6) [RHS<=6]` | #13217, #13353, #13362, #13534 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13153 `TYPE <- (ERECTED<=11, LENGTH<=120, LOCATION<=6, SPAN<=3, T-OR-D<=12) [RHS<=6]` | #13155, #13292, #13578, #13581, #13610, #13619 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #13195 `TYPE <- (LANES<=1.2, LENGTH<=20, LOCATION<=12, MATERIAL<=4) [RHS<=6]` | #13486, #13607, #13628 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13243 `TYPE <- (ERECTED<=0, ID<=1, LANES<=1.2) [RHS<=6]` | #13442 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13355 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, LOCATION<=4, T-OR-D<=12) [RHS<=6]` | #13340, #13617, #13623 | condizione ridondante × 3 |
| RHS=TYPE, soglia 5 | #13734 `TYPE <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=0, MATERIAL<=2) [RHS<=5]` | #13652, #13682, #13736, #13777, #13799, #13800, #13811, #13812, #13813, #13824, #13825 | condizione ridondante × 11 |
| RHS=TYPE, soglia 5 | #13657 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1) [RHS<=5]` | #13656, #13662, #13663, #13664, #13683, #13685, #13722, #13723, #13724, #13728, #13735, #13743, #13750, #13762, #13775, #13778, #13781, #13782, #13783, #13790, #13803, #13816, #13817, #13818, #13826 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=TYPE, soglia 5 | #13690 `TYPE <- (ERECTED<=0, REL-L<=0, RIVER<=1, T-OR-D<=12) [RHS<=5]` | #13760, #13784 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #13727 `TYPE <- (LENGTH<=70, LOCATION<=11, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=11, T-OR-D<=12) [RHS<=5]` | #13822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13821 `TYPE <- (LENGTH<=70, LOCATION<=11, PURPOSE<=6, REL-L<=0, RIVER<=11, T-OR-D<=12) [RHS<=5]` | #13823 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #13870 `TYPE <- (ERECTED<=12, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #13945, #14081 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #14253 `TYPE <- (ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #13876, #13921, #14067, #14074, #14140, #14174, #14175, #14228, #14310, #14340, #14350, #14353, #14358, #14359, #14360, #14361, #14402, #14434, #14441, #14453, #14504, #14547, #14596, #14597, #14637, #14638 | condizione ridondante × 26 |
| RHS=TYPE, soglia 0 | #14529 `TYPE <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=0, SPAN<=5) [RHS<=0]` | #13899, #13902, #14068, #14210, #14220, #14282, #14323, #14436, #14442, #14443, #14669, #14678 | condizione ridondante × 12 |
| RHS=TYPE, soglia 0 | #14486 `TYPE <- (ERECTED<=0, LOCATION<=2, REL-L<=0, T-OR-D<=12) [RHS<=0]` | #14229, #14452 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #14555 `TYPE <- (ID<=2, LENGTH<=70, LOCATION<=11, PURPOSE<=6, REL-L<=0, RIVER<=11, T-OR-D<=12) [RHS<=0]` | #14347 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 9104 | `MATERIAL <- (LANES<=1.2) [RHS<=5]` | 62 |
| 9111 | `MATERIAL <- (SPAN<=12) [RHS<=5]` | 91 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 67.09%; il minimo è 67.09%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 14711 a 13244 regole riduce il termine quadratico di circa **1.2 volte** ((14711/13244)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 12881 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_14_5/soglia_12/rfd_potate_bridges_14_5_soglia_12.csv`
