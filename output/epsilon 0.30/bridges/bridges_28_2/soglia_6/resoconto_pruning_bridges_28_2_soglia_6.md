# Potatura semantica delle RFD — bridges_28_2, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_bridges.csv`
- Dataset: `bridges_28_2.csv`
- Tolleranza sulle coperture: epsilon = 0.3
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5381 |
| RFD dopo il pruning | 4728 |
| RFD rimosse | 653 |
| Riduzione | 12.1% |
| Gruppi (RHS, soglia RHS) | 38 |
| Cluster totali | 4728 |
| Cluster con più di una RFD | 149 |
| Cluster da una sola RFD | 4579 |
| RFD con donor set vuoto (non fuse) | 4505 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.30x |

## Lettura del risultato

La riduzione è 12.1% (653 regole su 5381). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 149 cluster fusi la copertura reciproca minima è 0.7143, sopra la soglia 0.70.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 10 regole; rappresentante scelta: #3116 `T-OR-D <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=50, TYPE<=4) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3035 | `T-OR-D <- (CLEAR-G<=6, ID<=2, LANES<=0.6, LENGTH<=60, TYPE<=4) [RHS<=0]` | 5 | 12 | 0.5476 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 3084 | `T-OR-D <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, REL-L<=1) [RHS<=0]` | 4 | 14 | 2.0714 | 0.2143 | sbilanciata (somma distanze 2.0714 contro 0.5476) |
| 3116 | `T-OR-D <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=50, TYPE<=4) [RHS<=0]` | 4 | 12 | 0.5476 | 0.0000 | **rappresentante** |

La regola #3035 ha 5 attributi LHS contro 4 di #3116, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 10 regole; rappresentante scelta: #3116 `T-OR-D <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=50, TYPE<=4) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3084 | `T-OR-D <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, REL-L<=1) [RHS<=0]` | 4 | 14 | 2.0714 | 0.2143 | sbilanciata (somma distanze 2.0714 contro 0.5476) |
| 3085 | `T-OR-D <- (LANES<=0.6, LENGTH<=50, PURPOSE<=6, REL-L<=0) [RHS<=0]` | 4 | 11 | 1.4524 | 0.1667 | sbilanciata (somma distanze 1.4524 contro 0.5476) |
| 3116 | `T-OR-D <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=50, TYPE<=4) [RHS<=0]` | 4 | 12 | 0.5476 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (4 attributi), #3116 ha la somma di distanze minima (0.5476). Le regole con lo stesso insieme LHS del rappresentante possono avere lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi con punteggio più alto sono: nessuno; il più sbilanciato è #3084 (2.0714). L'insieme esatto degli attributi degli estremi può essere diverso: il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=PURPOSE, soglia 0 | #1682 `PURPOSE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=0, RIVER<=6) [RHS<=0]` | #1453, #1669, #1810, #1814, #1815, #1816 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #1461 `PURPOSE <- (LANES<=0.6, LOCATION<=0, REL-L<=0) [RHS<=0]` | #1664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1809 `PURPOSE <- (ERECTED<=0, ID<=1, LOCATION<=6, REL-L<=0) [RHS<=0]` | #1467, #1468, #1629, #1630 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #1505 `PURPOSE <- (ID<=1, LANES<=0.6, LOCATION<=0) [RHS<=0]` | #1496, #1558, #1811 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #1527 `PURPOSE <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, REL-L<=6) [RHS<=0]` | #1598, #1680 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #2132 `LANES <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LOCATION<=6, TYPE<=6) [RHS<=0]` | #2031, #2032, #2100, #2355 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #2051 `LANES <- (CLEAR-G<=6, ERECTED<=6, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2040, #2131, #2291, #2367 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #2272 `LANES <- (CLEAR-G<=6, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #2369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2843 `T-OR-D <- (CLEAR-G<=6, ID<=1, LANES<=0.6, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #3038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3111 `T-OR-D <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, REL-L<=1) [RHS<=0]` | #2844, #2885, #2897, #2938, #2999, #3148 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #2854 `T-OR-D <- (LENGTH<=40, LOCATION<=6, TYPE<=4) [RHS<=0]` | #2845, #2878, #2886, #2970, #3021, #3040, #3130, #3147, #3162, #3163, #3220, #3221, #3222 | condizione ridondante × 13 |
| RHS=T-OR-D, soglia 0 | #3209 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=4) [RHS<=0]` | #2846, #2944, #2974, #3045, #3071, #3218 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #2847 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=6) [RHS<=0]` | #3216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2848 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #3198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3224 `T-OR-D <- (ERECTED<=6, LENGTH<=10) [RHS<=0]` | #2851, #2877, #2990, #3096 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #2879 `T-OR-D <- (ID<=2, LENGTH<=30, SPAN<=5, TYPE<=4) [RHS<=0]` | #2852, #3014, #3050, #3204 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2853 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=6) [RHS<=0]` | #2884, #2898, #2989, #3153, #3208 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2855 `T-OR-D <- (LENGTH<=0, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2985 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2856 `T-OR-D <- (LENGTH<=10, LOCATION<=5, TYPE<=5) [RHS<=0]` | #2872, #2904, #2980, #3020, #3184, #3194 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #3157 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=4, PURPOSE<=6, SPAN<=6, TYPE<=5) [RHS<=0]` | #2857, #2858, #2935, #2936, #3074, #3158 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3009 `T-OR-D <- (LENGTH<=10, LOCATION<=4, SPAN<=5) [RHS<=0]` | #2859, #3029, #3034, #3063 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #2860 `T-OR-D <- (ID<=1, LANES<=0.6, LENGTH<=60, LOCATION<=6) [RHS<=0]` | #2943 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3102 `T-OR-D <- (ERECTED<=1, LANES<=0.6, SPAN<=5, TYPE<=4) [RHS<=0]` | #2869, #2965, #3179, #3196 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #2991 `T-OR-D <- (ID<=1, LANES<=0.6, LENGTH<=50, REL-L<=0) [RHS<=0]` | #2870, #2923, #3068, #3105, #3156 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #2984 `T-OR-D <- (LENGTH<=40, RIVER<=1, TYPE<=4) [RHS<=0]` | #2874, #2918, #2998, #3026, #3027, #3053, #3054, #3055, #3072, #3075, #3120, #3138, #3155, #3185 | condizione ridondante × 14 |
| RHS=T-OR-D, soglia 0 | #3099 `T-OR-D <- (ID<=1, LENGTH<=30, SPAN<=5) [RHS<=0]` | #2883, #3205 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2968 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=1) [RHS<=0]` | #2887, #2888, #2895, #2903, #3182, #3187, #3188 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #3016 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=6, REL-L<=1) [RHS<=0]` | #2889, #2910, #2911, #3066 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #2891 `T-OR-D <- (CLEAR-G<=6, LENGTH<=40, LOCATION<=5, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #3129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2892 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #2993, #3015 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2996 `T-OR-D <- (LANES<=0.6, LENGTH<=10, LOCATION<=4) [RHS<=0]` | #2899, #2940, #3022, #3095, #3113, #3200, #3217 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #3030 `T-OR-D <- (CLEAR-G<=6, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | #2906 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3197 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=4) [RHS<=0]` | #2907, #2955, #2963, #2994, #3117, #3154, #3213, #3214 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #3062 `T-OR-D <- (LANES<=0.6, LENGTH<=60, LOCATION<=2, SPAN<=5) [RHS<=0]` | #2913, #3028 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2925 `T-OR-D <- (CLEAR-G<=6, ID<=1, LANES<=0.6, LENGTH<=40) [RHS<=0]` | #2992 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2939 `T-OR-D <- (LENGTH<=40, LOCATION<=0) [RHS<=0]` | #2941, #2995, #3060, #3081, #3183 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #3199 `T-OR-D <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, LOCATION<=2) [RHS<=0]` | #2945, #3114 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2946 `T-OR-D <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #3211 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3079 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2953, #3089 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3065 `T-OR-D <- (LENGTH<=20, LOCATION<=4, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #2958, #2961, #3013, #3124, #3207 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #3064 `T-OR-D <- (LENGTH<=40, LOCATION<=2, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #2960 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3116 `T-OR-D <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=50, TYPE<=4) [RHS<=0]` | #2981, #3035, #3084, #3085, #3100, #3108, #3118, #3119, #3215 | condizione ridondante × 5; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #3073 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=6, TYPE<=5) [RHS<=0]` | #3135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3106 `T-OR-D <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #3090, #3115, #3173 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3149 `T-OR-D <- (ID<=1, LENGTH<=40, MATERIAL<=4, RIVER<=6) [RHS<=0]` | #3110, #3164 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3122 `T-OR-D <- (LANES<=0.6, LENGTH<=60, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=0]` | #3168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3139 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #3186 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #3228 `MATERIAL <- (ERECTED<=6, LOCATION<=6) [RHS<=5]` | #3243 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #3230 `MATERIAL <- (TYPE<=6) [RHS<=5]` | #3233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #3235 `MATERIAL <- (ID<=1, LOCATION<=3, REL-L<=0) [RHS<=5]` | #3242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3264 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #3252, #3273, #3282, #3283, #3284, #3286, #3307, #3331, #3342, #3345, #3348, #3349 | condizione ridondante × 12 |
| RHS=MATERIAL, soglia 3 | #3279 `MATERIAL <- (LENGTH<=20, REL-L<=0, RIVER<=6) [RHS<=3]` | #3263, #3352 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3319 `MATERIAL <- (CLEAR-G<=6, LENGTH<=30, PURPOSE<=6, TYPE<=6) [RHS<=3]` | #3274 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3278 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, SPAN<=5) [RHS<=3]` | #3330 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3296 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, REL-L<=0, SPAN<=5) [RHS<=3]` | #3285 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3303 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, RIVER<=6, SPAN<=3) [RHS<=3]` | #3304, #3321 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3326 `MATERIAL <- (CLEAR-G<=6, LENGTH<=30, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #3305, #3343, #3344 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #3369 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #3391, #3412, #3413, #3414, #3497, #3643, #3644 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #3390 `MATERIAL <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=0]` | #3377, #3378, #3387, #3388, #3409, #3410, #3420, #3421, #3422, #3425, #3436, #3440, #3517, #3518, #3522, #3541, #3565, #3571, #3625, #3626, #3650, #3665, #3666 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #3512 `MATERIAL <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=0]` | #3386, #3470, #3577, #3605, #3656, #3673, #3680 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #3669 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, TYPE<=5) [RHS<=0]` | #3392, #3621, #3641 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #3418 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3491, #3492, #3493, #3549, #3560, #3589, #3590, #3659, #3660 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 0 | #3455 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #3423, #3639 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3561 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, REL-L<=6, TYPE<=5) [RHS<=0]` | #3563 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3562 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #3645 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3707 `SPAN <- (LENGTH<=60, LOCATION<=3, REL-L<=0) [RHS<=6]` | #3687, #3690, #3691, #3708, #3740 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #3688 `SPAN <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, T-OR-D<=6, TYPE<=6) [RHS<=6]` | #3736, #3768, #3827 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #3783 `SPAN <- (CLEAR-G<=6, ERECTED<=0, LOCATION<=6) [RHS<=6]` | #3702 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3770 `SPAN <- (LENGTH<=60, LOCATION<=1) [RHS<=6]` | #3706, #3771, #3816, #3841 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=SPAN, soglia 6 | #3756 `SPAN <- (ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, TYPE<=6) [RHS<=6]` | #3723, #3767, #3786, #3790, #3805 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3734 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #3794 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3739 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #3741 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3842 `SPAN <- (ID<=1, LENGTH<=60, LOCATION<=4) [RHS<=6]` | #3742, #3828 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3758 `SPAN <- (LOCATION<=0, MATERIAL<=4, PURPOSE<=6, T-OR-D<=6, TYPE<=6) [RHS<=6]` | #3826, #3836 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #4071 `SPAN <- (ID<=1, LENGTH<=0, LOCATION<=1) [RHS<=0]` | #3855, #3891, #3941, #3956, #3985, #4007, #4016, #4020 | condizione ridondante × 8 |
| RHS=SPAN, soglia 0 | #3871 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=1, PURPOSE<=6, REL-L<=6, TYPE<=6) [RHS<=0]` | #3948, #3955, #4043, #4055 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=SPAN, soglia 0 | #4073 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=0, TYPE<=6) [RHS<=0]` | #3947, #4075 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4110 `REL-L <- (LANES<=0.6, LOCATION<=0, MATERIAL<=4) [RHS<=2]` | #4088 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4091 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4170, #4221 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #4156 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=6, T-OR-D<=6) [RHS<=2]` | #4093, #4239 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4145 `REL-L <- (ID<=1, LANES<=0.6, MATERIAL<=4, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4094 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4241 `REL-L <- (ERECTED<=2, LENGTH<=60) [RHS<=2]` | #4095, #4107, #4118, #4134, #4139, #4158, #4216, #4222, #4231 | condizione ridondante × 9 |
| RHS=REL-L, soglia 2 | #4096 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=6, SPAN<=6) [RHS<=2]` | #4225 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4119 `REL-L <- (ERECTED<=6, LENGTH<=60, TYPE<=4) [RHS<=2]` | #4099, #4208, #4233 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4100 `REL-L <- (CLEAR-G<=6, LANES<=0.6, RIVER<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4122 `REL-L <- (CLEAR-G<=6, LENGTH<=10, SPAN<=5, TYPE<=6) [RHS<=2]` | #4102, #4123 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4104 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #4211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4106 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4177, #4197 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4144 `REL-L <- (LANES<=0.6, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #4109, #4140, #4173, #4175, #4242 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #4169 `REL-L <- (LENGTH<=40, LOCATION<=6, SPAN<=5, TYPE<=6) [RHS<=2]` | #4112 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4196 `REL-L <- (ID<=1, LANES<=0.6, LOCATION<=4, MATERIAL<=4, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4113 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4124 `REL-L <- (ERECTED<=6, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4238 `REL-L <- (ERECTED<=4, LENGTH<=60, PURPOSE<=6) [RHS<=2]` | #4127, #4135, #4205, #4217 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #4130 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, SPAN<=6) [RHS<=2]` | #4142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4184 `REL-L <- (ERECTED<=2, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=2]` | #4137 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4141 `REL-L <- (ERECTED<=6, LOCATION<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4182, #4200, #4214 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4146 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #4187 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4148 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=5) [RHS<=2]` | #4162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4149 `REL-L <- (ERECTED<=5, LOCATION<=4, MATERIAL<=4, T-OR-D<=6) [RHS<=2]` | #4154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4189 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=6) [RHS<=2]` | #4152, #4188, #4227, #4228, #4229 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4153 `REL-L <- (ID<=1, LANES<=0.6, LOCATION<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4178, #4201 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #4193 `REL-L <- (LENGTH<=60, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #4155 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4157 `REL-L <- (LENGTH<=60, MATERIAL<=4, RIVER<=6, T-OR-D<=6) [RHS<=2]` | #4190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4161 `REL-L <- (ERECTED<=0, PURPOSE<=6, RIVER<=6) [RHS<=2]` | #4219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4204 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=2]` | #4236 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4234 `REL-L <- (LANES<=0.6, MATERIAL<=4, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=2]` | #4224 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4264 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=3, T-OR-D<=6, TYPE<=4) [RHS<=1]` | #4243, #4256, #4267, #4301, #4324, #4326, #4330, #4340, #4342, #4374, #4401, #4442, #4446 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #4287 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #4247, #4258, #4259, #4263, #4268, #4272, #4273, #4279, #4282, #4283, #4289, #4308, #4309, #4311, #4315, #4316, #4321, #4325, #4336, #4344, #4347, #4349, #4353, #4360, #4362, #4364, #4376, #4379, #4381, #4393, #4397, #4402, #4409, #4411, #4413, #4414, #4431, #4432, #4434, #4438, #4444, #4448, #4454, #4455, #4456, #4469 | condizione ridondante × 42; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 1 | #4266 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=6, T-OR-D<=6, TYPE<=5) [RHS<=1]` | #4248, #4312, #4334, #4341, #4343, #4355, #4356, #4375, #4377, #4403, #4445, #4465 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=REL-L, soglia 1 | #4408 `REL-L <- (ERECTED<=6, ID<=1, LANES<=0.6, LOCATION<=2, SPAN<=5) [RHS<=1]` | #4252, #4275 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #4265 `REL-L <- (ERECTED<=4, ID<=1, LOCATION<=4, T-OR-D<=6, TYPE<=5) [RHS<=1]` | #4257, #4300, #4302, #4329, #4331, #4339, #4351, #4363, #4378, #4420, #4443, #4447 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #4278 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=6, SPAN<=6, TYPE<=5) [RHS<=1]` | #4276, #4280, #4314, #4333, #4371, #4391, #4404, #4417, #4418, #4428, #4430 | condizione ridondante × 11 |
| RHS=REL-L, soglia 1 | #4366 `REL-L <- (ERECTED<=0, ID<=1, RIVER<=6, T-OR-D<=6) [RHS<=1]` | #4281, #4429, #4440 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #4288 `REL-L <- (ERECTED<=1, ID<=1, LANES<=0.6, RIVER<=6, SPAN<=6, T-OR-D<=6) [RHS<=1]` | #4319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4370 `REL-L <- (ERECTED<=0, LENGTH<=60, TYPE<=6) [RHS<=1]` | #4293, #4317, #4373, #4382, #4383, #4384, #4390, #4399, #4421, #4441, #4458 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #4296 `REL-L <- (ERECTED<=6, ID<=1, LENGTH<=60, TYPE<=4) [RHS<=1]` | #4299, #4365, #4398 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4407 `REL-L <- (ERECTED<=1, ID<=1, LANES<=0.6, LOCATION<=4, SPAN<=6) [RHS<=1]` | #4297, #4298, #4307, #4354, #4425, #4426, #4470 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #4313 `REL-L <- (ERECTED<=6, ID<=1, LANES<=0.6, RIVER<=6, SPAN<=5, TYPE<=5) [RHS<=1]` | #4392 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4406 `REL-L <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LANES<=0.6, TYPE<=5) [RHS<=1]` | #4466 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4503 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=2, PURPOSE<=6, SPAN<=6, TYPE<=5) [RHS<=0]` | #4476, #4754 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #4477 `REL-L <- (ERECTED<=0, ID<=1, PURPOSE<=6, RIVER<=6, T-OR-D<=6) [RHS<=0]` | #4590, #4596 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #4487 `REL-L <- (ERECTED<=6, ID<=1, LANES<=0.6, LOCATION<=2, MATERIAL<=4, T-OR-D<=6) [RHS<=0]` | #4509, #4629, #4630, #4659, #4682 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #4507 `REL-L <- (ERECTED<=0, LOCATION<=3, MATERIAL<=4, TYPE<=6) [RHS<=0]` | #4488, #4489, #4495, #4504, #4506, #4511, #4512, #4520, #4533, #4583, #4588, #4597, #4603, #4609, #4615, #4617, #4618, #4632, #4633, #4642, #4645, #4646, #4649, #4650, #4654, #4668, #4671, #4675, #4680, #4708, #4709, #4718, #4732, #4733, #4739, #4746, #4749, #4756, #4760, #4761, #4762, #4764, #4782, #4784, #4785, #4802, #4804, #4808 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 0 | #4496 `REL-L <- (CLEAR-G<=6, ERECTED<=6, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=0]` | #4549, #4571, #4592, #4737 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #4517 `REL-L <- (ERECTED<=0, ID<=1, LANES<=0.6, LENGTH<=60) [RHS<=0]` | #4550, #4553, #4577, #4582, #4587, #4594, #4601, #4611, #4620, #4663, #4672, #4674, #4678, #4686, #4692, #4699, #4705, #4717, #4742, #4753, #4766, #4767, #4776, #4779, #4792, #4795, #4797, #4803, #4811 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 14 |
| RHS=REL-L, soglia 0 | #4579 `REL-L <- (LANES<=0.6, LOCATION<=0, MATERIAL<=2, T-OR-D<=6) [RHS<=0]` | #4525, #4704, #4796 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4526 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=1, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #4710, #4727, #4745 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4532 `REL-L <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LANES<=0.6, PURPOSE<=6, SPAN<=6, TYPE<=5) [RHS<=0]` | #4715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4627 `REL-L <- (ERECTED<=6, ID<=1, LANES<=0.6, LOCATION<=2, PURPOSE<=6, T-OR-D<=6) [RHS<=0]` | #4660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4644 `REL-L <- (CLEAR-G<=6, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #4771 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4971 `TYPE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, RIVER<=1, T-OR-D<=6) [RHS<=6]` | #4825 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4932 `TYPE <- (ERECTED<=0, LANES<=0.6, REL-L<=0) [RHS<=6]` | #4828, #4831, #4855, #4859, #4877, #4878, #4885, #4891, #4899, #4910, #4912, #4928, #4943, #4958, #4962, #4980 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #4909 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #4829, #4842, #4890, #4969, #4974, #4993 | condizione ridondante × 6 |
| RHS=TYPE, soglia 6 | #4838 `TYPE <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=2) [RHS<=6]` | #4839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4843 `TYPE <- (LENGTH<=60, LOCATION<=1, REL-L<=0) [RHS<=6]` | #4844, #4866, #4867, #4882, #4883, #4919, #4921 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #4857 `TYPE <- (CLEAR-G<=6, ID<=1, LENGTH<=20, LOCATION<=6) [RHS<=6]` | #4845, #4942, #4959, #4984, #4992 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4920 `TYPE <- (CLEAR-G<=6, LENGTH<=30, LOCATION<=3, T-OR-D<=6) [RHS<=6]` | #4849, #4875 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #4944 `TYPE <- (ERECTED<=3, LENGTH<=60, REL-L<=0) [RHS<=6]` | #4865, #4898 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #4871 `TYPE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=20, RIVER<=6) [RHS<=6]` | #4978 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4924 `TYPE <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, MATERIAL<=4, T-OR-D<=6) [RHS<=6]` | #4923 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4981 `TYPE <- (ERECTED<=6, LENGTH<=60, RIVER<=1, T-OR-D<=6) [RHS<=6]` | #4982 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #5001 `TYPE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, REL-L<=1, RIVER<=1, T-OR-D<=6) [RHS<=5]` | #5028 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #5003 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1) [RHS<=5]` | #5002, #5005, #5008, #5009, #5012, #5015, #5019, #5021, #5025, #5029, #5035, #5037, #5043, #5050, #5052 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 5 | #5027 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0, RIVER<=6) [RHS<=5]` | #5042 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #5062 `TYPE <- (ERECTED<=0, ID<=1, PURPOSE<=6, RIVER<=1, T-OR-D<=6) [RHS<=0]` | #5064, #5067, #5068, #5111, #5152, #5215, #5218, #5307, #5313, #5314, #5375 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #5209 `TYPE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=0, REL-L<=1, RIVER<=6) [RHS<=0]` | #5081, #5082, #5140, #5168, #5220, #5270, #5348, #5368 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5160 `TYPE <- (ID<=2, LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0, RIVER<=6) [RHS<=0]` | #5267 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #5199 `TYPE <- (ERECTED<=2, LENGTH<=60, RIVER<=1, T-OR-D<=6) [RHS<=0]` | #5366 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5300 `TYPE <- (CLEAR-G<=6, ERECTED<=3, LENGTH<=60, REL-L<=1) [RHS<=0]` | #5233, #5257 | condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 3229 | `MATERIAL <- (T-OR-D<=6) [RHS<=5]` | 97 |
| 3230 | `MATERIAL <- (TYPE<=6) [RHS<=5]` | 161 |

Copertura: Cov(A→B) = 66.67%, Cov(B→A) = 41.61%; il minimo è 41.61%, sotto la soglia 70%. Le soglie selezionano donatori troppo diversi: restano separate.


## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5381 a 4728 regole riduce il termine quadratico di circa **1.3 volte** ((5381/4728)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 4505 regole hanno donor set vuoto: nessuna coppia asimmetrica soddisfa il LHS, oppure il RHS non ha valori mancanti su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/epsilon 0.30/bridges/bridges_28_2/soglia_6/rfd_potate_bridges_28_2_soglia_6.csv`
