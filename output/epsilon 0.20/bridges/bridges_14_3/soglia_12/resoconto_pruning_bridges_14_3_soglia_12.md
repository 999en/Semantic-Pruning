# Potatura semantica delle RFD — bridges_14_3, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_bridges.csv`
- Dataset: `bridges_14_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 14711 |
| RFD dopo il pruning | 13240 |
| RFD rimosse | 1471 |
| Riduzione | 10.0% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 13240 |
| Cluster con più di una RFD | 139 |
| Cluster da una sola RFD | 13101 |
| RFD con donor set vuoto (non fuse) | 13043 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.23x |

## Lettura del risultato

La riduzione è 10.0% (1471 regole su 14711). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 139 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=MATERIAL, soglia RHS=3. Cluster di 3 regole; rappresentante scelta: #9346 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 9345 | `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=3]` | 5 | 10 | 0.1909 | 0.0909 | sbilanciata (somma distanze 0.1909 contro 0.0909) |
| 9346 | `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | 5 | 11 | 0.0909 | 0.0000 | **rappresentante** |
| 9384 | `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, PURPOSE<=6, REL-L<=12, RIVER<=1, TYPE<=6) [RHS<=3]` | 6 | 10 | 0.1000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #9384 ha 6 attributi LHS contro 5 di #9346, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=PURPOSE, soglia RHS=8. Cluster di 8 regole; rappresentante scelta: #4839 `PURPOSE <- (T-OR-D<=12) [RHS<=8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4838 | `PURPOSE <- (RIVER<=12) [RHS<=8]` | 1 | 89 | 1.1483 | 0.1485 | sbilanciata (somma distanze 1.1483 contro 0.1485) |
| 4839 | `PURPOSE <- (T-OR-D<=12) [RHS<=8]` | 1 | 101 | 0.1485 | 0.0000 | **rappresentante** |
| 4845 | `PURPOSE <- (CLEAR-G<=12) [RHS<=8]` | 1 | 104 | 0.1731 | 0.0000 | sbilanciata (somma distanze 0.1731 contro 0.1485) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #4839 ha la somma di distanze minima (0.1485). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #4838 (1.1483). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 12 | #2508 `LOCATION <- (LANES<=1.2, LENGTH<=80, RIVER<=1, T-OR-D<=12) [RHS<=12]` | #2552, #2572, #2577, #2586, #2612, #2660, #2720, #2761 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 12 | #2621 `LOCATION <- (ERECTED<=3, LENGTH<=40, REL-L<=0) [RHS<=12]` | #2509, #2510, #2511, #2512, #2513, #2514, #2516, #2517, #2522, #2524, #2525, #2526, #2527, #2529, #2530, #2532, #2533, #2535, #2536, #2537, #2538, #2539, #2540, #2546, #2547, #2548, #2549, #2550, #2551, #2553, #2554, #2558, #2561, #2562, #2563, #2564, #2565, #2569, #2570, #2571, #2573, #2574, #2575, #2579, #2581, #2583, #2584, #2587, #2588, #2592, #2595, #2596, #2597, #2602, #2604, #2605, #2606, #2609, #2610, #2611, #2615, #2617, #2625, #2626, #2627, #2633, #2634, #2637, #2638, #2639, #2644, #2646, #2647, #2648, #2649, #2656, #2657, #2659, #2661, #2664, #2666, #2667, #2668, #2669, #2670, #2671, #2672, #2675, #2676, #2677, #2678, #2680, #2681, #2697, #2698, #2699, #2707, #2708, #2709, #2711, #2715, #2723, #2724, #2729, #2731, #2736, #2737, #2738, #2742, #2743, #2746, #2747, #2750, #2760, #2764, #2765, #2769, #2770, #2771, #2772, #2778, #2779, #2780, #2781, #2782, #2784, #2785 | condizione ridondante × 127 |
| RHS=LOCATION, soglia 12 | #2665 `LOCATION <- (ERECTED<=6, LANES<=1.2, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #2520, #2555, #2710 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #2603 `LOCATION <- (ID<=2, LENGTH<=70, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=12]` | #2642, #2643, #2730 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2830 `LOCATION <- (ERECTED<=7, LENGTH<=90, RIVER<=1, SPAN<=5) [RHS<=11]` | #2788, #2789, #2790, #2791, #2792, #2793, #2794, #2795, #2796, #2798, #2799, #2800, #2805, #2808, #2809, #2810, #2811, #2812, #2813, #2814, #2815, #2817, #2818, #2819, #2820, #2821, #2822, #2823, #2824, #2825, #2826, #2827, #2831, #2833, #2834, #2835, #2836, #2837, #2838, #2842, #2843, #2844, #2847, #2848, #2851, #2853, #2854, #2855, #2856, #2860, #2862, #2863, #2864, #2866, #2867, #2869, #2871, #2875, #2876, #2877, #2878, #2879, #2880, #2883, #2888, #2890, #2893, #2894, #2897, #2899, #2900, #2903, #2905, #2906, #2907, #2908, #2912, #2913, #2914, #2915, #2916, #2918, #2919, #2920, #2921, #2922 | condizione ridondante × 73; a parità di distanza, si tiene la prima nell'ordine del file × 13 |
| RHS=LOCATION, soglia 11 | #2829 `LOCATION <- (LANES<=1.2, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=11]` | #2859, #2887, #2892 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 11 | #2849 `LOCATION <- (ERECTED<=5, LANES<=1.2, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=11]` | #2850, #2852, #2868 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2910 `LOCATION <- (ERECTED<=7, LANES<=1.2, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=11]` | #2882, #2911 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #2957 `LOCATION <- (ERECTED<=1, LENGTH<=120, REL-L<=1, TYPE<=5) [RHS<=10]` | #2924, #2925, #2935, #2942, #2943, #2950, #2951, #2968, #2972, #2974, #2975 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 10 | #2966 `LOCATION <- (ERECTED<=5, LANES<=1.2, MATERIAL<=4, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=10]` | #2944, #2949, #2967 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 9 | #2987 `LOCATION <- (LANES<=1.2, LENGTH<=50, RIVER<=1) [RHS<=9]` | #2981, #2982, #2983, #2984, #2989, #2990, #2991, #2992, #2993, #2994 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 8 | #2999 `LOCATION <- (LANES<=1.2, LENGTH<=50, RIVER<=1, T-OR-D<=12) [RHS<=8]` | #2995, #2996, #3000, #3001, #3010, #3013, #3014, #3016, #3018, #3020, #3021, #3022, #3023, #3025, #3026, #3027, #3030, #3039, #3041, #3047, #3048, #3049, #3051, #3052, #3053, #3054, #3055, #3056, #3067, #3068, #3070, #3073, #3076, #3077, #3083, #3087, #3088, #3089, #3091 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 7 | #3099 `LOCATION <- (LANES<=1.2, LENGTH<=40, RIVER<=1, T-OR-D<=12) [RHS<=7]` | #3098, #3101, #3111, #3117, #3118, #3119, #3120, #3121, #3127, #3128, #3133, #3135, #3141, #3142, #3143, #3144, #3145, #3146, #3147, #3151, #3152, #3160, #3165, #3168, #3169, #3170, #3171, #3172, #3178, #3180, #3184, #3189, #3192, #3198, #3208, #3209, #3213, #3217, #3218, #3219, #3220, #3221, #3222, #3225, #3226, #3228, #3236, #3237, #3238, #3248, #3249, #3250, #3251, #3252, #3253, #3258, #3262, #3270, #3271, #3277, #3278, #3283, #3284, #3285, #3286, #3289, #3302, #3303, #3304, #3305, #3311, #3312, #3313, #3314, #3315, #3316, #3317, #3318, #3330, #3338, #3339, #3340, #3341, #3347, #3355, #3359, #3360, #3365, #3374, #3376, #3377, #3378, #3379, #3385, #3386, #3388, #3389, #3394, #3396, #3408, #3411, #3416, #3417, #3426, #3427, #3433, #3436, #3437 | condizione ridondante × 98; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=LOCATION, soglia 7 | #3164 `LOCATION <- (LANES<=1.2, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | #3106, #3107, #3108, #3194, #3227, #3400, #3409, #3414, #3432 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 6 | #3606 `LOCATION <- (ERECTED<=2, LENGTH<=40, REL-L<=0) [RHS<=6]` | #3440, #3441, #3443, #3444, #3445, #3446, #3448, #3449, #3451, #3452, #3453, #3454, #3455, #3456, #3457, #3458, #3459, #3460, #3461, #3463, #3464, #3465, #3467, #3470, #3471, #3472, #3473, #3474, #3475, #3476, #3477, #3478, #3479, #3480, #3481, #3482, #3483, #3486, #3489, #3490, #3491, #3492, #3493, #3494, #3496, #3497, #3498, #3499, #3500, #3505, #3506, #3507, #3509, #3510, #3511, #3512, #3513, #3514, #3515, #3516, #3517, #3518, #3520, #3521, #3522, #3523, #3524, #3527, #3528, #3529, #3530, #3531, #3534, #3535, #3540, #3541, #3542, #3543, #3550, #3551, #3553, #3554, #3555, #3557, #3558, #3563, #3564, #3565, #3566, #3567, #3568, #3569, #3570, #3571, #3575, #3576, #3577, #3578, #3579, #3580, #3582, #3583, #3584, #3590, #3591, #3592, #3593, #3598, #3599, #3601, #3602, #3603, #3604, #3605, #3612, #3614, #3615, #3616, #3617, #3618, #3619, #3621, #3622, #3623, #3624, #3626, #3627, #3628, #3629, #3630, #3637, #3639, #3640, #3641, #3642, #3643, #3646, #3651, #3652, #3653, #3654, #3665, #3666, #3667, #3668, #3669, #3670, #3671, #3672, #3673, #3674, #3675, #3676, #3677, #3679, #3680, #3681, #3682, #3683, #3684, #3685, #3686, #3687, #3694, #3695, #3696, #3697, #3698, #3699, #3700, #3701, #3702, #3703, #3704, #3706, #3707, #3708, #3709, #3710, #3711, #3712, #3713, #3714, #3715, #3716, #3717, #3720, #3721, #3722, #3723, #3735, #3736, #3737, #3738, #3739, #3740, #3741, #3742, #3743, #3744, #3745, #3746, #3748, #3749, #3750, #3751, #3752, #3753, #3754, #3755, #3761, #3762, #3763, #3765, #3766, #3769, #3771, #3772, #3773, #3774, #3775, #3776, #3777, #3778, #3779, #3780, #3781, #3782, #3783, #3784, #3785, #3786, #3787, #3788, #3789, #3790, #3791, #3799, #3803, #3805, #3806, #3807, #3808, #3810, #3811, #3812, #3813, #3814, #3815, #3816, #3817, #3818, #3825, #3826, #3827, #3828, #3829, #3830, #3831, #3832, #3833, #3834, #3835, #3836, #3837, #3841, #3842, #3843, #3844, #3845, #3846, #3847, #3848, #3859, #3860, #3861, #3862, #3863, #3865, #3866, #3867, #3868, #3869, #3870, #3871, #3872, #3873, #3874, #3875, #3876, #3877, #3878, #3879, #3880, #3881, #3882, #3888, #3890, #3891, #3894, #3895, #3896 | condizione ridondante × 302 |
| RHS=PURPOSE, soglia 8 | #4839 `PURPOSE <- (T-OR-D<=12) [RHS<=8]` | #4838, #4840, #4843, #4844, #4845, #4847, #4848 | sbilanciata × 7 |
| RHS=PURPOSE, soglia 7 | #5024 `PURPOSE <- (ERECTED<=6, RIVER<=11, SPAN<=3) [RHS<=7]` | #4850, #4893, #4961, #5010 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #4881 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #4851, #4858, #4895, #4914, #4922, #4929, #4953, #4960, #4978, #5000, #5023 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #4857 `PURPOSE <- (ERECTED<=0, ID<=1) [RHS<=7]` | #5028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5014 `PURPOSE <- (ERECTED<=6, LOCATION<=12, SPAN<=3) [RHS<=7]` | #4859, #4916, #4945, #4964 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #4861 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, LOCATION<=12, SPAN<=12) [RHS<=7]` | #4880, #4903, #4967, #4985, #5027 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4875 `PURPOSE <- (ERECTED<=2, LOCATION<=12, MATERIAL<=2) [RHS<=7]` | #4919, #4924, #4931, #4932, #4970 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 7 | #4974 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=4) [RHS<=7]` | #4877, #4926, #4935, #4936, #4939, #4941, #4971, #4988, #5017 | condizione ridondante × 9 |
| RHS=PURPOSE, soglia 7 | #5012 `PURPOSE <- (ERECTED<=6, LOCATION<=9, SPAN<=5) [RHS<=7]` | #4894 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #5013 `PURPOSE <- (ERECTED<=4, LOCATION<=12, SPAN<=5) [RHS<=7]` | #4902 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4920 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #4942 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4976 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #4921, #4952, #4962, #5003 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #4958 `PURPOSE <- (CLEAR-G<=12, ERECTED<=2, LOCATION<=12) [RHS<=7]` | #4927, #4940, #4975, #5001 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4937 `PURPOSE <- (ERECTED<=6, ID<=1, RIVER<=11, SPAN<=3) [RHS<=7]` | #4993 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4994 `PURPOSE <- (ERECTED<=4, ID<=1, LOCATION<=12, SPAN<=5) [RHS<=7]` | #4995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 0 | #6006 `LENGTH <- (ERECTED<=12, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=12) [RHS<=0]` | #6039, #6073 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #6171 `LANES <- (ERECTED<=11, LENGTH<=20, SPAN<=5) [RHS<=1]` | #6177, #6200, #6285, #6324, #6326, #6327, #6394, #6418, #6478, #6523 | condizione ridondante × 10 |
| RHS=LANES, soglia 1 | #6322 `LANES <- (ERECTED<=7, ID<=1, LENGTH<=100, MATERIAL<=4, SPAN<=5) [RHS<=1]` | #6180, #6286, #6471, #6474 | condizione ridondante × 4 |
| RHS=LANES, soglia 1 | #6316 `LANES <- (ERECTED<=12, LENGTH<=80, LOCATION<=4, RIVER<=12, TYPE<=6) [RHS<=1]` | #6183, #6186, #6292, #6317, #6425, #6443, #6472, #6496, #6526 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6441 `LANES <- (CLEAR-G<=12, ERECTED<=5, LOCATION<=1, REL-L<=0, SPAN<=12, T-OR-D<=12) [RHS<=1]` | #6189, #6190, #6375, #6407, #6416, #6429, #6453, #6477, #6484 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 1 | #6499 `LANES <- (ERECTED<=12, LOCATION<=0, T-OR-D<=12) [RHS<=1]` | #6194 | condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #6473 `LANES <- (ID<=1, LENGTH<=0, SPAN<=3) [RHS<=1]` | #6201 | condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #6208 `LANES <- (ERECTED<=6, ID<=1, LOCATION<=0) [RHS<=1]` | #6295, #6319, #6495, #6516, #6517 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6218 `LANES <- (CLEAR-G<=12, ERECTED<=9, LENGTH<=70, LOCATION<=6) [RHS<=1]` | #6355, #6406, #6426, #6427 | condizione ridondante × 4 |
| RHS=LANES, soglia 1 | #6220 `LANES <- (CLEAR-G<=12, ERECTED<=4, LENGTH<=70, LOCATION<=10) [RHS<=1]` | #6298, #6494 | condizione ridondante × 2 |
| RHS=LANES, soglia 1 | #6221 `LANES <- (CLEAR-G<=12, ERECTED<=5, LENGTH<=30, LOCATION<=12) [RHS<=1]` | #6493 | condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #6435 `LANES <- (CLEAR-G<=12, ERECTED<=12, ID<=3, LENGTH<=70, LOCATION<=11, MATERIAL<=4) [RHS<=1]` | #6492 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6440 `LANES <- (CLEAR-G<=12, ERECTED<=12, LOCATION<=1, REL-L<=0, SPAN<=5, T-OR-D<=12) [RHS<=1]` | #6454 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #7214 `LANES <- (CLEAR-G<=12, ERECTED<=3, LOCATION<=1, REL-L<=0, TYPE<=4) [RHS<=0]` | #6537, #6633, #6667, #6694, #6725, #6805, #6840, #6867, #6869, #6924, #7005, #7129, #7149, #7175, #7206, #7211, #7233, #7304, #7305, #7348, #7349, #7380, #7381, #7384, #7407, #7431, #7504, #7513, #7529, #7538, #7579, #7590, #7623, #7629, #7630, #7668, #7681, #7682, #7717 | condizione ridondante × 39 |
| RHS=LANES, soglia 0 | #6543 `LANES <- (ERECTED<=6, LENGTH<=20, SPAN<=5) [RHS<=0]` | #6591, #6592, #6594, #6698, #6707, #6708, #6809, #6910, #7061, #7063, #7132, #7133, #7134, #7228, #7230, #7301, #7302, #7390, #7417, #7554, #7581, #7691 | condizione ridondante × 22 |
| RHS=LANES, soglia 0 | #6544 `LANES <- (ERECTED<=0, LENGTH<=120, SPAN<=3) [RHS<=0]` | #6545, #6593, #6618, #6706, #6726, #6728, #6738, #6906, #6911, #6912, #6954, #6991, #7045, #7056, #7062, #7113, #7123, #7135, #7136, #7229, #7303, #7312, #7322, #7342, #7352, #7368, #7426, #7468, #7638, #7686 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #6883 `LANES <- (ERECTED<=12, LENGTH<=40, LOCATION<=6, PURPOSE<=6) [RHS<=0]` | #6554, #6555, #6556, #6567, #6569, #6577, #6578, #6601, #6612, #6625, #6641, #6644, #6645, #6647, #6654, #6760, #6761, #6763, #6815, #6838, #6842, #6848, #6852, #6853, #6854, #6860, #6862, #6863, #6944, #6958, #6981, #7000, #7006, #7008, #7010, #7041, #7042, #7057, #7097, #7098, #7155, #7156, #7165, #7226, #7278, #7326, #7358, #7362, #7363, #7365, #7366, #7397, #7399, #7401, #7403, #7413, #7451, #7453, #7454, #7472, #7477, #7501, #7519, #7562, #7610, #7611, #7616, #7617, #7618, #7713, #7719, #7727 | condizione ridondante × 72 |
| RHS=LANES, soglia 0 | #7180 `LANES <- (CLEAR-G<=12, ERECTED<=9, LENGTH<=90, LOCATION<=6, TYPE<=5) [RHS<=0]` | #6560, #6597, #6598, #6609, #6970, #6971, #6972, #6973, #6975, #7064, #7166, #7167, #7168, #7169, #7181, #7182, #7183, #7236, #7237, #7239, #7288, #7299, #7314, #7315, #7439, #7440, #7441, #7602, #7703, #7705 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LANES, soglia 0 | #7706 `LANES <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=0]` | #6570, #6669, #6712, #7235, #7238, #7243, #7244, #7245, #7344, #7373, #7410, #7412, #7415, #7438, #7487, #7599 | condizione ridondante × 16 |
| RHS=LANES, soglia 0 | #6635 `LANES <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #6724, #6963, #7026 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #6714 `LANES <- (CLEAR-G<=12, ERECTED<=1, ID<=1, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #6992, #7161, #7162, #7246, #7406, #7443 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #6734 `LANES <- (CLEAR-G<=12, ERECTED<=1, LOCATION<=12, MATERIAL<=4, REL-L<=1, SPAN<=5, T-OR-D<=12, TYPE<=7) [RHS<=0]` | #7338 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #6737 `LANES <- (ID<=1, LENGTH<=0, TYPE<=5) [RHS<=0]` | #7463, #7475 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #6755 `LANES <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=30, LOCATION<=12) [RHS<=0]` | #6756, #6978, #7117 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #6893 `LANES <- (LENGTH<=0, PURPOSE<=6, SPAN<=3, TYPE<=6) [RHS<=0]` | #6953, #7025 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #7150 `LANES <- (CLEAR-G<=12, ERECTED<=1, LOCATION<=12, MATERIAL<=4, REL-L<=0, SPAN<=5, T-OR-D<=12) [RHS<=0]` | #7004 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #7128 `LANES <- (CLEAR-G<=12, ERECTED<=12, LOCATION<=1, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #7148, #7176, #7306, #7350, #7385, #7537, #7631, #7683, #7684, #7718 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #7712 `LANES <- (ERECTED<=12, LOCATION<=0, PURPOSE<=7, T-OR-D<=12) [RHS<=0]` | #7327 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #7383 `LANES <- (CLEAR-G<=12, ERECTED<=1, ID<=1, LOCATION<=12, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=0]` | #7531, #7532, #7534 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #7733 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #7758, #7759, #7770, #7771, #7772, #7780, #7791, #7801, #7864, #7878, #7879, #8075, #8076, #8087, #8088, #8175, #8270, #8271, #8273, #8274, #8288, #8328, #8329, #8345, #8349, #8350 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=CLEAR-G, soglia 0 | #8009 `CLEAR-G <- (LENGTH<=70, LOCATION<=2, MATERIAL<=4, T-OR-D<=12) [RHS<=0]` | #7757, #7863, #8010, #8074, #8085, #8174, #8272, #8330, #8351, #8397, #8400 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #7768 `CLEAR-G <- (LANES<=1.2, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #7805, #7809, #7876, #7932, #7936, #7953, #7977, #7978, #8011, #8059, #8233, #8253, #8256, #8299 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7905 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #7778, #7823, #7896, #7960, #7964, #7975, #8003, #8045, #8210, #8220, #8239, #8291, #8304, #8414 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7921 `CLEAR-G <- (ID<=2, LENGTH<=20, MATERIAL<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #7813, #8071, #8236, #8241, #8406 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7829 `CLEAR-G <- (LANES<=1.2, LENGTH<=40, MATERIAL<=4, T-OR-D<=12, TYPE<=6) [RHS<=0]` | #8139, #8206, #8259, #8289, #8429 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8129 `CLEAR-G <- (LENGTH<=70, LOCATION<=12, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #7895, #7962, #8148, #8177, #8296, #8348, #8380 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #8008 `CLEAR-G <- (LENGTH<=30, LOCATION<=12, MATERIAL<=2, T-OR-D<=12) [RHS<=0]` | #8187 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8130 `CLEAR-G <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #8176 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8561 `T-OR-D <- (CLEAR-G<=12, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #9057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8593 `T-OR-D <- (CLEAR-G<=12, ID<=1, LENGTH<=40, REL-L<=1, RIVER<=12) [RHS<=0]` | #8723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #9110 `MATERIAL <- (ERECTED<=3) [RHS<=5]` | #9105 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #9107 `MATERIAL <- (T-OR-D<=12) [RHS<=5]` | #9108, #9111 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #9113 `MATERIAL <- (ID<=1, LOCATION<=3, REL-L<=0) [RHS<=5]` | #9121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #9114 `MATERIAL <- (ID<=2, LOCATION<=2, REL-L<=0) [RHS<=5]` | #9122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9259 `MATERIAL <- (ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0) [RHS<=3]` | #9132, #9210, #9245, #9279, #9300, #9338, #9339, #9364, #9365, #9366, #9494, #9507, #9508, #9509, #9514 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 3 | #9137 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #9174 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9141 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=8, PURPOSE<=6, REL-L<=12) [RHS<=3]` | #9511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9163 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, SPAN<=5) [RHS<=3]` | #9142, #9481 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9150 `MATERIAL <- (LENGTH<=120, PURPOSE<=6, REL-L<=0, RIVER<=11, SPAN<=5, T-OR-D<=12) [RHS<=3]` | #9372, #9383 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9201 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #9171, #9330, #9408, #9459, #9492, #9493 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9406 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, PURPOSE<=6, RIVER<=11, SPAN<=3) [RHS<=3]` | #9219, #9220, #9407 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9506 `MATERIAL <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, LOCATION<=8) [RHS<=3]` | #9226, #9239, #9240, #9253, #9269, #9371, #9389, #9412, #9437, #9438, #9445, #9495, #9496, #9518 | condizione ridondante × 14 |
| RHS=MATERIAL, soglia 3 | #9228 `MATERIAL <- (CLEAR-G<=12, LENGTH<=30, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #9336 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9275 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, LOCATION<=12, PURPOSE<=6, RIVER<=11, TYPE<=6) [RHS<=3]` | #9231, #9237, #9423, #9425 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9281 `MATERIAL <- (ERECTED<=12, LENGTH<=30, PURPOSE<=6) [RHS<=3]` | #9234, #9403, #9404, #9491, #9513 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9411 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, LOCATION<=12, REL-L<=0, SPAN<=5) [RHS<=3]` | #9276, #9367, #9368, #9369, #9370, #9421 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9346 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #9345, #9384 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9625 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, LOCATION<=12, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #9546, #9575, #9576, #9611, #9637, #9711, #9750, #9751, #9752, #9756, #9757, #9764, #9765, #9775, #9776, #9778, #9779, #9782, #9787, #9788, #9790, #9801, #9819, #9850, #9858, #9859, #9860, #9878, #9902, #9925, #9927, #9928, #9964, #9965, #9966, #9974, #9975, #9977, #10017, #10045, #10046, #10047, #10048, #10050, #10059, #10060, #10061, #10063, #10065, #10070, #10117, #10129, #10130, #10132, #10133, #10154, #10167, #10192, #10193, #10200, #10210, #10211, #10253, #10254, #10255, #10264, #10265, #10282, #10283, #10285 | condizione ridondante × 48; a parità di distanza, si tiene la prima nell'ordine del file × 22 |
| RHS=MATERIAL, soglia 0 | #9551 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #9584, #9585, #9639, #9640, #9641, #9664, #9830, #9946, #10185, #10186, #10209 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #9699 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #9563, #9564, #9581, #9582, #9633, #9634, #9652, #9653, #9654, #9655, #9698, #9700, #9785, #9873, #9903, #9904, #10001, #10018, #10026, #10027, #10182, #10222, #10269, #10270, #10307 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9875 `MATERIAL <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=0]` | #9580, #9643, #9718, #9719, #9770, #10038, #10040, #10042, #10244, #10272 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 0 | #9614 `MATERIAL <- (LENGTH<=80, PURPOSE<=6, REL-L<=0, RIVER<=11, SPAN<=5, T-OR-D<=12) [RHS<=0]` | #9820, #9821, #9823, #10049, #10086, #10087, #10131 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9651 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #9822, #9856, #10010, #10088, #10247, #10248, #10249 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #9988 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #10206 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10009 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, REL-L<=12, TYPE<=5) [RHS<=0]` | #10013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10198 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #10119, #10145 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #10126 `MATERIAL <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, TYPE<=5) [RHS<=0]` | #10300 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10334 `SPAN <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #10353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10381 `SPAN <- (CLEAR-G<=12, LOCATION<=0, PURPOSE<=5, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #10425 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10390 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=12) [RHS<=6]` | #10504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10391 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=12, T-OR-D<=12) [RHS<=6]` | #10467, #10496 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #10536 `SPAN <- (ERECTED<=12, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=12) [RHS<=0]` | #10601, #10639, #10768 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #10946 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #11137, #11148 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #10950 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11014 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #10951, #10981, #11097, #11105, #11227 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10953 `REL-L <- (ERECTED<=12, LOCATION<=11, MATERIAL<=4, PURPOSE<=6, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #10954 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10963 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #10965, #11113 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10966 `REL-L <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=70, RIVER<=11) [RHS<=2]` | #11077, #11103 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11129 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=12) [RHS<=2]` | #10972, #10995, #10996, #11066, #11104, #11117 | condizione ridondante × 6 |
| RHS=REL-L, soglia 2 | #10982 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=2]` | #11128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11157 `REL-L <- (ERECTED<=8, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #10984 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11063 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=7, T-OR-D<=12) [RHS<=2]` | #10987, #10988, #10992, #11019, #11116, #11203, #11214 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11046 `REL-L <- (ERECTED<=2, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=2]` | #10991, #11121 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #10994 `REL-L <- (ERECTED<=8, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11175 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11031 `REL-L <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #10997 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11018 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=11, SPAN<=12) [RHS<=2]` | #11003, #11023, #11074 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11156 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #11008, #11024 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11011 `REL-L <- (ERECTED<=8, LOCATION<=4, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11038 `REL-L <- (CLEAR-G<=12, LENGTH<=70, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #11201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11041 `REL-L <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #11042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11127 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=110, LOCATION<=12) [RHS<=2]` | #11065, #11202, #11230 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11130 `REL-L <- (CLEAR-G<=12, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #11067, #11131, #11172, #11236 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11087 `REL-L <- (ERECTED<=8, ID<=1, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11075 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11138 `REL-L <- (ERECTED<=12, RIVER<=11, SPAN<=12, TYPE<=4) [RHS<=2]` | #11079 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11114 `REL-L <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=6, SPAN<=5) [RHS<=2]` | #11085, #11159, #11197, #11235 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #11093 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=120, RIVER<=11, SPAN<=5) [RHS<=2]` | #11150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11109 `REL-L <- (CLEAR-G<=12, LANES<=1.2, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11135 `REL-L <- (ERECTED<=12, LOCATION<=3, PURPOSE<=6, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11143 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, RIVER<=11) [RHS<=2]` | #11226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11188 `REL-L <- (ERECTED<=12, LOCATION<=12, SPAN<=12, TYPE<=4) [RHS<=2]` | #11174, #11180 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11512 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, SPAN<=5) [RHS<=1]` | #11247, #11405, #11608 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #11329 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #11248, #11321, #11322, #11483, #11597 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #11642 `REL-L <- (ERECTED<=11, LOCATION<=1, TYPE<=4) [RHS<=1]` | #11278, #11306, #11449, #11631 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #11287 `REL-L <- (ERECTED<=12, ID<=1, LOCATION<=3, T-OR-D<=12, TYPE<=4) [RHS<=1]` | #11290, #11434, #11438, #11650, #11659 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11312 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #11313, #11314, #11330, #11331, #11439, #11440, #11669 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #11813 `REL-L <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #11730, #11790, #11814, #11853, #11854, #11981, #11983, #11984, #12281, #12282, #12283, #12340, #12376, #12377, #12427, #12444, #12445, #12537 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #12140 `REL-L <- (ERECTED<=0, ID<=1, PURPOSE<=6, SPAN<=12, TYPE<=4) [RHS<=0]` | #11980, #12074, #12200, #12220, #12417 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #12150 `REL-L <- (ERECTED<=12, ID<=1, LOCATION<=2, MATERIAL<=4, RIVER<=12, SPAN<=12, TYPE<=4) [RHS<=0]` | #12151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #12570 `TYPE <- (CLEAR-G<=12, ID<=1, LOCATION<=2) [RHS<=8]` | #12567 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 4843 | `PURPOSE <- (SPAN<=12) [RHS<=8]` | 91 |
| 4846 | `PURPOSE <- (LOCATION<=12) [RHS<=8]` | 63 |

Copertura: Cov(A→B) = 58.43%, Cov(B→A) = 100.00%; il minimo è 58.43%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 14711 a 13240 regole riduce il termine quadratico di circa **1.2 volte** ((14711/13240)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 13043 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_14_3/soglia_12/rfd_potate_bridges_14_3_soglia_12.csv`
