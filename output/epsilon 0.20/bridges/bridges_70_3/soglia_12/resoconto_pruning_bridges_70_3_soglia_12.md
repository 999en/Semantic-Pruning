# Potatura semantica delle RFD — bridges_70_3, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_bridges.csv`
- Dataset: `bridges_70_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 14711 |
| RFD dopo il pruning | 11221 |
| RFD rimosse | 3490 |
| Riduzione | 23.7% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 11221 |
| Cluster con più di una RFD | 653 |
| Cluster da una sola RFD | 10568 |
| RFD con donor set vuoto (non fuse) | 10252 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.72x |

## Lettura del risultato

La riduzione è 23.7% (3490 regole su 14711). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 653 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=SPAN, soglia RHS=6. Cluster di 3 regole; rappresentante scelta: #10517 `SPAN <- (LENGTH<=40, LOCATION<=12, PURPOSE<=6) [RHS<=6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 10330 | `SPAN <- (LENGTH<=40, PURPOSE<=6, RIVER<=11) [RHS<=6]` | 3 | 17 | 0.4000 | 0.2000 | sbilanciata (somma distanze 0.4000 contro 0.2000) |
| 10375 | `SPAN <- (ID<=3, LENGTH<=40, LOCATION<=12, PURPOSE<=6) [RHS<=6]` | 4 | 15 | 0.2000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 10517 | `SPAN <- (LENGTH<=40, LOCATION<=12, PURPOSE<=6) [RHS<=6]` | 3 | 15 | 0.2000 | 0.0000 | **rappresentante** |

La regola #10375 ha 4 attributi LHS contro 3 di #10517, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=REL-L, soglia RHS=1. Cluster di 23 regole; rappresentante scelta: #11650 `REL-L <- (ERECTED<=12, ID<=1, LOCATION<=3, SPAN<=12, TYPE<=4) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 11316 | `REL-L <- (ERECTED<=3, ID<=1, RIVER<=11, SPAN<=12, TYPE<=5) [RHS<=1]` | 5 | 6 | 3.8333 | 0.1667 | sbilanciata (somma distanze 3.8333 contro 0.3667) |
| 11444 | `REL-L <- (ERECTED<=3, ID<=1, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=1]` | 5 | 9 | 4.1250 | 0.2000 | sbilanciata (somma distanze 4.1250 contro 0.3667) |
| 11650 | `REL-L <- (ERECTED<=12, ID<=1, LOCATION<=3, SPAN<=12, TYPE<=4) [RHS<=1]` | 5 | 5 | 0.3667 | 0.0000 | **rappresentante** |
| 11651 | `REL-L <- (ERECTED<=5, ID<=1, LOCATION<=4, SPAN<=12, TYPE<=4) [RHS<=1]` | 5 | 5 | 0.3667 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #11650 ha la somma di distanze minima (0.3667). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #11444 (4.1250). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 12 | #2688 `LOCATION <- (LENGTH<=10, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=12]` | #2507, #2510, #2511, #2514, #2533, #2603, #2713, #2731 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2572 `LOCATION <- (LANES<=1.2, LENGTH<=80, RIVER<=1, TYPE<=5) [RHS<=12]` | #2516, #2577 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2517 `LOCATION <- (LENGTH<=80, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=12]` | #2602, #2643, #2644, #2681, #2730 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 12 | #2521 `LOCATION <- (LENGTH<=20, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=12]` | #2523, #2598 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2541 `LOCATION <- (ID<=2, LENGTH<=20, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=12]` | #2534, #2542, #2580, #2631, #2695, #2752, #2756 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2709 `LOCATION <- (ERECTED<=7, LENGTH<=100, REL-L<=1, RIVER<=1) [RHS<=12]` | #2547, #2746 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2621 `LOCATION <- (ERECTED<=3, LENGTH<=40, REL-L<=0) [RHS<=12]` | #2548, #2549, #2581, #2583, #2584, #2588, #2664, #2697, #2698, #2699, #2715 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 12 | #2552 `LOCATION <- (LANES<=1.2, LENGTH<=110, REL-L<=1, RIVER<=1) [RHS<=12]` | #2761 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2665 `LOCATION <- (ERECTED<=6, LANES<=1.2, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #2555, #2710 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2566 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5) [RHS<=12]` | #2562, #2601, #2650, #2702, #2771 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 12 | #2757 `LOCATION <- (ID<=2, LENGTH<=20, REL-L<=0, RIVER<=11) [RHS<=12]` | #2564, #2625, #2658, #2679, #2720 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 12 | #2567 `LOCATION <- (LENGTH<=0, RIVER<=11, SPAN<=5) [RHS<=12]` | #2614, #2653, #2654, #2690, #2693, #2751, #2754 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 12 | #2599 `LOCATION <- (LANES<=1.2, LENGTH<=110, PURPOSE<=6, RIVER<=1, T-OR-D<=12) [RHS<=12]` | #2608, #2620, #2645, #2694, #2717, #2733, #2735, #2774 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2638 `LOCATION <- (ERECTED<=12, LANES<=1.2, LENGTH<=120, RIVER<=11, TYPE<=5) [RHS<=12]` | #2600, #2684, #2703, #2722, #2734, #2768 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2617 `LOCATION <- (ERECTED<=1, LANES<=1.2, RIVER<=1, TYPE<=4) [RHS<=12]` | #2707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2725 `LOCATION <- (LENGTH<=20, PURPOSE<=6, RIVER<=11, SPAN<=5, T-OR-D<=12) [RHS<=12]` | #2632, #2689, #2691, #2772 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2642 `LOCATION <- (CLEAR-G<=12, ID<=2, LENGTH<=70, RIVER<=11, SPAN<=3, TYPE<=6) [RHS<=12]` | #2680, #2711, #2782 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 12 | #2660 `LOCATION <- (LANES<=1.2, LENGTH<=80, RIVER<=1, SPAN<=5) [RHS<=12]` | #2729 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2736 `LOCATION <- (CLEAR-G<=12, ID<=2, LENGTH<=90, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=12]` | #2738 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2747 `LOCATION <- (ERECTED<=12, LANES<=1.2, LENGTH<=120, RIVER<=1) [RHS<=12]` | #2777 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2855 `LOCATION <- (LENGTH<=50, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=11]` | #2786, #2791, #2793, #2796, #2817, #2851, #2875, #2876, #2877, #2897, #2919, #2921, #2922 | condizione ridondante × 13 |
| RHS=LOCATION, soglia 11 | #2835 `LOCATION <- (ERECTED<=7, LENGTH<=70, REL-L<=1, RIVER<=1) [RHS<=11]` | #2798, #2808 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #2830 `LOCATION <- (ERECTED<=7, LENGTH<=90, RIVER<=1, SPAN<=5) [RHS<=11]` | #2805, #2831, #2833, #2834, #2836, #2837, #2842, #2843, #2844, #2860, #2899, #2900, #2903, #2912, #2913 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 7 |
| RHS=LOCATION, soglia 11 | #2829 `LOCATION <- (LANES<=1.2, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=11]` | #2859, #2887, #2892 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 11 | #2849 `LOCATION <- (ERECTED<=5, LANES<=1.2, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=11]` | #2850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2871 `LOCATION <- (LANES<=1.2, LENGTH<=40, MATERIAL<=4, REL-L<=0, TYPE<=6) [RHS<=11]` | #2883, #2904, #2906 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #2931 `LOCATION <- (ERECTED<=0, LANES<=1.2, RIVER<=1) [RHS<=10]` | #2953 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #2935 `LOCATION <- (ERECTED<=6, LENGTH<=120, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=10]` | #2974, #2975 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #2966 `LOCATION <- (ERECTED<=5, LANES<=1.2, MATERIAL<=4, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=10]` | #2967 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #2972 `LOCATION <- (ID<=2, LANES<=1.2, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=10]` | #2977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 9 | #2987 `LOCATION <- (LANES<=1.2, LENGTH<=50, RIVER<=1) [RHS<=9]` | #2981 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 9 | #2990 `LOCATION <- (ERECTED<=1, LANES<=1.2, MATERIAL<=4, REL-L<=0, RIVER<=1) [RHS<=9]` | #2982, #2989, #2991, #2992 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 8 | #2999 `LOCATION <- (LANES<=1.2, LENGTH<=50, RIVER<=1, T-OR-D<=12) [RHS<=8]` | #3070 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #3001 `LOCATION <- (LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=8]` | #3055, #3056, #3067, #3073, #3088, #3089, #3091 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 8 | #3043 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #3012, #3028, #3034, #3035, #3046, #3060, #3061, #3079 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 8 | #3040 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=8]` | #3071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #3042 `LOCATION <- (ID<=1, LENGTH<=10, RIVER<=11) [RHS<=8]` | #3084 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #3057 `LOCATION <- (CLEAR-G<=12, LENGTH<=50, PURPOSE<=6, RIVER<=12, SPAN<=5, TYPE<=4) [RHS<=8]` | #3058, #3069 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #3375 `LOCATION <- (LENGTH<=30, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #3096, #3103, #3104, #3105, #3109, #3132, #3148, #3149, #3150, #3179, #3212, #3234, #3257, #3265, #3281, #3348, #3356, #3363, #3373, #3398, #3415 | condizione ridondante × 21 |
| RHS=LOCATION, soglia 7 | #3164 `LOCATION <- (LANES<=1.2, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | #3099, #3165, #3170, #3192, #3217, #3220, #3228, #3250, #3302, #3340, #3408 | condizione ridondante × 9; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3100 `LOCATION <- (LANES<=1.2, LENGTH<=20, RIVER<=11, T-OR-D<=12) [RHS<=7]` | #3210, #3221, #3282, #3395 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #3270 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=40, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #3101, #3134, #3180, #3359, #3360 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 7 | #3102 `LOCATION <- (LANES<=1.2, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #3167, #3290 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3107 `LOCATION <- (LANES<=1.2, LENGTH<=110, REL-L<=0, RIVER<=1, T-OR-D<=12, TYPE<=7) [RHS<=7]` | #3106, #3160, #3194, #3238, #3365, #3394, #3432 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3227 `LOCATION <- (LANES<=1.2, LENGTH<=110, REL-L<=0, RIVER<=11, TYPE<=5) [RHS<=7]` | #3108, #3400, #3409 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #3117 `LOCATION <- (LENGTH<=40, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #3315, #3318, #3347, #3426, #3433 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 7 | #3123 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #3124, #3175, #3280, #3434 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #3344 `LOCATION <- (LANES<=1.2, LENGTH<=110, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=7]` | #3129 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3145 `LOCATION <- (ID<=2, LENGTH<=80, REL-L<=0, RIVER<=11, TYPE<=5) [RHS<=7]` | #3303 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3151 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=40, RIVER<=11) [RHS<=7]` | #3152, #3262, #3421 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3173 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=7]` | #3328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3323 `LOCATION <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6, RIVER<=12, SPAN<=5, TYPE<=5) [RHS<=7]` | #3351, #3357, #3371, #3397, #3399, #3430 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #3376 `LOCATION <- (ID<=2, LANES<=1.2, LENGTH<=90, REL-L<=0, RIVER<=1) [RHS<=7]` | #3341, #3414 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3345 `LOCATION <- (LANES<=1.2, LENGTH<=20, PURPOSE<=6, REL-L<=1, RIVER<=11) [RHS<=7]` | #3404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3388 `LOCATION <- (ERECTED<=11, LANES<=1.2, LENGTH<=90, RIVER<=1) [RHS<=7]` | #3389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3750 `LOCATION <- (ERECTED<=7, LENGTH<=70, REL-L<=0, RIVER<=1) [RHS<=6]` | #3449, #3472, #3473, #3668 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 6 | #3798 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #3450, #3462, #3519, #3526, #3545, #3548, #3561, #3562, #3589, #3620, #3631, #3658, #3663, #3725, #3726, #3729, #3756, #3758, #3793, #3797, #3849, #3852 | condizione ridondante × 22 |
| RHS=LOCATION, soglia 6 | #3457 `LOCATION <- (ERECTED<=12, LANES<=1.2, LENGTH<=50, MATERIAL<=2, RIVER<=1) [RHS<=6]` | #3499 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #3458 `LOCATION <- (ERECTED<=11, LANES<=1.2, LENGTH<=90, MATERIAL<=2, RIVER<=1) [RHS<=6]` | #3537, #3755 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 6 | #3606 `LOCATION <- (ERECTED<=2, LENGTH<=40, REL-L<=0) [RHS<=6]` | #3470, #3471, #3492, #3493, #3496, #3505, #3554, #3557, #3558, #3563, #3564, #3565, #3617, #3667, #3745, #3746, #3751, #3752, #3753, #3754, #3765, #3766, #3785, #3791, #3833, #3868, #3873, #3874, #3875 | condizione ridondante × 29 |
| RHS=LOCATION, soglia 6 | #3788 `LOCATION <- (CLEAR-G<=12, ID<=2, LANES<=1.2, LENGTH<=110, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=6]` | #3476, #3737, #3805, #3810, #3894 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #3487 `LOCATION <- (LANES<=1.2, LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #3488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3808 `LOCATION <- (CLEAR-G<=12, ID<=2, LENGTH<=100, REL-L<=0, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=6]` | #3509 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #3601 `LOCATION <- (ERECTED<=12, LANES<=1.2, LENGTH<=50, REL-L<=1, RIVER<=1) [RHS<=6]` | #3602, #3603 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #3734 `LOCATION <- (ID<=2, LANES<=1.2, LENGTH<=80, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #3611, #3804 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 6 | #3865 `LOCATION <- (ERECTED<=12, ID<=1, LANES<=1.2, LENGTH<=40, RIVER<=11) [RHS<=6]` | #3672 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #3722 `LOCATION <- (LANES<=1.2, LENGTH<=70, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #3723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3727 `LOCATION <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6, RIVER<=12, SPAN<=5, TYPE<=4) [RHS<=6]` | #3730, #3757, #3759, #3796, #3839, #3851, #3884 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #3866 `LOCATION <- (ERECTED<=12, ID<=1, LANES<=1.2, LENGTH<=120, RIVER<=1) [RHS<=6]` | #3769, #3869, #3888 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #3905 `LOCATION <- (LANES<=1.2, LENGTH<=20, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=5]` | #3950, #3956, #4027 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 5 | #3906 `LOCATION <- (LANES<=1.2, LENGTH<=10, RIVER<=11) [RHS<=5]` | #4015 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #3988 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=5]` | #3909, #3911, #3912, #3925, #3941, #3944, #3946, #3969, #3978, #3979, #3981, #3985, #3999, #4000, #4011, #4013, #4023, #4026, #4030, #4035, #4048, #4049, #4050, #4057, #4058, #4061, #4062, #4063 | condizione ridondante × 28 |
| RHS=LOCATION, soglia 5 | #3910 `LOCATION <- (ERECTED<=12, ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=1) [RHS<=5]` | #3965 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #3955 `LOCATION <- (ID<=1, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=5]` | #3928, #3947, #3963, #3971, #3990, #4029, #4043, #4051 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 5 | #3957 `LOCATION <- (LANES<=1.2, LENGTH<=20, REL-L<=1, RIVER<=11) [RHS<=5]` | #3943 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #4016 `LOCATION <- (LANES<=1.2, LENGTH<=40, MATERIAL<=2, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=5]` | #3993 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #4002 `LOCATION <- (ERECTED<=0, ID<=1, LANES<=1.2, RIVER<=1) [RHS<=5]` | #4038 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #4086 `LOCATION <- (ERECTED<=12, LENGTH<=10, MATERIAL<=2, REL-L<=0) [RHS<=4]` | #4085, #4094, #4125, #4174, #4176, #4212, #4227, #4270, #4272, #4347 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #4179 `LOCATION <- (ERECTED<=10, LANES<=1.2, LENGTH<=90, PURPOSE<=6, RIVER<=1) [RHS<=4]` | #4089, #4090, #4168, #4189, #4190, #4278, #4279 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 4 | #4230 `LOCATION <- (ERECTED<=12, LENGTH<=20, REL-L<=0, SPAN<=5) [RHS<=4]` | #4095, #4129, #4175, #4183, #4223, #4271, #4339 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 4 | #4153 `LOCATION <- (ERECTED<=12, LANES<=1.2, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=4]` | #4254, #4349, #4351 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 4 | #4170 `LOCATION <- (LANES<=1.2, LENGTH<=0, REL-L<=0, RIVER<=11) [RHS<=4]` | #4226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #4375 `LOCATION <- (LANES<=1.2, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=3]` | #4358, #4374, #4388, #4436, #4513, #4519, #4526, #4530 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 3 | #4370 `LOCATION <- (ERECTED<=11, LENGTH<=0, RIVER<=11) [RHS<=3]` | #4365, #4484, #4517 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #4461 `LOCATION <- (LENGTH<=0, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=3]` | #4368, #4404, #4471, #4507 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #4414 `LOCATION <- (LANES<=0.9, LENGTH<=0, REL-L<=0, RIVER<=11) [RHS<=3]` | #4387, #4466 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #4410 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=0, REL-L<=0, SPAN<=5) [RHS<=3]` | #4429 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #4511 `LOCATION <- (LANES<=1.2, LENGTH<=0, MATERIAL<=2, RIVER<=11) [RHS<=3]` | #4503, #4504, #4512 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #4633 `LOCATION <- (ID<=1, LENGTH<=0, REL-L<=0, RIVER<=11) [RHS<=2]` | #4557, #4571, #4608, #4617, #4635, #4636, #4647, #4654, #4663, #4679, #4684, #4715 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 8 | #4838 `PURPOSE <- (RIVER<=12) [RHS<=8]` | #4840, #4843, #4844, #4847, #4848 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 7 | #4850 `PURPOSE <- (ERECTED<=6, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=7]` | #4893 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4915 `PURPOSE <- (ERECTED<=2, RIVER<=11, TYPE<=7) [RHS<=7]` | #4851, #4957, #4996 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4873 `PURPOSE <- (ERECTED<=3, LOCATION<=7, MATERIAL<=4) [RHS<=7]` | #4874, #4878, #4879, #4939, #4941, #4953, #4968, #4969, #4971, #4978, #5006 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #4881 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #4885, #4887, #4889, #4929, #4938, #4940, #4943, #4944, #4955, #4975, #4981, #5000, #5001 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 7 | #4894 `PURPOSE <- (ERECTED<=12, RIVER<=11, SPAN<=12, TYPE<=5) [RHS<=7]` | #4910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4895 `PURPOSE <- (ERECTED<=3, RIVER<=11, SPAN<=12, TYPE<=7) [RHS<=7]` | #4911, #4936 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #4920 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #4905, #4906, #4908, #4909, #4935, #4937, #5020, #5023, #5028 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #4991 `PURPOSE <- (ERECTED<=2, REL-L<=0, RIVER<=11) [RHS<=7]` | #4930, #5022 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4976 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #4952, #4967 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #5012 `PURPOSE <- (ERECTED<=6, LOCATION<=9, SPAN<=5) [RHS<=7]` | #4964, #5014 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5025 `PURPOSE <- (LENGTH<=20, MATERIAL<=2, REL-L<=12) [RHS<=7]` | #5026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 80 | #5875 `LENGTH <- (ERECTED<=0, LANES<=1.2, LOCATION<=2, PURPOSE<=6) [RHS<=80]` | #5854, #5856, #5863, #5870, #5879, #5881, #5882, #5883, #5884, #5894 | condizione ridondante × 10 |
| RHS=LENGTH, soglia 80 | #5862 `LENGTH <- (ERECTED<=0, ID<=1, LANES<=1.2, LOCATION<=4, MATERIAL<=4) [RHS<=80]` | #5855, #5858, #5859, #5860, #5865, #5866, #5867, #5868, #5869, #5871, #5872, #5873, #5876, #5885, #5890, #5892, #5895, #5896 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LENGTH, soglia 80 | #5874 `LENGTH <- (ERECTED<=0, ID<=1, LANES<=1.2, LOCATION<=4, REL-L<=0) [RHS<=80]` | #5878, #5888, #5891, #5893 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=LENGTH, soglia 20 | #5970 `LENGTH <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=20]` | #5916, #5917, #5925, #5926, #5939, #5940, #5942, #5945, #5947, #5949, #5951, #5952, #5953, #5955, #5957, #5958, #5960, #5961, #5962, #5967, #5968, #5971, #5972, #5973, #5974, #5975, #5976, #5979, #5982, #5985, #5986, #5987, #5992, #5993, #6003 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 20 | #5923 `LENGTH <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=2, PURPOSE<=6, TYPE<=6) [RHS<=20]` | #5918, #5919, #5924, #5929, #5931, #5933, #5936, #5937, #5938, #5941, #5943, #5944, #5946, #5948, #5950, #5956, #5964, #5966, #5980, #5981, #5984, #5988, #5990, #5991, #5995, #5996, #6002 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=LENGTH, soglia 0 | #6036 `LENGTH <- (CLEAR-G<=12, ERECTED<=0, ID<=1, LOCATION<=4, PURPOSE<=6) [RHS<=0]` | #6005, #6046, #6056, #6057, #6067, #6120, #6121, #6122, #6139, #6151, #6157 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 0 | #6006 `LENGTH <- (ERECTED<=12, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=12) [RHS<=0]` | #6039, #6073 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #6173 `LANES <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=20, RIVER<=11) [RHS<=1]` | #6219, #6435 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #6635 `LANES <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #6724, #6963, #7026 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #6714 `LANES <- (CLEAR-G<=12, ERECTED<=1, ID<=1, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #6734, #6992, #7161, #7162, #7246, #7338, #7406, #7443 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #7461 `LANES <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=20, PURPOSE<=7, RIVER<=11) [RHS<=0]` | #7704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7733 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #7732, #7734, #7766, #7798, #7831, #7846, #7865, #7891, #7917, #7920, #7972, #8028, #8048, #8049, #8069, #8186, #8326, #8327, #8328, #8329, #8332, #8333, #8335, #8344, #8345, #8346, #8402 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #8096 `CLEAR-G <- (ERECTED<=12, LENGTH<=40, TYPE<=4) [RHS<=0]` | #7742, #7761, #7815, #7816, #7817, #8098, #8278, #8281, #8336, #8422 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7763 `CLEAR-G <- (ERECTED<=7, LENGTH<=50, RIVER<=1) [RHS<=0]` | #7743, #7746, #7762, #7764, #7765, #7768, #7784, #7785, #7788, #7807, #7866, #7874, #7909, #7923, #7924, #7928, #7939, #7940, #7949, #7950, #7951, #7975, #7984, #7985, #7986, #8006, #8034, #8042, #8053, #8080, #8109, #8115, #8196, #8197, #8198, #8210, #8213, #8214, #8215, #8238, #8295, #8304, #8305, #8307, #8315, #8414 | condizione ridondante × 44; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7814 `CLEAR-G <- (ID<=1, LANES<=1.2, LOCATION<=0) [RHS<=0]` | #7754, #7959, #7968, #8024, #8031, #8127, #8141, #8228, #8357, #8375, #8409, #8416 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7758 `CLEAR-G <- (LENGTH<=40, LOCATION<=12, MATERIAL<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #7778, #8177, #8239, #8290, #8380 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7906 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #7770, #7780, #7801, #7824, #7864, #7974, #8046, #8075, #8271, #8349, #8387 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7905 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #7771, #8045, #8274, #8350 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7776 `CLEAR-G <- (LENGTH<=40, RIVER<=11, SPAN<=3, T-OR-D<=12, TYPE<=4) [RHS<=0]` | #7832 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #7996 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #7786, #7830, #8129, #8148, #8296, #8348 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8250 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #7796, #7848, #8008, #8187, #8208, #8211, #8212, #8265, #8303 | condizione ridondante × 9 |
| RHS=CLEAR-G, soglia 0 | #7820 `CLEAR-G <- (LENGTH<=10, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #7797, #7799, #7849, #7961, #8055, #8057, #8162, #8227 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7808 `CLEAR-G <- (LANES<=1.2, LENGTH<=50, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=0]` | #7823, #8306 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7828 `CLEAR-G <- (LANES<=1.2, LENGTH<=70, MATERIAL<=4, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #8297 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8097 `CLEAR-G <- (ERECTED<=12, LENGTH<=30, TYPE<=5) [RHS<=0]` | #7833, #7834, #8146, #8280, #8410, #8411, #8412, #8413 | condizione ridondante × 8 |
| RHS=CLEAR-G, soglia 0 | #7894 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #8384 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #7964 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=12) [RHS<=0]` | #7896, #8291 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7981 `CLEAR-G <- (LANES<=1.2, LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=0]` | #7937, #8003, #8216, #8352 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7938 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, RIVER<=11, SPAN<=5, T-OR-D<=12) [RHS<=0]` | #8201, #8383 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #7958 `CLEAR-G <- (LANES<=1.2, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #8183, #8184 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #8209 `CLEAR-G <- (LENGTH<=20, PURPOSE<=6, SPAN<=3, T-OR-D<=12, TYPE<=3) [RHS<=0]` | #7963 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8207 `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, RIVER<=11, T-OR-D<=12) [RHS<=0]` | #7971 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #7976 `CLEAR-G <- (LANES<=1.2, LOCATION<=1, MATERIAL<=4, REL-L<=12, TYPE<=5) [RHS<=0]` | #8374 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8033 `CLEAR-G <- (ID<=2, LENGTH<=20, MATERIAL<=2, RIVER<=11, SPAN<=5) [RHS<=0]` | #8071, #8145 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8433 `T-OR-D <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=80, PURPOSE<=6, REL-L<=1, RIVER<=11) [RHS<=0]` | #8529, #8681 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8434 `T-OR-D <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8477, #8684, #8993, #9040 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8961 `T-OR-D <- (ERECTED<=2, LOCATION<=3, SPAN<=12, TYPE<=5) [RHS<=0]` | #8438, #8470, #8797, #8864, #8948, #8973, #8983, #9012 | condizione ridondante × 8 |
| RHS=T-OR-D, soglia 0 | #8492 `T-OR-D <- (ERECTED<=9, ID<=1, LANES<=1.2, LENGTH<=120) [RHS<=0]` | #8439, #8508, #8517, #8518, #8615, #8627, #8641, #8698, #8761, #8843, #8877, #8967, #8968, #8992, #9023, #9034 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8440 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=11, SPAN<=5) [RHS<=0]` | #8955, #8978, #9011 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8441 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #8513, #8607, #8608, #8867, #9077, #9086, #9087 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8620 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=3, PURPOSE<=5, REL-L<=1) [RHS<=0]` | #8443, #8750, #8891, #9032 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8557 `T-OR-D <- (ERECTED<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=0]` | #8445, #8489, #8491, #8561, #8590, #8591, #8658, #8666, #8667, #8692, #8734, #8753, #8813, #8822, #8834, #8848, #8861, #8888, #8893, #8957, #9057, #9066, #9068 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8450 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=12) [RHS<=0]` | #8505, #8740 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8689 `T-OR-D <- (LENGTH<=40, RIVER<=1, TYPE<=4) [RHS<=0]` | #8451, #8494, #8594, #8655, #8790, #8842, #8990, #9043, #9060 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #8452 `T-OR-D <- (LENGTH<=0, LOCATION<=12, TYPE<=5) [RHS<=0]` | #8453, #8690, #9061 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8454 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=4, PURPOSE<=6, REL-L<=12, TYPE<=5) [RHS<=0]` | #8456, #8595, #8596, #8814, #8845, #8846, #8994 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8703 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #8455, #8497, #8776, #9079 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8458 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=120, LOCATION<=7) [RHS<=0]` | #8547, #8552, #8609, #8626, #8661, #8663, #8677, #8717, #9101 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #9008 `T-OR-D <- (ERECTED<=4, LENGTH<=80, REL-L<=1) [RHS<=0]` | #8460, #8461, #8466, #8507, #8567, #8569, #8576, #8581, #8675, #8764, #8807, #8809, #8810, #8833, #8851, #8950, #9009, #9010, #9029 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8937 `T-OR-D <- (ERECTED<=12, LENGTH<=120, RIVER<=11, TYPE<=4) [RHS<=0]` | #8462, #8612, #8775, #8939, #9096 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8575 `T-OR-D <- (ERECTED<=9, LENGTH<=120, LOCATION<=12, TYPE<=5) [RHS<=0]` | #8464, #8580, #8884, #9052 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8469 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=3, REL-L<=1, SPAN<=5) [RHS<=0]` | #8479, #8564, #8686, #8687, #8824, #8935, #9002, #9004 | condizione ridondante × 8 |
| RHS=T-OR-D, soglia 0 | #8478 `T-OR-D <- (ID<=1, LANES<=1.2, PURPOSE<=6, REL-L<=1, RIVER<=11, SPAN<=12, TYPE<=4) [RHS<=0]` | #8894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8495 `T-OR-D <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=12, TYPE<=5) [RHS<=0]` | #8481, #8559 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8584 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=10, RIVER<=12, TYPE<=5) [RHS<=0]` | #8483, #8501, #8943 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8770 `T-OR-D <- (LANES<=1.2, LENGTH<=50, RIVER<=11, TYPE<=5) [RHS<=0]` | #8484, #8502, #8585, #8749, #8903, #8944, #9099 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8485 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=120, RIVER<=12, TYPE<=4) [RHS<=0]` | #8522, #8719, #8766 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8768 `T-OR-D <- (LANES<=1.2, LENGTH<=120, RIVER<=1, TYPE<=5) [RHS<=0]` | #8486, #8583 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8739 `T-OR-D <- (LANES<=1.2, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #8487, #8523, #8694, #8767, #8769, #8827, #8918 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8771 `T-OR-D <- (LANES<=1.2, LENGTH<=10, RIVER<=12, TYPE<=5) [RHS<=0]` | #8488, #8919 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8496 `T-OR-D <- (ID<=2, LENGTH<=30, SPAN<=5, TYPE<=4) [RHS<=0]` | #8796 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8556 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=12, REL-L<=0) [RHS<=0]` | #8506, #8568, #8763, #8808, #8850, #9016 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8857 `T-OR-D <- (ERECTED<=12, LANES<=1.2, LENGTH<=70, TYPE<=4) [RHS<=0]` | #8519, #8603, #8936, #8942, #9035, #9051, #9095, #9098 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8530 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, RIVER<=11) [RHS<=0]` | #8538, #8600, #8685, #8748, #8854 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8598 `T-OR-D <- (ERECTED<=12, ID<=1, LENGTH<=100, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #8532, #8628, #8634, #8700, #8800, #8954, #8981, #9022 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8533 `T-OR-D <- (ERECTED<=7, LENGTH<=120, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #8602, #8732, #9024, #9094 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8780 `T-OR-D <- (ERECTED<=1, LENGTH<=120, TYPE<=6) [RHS<=0]` | #8534, #8707, #8773, #9076 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8624 `T-OR-D <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=0]` | #8539, #8660 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8765 `T-OR-D <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | #8540, #8625, #8704 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8545 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #8863 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8546 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=12, SPAN<=3, TYPE<=4) [RHS<=0]` | #8831, #8868 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8705 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=1) [RHS<=0]` | #8551, #8706, #8820, #8821, #9058, #9059 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8643 `T-OR-D <- (ERECTED<=9, LANES<=1.2, LENGTH<=120, REL-L<=1) [RHS<=0]` | #8553, #8657, #8662, #8733, #8966 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #8555 `T-OR-D <- (ERECTED<=5, LENGTH<=120, LOCATION<=12, REL-L<=1) [RHS<=0]` | #8678, #8832, #8881, #8883, #8910, #8965 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #8562 `T-OR-D <- (LENGTH<=40, LOCATION<=7, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #8599, #9041 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8571 `T-OR-D <- (ERECTED<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #8899 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8572 `T-OR-D <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=40) [RHS<=0]` | #8610, #8747, #9053 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8774 `T-OR-D <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=100, RIVER<=11, TYPE<=6) [RHS<=0]` | #8573 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8574 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=10, TYPE<=5) [RHS<=0]` | #8674, #8874, #8949 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8577 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=7, TYPE<=5) [RHS<=0]` | #8715, #8787, #8838, #8912, #8953 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8588 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=7, PURPOSE<=6, REL-L<=12, TYPE<=4) [RHS<=0]` | #8791 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8593 `T-OR-D <- (CLEAR-G<=12, ID<=1, LENGTH<=40, REL-L<=1, RIVER<=12) [RHS<=0]` | #8723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8601 `T-OR-D <- (LENGTH<=40, LOCATION<=12, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #8731, #8741, #8986 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8604 `T-OR-D <- (LENGTH<=40, LOCATION<=0) [RHS<=0]` | #8829, #8830, #8917, #9017, #9065 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #8611 `T-OR-D <- (LENGTH<=40, LOCATION<=12, SPAN<=5, TYPE<=4) [RHS<=0]` | #8635, #8636 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8617 `T-OR-D <- (ERECTED<=0, ID<=1, SPAN<=12, TYPE<=4) [RHS<=0]` | #8803, #9027 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8668 `T-OR-D <- (ERECTED<=12, LENGTH<=120, REL-L<=0, RIVER<=1) [RHS<=0]` | #8629, #8669 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8670 `T-OR-D <- (ERECTED<=12, LENGTH<=70, REL-L<=0, RIVER<=12) [RHS<=0]` | #8630, #8632, #8672, #8697 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8671 `T-OR-D <- (ERECTED<=12, LENGTH<=50, REL-L<=1, RIVER<=11) [RHS<=0]` | #8631, #8673, #8716, #8801, #8878, #8879, #8980, #9021 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #9083 `T-OR-D <- (CLEAR-G<=12, LENGTH<=20, TYPE<=4) [RHS<=0]` | #8644, #8840, #8988, #9044, #9062, #9084 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=T-OR-D, soglia 0 | #8645 `T-OR-D <- (ERECTED<=2, ID<=1, LANES<=1.2, RIVER<=11, SPAN<=12, TYPE<=4) [RHS<=0]` | #8683 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8841 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=12, TYPE<=5) [RHS<=0]` | #8654, #9089 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8656 `T-OR-D <- (ID<=2, LENGTH<=40, PURPOSE<=6, RIVER<=12, TYPE<=4) [RHS<=0]` | #8828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8804 `T-OR-D <- (LANES<=1.2, LENGTH<=50, PURPOSE<=6, RIVER<=11, TYPE<=5) [RHS<=0]` | #8679, #8721, #8743, #8806, #8882, #8929, #8982, #9001, #9075, #9085 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #8696 `T-OR-D <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=120, REL-L<=1, RIVER<=11) [RHS<=0]` | #8979 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8805 `T-OR-D <- (LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=0]` | #8720, #8880 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8724 `T-OR-D <- (LENGTH<=10, LOCATION<=4, SPAN<=5) [RHS<=0]` | #8755, #8756, #9028 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8772 `T-OR-D <- (ERECTED<=0, ID<=1, RIVER<=11, TYPE<=4) [RHS<=0]` | #9015 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8785 `T-OR-D <- (CLEAR-G<=12, ID<=1, LENGTH<=40, LOCATION<=12) [RHS<=0]` | #8839, #8852, #8866, #8989, #9088 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8816 `T-OR-D <- (ERECTED<=12, ID<=1, LENGTH<=100, RIVER<=12, SPAN<=5) [RHS<=0]` | #9020 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8819 `T-OR-D <- (ERECTED<=12, LANES<=1.2, LENGTH<=120, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8974, #9078 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8826 `T-OR-D <- (LANES<=1.2, LENGTH<=120, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=0]` | #8902, #9074 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8844 `T-OR-D <- (ERECTED<=4, LENGTH<=120, REL-L<=1, SPAN<=5) [RHS<=0]` | #8858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8872 `T-OR-D <- (ERECTED<=7, LENGTH<=120, LOCATION<=12, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #8875, #8926, #8951 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8920 `T-OR-D <- (LANES<=1.2, LENGTH<=120, REL-L<=1, TYPE<=4) [RHS<=0]` | #8889, #8914 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #9007 `T-OR-D <- (ERECTED<=3, LENGTH<=120, REL-L<=1) [RHS<=0]` | #8922, #9080 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8940 `T-OR-D <- (ERECTED<=9, LENGTH<=120, RIVER<=11, TYPE<=5) [RHS<=0]` | #8941, #9092, #9097 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #9105 `MATERIAL <- (ERECTED<=6, LOCATION<=12) [RHS<=5]` | #9123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #9107 `MATERIAL <- (T-OR-D<=12) [RHS<=5]` | #9108, #9111 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #9115 `MATERIAL <- (ERECTED<=12, ID<=2, LOCATION<=12) [RHS<=5]` | #9122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9271 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=40, REL-L<=0) [RHS<=3]` | #9124, #9140, #9207, #9289, #9298, #9376, #9420, #9444, #9446 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9128 `MATERIAL <- (ERECTED<=12, LENGTH<=20, SPAN<=5) [RHS<=3]` | #9125, #9126, #9127, #9136, #9152, #9156, #9157, #9161, #9168, #9172, #9176, #9178, #9212, #9222, #9227, #9283, #9292, #9324, #9414, #9472 | condizione ridondante × 20 |
| RHS=MATERIAL, soglia 3 | #9149 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=3]` | #9129, #9139, #9153, #9154, #9160, #9162, #9206, #9268, #9306, #9351, #9359, #9360, #9375, #9377, #9396, #9397, #9417, #9430, #9431, #9433, #9443, #9528, #9531 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 3 | #9132 `MATERIAL <- (CLEAR-G<=12, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #9244, #9261, #9287, #9325, #9427 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9133 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=1) [RHS<=3]` | #9137, #9146, #9174, #9185, #9190, #9198, #9224, #9240, #9241, #9242, #9251, #9252, #9276, #9313, #9327, #9369, #9392, #9426, #9450, #9453, #9469, #9545 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #9217 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #9141, #9423, #9511 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9277 `MATERIAL <- (ERECTED<=4, LENGTH<=80, LOCATION<=10) [RHS<=3]` | #9143, #9144, #9145, #9181, #9182, #9183, #9187, #9257, #9264, #9266, #9278, #9303, #9379, #9380, #9385, #9386, #9391, #9402, #9405, #9457, #9458, #9498, #9535, #9536 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9147 `MATERIAL <- (ERECTED<=12, LENGTH<=70, PURPOSE<=6, RIVER<=11) [RHS<=3]` | #9232, #9288, #9344, #9488 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9297 `MATERIAL <- (ID<=1, LENGTH<=120, LOCATION<=7, REL-L<=0) [RHS<=3]` | #9148, #9165, #9173, #9221, #9229, #9356, #9478, #9484, #9526 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 3 | #9466 `MATERIAL <- (ERECTED<=4, LENGTH<=110, REL-L<=0) [RHS<=3]` | #9150, #9175, #9180, #9184, #9186, #9191, #9199, #9200, #9235, #9247, #9248, #9260, #9285, #9350, #9411, #9419, #9436, #9456, #9462, #9480, #9524 | condizione ridondante × 21 |
| RHS=MATERIAL, soglia 3 | #9151 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=1, TYPE<=6) [RHS<=3]` | #9311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9310 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=6, SPAN<=3) [RHS<=3]` | #9159, #9208, #9416, #9424 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #9163 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, SPAN<=5) [RHS<=3]` | #9522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9532 `MATERIAL <- (ID<=1, LENGTH<=40, LOCATION<=8, SPAN<=5) [RHS<=3]` | #9166, #9209, #9223, #9284, #9333, #9398 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #9201 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #9171 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9177 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=6, RIVER<=11, SPAN<=5) [RHS<=3]` | #9219, #9220, #9231 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9334 `MATERIAL <- (ERECTED<=6, ID<=1, LENGTH<=110, REL-L<=0) [RHS<=3]` | #9179 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9193 `MATERIAL <- (LENGTH<=100, LOCATION<=0, PURPOSE<=7, TYPE<=6) [RHS<=3]` | #9308 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9214 `MATERIAL <- (LENGTH<=10, LOCATION<=5, SPAN<=3, TYPE<=7) [RHS<=3]` | #9196, #9225, #9243, #9290, #9316, #9352, #9355, #9448, #9500 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 3 | #9281 `MATERIAL <- (ERECTED<=12, LENGTH<=30, PURPOSE<=6) [RHS<=3]` | #9204, #9263, #9265, #9267, #9341, #9486, #9499 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 3 | #9250 `MATERIAL <- (ERECTED<=4, LENGTH<=110, REL-L<=0, RIVER<=12) [RHS<=3]` | #9210, #9262, #9286, #9354, #9365, #9508 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9218 `MATERIAL <- (CLEAR-G<=12, LENGTH<=30, LOCATION<=8, PURPOSE<=6) [RHS<=3]` | #9312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9353 `MATERIAL <- (ERECTED<=10, LENGTH<=110, REL-L<=0, SPAN<=5) [RHS<=3]` | #9226, #9270 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9228 `MATERIAL <- (CLEAR-G<=12, LENGTH<=30, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #9459, #9493 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9540 `MATERIAL <- (ERECTED<=5, LENGTH<=30) [RHS<=3]` | #9234, #9343, #9403, #9487 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #9236 `MATERIAL <- (ERECTED<=4, LANES<=1.2, LENGTH<=120, REL-L<=0) [RHS<=3]` | #9246, #9330, #9371, #9435, #9479 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #9406 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, PURPOSE<=6, RIVER<=11, SPAN<=3) [RHS<=3]` | #9237, #9407 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9516 `MATERIAL <- (LENGTH<=120, LOCATION<=1, REL-L<=0, SPAN<=5) [RHS<=3]` | #9239, #9253, #9269, #9302, #9366, #9437, #9463, #9464, #9474, #9490 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 3 | #9249 `MATERIAL <- (ERECTED<=12, LENGTH<=70, REL-L<=0, RIVER<=11) [RHS<=3]` | #9473, #9523, #9525 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9492 `MATERIAL <- (CLEAR-G<=12, LENGTH<=50, PURPOSE<=6, REL-L<=12, SPAN<=3) [RHS<=3]` | #9254, #9317, #9442 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #9538 `MATERIAL <- (ERECTED<=7, LENGTH<=20) [RHS<=3]` | #9256, #9280, #9305, #9329, #9434, #9468 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #9467 `MATERIAL <- (ERECTED<=6, LENGTH<=50, REL-L<=0) [RHS<=3]` | #9274, #9294, #9321, #9364, #9368, #9409, #9428, #9439 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 3 | #9346 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #9275, #9384, #9425 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9279 `MATERIAL <- (ERECTED<=12, LOCATION<=1, PURPOSE<=6, TYPE<=12) [RHS<=3]` | #9318, #9337, #9338, #9367, #9438, #9475, #9514 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9295 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=30) [RHS<=3]` | #9328, #9362, #9394, #9415, #9476, #9529, #9533 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9304 `MATERIAL <- (ERECTED<=12, LANES<=0.9, LENGTH<=120, LOCATION<=12) [RHS<=3]` | #9382, #9422, #9441, #9541, #9542 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9314 `MATERIAL <- (LENGTH<=20, LOCATION<=12, REL-L<=0) [RHS<=3]` | #9363, #9460, #9465, #9512 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9319 `MATERIAL <- (LENGTH<=20, LOCATION<=2, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=3]` | #9482, #9483 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9322 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=110, LOCATION<=10) [RHS<=3]` | #9378, #9471 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9387 `MATERIAL <- (ERECTED<=12, LENGTH<=110, LOCATION<=11, REL-L<=0, RIVER<=12) [RHS<=3]` | #9326, #9390, #9401, #9507 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9342 `MATERIAL <- (ERECTED<=7, LENGTH<=120, LOCATION<=6, PURPOSE<=7) [RHS<=3]` | #9349, #9381, #9477, #9489, #9537 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9345 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=3]` | #9408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9357 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=120, LOCATION<=7, REL-L<=12) [RHS<=3]` | #9418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9519 `MATERIAL <- (LENGTH<=120, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=3]` | #9370, #9496 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9412 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=7, REL-L<=0, SPAN<=5) [RHS<=3]` | #9372, #9383, #9445, #9461, #9495, #9501, #9502, #9503, #9518 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #9543 `MATERIAL <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, TYPE<=7) [RHS<=3]` | #9400, #9449, #9451 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9404 `MATERIAL <- (ERECTED<=12, LANES<=0.9, LENGTH<=120) [RHS<=3]` | #9491 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9421 `MATERIAL <- (LANES<=1.2, LENGTH<=120, REL-L<=0, RIVER<=11, TYPE<=7) [RHS<=3]` | #9509 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9660 `MATERIAL <- (ERECTED<=7, LENGTH<=40, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #9546, #9550, #9556, #9562, #9579, #9595, #9597, #9601, #9603, #9637, #9946, #9981, #10061, #10064, #10092, #10137, #10138, #10162, #10163, #10172, #10173, #10174, #10175, #10176, #10295, #10303 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #10202 `MATERIAL <- (ERECTED<=3, LENGTH<=10, REL-L<=12) [RHS<=0]` | #9547, #9586, #9604, #9606, #9621, #9629, #9631, #9667, #9670, #9720, #9721, #9722, #9748, #9796, #9798, #9813, #9817, #9854, #9887, #9897, #9909, #9922, #9930, #9935, #9963, #9986, #9994, #10022, #10029, #10034, #10067, #10083, #10099, #10101, #10103, #10232, #10256, #10257, #10266 | condizione ridondante × 39 |
| RHS=MATERIAL, soglia 0 | #9551 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #9830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9553 `MATERIAL <- (ID<=1, LENGTH<=110, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #9588, #9609, #9650, #9671, #9672, #9683, #9716, #9717, #9799, #9800, #9824, #9845, #9895, #10002, #10035, #10084, #10089, #10097, #10150, #10178 | condizione ridondante × 20 |
| RHS=MATERIAL, soglia 0 | #9558 `MATERIAL <- (LENGTH<=120, LOCATION<=0, TYPE<=3) [RHS<=0]` | #9561, #9616, #9688, #9689, #9734, #9929 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10313 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #9559, #9578, #9594, #9596, #9599, #9602, #9610, #9643, #9662, #9677, #9938, #9952, #9973, #10036, #10072, #10127, #10155, #10218, #10287, #10289 | condizione ridondante × 20 |
| RHS=MATERIAL, soglia 0 | #9563 `MATERIAL <- (CLEAR-G<=12, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #9564, #9730, #9780, #9801, #9852, #9921, #9944, #9972, #10046, #10109, #10189, #10214 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #9863 `MATERIAL <- (ID<=1, LENGTH<=110, LOCATION<=10, SPAN<=5, TYPE<=5) [RHS<=0]` | #9565, #9566, #9589, #9690, #9768, #9833, #9984, #10115, #10157 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 0 | #9639 `MATERIAL <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=5) [RHS<=0]` | #9570, #9575, #9576, #9580, #9645, #9648, #9711, #9737, #9777, #9779, #9837, #9890, #9915, #9927, #9964, #9968, #9977, #10054, #10192, #10263, #10312 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9573 `MATERIAL <- (ERECTED<=3, LENGTH<=30, RIVER<=11) [RHS<=0]` | #9593, #9600, #9608, #9763, #9807, #9839, #9842, #9864, #9906, #9956, #9993, #9996, #9999, #10085, #10128, #10228, #10260 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9574 `MATERIAL <- (ERECTED<=1, LENGTH<=120, RIVER<=11) [RHS<=0]` | #9827, #9959 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9584 `MATERIAL <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=0]` | #9585, #9633, #9664, #9699, #10183, #10185 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #9649 `MATERIAL <- (LENGTH<=20, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=0]` | #9590, #9755, #9970, #9982, #10281 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #9797 `MATERIAL <- (ERECTED<=5, LENGTH<=30, RIVER<=11, SPAN<=5) [RHS<=0]` | #9598, #9701, #9828, #9853, #9997, #10080, #10242, #10258 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #9605 `MATERIAL <- (ERECTED<=6, LENGTH<=110, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #9607, #9758, #9803, #9847, #9885, #10041, #10227, #10244, #10310 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #9641 `MATERIAL <- (ERECTED<=2, LOCATION<=4, REL-L<=0, SPAN<=3) [RHS<=0]` | #9611, #9661, #9694, #9696, #9707, #9709, #9733, #9806, #9819, #9889, #10014, #10117, #10171, #10296 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #9865 `MATERIAL <- (ERECTED<=3, LENGTH<=10, LOCATION<=12) [RHS<=0]` | #9612, #9622, #9630, #9666, #9669, #9794, #9802, #9816, #9843, #9874, #9893, #9898, #9917, #9923, #9934, #10003, #10081, #10100, #10170, #10216, #10268 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10179 `MATERIAL <- (ID<=1, LENGTH<=80, LOCATION<=7, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #9613, #9636, #9810, #9896, #10052, #10151 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #10111 `MATERIAL <- (ERECTED<=2, LANES<=0.9, LENGTH<=120) [RHS<=0]` | #9614, #9644, #9646, #9718, #9776, #9857, #9969, #10045, #10245 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 0 | #9617 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=1, TYPE<=5) [RHS<=0]` | #9626, #9659, #9715, #9766, #9787, #9790, #9793, #9850, #9860, #9951, #9953, #9976, #10048, #10122, #10154, #10273, #10288 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #10237 `MATERIAL <- (ID<=1, LENGTH<=110, REL-L<=0, TYPE<=3) [RHS<=0]` | #9619, #9673, #9731, #10096 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #9624 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=4, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #9712, #9750, #9751, #9789, #9792, #9878, #9978, #10017, #10063, #10148 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #9652 `MATERIAL <- (ERECTED<=12, LOCATION<=1, PURPOSE<=6, SPAN<=12) [RHS<=0]` | #9625, #9752, #9760, #9809, #9886, #10012, #10134, #10277 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 0 | #9653 `MATERIAL <- (ERECTED<=12, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #9627, #9772, #9883, #10006, #10094, #10302 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9655 `MATERIAL <- (ERECTED<=2, LOCATION<=4, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #9634 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9640 `MATERIAL <- (ERECTED<=1, LOCATION<=7, REL-L<=0, SPAN<=5) [RHS<=0]` | #9654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9642 `MATERIAL <- (ERECTED<=12, LENGTH<=20, PURPOSE<=7, TYPE<=7) [RHS<=0]` | #9658, #9771, #9805, #9877, #9894, #9912, #9940, #10239 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #9647 `MATERIAL <- (ERECTED<=5, LENGTH<=30, PURPOSE<=7, TYPE<=7) [RHS<=0]` | #9663, #9804, #9848, #10011, #10188, #10243 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9651 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #9759, #9782, #9884, #10007, #10095, #10247 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #9741 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #9656, #9926, #10199 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9674 `MATERIAL <- (ERECTED<=3, LENGTH<=110, LOCATION<=12, REL-L<=0) [RHS<=0]` | #9675, #9684, #9685, #9686, #9695, #9706, #9708, #9726, #9767, #9783, #9788, #9791, #9815, #9858, #9939, #9967, #10005, #10016, #10071, #10093, #10129, #10164, #10304 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=MATERIAL, soglia 0 | #9682 `MATERIAL <- (ERECTED<=7, ID<=1, LENGTH<=30, PURPOSE<=7, REL-L<=1) [RHS<=0]` | #9745, #10116 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9697 `MATERIAL <- (ID<=1, LANES<=1.2, LENGTH<=120, REL-L<=0, TYPE<=3) [RHS<=0]` | #10110 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10182 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #9698, #9713 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9875 `MATERIAL <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=0]` | #9703, #9769, #9808, #9841, #9907, #9992, #9995, #9998, #10082, #10226, #10259, #10261 | condizione ridondante × 12 |
| RHS=MATERIAL, soglia 0 | #9704 `MATERIAL <- (ERECTED<=12, LENGTH<=120, LOCATION<=2, TYPE<=5) [RHS<=0]` | #9705, #9724, #9773, #9823, #9880, #9979, #10077, #10149, #10298 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #9736 `MATERIAL <- (LENGTH<=40, LOCATION<=2, SPAN<=5, TYPE<=4) [RHS<=0]` | #9719, #9781, #9835, #9859, #9943, #9971, #10040, #10108, #10169, #10213, #10270 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10113 `MATERIAL <- (ERECTED<=2, LANES<=1.2, LENGTH<=80) [RHS<=0]` | #9725, #9744, #9756, #9757, #9764, #9765, #9778, #9836, #9838, #9879, #9914, #9925, #9928, #9965, #9974, #10049, #10086, #10132, #10190, #10212, #10282, #10283, #10290 | condizione ridondante × 23 |
| RHS=MATERIAL, soglia 0 | #10198 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #9728, #10055, #10057, #10145, #10246 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #9729 `MATERIAL <- (CLEAR-G<=12, LENGTH<=30, LOCATION<=3, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #9784 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9732 `MATERIAL <- (ID<=1, LENGTH<=120, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=0]` | #9831, #9862, #9961, #10124, #10159 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9753 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #9829, #10009, #10224 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #9754 `MATERIAL <- (CLEAR-G<=12, LENGTH<=30, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #9846, #10186 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9770 `MATERIAL <- (ERECTED<=6, LANES<=0.9, LENGTH<=120, REL-L<=12) [RHS<=0]` | #9812, #9851, #10024, #10038, #10240, #10301 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9774 `MATERIAL <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=20, REL-L<=12, SPAN<=5) [RHS<=0]` | #9825 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10203 `MATERIAL <- (ERECTED<=3, LENGTH<=110, REL-L<=0) [RHS<=0]` | #9775, #9814, #9888, #9902, #10015, #10140, #10297 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #10248 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=7, REL-L<=0, SPAN<=5) [RHS<=0]` | #9820 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9870 `MATERIAL <- (ERECTED<=2, LENGTH<=80, LOCATION<=10) [RHS<=0]` | #9821, #9822, #10000, #10078, #10209, #10264 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #9834 `MATERIAL <- (CLEAR-G<=12, ERECTED<=4, LENGTH<=110, PURPOSE<=6) [RHS<=0]` | #9908, #9990, #10075, #10241, #10272 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9901 `MATERIAL <- (CLEAR-G<=12, ERECTED<=2, LANES<=1.2, LENGTH<=120) [RHS<=0]` | #9856, #10023, #10144 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9869 `MATERIAL <- (ERECTED<=1, LENGTH<=110, LOCATION<=12) [RHS<=0]` | #10112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9873 `MATERIAL <- (ERECTED<=12, LOCATION<=1, PURPOSE<=6, TYPE<=7) [RHS<=0]` | #10249 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10106 `MATERIAL <- (LANES<=0.9, LENGTH<=20, LOCATION<=12, SPAN<=5, TYPE<=7) [RHS<=0]` | #9900, #10187 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9955 `MATERIAL <- (ERECTED<=6, LENGTH<=0, TYPE<=7) [RHS<=0]` | #9957, #10204 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9960 `MATERIAL <- (ERECTED<=5, LENGTH<=30, TYPE<=5) [RHS<=0]` | #9966, #9975, #10042, #10070, #10074, #10197, #10210, #10265 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 0 | #9991 `MATERIAL <- (ERECTED<=11, LENGTH<=20, LOCATION<=12, PURPOSE<=7) [RHS<=0]` | #9962, #9989, #10031, #10033, #10104, #10142, #10208, #10225, #10234, #10251, #10279 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #9988 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #10073, #10206, #10217, #10307 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #10039 `MATERIAL <- (ERECTED<=12, LANES<=0.9, LENGTH<=20, TYPE<=7) [RHS<=0]` | #10141, #10231, #10271 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #10043 `MATERIAL <- (ERECTED<=12, LANES<=1.2, LENGTH<=120, TYPE<=3) [RHS<=0]` | #10167, #10200, #10211 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #10284 `MATERIAL <- (LENGTH<=120, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #10047, #10062, #10065, #10253, #10254, #10255, #10269 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #10125 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #10050, #10285 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10056 `MATERIAL <- (LENGTH<=20, LOCATION<=2, PURPOSE<=6, SPAN<=5, T-OR-D<=12, TYPE<=7) [RHS<=0]` | #10058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10059 `MATERIAL <- (LANES<=1.2, LENGTH<=120, LOCATION<=11, PURPOSE<=6, REL-L<=12, TYPE<=4) [RHS<=0]` | #10060, #10278 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #10068 `MATERIAL <- (LENGTH<=70, PURPOSE<=6, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=0]` | #10069, #10193, #10194, #10308, #10309 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 0 | #10076 `MATERIAL <- (ERECTED<=12, LENGTH<=110, LOCATION<=12, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #10131, #10252 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10079 `MATERIAL <- (ERECTED<=12, LENGTH<=120, LOCATION<=7, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #10088 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10087 `MATERIAL <- (CLEAR-G<=12, LENGTH<=80, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=0]` | #10133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10126 `MATERIAL <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, TYPE<=5) [RHS<=0]` | #10276 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10130 `MATERIAL <- (LANES<=1.2, LENGTH<=120, REL-L<=0, RIVER<=11, TYPE<=5) [RHS<=0]` | #10191, #10215 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10196 `MATERIAL <- (LENGTH<=120, LOCATION<=2, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #10311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10223 `MATERIAL <- (ERECTED<=6, LENGTH<=120, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=0]` | #10300 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10346 `SPAN <- (ERECTED<=3, LOCATION<=2, REL-L<=0, TYPE<=4) [RHS<=6]` | #10314, #10328, #10347, #10369, #10376, #10378, #10393, #10413, #10416, #10417, #10439, #10440, #10446, #10461, #10462, #10475, #10476, #10479, #10506 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10339 `SPAN <- (LENGTH<=120, LOCATION<=3, REL-L<=0) [RHS<=6]` | #10315, #10318, #10338 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=SPAN, soglia 6 | #10316 `SPAN <- (CLEAR-G<=12, LANES<=0.9, LOCATION<=0, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #10329, #10386, #10487 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10317 `SPAN <- (ID<=1, LANES<=1.2, LOCATION<=3, MATERIAL<=2, PURPOSE<=6, REL-L<=12, RIVER<=11) [RHS<=6]` | #10421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10340 `SPAN <- (LENGTH<=40, LOCATION<=12, REL-L<=0) [RHS<=6]` | #10319 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10345 `SPAN <- (ERECTED<=1, LOCATION<=4, REL-L<=0, TYPE<=4) [RHS<=6]` | #10320, #10321, #10322, #10331, #10370, #10398, #10400, #10423, #10432, #10433, #10434, #10435, #10436, #10454, #10465, #10466, #10477 | condizione ridondante × 17 |
| RHS=SPAN, soglia 6 | #10517 `SPAN <- (LENGTH<=40, LOCATION<=12, PURPOSE<=6) [RHS<=6]` | #10330, #10375 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10367 `SPAN <- (ERECTED<=1, LOCATION<=5, PURPOSE<=3, REL-L<=0, RIVER<=12) [RHS<=6]` | #10332, #10361, #10377, #10382, #10383, #10392, #10415, #10418, #10438, #10463, #10474, #10483 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=SPAN, soglia 6 | #10403 `SPAN <- (ERECTED<=1, LANES<=1.2, LOCATION<=4, T-OR-D<=12) [RHS<=6]` | #10333, #10395, #10396, #10397, #10404, #10470, #10471, #10473, #10485, #10501, #10503 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #10334 `SPAN <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #10353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10358 `SPAN <- (ERECTED<=3, ID<=1, LANES<=1.2, PURPOSE<=6, REL-L<=1, RIVER<=11) [RHS<=6]` | #10335, #10359, #10457 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10337 `SPAN <- (ERECTED<=12, LENGTH<=80, RIVER<=12) [RHS<=6]` | #10356 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10365 `SPAN <- (ERECTED<=0, RIVER<=11) [RHS<=6]` | #10341, #10443, #10448, #10458 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10342 `SPAN <- (ERECTED<=1, LANES<=1.2, LOCATION<=5, PURPOSE<=6, T-OR-D<=12) [RHS<=6]` | #10343, #10351, #10352, #10371, #10401, #10406, #10409, #10420, #10460, #10480, #10490, #10491, #10492, #10493 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 7 |
| RHS=SPAN, soglia 6 | #10350 `SPAN <- (ERECTED<=4, LANES<=1.2, LOCATION<=7, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=6]` | #10407, #10408 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #10354 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=11) [RHS<=6]` | #10520 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10368 `SPAN <- (ERECTED<=3, LOCATION<=7, PURPOSE<=3, REL-L<=0, RIVER<=11) [RHS<=6]` | #10360 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10363 `SPAN <- (ID<=1, LANES<=1.2, LOCATION<=3, MATERIAL<=4, PURPOSE<=6, RIVER<=11, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #10450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10451 `SPAN <- (LANES<=0.9, LOCATION<=0, MATERIAL<=2, T-OR-D<=12) [RHS<=6]` | #10366 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10526 `SPAN <- (ERECTED<=4, LANES<=1.2, LOCATION<=3, REL-L<=12, TYPE<=5) [RHS<=6]` | #10372, #10384, #10419, #10494, #10495 | condizione ridondante × 5 |
| RHS=SPAN, soglia 6 | #10518 `SPAN <- (LENGTH<=120, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #10374, #10411 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10379 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #10456 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10380 `SPAN <- (CLEAR-G<=12, LOCATION<=0, PURPOSE<=7, T-OR-D<=12, TYPE<=4) [RHS<=6]` | #10426 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10381 `SPAN <- (CLEAR-G<=12, LOCATION<=0, PURPOSE<=5, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #10425 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10414 `SPAN <- (ERECTED<=6, ID<=1, LOCATION<=3, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=6]` | #10389, #10399, #10447 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10390 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=12) [RHS<=6]` | #10504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10422 `SPAN <- (ID<=1, LANES<=1.2, LOCATION<=3, PURPOSE<=6, REL-L<=12, RIVER<=11, TYPE<=4) [RHS<=6]` | #10452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10442 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=6]` | #10424, #10486, #10521 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #10502 `SPAN <- (ERECTED<=4, LANES<=1.2, LOCATION<=3, REL-L<=1) [RHS<=6]` | #10469, #10472, #10484, #10509 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #10481 `SPAN <- (LENGTH<=120, LOCATION<=2, RIVER<=12) [RHS<=6]` | #10512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10489 `SPAN <- (LANES<=0.9, LOCATION<=0, MATERIAL<=4, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #10505 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #10536 `SPAN <- (ERECTED<=12, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=12) [RHS<=0]` | #10639, #10768 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #10603 `SPAN <- (ERECTED<=0, ID<=1, LANES<=1.2, LOCATION<=8) [RHS<=0]` | #10539, #10544, #10550, #10555, #10571, #10577, #10590, #10595, #10641, #10655, #10666, #10703, #10714, #10729, #10731, #10769, #10771, #10799, #10803, #10838, #10845, #10911, #10936 | condizione ridondante × 23 |
| RHS=SPAN, soglia 0 | #10880 `SPAN <- (ERECTED<=0, LOCATION<=3, TYPE<=4) [RHS<=0]` | #10540, #10541, #10545, #10552, #10560, #10572, #10578, #10588, #10594, #10596, #10611, #10640, #10646, #10667, #10680, #10702, #10704, #10713, #10726, #10730, #10750, #10756, #10757, #10770, #10772, #10773, #10789, #10800, #10804, #10829, #10831, #10836, #10840, #10841, #10846, #10847, #10857, #10867, #10873, #10878, #10903, #10912, #10916, #10937, #10940 | condizione ridondante × 45 |
| RHS=SPAN, soglia 0 | #10736 `SPAN <- (ERECTED<=0, LANES<=0.9, LOCATION<=2) [RHS<=0]` | #10546, #10547, #10570, #10606, #10643, #10697, #10749, #10758, #10783, #10871, #10879, #10924, #10926 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10585 `SPAN <- (CLEAR-G<=12, ID<=1, LENGTH<=120, LOCATION<=1, PURPOSE<=7) [RHS<=0]` | #10548, #10586, #10587, #10677, #10686, #10791, #10835, #10889, #10890, #10922 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 3 |
| RHS=SPAN, soglia 0 | #10549 `SPAN <- (ID<=1, LANES<=1.2, LOCATION<=1, PURPOSE<=6, REL-L<=12, TYPE<=6) [RHS<=0]` | #10822, #10843 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #10665 `SPAN <- (ID<=1, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #10564, #10696, #10782, #10866, #10883, #10918 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #10568 `SPAN <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=0]` | #10589, #10602, #10685, #10855, #10872 | condizione ridondante × 5 |
| RHS=SPAN, soglia 0 | #10575 `SPAN <- (ERECTED<=12, LENGTH<=0, PURPOSE<=7, RIVER<=11) [RHS<=0]` | #10780 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10760 `SPAN <- (CLEAR-G<=12, ID<=1, LENGTH<=0, LOCATION<=12) [RHS<=0]` | #10584, #10751, #10887, #10893 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #10725 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=0, TYPE<=7) [RHS<=0]` | #10601, #10683 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #10933 `SPAN <- (ID<=1, LOCATION<=0, PURPOSE<=7, TYPE<=4) [RHS<=0]` | #10630, #10684, #10934, #10935 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #10851 `SPAN <- (ERECTED<=1, LANES<=1.2, LENGTH<=120) [RHS<=0]` | #10637, #10734, #10739, #10815, #10816, #10825, #10826, #10834, #10852, #10876, #10907 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10735 `SPAN <- (CLEAR-G<=12, ERECTED<=0, LANES<=1.2, LOCATION<=7, TYPE<=4) [RHS<=0]` | #10642, #10656, #10673, #10690, #10744, #10796, #10798, #10801, #10802, #10824, #10830, #10885, #10904, #10905, #10939 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10898 `SPAN <- (ERECTED<=0, LOCATION<=1) [RHS<=0]` | #10650, #10712, #10797, #10856, #10886 | condizione ridondante × 5 |
| RHS=SPAN, soglia 0 | #10663 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=4) [RHS<=0]` | #10657, #10672, #10701, #10805, #10819, #10839, #10842, #10901, #10902, #10938, #10944 | condizione ridondante × 11 |
| RHS=SPAN, soglia 0 | #10700 `SPAN <- (ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=2, PURPOSE<=6, T-OR-D<=12) [RHS<=0]` | #10848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10763 `SPAN <- (ERECTED<=12, LENGTH<=0, TYPE<=5) [RHS<=0]` | #10817, #10853, #10854, #10908 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #10946 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #11137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11139 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #10948 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10950 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10951 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #10981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10955 `REL-L <- (ID<=1, LENGTH<=70, RIVER<=11, SPAN<=5) [RHS<=2]` | #11239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10957 `REL-L <- (ID<=1, LENGTH<=30, RIVER<=11) [RHS<=2]` | #11002, #11069, #11232 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10958 `REL-L <- (LENGTH<=0, LOCATION<=12, TYPE<=7) [RHS<=2]` | #11070 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10959 `REL-L <- (LENGTH<=30, LOCATION<=12, TYPE<=5) [RHS<=2]` | #11071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10960 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #11016, #11241 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #10962 `REL-L <- (LANES<=1.2, LENGTH<=40, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #11030, #11159 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #10965 `REL-L <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=4) [RHS<=2]` | #10963, #11143, #11226 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #10966 `REL-L <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=70, RIVER<=11) [RHS<=2]` | #11077, #11110, #11163 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #10967 `REL-L <- (ERECTED<=7, LENGTH<=70, RIVER<=11) [RHS<=2]` | #11088, #11091 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #10968 `REL-L <- (ERECTED<=12, LENGTH<=0, RIVER<=11) [RHS<=2]` | #11067, #11089, #11123, #11212, #11238 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #10969 `REL-L <- (ERECTED<=5, LENGTH<=120, RIVER<=11) [RHS<=2]` | #11083, #11090 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10970 `REL-L <- (ID<=2, LENGTH<=40, RIVER<=11, SPAN<=5, TYPE<=7) [RHS<=2]` | #10972, #11169 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #10976 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #10973, #10998, #11044 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #10975 `REL-L <- (LENGTH<=120, MATERIAL<=4, PURPOSE<=6, TYPE<=4) [RHS<=2]` | #11035 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11058 `REL-L <- (LENGTH<=110, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #10977 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11170 `REL-L <- (LENGTH<=10, MATERIAL<=4, RIVER<=11) [RHS<=2]` | #10978, #11153 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #10980 `REL-L <- (ERECTED<=12, LENGTH<=70, PURPOSE<=7, RIVER<=11) [RHS<=2]` | #11144, #11145 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #10983 `REL-L <- (CLEAR-G<=12, ID<=2, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #11117 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10985 `REL-L <- (LENGTH<=10, MATERIAL<=4, SPAN<=5, TYPE<=7) [RHS<=2]` | #11028 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11214 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=12, SPAN<=12) [RHS<=2]` | #10988, #11203 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #10989 `REL-L <- (LANES<=1.2, LENGTH<=70, MATERIAL<=4, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #11101 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10992 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=12, MATERIAL<=2, SPAN<=12) [RHS<=2]` | #11116 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10995 `REL-L <- (LENGTH<=20, PURPOSE<=7, RIVER<=11, T-OR-D<=12, TYPE<=7) [RHS<=2]` | #11051 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10996 `REL-L <- (LENGTH<=30, PURPOSE<=7, RIVER<=11, T-OR-D<=12, TYPE<=6) [RHS<=2]` | #11052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11000 `REL-L <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #11102 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11001 `REL-L <- (ERECTED<=12, LANES<=1.2, LENGTH<=70, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #11004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11018 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=11, SPAN<=12) [RHS<=2]` | #11003, #11023, #11074 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11108 `REL-L <- (ID<=1, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #11005, #11017, #11124 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11006 `REL-L <- (ERECTED<=4, LENGTH<=120, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #11021, #11026, #11161 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11007 `REL-L <- (LENGTH<=10, MATERIAL<=2, SPAN<=5) [RHS<=2]` | #11033, #11045 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11156 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #11008 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11009 `REL-L <- (ERECTED<=2, LOCATION<=12, PURPOSE<=6, SPAN<=12) [RHS<=2]` | #11231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11010 `REL-L <- (ID<=1, LANES<=1.2, LOCATION<=10, SPAN<=12, TYPE<=4) [RHS<=2]` | #11039 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11012 `REL-L <- (LENGTH<=70, MATERIAL<=4, RIVER<=11, TYPE<=5) [RHS<=2]` | #11013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11014 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #11097 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11237 `REL-L <- (LENGTH<=30, LOCATION<=12, PURPOSE<=6) [RHS<=2]` | #11015, #11066, #11186 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11019 `REL-L <- (CLEAR-G<=12, ERECTED<=6, ID<=1, LOCATION<=12, T-OR-D<=12) [RHS<=2]` | #11182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11205 `REL-L <- (ERECTED<=0, LOCATION<=4) [RHS<=2]` | #11022 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11183 `REL-L <- (ERECTED<=12, LENGTH<=70, RIVER<=11, TYPE<=5) [RHS<=2]` | #11025, #11162 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11029 `REL-L <- (LENGTH<=30, LOCATION<=12, SPAN<=5, TYPE<=7) [RHS<=2]` | #11112 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11191 `REL-L <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #11032, #11098, #11187 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11201 `REL-L <- (CLEAR-G<=12, ID<=2, LENGTH<=70, RIVER<=11) [RHS<=2]` | #11038, #11113 | sbilanciata × 2 |
| RHS=REL-L, soglia 2 | #11133 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #11040, #11042 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11043 `REL-L <- (LANES<=1.2, LENGTH<=70, LOCATION<=12, MATERIAL<=4) [RHS<=2]` | #11185, #11194 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #11050 `REL-L <- (ERECTED<=12, LENGTH<=70, RIVER<=11, SPAN<=5) [RHS<=2]` | #11219, #11220 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11054 `REL-L <- (ERECTED<=5, LENGTH<=120, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #11135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11134 `REL-L <- (LANES<=1.2, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #11055 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11056 `REL-L <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, T-OR-D<=12) [RHS<=2]` | #11207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11057 `REL-L <- (LENGTH<=20, MATERIAL<=2, PURPOSE<=7, T-OR-D<=12) [RHS<=2]` | #11208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11151 `REL-L <- (ID<=1, LANES<=1.2, MATERIAL<=4, RIVER<=11, SPAN<=12, TYPE<=4) [RHS<=2]` | #11059, #11176 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11065 `REL-L <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=120, LOCATION<=12) [RHS<=2]` | #11230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11068 `REL-L <- (ID<=1, LENGTH<=120, TYPE<=4) [RHS<=2]` | #11158 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11138 `REL-L <- (ERECTED<=12, RIVER<=11, SPAN<=12, TYPE<=4) [RHS<=2]` | #11079 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11080 `REL-L <- (ERECTED<=12, ID<=1, LENGTH<=110, RIVER<=11) [RHS<=2]` | #11198 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11081 `REL-L <- (ERECTED<=7, ID<=1, LENGTH<=120, RIVER<=11) [RHS<=2]` | #11209 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11082 `REL-L <- (ERECTED<=12, LENGTH<=70, LOCATION<=12, MATERIAL<=4) [RHS<=2]` | #11103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11084 `REL-L <- (LANES<=1.2, LOCATION<=11, MATERIAL<=4, PURPOSE<=6, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11099 `REL-L <- (LANES<=1.2, LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #11085, #11168 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11092 `REL-L <- (ERECTED<=4, LENGTH<=120, LOCATION<=12) [RHS<=2]` | #11111, #11167 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11094 `REL-L <- (ERECTED<=12, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #11132, #11213, #11218 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11095 `REL-L <- (ERECTED<=4, LENGTH<=70, PURPOSE<=6) [RHS<=2]` | #11125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11105 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=11, SPAN<=12) [RHS<=2]` | #11227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11106 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=12, PURPOSE<=6, SPAN<=12) [RHS<=2]` | #11189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11107 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6) [RHS<=2]` | #11129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11109 `REL-L <- (CLEAR-G<=12, LANES<=1.2, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11115 `REL-L <- (LANES<=0.9, LENGTH<=30, RIVER<=11, TYPE<=7) [RHS<=2]` | #11240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11122 `REL-L <- (ERECTED<=7, LENGTH<=20, TYPE<=7) [RHS<=2]` | #11152 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11127 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=110, LOCATION<=12) [RHS<=2]` | #11202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11130 `REL-L <- (CLEAR-G<=12, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #11200 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11154 `REL-L <- (ERECTED<=12, ID<=1, LENGTH<=110, LOCATION<=12) [RHS<=2]` | #11155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11160 `REL-L <- (ERECTED<=5, LOCATION<=4, MATERIAL<=4, T-OR-D<=12) [RHS<=2]` | #11164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11210 `REL-L <- (ERECTED<=8, PURPOSE<=6, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11171 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11172 `REL-L <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=20, TYPE<=7) [RHS<=2]` | #11236 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11177 `REL-L <- (LENGTH<=70, LOCATION<=12, MATERIAL<=4, RIVER<=11) [RHS<=2]` | #11195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11188 `REL-L <- (ERECTED<=12, LOCATION<=12, SPAN<=12, TYPE<=4) [RHS<=2]` | #11180 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11192 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=12) [RHS<=2]` | #11228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11193 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=12) [RHS<=2]` | #11229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11235 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #11197 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11242 `REL-L <- (ERECTED<=0, LENGTH<=70) [RHS<=2]` | #11243 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11255 `REL-L <- (LENGTH<=10, LOCATION<=7, TYPE<=4) [RHS<=1]` | #11245, #11246, #11258, #11273, #11281, #11284, #11292, #11296, #11308, #11328, #11337, #11340, #11342, #11364, #11365, #11402, #11418, #11430, #11431, #11432, #11433, #11481, #11533, #11549, #11564, #11565, #11605, #11679, #11681, #11688, #11690, #11698 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11256 `REL-L <- (LENGTH<=0, LOCATION<=12, TYPE<=4) [RHS<=1]` | #11247, #11261, #11282, #11338, #11341, #11367, #11419, #11525, #11550, #11692 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11329 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #11248, #11283, #11321, #11322, #11582, #11646 | condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #11354 `REL-L <- (ERECTED<=9, LENGTH<=120, LOCATION<=11, TYPE<=4) [RHS<=1]` | #11249, #11250, #11297, #11299, #11301, #11368, #11409, #11421, #11507, #11509, #11563, #11571, #11576, #11622, #11670, #11708 | condizione ridondante × 16 |
| RHS=REL-L, soglia 1 | #11345 `REL-L <- (ERECTED<=12, ID<=1, LENGTH<=20, TYPE<=5) [RHS<=1]` | #11251, #11252, #11266, #11267, #11268, #11271, #11274, #11298, #11300, #11302, #11303, #11304, #11315, #11348, #11352, #11353, #11355, #11356, #11357, #11358, #11359, #11361, #11386, #11403, #11416, #11422, #11463, #11510, #11528, #11532, #11537, #11551, #11558, #11572, #11573, #11577, #11613, #11623, #11627 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=REL-L, soglia 1 | #11434 `REL-L <- (CLEAR-G<=12, ERECTED<=12, ID<=1, LOCATION<=4, SPAN<=12, TYPE<=4) [RHS<=1]` | #11253, #11695 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11705 `REL-L <- (ID<=1, LENGTH<=20, LOCATION<=2) [RHS<=1]` | #11254, #11665 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11257 `REL-L <- (LENGTH<=0, LOCATION<=10, TYPE<=5) [RHS<=1]` | #11689, #11694, #11710, #11712 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #11259 `REL-L <- (LENGTH<=120, LOCATION<=0, TYPE<=4) [RHS<=1]` | #11339, #11693 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11260 `REL-L <- (LENGTH<=10, LOCATION<=5, TYPE<=5) [RHS<=1]` | #11293, #11363, #11482, #11691, #11699, #11711, #11713 | condizione ridondante × 7 |
| RHS=REL-L, soglia 1 | #11346 `REL-L <- (ERECTED<=12, ID<=1, LENGTH<=120, TYPE<=4) [RHS<=1]` | #11263, #11269, #11408, #11538, #11562, #11617 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11561 `REL-L <- (ERECTED<=3, LANES<=1.2, LENGTH<=90, TYPE<=4) [RHS<=1]` | #11265, #11270, #11390, #11441, #11616, #11686 | condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #11600 `REL-L <- (ERECTED<=12, LENGTH<=120, LOCATION<=10, SPAN<=5, TYPE<=4) [RHS<=1]` | #11275, #11276, #11412, #11452, #11485, #11488, #11654, #11657 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11655 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=7, SPAN<=5, TYPE<=5) [RHS<=1]` | #11277 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11278 `REL-L <- (ERECTED<=12, LOCATION<=1, MATERIAL<=4, TYPE<=4) [RHS<=1]` | #11306, #11570, #11596, #11631 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11650 `REL-L <- (ERECTED<=12, ID<=1, LOCATION<=3, SPAN<=12, TYPE<=4) [RHS<=1]` | #11287, #11288, #11289, #11316, #11392, #11395, #11410, #11414, #11427, #11436, #11437, #11438, #11444, #11484, #11496, #11513, #11514, #11519, #11606, #11651, #11658, #11660 | condizione ridondante × 14; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #11290 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=2, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11379, #11610, #11659 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11294 `REL-L <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=6, TYPE<=5) [RHS<=1]` | #11700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11318 `REL-L <- (CLEAR-G<=12, ERECTED<=12, ID<=1, PURPOSE<=5, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=1]` | #11310, #11311, #11319, #11407, #11579 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11312 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #11330, #11439, #11542 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #11313 `REL-L <- (CLEAR-G<=12, LENGTH<=100, LOCATION<=3, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #11424, #11440, #11678 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #11314 `REL-L <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=2, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #11669 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11442 `REL-L <- (ERECTED<=0, LENGTH<=120, RIVER<=11, T-OR-D<=12) [RHS<=1]` | #11320, #11458, #11469, #11523, #11594, #11648, #11649 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11464 `REL-L <- (ERECTED<=3, LANES<=1.2, LOCATION<=1) [RHS<=1]` | #11324, #11325, #11530, #11641, #11642 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11331 `REL-L <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=100, LOCATION<=3, RIVER<=1, TYPE<=4) [RHS<=1]` | #11453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11552 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=1]` | #11333, #11334, #11490, #11555, #11663 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #11335 `REL-L <- (ERECTED<=0, LANES<=1.2, PURPOSE<=6, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11584 `REL-L <- (ERECTED<=6, ID<=1, LANES<=1.2, LOCATION<=2, SPAN<=5) [RHS<=1]` | #11349, #11350, #11466, #11704 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #11574 `REL-L <- (ERECTED<=12, LENGTH<=120, LOCATION<=5, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #11360, #11362, #11389, #11399, #11420, #11456, #11566, #11591, #11621, #11624, #11707, #11709 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11370 `REL-L <- (LENGTH<=0, LOCATION<=2, SPAN<=5, TYPE<=7) [RHS<=1]` | #11372, #11520 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11611 `REL-L <- (ERECTED<=7, ID<=1, LANES<=1.2, LOCATION<=1, T-OR-D<=12) [RHS<=1]` | #11378, #11639 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11652 `REL-L <- (ERECTED<=12, ID<=1, LOCATION<=4, SPAN<=5, TYPE<=4) [RHS<=1]` | #11393, #11411, #11415, #11487, #11516, #11661 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11394 `REL-L <- (ERECTED<=7, ID<=1, LANES<=1.2, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=1]` | #11497, #11696 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11401 `REL-L <- (ID<=1, LENGTH<=120, PURPOSE<=6, RIVER<=12, TYPE<=4) [RHS<=1]` | #11489 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11405 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #11426 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11413 `REL-L <- (ERECTED<=1, ID<=1, LOCATION<=12, RIVER<=12, SPAN<=5, TYPE<=5) [RHS<=1]` | #11502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11543 `REL-L <- (ERECTED<=12, ID<=1, PURPOSE<=6, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=1]` | #11425, #11545 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11491 `REL-L <- (ERECTED<=0, ID<=1, RIVER<=11, T-OR-D<=12) [RHS<=1]` | #11443, #11556, #11568 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11455 `REL-L <- (ERECTED<=12, LANES<=1.2, LENGTH<=90, PURPOSE<=6, T-OR-D<=12, TYPE<=4) [RHS<=1]` | #11671 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11531 `REL-L <- (LENGTH<=0, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=1]` | #11459 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11467 `REL-L <- (ERECTED<=2, LENGTH<=90, LOCATION<=12, T-OR-D<=12) [RHS<=1]` | #11492, #11589, #11628 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11468 `REL-L <- (ERECTED<=2, LENGTH<=120, LOCATION<=11, T-OR-D<=12) [RHS<=1]` | #11586 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11470 `REL-L <- (ERECTED<=5, ID<=1, LANES<=1.2, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=1]` | #11472 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11471 `REL-L <- (ERECTED<=7, ID<=1, LANES<=1.2, LOCATION<=2, T-OR-D<=12, TYPE<=7) [RHS<=1]` | #11518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11476 `REL-L <- (LANES<=1.2, LENGTH<=10, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=1]` | #11477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11483 `REL-L <- (ERECTED<=0, ID<=1, RIVER<=12, TYPE<=5) [RHS<=1]` | #11597 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11656 `REL-L <- (ERECTED<=1, ID<=1, LOCATION<=12, SPAN<=5, TYPE<=5) [RHS<=1]` | #11486, #11546 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11499 `REL-L <- (ERECTED<=3, LENGTH<=30, TYPE<=5) [RHS<=1]` | #11567, #11575, #11614, #11647 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #11625 `REL-L <- (ERECTED<=10, LENGTH<=90, LOCATION<=12, RIVER<=1, TYPE<=4) [RHS<=1]` | #11506, #11508, #11598, #11599, #11626 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11515 `REL-L <- (ERECTED<=12, ID<=1, LANES<=1.2, LOCATION<=12, SPAN<=5, TYPE<=4) [RHS<=1]` | #11517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11553 `REL-L <- (ID<=1, LENGTH<=120, LOCATION<=6, TYPE<=4) [RHS<=1]` | #11664 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11602 `REL-L <- (ERECTED<=10, LENGTH<=70, LOCATION<=12, SPAN<=12, TYPE<=4) [RHS<=1]` | #11559, #11644, #11680 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11706 `REL-L <- (LANES<=0.9, LENGTH<=100, LOCATION<=3, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=1]` | #11578 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11588 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=1, TYPE<=5) [RHS<=1]` | #11590, #11677 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11618 `REL-L <- (ERECTED<=5, ID<=1, PURPOSE<=5, RIVER<=11, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11620 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #11973 `REL-L <- (ID<=1, LENGTH<=120, PURPOSE<=6, RIVER<=12, TYPE<=3) [RHS<=0]` | #11717, #11875, #12016, #12026, #12488 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #11733 `REL-L <- (LENGTH<=120, LOCATION<=0, TYPE<=3) [RHS<=0]` | #11718, #11719, #11863, #12010, #12028, #12188, #12206, #12384 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #11825 `REL-L <- (ERECTED<=12, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #11720, #11721, #11723, #11726, #11727, #11728, #11744, #11746, #11747, #11752, #11754, #11755, #11756, #11758, #11763, #11774, #11788, #11792, #11794, #11795, #11796, #11797, #11798, #11799, #11802, #11803, #11811, #11824, #11827, #11828, #11829, #11843, #11850, #11851, #11852, #11855, #11856, #11859, #11878, #11879, #11880, #11883, #11884, #11885, #11891, #11892, #11893, #11895, #11905, #11907, #11947, #11987, #11991, #11992, #11993, #11994, #11995, #11996, #12006, #12007, #12008, #12009, #12018, #12036, #12062, #12099, #12167, #12231, #12250, #12256, #12294, #12296, #12298, #12301, #12337, #12368, #12371, #12373, #12393, #12396, #12399, #12401, #12404, #12439, #12441, #12443, #12489, #12494, #12514, #12544 | condizione ridondante × 76; a parità di distanza, si tiene la prima nell'ordine del file × 14 |
| RHS=REL-L, soglia 0 | #11725 `REL-L <- (ID<=2, LANES<=1.2, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #11808, #11968, #12178, #12275, #12516 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #11735 `REL-L <- (LENGTH<=100, LOCATION<=0, TYPE<=4) [RHS<=0]` | #11730, #11864, #11929, #12126, #12281, #12283, #12537 | condizione ridondante × 7 |
| RHS=REL-L, soglia 0 | #11734 `REL-L <- (LENGTH<=20, LOCATION<=1, TYPE<=4) [RHS<=0]` | #11736, #11861, #11862, #11959, #12027, #12075, #12189, #12361, #12433, #12435, #12482, #12549, #12553 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #12050 `REL-L <- (ERECTED<=12, LENGTH<=0, LOCATION<=2) [RHS<=0]` | #11737, #11923, #11924, #11925, #11930, #11931, #12013, #12032, #12046, #12051, #12080, #12117, #12202, #12272, #12306, #12332, #12334, #12503, #12529, #12538, #12542, #12543 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #11738 `REL-L <- (ERECTED<=7, ID<=1, LANES<=1.2, LOCATION<=2, MATERIAL<=2, T-OR-D<=12) [RHS<=0]` | #11742, #11776, #11777, #11806, #11807, #12044, #12116, #12150, #12151, #12212, #12213, #12307, #12484 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #11868 `REL-L <- (ERECTED<=2, LENGTH<=120, LOCATION<=9, SPAN<=5, T-OR-D<=12) [RHS<=0]` | #11740, #11773, #12020, #12146, #12311, #12451, #12454 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #11741 `REL-L <- (ERECTED<=7, ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=4, T-OR-D<=12) [RHS<=0]` | #11783, #12197, #12438 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #11881 `REL-L <- (ERECTED<=3, LENGTH<=120, LOCATION<=9, TYPE<=5) [RHS<=0]` | #11743, #11753, #11793, #11849, #11910, #11963, #12035, #12039, #12105, #12182, #12255, #12291, #12382, #12462, #12490, #12495, #12539 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #11748 `REL-L <- (ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #12276, #12486 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #11764 `REL-L <- (ERECTED<=12, ID<=1, LOCATION<=2, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #11765, #12163 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #11904 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=120, LOCATION<=6, TYPE<=4) [RHS<=0]` | #11775, #11789, #11831, #12142, #12284, #12448 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #11778 `REL-L <- (ERECTED<=3, ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=4) [RHS<=0]` | #12198, #12339, #12525, #12530 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #12353 `REL-L <- (ERECTED<=12, LENGTH<=120, LOCATION<=3, SPAN<=12, TYPE<=4) [RHS<=0]` | #11790, #11838, #11839, #11854, #11981, #11984, #12377, #12479 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #11913 `REL-L <- (ERECTED<=5, LANES<=1.2, LENGTH<=90, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #11809, #11810, #11870, #11896, #11955, #11956, #11990, #12019, #12037, #12073, #12180, #12253, #12289, #12380, #12460, #12491, #12510, #12540 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #11909 `REL-L <- (ERECTED<=11, LANES<=1.2, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #11812, #11858, #11860, #11960, #12034, #12038, #12097, #12181, #12254, #12290, #12381, #12461, #12478, #12493, #12512 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #12052 `REL-L <- (ERECTED<=7, LENGTH<=10, LOCATION<=2) [RHS<=0]` | #11816, #11818, #11819, #11820, #11821, #11977, #12012, #12031, #12230, #12245, #12247, #12248, #12303 | condizione ridondante × 13 |
| RHS=REL-L, soglia 0 | #12021 `REL-L <- (ERECTED<=1, ID<=1, LENGTH<=120, RIVER<=11) [RHS<=0]` | #11817, #11908, #12271, #12455 | condizione ridondante × 4 |
| RHS=REL-L, soglia 0 | #11958 `REL-L <- (LANES<=1.2, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #11822, #11830, #11946, #11982, #11985, #11999, #12000, #12065, #12164, #12183, #12267, #12268, #12310, #12328, #12329, #12330, #12357, #12385, #12386, #12387, #12388, #12412, #12432, #12434, #12436, #12437, #12534, #12535, #12536, #12548, #12550, #12551, #12552 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #12140 `REL-L <- (ERECTED<=0, ID<=1, PURPOSE<=6, SPAN<=12, TYPE<=4) [RHS<=0]` | #11832, #12200 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #12376 `REL-L <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=60, LOCATION<=3, TYPE<=5) [RHS<=0]` | #11853, #11983, #12064 | condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #12229 `REL-L <- (ID<=1, LENGTH<=40, LOCATION<=4, TYPE<=5) [RHS<=0]` | #11857, #11876, #11906, #11975, #11976, #12017, #12143, #12144, #12165, #12360, #12379, #12449, #12459 | condizione ridondante × 13 |
| RHS=REL-L, soglia 0 | #11865 `REL-L <- (ERECTED<=1, ID<=1, LENGTH<=120, TYPE<=4) [RHS<=0]` | #12269, #12355 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #12211 `REL-L <- (ERECTED<=0, LENGTH<=30, T-OR-D<=12) [RHS<=0]` | #11869, #11919, #12041, #12042, #12060, #12110, #12111, #12113, #12174, #12187, #12201, #12274, #12313, #12322, #12446, #12453, #12515 | condizione ridondante × 17 |
| RHS=REL-L, soglia 0 | #11912 `REL-L <- (ERECTED<=9, LANES<=1.2, LENGTH<=90, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #12072, #12463 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #12109 `REL-L <- (ERECTED<=1, LENGTH<=120, LOCATION<=9, T-OR-D<=12) [RHS<=0]` | #11914, #11915, #12270 | condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #12112 `REL-L <- (ERECTED<=1, LENGTH<=90, LOCATION<=12, T-OR-D<=12) [RHS<=0]` | #11916, #11917, #11918, #12076, #12100, #12101, #12102, #12114, #12191, #12312, #12402, #12403, #12452, #12527 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #11921 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=10, RIVER<=11, TYPE<=5) [RHS<=0]` | #12374, #12378 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #11974 `REL-L <- (ID<=1, LENGTH<=120, PURPOSE<=6, RIVER<=11, TYPE<=4) [RHS<=0]` | #12024, #12103 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #12045 `REL-L <- (ERECTED<=7, ID<=1, LANES<=1.2, LOCATION<=2, MATERIAL<=4, SPAN<=12, TYPE<=6) [RHS<=0]` | #12309 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #12057 `REL-L <- (ID<=1, LENGTH<=120, LOCATION<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #12059, #12081, #12091, #12343 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #12407 `REL-L <- (CLEAR-G<=12, LENGTH<=20, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #12082 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #12089 `REL-L <- (ID<=1, LENGTH<=120, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #12344 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #12277 `REL-L <- (ERECTED<=12, LOCATION<=1, MATERIAL<=4, SPAN<=5, TYPE<=4) [RHS<=0]` | #12119, #12323 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #12138 `REL-L <- (CLEAR-G<=12, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #12246, #12304, #12502 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #12410 `REL-L <- (ERECTED<=0, ID<=1, LOCATION<=9, PURPOSE<=6, T-OR-D<=12) [RHS<=0]` | #12152, #12349 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #12195 `REL-L <- (ERECTED<=12, LENGTH<=10, LOCATION<=2, PURPOSE<=7) [RHS<=0]` | #12177, #12184, #12185, #12208, #12218, #12219, #12228, #12249, #12251, #12257, #12295, #12297, #12300, #12302, #12338, #12369, #12372, #12392, #12395, #12397, #12400, #12405, #12440, #12442, #12477, #12492, #12511, #12541, #12545 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #12242 `REL-L <- (ERECTED<=2, ID<=1, LENGTH<=120, LOCATION<=10) [RHS<=0]` | #12243, #12326 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #12340 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=60, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #12341 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #12532 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #12342, #12533 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #12383 `REL-L <- (LANES<=1.2, LENGTH<=120, LOCATION<=2, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #12480 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #12426 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=10, LOCATION<=2, SPAN<=5) [RHS<=0]` | #12427 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #12557 `TYPE <- (ERECTED<=6, LOCATION<=12) [RHS<=8]` | #12574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #12559 `TYPE <- (T-OR-D<=12) [RHS<=8]` | #12562, #12575 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #12564 `TYPE <- (ID<=1, LOCATION<=3, REL-L<=0) [RHS<=8]` | #12572 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #12566 `TYPE <- (ERECTED<=12, ID<=2, LOCATION<=12) [RHS<=8]` | #12573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12989 `TYPE <- (LENGTH<=100, LOCATION<=12, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #12576, #12584, #12600, #12601, #12611, #12614, #12620, #12628, #12630, #12672, #12675, #12693, #12715, #12747, #12783, #12829, #12865, #12878, #12924, #12965 | condizione ridondante × 19; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #12604 `TYPE <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=100, RIVER<=11, SPAN<=5) [RHS<=7]` | #12578, #12582, #12647, #12726, #12729, #12731, #12733, #12910 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12950 `TYPE <- (LANES<=1.2, LENGTH<=70, MATERIAL<=4, RIVER<=11) [RHS<=7]` | #12580, #12855 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #12594 `TYPE <- (ERECTED<=6, LENGTH<=80, RIVER<=11) [RHS<=7]` | #12581, #12605, #12607, #12691, #12707, #12712, #12716, #12727, #12759, #12836, #12853, #12871, #12887, #12889, #12894, #12958, #12974, #12981 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #13029 `TYPE <- (ERECTED<=2, LENGTH<=80) [RHS<=7]` | #12583, #12586, #12627, #12657, #12658, #12705, #12706, #12720, #12721, #12725, #12781, #12805, #12818, #12819, #12830, #12834, #12835, #12869, #12886, #12972, #12973, #13025 | condizione ridondante × 22 |
| RHS=TYPE, soglia 7 | #12587 `TYPE <- (ERECTED<=12, LENGTH<=30, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #12624, #12659, #12850 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12593 `TYPE <- (CLEAR-G<=12, LENGTH<=30, LOCATION<=8) [RHS<=7]` | #12590, #12615, #12749, #12751, #12752, #12808, #12907, #12908, #12947, #12966, #13013 | condizione ridondante × 11 |
| RHS=TYPE, soglia 7 | #12595 `TYPE <- (ERECTED<=11, LENGTH<=70, RIVER<=11) [RHS<=7]` | #12662, #12890, #12896 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12612 `TYPE <- (CLEAR-G<=12, ID<=1, LENGTH<=40, PURPOSE<=6) [RHS<=7]` | #12596, #12708, #12970 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12597 `TYPE <- (LANES<=1.2, LENGTH<=30, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #12671, #12694, #12764 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12606 `TYPE <- (ERECTED<=12, LENGTH<=70, PURPOSE<=6, RIVER<=11) [RHS<=7]` | #12696, #12859, #12872 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12782 `TYPE <- (CLEAR-G<=12, LENGTH<=90, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=7]` | #12609, #12789, #13002, #13003 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12613 `TYPE <- (ERECTED<=7, LANES<=1.2, LENGTH<=120, MATERIAL<=4, RIVER<=11) [RHS<=7]` | #12661, #12948 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #12860 `TYPE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #12616, #12643, #12645, #12710, #12883 | condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #12617 `TYPE <- (CLEAR-G<=12, LENGTH<=40, REL-L<=0, RIVER<=11) [RHS<=7]` | #12618, #12652 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #12748 `TYPE <- (CLEAR-G<=12, ERECTED<=8, LENGTH<=120, LOCATION<=2) [RHS<=7]` | #12623, #12753, #12822, #12842, #12848, #12873, #12969, #13008, #13009 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #12635 `TYPE <- (CLEAR-G<=12, LENGTH<=90, LOCATION<=11, REL-L<=0) [RHS<=7]` | #12625, #12629, #12641, #12682, #12685, #12692, #12784, #12817, #12828, #12866, #12877, #12936, #12952, #12964, #13023 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #12918 `TYPE <- (LENGTH<=20, MATERIAL<=2, RIVER<=1) [RHS<=7]` | #12649, #12734, #13019 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12650 `TYPE <- (LENGTH<=100, MATERIAL<=2, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #12723, #12737, #12756, #12758, #12813, #12884, #12944, #12945 | condizione ridondante × 8 |
| RHS=TYPE, soglia 7 | #12651 `TYPE <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #12736, #12946, #12953 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #12678 `TYPE <- (ERECTED<=0, PURPOSE<=6, RIVER<=11) [RHS<=7]` | #12676, #12825, #12925, #12963 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12714 `TYPE <- (ERECTED<=11, LENGTH<=100, RIVER<=11, SPAN<=5) [RHS<=7]` | #12677, #12888, #12982 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12779 `TYPE <- (ERECTED<=3, LENGTH<=120, PURPOSE<=6) [RHS<=7]` | #12686, #12780, #12831, #12993, #12994, #12995, #13020 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12698 `TYPE <- (LENGTH<=100, PURPOSE<=6, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=7]` | #12695, #12891 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12880 `TYPE <- (LANES<=1.2, LENGTH<=30, PURPOSE<=6, REL-L<=0) [RHS<=7]` | #12703 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12704 `TYPE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=120, REL-L<=0, SPAN<=5) [RHS<=7]` | #12795 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12709 `TYPE <- (ID<=1, LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #12713, #12746, #12826, #12922 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12868 `TYPE <- (ERECTED<=11, LENGTH<=100, REL-L<=0, SPAN<=5) [RHS<=7]` | #12722, #12785, #13011, #13012 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #12728 `TYPE <- (ID<=1, LENGTH<=20, MATERIAL<=2) [RHS<=7]` | #12861 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12901 `TYPE <- (CLEAR-G<=12, LENGTH<=20, RIVER<=11, SPAN<=5) [RHS<=7]` | #12730 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12980 `TYPE <- (ID<=1, LENGTH<=40, MATERIAL<=4, PURPOSE<=6) [RHS<=7]` | #12735, #13017 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12760 `TYPE <- (ERECTED<=12, ID<=1, LENGTH<=70, RIVER<=11) [RHS<=7]` | #12881, #12988 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12761 `TYPE <- (ID<=1, LANES<=1.2, LENGTH<=100, MATERIAL<=2) [RHS<=7]` | #12804, #12867, #12971 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12917 `TYPE <- (CLEAR-G<=12, LENGTH<=100, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=7]` | #12778, #12978 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12787 `TYPE <- (LENGTH<=100, LOCATION<=11, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=7]` | #12941 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12790 `TYPE <- (ERECTED<=12, ID<=1, LENGTH<=100, MATERIAL<=4, PURPOSE<=6) [RHS<=7]` | #13021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12791 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #12879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12911 `TYPE <- (ERECTED<=2, LANES<=0.9, LENGTH<=120) [RHS<=7]` | #12851, #12852, #12885, #13005, #13014, #13015, #13016 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #12919 `TYPE <- (LENGTH<=0, MATERIAL<=2, RIVER<=11) [RHS<=7]` | #12956 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12954 `TYPE <- (ID<=1, LENGTH<=100, MATERIAL<=4, RIVER<=1) [RHS<=7]` | #12955, #12959 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #13027 `TYPE <- (CLEAR-G<=12, LENGTH<=0, MATERIAL<=4, RIVER<=11) [RHS<=7]` | #12968 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13107 `TYPE <- (LANES<=0.9, LENGTH<=100, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=6]` | #13031, #13089, #13096, #13098, #13105, #13110, #13214, #13294, #13351, #13626 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=TYPE, soglia 6 | #13572 `TYPE <- (ERECTED<=2, LENGTH<=60, REL-L<=1) [RHS<=6]` | #13036, #13037, #13038, #13071, #13072, #13074, #13193, #13200, #13227, #13228, #13229, #13272, #13283, #13303, #13305, #13306, #13321, #13323, #13339, #13344, #13345, #13357, #13374, #13377, #13378, #13379, #13389, #13438, #13462, #13463, #13464, #13465, #13466, #13487, #13488, #13518, #13539, #13540, #13542, #13543, #13555, #13556, #13557, #13573, #13577, #13579, #13581, #13615 | condizione ridondante × 46; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #13056 `TYPE <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=20, RIVER<=11) [RHS<=6]` | #13039, #13040, #13259, #13423, #13424, #13426, #13428, #13429, #13435, #13436, #13569 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13406 `TYPE <- (ERECTED<=1, LENGTH<=100, REL-L<=1, SPAN<=5) [RHS<=6]` | #13042, #13189, #13292, #13316, #13322, #13338, #13387, #13578, #13600, #13616 | condizione ridondante × 10 |
| RHS=TYPE, soglia 6 | #13061 `TYPE <- (ERECTED<=11, LENGTH<=20, RIVER<=11) [RHS<=6]` | #13434 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13062 `TYPE <- (LANES<=1.2, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #13220 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13067 `TYPE <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=6]` | #13069, #13083, #13118, #13127, #13147, #13198, #13247, #13304, #13611 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #13405 `TYPE <- (ERECTED<=11, LENGTH<=20, REL-L<=0, SPAN<=5) [RHS<=6]` | #13073 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13079 `TYPE <- (ERECTED<=12, LENGTH<=20, PURPOSE<=6, RIVER<=11) [RHS<=6]` | #13439 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13562 `TYPE <- (ERECTED<=1, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #13082, #13086, #13087, #13099, #13178, #13179, #13185, #13270, #13311, #13359, #13370, #13391, #13544 | condizione ridondante × 13 |
| RHS=TYPE, soglia 6 | #13232 `TYPE <- (ID<=1, LENGTH<=0, MATERIAL<=2) [RHS<=6]` | #13088, #13159, #13209, #13239, #13353, #13510, #13534, #13550, #13552, #13570 | condizione ridondante × 10 |
| RHS=TYPE, soglia 6 | #13416 `TYPE <- (ERECTED<=12, ID<=1, LENGTH<=120, LOCATION<=3) [RHS<=6]` | #13095 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13106 `TYPE <- (LANES<=1.2, LENGTH<=90, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=6]` | #13134, #13295, #13567, #13625 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13121 `TYPE <- (LANES<=1.2, LENGTH<=120, MATERIAL<=2, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=6]` | #13122, #13505 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #13419 `TYPE <- (ID<=1, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #13160, #13162, #13176, #13644 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #13461 `TYPE <- (ERECTED<=12, LANES<=0.9, LENGTH<=100, RIVER<=1, T-OR-D<=12) [RHS<=6]` | #13190, #13372 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13191 `TYPE <- (LANES<=1.2, LENGTH<=120, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #13432 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13213 `TYPE <- (LANES<=1.2, LENGTH<=20, REL-L<=0, RIVER<=11) [RHS<=6]` | #13392, #13549 | sbilanciata × 2 |
| RHS=TYPE, soglia 6 | #13225 `TYPE <- (ERECTED<=7, LENGTH<=70, REL-L<=1, RIVER<=1) [RHS<=6]` | #13282, #13307, #13541 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13574 `TYPE <- (ERECTED<=7, LENGTH<=20, REL-L<=0) [RHS<=6]` | #13230, #13525 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13634 `TYPE <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=100, RIVER<=11) [RHS<=6]` | #13248, #13360 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13271 `TYPE <- (LANES<=1.2, LENGTH<=100, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=6]` | #13459, #13596 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13460 `TYPE <- (ERECTED<=12, LANES<=1.2, LENGTH<=80, RIVER<=1, T-OR-D<=12) [RHS<=6]` | #13308, #13526 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13356 `TYPE <- (ID<=1, LANES<=1.2, LENGTH<=100, REL-L<=0, RIVER<=11) [RHS<=6]` | #13388, #13450, #13580, #13601 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 6 | #13371 `TYPE <- (ERECTED<=0, ID<=1, LENGTH<=120) [RHS<=6]` | #13403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13420 `TYPE <- (LANES<=1.2, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #13516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13554 `TYPE <- (ERECTED<=12, ID<=1, LANES<=1.2, LENGTH<=100, RIVER<=11) [RHS<=6]` | #13531 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13551 `TYPE <- (LANES<=1.2, LENGTH<=70, MATERIAL<=4, RIVER<=1, T-OR-D<=12) [RHS<=6]` | #13618 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13792 `TYPE <- (LANES<=1.2, LENGTH<=80, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=5]` | #13651, #13659, #13703, #13774, #13802, #13834 | condizione ridondante × 6 |
| RHS=TYPE, soglia 5 | #13657 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1) [RHS<=5]` | #13656, #13662, #13663, #13664, #13722, #13723, #13724, #13735, #13750, #13775, #13778, #13781, #13782, #13783, #13816, #13817, #13818, #13826 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 5 | #13690 `TYPE <- (ERECTED<=0, REL-L<=0, RIVER<=1, T-OR-D<=12) [RHS<=5]` | #13760, #13784, #13790 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13767 `TYPE <- (LANES<=1.2, LENGTH<=80, LOCATION<=12, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=5]` | #13691, #13835 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 4 | #13840 `TYPE <- (LANES<=1.2, LENGTH<=0, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #13841, #13849 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 4 | #13843 `TYPE <- (ID<=1, LANES<=1.2, LENGTH<=80, PURPOSE<=7, REL-L<=0, RIVER<=1) [RHS<=4]` | #13845, #13848 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #14275 `TYPE <- (ERECTED<=3, LENGTH<=40, REL-L<=0) [RHS<=0]` | #13850, #13851, #13852, #13853, #13869, #13871, #13875, #13955, #13956, #13957, #13960, #13980, #13982, #13991, #14045, #14073, #14075, #14098, #14100, #14101, #14105, #14139, #14141, #14172, #14188, #14200, #14201, #14202, #14206, #14208, #14209, #14221, #14222, #14230, #14233, #14234, #14235, #14236, #14260, #14262, #14263, #14293, #14296, #14367, #14368, #14369, #14370, #14432, #14450, #14469, #14470, #14496, #14497, #14501, #14502, #14512, #14521, #14540, #14620, #14657, #14685, #14696 | condizione ridondante × 62 |
| RHS=TYPE, soglia 0 | #13870 `TYPE <- (ERECTED<=12, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #13865, #13945, #13958, #14064, #14081, #14199, #14231, #14264, #14265, #14266, #14341, #14545, #14622 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #13877 `TYPE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=30, REL-L<=1, RIVER<=1, T-OR-D<=12) [RHS<=0]` | #13866, #13878, #13979, #14032, #14138 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #13874 `TYPE <- (LANES<=1.2, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #13873, #13925, #13926, #13954, #13981, #14004, #14044, #14060, #14154, #14204, #14205, #14339, #14425, #14455, #14484, #14489, #14490, #14494, #14514, #14641, #14673 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #14253 `TYPE <- (ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #13921, #14067, #14174, #14175, #14310, #14340, #14350, #14441, #14547, #14596, #14597 | condizione ridondante × 11 |
| RHS=TYPE, soglia 0 | #14006 `TYPE <- (ERECTED<=12, LANES<=0.9, LENGTH<=20, REL-L<=0, SPAN<=5) [RHS<=0]` | #13938, #14033, #14104, #14259, #14492, #14493, #14655, #14689, #14690, #14691, #14692 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #14012 `TYPE <- (CLEAR-G<=12, ID<=2, LANES<=0.9, LENGTH<=70, REL-L<=1, RIVER<=1, T-OR-D<=12) [RHS<=0]` | #13962, #14349, #14395 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #14014 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=0, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #14078, #14446 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #14146 `TYPE <- (ERECTED<=2, ID<=1, LENGTH<=120, RIVER<=1, SPAN<=5) [RHS<=0]` | #14144, #14145, #14267, #14268, #14269, #14279, #14295, #14383, #14445, #14491, #14539, #14651, #14658, #14686, #14697 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 0 | #14439 `TYPE <- (CLEAR-G<=12, ID<=1, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #14155, #14377, #14538 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #14232 `TYPE <- (ERECTED<=12, LANES<=0.9, LENGTH<=100, REL-L<=1, RIVER<=1) [RHS<=0]` | #14207, #14438, #14618 | condizione ridondante × 3 |
| RHS=TYPE, soglia 0 | #14486 `TYPE <- (ERECTED<=0, LOCATION<=2, REL-L<=0, T-OR-D<=12) [RHS<=0]` | #14229, #14434, #14452, #14453 | condizione ridondante × 4 |
| RHS=TYPE, soglia 0 | #14376 `TYPE <- (ID<=2, LANES<=1.2, LENGTH<=80, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=0]` | #14372, #14394, #14513 | condizione ridondante × 3 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 9104 | `MATERIAL <- (LANES<=1.2) [RHS<=5]` | 340 |
| 9111 | `MATERIAL <- (SPAN<=12) [RHS<=5]` | 444 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 54.30%; il minimo è 54.30%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 14711 a 11221 regole riduce il termine quadratico di circa **1.7 volte** ((14711/11221)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 10252 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_70_3/soglia_12/rfd_potate_bridges_70_3_soglia_12.csv`
