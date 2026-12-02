# Potatura semantica delle RFD — bridges_70_1, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_bridges.csv`
- Dataset: `bridges_70_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 14711 |
| RFD dopo il pruning | 10628 |
| RFD rimosse | 4083 |
| Riduzione | 27.8% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 10628 |
| Cluster con più di una RFD | 587 |
| Cluster da una sola RFD | 10041 |
| RFD con donor set vuoto (non fuse) | 9794 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.92x |

## Lettura del risultato

La riduzione è 27.8% (4083 regole su 14711). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 587 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 5 regole; rappresentante scelta: #5024 `PURPOSE <- (ERECTED<=6, RIVER<=11, SPAN<=3) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4893 | `PURPOSE <- (ERECTED<=6, RIVER<=11, SPAN<=5, TYPE<=7) [RHS<=7]` | 4 | 10 | 0.2000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 5023 | `PURPOSE <- (ERECTED<=4, RIVER<=11, SPAN<=5) [RHS<=7]` | 3 | 8 | 0.8000 | 0.2000 | sbilanciata (somma distanze 0.8000 contro 0.2000) |
| 5024 | `PURPOSE <- (ERECTED<=6, RIVER<=11, SPAN<=3) [RHS<=7]` | 3 | 10 | 0.2000 | 0.0000 | **rappresentante** |

La regola #4893 ha 4 attributi LHS contro 3 di #5024, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=REL-L, soglia RHS=1. Cluster di 32 regole; rappresentante scelta: #11498 `REL-L <- (ERECTED<=2, LENGTH<=10, TYPE<=6) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 11255 | `REL-L <- (LENGTH<=10, LOCATION<=7, TYPE<=4) [RHS<=1]` | 3 | 4 | 0.6000 | 0.0000 | sbilanciata (somma distanze 0.6000 contro 0.0000) |
| 11258 | `REL-L <- (LENGTH<=20, LOCATION<=6, TYPE<=4) [RHS<=1]` | 3 | 4 | 0.6000 | 0.0000 | sbilanciata (somma distanze 0.6000 contro 0.0000) |
| 11498 | `REL-L <- (ERECTED<=2, LENGTH<=10, TYPE<=6) [RHS<=1]` | 3 | 1 | 0.0000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #11498 ha la somma di distanze minima (0.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #11255 (0.6000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 12 | #2508 `LOCATION <- (LANES<=1.2, LENGTH<=80, RIVER<=1, T-OR-D<=12) [RHS<=12]` | #2599, #2620, #2718, #2720, #2735 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 12 | #2509 `LOCATION <- (CLEAR-G<=12, ERECTED<=4, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=12]` | #2781 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2510 `LOCATION <- (ID<=2, LENGTH<=70, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=12]` | #2602, #2603, #2642, #2643, #2644 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 12 | #2731 `LOCATION <- (LENGTH<=70, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=12]` | #2511, #2514, #2517, #2533, #2681, #2782 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 12 | #2665 `LOCATION <- (ERECTED<=6, LANES<=1.2, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #2520, #2555 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2697 `LOCATION <- (ERECTED<=7, LENGTH<=100, RIVER<=1, SPAN<=5) [RHS<=12]` | #2529, #2535, #2536, #2540, #2575, #2582, #2585, #2588, #2629, #2699 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2532 `LOCATION <- (ID<=1, LENGTH<=70, REL-L<=0, RIVER<=12, TYPE<=3) [RHS<=12]` | #2534, #2545, #2557, #2568, #2595, #2597, #2631, #2632, #2656, #2689, #2691, #2693, #2724, #2744, #2748 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #2552 `LOCATION <- (LANES<=1.2, LENGTH<=110, REL-L<=1, RIVER<=1) [RHS<=12]` | #2600, #2714, #2761 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #2587 `LOCATION <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=100, REL-L<=0, T-OR-D<=12) [RHS<=12]` | #2559, #2634, #2662, #2726, #2742, #2765, #2769, #2773 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 12 | #2562 `LOCATION <- (ID<=2, LENGTH<=80, REL-L<=1, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=12]` | #2736, #2738 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2563 `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=90, REL-L<=0, T-OR-D<=12, TYPE<=5) [RHS<=12]` | #2580, #2626, #2673, #2690, #2692, #2712, #2770 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #2696 `LOCATION <- (CLEAR-G<=12, LENGTH<=10, REL-L<=0, TYPE<=7) [RHS<=12]` | #2564, #2658 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2565 `LOCATION <- (CLEAR-G<=12, ID<=2, LENGTH<=50, REL-L<=0, T-OR-D<=12, TYPE<=5) [RHS<=12]` | #2610, #2627, #2723 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2566 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5) [RHS<=12]` | #2567, #2601, #2623, #2679, #2688, #2702 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2591 `LOCATION <- (LENGTH<=10, REL-L<=0, RIVER<=11) [RHS<=12]` | #2613, #2625 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2653 `LOCATION <- (LENGTH<=120, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=12]` | #2654, #2674, #2713, #2751, #2752, #2753, #2756, #2758, #2785 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 12 | #2755 `LOCATION <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, SPAN<=3, T-OR-D<=12, TYPE<=6) [RHS<=12]` | #2655, #2700 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2663 `LOCATION <- (ERECTED<=5, LANES<=1.2, RIVER<=1, SPAN<=5) [RHS<=12]` | #2710 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2664 `LOCATION <- (ERECTED<=1, LANES<=1.2, RIVER<=1, SPAN<=12) [RHS<=12]` | #2707, #2745 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #2680 `LOCATION <- (ID<=2, LENGTH<=80, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=12]` | #2711, #2730 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2771 `LOCATION <- (LENGTH<=110, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=12]` | #2772 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2855 `LOCATION <- (LENGTH<=50, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=11]` | #2791, #2793, #2796, #2817, #2875, #2877, #2919, #2921 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 11 | #2863 `LOCATION <- (ID<=1, LENGTH<=100, RIVER<=11, TYPE<=5) [RHS<=11]` | #2792, #2816, #2828, #2864, #2872, #2884, #2909, #2920 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2797 `LOCATION <- (ID<=1, LANES<=1.2, PURPOSE<=6, REL-L<=12, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=11]` | #2881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2805 `LOCATION <- (ERECTED<=1, ID<=1, LANES<=1.2, REL-L<=12, RIVER<=1) [RHS<=11]` | #2806, #2858, #2912, #2913 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2830 `LOCATION <- (ERECTED<=7, LENGTH<=90, RIVER<=1, SPAN<=5) [RHS<=11]` | #2818, #2821, #2854 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 11 | #2826 `LOCATION <- (ERECTED<=12, ID<=1, LANES<=1.2, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=11]` | #2839 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2849 `LOCATION <- (ERECTED<=5, LANES<=1.2, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=11]` | #2856, #2873, #2882, #2902, #2908, #2911 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 11 | #2897 `LOCATION <- (LENGTH<=50, REL-L<=1, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=11]` | #2851 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2907 `LOCATION <- (CLEAR-G<=12, ERECTED<=2, REL-L<=1, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=11]` | #2870, #2874, #2914 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2876 `LOCATION <- (ID<=2, LENGTH<=40, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=11]` | #2922 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #2924 `LOCATION <- (CLEAR-G<=12, ERECTED<=2, MATERIAL<=4, REL-L<=1, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=10]` | #2939, #2970 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 10 | #2966 `LOCATION <- (ERECTED<=5, LANES<=1.2, MATERIAL<=4, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=10]` | #2925, #2938, #2945, #2963, #2968 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 10 | #2931 `LOCATION <- (ERECTED<=0, LANES<=1.2, RIVER<=1) [RHS<=10]` | #2969 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #2940 `LOCATION <- (ID<=3, LENGTH<=120, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=10]` | #2946, #2965 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #2975 `LOCATION <- (ERECTED<=12, ID<=1, LANES<=1.2, MATERIAL<=4, RIVER<=1, SPAN<=5) [RHS<=10]` | #2958 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 9 | #2982 `LOCATION <- (ERECTED<=1, ID<=1, LANES<=1.2, MATERIAL<=4, REL-L<=12, RIVER<=1) [RHS<=9]` | #2991, #2992 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 8 | #3001 `LOCATION <- (LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=8]` | #3055, #3073, #3089, #3091 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 8 | #3043 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #3009, #3012, #3017, #3020, #3021, #3028, #3029, #3034, #3035, #3045, #3046, #3057, #3058, #3059, #3060, #3069, #3075, #3078, #3079, #3081, #3086, #3090 | condizione ridondante × 22 |
| RHS=LOCATION, soglia 8 | #3025 `LOCATION <- (CLEAR-G<=12, ERECTED<=3, ID<=1, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #3026, #3068 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #3056 `LOCATION <- (ID<=2, LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #3067, #3088 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3093 `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=100, PURPOSE<=6, RIVER<=12, TYPE<=4) [RHS<=7]` | #3138, #3150, #3177, #3183, #3199, #3223, #3229, #3309, #3313, #3317, #3330, #3349, #3357, #3371, #3374, #3392, #3412, #3430 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 7 | #3118 `LOCATION <- (ID<=1, LENGTH<=100, MATERIAL<=4, RIVER<=11, TYPE<=4) [RHS<=7]` | #3095, #3119, #3121, #3140, #3146, #3147, #3157, #3159, #3182, #3185, #3204, #3206, #3218, #3224, #3299, #3300, #3301, #3310, #3316, #3320, #3331, #3332, #3334, #3336, #3350, #3368, #3369, #3372, #3382, #3390, #3401, #3419, #3422, #3435, #3436, #3437 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=LOCATION, soglia 7 | #3134 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, REL-L<=1) [RHS<=7]` | #3101, #3128, #3130, #3136, #3180, #3248, #3249, #3251, #3252, #3253, #3353, #3359, #3360, #3379, #3411, #3413, #3421 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LOCATION, soglia 7 | #3375 `LOCATION <- (LENGTH<=30, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #3103, #3105, #3109, #3179, #3243, #3415 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 7 | #3104 `LOCATION <- (ID<=2, LENGTH<=20, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=7]` | #3148, #3212, #3217, #3265, #3286, #3314 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3117 `LOCATION <- (LENGTH<=40, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #3315, #3347, #3433 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #3236 `LOCATION <- (LENGTH<=100, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=7]` | #3135, #3189, #3219, #3237, #3277, #3278, #3312, #3416, #3417 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3142 `LOCATION <- (ERECTED<=11, LENGTH<=90, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=7]` | #3241, #3256, #3283 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3145 `LOCATION <- (ID<=2, LENGTH<=80, REL-L<=0, RIVER<=11, TYPE<=5) [RHS<=7]` | #3303 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3220 `LOCATION <- (CLEAR-G<=12, ID<=2, LENGTH<=40, REL-L<=0, RIVER<=1, TYPE<=6) [RHS<=7]` | #3221, #3275, #3302 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 7 | #3329 `LOCATION <- (CLEAR-G<=12, LENGTH<=10, REL-L<=0, TYPE<=6) [RHS<=7]` | #3282 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3318 `LOCATION <- (ID<=2, LENGTH<=40, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=7]` | #3426 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #3798 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #3450, #3462, #3468, #3469, #3519, #3539, #3613, #3659 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 6 | #3575 `LOCATION <- (LENGTH<=70, REL-L<=0, SPAN<=5, T-OR-D<=12, TYPE<=3) [RHS<=6]` | #3467, #3518, #3524, #3529, #3576, #3676, #3707, #3709, #3710, #3713, #3716, #3740, #3742, #3870, #3871 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #3565 `LOCATION <- (ERECTED<=7, LENGTH<=90, MATERIAL<=4, RIVER<=1, SPAN<=5) [RHS<=6]` | #3481, #3482, #3670 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 6 | #3484 `LOCATION <- (LENGTH<=50, PURPOSE<=6, REL-L<=1, SPAN<=3, T-OR-D<=12, TYPE<=3) [RHS<=6]` | #3501, #3502, #3530, #3532, #3533, #3546, #3547, #3549, #3559, #3560, #3562, #3569, #3577, #3585, #3586, #3587, #3588, #3589, #3616, #3632, #3633, #3634, #3635, #3662, #3664, #3674, #3688, #3691, #3692, #3704, #3711, #3712, #3718, #3719, #3728, #3731, #3732, #3733, #3743, #3757, #3760, #3767, #3792, #3793, #3794, #3795, #3806, #3821, #3822, #3823, #3824, #3838, #3840, #3841, #3844, #3849, #3850, #3852, #3853, #3854, #3858, #3864, #3884, #3885, #3886, #3887, #3892 | condizione ridondante × 58; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=LOCATION, soglia 6 | #3808 `LOCATION <- (CLEAR-G<=12, ID<=2, LENGTH<=100, REL-L<=0, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=6]` | #3509, #3810 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=LOCATION, soglia 6 | #3673 `LOCATION <- (CLEAR-G<=12, ERECTED<=8, LANES<=1.2, LENGTH<=120, REL-L<=0, TYPE<=6) [RHS<=6]` | #3512, #3803, #3815, #3817, #3818, #3879 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 6 | #3526 `LOCATION <- (ID<=2, LENGTH<=20, REL-L<=1, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=6]` | #3615, #3705, #3708 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 6 | #3528 `LOCATION <- (ID<=2, LENGTH<=80, REL-L<=0, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=6]` | #3744 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #3541 `LOCATION <- (CLEAR-G<=12, ERECTED<=2, ID<=1, MATERIAL<=4, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=4) [RHS<=6]` | #3542, #3799 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #3893 `LOCATION <- (LENGTH<=30, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=6]` | #3595, #3657, #3724 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 6 | #3605 `LOCATION <- (ERECTED<=1, ID<=1, LANES<=1.2, MATERIAL<=4, REL-L<=12, RIVER<=1, TYPE<=7) [RHS<=6]` | #3645, #3877, #3878 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 6 | #3706 `LOCATION <- (ID<=2, LENGTH<=80, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #3614, #3842 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 6 | #3739 `LOCATION <- (ID<=2, LENGTH<=80, REL-L<=0, RIVER<=1, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=6]` | #3807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #3988 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=5]` | #3904, #3911, #3912, #3917, #3941, #4048, #4049, #4050, #4053 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 5 | #3954 `LOCATION <- (CLEAR-G<=12, LENGTH<=10, REL-L<=0, TYPE<=5) [RHS<=5]` | #3913, #3915, #3943, #3945 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 5 | #3924 `LOCATION <- (CLEAR-G<=12, ERECTED<=12, ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=12, TYPE<=4) [RHS<=5]` | #3932 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #3930 `LOCATION <- (ERECTED<=0, ID<=1, RIVER<=1, SPAN<=5) [RHS<=5]` | #4002, #4042 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #4036 `LOCATION <- (CLEAR-G<=12, ERECTED<=2, ID<=1, MATERIAL<=4, PURPOSE<=6, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=4) [RHS<=5]` | #3984, #4037 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #4044 `LOCATION <- (LENGTH<=20, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=5]` | #4045, #4052, #4071 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #4211 `LOCATION <- (CLEAR-G<=12, ERECTED<=8, LANES<=1.2, LENGTH<=90, PURPOSE<=6, TYPE<=4) [RHS<=4]` | #4106, #4120, #4144, #4180, #4181, #4197, #4303 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 4 | #4169 `LOCATION <- (CLEAR-G<=12, LENGTH<=0, REL-L<=0, TYPE<=6) [RHS<=4]` | #4304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #4229 `LOCATION <- (ERECTED<=7, LENGTH<=90, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=4]` | #4309, #4318, #4320, #4322, #4330 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 3 | #4461 `LOCATION <- (LENGTH<=0, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=3]` | #4364, #4368, #4385, #4404, #4409, #4453, #4470, #4522 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 3 | #4412 `LOCATION <- (CLEAR-G<=12, LENGTH<=0, REL-L<=0, TYPE<=5) [RHS<=3]` | #4406, #4462, #4515, #4518, #4531 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=LOCATION, soglia 2 | #4642 `LOCATION <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4622, #4623, #4632, #4700, #4701, #4704, #4705 | condizione ridondante × 7 |
| RHS=PURPOSE, soglia 8 | #4843 `PURPOSE <- (SPAN<=12) [RHS<=8]` | #4838, #4839, #4840, #4844, #4845, #4847, #4848 | sbilanciata × 7 |
| RHS=PURPOSE, soglia 7 | #4946 `PURPOSE <- (ERECTED<=3, LANES<=1.2, LENGTH<=80) [RHS<=7]` | #4851, #4991 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #4866 `PURPOSE <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=7]` | #4852, #4934 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4854 `PURPOSE <- (LENGTH<=40, SPAN<=5, TYPE<=4) [RHS<=7]` | #4888 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4857 `PURPOSE <- (ERECTED<=0, ID<=1) [RHS<=7]` | #4869, #4907, #4980 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #4858 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, RIVER<=11, T-OR-D<=12) [RHS<=7]` | #4895, #4922, #4962 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5014 `PURPOSE <- (ERECTED<=6, LOCATION<=12, SPAN<=3) [RHS<=7]` | #4859, #4945, #4964, #5012 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #4903 `PURPOSE <- (ERECTED<=3, LOCATION<=12, T-OR-D<=12, TYPE<=7) [RHS<=7]` | #4861, #4967, #4985 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4863 `PURPOSE <- (ERECTED<=3, LENGTH<=120, SPAN<=5) [RHS<=7]` | #4865, #4906, #4981, #4989 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 7 | #5031 `PURPOSE <- (ERECTED<=3, LENGTH<=10) [RHS<=7]` | #4864, #4891, #4990, #5032 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4868 `PURPOSE <- (CLEAR-G<=12, LENGTH<=90, LOCATION<=0) [RHS<=7]` | #4871, #4883, #4884 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4872 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #4970 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4874 `PURPOSE <- (ERECTED<=4, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #4879, #4918 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4877 `PURPOSE <- (ERECTED<=3, ID<=1, RIVER<=11, T-OR-D<=12) [RHS<=7]` | #4936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4958 `PURPOSE <- (CLEAR-G<=12, ERECTED<=2, LOCATION<=12) [RHS<=7]` | #4880, #4927 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4881 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #4929, #5000 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #5030 `PURPOSE <- (ERECTED<=2, LENGTH<=80) [RHS<=7]` | #4885, #5004 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4889 `PURPOSE <- (ERECTED<=3, ID<=1, LENGTH<=120) [RHS<=7]` | #4986 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4987 `PURPOSE <- (ID<=1, LENGTH<=40, TYPE<=5) [RHS<=7]` | #4892, #5007 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5024 `PURPOSE <- (ERECTED<=6, RIVER<=11, SPAN<=3) [RHS<=7]` | #4893, #4961, #5010, #5023 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #4894 `PURPOSE <- (ERECTED<=12, RIVER<=11, SPAN<=12, TYPE<=5) [RHS<=7]` | #4965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4948 `PURPOSE <- (LENGTH<=20, LOCATION<=0) [RHS<=7]` | #4896 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4898 `PURPOSE <- (LENGTH<=40, LOCATION<=2, MATERIAL<=2) [RHS<=7]` | #4950 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4900 `PURPOSE <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=12, TYPE<=5) [RHS<=7]` | #4992 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4901 `PURPOSE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #4908, #5020 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4921 `PURPOSE <- (ERECTED<=4, RIVER<=11, T-OR-D<=12, TYPE<=5) [RHS<=7]` | #4902, #5003 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4909 `PURPOSE <- (ERECTED<=6, MATERIAL<=4, RIVER<=11, SPAN<=5) [RHS<=7]` | #5006 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4911 `PURPOSE <- (ERECTED<=3, MATERIAL<=4, RIVER<=11, SPAN<=12) [RHS<=7]` | #4963, #4998 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4960 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, LOCATION<=9) [RHS<=7]` | #4914, #4953, #4978 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4915 `PURPOSE <- (ERECTED<=2, RIVER<=11, TYPE<=7) [RHS<=7]` | #4925 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4920 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #4942 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4923 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #5009 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4926 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, ID<=1, LOCATION<=9) [RHS<=7]` | #4941, #4971 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4935 `PURPOSE <- (ERECTED<=4, ID<=1, RIVER<=11, SPAN<=5) [RHS<=7]` | #4937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4975 `PURPOSE <- (ERECTED<=2, LOCATION<=12, TYPE<=7) [RHS<=7]` | #4940 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4976 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #4952 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4979 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #4972, #4973, #5008 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #4994 `PURPOSE <- (ERECTED<=4, ID<=1, LOCATION<=12, SPAN<=5) [RHS<=7]` | #4995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5029 `PURPOSE <- (ERECTED<=1, LENGTH<=120) [RHS<=7]` | #4996 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #5041 `PURPOSE <- (ERECTED<=1, ID<=1, LOCATION<=4, REL-L<=0, RIVER<=12) [RHS<=6]` | #5039, #5051, #5052, #5055, #5066 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 4 | #5080 `PURPOSE <- (ERECTED<=1, LOCATION<=2, REL-L<=0, T-OR-D<=12) [RHS<=4]` | #5075, #5078, #5079, #5081, #5082, #5085, #5086, #5087, #5096, #5098, #5102, #5103 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #5326 `PURPOSE <- (LANES<=1.2, LENGTH<=20, LOCATION<=4, MATERIAL<=2) [RHS<=0]` | #5109, #5262, #5280, #5361, #5362, #5363, #5377, #5378, #5417, #5418, #5485, #5486, #5573, #5731, #5732, #5745, #5746, #5759, #5803 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #5113 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=120, LOCATION<=4) [RHS<=0]` | #5189, #5243, #5376, #5430, #5488, #5490, #5572, #5633, #5681 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5535 `PURPOSE <- (ERECTED<=1, LOCATION<=4, REL-L<=0, TYPE<=4) [RHS<=0]` | #5121, #5139, #5186, #5192, #5201, #5257, #5294, #5301, #5340, #5342, #5464, #5465, #5512, #5513, #5536, #5554, #5556, #5559, #5570, #5571, #5619, #5620, #5690, #5704, #5721, #5736, #5760, #5796, #5798, #5841, #5842 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5793 `PURPOSE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=70, LOCATION<=3) [RHS<=0]` | #5124, #5834 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=PURPOSE, soglia 0 | #5791 `PURPOSE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=20, LOCATION<=4) [RHS<=0]` | #5125, #5531, #5532, #5733, #5747, #5785, #5837 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5400 `PURPOSE <- (LANES<=1.2, LENGTH<=80, LOCATION<=0) [RHS<=0]` | #5126, #5263, #5330, #5401, #5794, #5833, #5838 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5130 `PURPOSE <- (LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=0]` | #5520 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5829 `PURPOSE <- (ERECTED<=0, LENGTH<=120) [RHS<=0]` | #5133, #5154, #5402, #5468, #5739 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 0 | #5387 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=9, T-OR-D<=12) [RHS<=0]` | #5164, #5689, #5738 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #5256 `PURPOSE <- (CLEAR-G<=12, LANES<=0.9, LOCATION<=0, REL-L<=12) [RHS<=0]` | #5313, #5552 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5328 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #5261 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #5278 `PURPOSE <- (LANES<=0.9, LENGTH<=20, REL-L<=0, T-OR-D<=12, TYPE<=7) [RHS<=0]` | #5283, #5303, #5508, #5767 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #5780 `PURPOSE <- (ID<=1, LENGTH<=20, REL-L<=0, TYPE<=5) [RHS<=0]` | #5285, #5286, #5594, #5643, #5662, #5680 | condizione ridondante × 6 |
| RHS=PURPOSE, soglia 0 | #5379 `PURPOSE <- (LANES<=0.9, LOCATION<=0, REL-L<=12, TYPE<=7) [RHS<=0]` | #5562, #5787 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5670 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, SPAN<=5, TYPE<=7) [RHS<=0]` | #5753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5682 `PURPOSE <- (ERECTED<=8, LANES<=0.9, LENGTH<=120, LOCATION<=5, RIVER<=11) [RHS<=0]` | #5831 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 100 | #5846 `LENGTH <- (ID<=1, LOCATION<=0, REL-L<=0, SPAN<=12, TYPE<=4) [RHS<=100]` | #5844, #5845, #5847 | condizione ridondante × 3 |
| RHS=LENGTH, soglia 50 | #5903 `LENGTH <- (ID<=1, LOCATION<=0, PURPOSE<=7, REL-L<=0, TYPE<=5) [RHS<=50]` | #5897, #5899, #5900, #5901, #5902, #5904, #5905, #5906, #5907, #5908, #5909, #5910, #5911, #5912, #5913 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 0 | #6007 `LENGTH <- (ID<=1, LANES<=0.9, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #6016, #6017, #6018, #6025, #6027, #6045, #6053, #6062, #6063, #6068, #6072, #6073, #6083, #6085, #6092, #6093, #6108, #6132, #6135, #6136, #6150, #6169 | condizione ridondante × 22 |
| RHS=LANES, soglia 1 | #6171 `LANES <- (ERECTED<=11, LENGTH<=20, SPAN<=5) [RHS<=1]` | #6326, #6478 | condizione ridondante × 2 |
| RHS=LANES, soglia 1 | #6232 `LANES <- (ERECTED<=11, LENGTH<=20, LOCATION<=7) [RHS<=1]` | #6172, #6179, #6180, #6181, #6196, #6198, #6201, #6211, #6214, #6215, #6216, #6233, #6236, #6246, #6247, #6248, #6276, #6277, #6278, #6283, #6284, #6312, #6339, #6350, #6372, #6374, #6411, #6413, #6470, #6473, #6502 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 1 | #6173 `LANES <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=20, RIVER<=11) [RHS<=1]` | #6219, #6299 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #6177 `LANES <- (ERECTED<=7, LENGTH<=30, MATERIAL<=4, SPAN<=5) [RHS<=1]` | #6200, #6285, #6327, #6394, #6418, #6523 | condizione ridondante × 6 |
| RHS=LANES, soglia 1 | #6316 `LANES <- (ERECTED<=12, LENGTH<=80, LOCATION<=4, RIVER<=12, TYPE<=6) [RHS<=1]` | #6183, #6186, #6292, #6317, #6425, #6443, #6472, #6496, #6526 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6231 `LANES <- (ERECTED<=9, LENGTH<=40, LOCATION<=6) [RHS<=1]` | #6184, #6191, #6192, #6193, #6197, #6204, #6205, #6206, #6207, #6222, #6228, #6229, #6234, #6235, #6239, #6240, #6249, #6250, #6251, #6252, #6253, #6254, #6260, #6272, #6275, #6281, #6282, #6293, #6311, #6315, #6318, #6345, #6348, #6353, #6357, #6361, #6391, #6393, #6403, #6419, #6439, #6444, #6455, #6456, #6457, #6458, #6459, #6461, #6462, #6463, #6464, #6466, #6467, #6468, #6469, #6475, #6486, #6487, #6488, #6501, #6509, #6510, #6511, #6512, #6513, #6514, #6515, #6527 | condizione ridondante × 63; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 1 | #6528 `LANES <- (ERECTED<=11, LENGTH<=80, LOCATION<=12, MATERIAL<=4, SPAN<=5) [RHS<=1]` | #6185, #6287, #6351, #6360, #6481, #6490 | condizione ridondante × 6 |
| RHS=LANES, soglia 1 | #6441 `LANES <- (CLEAR-G<=12, ERECTED<=5, LOCATION<=1, REL-L<=0, SPAN<=12, T-OR-D<=12) [RHS<=1]` | #6189, #6190, #6416, #6453, #6484 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6499 `LANES <- (ERECTED<=12, LOCATION<=0, T-OR-D<=12) [RHS<=1]` | #6194 | condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #6230 `LANES <- (ERECTED<=12, LENGTH<=110, LOCATION<=1) [RHS<=1]` | #6195, #6217, #6227, #6238, #6280, #6460 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6209 `LANES <- (ID<=1, LENGTH<=0, LOCATION<=12, MATERIAL<=4) [RHS<=1]` | #6202, #6210, #6212, #6262, #6325, #6346, #6386, #6420, #6474, #6500 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 1 | #6306 `LANES <- (ID<=1, LENGTH<=110, LOCATION<=2, SPAN<=5, T-OR-D<=12) [RHS<=1]` | #6213, #6259, #6271, #6290, #6300, #6301, #6302, #6303, #6304, #6307, #6309, #6310, #6337, #6338, #6340, #6349, #6354, #6358, #6363, #6364, #6365, #6367, #6368, #6405, #6520 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LANES, soglia 1 | #6220 `LANES <- (CLEAR-G<=12, ERECTED<=4, LENGTH<=70, LOCATION<=10) [RHS<=1]` | #6298, #6494 | condizione ridondante × 2 |
| RHS=LANES, soglia 1 | #6221 `LANES <- (CLEAR-G<=12, ERECTED<=5, LENGTH<=30, LOCATION<=12) [RHS<=1]` | #6493 | condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #6525 `LANES <- (ID<=1, LENGTH<=0, LOCATION<=7) [RHS<=1]` | #6261, #6273, #6288, #6323, #6341, #6465 | condizione ridondante × 6 |
| RHS=LANES, soglia 1 | #6321 `LANES <- (ERECTED<=11, LENGTH<=10, REL-L<=0) [RHS<=1]` | #6264, #6265, #6362 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6289 `LANES <- (ID<=1, LENGTH<=40, LOCATION<=4, TYPE<=7) [RHS<=1]` | #6286, #6322, #6385, #6436, #6479 | condizione ridondante × 5 |
| RHS=LANES, soglia 1 | #6305 `LANES <- (ID<=1, LENGTH<=120, LOCATION<=1, SPAN<=5, T-OR-D<=12) [RHS<=1]` | #6359, #6366, #6404, #6507 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #6308 `LANES <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=10, REL-L<=0) [RHS<=1]` | #6505 | condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #6489 `LANES <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=120, LOCATION<=8, MATERIAL<=4, SPAN<=5) [RHS<=1]` | #6333, #6480, #6482, #6491 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6356 `LANES <- (ERECTED<=11, LENGTH<=20, RIVER<=11) [RHS<=1]` | #6343, #6344, #6347, #6373, #6395, #6412, #6414, #6471, #6476, #6503, #6524 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6442 `LANES <- (CLEAR-G<=12, ID<=1, LOCATION<=1, REL-L<=0, SPAN<=5, T-OR-D<=12) [RHS<=1]` | #6352 | condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #6406 `LANES <- (CLEAR-G<=12, ID<=1, LENGTH<=70, LOCATION<=4, T-OR-D<=12) [RHS<=1]` | #6355, #6426, #6427 | condizione ridondante × 3 |
| RHS=LANES, soglia 1 | #6435 `LANES <- (CLEAR-G<=12, ERECTED<=12, ID<=3, LENGTH<=70, LOCATION<=11, MATERIAL<=4) [RHS<=1]` | #6492 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6517 `LANES <- (ID<=1, LOCATION<=0, REL-L<=1, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #6495, #6504 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #7143 `LANES <- (ERECTED<=3, LENGTH<=10) [RHS<=0]` | #6529, #6530, #6557, #6558, #6583, #6585, #6595, #6599, #6602, #6603, #6604, #6605, #6618, #6621, #6623, #6627, #6682, #6691, #6703, #6730, #6784, #6795, #6819, #6832, #6875, #6890, #6892, #6915, #6917, #6920, #6921, #6923, #6989, #7046, #7055, #7104, #7106, #7137, #7138, #7139, #7157, #7177, #7202, #7209, #7220, #7223, #7248, #7258, #7260, #7266, #7307, #7339, #7353, #7367, #7374, #7393, #7449, #7466, #7493, #7494, #7548, #7549, #7550, #7551, #7552, #7558, #7563, #7567, #7571, #7606, #7607, #7648, #7650, #7651 | condizione ridondante × 74 |
| RHS=LANES, soglia 0 | #7495 `LANES <- (ERECTED<=2, LENGTH<=30, T-OR-D<=12) [RHS<=0]` | #6531, #6538, #6539, #6540, #6559, #6584, #6655, #6657, #6709, #6718, #6739, #6741, #6743, #6745, #6747, #6751, #6825, #6861, #6870, #6874, #6877, #6879, #6881, #6886, #6888, #6906, #6909, #6956, #6960, #7016, #7018, #7065, #7067, #7069, #7071, #7092, #7094, #7096, #7100, #7102, #7141, #7172, #7198, #7203, #7310, #7342, #7411, #7471, #7526, #7555, #7560, #7566, #7570, #7588, #7598, #7601, #7641, #7662 | condizione ridondante × 58 |
| RHS=LANES, soglia 0 | #6543 `LANES <- (ERECTED<=6, LENGTH<=20, SPAN<=5) [RHS<=0]` | #6592, #6809, #7061, #7132, #7134, #7302, #7417, #7691 | condizione ridondante × 8 |
| RHS=LANES, soglia 0 | #6544 `LANES <- (ERECTED<=0, LENGTH<=120, SPAN<=3) [RHS<=0]` | #6545, #6566, #6587, #6588, #6589, #6610, #6680, #6685, #6688, #6715, #6738, #6779, #6834, #6844, #6949, #6951, #6993, #6995, #6997, #7013, #7020, #7056, #7088, #7113, #7129, #7175, #7265, #7349, #7380, #7585, #7687 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #6546 `LANES <- (ERECTED<=5, LENGTH<=30, SPAN<=5) [RHS<=0]` | #6553, #6568, #6586, #6608, #6620, #6624, #6643, #6646, #6656, #6671, #6673, #6677, #6681, #6684, #6687, #6690, #6716, #6719, #6721, #6722, #6731, #6740, #6742, #6744, #6746, #6748, #6762, #6782, #6786, #6787, #6788, #6789, #6790, #6793, #6796, #6799, #6800, #6818, #6833, #6866, #6873, #6876, #6878, #6880, #6882, #6887, #6895, #6907, #6934, #6936, #6957, #6962, #6983, #6985, #6986, #7076, #7093, #7095, #7099, #7101, #7103, #7145, #7158, #7159, #7178, #7201, #7240, #7290, #7311, #7324, #7341, #7364, #7392, #7470, #7474, #7498, #7509, #7520, #7541, #7543, #7546, #7559, #7561, #7569, #7572, #7589, #7600, #7640, #7646, #7669, #7671, #7672, #7673, #7675, #7676, #7677, #7721, #7725, #7728 | condizione ridondante × 94; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 0 | #6883 `LANES <- (ERECTED<=12, LENGTH<=40, LOCATION<=6, PURPOSE<=6) [RHS<=0]` | #6554, #6555, #6556, #6567, #6569, #6577, #6578, #6601, #6612, #6625, #6641, #6644, #6645, #6647, #6654, #6761, #6763, #6815, #6848, #6852, #6853, #6854, #6860, #6862, #6863, #6944, #6958, #6981, #7000, #7006, #7008, #7010, #7041, #7057, #7097, #7098, #7155, #7156, #7165, #7226, #7278, #7326, #7358, #7363, #7365, #7366, #7397, #7399, #7401, #7403, #7451, #7453, #7454, #7472, #7477, #7501, #7519, #7562, #7616, #7617, #7618, #7713, #7719, #7727 | condizione ridondante × 64 |
| RHS=LANES, soglia 0 | #6597 `LANES <- (CLEAR-G<=12, ERECTED<=7, LENGTH<=70, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=0]` | #6560, #6598, #6970, #6971, #6972, #6973, #6975, #7064, #7166, #7167, #7168, #7237, #7299, #7314, #7315 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #6774 `LANES <- (ID<=1, LENGTH<=100, LOCATION<=3, PURPOSE<=6, T-OR-D<=12) [RHS<=0]` | #6561, #6632, #6710, #6711, #6713, #6752, #6776, #6937, #6938, #6940, #6979, #6980, #7108, #7110, #7111, #7170, #7284, #7286, #7297, #7298, #7333, #7334, #7337, #7604, #7605, #7625, #7626, #7627, #7635, #7636, #7637 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #7706 `LANES <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=0]` | #6570, #6669, #6712, #7235, #7238, #7243, #7244, #7245, #7344, #7373, #7410, #7412, #7438, #7487, #7599 | condizione ridondante × 15 |
| RHS=LANES, soglia 0 | #6591 `LANES <- (ERECTED<=6, LENGTH<=30, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #6594, #6698, #6707, #6708, #6910, #7063, #7133, #7228, #7230, #7301, #7390, #7581 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #7450 `LANES <- (ERECTED<=5, LENGTH<=30, TYPE<=5) [RHS<=0]` | #6593, #6642, #6670, #6672, #6674, #6678, #6683, #6686, #6689, #6706, #6758, #6831, #6905, #6908, #6955, #6959, #6982, #6984, #6987, #6990, #7007, #7009, #7012, #7015, #7017, #7038, #7044, #7062, #7066, #7068, #7070, #7135, #7136, #7147, #7197, #7229, #7268, #7294, #7303, #7323, #7361, #7496, #7508, #7511, #7545, #7575, #7638, #7643, #7663 | condizione ridondante × 49 |
| RHS=LANES, soglia 0 | #6729 `LANES <- (ID<=1, LENGTH<=0, LOCATION<=12, MATERIAL<=2) [RHS<=0]` | #6596, #6600, #6617, #6619, #6622, #6626, #6663, #6736, #6757, #6824, #6947, #7039, #7054, #7112, #7621 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #7169 `LANES <- (CLEAR-G<=12, ID<=1, LENGTH<=70, LOCATION<=4, PURPOSE<=7, T-OR-D<=12) [RHS<=0]` | #6609 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #6871 `LANES <- (ERECTED<=11, LENGTH<=20, LOCATION<=12, PURPOSE<=7) [RHS<=0]` | #6636, #6702, #6704, #6823, #6884, #6891, #6904, #6961, #7024, #7058, #7105, #7107, #7140, #7329, #7355, #7426, #7467, #7557, #7608 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #7328 `LANES <- (CLEAR-G<=12, ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, T-OR-D<=12) [RHS<=0]` | #6637, #6638, #6998 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #6648 `LANES <- (ERECTED<=11, LENGTH<=10, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #6662, #7475 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #6753 `LANES <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=120, LOCATION<=3) [RHS<=0]` | #6653, #6717, #6759, #6885, #6913, #6933, #7036, #7174, #7200, #7360, #7452, #7573, #7596, #7609, #7642, #7722, #7723 | condizione ridondante × 17 |
| RHS=LANES, soglia 0 | #7142 `LANES <- (ERECTED<=1, LENGTH<=30) [RHS<=0]` | #6692, #6725, #6777, #6785, #6792, #6797, #6798, #6843, #6845, #6872, #6946, #6950, #6952, #6994, #6996, #7011, #7014, #7021, #7084, #7128, #7176, #7179, #7283, #7340, #7350, #7389, #7448, #7512, #7540, #7542, #7584, #7586, #7622, #7647, #7659, #7674, #7681, #7682, #7683, #7684, #7729, #7730, #7731 | condizione ridondante × 43 |
| RHS=LANES, soglia 0 | #7513 `LANES <- (CLEAR-G<=12, ERECTED<=3, LOCATION<=1, REL-L<=0, SPAN<=12, T-OR-D<=12) [RHS<=0]` | #6694, #6867, #7381, #7384, #7407, #7431, #7529, #7590 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #6714 `LANES <- (CLEAR-G<=12, ERECTED<=1, ID<=1, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #7161, #7162, #7246, #7443 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #6737 `LANES <- (ID<=1, LENGTH<=0, TYPE<=5) [RHS<=0]` | #6726, #6735, #6911, #6912, #7574 | condizione ridondante × 5 |
| RHS=LANES, soglia 0 | #6755 `LANES <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=30, LOCATION<=12) [RHS<=0]` | #6756, #6978, #7117 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #6760 `LANES <- (ERECTED<=12, LENGTH<=90, LOCATION<=11, MATERIAL<=4, RIVER<=12, TYPE<=4) [RHS<=0]` | #6838, #6842, #7042, #7362, #7413, #7610, #7611 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #7414 `LANES <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=120, LOCATION<=6, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #6770, #6771 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #7425 `LANES <- (ERECTED<=3, ID<=1, LENGTH<=30, T-OR-D<=12) [RHS<=0]` | #6772, #6836, #6922, #7059, #7123, #7247 | condizione ridondante × 6 |
| RHS=LANES, soglia 0 | #6775 `LANES <- (ID<=1, LENGTH<=120, LOCATION<=1, PURPOSE<=6, T-OR-D<=12) [RHS<=0]` | #6939, #7083, #7109, #7151, #7171, #7193, #7210, #7285 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #6948 `LANES <- (ERECTED<=7, LENGTH<=30, MATERIAL<=2, RIVER<=11) [RHS<=0]` | #6801, #6846, #6894, #6914, #6935, #7037, #7043, #7144, #7173, #7199, #7204, #7289, #7295, #7322, #7391, #7469, #7473, #7503, #7510, #7544, #7547, #7587, #7597, #7639, #7645, #7720, #7724, #7726 | condizione ridondante × 28 |
| RHS=LANES, soglia 0 | #7034 `LANES <- (ERECTED<=12, LOCATION<=0, PURPOSE<=5) [RHS<=0]` | #6829, #7327, #7465, #7712 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #6932 `LANES <- (ERECTED<=12, LENGTH<=110, LOCATION<=12, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #6851, #6902, #7040, #7308 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #6893 `LANES <- (LENGTH<=0, PURPOSE<=6, SPAN<=3, TYPE<=6) [RHS<=0]` | #6953, #7025 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #7150 `LANES <- (CLEAR-G<=12, ERECTED<=1, LOCATION<=12, MATERIAL<=4, REL-L<=0, SPAN<=5, T-OR-D<=12) [RHS<=0]` | #7004, #7383, #7531, #7532, #7534 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #7087 `LANES <- (ERECTED<=12, LENGTH<=20, SPAN<=5, TYPE<=5) [RHS<=0]` | #7045, #7164, #7219, #7221, #7257, #7259, #7261, #7269, #7313, #7352, #7354, #7424, #7468 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #7447 `LANES <- (ERECTED<=7, LENGTH<=20, TYPE<=5) [RHS<=0]` | #7053, #7463, #7497, #7556, #7565, #7649, #7678 | condizione ridondante × 7 |
| RHS=LANES, soglia 0 | #7120 `LANES <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=10, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #7224 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #7492 `LANES <- (ID<=1, LENGTH<=0, LOCATION<=7, PURPOSE<=7) [RHS<=0]` | #7146, #7208, #7343 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #7180 `LANES <- (CLEAR-G<=12, ERECTED<=9, LENGTH<=90, LOCATION<=6, TYPE<=5) [RHS<=0]` | #7181, #7182, #7183, #7236, #7239, #7288, #7439, #7440, #7441, #7602, #7703, #7705 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 6 |
| RHS=LANES, soglia 0 | #7293 `LANES <- (CLEAR-G<=12, LENGTH<=0, LOCATION<=11, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #7222, #7576 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #7296 `LANES <- (CLEAR-G<=12, LENGTH<=80, LOCATION<=1, PURPOSE<=6, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #7583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #7461 `LANES <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=20, PURPOSE<=7, RIVER<=11) [RHS<=0]` | #7704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7733 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #7732, #7823, #7831, #7904, #7973, #8221, #8310, #8334, #8345 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7734 `CLEAR-G <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #7970, #8186 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #8062 `CLEAR-G <- (LENGTH<=70, LOCATION<=1, REL-L<=0) [RHS<=0]` | #7736, #7738, #7772, #7796, #7848, #7852, #8009, #8063, #8076, #8078, #8079, #8085, #8086, #8087, #8088, #8111, #8113, #8114, #8247, #8250, #8265, #8266, #8272, #8273, #8303, #8397 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #7742 `CLEAR-G <- (ERECTED<=12, LENGTH<=70, MATERIAL<=4, RIVER<=12, TYPE<=5) [RHS<=0]` | #7794, #8054 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #7878 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #7769, #7908, #7912, #8047, #8056, #8057, #8084, #8162, #8166, #8174, #8226, #8227, #8309, #8396 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7906 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #7770, #7780, #7801, #7824, #7864, #7974, #8046, #8075, #8271, #8349, #8387 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7905 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #7771, #7863, #8010, #8045, #8074, #8274, #8350, #8351 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7777 `CLEAR-G <- (LENGTH<=20, RIVER<=11, SPAN<=3, T-OR-D<=12, TYPE<=7) [RHS<=0]` | #8071, #8145, #8236 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7964 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=12) [RHS<=0]` | #7778, #7787, #7965, #8296, #8352, #8380 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #7996 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #7786, #7938, #7971, #8008, #8033, #8129, #8148, #8187, #8207, #8208, #8211, #8212, #8348 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #7791 `CLEAR-G <- (LENGTH<=50, LOCATION<=12, REL-L<=0, T-OR-D<=12, TYPE<=7) [RHS<=0]` | #7830, #8220, #8258 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8095 `CLEAR-G <- (ERECTED<=7, LENGTH<=30, TYPE<=6) [RHS<=0]` | #7795, #7856, #8128, #8146, #8413 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #7846 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | #7798, #7865, #8028, #8048, #8049 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #7874 `CLEAR-G <- (ID<=1, LENGTH<=70, RIVER<=1, SPAN<=5, T-OR-D<=12) [RHS<=0]` | #7907, #8257, #8414 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #7895 `CLEAR-G <- (LENGTH<=40, MATERIAL<=4, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=0]` | #7921 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7962 `CLEAR-G <- (LENGTH<=40, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=0]` | #8406 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8072 `CLEAR-G <- (LENGTH<=40, LOCATION<=1, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=0]` | #8073, #8132, #8133, #8144, #8235, #8340, #8354, #8376, #8378 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #8177 `CLEAR-G <- (LENGTH<=40, LOCATION<=12, MATERIAL<=4, PURPOSE<=6, T-OR-D<=12) [RHS<=0]` | #8383 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8355 `CLEAR-G <- (LENGTH<=20, LOCATION<=2, PURPOSE<=6, T-OR-D<=12, TYPE<=7) [RHS<=0]` | #8339, #8377, #8379 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8434 `T-OR-D <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8435 `T-OR-D <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #8481, #8559 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8470 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=4, PURPOSE<=6, SPAN<=12, TYPE<=5) [RHS<=0]` | #8436, #8442, #8586, #8751, #8892 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8824 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=12, REL-L<=0, SPAN<=3, TYPE<=4) [RHS<=0]` | #8437, #8479, #8687, #9004 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8454 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=4, PURPOSE<=6, REL-L<=12, TYPE<=5) [RHS<=0]` | #8438, #8455, #8456, #8477, #8497, #8595, #8596, #8684, #8791, #8814, #8845, #8846, #8973, #8993, #8994, #9040 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #8440 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=11, SPAN<=5) [RHS<=0]` | #8628, #8668, #8735, #9020 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8441 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #9086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8620 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=3, PURPOSE<=5, REL-L<=1) [RHS<=0]` | #8443, #8539, #8588, #8750, #8891, #9032 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #8444 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #9063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8711 `T-OR-D <- (ERECTED<=2, LANES<=1.2, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8445, #8446, #8712, #8713, #8888 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #9091 `T-OR-D <- (ERECTED<=12, LENGTH<=10) [RHS<=0]` | #8447, #8488, #8496, #8566, #8635, #8636, #8781, #8796, #9035, #9049 | condizione ridondante × 10 |
| RHS=T-OR-D, soglia 0 | #8457 `T-OR-D <- (LANES<=1.2, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #8449, #8710, #8754, #8859, #9014 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8524 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #8450, #8452, #8453, #8505, #8654, #8690, #8839, #8841, #8852, #8989, #9061, #9081 | condizione ridondante × 12 |
| RHS=T-OR-D, soglia 0 | #8451 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #8655, #8689, #8790, #8842, #8990, #9043, #9060 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8786 `T-OR-D <- (ERECTED<=2, LOCATION<=4, REL-L<=1, TYPE<=5) [RHS<=0]` | #8459, #8491, #8520, #8691, #8788, #8811, #8983 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9008 `T-OR-D <- (ERECTED<=4, LENGTH<=80, REL-L<=1) [RHS<=0]` | #8460, #8461, #8465, #8466, #8507, #8567, #8576, #8581, #8675, #8764, #8807, #8809, #8810, #8833, #8851, #8950, #9009, #9010, #9029 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8574 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=10, TYPE<=5) [RHS<=0]` | #8462, #8463, #8577, #8633, #8674, #8715, #8727, #8762, #8937, #8941, #8951, #9005 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #8555 `T-OR-D <- (ERECTED<=5, LENGTH<=120, LOCATION<=12, REL-L<=1) [RHS<=0]` | #8464, #8506, #8556, #8568, #8575, #8580, #8763, #8808, #8832, #8850, #9016 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #8669 `T-OR-D <- (ERECTED<=9, LENGTH<=120, REL-L<=0, RIVER<=11) [RHS<=0]` | #8468, #8629, #8816, #9021 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8649 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=1) [RHS<=0]` | #8469, #8480, #8489, #8490, #8557, #8560, #8564, #8589, #8686, #8693, #8812, #8818, #8836, #8934, #8977, #9018, #9046, #9047, #9048 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8471 `T-OR-D <- (ERECTED<=2, LOCATION<=4, PURPOSE<=6, REL-L<=1, SPAN<=12) [RHS<=0]` | #8472, #8473, #8498, #8619, #8621, #8734, #8752, #8834 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8688 `T-OR-D <- (ERECTED<=12, ID<=1, LANES<=1.2, LOCATION<=3, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8478, #8683, #8894 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #9102 `T-OR-D <- (ERECTED<=2, LANES<=1.2, LOCATION<=4, REL-L<=1, TYPE<=5) [RHS<=0]` | #8482, #8664, #8666 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8584 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=10, RIVER<=12, TYPE<=5) [RHS<=0]` | #8483, #8881, #8902, #9074 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8739 `T-OR-D <- (LANES<=1.2, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #8487, #8523, #8694, #8767, #8769, #8827, #8918 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8494 `T-OR-D <- (CLEAR-G<=12, LENGTH<=40, LOCATION<=11, TYPE<=5) [RHS<=0]` | #8495, #8594 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8542 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=6, SPAN<=12) [RHS<=0]` | #8499, #8582, #8901 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8997 `T-OR-D <- (ERECTED<=3, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #8500, #8544, #8618 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8677 `T-OR-D <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=120, LOCATION<=12) [RHS<=0]` | #8502, #8529, #8682, #8992 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8608 `T-OR-D <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #8503, #8513, #8548, #8680, #8916, #8932, #8945, #8946, #9059, #9077 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8516 `T-OR-D <- (CLEAR-G<=12, ERECTED<=2, LANES<=1.2, LOCATION<=2, REL-L<=12) [RHS<=0]` | #8528, #8957 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8571 `T-OR-D <- (ERECTED<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #8521, #8558, #8563, #8617, #8659, #8787, #8825, #8870, #8962, #9036, #9069 | condizione ridondante × 11 |
| RHS=T-OR-D, soglia 0 | #8744 `T-OR-D <- (CLEAR-G<=12, ERECTED<=0, LANES<=1.2, LOCATION<=4, TYPE<=6) [RHS<=0]` | #8525, #8913 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8526 `T-OR-D <- (CLEAR-G<=12, ERECTED<=3, LANES<=1.2, LOCATION<=2, SPAN<=5) [RHS<=0]` | #8958 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8537 `T-OR-D <- (CLEAR-G<=12, ERECTED<=2, LANES<=1.2, LOCATION<=1) [RHS<=0]` | #8527, #8714, #8911 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8530 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, RIVER<=11) [RHS<=0]` | #8600 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8538 `T-OR-D <- (LENGTH<=10, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #8532, #8638, #8685, #8731, #8736, #8800, #8854, #8931, #8954 | condizione ridondante × 9 |
| RHS=T-OR-D, soglia 0 | #8535 `T-OR-D <- (ERECTED<=11, LENGTH<=30, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #8550, #8673, #8828, #8980, #8981, #9094, #9095 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8545 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #8547, #8623, #8831, #8863, #8868 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8643 `T-OR-D <- (ERECTED<=9, LANES<=1.2, LENGTH<=120, REL-L<=1) [RHS<=0]` | #8553, #8966 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8561 `T-OR-D <- (CLEAR-G<=12, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #8947 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8612 `T-OR-D <- (ERECTED<=7, LENGTH<=120, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=0]` | #8573, #8613, #8774, #9023, #9024, #9092, #9093, #9096, #9097 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8647 `T-OR-D <- (ERECTED<=0, ID<=1, LOCATION<=4) [RHS<=0]` | #8587, #8624, #8660, #8760, #8772, #8823, #8837, #8886, #8984, #8995, #9015, #9026, #9031, #9067, #9068 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9039 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=2, SPAN<=12) [RHS<=0]` | #8590, #8658, #8692, #8813, #8848, #8935, #9002, #9012 | condizione ridondante × 8 |
| RHS=T-OR-D, soglia 0 | #8961 `T-OR-D <- (ERECTED<=2, LOCATION<=3, SPAN<=12, TYPE<=5) [RHS<=0]` | #8591 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8622 `T-OR-D <- (ERECTED<=4, ID<=2, LOCATION<=3, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #8753, #8893, #9057 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8630 `T-OR-D <- (ERECTED<=9, ID<=1, LENGTH<=50, REL-L<=1, RIVER<=12) [RHS<=0]` | #8632 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8671 `T-OR-D <- (ERECTED<=12, LENGTH<=50, REL-L<=1, RIVER<=11) [RHS<=0]` | #8631, #8634, #8700, #8716, #8878, #8978, #9022 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #9062 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=4) [RHS<=0]` | #8644 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8653 `T-OR-D <- (LENGTH<=0, TYPE<=4) [RHS<=0]` | #8908 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8920 `T-OR-D <- (LANES<=1.2, LENGTH<=120, REL-L<=1, TYPE<=4) [RHS<=0]` | #8657, #8914 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8782 `T-OR-D <- (ERECTED<=3, LENGTH<=120, TYPE<=5) [RHS<=0]` | #8662, #8733, #8922, #9007, #9080 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8670 `T-OR-D <- (ERECTED<=12, LENGTH<=70, REL-L<=0, RIVER<=12) [RHS<=0]` | #8672, #8697 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8943 `T-OR-D <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, LOCATION<=10, TYPE<=5) [RHS<=0]` | #8678 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8944 `T-OR-D <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, LOCATION<=12, TYPE<=5) [RHS<=0]` | #8679 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8975 `T-OR-D <- (ERECTED<=0, LOCATION<=3, TYPE<=5) [RHS<=0]` | #8728, #8759, #8900, #9025 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8729 `T-OR-D <- (ERECTED<=4, LOCATION<=1, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #8822, #8864, #8948, #9003, #9013, #9066 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #8740 `T-OR-D <- (CLEAR-G<=12, ID<=1, LENGTH<=10) [RHS<=0]` | #8987 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8771 `T-OR-D <- (LANES<=1.2, LENGTH<=10, RIVER<=12, TYPE<=5) [RHS<=0]` | #8988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8939 `T-OR-D <- (ERECTED<=12, LENGTH<=120, RIVER<=1, TYPE<=5) [RHS<=0]` | #8773, #8775, #8940, #8949, #8953 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8783 `T-OR-D <- (ERECTED<=12, LENGTH<=20, TYPE<=4) [RHS<=0]` | #8784, #8938 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #9037 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=2, SPAN<=5) [RHS<=0]` | #8838, #8912, #8985 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8840 `T-OR-D <- (ID<=2, LENGTH<=30, RIVER<=12, TYPE<=4) [RHS<=0]` | #8857, #9051 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8856 `T-OR-D <- (ERECTED<=9, LANES<=1.2, LENGTH<=120, TYPE<=4) [RHS<=0]` | #8858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8959 `T-OR-D <- (ERECTED<=3, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #8865, #8960 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9089 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=12, SPAN<=5) [RHS<=0]` | #8866 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8879 `T-OR-D <- (ID<=1, LENGTH<=40, REL-L<=1, RIVER<=11) [RHS<=0]` | #8955, #9011 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8883 `T-OR-D <- (ERECTED<=12, LANES<=1.2, LENGTH<=120, LOCATION<=12, REL-L<=1) [RHS<=0]` | #8910, #8965 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8884 `T-OR-D <- (ERECTED<=3, LANES<=1.2, LOCATION<=12, SPAN<=5, TYPE<=4) [RHS<=0]` | #9076 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9084 `T-OR-D <- (CLEAR-G<=12, LENGTH<=10, TYPE<=5) [RHS<=0]` | #8919 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8956 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #9045 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #9083 `T-OR-D <- (CLEAR-G<=12, LENGTH<=20, TYPE<=4) [RHS<=0]` | #9044 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #9107 `MATERIAL <- (T-OR-D<=12) [RHS<=5]` | #9108, #9111 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9360 `MATERIAL <- (ERECTED<=12, ID<=1, LENGTH<=110, LOCATION<=10) [RHS<=3]` | #9126, #9157, #9162, #9333, #9344, #9352, #9396, #9441, #9477, #9541 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 3 | #9127 `MATERIAL <- (ID<=1, LENGTH<=30, RIVER<=11, SPAN<=5) [RHS<=3]` | #9129, #9168, #9206, #9283, #9284, #9316, #9322, #9351, #9357, #9414, #9415, #9417, #9418, #9443, #9485, #9500, #9528, #9529, #9531, #9532, #9533 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=MATERIAL, soglia 3 | #9133 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=1) [RHS<=3]` | #9194, #9213, #9216, #9318, #9475 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #9134 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=8) [RHS<=3]` | #9142, #9163, #9317 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #9217 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #9141, #9159, #9208, #9218, #9237, #9254, #9423, #9424, #9425, #9442, #9459, #9492, #9493 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9277 `MATERIAL <- (ERECTED<=4, LENGTH<=80, LOCATION<=10) [RHS<=3]` | #9143, #9144, #9145, #9147, #9181, #9182, #9183, #9187, #9234, #9263, #9264, #9265, #9266, #9267, #9278, #9281, #9303, #9341, #9342, #9380, #9385, #9386, #9391, #9403, #9405, #9457, #9458, #9499 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #9466 `MATERIAL <- (ERECTED<=4, LENGTH<=110, REL-L<=0) [RHS<=3]` | #9148, #9152, #9171, #9173, #9179, #9190, #9199, #9200, #9221, #9230, #9235, #9236, #9244, #9246, #9247, #9248, #9249, #9250, #9252, #9255, #9285, #9289, #9309, #9334, #9353, #9354, #9378, #9419, #9435, #9436, #9467, #9520, #9535 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9151 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=1, TYPE<=6) [RHS<=3]` | #9195, #9502 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9314 `MATERIAL <- (LENGTH<=20, LOCATION<=12, REL-L<=0) [RHS<=3]` | #9165, #9229, #9271, #9297, #9298, #9356, #9363, #9420, #9478, #9484, #9512 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9295 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=30) [RHS<=3]` | #9176, #9329, #9400 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9177 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=6, RIVER<=11, SPAN<=5) [RHS<=3]` | #9219, #9220, #9231 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9404 `MATERIAL <- (ERECTED<=12, LANES<=0.9, LENGTH<=120) [RHS<=3]` | #9191, #9286, #9491, #9525 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #9201 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #9325, #9326, #9371, #9495, #9501, #9519 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #9508 `MATERIAL <- (CLEAR-G<=12, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=3, TYPE<=7) [RHS<=3]` | #9210, #9365 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9214 `MATERIAL <- (LENGTH<=10, LOCATION<=5, SPAN<=3, TYPE<=7) [RHS<=3]` | #9212, #9427 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9228 `MATERIAL <- (CLEAR-G<=12, LENGTH<=30, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #9336 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9538 `MATERIAL <- (ERECTED<=7, LENGTH<=20) [RHS<=3]` | #9256, #9328, #9468 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9319 `MATERIAL <- (LENGTH<=20, LOCATION<=2, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=3]` | #9273, #9482, #9483 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9346 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #9275, #9384, #9406, #9407, #9408, #9481, #9511 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9279 `MATERIAL <- (ERECTED<=12, LOCATION<=1, PURPOSE<=6, TYPE<=12) [RHS<=3]` | #9300, #9338, #9339, #9514 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9304 `MATERIAL <- (ERECTED<=12, LANES<=0.9, LENGTH<=120, LOCATION<=12) [RHS<=3]` | #9379 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9305 `MATERIAL <- (ID<=1, LANES<=1.2, LENGTH<=70, RIVER<=11, SPAN<=5) [RHS<=3]` | #9430, #9434 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9320 `MATERIAL <- (ID<=1, LANES<=1.2, LENGTH<=120, REL-L<=0, RIVER<=11) [RHS<=3]` | #9307, #9367, #9368, #9421 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9310 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=6, SPAN<=3) [RHS<=3]` | #9312, #9416 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9321 `MATERIAL <- (LENGTH<=120, LOCATION<=1, REL-L<=0, TYPE<=6) [RHS<=3]` | #9332 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9522 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, TYPE<=7) [RHS<=3]` | #9345, #9348 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9537 `MATERIAL <- (ERECTED<=12, LANES<=1.2, LENGTH<=120, SPAN<=3) [RHS<=3]` | #9370 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9402 `MATERIAL <- (ERECTED<=3, LANES<=1.2, LENGTH<=80) [RHS<=3]` | #9381, #9382, #9479, #9480, #9497, #9523, #9524, #9526 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 3 | #9411 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, LOCATION<=12, REL-L<=0, SPAN<=5) [RHS<=3]` | #9412, #9445, #9461, #9462, #9463, #9464, #9473, #9474, #9496, #9518 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9498 `MATERIAL <- (ERECTED<=12, LENGTH<=110, LOCATION<=11, PURPOSE<=6, RIVER<=11) [RHS<=3]` | #9513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9551 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #10011, #10046, #10232 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #9554 `MATERIAL <- (ERECTED<=0, LENGTH<=120, SPAN<=3) [RHS<=0]` | #9555, #9574, #9701, #9759, #9769, #9770, #9775, #9806, #9809, #9851, #9894, #10023, #10129, #10177, #10223, #10302 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9618 `MATERIAL <- (ID<=1, LENGTH<=30, SPAN<=5, TYPE<=3) [RHS<=0]` | #9571, #9577, #9592, #9621, #9666, #9716, #9717, #9738, #9748, #9794, #9825, #9843, #9861, #9863, #9912, #9937, #10003, #10089, #10107, #10165, #10275, #10291 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #10313 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #9573, #9593, #9598, #9600, #9605, #9607, #9608, #9663, #9839, #9841, #9842, #9864, #9868, #9869, #9870, #9871, #9906, #9907, #9908, #9992, #9995, #9997, #9999, #10073, #10085, #10128 | condizione ridondante × 26 |
| RHS=MATERIAL, soglia 0 | #9644 `MATERIAL <- (ERECTED<=10, LENGTH<=110, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #9579, #9611, #9684, #9695, #9718, #9719, #9819, #9889, #10006, #10040, #10043, #10296, #10298 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #9585 `MATERIAL <- (ERECTED<=0, LOCATION<=12, REL-L<=0) [RHS<=0]` | #9581, #9640 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #10267 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #9609, #9683, #9731, #9949, #10096, #10097, #10166, #10237 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 0 | #10203 `MATERIAL <- (ERECTED<=3, LENGTH<=110, REL-L<=0) [RHS<=0]` | #9615, #9758, #9760, #9772, #9773, #9804, #9807, #9814, #9815, #9878, #9922, #9924, #9945, #10041, #10148, #10149, #10170, #10205, #10234 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9616 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=0, TYPE<=5) [RHS<=0]` | #9617, #9948, #9953, #9954, #9983 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9624 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=4, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #10013, #10070 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9628 `MATERIAL <- (ID<=1, LANES<=1.2, LENGTH<=120, SPAN<=5, TYPE<=3) [RHS<=0]` | #9911, #9931 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10182 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #9633, #9634, #9652, #9653, #9655, #9698, #9904, #10001 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 0 | #9651 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #9648, #9776, #9964, #9969, #9971, #9972, #10045, #10167, #10248, #10264 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 0 | #9654 `MATERIAL <- (ERECTED<=1, LOCATION<=7, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #9873 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9697 `MATERIAL <- (ID<=1, LANES<=1.2, LENGTH<=120, REL-L<=0, TYPE<=3) [RHS<=0]` | #9895, #10110, #10130 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9699 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #10026 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9724 `MATERIAL <- (LENGTH<=40, LOCATION<=12, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #9725, #9777, #9778, #9779, #9780, #9781, #9782, #10010, #10133, #10144, #10247, #10249, #10253, #10282, #10287 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9728 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=12, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #10057, #10119, #10145, #10246 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9730 `MATERIAL <- (CLEAR-G<=12, LENGTH<=80, LOCATION<=1, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #9761, #9762, #9783, #9918, #9919, #10054 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9732 `MATERIAL <- (ID<=1, LENGTH<=120, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=0]` | #10047, #10124, #10200 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9737 `MATERIAL <- (LENGTH<=40, LOCATION<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #9744, #9837, #9838, #9914, #9943, #10194, #10197 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #10299 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, TYPE<=5) [RHS<=0]` | #9768, #9844 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9774 `MATERIAL <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=20, REL-L<=12, SPAN<=5) [RHS<=0]` | #9816, #9854, #9862, #9900, #9916, #9930, #9942, #10004, #10106, #10142, #10187, #10279 | a parità di distanza, si tiene la prima nell'ordine del file × 11; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10198 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #9784, #10055 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #10126 `MATERIAL <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, TYPE<=5) [RHS<=0]` | #9801 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9826 `MATERIAL <- (CLEAR-G<=12, ERECTED<=0, LENGTH<=120) [RHS<=0]` | #9803, #9827, #9834, #9875, #9901, #9990, #9993, #9996, #9998, #10080, #10082, #10111, #10112, #10113, #10226, #10227, #10228, #10244, #10245, #10258, #10259, #10260, #10261, #10272 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 0 | #9830 `MATERIAL <- (ERECTED<=0, REL-L<=0, RIVER<=12) [RHS<=0]` | #10038, #10229 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9888 `MATERIAL <- (ERECTED<=12, LANES<=0.9, LENGTH<=120, REL-L<=1, TYPE<=7) [RHS<=0]` | #10117, #10309 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9903 `MATERIAL <- (ERECTED<=2, ID<=1, LOCATION<=7, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #10222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9988 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #10206 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10005 `MATERIAL <- (LANES<=1.2, LENGTH<=40, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=0]` | #10108 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10056 `MATERIAL <- (LENGTH<=20, LOCATION<=2, PURPOSE<=6, SPAN<=5, T-OR-D<=12, TYPE<=7) [RHS<=0]` | #10058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10125 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #10215 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10339 `SPAN <- (LENGTH<=120, LOCATION<=3, REL-L<=0) [RHS<=6]` | #10315, #10318 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10316 `SPAN <- (CLEAR-G<=12, LANES<=0.9, LOCATION<=0, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #10329, #10380, #10386, #10426, #10478, #10487 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10419 `SPAN <- (ID<=1, LOCATION<=3, MATERIAL<=2, PURPOSE<=3, REL-L<=0, RIVER<=11) [RHS<=6]` | #10317, #10363, #10399, #10421, #10423, #10446, #10447, #10450, #10480 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #10385 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #10319, #10340, #10390 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #10365 `SPAN <- (ERECTED<=0, RIVER<=11) [RHS<=6]` | #10323, #10336, #10364, #10374, #10406, #10407, #10408, #10409, #10411, #10458, #10471, #10473, #10490, #10491, #10492, #10493, #10501, #10510, #10511, #10515, #10516, #10518, #10522, #10523, #10524 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=SPAN, soglia 6 | #10330 `SPAN <- (LENGTH<=40, PURPOSE<=6, RIVER<=11) [RHS<=6]` | #10375, #10517 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10337 `SPAN <- (ERECTED<=12, LENGTH<=80, RIVER<=12) [RHS<=6]` | #10356 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10338 `SPAN <- (LENGTH<=120, LOCATION<=2, REL-L<=1) [RHS<=6]` | #10481, #10512 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #10341 `SPAN <- (ERECTED<=0, LOCATION<=12, RIVER<=12) [RHS<=6]` | #10443, #10448, #10449 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #10349 `SPAN <- (ERECTED<=9, LENGTH<=90, TYPE<=5) [RHS<=6]` | #10388, #10514 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10379 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #10496 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10381 `SPAN <- (CLEAR-G<=12, LOCATION<=0, PURPOSE<=5, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #10425 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10387 `SPAN <- (LENGTH<=40, REL-L<=0, RIVER<=11) [RHS<=6]` | #10497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10391 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=12, T-OR-D<=12) [RHS<=6]` | #10467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10422 `SPAN <- (ID<=1, LANES<=1.2, LOCATION<=3, PURPOSE<=6, REL-L<=12, RIVER<=11, TYPE<=4) [RHS<=6]` | #10452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10725 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=0, TYPE<=7) [RHS<=0]` | #10548, #10549, #10601, #10630, #10683, #10684, #10822, #10843, #10933, #10934, #10935 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #10941 `SPAN <- (ERECTED<=1, LENGTH<=30) [RHS<=0]` | #10561, #10562, #10679, #10687, #10715, #10717, #10718, #10719, #10734, #10739, #10781, #10823, #10825, #10826, #10827, #10850, #10851, #10852, #10907 | condizione ridondante × 19 |
| RHS=REL-L, soglia 2 | #11139 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #10948, #11043, #11165, #11177, #11194, #11195 | condizione ridondante × 6 |
| RHS=REL-L, soglia 2 | #11058 `REL-L <- (LENGTH<=110, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #10949, #11012, #11013, #11035 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #11179 `REL-L <- (CLEAR-G<=12, LANES<=1.2, RIVER<=11, SPAN<=12, TYPE<=4) [RHS<=2]` | #10950, #11109, #11181 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10951 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #10981, #11003, #11074 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10952 `REL-L <- (ID<=1, LANES<=1.2, MATERIAL<=4, PURPOSE<=6, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #10971 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11174 `REL-L <- (ERECTED<=12, LOCATION<=11, MATERIAL<=4, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #10953, #10954, #11175 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10955 `REL-L <- (ID<=1, LENGTH<=70, RIVER<=11, SPAN<=5) [RHS<=2]` | #11239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10956 `REL-L <- (ID<=1, LENGTH<=120, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #10982, #11206 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #10957 `REL-L <- (ID<=1, LENGTH<=30, RIVER<=11) [RHS<=2]` | #11069, #11081, #11122, #11142, #11217, #11232 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #10958 `REL-L <- (LENGTH<=0, LOCATION<=12, TYPE<=7) [RHS<=2]` | #11037, #11089, #11154 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10959 `REL-L <- (LENGTH<=30, LOCATION<=12, TYPE<=5) [RHS<=2]` | #10966, #11006, #11021, #11077, #11125, #11135, #11184 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10960 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #11016 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10961 `REL-L <- (LENGTH<=40, LOCATION<=12, TYPE<=4) [RHS<=2]` | #10973, #10975, #10976, #10977, #10998, #11044, #11085, #11099, #11168, #11185, #11241 | condizione ridondante × 11 |
| RHS=REL-L, soglia 2 | #10962 `REL-L <- (LANES<=1.2, LENGTH<=40, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #11030, #11032, #11098, #11104, #11159, #11187, #11191 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #10963 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #11038, #11113, #11201 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #10964 `REL-L <- (CLEAR-G<=12, LENGTH<=30, LOCATION<=12) [RHS<=2]` | #11237 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10965 `REL-L <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=4) [RHS<=2]` | #11143, #11226 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #10967 `REL-L <- (ERECTED<=7, LENGTH<=70, RIVER<=11) [RHS<=2]` | #10969, #11011, #11050, #11054, #11082, #11083, #11088, #11090, #11091, #11092, #11094, #11095, #11126, #11132, #11144, #11145, #11163, #11207, #11219, #11220 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=REL-L, soglia 2 | #10968 `REL-L <- (ERECTED<=12, LENGTH<=0, RIVER<=11) [RHS<=2]` | #10978, #11080, #11100, #11123, #11155 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11147 `REL-L <- (LANES<=1.2, LENGTH<=40, RIVER<=11, SPAN<=5, TYPE<=7) [RHS<=2]` | #10970, #10972, #11169 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10979 `REL-L <- (LENGTH<=20, MATERIAL<=4, PURPOSE<=7, TYPE<=5) [RHS<=2]` | #10974, #11057, #11240 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11140 `REL-L <- (LENGTH<=30, LOCATION<=12, MATERIAL<=4) [RHS<=2]` | #10980, #11218 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11096 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #10983, #11107, #11120, #11129 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #10984 `REL-L <- (ERECTED<=10, MATERIAL<=4, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11171 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11007 `REL-L <- (LENGTH<=10, MATERIAL<=2, SPAN<=5) [RHS<=2]` | #10985, #11033, #11075, #11212 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #10986 `REL-L <- (LENGTH<=20, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=2]` | #11028, #11073, #11211 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11078 `REL-L <- (LENGTH<=10, MATERIAL<=2, PURPOSE<=7) [RHS<=2]` | #10987, #11017, #11208 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11214 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=12, SPAN<=12) [RHS<=2]` | #10988, #11019, #11182, #11203 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #10990 `REL-L <- (ERECTED<=12, MATERIAL<=4, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=2]` | #10991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10992 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=12, MATERIAL<=2, SPAN<=12) [RHS<=2]` | #11106, #11116, #11189 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10993 `REL-L <- (ERECTED<=12, LOCATION<=3, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11056, #11183 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11188 `REL-L <- (ERECTED<=12, LOCATION<=12, SPAN<=12, TYPE<=4) [RHS<=2]` | #10994, #11180 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11000 `REL-L <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #10995 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11066 `REL-L <- (LENGTH<=30, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #10996 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11223 `REL-L <- (LANES<=1.2, LOCATION<=6, MATERIAL<=4, SPAN<=12, TYPE<=4) [RHS<=2]` | #10999, #11084, #11190 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11186 `REL-L <- (ID<=2, LENGTH<=30, PURPOSE<=6, RIVER<=11) [RHS<=2]` | #11004 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11170 `REL-L <- (LENGTH<=10, MATERIAL<=4, RIVER<=11) [RHS<=2]` | #11005 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11009 `REL-L <- (ERECTED<=2, LOCATION<=12, PURPOSE<=6, SPAN<=12) [RHS<=2]` | #11231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11068 `REL-L <- (ID<=1, LENGTH<=120, TYPE<=4) [RHS<=2]` | #11010 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11097 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=11, SPAN<=12) [RHS<=2]` | #11014, #11105, #11227 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #11036 `REL-L <- (LANES<=0.9, LENGTH<=20, MATERIAL<=4, TYPE<=7) [RHS<=2]` | #11015, #11051, #11052, #11102, #11115, #11153 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11018 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=11, SPAN<=12) [RHS<=2]` | #11023, #11222 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11022 `REL-L <- (ERECTED<=0, PURPOSE<=6, RIVER<=11) [RHS<=2]` | #11199 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11224 `REL-L <- (ERECTED<=3, LENGTH<=60, MATERIAL<=2) [RHS<=2]` | #11029, #11045 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11040 `REL-L <- (CLEAR-G<=12, LENGTH<=30, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #11117 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11133 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #11041, #11042, #11172, #11236 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #11048 `REL-L <- (ERECTED<=0, ID<=1, LOCATION<=12) [RHS<=2]` | #11076 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11053 `REL-L <- (ID<=1, LENGTH<=120, LOCATION<=12, MATERIAL<=4) [RHS<=2]` | #11196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11134 `REL-L <- (LANES<=1.2, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #11055, #11197, #11235 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11158 `REL-L <- (ID<=1, LENGTH<=120, LOCATION<=12, TYPE<=5) [RHS<=2]` | #11059, #11151, #11176 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11060 `REL-L <- (ID<=1, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #11087 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11070 `REL-L <- (LENGTH<=0, RIVER<=11, TYPE<=7) [RHS<=2]` | #11063, #11103 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11127 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=110, LOCATION<=12) [RHS<=2]` | #11065, #11202, #11230 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11130 `REL-L <- (CLEAR-G<=12, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #11067, #11112, #11131, #11200 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #11071 `REL-L <- (LENGTH<=40, RIVER<=11, TYPE<=5) [RHS<=2]` | #11216 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11215 `REL-L <- (LENGTH<=70, LOCATION<=6, MATERIAL<=4, PURPOSE<=6) [RHS<=2]` | #11072 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11138 `REL-L <- (ERECTED<=12, RIVER<=11, SPAN<=12, TYPE<=4) [RHS<=2]` | #11079 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11086 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=12) [RHS<=2]` | #11101 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11093 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=120, RIVER<=11, SPAN<=5) [RHS<=2]` | #11150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11108 `REL-L <- (ID<=1, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #11124, #11209 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11225 `REL-L <- (ERECTED<=12, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #11118, #11152 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11137 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, SPAN<=12) [RHS<=2]` | #11148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11157 `REL-L <- (ERECTED<=8, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11210 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11192 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=12) [RHS<=2]` | #11160, #11164, #11228 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #11193 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=12) [RHS<=2]` | #11229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11205 `REL-L <- (ERECTED<=0, LOCATION<=4) [RHS<=2]` | #11242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11244 `REL-L <- (ERECTED<=2, LENGTH<=30, T-OR-D<=12, TYPE<=6) [RHS<=1]` | #11250, #11251, #11252, #11296, #11297, #11298, #11301, #11302, #11303, #11304, #11312, #11313, #11314, #11326, #11327, #11328, #11340, #11351, #11352, #11353, #11354, #11355, #11356, #11357, #11358, #11373, #11374, #11375, #11376, #11383, #11386, #11398, #11400, #11403, #11420, #11421, #11422, #11431, #11433, #11440, #11451, #11453, #11462, #11473, #11475, #11502, #11504, #11506, #11508, #11510, #11540, #11541, #11546, #11547, #11548, #11554, #11558, #11559, #11571, #11572, #11573, #11574, #11575, #11576, #11577, #11591, #11600, #11601, #11602, #11603, #11613, #11614, #11621, #11622, #11623, #11624, #11625, #11626, #11627, #11634, #11636, #11673, #11678, #11683, #11685, #11703, #11716 | condizione ridondante × 73; a parità di distanza, si tiene la prima nell'ordine del file × 14 |
| RHS=REL-L, soglia 1 | #11498 `REL-L <- (ERECTED<=2, LENGTH<=10, TYPE<=6) [RHS<=1]` | #11245, #11246, #11255, #11258, #11260, #11265, #11267, #11269, #11271, #11281, #11289, #11293, #11300, #11337, #11346, #11361, #11411, #11428, #11444, #11537, #11538, #11557, #11566, #11567, #11620, #11680, #11688, #11690, #11698, #11699, #11700 | condizione ridondante × 28; sbilanciata × 3 |
| RHS=REL-L, soglia 1 | #11247 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11608 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11248 `REL-L <- (CLEAR-G<=12, ERECTED<=0, ID<=2, TYPE<=4) [RHS<=1]` | #11283, #11322, #11597, #11646 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11287 `REL-L <- (ERECTED<=12, ID<=1, LOCATION<=3, T-OR-D<=12, TYPE<=4) [RHS<=1]` | #11249, #11273, #11311, #11359, #11362, #11393, #11407, #11408, #11409, #11424, #11427, #11438, #11496, #11598, #11599, #11606, #11618 | condizione ridondante × 17 |
| RHS=REL-L, soglia 1 | #11316 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=11, SPAN<=12, TYPE<=5) [RHS<=1]` | #11253, #11274, #11276, #11277, #11394, #11395, #11412, #11484, #11497, #11516, #11519, #11542, #11545, #11579, #11654, #11655, #11658, #11696 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #11254 `REL-L <- (ID<=1, LANES<=1.2, LENGTH<=30, LOCATION<=2) [RHS<=1]` | #11665 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11256 `REL-L <- (LENGTH<=0, LOCATION<=12, TYPE<=4) [RHS<=1]` | #11257, #11263, #11266, #11268, #11270, #11275, #11282, #11295, #11338, #11341, #11348, #11370, #11371, #11372, #11417, #11419, #11488, #11493, #11525, #11550, #11637, #11657, #11689 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 1 | #11259 `REL-L <- (LENGTH<=120, LOCATION<=0, TYPE<=4) [RHS<=1]` | #11261, #11323, #11367, #11426, #11693 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11262 `REL-L <- (ERECTED<=2, ID<=1, LANES<=1.2, LOCATION<=5, MATERIAL<=2, T-OR-D<=12) [RHS<=1]` | #11309, #11349, #11350, #11466, #11704 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11305 `REL-L <- (ERECTED<=0, LOCATION<=10, T-OR-D<=12, TYPE<=4) [RHS<=1]` | #11264, #11272, #11285, #11320, #11335, #11336, #11391, #11435, #11492, #11556, #11619, #11697 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11667 `REL-L <- (ERECTED<=0, LOCATION<=1) [RHS<=1]` | #11278, #11291, #11306, #11307, #11317, #11388, #11447, #11449, #11458, #11500, #11522, #11523, #11524, #11581, #11594, #11615, #11629, #11630, #11631, #11640, #11641, #11642, #11645, #11648, #11653, #11662, #11676, #11702 | condizione ridondante × 28 |
| RHS=REL-L, soglia 1 | #11279 `REL-L <- (ERECTED<=0, LANES<=1.2, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=1]` | #11380, #11396, #11454, #11480, #11544 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11345 `REL-L <- (ERECTED<=12, ID<=1, LENGTH<=20, TYPE<=5) [RHS<=1]` | #11280, #11288, #11299, #11319, #11360, #11410, #11425, #11437, #11495, #11578 | condizione ridondante × 10 |
| RHS=REL-L, soglia 1 | #11418 `REL-L <- (LENGTH<=10, RIVER<=1, TYPE<=4) [RHS<=1]` | #11284, #11292, #11308, #11342, #11363, #11482, #11549, #11644, #11679, #11711, #11713 | condizione ridondante × 11 |
| RHS=REL-L, soglia 1 | #11714 `REL-L <- (ERECTED<=2, LENGTH<=0) [RHS<=1]` | #11290, #11294, #11315, #11344, #11402, #11423, #11481, #11533, #11607, #11681, #11691 | condizione ridondante × 11 |
| RHS=REL-L, soglia 1 | #11392 `REL-L <- (ERECTED<=5, ID<=1, LANES<=1.2, RIVER<=11, SPAN<=12, TYPE<=4) [RHS<=1]` | #11310, #11318, #11414, #11434, #11485, #11513, #11695 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #11329 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #11321, #11592 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11464 `REL-L <- (ERECTED<=3, LANES<=1.2, LOCATION<=1) [RHS<=1]` | #11324, #11325, #11378, #11379, #11590, #11610, #11611, #11639 | condizione ridondante × 8 |
| RHS=REL-L, soglia 1 | #11364 `REL-L <- (LANES<=0.9, LENGTH<=40, LOCATION<=3, RIVER<=1, TYPE<=4) [RHS<=1]` | #11330, #11331, #11365, #11430, #11432, #11439, #11564, #11565, #11605, #11706 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11333 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=7, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #11334, #11401, #11489, #11490, #11555 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11369 `REL-L <- (LENGTH<=10, LOCATION<=12, SPAN<=5, TYPE<=4) [RHS<=1]` | #11399, #11415, #11463, #11478, #11543 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #11381 `REL-L <- (ERECTED<=0, ID<=1, SPAN<=5, TYPE<=5) [RHS<=1]` | #11483, #11582 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11501 `REL-L <- (ERECTED<=0, LENGTH<=70, TYPE<=6) [RHS<=1]` | #11382, #11442, #11469, #11534, #11612 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11568 `REL-L <- (CLEAR-G<=12, ERECTED<=0, RIVER<=1, TYPE<=4) [RHS<=1]` | #11385, #11443, #11479, #11521, #11672, #11675, #11687 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11587 `REL-L <- (ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=5) [RHS<=1]` | #11413, #11656 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11416 `REL-L <- (ID<=1, LENGTH<=10, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11436, #11487, #11528, #11532, #11551, #11647, #11650, #11651, #11652, #11660, #11661 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 1 | #11604 `REL-L <- (LANES<=1.2, LENGTH<=20, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=1]` | #11429, #11459, #11580, #11593 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=REL-L, soglia 1 | #11445 `REL-L <- (ERECTED<=2, LENGTH<=120, LOCATION<=2) [RHS<=1]` | #11452, #11461, #11467, #11468, #11474, #11499, #11503, #11505, #11507, #11509, #11539, #11628, #11635, #11638, #11649, #11669, #11674, #11682, #11684, #11715 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11448 `REL-L <- (LENGTH<=120, LOCATION<=0, SPAN<=5) [RHS<=1]` | #11477 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11460 `REL-L <- (CLEAR-G<=12, ERECTED<=2, LANES<=1.2, LENGTH<=20) [RHS<=1]` | #11526, #11527, #11529, #11668 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11470 `REL-L <- (ERECTED<=5, ID<=1, LANES<=1.2, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=1]` | #11472, #11514 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11531 `REL-L <- (LENGTH<=0, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=1]` | #11659, #11694 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11552 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=1]` | #11553, #11663, #11664 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11705 `REL-L <- (ID<=1, LENGTH<=20, LOCATION<=2) [RHS<=1]` | #11633 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #11857 `REL-L <- (ID<=1, LENGTH<=40, LOCATION<=7, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #11717, #11875, #11876, #11973, #11974, #11975, #11976, #12016, #12017, #12024, #12026, #12103, #12144, #12227, #12360, #12379, #12459, #12488 | condizione ridondante × 11; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #11733 `REL-L <- (LENGTH<=120, LOCATION<=0, TYPE<=3) [RHS<=0]` | #11718, #11724, #11725, #11748, #11781, #11968, #12010, #12189, #12516, #12528, #12549 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #12049 `REL-L <- (ERECTED<=2, LENGTH<=80, LOCATION<=2) [RHS<=0]` | #11723, #11726, #11727, #11728, #11730, #11746, #11752, #11753, #11754, #11755, #11756, #11758, #11796, #11799, #11802, #11803, #11823, #11824, #11827, #11829, #11833, #11834, #11835, #11836, #11837, #11838, #11839, #11840, #11841, #11842, #11849, #11850, #11851, #11852, #11855, #11868, #11869, #11871, #11872, #11873, #11874, #11878, #11879, #11880, #11881, #11883, #11885, #11887, #11891, #11892, #11893, #11900, #11901, #11902, #11903, #11907, #11914, #11915, #11916, #11917, #11918, #11942, #11943, #11944, #11945, #11947, #11950, #11951, #11952, #11953, #11954, #11969, #11970, #11971, #11972, #11991, #11992, #11993, #11994, #11995, #11996, #12006, #12007, #12008, #12009, #12011, #12030, #12042, #12060, #12062, #12063, #12064, #12065, #12066, #12067, #12068, #12069, #12084, #12085, #12086, #12087, #12088, #12099, #12100, #12101, #12102, #12111, #12113, #12123, #12125, #12133, #12134, #12135, #12139, #12158, #12159, #12160, #12161, #12162, #12177, #12184, #12185, #12193, #12208, #12219, #12222, #12223, #12225, #12232, #12233, #12234, #12235, #12236, #12237, #12238, #12249, #12250, #12251, #12252, #12262, #12263, #12264, #12265, #12266, #12267, #12268, #12269, #12270, #12271, #12281, #12282, #12283, #12285, #12286, #12287, #12294, #12295, #12296, #12297, #12298, #12300, #12301, #12302, #12315, #12317, #12318, #12320, #12337, #12338, #12353, #12354, #12355, #12356, #12357, #12358, #12359, #12369, #12370, #12372, #12373, #12392, #12393, #12395, #12396, #12397, #12399, #12400, #12401, #12406, #12413, #12414, #12425, #12442, #12443, #12466, #12467, #12468, #12469, #12470, #12471, #12472, #12473, #12479, #12480, #12496, #12497, #12498, #12499, #12500, #12501, #12514, #12515, #12544 | condizione ridondante × 213 |
| RHS=REL-L, soglia 0 | #12050 `REL-L <- (ERECTED<=12, LENGTH<=0, LOCATION<=2) [RHS<=0]` | #11731, #11732, #11743, #11744, #11745, #11747, #11751, #11760, #11763, #11765, #11785, #11793, #11798, #11812, #11820, #11828, #11860, #11896, #11897, #11923, #11924, #11925, #11930, #11931, #11934, #11956, #11961, #12018, #12058, #12127, #12128, #12148, #12166, #12202, #12245, #12439, #12478 | condizione ridondante × 37 |
| RHS=REL-L, soglia 0 | #12529 `REL-L <- (ID<=1, LENGTH<=20, LOCATION<=1) [RHS<=0]` | #11737 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #11778 `REL-L <- (ERECTED<=3, ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=4) [RHS<=0]` | #11738, #11741, #11742, #11776, #11777, #11806, #11807, #12116, #12212, #12213, #12438 | condizione ridondante × 11 |
| RHS=REL-L, soglia 0 | #12047 `REL-L <- (ERECTED<=1, LENGTH<=120, LOCATION<=2) [RHS<=0]` | #11749, #11771, #11772, #11800, #11801, #11813, #11814, #11844, #11861, #11882, #11886, #11888, #11889, #11919, #11939, #11940, #11967, #12015, #12028, #12032, #12033, #12041, #12051, #12054, #12071, #12110, #12114, #12136, #12169, #12176, #12187, #12194, #12211, #12276, #12278, #12280, #12305, #12306, #12323, #12350, #12367, #12398, #12403, #12420, #12422, #12429, #12503, #12504, #12506, #12508, #12520, #12526 | condizione ridondante × 47; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 0 | #11757 `REL-L <- (ERECTED<=2, LENGTH<=20, RIVER<=11) [RHS<=0]` | #11750, #11761, #11764, #11786, #11794, #11809, #11817, #11821, #11858, #11894, #11908, #11922, #11926, #11927, #11933, #11935, #11978, #11988, #12022, #12061, #12094, #12129, #12131, #12132, #12149, #12218, #12247, #12288, #12347, #12441, #12457, #12458, #12487, #12517 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #11979 `REL-L <- (ERECTED<=0, ID<=1, MATERIAL<=4, RIVER<=11, TYPE<=5) [RHS<=0]` | #11759, #11766, #11784, #11832, #11980, #11989, #12002, #12004, #12078, #12141, #12170, #12220, #12292, #12418, #12431, #12465 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 0 | #11826 `REL-L <- (ERECTED<=2, LENGTH<=10, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #11769, #11792, #11797, #11811, #11819, #11859, #11895, #11920, #11938, #12001, #12031, #12080, #12151, #12156, #12157, #12242, #12346, #12481 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #12146 `REL-L <- (ERECTED<=0, LANES<=1.2, LOCATION<=9, PURPOSE<=6, T-OR-D<=12) [RHS<=0]` | #11770, #11791, #12003, #12389 | condizione ridondante × 4 |
| RHS=REL-L, soglia 0 | #12052 `REL-L <- (ERECTED<=7, LENGTH<=10, LOCATION<=2) [RHS<=0]` | #11774, #11788, #11795, #11810, #11818, #11825, #11843, #11856, #11884, #11905, #11941, #11987, #12019, #12150, #12167, #12244, #12304, #12326, #12371, #12405, #12477, #12502 | condizione ridondante × 22 |
| RHS=REL-L, soglia 0 | #11904 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=120, LOCATION<=6, TYPE<=4) [RHS<=0]` | #11775, #11789, #11831, #12142, #12284, #12448 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #11958 `REL-L <- (LANES<=1.2, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #11790, #11830, #11853, #11854, #11981, #11983, #11984, #12328, #12329, #12376, #12377, #12386, #12387, #12432, #12436, #12437, #12535, #12548, #12550, #12551, #12552 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #11921 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=10, RIVER<=11, TYPE<=5) [RHS<=0]` | #11822, #11946, #11982, #11985, #11999, #12000, #12183, #12310, #12330, #12374, #12378, #12385, #12388, #12412, #12434, #12534, #12536 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=REL-L, soglia 0 | #11906 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=0]` | #12143, #12449 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #12048 `REL-L <- (ERECTED<=2, LENGTH<=20, LOCATION<=12) [RHS<=0]` | #11928, #11932, #11955, #12012, #12130, #12155, #12224, #12248, #12440, #12484 | condizione ridondante × 10 |
| RHS=REL-L, soglia 0 | #11977 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=2, MATERIAL<=4) [RHS<=0]` | #12154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #12168 `REL-L <- (ERECTED<=0, LENGTH<=100, TYPE<=5) [RHS<=0]` | #12013, #12027, #12056, #12083, #12122, #12175, #12207, #12221, #12277, #12279, #12299, #12322, #12339, #12366, #12394, #12419, #12421, #12505, #12507, #12525, #12555 | condizione ridondante × 21 |
| RHS=REL-L, soglia 0 | #12199 `REL-L <- (LANES<=1.2, LENGTH<=10, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=0]` | #12029, #12090, #12209, #12273, #12293, #12331, #12335, #12345, #12351, #12352 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 2 |
| RHS=REL-L, soglia 0 | #12057 `REL-L <- (ID<=1, LENGTH<=120, LOCATION<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #12059 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #12109 `REL-L <- (ERECTED<=1, LENGTH<=120, LOCATION<=9, T-OR-D<=12) [RHS<=0]` | #12070, #12112, #12186, #12201, #12274, #12321, #12324, #12361, #12365, #12402, #12423, #12446, #12519, #12554 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #12089 `REL-L <- (ID<=1, LENGTH<=120, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #12081, #12091, #12343, #12344 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #12407 `REL-L <- (CLEAR-G<=12, LENGTH<=20, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #12082 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #12124 `REL-L <- (LENGTH<=40, LOCATION<=2, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #12093, #12272, #12332, #12333, #12336, #12416, #12543 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #12137 `REL-L <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=0, SPAN<=5) [RHS<=0]` | #12340 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #12138 `REL-L <- (CLEAR-G<=12, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #12195, #12210, #12325, #12483 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #12145 `REL-L <- (CLEAR-G<=12, ERECTED<=0, LANES<=1.2, LOCATION<=9, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #12308 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #12229 `REL-L <- (ID<=1, LENGTH<=40, LOCATION<=4, TYPE<=5) [RHS<=0]` | #12165 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #12226 `REL-L <- (LANES<=1.2, LENGTH<=100, LOCATION<=3, MATERIAL<=4, SPAN<=5, TYPE<=4) [RHS<=0]` | #12444, #12445 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #12230 `REL-L <- (ID<=1, LENGTH<=30, LOCATION<=2, TYPE<=7) [RHS<=0]` | #12303, #12316, #12368, #12404, #12455, #12485 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #12426 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=10, LOCATION<=2, SPAN<=5) [RHS<=0]` | #12341 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #12532 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #12342, #12533 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #12375 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, LOCATION<=2, TYPE<=4) [RHS<=0]` | #12383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #12545 `REL-L <- (ERECTED<=12, LENGTH<=30, PURPOSE<=6, RIVER<=12, TYPE<=4) [RHS<=0]` | #12537 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #12559 `TYPE <- (T-OR-D<=12) [RHS<=8]` | #12562, #12575 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #12570 `TYPE <- (CLEAR-G<=12, ID<=1, LOCATION<=2) [RHS<=8]` | #12567 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12581 `TYPE <- (ID<=1, LENGTH<=120, RIVER<=11, SPAN<=5) [RHS<=7]` | #12686, #13026 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #13029 `TYPE <- (ERECTED<=2, LENGTH<=80) [RHS<=7]` | #12583, #12743, #12761, #12781, #12911, #13016 | condizione ridondante × 6 |
| RHS=TYPE, soglia 7 | #12588 `TYPE <- (CLEAR-G<=12, ERECTED<=4, LENGTH<=120, RIVER<=11) [RHS<=7]` | #12606, #12607, #12707, #12993 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 7 | #12594 `TYPE <- (ERECTED<=6, LENGTH<=80, RIVER<=11) [RHS<=7]` | #12589, #12604, #12605, #12610, #12611, #12613, #12624, #12637, #12653, #12654, #12655, #12656, #12661, #12677, #12714, #12849, #12991, #12997, #12998, #13006, #13007, #13010 | condizione ridondante × 22 |
| RHS=TYPE, soglia 7 | #12593 `TYPE <- (CLEAR-G<=12, LENGTH<=30, LOCATION<=8) [RHS<=7]` | #12590, #12595, #12658 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12602 `TYPE <- (ERECTED<=0, PURPOSE<=6, T-OR-D<=12) [RHS<=7]` | #12779, #12790, #12831 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12650 `TYPE <- (LENGTH<=100, MATERIAL<=2, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #12609, #12737, #12884, #13002 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #12837 `TYPE <- (LENGTH<=70, LOCATION<=10, MATERIAL<=2) [RHS<=7]` | #12615, #12621, #12718, #12907, #12992 | condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #12989 `TYPE <- (LENGTH<=100, LOCATION<=12, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #12620 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12970 `TYPE <- (CLEAR-G<=12, ID<=1, LENGTH<=70, RIVER<=11) [RHS<=7]` | #12622 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12822 `TYPE <- (CLEAR-G<=12, ID<=1, LENGTH<=120, LOCATION<=4) [RHS<=7]` | #12623 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12626 `TYPE <- (ERECTED<=0, LANES<=0.9, RIVER<=11) [RHS<=7]` | #12642, #12644, #12648, #12678, #12741, #12763, #12797, #12892, #12913, #12935 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #13014 `TYPE <- (ERECTED<=3, LENGTH<=120, MATERIAL<=2) [RHS<=7]` | #12627, #13015 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12649 `TYPE <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, RIVER<=11) [RHS<=7]` | #12651, #12734, #12778, #13003 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12657 `TYPE <- (ERECTED<=3, LENGTH<=120, PURPOSE<=7, REL-L<=12) [RHS<=7]` | #13018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12774 `TYPE <- (ERECTED<=11, LENGTH<=80, LOCATION<=5) [RHS<=7]` | #12662, #12749, #12777, #12896, #12897, #12966, #12968 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12963 `TYPE <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=7]` | #12676, #12713, #12765, #12766, #12767, #12768, #12769, #12770, #12771, #12850, #12856, #12857, #12858, #12859, #12870, #12871, #12872, #12887, #12888, #12889, #12890, #12912, #12925, #12947, #12982, #12990, #13030 | condizione ridondante × 27 |
| RHS=TYPE, soglia 7 | #12917 `TYPE <- (CLEAR-G<=12, LENGTH<=100, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=7]` | #12684, #12891, #12916, #12978 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #12930 `TYPE <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=120, REL-L<=12) [RHS<=7]` | #12688, #12923, #12924, #12931, #12940, #13023 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12689 `TYPE <- (CLEAR-G<=12, LENGTH<=110, LOCATION<=1, PURPOSE<=6) [RHS<=7]` | #13022 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12728 `TYPE <- (ID<=1, LENGTH<=20, MATERIAL<=2) [RHS<=7]` | #12691, #12853 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12702 `TYPE <- (LENGTH<=100, LOCATION<=12, MATERIAL<=4, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #12716, #12877, #12878, #12967 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 7 | #12706 `TYPE <- (ERECTED<=5, LANES<=0.9, LENGTH<=120, REL-L<=12) [RHS<=7]` | #12808 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12823 `TYPE <- (CLEAR-G<=12, ID<=1, LENGTH<=100, LOCATION<=11) [RHS<=7]` | #12732, #12987, #13017 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12918 `TYPE <- (LENGTH<=20, MATERIAL<=2, RIVER<=1) [RHS<=7]` | #12736, #12764, #12789, #12901, #12953 | condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #12750 `TYPE <- (CLEAR-G<=12, ERECTED<=7, LENGTH<=120, LOCATION<=11) [RHS<=7]` | #12744, #12754, #12799, #12800, #12803, #12820, #12841, #12843, #12844, #12894, #12895, #12926, #12927, #12928, #12929, #12986 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 7 |
| RHS=TYPE, soglia 7 | #12801 `TYPE <- (ERECTED<=12, LANES<=0.9, LENGTH<=100, LOCATION<=12) [RHS<=7]` | #12745, #12833, #12845, #12893, #12941, #12999, #13001, #13013 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #12751 `TYPE <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=100, LOCATION<=11) [RHS<=7]` | #12821 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12776 `TYPE <- (ERECTED<=11, LENGTH<=50, LOCATION<=7) [RHS<=7]` | #12752 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12753 `TYPE <- (CLEAR-G<=12, ERECTED<=8, LENGTH<=120, LOCATION<=4) [RHS<=7]` | #12969 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12762 `TYPE <- (ERECTED<=6, LANES<=1.2, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #12914 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12775 `TYPE <- (ERECTED<=10, LENGTH<=80, LOCATION<=7) [RHS<=7]` | #12802 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12806 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=10, SPAN<=3) [RHS<=7]` | #12846, #12847, #12862 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12827 `TYPE <- (ERECTED<=0, ID<=1, PURPOSE<=6) [RHS<=7]` | #12905 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12830 `TYPE <- (ERECTED<=2, ID<=1, LENGTH<=120) [RHS<=7]` | #12851, #12852, #12885, #12886, #12971 | condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #12842 `TYPE <- (ERECTED<=12, LENGTH<=120, LOCATION<=4, PURPOSE<=6) [RHS<=7]` | #12848, #13008, #13009 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12900 `TYPE <- (LANES<=1.2, LENGTH<=120, MATERIAL<=4, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=7]` | #12979 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12994 `TYPE <- (ERECTED<=3, ID<=1, LENGTH<=120, PURPOSE<=6) [RHS<=7]` | #12995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13058 `TYPE <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=3) [RHS<=6]` | #13039, #13056, #13061, #13259, #13290, #13291, #13330, #13332, #13337, #13392, #13423, #13426, #13434, #13519, #13528, #13529, #13590 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #13333 `TYPE <- (ERECTED<=10, LENGTH<=60, LOCATION<=7, T-OR-D<=12) [RHS<=6]` | #13040, #13334, #13424, #13428, #13429, #13530, #13628 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #13154 `TYPE <- (ERECTED<=11, LENGTH<=60, LOCATION<=12, SPAN<=3, T-OR-D<=12) [RHS<=6]` | #13041, #13156, #13157, #13164, #13168, #13169, #13170, #13240, #13241, #13242, #13430, #13435, #13436, #13635 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=TYPE, soglia 6 | #13057 `TYPE <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=2) [RHS<=6]` | #13043, #13054, #13059, #13066, #13355, #13520, #13618, #13627 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13085 `TYPE <- (CLEAR-G<=12, ERECTED<=2, ID<=1, LANES<=1.2, LENGTH<=120, RIVER<=12) [RHS<=6]` | #13045, #13046, #13400, #13480, #13622 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #13335 `TYPE <- (ERECTED<=12, LANES<=0.9, LENGTH<=110, LOCATION<=2) [RHS<=6]` | #13047, #13048, #13055, #13071, #13072, #13073, #13080, #13081, #13124, #13125, #13126, #13134, #13148, #13149, #13153, #13155, #13158, #13165, #13166, #13167, #13252, #13292, #13307, #13308, #13327, #13328, #13354, #13369, #13383, #13427, #13459, #13467, #13492, #13493, #13503, #13525, #13578, #13602, #13619 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13053 `TYPE <- (ID<=1, LANES<=1.2, LENGTH<=120, LOCATION<=1) [RHS<=6]` | #13050, #13094, #13180, #13182, #13361, #13363, #13399, #13603, #13617 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #13243 `TYPE <- (ERECTED<=0, ID<=1, LANES<=1.2) [RHS<=6]` | #13099 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13108 `TYPE <- (CLEAR-G<=12, LENGTH<=100, LOCATION<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=12) [RHS<=6]` | #13368 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13109 `TYPE <- (ID<=1, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #13509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13232 `TYPE <- (ID<=1, LENGTH<=0, MATERIAL<=2) [RHS<=6]` | #13120, #13205, #13245, #13246, #13353, #13390, #13443, #13444, #13534, #13624, #13636 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #13641 `TYPE <- (ID<=1, LENGTH<=110, LOCATION<=4, SPAN<=5) [RHS<=6]` | #13132, #13535 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13419 `TYPE <- (ID<=1, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #13160, #13162 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13257 `TYPE <- (CLEAR-G<=12, ERECTED<=6, LENGTH<=120, LOCATION<=2) [RHS<=6]` | #13173, #13175, #13278, #13279, #13281, #13286, #13305, #13336, #13372, #13384, #13461, #13464, #13468, #13469, #13470, #13471, #13472, #13481, #13522, #13564, #13581, #13589, #13591, #13592, #13593, #13613, #13614 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 6 | #13176 `TYPE <- (CLEAR-G<=12, ID<=1, LOCATION<=1, PURPOSE<=6, SPAN<=12) [RHS<=6]` | #13644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13197 `TYPE <- (CLEAR-G<=12, ERECTED<=2, ID<=1, LENGTH<=70, RIVER<=12) [RHS<=6]` | #13524 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13212 `TYPE <- (CLEAR-G<=12, ERECTED<=1, LENGTH<=100, SPAN<=5, T-OR-D<=12) [RHS<=6]` | #13396, #13398, #13512 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #13371 `TYPE <- (ERECTED<=0, ID<=1, LENGTH<=120) [RHS<=6]` | #13221, #13403, #13448, #13449, #13558 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13364 `TYPE <- (CLEAR-G<=12, ID<=1, LENGTH<=110, LOCATION<=3) [RHS<=6]` | #13234, #13604 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13634 `TYPE <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=100, RIVER<=11) [RHS<=6]` | #13248, #13582 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13288 `TYPE <- (ERECTED<=12, LENGTH<=80, LOCATION<=2) [RHS<=6]` | #13258, #13260, #13285, #13287, #13331, #13425, #13460, #13526, #13565, #13566 | condizione ridondante × 10 |
| RHS=TYPE, soglia 6 | #13338 `TYPE <- (ID<=1, LANES<=1.2, LENGTH<=110, RIVER<=11, SPAN<=5) [RHS<=6]` | #13296, #13339, #13440, #13504, #13506 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #13302 `TYPE <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LOCATION<=1, SPAN<=5) [RHS<=6]` | #13346, #13376 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13567 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=100, PURPOSE<=6, RIVER<=1, T-OR-D<=12) [RHS<=6]` | #13340, #13596 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13347 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=2, SPAN<=5) [RHS<=6]` | #13395 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13465 `TYPE <- (ERECTED<=7, LANES<=0.9, LENGTH<=110, RIVER<=1, T-OR-D<=12) [RHS<=6]` | #13584, #13610 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13484 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #13485, #13511 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #13740 `TYPE <- (ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=2, T-OR-D<=12) [RHS<=5]` | #13650, #13827 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #13698 `TYPE <- (ERECTED<=12, LENGTH<=110, LOCATION<=1, MATERIAL<=2) [RHS<=5]` | #13658, #13673, #13674, #13689, #13699, #13705, #13706, #13715, #13716, #13717, #13737, #13738, #13747, #13751, #13752, #13753, #13809, #13819, #13829, #13838 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=TYPE, soglia 5 | #13707 `TYPE <- (CLEAR-G<=12, ID<=1, LOCATION<=0, MATERIAL<=2, T-OR-D<=12) [RHS<=5]` | #13830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13756 `TYPE <- (CLEAR-G<=12, ERECTED<=1, LENGTH<=70, T-OR-D<=12) [RHS<=5]` | #13758, #13804 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #13761 `TYPE <- (CLEAR-G<=12, ERECTED<=2, LENGTH<=70, RIVER<=12, T-OR-D<=12) [RHS<=5]` | #13765, #13833 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #13766 `TYPE <- (CLEAR-G<=12, ID<=1, LENGTH<=80, LOCATION<=2, PURPOSE<=7) [RHS<=5]` | #13788 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #13901 `TYPE <- (ERECTED<=3, ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=2) [RHS<=0]` | #13862, #13922, #14660 | condizione ridondante × 3 |
| RHS=TYPE, soglia 0 | #14343 `TYPE <- (ERECTED<=2, LENGTH<=0) [RHS<=0]` | #14022, #14153, #14284, #14325, #14519, #14546, #14552, #14633 | condizione ridondante × 8 |
| RHS=TYPE, soglia 0 | #14426 `TYPE <- (CLEAR-G<=12, ID<=1, LOCATION<=0, MATERIAL<=2, PURPOSE<=5) [RHS<=0]` | #14311, #14456 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #14375 `TYPE <- (CLEAR-G<=12, ID<=1, LENGTH<=60, LOCATION<=2, PURPOSE<=7) [RHS<=0]` | #14473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 4844 | `PURPOSE <- (REL-L<=12) [RHS<=8]` | 704 |
| 4849 | `PURPOSE <- (LANES<=1.2) [RHS<=8]` | 369 |

Copertura: Cov(A→B) = 50.75%, Cov(B→A) = 100.00%; il minimo è 50.75%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 14711 a 10628 regole riduce il termine quadratico di circa **1.9 volte** ((14711/10628)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 9794 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_70_1/soglia_12/rfd_potate_bridges_70_1_soglia_12.csv`
