# Potatura semantica delle RFD — bridges_56_4, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_bridges.csv`
- Dataset: `bridges_56_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 14711 |
| RFD dopo il pruning | 11294 |
| RFD rimosse | 3417 |
| Riduzione | 23.2% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 11294 |
| Cluster con più di una RFD | 557 |
| Cluster da una sola RFD | 10737 |
| RFD con donor set vuoto (non fuse) | 10511 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.70x |

## Lettura del risultato

La riduzione è 23.2% (3417 regole su 14711). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 557 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=MATERIAL, soglia RHS=3. Cluster di 2 regole; rappresentante scelta: #9310 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=6, SPAN<=3) [RHS<=3]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 9177 | `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=6, RIVER<=11, SPAN<=5) [RHS<=3]` | 5 | 12 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 9310 | `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=6, SPAN<=3) [RHS<=3]` | 4 | 12 | 0.0000 | 0.0000 | **rappresentante** |

La regola #9177 ha 5 attributi LHS contro 4 di #9310, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=MATERIAL, soglia RHS=0. Cluster di 20 regole; rappresentante scelta: #9878 `MATERIAL <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=80, REL-L<=1, RIVER<=11) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 9790 | `MATERIAL <- (LANES<=1.2, LENGTH<=120, LOCATION<=11, REL-L<=0, TYPE<=5) [RHS<=0]` | 5 | 6 | 3.4333 | 0.1667 | sbilanciata (somma distanze 3.4333 contro 0.6667) |
| 9878 | `MATERIAL <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=80, REL-L<=1, RIVER<=11) [RHS<=0]` | 5 | 8 | 0.6667 | 0.0000 | **rappresentante** |
| 10130 | `MATERIAL <- (LANES<=1.2, LENGTH<=120, REL-L<=0, RIVER<=11, TYPE<=5) [RHS<=0]` | 5 | 6 | 3.4333 | 0.1667 | sbilanciata (somma distanze 3.4333 contro 0.6667) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #9878 ha la somma di distanze minima (0.6667). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #9790 (3.4333). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 12 | #2614 `LOCATION <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=7) [RHS<=12]` | #2507, #2518, #2604, #2613, #2654, #2689, #2691, #2704, #2751, #2756, #2763, #2783 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 12 | #2508 `LOCATION <- (LANES<=1.2, LENGTH<=80, RIVER<=1, T-OR-D<=12) [RHS<=12]` | #2512, #2513, #2544, #2576, #2605, #2612, #2633, #2675, #2677, #2701, #2714, #2740, #2761 | condizione ridondante × 13 |
| RHS=LOCATION, soglia 12 | #2509 `LOCATION <- (CLEAR-G<=12, ERECTED<=4, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=12]` | #2781 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2515 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=12]` | #2608, #2624, #2717, #2718, #2768, #2774 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #2552 `LOCATION <- (LANES<=1.2, LENGTH<=110, REL-L<=1, RIVER<=1) [RHS<=12]` | #2516, #2572, #2577, #2599, #2600, #2606, #2620, #2638, #2645, #2676, #2684, #2694, #2703, #2720, #2722, #2732, #2733, #2734, #2735, #2747, #2777 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #2519 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=12]` | #2622, #2655, #2706, #2755, #2762 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=LOCATION, soglia 12 | #2665 `LOCATION <- (ERECTED<=6, LANES<=1.2, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #2520, #2555, #2710 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #2563 `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=90, REL-L<=0, T-OR-D<=12, TYPE<=5) [RHS<=12]` | #2770, #2773, #2785 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #2565 `LOCATION <- (CLEAR-G<=12, ID<=2, LENGTH<=50, REL-L<=0, T-OR-D<=12, TYPE<=5) [RHS<=12]` | #2564, #2610 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2566 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5) [RHS<=12]` | #2567, #2601, #2650, #2702, #2729 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2603 `LOCATION <- (ID<=2, LENGTH<=70, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=12]` | #2642, #2643, #2730 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2696 `LOCATION <- (CLEAR-G<=12, LENGTH<=10, REL-L<=0, TYPE<=7) [RHS<=12]` | #2607, #2658, #2716 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #2617 `LOCATION <- (ERECTED<=1, LANES<=1.2, RIVER<=1, TYPE<=4) [RHS<=12]` | #2707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2786 `LOCATION <- (CLEAR-G<=12, LENGTH<=30, PURPOSE<=6, REL-L<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #2865, #2887, #2891, #2898 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2810 `LOCATION <- (ERECTED<=12, LENGTH<=50, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=11]` | #2795, #2832, #2857, #2880, #2917 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 11 | #2883 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, REL-L<=0, TYPE<=6) [RHS<=11]` | #2801, #2904 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #2802 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=40, PURPOSE<=6, REL-L<=1, TYPE<=6) [RHS<=11]` | #2845, #2901 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #2884 `LOCATION <- (CLEAR-G<=12, LENGTH<=50, PURPOSE<=6, SPAN<=3, T-OR-D<=12, TYPE<=6) [RHS<=11]` | #2804, #2885, #2886 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2833 `LOCATION <- (ERECTED<=1, LANES<=1.2, REL-L<=1, RIVER<=1) [RHS<=11]` | #2805, #2899, #2912 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 11 | #2841 `LOCATION <- (LENGTH<=40, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=11]` | #2828 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2849 `LOCATION <- (ERECTED<=5, LANES<=1.2, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=11]` | #2850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2868 `LOCATION <- (ERECTED<=7, LANES<=1.2, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=11]` | #2852 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #2931 `LOCATION <- (ERECTED<=0, LANES<=1.2, RIVER<=1) [RHS<=10]` | #2933, #2953, #2969 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #2949 `LOCATION <- (ERECTED<=7, LANES<=1.2, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=10]` | #2944 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #2966 `LOCATION <- (ERECTED<=5, LANES<=1.2, MATERIAL<=4, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=10]` | #2967 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 9 | #2984 `LOCATION <- (LANES<=1.2, LENGTH<=40, RIVER<=11, TYPE<=6) [RHS<=9]` | #2981 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 9 | #2990 `LOCATION <- (ERECTED<=1, LANES<=1.2, MATERIAL<=4, REL-L<=0, RIVER<=1) [RHS<=9]` | #2982 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #3004 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=8]` | #3046, #3057, #3058, #3079 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 8 | #3040 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=8]` | #3006, #3031, #3082 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 8 | #3009 `LOCATION <- (CLEAR-G<=12, ID<=2, LENGTH<=50, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=8]` | #3086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #3023 `LOCATION <- (LANES<=1.2, LENGTH<=50, RIVER<=11, TYPE<=5) [RHS<=8]` | #3038, #3070, #3071 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 8 | #3045 `LOCATION <- (CLEAR-G<=12, ID<=2, LENGTH<=50, PURPOSE<=6, SPAN<=3, T-OR-D<=12, TYPE<=6) [RHS<=8]` | #3064, #3078, #3085 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 7 | #3434 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=40, PURPOSE<=6) [RHS<=7]` | #3093, #3094, #3134, #3138, #3139, #3229, #3248, #3249, #3251, #3253, #3280, #3353, #3411, #3413, #3421 | condizione ridondante × 15 |
| RHS=LOCATION, soglia 7 | #3234 `LOCATION <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=7]` | #3096, #3122, #3132, #3181, #3182, #3196, #3199, #3207, #3224, #3242, #3323, #3324, #3328, #3348, #3350, #3363, #3365, #3377, #3398, #3400, #3435 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3099 `LOCATION <- (LANES<=1.2, LENGTH<=40, RIVER<=1, T-OR-D<=12) [RHS<=7]` | #3156, #3165, #3176, #3186, #3226, #3276, #3364, #3370, #3431 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3100 `LOCATION <- (LANES<=1.2, LENGTH<=20, RIVER<=11, T-OR-D<=12) [RHS<=7]` | #3289, #3290 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #3268 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=40, PURPOSE<=6, TYPE<=4) [RHS<=7]` | #3112, #3125, #3126, #3195, #3216, #3245, #3247, #3321, #3322, #3405, #3406 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 7 | #3396 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, REL-L<=0, TYPE<=5) [RHS<=7]` | #3113, #3114, #3140, #3173, #3214, #3215, #3231, #3246, #3269, #3272, #3352, #3418, #3419 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=LOCATION, soglia 7 | #3346 `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=30, PURPOSE<=6, TYPE<=5) [RHS<=7]` | #3127, #3183, #3319, #3402 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #3174 `LOCATION <- (LENGTH<=20, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=7]` | #3163, #3403 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #3184 `LOCATION <- (LANES<=1.2, LENGTH<=40, RIVER<=11, TYPE<=5) [RHS<=7]` | #3192, #3228, #3266, #3325, #3342, #3389 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3329 `LOCATION <- (CLEAR-G<=12, LENGTH<=10, REL-L<=0, TYPE<=6) [RHS<=7]` | #3250, #3282, #3395, #3408 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #3399 `LOCATION <- (CLEAR-G<=12, LENGTH<=20, PURPOSE<=6, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=7]` | #3281, #3397 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #3337 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=40, PURPOSE<=6, RIVER<=12, SPAN<=5, TYPE<=6) [RHS<=7]` | #3410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3457 `LOCATION <- (ERECTED<=12, LANES<=1.2, LENGTH<=50, MATERIAL<=2, RIVER<=1) [RHS<=6]` | #3444, #3601, #3626, #3654, #3715, #3774, #3777 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #3460 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=60, REL-L<=0, SPAN<=5) [RHS<=6]` | #3577, #3585, #3588, #3594, #3662, #3664, #3728, #3731, #3789, #3806, #3890, #3892 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3510 `LOCATION <- (ERECTED<=1, ID<=1, LANES<=1.2, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=6]` | #3605 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #3724 `LOCATION <- (CLEAR-G<=12, LENGTH<=30, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=6]` | #3518, #3561, #3562, #3572, #3576, #3589, #3595, #3609, #3610, #3663, #3725, #3727, #3730, #3756, #3757, #3788, #3839, #3848 | condizione ridondante × 18 |
| RHS=LOCATION, soglia 6 | #3673 `LOCATION <- (CLEAR-G<=12, ERECTED<=8, LANES<=1.2, LENGTH<=120, REL-L<=0, TYPE<=6) [RHS<=6]` | #3803, #3818 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 5 | #3947 `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=5]` | #3898, #3968, #3975, #3977, #4019, #4032, #4047 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 5 | #3954 `LOCATION <- (CLEAR-G<=12, LENGTH<=10, REL-L<=0, TYPE<=5) [RHS<=5]` | #3913, #3916, #4021, #4022, #4024, #4072, #4073 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 5 | #3945 `LOCATION <- (CLEAR-G<=12, LENGTH<=20, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=5]` | #3919, #3978, #4035 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #4153 `LOCATION <- (ERECTED<=12, LANES<=1.2, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=4]` | #4094, #4130, #4175, #4185, #4206, #4208, #4219, #4240, #4254, #4263, #4271, #4290, #4293, #4327, #4349, #4351 | condizione ridondante × 16 |
| RHS=LOCATION, soglia 4 | #4169 `LOCATION <- (CLEAR-G<=12, LENGTH<=0, REL-L<=0, TYPE<=6) [RHS<=4]` | #4267 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #4280 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=70, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=4]` | #4256, #4281, #4312, #4313 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #4466 `LOCATION <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=0, RIVER<=11) [RHS<=3]` | #4387, #4416 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 3 | #4406 `LOCATION <- (CLEAR-G<=12, LENGTH<=0, REL-L<=0, SPAN<=5, TYPE<=6) [RHS<=3]` | #4410, #4507 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 3 | #4412 `LOCATION <- (CLEAR-G<=12, LENGTH<=0, REL-L<=0, TYPE<=5) [RHS<=3]` | #4429, #4470, #4492, #4493, #4533 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 3 | #4491 `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=0, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #4526 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #4635 `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=0, PURPOSE<=6, REL-L<=0) [RHS<=2]` | #4574, #4608, #4653, #4655, #4687, #4718 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 8 | #4840 `PURPOSE <- (TYPE<=12) [RHS<=8]` | #4838, #4839, #4843, #4844, #4845, #4847, #4848 | sbilanciata × 7 |
| RHS=PURPOSE, soglia 7 | #4850 `PURPOSE <- (ERECTED<=6, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=7]` | #4851, #4988, #5017 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4979 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #4852, #4854, #4866, #4892, #4900, #4934, #4950, #4956 | condizione ridondante × 8 |
| RHS=PURPOSE, soglia 7 | #4853 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #4862, #4870, #4888, #4973 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4857 `PURPOSE <- (ERECTED<=0, ID<=1) [RHS<=7]` | #4881, #4906, #4918, #5000 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #4858 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, RIVER<=11, T-OR-D<=12) [RHS<=7]` | #4895, #4911, #4922, #4962, #4963, #4998, #4999 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #5014 `PURPOSE <- (ERECTED<=6, LOCATION<=12, SPAN<=3) [RHS<=7]` | #4859, #4945, #4964 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #4978 `PURPOSE <- (ERECTED<=3, LOCATION<=9, TYPE<=7) [RHS<=7]` | #4861, #4903, #4985, #5013 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #4863 `PURPOSE <- (ERECTED<=3, LENGTH<=120, SPAN<=5) [RHS<=7]` | #4885, #4891, #4989 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4864 `PURPOSE <- (ERECTED<=6, LENGTH<=40, SPAN<=5) [RHS<=7]` | #4886, #4944, #4997 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4865 `PURPOSE <- (ERECTED<=6, LENGTH<=120, SPAN<=3) [RHS<=7]` | #4986 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4867 `PURPOSE <- (LENGTH<=90, LOCATION<=1, TYPE<=4) [RHS<=7]` | #4871, #4884 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4868 `PURPOSE <- (CLEAR-G<=12, LENGTH<=90, LOCATION<=0) [RHS<=7]` | #4883, #4896, #4899, #4949 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #4872 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #4975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4960 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, LOCATION<=9) [RHS<=7]` | #4873, #4874, #4878, #4879, #4914, #4953, #4967 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #4875 `PURPOSE <- (ERECTED<=2, LOCATION<=12, MATERIAL<=2) [RHS<=7]` | #4958 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4877 `PURPOSE <- (ERECTED<=3, ID<=1, RIVER<=11, T-OR-D<=12) [RHS<=7]` | #4935, #4936, #4937, #4954 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #5029 `PURPOSE <- (ERECTED<=1, LENGTH<=120) [RHS<=7]` | #4889, #4946, #5004, #5030 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4938 `PURPOSE <- (ERECTED<=12, ID<=1, LENGTH<=120, TYPE<=3) [RHS<=7]` | #4890, #4930, #5022 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5024 `PURPOSE <- (ERECTED<=6, RIVER<=11, SPAN<=3) [RHS<=7]` | #4893, #4909, #4961, #5010, #5023 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #4894 `PURPOSE <- (ERECTED<=12, RIVER<=11, SPAN<=12, TYPE<=5) [RHS<=7]` | #4910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4897 `PURPOSE <- (LENGTH<=20, LOCATION<=12, MATERIAL<=2) [RHS<=7]` | #5025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4901 `PURPOSE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #4908 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4976 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #4902, #4952 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4925 `PURPOSE <- (CLEAR-G<=12, ERECTED<=2, RIVER<=11) [RHS<=7]` | #4915, #4957 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #4919 `PURPOSE <- (ERECTED<=2, LOCATION<=12, MATERIAL<=4, REL-L<=0) [RHS<=7]` | #5001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4920 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #4942, #5020 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #4921 `PURPOSE <- (ERECTED<=4, RIVER<=11, T-OR-D<=12, TYPE<=5) [RHS<=7]` | #5003 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4924 `PURPOSE <- (ERECTED<=4, LOCATION<=12, MATERIAL<=2, T-OR-D<=12) [RHS<=7]` | #4931 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4926 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, ID<=1, LOCATION<=9) [RHS<=7]` | #4940, #4968, #4969, #4993 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 7 | #4927 `PURPOSE <- (CLEAR-G<=12, ERECTED<=2, ID<=1, LOCATION<=12) [RHS<=7]` | #4941, #4970, #4994 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #4932 `PURPOSE <- (ERECTED<=12, LOCATION<=12, MATERIAL<=2, SPAN<=12) [RHS<=7]` | #4965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5007 `PURPOSE <- (LENGTH<=40, REL-L<=0, TYPE<=5) [RHS<=7]` | #4947, #5009 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4948 `PURPOSE <- (LENGTH<=20, LOCATION<=0) [RHS<=7]` | #4951, #4992 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4974 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=4) [RHS<=7]` | #4971, #4995 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #5008 `PURPOSE <- (LENGTH<=40, REL-L<=1, TYPE<=4) [RHS<=7]` | #4972 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #5053 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=2, MATERIAL<=4, TYPE<=7) [RHS<=6]` | #5042, #5043, #5054, #5056, #5057, #5059, #5060, #5062, #5064, #5065, #5068 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 6 | #5063 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=2, T-OR-D<=12, TYPE<=6) [RHS<=6]` | #5058 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 4 | #5073 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #5074, #5095, #5099, #5100 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #5083 `PURPOSE <- (ERECTED<=1, ID<=1, LOCATION<=4, MATERIAL<=4, TYPE<=7) [RHS<=4]` | #5097, #5101 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 4 | #5093 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, T-OR-D<=12, TYPE<=6) [RHS<=4]` | #5089, #5090, #5091 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #5203 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=0) [RHS<=0]` | #5109, #5244, #5245, #5315, #5363, #5365, #5417, #5492, #5530, #5553, #5745, #5759, #5802, #5803, #5813, #5823 | condizione ridondante × 16 |
| RHS=PURPOSE, soglia 0 | #5153 `PURPOSE <- (ERECTED<=0, MATERIAL<=4, RIVER<=12, TYPE<=4) [RHS<=0]` | #5110, #5191, #5250, #5284, #5298, #5546, #5547, #5616, #5666, #5667, #5795 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5113 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=120, LOCATION<=4) [RHS<=0]` | #5376 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #5124 `PURPOSE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=70, LOCATION<=3, RIVER<=11) [RHS<=0]` | #5142, #5597 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5331 `PURPOSE <- (LANES<=1.2, LENGTH<=40, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #5125, #5261, #5262, #5265, #5280, #5486, #5531, #5684, #5731, #5733, #5746, #5747, #5748, #5785, #5789, #5790 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5130 `PURPOSE <- (LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=0]` | #5126, #5137, #5256, #5263, #5264, #5327, #5397, #5400, #5401, #5552, #5562, #5595, #5596, #5598, #5686, #5687, #5688, #5744, #5794 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5658 `PURPOSE <- (ERECTED<=3, LOCATION<=1, MATERIAL<=4, SPAN<=12, T-OR-D<=12, TYPE<=6) [RHS<=0]` | #5128, #5233, #5236, #5237, #5320, #5321, #5523, #5524, #5525, #5526, #5659, #5774, #5777, #5778 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #5660 `PURPOSE <- (ERECTED<=6, LOCATION<=1, MATERIAL<=4, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=0]` | #5129, #5322, #5324 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #5131 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=12, TYPE<=5) [RHS<=0]` | #5683, #5739 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5132 `PURPOSE <- (ERECTED<=12, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #5197, #5219, #5249, #5310, #5311, #5367, #5380, #5381, #5382, #5383, #5421, #5487, #5489, #5625, #5633, #5639, #5650, #5651, #5664, #5728, #5827, #5828 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 0 | #5829 `PURPOSE <- (ERECTED<=0, LENGTH<=120) [RHS<=0]` | #5136, #5375 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #5143 `PURPOSE <- (ERECTED<=0, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #5147, #5149, #5152, #5170, #5172, #5475, #5476, #5514, #5621, #5645, #5646, #5691, #5693, #5694, #5697, #5761, #5811, #5816, #5817 | condizione ridondante × 19 |
| RHS=PURPOSE, soglia 0 | #5515 `PURPOSE <- (CLEAR-G<=12, ERECTED<=6, LANES<=1.2, LOCATION<=1, MATERIAL<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #5150, #5807 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5623 `PURPOSE <- (ERECTED<=11, LOCATION<=1, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #5151, #5318, #5501, #5516, #5517, #5555, #5655, #5805, #5809, #5810 | condizione ridondante × 10 |
| RHS=PURPOSE, soglia 0 | #5569 `PURPOSE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=70, LOCATION<=4, REL-L<=1) [RHS<=0]` | #5167, #5302, #5396, #5398, #5518, #5766 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=PURPOSE, soglia 0 | #5184 `PURPOSE <- (ID<=1, LOCATION<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #5291 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #5493 `PURPOSE <- (ERECTED<=12, ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #5228, #5229, #5230, #5433, #5498, #5499, #5521, #5522, #5628, #5765, #5775, #5776 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #5779 `PURPOSE <- (ERECTED<=11, ID<=1, LOCATION<=3, MATERIAL<=2, SPAN<=5, TYPE<=7) [RHS<=0]` | #5238, #5410, #5527 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #5278 `PURPOSE <- (LANES<=0.9, LENGTH<=20, REL-L<=0, T-OR-D<=12, TYPE<=7) [RHS<=0]` | #5283, #5303, #5508, #5767 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #5348 `PURPOSE <- (ID<=1, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #5288, #5289, #5339, #5361, #5391, #5418, #5573, #5752 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5654 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, SPAN<=12, T-OR-D<=12, TYPE<=6) [RHS<=0]` | #5319 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #5661 `PURPOSE <- (ERECTED<=12, LOCATION<=1, MATERIAL<=2, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=0]` | #5325 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #5326 `PURPOSE <- (LANES<=1.2, LENGTH<=20, LOCATION<=4, MATERIAL<=2) [RHS<=0]` | #5485, #5532, #5732, #5791, #5837 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5520 `PURPOSE <- (LANES<=0.9, LOCATION<=0, MATERIAL<=4) [RHS<=0]` | #5329, #5330, #5332, #5358, #5557, #5685, #5743, #5792 | condizione ridondante × 8 |
| RHS=PURPOSE, soglia 0 | #5814 `PURPOSE <- (ID<=1, LENGTH<=90, LOCATION<=0) [RHS<=0]` | #5362, #5364, #5369, #5377, #5378, #5509, #5511, #5533, #5551, #5624, #5750, #5812 | condizione ridondante × 12 |
| RHS=PURPOSE, soglia 0 | #5784 `PURPOSE <- (ERECTED<=0, ID<=1, LOCATION<=12, REL-L<=0) [RHS<=0]` | #5463, #5472, #5819, #5820, #5822 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 0 | #5550 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #5469, #5510, #5708, #5821 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #5835 `PURPOSE <- (LANES<=0.9, LENGTH<=120, LOCATION<=3, TYPE<=4) [RHS<=0]` | #5618, #5673, #5674, #5677, #5712, #5754, #5840 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5670 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, SPAN<=5, TYPE<=7) [RHS<=0]` | #5753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5710 `PURPOSE <- (LANES<=0.9, LENGTH<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #5801 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #5793 `PURPOSE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=70, LOCATION<=3) [RHS<=0]` | #5834 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5831 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #5832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 100 | #5846 `LENGTH <- (ID<=1, LOCATION<=0, REL-L<=0, SPAN<=12, TYPE<=4) [RHS<=100]` | #5844 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 90 | #5848 `LENGTH <- (ERECTED<=4, LANES<=1.2, LOCATION<=0) [RHS<=90]` | #5849, #5850, #5851 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 50 | #5903 `LENGTH <- (ID<=1, LOCATION<=0, PURPOSE<=7, REL-L<=0, TYPE<=5) [RHS<=50]` | #5897, #5899, #5900, #5901, #5908, #5909 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 50 | #5913 `LENGTH <- (CLEAR-G<=12, ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=50]` | #5902, #5904, #5911, #5912 | condizione ridondante × 4 |
| RHS=LENGTH, soglia 0 | #6006 `LENGTH <- (ERECTED<=12, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=12) [RHS<=0]` | #6039, #6073 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LENGTH, soglia 0 | #6085 `LENGTH <- (CLEAR-G<=12, ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0, T-OR-D<=12, TYPE<=4) [RHS<=0]` | #6016, #6092, #6093 | condizione ridondante × 3 |
| RHS=LENGTH, soglia 0 | #6061 `LENGTH <- (CLEAR-G<=12, ERECTED<=4, LANES<=1.2, LOCATION<=0) [RHS<=0]` | #6054, #6127, #6160 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6441 `LANES <- (CLEAR-G<=12, ERECTED<=5, LOCATION<=1, REL-L<=0, SPAN<=12, T-OR-D<=12) [RHS<=1]` | #6189, #6190, #6352, #6375, #6407, #6408, #6416, #6417, #6429, #6442, #6477, #6483, #6484 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LANES, soglia 1 | #6499 `LANES <- (ERECTED<=12, LOCATION<=0, T-OR-D<=12) [RHS<=1]` | #6194 | condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #6218 `LANES <- (CLEAR-G<=12, ERECTED<=9, LENGTH<=70, LOCATION<=6) [RHS<=1]` | #6355, #6406, #6426, #6427, #6428 | condizione ridondante × 5 |
| RHS=LANES, soglia 1 | #6220 `LANES <- (CLEAR-G<=12, ERECTED<=4, LENGTH<=70, LOCATION<=10) [RHS<=1]` | #6298, #6435, #6492, #6494 | condizione ridondante × 4 |
| RHS=LANES, soglia 1 | #6221 `LANES <- (CLEAR-G<=12, ERECTED<=5, LENGTH<=30, LOCATION<=12) [RHS<=1]` | #6493 | condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #6322 `LANES <- (ERECTED<=7, ID<=1, LENGTH<=100, MATERIAL<=4, SPAN<=5) [RHS<=1]` | #6286, #6438, #6471, #6474, #6518 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6440 `LANES <- (CLEAR-G<=12, ERECTED<=12, LOCATION<=1, REL-L<=0, SPAN<=5, T-OR-D<=12) [RHS<=1]` | #6453, #6454 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #6692 `LANES <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #6535, #6536, #6537, #6547, #6566, #6582, #6587, #6588, #6589, #6590, #6614, #6634, #6638, #6665, #6667, #6668, #6676, #6694, #6696, #6697, #6715, #6732, #6733, #6750, #6779, #6781, #6804, #6826, #6827, #6828, #6829, #6830, #6834, #6835, #6840, #6841, #6844, #6867, #6889, #6900, #6901, #6903, #6926, #6928, #6930, #6946, #6950, #6952, #6965, #6988, #6993, #6995, #6997, #7002, #7005, #7020, #7022, #7047, #7077, #7078, #7079, #7080, #7114, #7115, #7129, #7150, #7175, #7205, #7206, #7212, #7213, #7214, #7233, #7234, #7262, #7263, #7304, #7306, #7316, #7317, #7318, #7328, #7349, #7351, #7381, #7383, #7386, #7388, #7408, #7409, #7418, #7431, #7433, #7435, #7444, #7483, #7485, #7504, #7513, #7515, #7517, #7530, #7532, #7534, #7536, #7538, #7553, #7577, #7578, #7579, #7586, #7591, #7593, #7594, #7595, #7623, #7628, #7630, #7632, #7634, #7656, #7658, #7659, #7666, #7668, #7682, #7684, #7686, #7693, #7694, #7695, #7696, #7697, #7698, #7699, #7700, #7701, #7702, #7717, #7729, #7731 | condizione ridondante × 140; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #7240 `LANES <- (ERECTED<=7, LENGTH<=30, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #6559, #7496 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #7180 `LANES <- (CLEAR-G<=12, ERECTED<=9, LENGTH<=90, LOCATION<=6, TYPE<=5) [RHS<=0]` | #6560, #6570, #6597, #6598, #6609, #6669, #6712, #6970, #6971, #6972, #6973, #6975, #7064, #7166, #7167, #7168, #7169, #7181, #7182, #7183, #7235, #7236, #7237, #7238, #7239, #7243, #7244, #7245, #7288, #7299, #7314, #7315, #7344, #7373, #7410, #7412, #7415, #7438, #7439, #7440, #7441, #7487, #7599, #7602, #7703, #7705, #7706 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=LANES, soglia 0 | #6949 `LANES <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=10, SPAN<=5, TYPE<=4) [RHS<=0]` | #6613, #6633, #6637, #6664, #6675, #6693, #6695, #6705, #6725, #6749, #6778, #6780, #6791, #6805, #6843, #6845, #6868, #6899, #6924, #6927, #6929, #6931, #6951, #6954, #6966, #6991, #6994, #6996, #6998, #7004, #7019, #7021, #7023, #7128, #7149, #7163, #7176, #7211, #7231, #7232, #7256, #7283, #7305, #7309, #7325, #7348, #7350, #7380, #7382, #7384, #7387, #7389, #7429, #7432, #7434, #7436, #7445, #7484, #7486, #7505, #7514, #7516, #7529, #7531, #7533, #7535, #7537, #7539, #7580, #7584, #7585, #7590, #7592, #7622, #7624, #7629, #7631, #7633, #7647, #7657, #7665, #7667, #7681, #7683, #7685, #7687, #7716, #7718, #7730 | condizione ridondante × 83; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LANES, soglia 0 | #6635 `LANES <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #6724, #6963, #7026 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #6639 `LANES <- (CLEAR-G<=12, ERECTED<=0, ID<=1, LOCATION<=12, T-OR-D<=12, TYPE<=6) [RHS<=0]` | #6640, #7462 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #6714 `LANES <- (CLEAR-G<=12, ERECTED<=1, ID<=1, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #6734, #6992, #7161, #7162, #7246, #7338, #7406, #7443 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #6755 `LANES <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=30, LOCATION<=12) [RHS<=0]` | #6756, #6978, #7117 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #7148 `LANES <- (CLEAR-G<=12, ERECTED<=12, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=5, T-OR-D<=12) [RHS<=0]` | #6869, #7385, #7407 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #7045 `LANES <- (ERECTED<=7, ID<=1, LENGTH<=100, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #6912, #7192, #7353, #7506, #7551, #7574 | condizione ridondante × 6 |
| RHS=LANES, soglia 0 | #7712 `LANES <- (ERECTED<=12, LOCATION<=0, PURPOSE<=7, T-OR-D<=12) [RHS<=0]` | #7327 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #7733 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #7732, #7777, #7830, #7831, #7886, #7890, #7938, #8033, #8071, #8145, #8328, #8329, #8334, #8345, #8383 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8096 `CLEAR-G <- (ERECTED<=12, LENGTH<=40, TYPE<=4) [RHS<=0]` | #7734, #7737, #7816, #7843, #7844, #7869, #7870, #7873, #7997, #8000, #8001, #8098, #8121, #8123, #8185, #8186 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7736 `CLEAR-G <- (LENGTH<=120, LOCATION<=1, MATERIAL<=4, TYPE<=6) [RHS<=0]` | #8086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8111 `CLEAR-G <- (LENGTH<=10, LOCATION<=7, MATERIAL<=2) [RHS<=0]` | #7738, #7770, #7772, #7791, #7796, #7824, #7848, #7863, #7864, #7904, #7906, #7971, #7973, #7974, #8008, #8046, #8075, #8078, #8087, #8088, #8187, #8207, #8208, #8211, #8212, #8220, #8221, #8250, #8265, #8271, #8273, #8303, #8310, #8349, #8351, #8387 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7814 `CLEAR-G <- (ID<=1, LANES<=1.2, LOCATION<=0) [RHS<=0]` | #7754, #7861, #7959, #7968, #8031, #8149, #8150, #8228, #8375, #8409 | condizione ridondante × 10 |
| RHS=CLEAR-G, soglia 0 | #8095 `CLEAR-G <- (ERECTED<=7, LENGTH<=30, TYPE<=6) [RHS<=0]` | #7761, #7795, #7815, #7834, #7856, #7928, #8110, #8128, #8337, #8412, #8413 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7905 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #7771, #7780, #7801, #7823, #8045, #8076, #8274, #8350 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7878 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #7778, #7896, #7964, #8003, #8288, #8352, #8380 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #7996 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #7786, #8129, #8148, #8296, #8348 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8141 `CLEAR-G <- (ID<=1, LOCATION<=0, TYPE<=3) [RHS<=0]` | #7804, #7811, #8416 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #7818 `CLEAR-G <- (ERECTED<=3, ID<=1, LANES<=1.2, LOCATION<=1) [RHS<=0]` | #7897, #8218, #8261, #8276 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #8024 `CLEAR-G <- (ID<=1, LANES<=1.2, LOCATION<=1, TYPE<=4) [RHS<=0]` | #7827, #8127 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #8035 `CLEAR-G <- (LOCATION<=0, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #7851, #8092 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #8062 `CLEAR-G <- (LENGTH<=70, LOCATION<=1, REL-L<=0) [RHS<=0]` | #7852, #8009, #8010, #8063, #8074, #8079, #8085, #8113, #8114, #8247, #8266, #8272, #8354, #8397 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #7894 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #7908, #7963, #8025, #8047, #8166, #8344, #8346, #8384, #8388 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #8037 `CLEAR-G <- (ID<=1, LENGTH<=70, LOCATION<=7, REL-L<=0) [RHS<=0]` | #7907, #7929, #7975, #8210, #8414 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #8275 `CLEAR-G <- (ERECTED<=3, LANES<=1.2, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #7956, #7983, #8068, #8188 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #7976 `CLEAR-G <- (LANES<=1.2, LOCATION<=1, MATERIAL<=4, REL-L<=12, TYPE<=5) [RHS<=0]` | #8374 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8043 `CLEAR-G <- (ERECTED<=12, LANES<=0.9, LOCATION<=0) [RHS<=0]` | #8302, #8314 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #8224 `CLEAR-G <- (ERECTED<=12, LANES<=0.9, LOCATION<=1, T-OR-D<=12) [RHS<=0]` | #8064 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8183 `CLEAR-G <- (LANES<=1.2, LOCATION<=1, REL-L<=12, SPAN<=5, TYPE<=4) [RHS<=0]` | #8184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8240 `CLEAR-G <- (ERECTED<=7, LANES<=1.2, LOCATION<=1, T-OR-D<=12, TYPE<=7) [RHS<=0]` | #8343 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8283 `CLEAR-G <- (ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=4, T-OR-D<=12) [RHS<=0]` | #8357 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8554 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=4, REL-L<=1) [RHS<=0]` | #8433, #8509, #8510, #8511, #8519, #8529, #8551, #8569, #8603, #8614, #8650, #8651, #8670, #8671, #8679, #8681, #8682, #8697, #8708, #8709, #8721, #8742, #8743, #8757, #8804, #8806, #8820, #8833, #8860, #8862, #8882, #8890, #8904, #8905, #8921, #8928, #8982, #9001, #9021, #9022, #9072, #9073, #9085, #9098 | condizione ridondante × 39; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #8434 `T-OR-D <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8451 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #8435, #8559, #8655, #8689, #8842, #9060, #9101 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8437 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=12, PURPOSE<=6, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #9033 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8471 `T-OR-D <- (ERECTED<=2, LOCATION<=4, PURPOSE<=6, REL-L<=1, SPAN<=12) [RHS<=0]` | #8438, #8443, #8446, #8472, #8515, #8620, #8711, #8792, #8973, #9032 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #8440 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=11, SPAN<=5) [RHS<=0]` | #8481, #8485, #8496, #8522, #8546, #8611, #8636, #8930 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8441 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #9086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8524 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #8450, #8505, #8740, #8879 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8452 `T-OR-D <- (LENGTH<=0, LOCATION<=12, TYPE<=5) [RHS<=0]` | #8453, #8644, #8690, #8724, #8756, #8790, #8917, #8990, #9028, #9061 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8454 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=4, PURPOSE<=6, REL-L<=12, TYPE<=5) [RHS<=0]` | #8595, #8845, #8993 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8455 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=9, PURPOSE<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #8456, #8477, #8497, #8596, #8684, #8814, #8846, #8994, #9040 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8458 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=120, LOCATION<=7) [RHS<=0]` | #8626, #8663, #8677 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8805 `T-OR-D <- (LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=0]` | #8462, #8720, #8880, #9052 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8577 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=7, TYPE<=5) [RHS<=0]` | #8463, #8727, #8953 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8575 `T-OR-D <- (ERECTED<=9, LENGTH<=120, LOCATION<=12, TYPE<=5) [RHS<=0]` | #8464, #8612, #8773, #8872, #8875, #8926, #8940, #9024, #9092, #9097 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8465 `T-OR-D <- (CLEAR-G<=12, ERECTED<=9, LENGTH<=100, LOCATION<=12, TYPE<=6) [RHS<=0]` | #8613, #8873, #8927, #9023, #9093 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8576 `T-OR-D <- (ERECTED<=11, LENGTH<=70, LOCATION<=12, TYPE<=5) [RHS<=0]` | #8466, #8581 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8572 `T-OR-D <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=40) [RHS<=0]` | #8468, #8504, #8552, #8610, #8661, #8717, #8723, #8747, #8839, #8866, #9053, #9088, #9089 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=T-OR-D, soglia 0 | #8469 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=3, REL-L<=1, SPAN<=5) [RHS<=0]` | #9002 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8780 `T-OR-D <- (ERECTED<=1, LENGTH<=120, TYPE<=6) [RHS<=0]` | #8476, #8533, #8580, #8602, #8941 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #8478 `T-OR-D <- (ID<=1, LANES<=1.2, PURPOSE<=6, REL-L<=1, RIVER<=11, SPAN<=12, TYPE<=4) [RHS<=0]` | #8894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8824 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=12, REL-L<=0, SPAN<=3, TYPE<=4) [RHS<=0]` | #8479 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8768 `T-OR-D <- (LANES<=1.2, LENGTH<=120, RIVER<=1, TYPE<=5) [RHS<=0]` | #8483, #8486, #8501, #8583, #8584, #8943 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #8769 `T-OR-D <- (LANES<=1.2, LENGTH<=50, RIVER<=12, TYPE<=4) [RHS<=0]` | #8484, #8487, #8502, #8585, #8767, #8770, #8918, #8944, #9099 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8492 `T-OR-D <- (ERECTED<=9, ID<=1, LANES<=1.2, LENGTH<=120) [RHS<=0]` | #8508, #8627, #8628, #8669, #8761, #8992, #9016 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8494 `T-OR-D <- (CLEAR-G<=12, LENGTH<=40, LOCATION<=11, TYPE<=5) [RHS<=0]` | #8594, #9043 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8495 `T-OR-D <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=12, TYPE<=5) [RHS<=0]` | #8796 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8788 `T-OR-D <- (ERECTED<=2, LOCATION<=3, REL-L<=12, TYPE<=5) [RHS<=0]` | #8498, #8520, #8619, #8621, #8691, #8961, #8983 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8578 `T-OR-D <- (ERECTED<=12, LENGTH<=70, LOCATION<=11, TYPE<=5) [RHS<=0]` | #8503, #8507, #8548, #8722, #8857, #8936, #8942, #8945, #8950, #8952, #9035, #9051 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8849 `T-OR-D <- (ERECTED<=12, ID<=1, LENGTH<=120, LOCATION<=4) [RHS<=0]` | #8506, #8794 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8556 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=12, REL-L<=0) [RHS<=0]` | #8512, #8629, #8641, #8668, #8967, #8972 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8514 `T-OR-D <- (ERECTED<=12, ID<=1, LANES<=1.2, LENGTH<=120, LOCATION<=12) [RHS<=0]` | #8762, #8895, #8898, #9005, #9019, #9055 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8521 `T-OR-D <- (CLEAR-G<=12, ERECTED<=2, LOCATION<=7, REL-L<=12, TYPE<=4) [RHS<=0]` | #8560, #8589, #8688, #8693, #8791, #8812, #8948 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8739 `T-OR-D <- (LANES<=1.2, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #8523, #8694, #8827, #8903 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8530 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, RIVER<=11) [RHS<=0]` | #8600 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8531 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=0) [RHS<=0]` | #8703, #9079 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8801 `T-OR-D <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6, REL-L<=0, RIVER<=12) [RHS<=0]` | #8532 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8765 `T-OR-D <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | #8540 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8959 `T-OR-D <- (ERECTED<=3, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #8545, #8557, #8558, #8658, #8667, #8822, #8823, #8838, #8848, #8912, #8960, #9066, #9067, #9068 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8906 `T-OR-D <- (ID<=1, LENGTH<=30, SPAN<=5) [RHS<=0]` | #8547, #8635, #8654, #8719, #8766, #8841 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #8555 `T-OR-D <- (ERECTED<=5, LENGTH<=120, LOCATION<=12, REL-L<=1) [RHS<=0]` | #8674, #8732, #9078 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8563 `T-OR-D <- (ERECTED<=11, ID<=1, LOCATION<=4, REL-L<=1, RIVER<=12, SPAN<=5) [RHS<=0]` | #8751, #8934 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8564 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=4, REL-L<=0, RIVER<=12, SPAN<=5) [RHS<=0]` | #8935 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8939 `T-OR-D <- (ERECTED<=12, LENGTH<=120, RIVER<=1, TYPE<=5) [RHS<=0]` | #8574, #8775, #8949, #8951 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #8579 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=4, TYPE<=6) [RHS<=0]` | #9100 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8712 `T-OR-D <- (ERECTED<=3, LANES<=1.2, LOCATION<=3, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8588, #8665, #8793 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8741 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=12, REL-L<=1) [RHS<=0]` | #8593 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #9087 `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #8608, #8867, #9077 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8623 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=4, REL-L<=1, RIVER<=12, SPAN<=5) [RHS<=0]` | #8863 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8637 `T-OR-D <- (LANES<=1.2, LOCATION<=0, REL-L<=1, SPAN<=12) [RHS<=0]` | #8815, #8853 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8643 `T-OR-D <- (ERECTED<=9, LANES<=1.2, LENGTH<=120, REL-L<=1) [RHS<=0]` | #8966 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #9027 `T-OR-D <- (ERECTED<=1, ID<=1, LANES<=1.2, SPAN<=5, TYPE<=4) [RHS<=0]` | #8646, #9050 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8647 `T-OR-D <- (ERECTED<=0, ID<=1, LOCATION<=4) [RHS<=0]` | #8649, #9047, #9048 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8657 `T-OR-D <- (LANES<=1.2, LENGTH<=120, REL-L<=1, SPAN<=5, TYPE<=5) [RHS<=0]` | #8662, #8733 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8659 `T-OR-D <- (ERECTED<=12, ID<=1, REL-L<=0, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=0]` | #8798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8660 `T-OR-D <- (ERECTED<=2, ID<=1, REL-L<=0, RIVER<=11, SPAN<=12, TYPE<=4) [RHS<=0]` | #8861 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8678 `T-OR-D <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, LOCATION<=10, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #8881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8726 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=2) [RHS<=0]` | #8680, #8915, #8999 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8687 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=12, REL-L<=0, RIVER<=12, SPAN<=5, TYPE<=4) [RHS<=0]` | #9004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8871 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=8, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #8695 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8696 `T-OR-D <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=120, REL-L<=1, RIVER<=11) [RHS<=0]` | #8819, #8883, #8910, #8965, #8979 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #8707 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=12, REL-L<=1, SPAN<=5) [RHS<=0]` | #8832, #8974 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8785 `T-OR-D <- (CLEAR-G<=12, ID<=1, LENGTH<=40, LOCATION<=12) [RHS<=0]` | #8735, #8989 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8750 `T-OR-D <- (CLEAR-G<=12, ERECTED<=11, ID<=1, LOCATION<=4, PURPOSE<=5, REL-L<=1) [RHS<=0]` | #8891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8786 `T-OR-D <- (ERECTED<=2, LOCATION<=4, REL-L<=1, TYPE<=5) [RHS<=0]` | #8752, #8836, #8924, #9012 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #9026 `T-OR-D <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=7, TYPE<=4) [RHS<=0]` | #8760 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8782 `T-OR-D <- (ERECTED<=3, LENGTH<=120, TYPE<=5) [RHS<=0]` | #8858 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8787 `T-OR-D <- (ERECTED<=2, LOCATION<=7, REL-L<=1, TYPE<=4) [RHS<=0]` | #8864, #9069 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8925 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=8, SPAN<=5, TYPE<=6) [RHS<=0]` | #8795 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8852 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=7, TYPE<=5) [RHS<=0]` | #8831, #8978 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8837 `T-OR-D <- (ERECTED<=1, ID<=1, LOCATION<=12, REL-L<=0, TYPE<=4) [RHS<=0]` | #8923 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #9083 `T-OR-D <- (CLEAR-G<=12, LENGTH<=20, TYPE<=4) [RHS<=0]` | #8840, #8988, #9044 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #9007 `T-OR-D <- (ERECTED<=3, LENGTH<=120, REL-L<=1) [RHS<=0]` | #8844, #8922, #9080 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8987 `T-OR-D <- (CLEAR-G<=12, ID<=1, LENGTH<=30, TYPE<=5) [RHS<=0]` | #8868 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8874 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=10, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #9096 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8884 `T-OR-D <- (ERECTED<=3, LANES<=1.2, LOCATION<=12, SPAN<=5, TYPE<=4) [RHS<=0]` | #9076 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8920 `T-OR-D <- (LANES<=1.2, LENGTH<=120, REL-L<=1, TYPE<=4) [RHS<=0]` | #8889, #8914 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8899 `T-OR-D <- (ERECTED<=1, LANES<=1.2, SPAN<=5, TYPE<=4) [RHS<=0]` | #9094 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8902 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=10, SPAN<=5, TYPE<=5) [RHS<=0]` | #9074 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8909 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=4, REL-L<=1) [RHS<=0]` | #8929, #8969, #8970, #8971, #8981, #9014, #9075, #9095 | condizione ridondante × 8 |
| RHS=T-OR-D, soglia 0 | #9058 `T-OR-D <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, LOCATION<=2) [RHS<=0]` | #8946 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8955 `T-OR-D <- (ID<=1, LENGTH<=40, PURPOSE<=7, RIVER<=11) [RHS<=0]` | #9011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8956 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #9045 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #9046 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=4, REL-L<=1) [RHS<=0]` | #9102, #9103 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 5 | #9107 `MATERIAL <- (T-OR-D<=12) [RHS<=5]` | #9108, #9111 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #9119 `MATERIAL <- (CLEAR-G<=12, ID<=1, LOCATION<=2) [RHS<=5]` | #9116 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9420 `MATERIAL <- (ID<=1, LENGTH<=40, REL-L<=0, RIVER<=11) [RHS<=3]` | #9124, #9164, #9166, #9221, #9292, #9413, #9478, #9526 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 3 | #9128 `MATERIAL <- (ERECTED<=12, LENGTH<=20, SPAN<=5) [RHS<=3]` | #9143, #9145, #9180, #9183, #9186, #9200, #9235, #9246, #9249, #9252, #9285, #9326, #9353, #9403, #9435, #9456, #9501, #9523, #9525, #9536 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9289 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=110, REL-L<=0, SPAN<=5) [RHS<=3]` | #9129, #9139, #9140, #9167, #9168, #9169, #9206, #9207, #9351, #9430, #9431, #9500 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #9132 `MATERIAL <- (CLEAR-G<=12, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #9210, #9332, #9364, #9366, #9507 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9133 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=1) [RHS<=3]` | #9151, #9273, #9274, #9311, #9318, #9319, #9427, #9428, #9475, #9482, #9483, #9502, #9503 | condizione ridondante × 13 |
| RHS=MATERIAL, soglia 3 | #9277 `MATERIAL <- (ERECTED<=4, LENGTH<=80, LOCATION<=10) [RHS<=3]` | #9135, #9144, #9175, #9182, #9185, #9190, #9204, #9215, #9232, #9236, #9247, #9250, #9263, #9264, #9265, #9266, #9267, #9278, #9288, #9303, #9304, #9315, #9342, #9343, #9349, #9350, #9354, #9379, #9380, #9381, #9382, #9386, #9387, #9391, #9392, #9405, #9419, #9422, #9436, #9457, #9458, #9466, #9467, #9469, #9479, #9480, #9486, #9487, #9488, #9489, #9498, #9499, #9524 | condizione ridondante × 49; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 3 | #9346 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #9141, #9275, #9345, #9423, #9425, #9511 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9142 `MATERIAL <- (LENGTH<=20, RIVER<=11, SPAN<=3, T-OR-D<=12, TYPE<=7) [RHS<=3]` | #9317 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9147 `MATERIAL <- (ERECTED<=12, LENGTH<=70, PURPOSE<=6, RIVER<=11) [RHS<=3]` | #9181, #9184, #9187, #9234, #9244, #9248, #9251, #9270, #9286, #9344, #9385, #9477, #9541 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=MATERIAL, soglia 3 | #9271 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=40, REL-L<=0) [RHS<=3]` | #9148, #9165, #9297, #9298, #9356, #9357, #9373, #9375, #9376, #9377, #9446 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9461 `MATERIAL <- (LENGTH<=50, LOCATION<=7, REL-L<=0, SPAN<=5, TYPE<=7) [RHS<=3]` | #9150, #9171, #9282, #9371, #9411, #9412 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=MATERIAL, soglia 3 | #9402 `MATERIAL <- (ERECTED<=3, LANES<=1.2, LENGTH<=80) [RHS<=3]` | #9152, #9255, #9378, #9520, #9535 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #9322 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=110, LOCATION<=10) [RHS<=3]` | #9154, #9173, #9229, #9293, #9484 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #9209 `MATERIAL <- (ERECTED<=12, ID<=1, LENGTH<=70, PURPOSE<=6, RIVER<=11) [RHS<=3]` | #9157, #9333 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9217 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #9159, #9330, #9372, #9383, #9495, #9496, #9518 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 3 | #9310 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=6, SPAN<=3) [RHS<=3]` | #9177 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9341 `MATERIAL <- (ERECTED<=12, LENGTH<=110, LOCATION<=6, PURPOSE<=7) [RHS<=3]` | #9191, #9199, #9257, #9287, #9441, #9542 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #9201 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #9473 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9208 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #9416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9214 `MATERIAL <- (LENGTH<=10, LOCATION<=5, SPAN<=3, TYPE<=7) [RHS<=3]` | #9212, #9253, #9261, #9329, #9400, #9460, #9465 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 3 | #9219 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=3]` | #9220, #9231 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #9223 `MATERIAL <- (ID<=1, LENGTH<=40, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=3]` | #9227, #9290, #9307, #9444, #9471 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9320 `MATERIAL <- (ID<=1, LANES<=1.2, LENGTH<=120, REL-L<=0, RIVER<=11) [RHS<=3]` | #9225, #9355, #9504 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9406 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, PURPOSE<=6, RIVER<=11, SPAN<=3) [RHS<=3]` | #9237, #9407 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9506 `MATERIAL <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, LOCATION<=8) [RHS<=3]` | #9239, #9421 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9269 `MATERIAL <- (LANES<=1.2, LENGTH<=120, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=3]` | #9240, #9389, #9437, #9438 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9272 `MATERIAL <- (ID<=1, LOCATION<=0, REL-L<=0) [RHS<=3]` | #9245, #9259 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9492 `MATERIAL <- (CLEAR-G<=12, LENGTH<=50, PURPOSE<=6, REL-L<=12, SPAN<=3) [RHS<=3]` | #9254, #9442 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9538 `MATERIAL <- (ERECTED<=7, LENGTH<=20) [RHS<=3]` | #9256, #9280 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9445 `MATERIAL <- (LENGTH<=120, LOCATION<=7, PURPOSE<=6, REL-L<=0, SPAN<=5) [RHS<=3]` | #9260, #9462 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9276 `MATERIAL <- (LANES<=1.2, LENGTH<=120, LOCATION<=12, REL-L<=1, SPAN<=5, TYPE<=7) [RHS<=3]` | #9367, #9368, #9369, #9370 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 3 | #9540 `MATERIAL <- (ERECTED<=5, LENGTH<=30) [RHS<=3]` | #9281, #9468, #9513 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9528 `MATERIAL <- (ID<=1, LENGTH<=40, LOCATION<=10, SPAN<=3) [RHS<=3]` | #9284, #9291, #9306, #9414, #9415, #9417, #9418, #9433, #9485, #9531, #9532 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9312 `MATERIAL <- (CLEAR-G<=12, LENGTH<=30, LOCATION<=6, SPAN<=5) [RHS<=3]` | #9481 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9314 `MATERIAL <- (LENGTH<=20, LOCATION<=12, REL-L<=0) [RHS<=3]` | #9363 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9324 `MATERIAL <- (LANES<=1.2, LENGTH<=20, PURPOSE<=6, RIVER<=11, TYPE<=7) [RHS<=3]` | #9449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9331 `MATERIAL <- (CLEAR-G<=12, LOCATION<=0, REL-L<=0, SPAN<=5, TYPE<=7) [RHS<=3]` | #9365, #9508, #9509, #9534 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9347 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=3]` | #9384 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9398 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=110, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #9443 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9404 `MATERIAL <- (ERECTED<=12, LANES<=0.9, LENGTH<=120) [RHS<=3]` | #9491 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9543 `MATERIAL <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, TYPE<=7) [RHS<=3]` | #9451, #9519 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9459 `MATERIAL <- (CLEAR-G<=12, LENGTH<=30, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #9493 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9878 `MATERIAL <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=80, REL-L<=1, RIVER<=11) [RHS<=0]` | #9546, #9637, #9750, #9751, #9787, #9788, #9790, #9850, #9981, #10017, #10059, #10060, #10061, #10063, #10065, #10129, #10130, #10154, #10162 | condizione ridondante × 9; sbilanciata × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9957 `MATERIAL <- (ERECTED<=12, LENGTH<=20, TYPE<=5) [RHS<=0]` | #9550, #9556, #9562, #9569, #9578, #9580, #9594, #9595, #9596, #9597, #9598, #9599, #9600, #9601, #9602, #9603, #9604, #9605, #9606, #9607, #9608, #9644, #9646, #9659, #9660, #9661, #9662, #9694, #9696, #9701, #9707, #9708, #9709, #9710, #9718, #9733, #9759, #9760, #9763, #9770, #9771, #9772, #9796, #9797, #9802, #9803, #9804, #9805, #9806, #9808, #9809, #9812, #9813, #9846, #9847, #9848, #9851, #9883, #9884, #9885, #9886, #9887, #9908, #9909, #9921, #9978, #9989, #9991, #9993, #9994, #9996, #9997, #9998, #9999, #10006, #10007, #10014, #10022, #10023, #10024, #10042, #10075, #10077, #10078, #10079, #10080, #10081, #10092, #10094, #10095, #10136, #10137, #10140, #10148, #10149, #10171, #10172, #10173, #10174, #10175, #10176, #10223, #10224, #10225, #10227, #10239, #10240, #10241, #10242, #10243, #10244, #10251, #10252, #10256, #10257, #10258, #10259, #10263, #10268, #10273, #10276, #10277, #10278, #10297, #10301, #10310, #10311, #10312 | condizione ridondante × 128 |
| RHS=MATERIAL, soglia 0 | #9551 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #9830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9553 `MATERIAL <- (ID<=1, LENGTH<=110, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #9565, #9613, #9650, #9672, #9690, #9717, #9731, #9732, #9799, #9800, #9824, #9896, #9984, #10053, #10124, #10151, #10237 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9555 `MATERIAL <- (ERECTED<=1, LENGTH<=110, SPAN<=3) [RHS<=0]` | #9615, #9827, #9901, #10111, #10112, #10113, #10302 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #9987 `MATERIAL <- (CLEAR-G<=12, LOCATION<=0, REL-L<=0, TYPE<=4) [RHS<=0]` | #9563, #9564, #9983, #10269, #10270 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #9745 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=70, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #9566, #9636, #10052, #10150 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #9621 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=20, LOCATION<=12, PURPOSE<=7) [RHS<=0]` | #9567, #9854, #9985 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10290 `MATERIAL <- (LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=0]` | #9570, #9575, #9576, #9614, #9648, #9656, #9778, #9782, #9820, #9821, #9822, #9823, #9836, #9837, #9838, #9915, #9925, #9926, #9927, #9928, #9964, #9966, #9969, #9975, #10045, #10068, #10074, #10131, #10167, #10190, #10192, #10193, #10194, #10197, #10199, #10200, #10215, #10265 | condizione ridondante × 38 |
| RHS=MATERIAL, soglia 0 | #9738 `MATERIAL <- (LENGTH<=20, LOCATION<=12, SPAN<=3, TYPE<=4) [RHS<=0]` | #9571, #9743, #9781, #9794, #9916, #9937, #10003, #10004, #10005, #10187, #10201, #10291 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9572 `MATERIAL <- (ERECTED<=6, LENGTH<=0, RIVER<=11) [RHS<=0]` | #9579, #9593, #9643, #9645, #9684, #9695, #9706, #9735, #9828, #9857, #9866, #9890, #9907, #9920, #9955, #9973, #9992, #10011, #10015, #10038, #10043, #10204, #10228, #10261, #10296, #10308 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #9581 `MATERIAL <- (ERECTED<=2, ID<=1, LOCATION<=7, REL-L<=0, SPAN<=3) [RHS<=0]` | #9903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9585 `MATERIAL <- (ERECTED<=0, LOCATION<=12, REL-L<=0) [RHS<=0]` | #9640, #9654 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9831 `MATERIAL <- (ID<=1, LENGTH<=110, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=0]` | #9588, #9589, #9768, #9833, #9891, #9892, #9895, #9961, #10002, #10219, #10221 | condizione ridondante × 11 |
| RHS=MATERIAL, soglia 0 | #10267 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #9590, #9649, #9755, #9795, #9849, #9949, #9980, #9982, #10090, #10121, #10153, #10161, #10166, #10281 | condizione ridondante × 14 |
| RHS=MATERIAL, soglia 0 | #9592 `MATERIAL <- (LENGTH<=20, RIVER<=11, SPAN<=3, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #9942, #10055 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9609 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=110, REL-L<=0, TYPE<=5) [RHS<=0]` | #9671, #9683, #9716, #9810, #9845, #10035, #10084, #10089, #10096, #10097, #10115, #10116, #10178, #10179 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #10117 `MATERIAL <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=80, REL-L<=1, TYPE<=7) [RHS<=0]` | #9611, #9819, #10300 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9617 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=1, TYPE<=5) [RHS<=0]` | #9626, #9730, #9783, #9944, #10054, #10056, #10058, #10214, #10230 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 0 | #9697 `MATERIAL <- (ID<=1, LANES<=1.2, LENGTH<=120, REL-L<=0, TYPE<=3) [RHS<=0]` | #9623, #9749, #9811, #9855, #9945, #10110, #10293 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #9724 `MATERIAL <- (LENGTH<=40, LOCATION<=12, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #9625, #9725, #9756, #9757, #9764, #9765, #9856, #9879, #9880, #10049, #10050, #10086, #10087, #10088, #10133, #10144, #10253, #10254, #10255, #10282, #10283, #10285 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9627 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, LOCATION<=6, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #10125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9874 `MATERIAL <- (ERECTED<=12, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #9642, #9647, #9658, #9663, #9834, #9875, #9990, #10272 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9931 `MATERIAL <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=120, TYPE<=5) [RHS<=0]` | #9678, #10025, #10250, #10262 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #9737 `MATERIAL <- (LENGTH<=40, LOCATION<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #9711, #9744, #9914, #9943, #9965, #9968, #9974, #9977, #10069, #10132, #10218 | condizione ridondante × 11 |
| RHS=MATERIAL, soglia 0 | #9723 `MATERIAL <- (LENGTH<=20, LOCATION<=3, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #9712, #9713, #9789, #9792, #9882, #10064, #10138, #10163, #10284, #10303, #10305 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #10040 `MATERIAL <- (ERECTED<=12, LANES<=0.9, LENGTH<=120, TYPE<=5) [RHS<=0]` | #9719 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9728 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=12, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #10057, #10119 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9729 `MATERIAL <- (CLEAR-G<=12, LENGTH<=30, LOCATION<=3, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #9784 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9739 `MATERIAL <- (LENGTH<=10, LOCATION<=5, SPAN<=3, TYPE<=5) [RHS<=0]` | #9774, #9835, #9917, #10107 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #9741 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #9776, #9777, #9779, #10210, #10211, #10213, #10247, #10248, #10264 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=MATERIAL, soglia 0 | #9753 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #10009, #10010 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #10299 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, TYPE<=5) [RHS<=0]` | #9754, #10008 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9775 `MATERIAL <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=80, REL-L<=1, SPAN<=5) [RHS<=0]` | #9858, #9970 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9785 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #10026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10019 `MATERIAL <- (LENGTH<=20, PURPOSE<=6, SPAN<=3, TYPE<=3) [RHS<=0]` | #9801, #9859, #9860, #9900, #10046, #10047, #10048, #10127, #10271 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 0 | #9825 `MATERIAL <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=20, SPAN<=5, TYPE<=7) [RHS<=0]` | #9902, #10106, #10108, #10195 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10165 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=30, TYPE<=5) [RHS<=0]` | #9844, #9930, #10158 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #9960 `MATERIAL <- (ERECTED<=5, LENGTH<=30, TYPE<=5) [RHS<=0]` | #9853, #9889, #9913, #9936, #9979, #9995, #10012, #10016, #10039, #10076, #10188, #10226, #10260, #10295, #10298, #10309 | condizione ridondante × 16 |
| RHS=MATERIAL, soglia 0 | #9862 `MATERIAL <- (ID<=1, LENGTH<=120, LOCATION<=7, SPAN<=5, TYPE<=5) [RHS<=0]` | #9863, #10157, #10159, #10220 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10313 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #9956, #9986, #10128, #10216 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #9988 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #10206, #10307 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #10198 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #10145, #10246 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10323 `SPAN <- (ERECTED<=0, LANES<=1.2, LOCATION<=12) [RHS<=6]` | #10443, #10448 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #10365 `SPAN <- (ERECTED<=0, RIVER<=11) [RHS<=6]` | #10333, #10341, #10395, #10396, #10397, #10403, #10404, #10458, #10469, #10470, #10471, #10472, #10473, #10484, #10485, #10501, #10502, #10503, #10509 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10334 `SPAN <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #10353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10524 `SPAN <- (ERECTED<=9, LENGTH<=80) [RHS<=6]` | #10337 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10385 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #10387, #10497 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10390 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=12) [RHS<=6]` | #10504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10391 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=12, T-OR-D<=12) [RHS<=6]` | #10467, #10496 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #10412 `SPAN <- (LOCATION<=0, MATERIAL<=4, PURPOSE<=7, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #10453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10536 `SPAN <- (ERECTED<=12, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=12) [RHS<=0]` | #10601, #10639, #10768 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #10568 `SPAN <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=0]` | #10546, #10547, #10570, #10589, #10602, #10606, #10643, #10685, #10697, #10736, #10749, #10758, #10783, #10855, #10871, #10872, #10879, #10924, #10926 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #10946 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #11062, #11137, #11148 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10947 `REL-L <- (CLEAR-G<=12, LENGTH<=10, RIVER<=11) [RHS<=2]` | #11140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10950 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10951 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #10981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10955 `REL-L <- (ID<=1, LENGTH<=70, RIVER<=11, SPAN<=5) [RHS<=2]` | #10980, #11050, #11080 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #10956 `REL-L <- (ID<=1, LENGTH<=120, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #11025, #11099, #11162, #11213 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10962 `REL-L <- (LANES<=1.2, LENGTH<=40, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #10989, #11030, #11053, #11159 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10965 `REL-L <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=4) [RHS<=2]` | #11113 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11007 `REL-L <- (LENGTH<=10, MATERIAL<=2, SPAN<=5) [RHS<=2]` | #10970, #10974, #10978, #10985, #11033, #11078, #11170 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11073 `REL-L <- (LENGTH<=20, MATERIAL<=2, SPAN<=5, T-OR-D<=12) [RHS<=2]` | #10972, #11032, #11104, #11208 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10976 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #10973, #10998, #11044, #11132, #11197, #11235 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10975 `REL-L <- (LENGTH<=120, MATERIAL<=4, PURPOSE<=6, TYPE<=4) [RHS<=2]` | #11018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10982 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=2]` | #11206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10983 `REL-L <- (CLEAR-G<=12, ID<=2, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #11117 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11157 `REL-L <- (ERECTED<=8, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #10984, #11079, #11138 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #11066 `REL-L <- (LENGTH<=30, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #10995, #11028, #11051, #11098, #11153 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11003 `REL-L <- (ERECTED<=7, ID<=1, RIVER<=11, SPAN<=12, TYPE<=7) [RHS<=2]` | #11023, #11074 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11193 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=12) [RHS<=2]` | #11009, #11014, #11097, #11160, #11231 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #11020 `REL-L <- (ERECTED<=12, SPAN<=5, TYPE<=4) [RHS<=2]` | #11037 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11029 `REL-L <- (LENGTH<=30, LOCATION<=12, SPAN<=5, TYPE<=7) [RHS<=2]` | #11057, #11086, #11118, #11130, #11186 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11038 `REL-L <- (CLEAR-G<=12, LENGTH<=70, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #11201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11094 `REL-L <- (ERECTED<=12, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #11040, #11218 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11177 `REL-L <- (LENGTH<=70, LOCATION<=12, MATERIAL<=4, RIVER<=11) [RHS<=2]` | #11049, #11072 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11056 `REL-L <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, T-OR-D<=12) [RHS<=2]` | #11207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11068 `REL-L <- (ID<=1, LENGTH<=120, TYPE<=4) [RHS<=2]` | #11075, #11081, #11087 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11077 `REL-L <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=70, LOCATION<=6) [RHS<=2]` | #11103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11093 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=120, RIVER<=11, SPAN<=5) [RHS<=2]` | #11166 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11096 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #11107, #11129, #11237 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11149 `REL-L <- (LENGTH<=70, LOCATION<=12, MATERIAL<=4, SPAN<=5) [RHS<=2]` | #11101 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11229 `REL-L <- (ERECTED<=2, LOCATION<=4, SPAN<=12) [RHS<=2]` | #11105, #11164, #11227 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11109 `REL-L <- (CLEAR-G<=12, LANES<=1.2, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11114 `REL-L <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=6, SPAN<=5) [RHS<=2]` | #11187, #11191 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11126 `REL-L <- (ERECTED<=12, LENGTH<=120, TYPE<=4) [RHS<=2]` | #11121, #11184 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11127 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=110, LOCATION<=12) [RHS<=2]` | #11150 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11139 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #11146, #11215 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11142 `REL-L <- (ERECTED<=12, ID<=1, LENGTH<=120, RIVER<=11, SPAN<=5) [RHS<=2]` | #11168, #11209 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11210 `REL-L <- (ERECTED<=8, PURPOSE<=6, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11171 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11205 `REL-L <- (ERECTED<=0, LOCATION<=4) [RHS<=2]` | #11192, #11228 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11512 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, SPAN<=5) [RHS<=1]` | #11247, #11405, #11608 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #11393 `REL-L <- (ERECTED<=12, ID<=1, LANES<=1.2, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=1]` | #11253, #11695 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11346 `REL-L <- (ERECTED<=12, ID<=1, LENGTH<=120, TYPE<=4) [RHS<=1]` | #11263, #11265, #11269, #11270, #11318, #11319, #11401, #11425, #11489, #11543, #11545, #11578, #11579, #11633 | condizione ridondante × 14 |
| RHS=REL-L, soglia 1 | #11640 `REL-L <- (ERECTED<=0, LOCATION<=3, TYPE<=6) [RHS<=1]` | #11307, #11457, #11589, #11676 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #11316 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=11, SPAN<=12, TYPE<=5) [RHS<=1]` | #11392, #11395, #11427, #11444, #11496 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11330 `REL-L <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=60, LOCATION<=3, RIVER<=1, TYPE<=5) [RHS<=1]` | #11331 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11490 `REL-L <- (ID<=1, LENGTH<=60, PURPOSE<=6, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11389, #11456, #11537, #11670 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #11394 `REL-L <- (ERECTED<=7, ID<=1, LANES<=1.2, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=1]` | #11497, #11696 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #11973 `REL-L <- (ID<=1, LENGTH<=120, PURPOSE<=6, RIVER<=12, TYPE<=3) [RHS<=0]` | #11717, #11809, #11810, #11812, #11858, #11860, #11955, #11956, #11974, #12016, #12089, #12103, #12224, #12316, #12344, #12478 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #11772 `REL-L <- (ERECTED<=0, LOCATION<=3, MATERIAL<=4, TYPE<=6) [RHS<=0]` | #11740, #12207, #12350, #12527, #12531 | condizione ridondante × 5 |
| RHS=REL-L, soglia 0 | #12376 `REL-L <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=60, LOCATION<=3, TYPE<=5) [RHS<=0]` | #11790, #11853, #11854, #12377, #12427, #12444, #12445 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #12062 `REL-L <- (ERECTED<=12, LENGTH<=30, PURPOSE<=6, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #11824 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #11876 `REL-L <- (ID<=1, LANES<=1.2, LENGTH<=60, PURPOSE<=6, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #11895, #11960, #12018, #12024, #12253, #12254, #12360, #12379, #12461 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #12073 `REL-L <- (ERECTED<=11, LANES<=1.2, LENGTH<=70, PURPOSE<=6, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #11896, #12019, #12460, #12462 | condizione ridondante × 4 |
| RHS=TYPE, soglia 8 | #12559 `TYPE <- (T-OR-D<=12) [RHS<=8]` | #12562, #12575 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #12566 `TYPE <- (ERECTED<=12, ID<=2, LOCATION<=12) [RHS<=8]` | #12573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #12570 `TYPE <- (CLEAR-G<=12, ID<=1, LOCATION<=2) [RHS<=8]` | #12567 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12618 `TYPE <- (CLEAR-G<=12, LENGTH<=70, REL-L<=0, RIVER<=1) [RHS<=7]` | #12576, #12600, #12784, #12817, #12943 | condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #12697 `TYPE <- (LANES<=1.2, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #12577 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12578 `TYPE <- (LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=7]` | #12647, #12671, #12696, #12782, #12910 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12579 `TYPE <- (ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #12791, #12879 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #12580 `TYPE <- (ID<=3, LANES<=1.2, LENGTH<=70, MATERIAL<=4, RIVER<=11) [RHS<=7]` | #12610, #12686, #12737, #12941 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 7 | #12581 `TYPE <- (ID<=1, LENGTH<=120, RIVER<=11, SPAN<=5) [RHS<=7]` | #12619, #12689, #12708, #12822, #12954, #12970, #12987, #13026 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12597 `TYPE <- (LANES<=1.2, LENGTH<=30, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #12582, #12584, #12682, #12952 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #13028 `TYPE <- (ERECTED<=1, LENGTH<=120) [RHS<=7]` | #12583, #12743, #12830, #12911, #13029 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12586 `TYPE <- (ERECTED<=5, LENGTH<=100, MATERIAL<=4, REL-L<=0) [RHS<=7]` | #12819, #12835, #12852 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12587 `TYPE <- (ERECTED<=12, LENGTH<=30, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #12604, #12637, #12656, #12677, #12714, #12722, #12738, #12833, #12888, #12927, #13000, #13001 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 7 | #12780 `TYPE <- (ERECTED<=5, LENGTH<=100, PURPOSE<=6) [RHS<=7]` | #12588, #12606, #12652, #12659, #12660, #12698, #12707, #12712, #12721, #12727, #12846, #12859, #12928, #12973 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12594 `TYPE <- (ERECTED<=6, LENGTH<=80, RIVER<=11) [RHS<=7]` | #12589, #12695, #12706, #12713, #12754, #12803, #12894, #12999 | condizione ridondante × 8 |
| RHS=TYPE, soglia 7 | #12595 `TYPE <- (ERECTED<=11, LENGTH<=70, RIVER<=11) [RHS<=7]` | #12590, #12662, #12740, #12751, #12752, #12770, #12776, #12821, #12897, #12949, #12968 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12592 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=2) [RHS<=7]` | #12651, #12735, #12900 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12593 `TYPE <- (CLEAR-G<=12, LENGTH<=30, LOCATION<=8) [RHS<=7]` | #12640, #12716, #12758, #12843, #12986 | condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #12719 `TYPE <- (ID<=1, LENGTH<=100, LOCATION<=12, MATERIAL<=4) [RHS<=7]` | #12596, #12622, #12732, #12823 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12936 `TYPE <- (LENGTH<=100, LOCATION<=12, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #12601, #12635, #12641, #12672, #12692, #12701, #12723, #12756, #12795, #12865, #12866 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #12693 `TYPE <- (LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=7]` | #12603, #12628, #12747, #12755, #12965, #12983 | condizione ridondante × 6 |
| RHS=TYPE, soglia 7 | #12605 `TYPE <- (ERECTED<=6, LENGTH<=110, PURPOSE<=7, RIVER<=11) [RHS<=7]` | #12624, #12812, #12864, #13013 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #12607 `TYPE <- (ERECTED<=4, LENGTH<=120, PURPOSE<=7, RIVER<=11) [RHS<=7]` | #12814, #12849, #12993 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12608 `TYPE <- (LANES<=1.2, LOCATION<=1, PURPOSE<=6, REL-L<=0, SPAN<=12) [RHS<=7]` | #12687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12778 `TYPE <- (CLEAR-G<=12, ID<=3, LENGTH<=70, RIVER<=11, SPAN<=5) [RHS<=7]` | #12609, #13002 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12699 `TYPE <- (LANES<=1.2, LENGTH<=70, LOCATION<=12, MATERIAL<=4) [RHS<=7]` | #12611, #12615, #12620, #12621, #12924, #12992, #13018 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #12612 `TYPE <- (CLEAR-G<=12, ID<=1, LENGTH<=40, PURPOSE<=6) [RHS<=7]` | #12824 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12975 `TYPE <- (ERECTED<=7, LENGTH<=30, REL-L<=0) [RHS<=7]` | #12613, #12654, #12655, #12661, #12667, #12739, #12753, #12820, #12898, #12903, #12948, #12969 | condizione ridondante × 12 |
| RHS=TYPE, soglia 7 | #12617 `TYPE <- (CLEAR-G<=12, LENGTH<=40, REL-L<=0, RIVER<=11) [RHS<=7]` | #12629, #12630, #12673, #12685, #12783, #12813, #12828, #12829, #12964 | condizione ridondante × 9 |
| RHS=TYPE, soglia 7 | #12933 `TYPE <- (LENGTH<=70, LOCATION<=10, MATERIAL<=2, RIVER<=1) [RHS<=7]` | #12623 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12840 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=7]` | #12625, #12650, #12891, #12953, #13023 | condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #12633 `TYPE <- (CLEAR-G<=12, LENGTH<=40, LOCATION<=12, REL-L<=0) [RHS<=7]` | #12674, #12675, #12681, #12880, #12957 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #12634 `TYPE <- (CLEAR-G<=12, LENGTH<=90, LOCATION<=2, REL-L<=1) [RHS<=7]` | #12939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12874 `TYPE <- (ERECTED<=7, ID<=1, LENGTH<=120, LOCATION<=11) [RHS<=7]` | #12638, #12639, #12875 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12645 `TYPE <- (ERECTED<=6, LOCATION<=1, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #12762, #12914 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12646 `TYPE <- (LOCATION<=0, REL-L<=0, SPAN<=5, T-OR-D<=12) [RHS<=7]` | #12691, #12709, #12711, #12792, #12794, #12832, #12881, #13004 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12649 `TYPE <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, RIVER<=11) [RHS<=7]` | #12734, #12764 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12658 `TYPE <- (ERECTED<=5, LENGTH<=100, PURPOSE<=7, REL-L<=12) [RHS<=7]` | #12665, #12688, #12705, #12720, #12800, #12848, #12923 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12806 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=10, SPAN<=3) [RHS<=7]` | #12663, #12736, #12990 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12841 `TYPE <- (ERECTED<=6, LENGTH<=120, LOCATION<=12, PURPOSE<=7) [RHS<=7]` | #12664, #12745, #12847, #12951 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12774 `TYPE <- (ERECTED<=11, LENGTH<=80, LOCATION<=5) [RHS<=7]` | #12666, #12668, #12744, #12749, #12785, #12786, #12787, #12802, #12842, #12844, #12896, #12899, #12902, #12904, #12915, #12966, #13007, #13008, #13009, #13010 | condizione ridondante × 20 |
| RHS=TYPE, soglia 7 | #12777 `TYPE <- (ERECTED<=12, LENGTH<=80, LOCATION<=3) [RHS<=7]` | #12669, #12769, #12890, #12947 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #12809 `TYPE <- (LENGTH<=120, LOCATION<=0, REL-L<=0) [RHS<=7]` | #12679, #12700, #12724, #12815, #12839, #12919, #12937, #12938, #12942, #12956, #12984, #12985 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #12684 `TYPE <- (CLEAR-G<=12, LENGTH<=100, LOCATION<=12, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #12702, #12916 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12690 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=8, PURPOSE<=6) [RHS<=7]` | #12717, #12877, #12955 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12918 `TYPE <- (LENGTH<=20, MATERIAL<=2, RIVER<=1) [RHS<=7]` | #12694, #12932 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12703 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=7]` | #12704, #12742, #12921 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12718 `TYPE <- (ID<=3, LENGTH<=70, LOCATION<=12, MATERIAL<=2) [RHS<=7]` | #12989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12725 `TYPE <- (ID<=1, LANES<=1.2, LENGTH<=120, REL-L<=12, SPAN<=5) [RHS<=7]` | #12878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12767 `TYPE <- (ERECTED<=12, LENGTH<=100, LOCATION<=12, MATERIAL<=2) [RHS<=7]` | #12726, #12757, #12768, #12801, #12868, #12895, #12998, #13011, #13012 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #12729 `TYPE <- (LANES<=1.2, LENGTH<=120, MATERIAL<=2, REL-L<=0, SPAN<=5) [RHS<=7]` | #12730, #12731, #12909, #12920, #12934 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12741 `TYPE <- (ERECTED<=0, LANES<=1.2, PURPOSE<=6) [RHS<=7]` | #12827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12793 `TYPE <- (ID<=1, LENGTH<=100, LOCATION<=11, REL-L<=0) [RHS<=7]` | #12746, #12798, #12922, #13024 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12748 `TYPE <- (CLEAR-G<=12, ERECTED<=8, LENGTH<=120, LOCATION<=2) [RHS<=7]` | #12771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12775 `TYPE <- (ERECTED<=10, LENGTH<=80, LOCATION<=7) [RHS<=7]` | #12750, #12765, #12967 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12761 `TYPE <- (ID<=1, LANES<=1.2, LENGTH<=100, MATERIAL<=2) [RHS<=7]` | #13017 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12789 `TYPE <- (ID<=3, LENGTH<=70, MATERIAL<=2, RIVER<=11, SPAN<=5) [RHS<=7]` | #12917, #12978, #13003 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12996 `TYPE <- (ERECTED<=12, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=7]` | #12790, #12959 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12799 `TYPE <- (ERECTED<=12, LANES<=0.9, LENGTH<=110, LOCATION<=4) [RHS<=7]` | #12845, #12893, #13006 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12804 `TYPE <- (ID<=1, LANES<=1.2, LENGTH<=120, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #12884, #13022 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #12807 `TYPE <- (CLEAR-G<=12, LENGTH<=30, LOCATION<=12, SPAN<=5) [RHS<=7]` | #12977 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12808 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=8, RIVER<=11) [RHS<=7]` | #12991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12810 `TYPE <- (LENGTH<=90, LOCATION<=1, REL-L<=0) [RHS<=7]` | #12811, #13027 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12853 `TYPE <- (ERECTED<=12, ID<=1, LENGTH<=60, MATERIAL<=2) [RHS<=7]` | #12831, #12861, #12971, #13005 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12855 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, RIVER<=11) [RHS<=7]` | #12907, #12950 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12862 `TYPE <- (CLEAR-G<=12, ID<=3, LENGTH<=70, LOCATION<=12, SPAN<=3) [RHS<=7]` | #12979 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12869 `TYPE <- (ERECTED<=5, LENGTH<=100, REL-L<=12, SPAN<=5) [RHS<=7]` | #12926 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12882 `TYPE <- (ID<=1, LENGTH<=30, REL-L<=12, SPAN<=5) [RHS<=7]` | #12988 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12929 `TYPE <- (ERECTED<=12, LANES<=0.9, LENGTH<=110, LOCATION<=4, RIVER<=11) [RHS<=7]` | #13019 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #13015 `TYPE <- (ERECTED<=5, LENGTH<=100, MATERIAL<=2) [RHS<=7]` | #12931 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12974 `TYPE <- (ERECTED<=5, LENGTH<=50, REL-L<=0) [RHS<=7]` | #12940 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12997 `TYPE <- (ERECTED<=12, LENGTH<=120, LOCATION<=3, SPAN<=5) [RHS<=7]` | #12982, #13030 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13294 `TYPE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=100, REL-L<=1, RIVER<=1) [RHS<=6]` | #13031 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13324 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, REL-L<=1, SPAN<=5) [RHS<=6]` | #13034, #13100, #13121, #13122, #13494, #13495, #13496, #13497 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #13201 `TYPE <- (ERECTED<=5, LANES<=1.2, LENGTH<=20, REL-L<=1) [RHS<=6]` | #13037, #13041, #13072, #13156, #13170, #13241, #13264, #13340, #13430, #13464, #13475, #13522, #13578, #13581, #13592, #13600 | condizione ridondante × 16 |
| RHS=TYPE, soglia 6 | #13144 `TYPE <- (ERECTED<=11, LENGTH<=50, LOCATION<=7, REL-L<=1) [RHS<=6]` | #13039, #13040, #13071, #13117, #13169, #13233, #13285, #13334, #13424, #13428, #13429, #13445, #13447, #13455, #13460, #13474, #13478, #13526, #13528, #13529, #13590 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13215 `TYPE <- (ID<=1, LENGTH<=70, LOCATION<=4, MATERIAL<=4) [RHS<=6]` | #13042, #13047, #13050, #13081, #13276, #13368, #13568 | condizione ridondante × 7 |
| RHS=TYPE, soglia 6 | #13080 `TYPE <- (LANES<=1.2, LENGTH<=120, LOCATION<=1, MATERIAL<=4, PURPOSE<=6) [RHS<=6]` | #13043, #13048, #13192, #13360, #13503, #13618 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13177 `TYPE <- (LENGTH<=0, LOCATION<=0) [RHS<=6]` | #13044, #13091, #13150, #13151, #13196, #13244, #13256, #13366, #13375, #13412, #13441, #13483, #13500, #13629 | condizione ridondante × 14 |
| RHS=TYPE, soglia 6 | #13109 `TYPE <- (ID<=1, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #13049, #13070, #13209, #13210, #13211, #13232, #13300, #13301, #13312, #13313, #13314, #13315, #13356, #13390, #13421, #13422, #13509, #13510, #13550, #13570, #13632, #13637, #13638, #13642 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #13405 `TYPE <- (ERECTED<=11, LENGTH<=20, REL-L<=0, SPAN<=5) [RHS<=6]` | #13051, #13052, #13055, #13149, #13153, #13155, #13190, #13220, #13262, #13263, #13267, #13269, #13325, #13372, #13461, #13536, #13593, #13609 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13053 `TYPE <- (ID<=1, LANES<=1.2, LENGTH<=120, LOCATION<=1) [RHS<=6]` | #13092, #13175, #13216, #13218, #13277, #13363, #13364, #13484, #13604, #13643 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 6 | #13059 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=1) [RHS<=6]` | #13054, #13093, #13095, #13161, #13182, #13248, #13296, #13369, #13459, #13485, #13608, #13627 | condizione ridondante × 12 |
| RHS=TYPE, soglia 6 | #13061 `TYPE <- (ERECTED<=11, LENGTH<=20, RIVER<=11) [RHS<=6]` | #13056, #13079, #13130, #13131, #13136, #13138, #13163, #13171, #13174, #13203, #13251, #13287, #13332, #13423, #13434, #13457, #13473, #13477, #13479, #13538, #13586, #13588 | condizione ridondante × 22 |
| RHS=TYPE, soglia 6 | #13058 `TYPE <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=3) [RHS<=6]` | #13057, #13114, #13115, #13349, #13373, #13380, #13381, #13515, #13517, #13519, #13546, #13549 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=TYPE, soglia 6 | #13385 `TYPE <- (ERECTED<=11, LENGTH<=20, LOCATION<=12, PURPOSE<=7) [RHS<=6]` | #13065, #13073, #13097, #13213, #13271, #13392, #13402, #13471, #13487, #13533, #13553 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=TYPE, soglia 6 | #13399 `TYPE <- (ID<=1, LENGTH<=120, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #13066, #13094, #13173, #13252, #13520, #13584 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=TYPE, soglia 6 | #13105 `TYPE <- (LANES<=1.2, LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=6]` | #13075, #13089, #13090, #13110, #13183, #13253, #13545 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13499 `TYPE <- (LANES<=1.2, LENGTH<=20, LOCATION<=12, REL-L<=0) [RHS<=6]` | #13077, #13078, #13096, #13352, #13401, #13472, #13547 | condizione ridondante × 7 |
| RHS=TYPE, soglia 6 | #13197 `TYPE <- (CLEAR-G<=12, ERECTED<=2, ID<=1, LENGTH<=70, RIVER<=12) [RHS<=6]` | #13085, #13212, #13396, #13398, #13480, #13512, #13524, #13622 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 6 | #13087 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #13224, #13270, #13275 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13088 `TYPE <- (CLEAR-G<=12, ID<=1, LENGTH<=20, PURPOSE<=6) [RHS<=6]` | #13195, #13607 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #13386 `TYPE <- (ERECTED<=12, LENGTH<=20, LOCATION<=12, PURPOSE<=6) [RHS<=6]` | #13098, #13513, #13516, #13620 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13295 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=90, REL-L<=1, RIVER<=1) [RHS<=6]` | #13106, #13107, #13254, #13255, #13351, #13625, #13626 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #13194 `TYPE <- (LANES<=1.2, LENGTH<=70, LOCATION<=2, MATERIAL<=4) [RHS<=6]` | #13108, #13134, #13284, #13431, #13602 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13291 `TYPE <- (ERECTED<=11, LENGTH<=20, LOCATION<=7) [RHS<=6]` | #13125, #13133, #13137, #13142, #13219, #13237, #13259, #13327, #13337, #13426, #13467, #13569 | condizione ridondante × 12 |
| RHS=TYPE, soglia 6 | #13140 `TYPE <- (ERECTED<=12, LENGTH<=120, LOCATION<=1, REL-L<=0) [RHS<=6]` | #13126, #13260, #13307, #13468, #13566 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13361 `TYPE <- (CLEAR-G<=12, ID<=1, LENGTH<=70, LOCATION<=4) [RHS<=6]` | #13132, #13234, #13338, #13339, #13404, #13440, #13504, #13506, #13507, #13582, #13603, #13634, #13641 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13288 `TYPE <- (ERECTED<=12, LENGTH<=80, LOCATION<=2) [RHS<=6]` | #13139, #13141, #13236, #13238, #13258, #13279, #13289, #13290, #13308, #13329, #13331, #13425, #13446, #13454, #13469, #13565 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #13143 `TYPE <- (ERECTED<=10, LENGTH<=60, LOCATION<=7, REL-L<=1) [RHS<=6]` | #13168, #13225, #13282, #13333, #13435, #13456, #13525, #13530, #13541, #13587 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #13145 `TYPE <- (ERECTED<=6, LENGTH<=60, LOCATION<=12, REL-L<=0) [RHS<=6]` | #13164, #13172, #13181, #13242, #13299, #13322, #13323, #13420, #13437, #13458, #13465, #13518, #13540, #13580, #13591 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 6 | #13397 `TYPE <- (LENGTH<=70, LOCATION<=2, MATERIAL<=4, SPAN<=5) [RHS<=6]` | #13148, #13535 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13350 `TYPE <- (LENGTH<=70, LOCATION<=1, REL-L<=0) [RHS<=6]` | #13152, #13367, #13411, #13501, #13502 | condizione ridondante × 5 |
| RHS=TYPE, soglia 6 | #13154 `TYPE <- (ERECTED<=11, LENGTH<=60, LOCATION<=12, SPAN<=3, T-OR-D<=12) [RHS<=6]` | #13157, #13191, #13240, #13265, #13266, #13354, #13436, #13537, #13559, #13589, #13610, #13635 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 6 | #13280 `TYPE <- (ERECTED<=12, LENGTH<=20, LOCATION<=12, MATERIAL<=2) [RHS<=6]` | #13158, #13199, #13235, #13268, #13326, #13335, #13439, #13493 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #13419 `TYPE <- (ID<=1, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #13160, #13162, #13176, #13302, #13346, #13376, #13599, #13644 | condizione ridondante × 8 |
| RHS=TYPE, soglia 6 | #13247 `TYPE <- (ERECTED<=0, REL-L<=0, RIVER<=9) [RHS<=6]` | #13178, #13179, #13198, #13304, #13317, #13342, #13359, #13413 | condizione ridondante × 8 |
| RHS=TYPE, soglia 6 | #13217 `TYPE <- (ID<=1, LENGTH<=20, LOCATION<=12, MATERIAL<=4) [RHS<=6]` | #13353, #13362, #13534 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13574 `TYPE <- (ERECTED<=7, LENGTH<=20, REL-L<=0) [RHS<=6]` | #13230, #13281, #13286, #13330, #13476 | condizione ridondante × 5 |
| RHS=TYPE, soglia 6 | #13243 `TYPE <- (ERECTED<=0, ID<=1, LANES<=1.2) [RHS<=6]` | #13370, #13442, #13508 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #13347 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=2, SPAN<=5) [RHS<=6]` | #13395, #13481, #13511, #13623 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #13355 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, LOCATION<=4, T-OR-D<=12) [RHS<=6]` | #13470, #13619 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13382 `TYPE <- (LENGTH<=70, LOCATION<=1, MATERIAL<=4) [RHS<=6]` | #13432, #13567 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13628 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=20, LOCATION<=12) [RHS<=6]` | #13486 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13527 `TYPE <- (LANES<=1.2, LENGTH<=70, LOCATION<=4, MATERIAL<=4, T-OR-D<=12) [RHS<=6]` | #13551, #13596, #13617 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13789 `TYPE <- (LANES<=1.2, LENGTH<=120, LOCATION<=4, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=5]` | #13645, #13652, #13755 | condizione ridondante × 3 |
| RHS=TYPE, soglia 5 | #13646 `TYPE <- (ID<=1, LANES<=1.2, LOCATION<=0, MATERIAL<=2) [RHS<=5]` | #13707, #13736, #13830 | condizione ridondante × 3 |
| RHS=TYPE, soglia 5 | #13647 `TYPE <- (ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #13685, #13728, #13743, #13803, #13826 | condizione ridondante × 5 |
| RHS=TYPE, soglia 5 | #13648 `TYPE <- (ERECTED<=6, ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #13650, #13827 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 5 | #13692 `TYPE <- (LANES<=1.2, LENGTH<=90, LOCATION<=4, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #13651, #13694, #13703, #13763, #13834 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13653 `TYPE <- (ERECTED<=12, LENGTH<=70, LOCATION<=6, PURPOSE<=6, REL-L<=1) [RHS<=5]` | #13670, #13700, #13701, #13712, #13713, #13718, #13719, #13720, #13721, #13729, #13730, #13742, #13767, #13774, #13776, #13821, #13822, #13823, #13836 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 5 | #13687 `TYPE <- (ID<=1, LENGTH<=110, LOCATION<=2, MATERIAL<=2) [RHS<=5]` | #13658, #13665, #13666, #13667, #13679, #13688, #13744, #13745, #13747, #13757, #13766, #13788, #13805, #13806, #13820 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13660 `TYPE <- (LANES<=1.2, LENGTH<=110, LOCATION<=4, MATERIAL<=2, REL-L<=1, RIVER<=11) [RHS<=5]` | #13659, #13691, #13709, #13811, #13835 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13734 `TYPE <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=0, MATERIAL<=2) [RHS<=5]` | #13661, #13682, #13693, #13695, #13696, #13749, #13764, #13812, #13813, #13824, #13825 | condizione ridondante × 11 |
| RHS=TYPE, soglia 5 | #13686 `TYPE <- (LANES<=1.2, LENGTH<=70, LOCATION<=1, MATERIAL<=2) [RHS<=5]` | #13741, #13819 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #13756 `TYPE <- (CLEAR-G<=12, ERECTED<=1, LENGTH<=70, T-OR-D<=12) [RHS<=5]` | #13758, #13761, #13765, #13804, #13833 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13792 `TYPE <- (LANES<=1.2, LENGTH<=80, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=5]` | #13771 | condizione ridondante × 1 |
| RHS=TYPE, soglia 4 | #13844 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=20, REL-L<=1, SPAN<=5) [RHS<=4]` | #13846, #13848 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #14503 `TYPE <- (LENGTH<=0, LOCATION<=0, SPAN<=5) [RHS<=0]` | #13854, #13864, #13873, #13896, #13897, #13898, #13899, #13924, #13951, #13976, #13977, #13981, #14005, #14007, #14008, #14009, #14010, #14011, #14013, #14017, #14020, #14023, #14210, #14220, #14267, #14268, #14269, #14270, #14327, #14331, #14332, #14333, #14334, #14339, #14421, #14433, #14455, #14473, #14489, #14490, #14536, #14537, #14538, #14539, #14549, #14556, #14558, #14624, #14626, #14651, #14658, #14659, #14675, #14702 | condizione ridondante × 53; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #13857 `TYPE <- (ERECTED<=12, ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #13862, #13922, #13948, #14374, #14660 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #14615 `TYPE <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, REL-L<=0) [RHS<=0]` | #13858, #13859, #13860, #13865, #13866, #13875, #13877, #13878, #13884, #13895, #13963, #14079, #14104, #14114, #14125, #14152, #14157, #14158, #14159, #14160, #14161, #14162, #14163, #14165, #14188, #14217, #14242, #14244, #14262, #14288, #14289, #14298, #14299, #14355, #14376, #14379, #14420, #14437, #14492, #14493, #14563, #14618, #14619, #14620, #14621, #14622, #14655, #14696 | condizione ridondante × 48 |
| RHS=TYPE, soglia 0 | #13870 `TYPE <- (ERECTED<=12, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #13912, #13913, #13915, #13958, #13979, #13994, #13995, #13996, #14006, #14050, #14081, #14138, #14341, #14417, #14474, #14478, #14481, #14509, #14582, #14604, #14710 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #14108 `TYPE <- (LENGTH<=70, LOCATION<=0, REL-L<=0) [RHS<=0]` | #13874, #13909, #13925, #13926, #13937, #13983, #13984, #14019, #14029, #14052, #14109, #14143, #14219, #14562, #14614, #14616, #14617, #14649 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #13945 `TYPE <- (ERECTED<=12, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #13881, #13882, #13883, #13885, #13887, #13894, #13938, #13947, #13965, #13980, #13992, #13993, #14041, #14043, #14063, #14064, #14066, #14118, #14119, #14123, #14124, #14126, #14132, #14133, #14134, #14135, #14137, #14170, #14173, #14187, #14195, #14199, #14221, #14230, #14234, #14238, #14260, #14261, #14263, #14264, #14293, #14294, #14295, #14300, #14301, #14304, #14305, #14347, #14438, #14465, #14467, #14555, #14586, #14629, #14639, #14645, #14695, #14698 | condizione ridondante × 52; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=TYPE, soglia 0 | #13985 `TYPE <- (LANES<=1.2, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #13900, #13906, #13907, #13908, #13933, #14026, #14027, #14030, #14032, #14033, #14115, #14121, #14164, #14363, #14364, #14440, #14650, #14689, #14690, #14691, #14692 | condizione ridondante × 21 |
| RHS=TYPE, soglia 0 | #14012 `TYPE <- (CLEAR-G<=12, ID<=2, LANES<=0.9, LENGTH<=70, REL-L<=1, RIVER<=1, T-OR-D<=12) [RHS<=0]` | #13962 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #14004 `TYPE <- (LANES<=0.9, LENGTH<=0, REL-L<=0, RIVER<=11) [RHS<=0]` | #14028, #14031, #14060, #14120, #14166, #14297, #14613 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #14018 `TYPE <- (ID<=2, LANES<=1.2, LENGTH<=70, LOCATION<=4, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #14326, #14349, #14372 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #14040 `TYPE <- (ERECTED<=6, LENGTH<=60, LOCATION<=12, REL-L<=1, SPAN<=5) [RHS<=0]` | #14222, #14227, #14296, #14585, #14589 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #14089 `TYPE <- (ERECTED<=12, LANES<=0.9, LENGTH<=10, LOCATION<=2) [RHS<=0]` | #14207, #14416, #14418, #14476, #14479, #14507, #14531, #14602, #14708 | condizione ridondante × 9 |
| RHS=TYPE, soglia 0 | #14271 `TYPE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=10, LOCATION<=2, SPAN<=5) [RHS<=0]` | #14117, #14211, #14523, #14707 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #14231 `TYPE <- (ERECTED<=12, LANES<=0.9, LENGTH<=20, REL-L<=1, RIVER<=11) [RHS<=0]` | #14232, #14251, #14265, #14266, #14303, #14460, #14463, #14581, #14587, #14697 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 5 |
| RHS=TYPE, soglia 0 | #14550 `TYPE <- (LENGTH<=0, LOCATION<=2, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #14446, #14522, #14543, #14557, #14568, #14625, #14627, #14674, #14676, #14706 | condizione ridondante × 10 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 4840 | `PURPOSE <- (TYPE<=12) [RHS<=8]` | 570 |
| 4846 | `PURPOSE <- (LOCATION<=12) [RHS<=8]` | 347 |

Copertura: Cov(A→B) = 51.48%, Cov(B→A) = 100.00%; il minimo è 51.48%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 14711 a 11294 regole riduce il termine quadratico di circa **1.7 volte** ((14711/11294)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 10511 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_56_4/soglia_12/rfd_potate_bridges_56_4_soglia_12.csv`
