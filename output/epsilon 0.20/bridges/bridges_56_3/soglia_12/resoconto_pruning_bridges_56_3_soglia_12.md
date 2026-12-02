# Potatura semantica delle RFD — bridges_56_3, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_bridges.csv`
- Dataset: `bridges_56_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 14711 |
| RFD dopo il pruning | 11094 |
| RFD rimosse | 3617 |
| Riduzione | 24.6% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 11094 |
| Cluster con più di una RFD | 614 |
| Cluster da una sola RFD | 10480 |
| RFD con donor set vuoto (non fuse) | 10224 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.76x |

## Lettura del risultato

La riduzione è 24.6% (3617 regole su 14711). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 614 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=TYPE, soglia RHS=7. Cluster di 2 regole; rappresentante scelta: #12693 `TYPE <- (LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 12693 | `TYPE <- (LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=7]` | 4 | 13 | 0.0000 | 0.0000 | **rappresentante** |
| 12747 | `TYPE <- (ID<=3, LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=7]` | 5 | 13 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #12747 ha 5 attributi LHS contro 4 di #12693, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=CLEAR-G, soglia RHS=0. Cluster di 73 regole; rappresentante scelta: #8273 `CLEAR-G <- (LENGTH<=50, LOCATION<=12, MATERIAL<=2, REL-L<=0) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 8084 | `CLEAR-G <- (LENGTH<=70, LOCATION<=12, REL-L<=0, TYPE<=4) [RHS<=0]` | 4 | 4 | 6.4000 | 0.0000 | sbilanciata (somma distanze 6.4000 contro 6.2000) |
| 8088 | `CLEAR-G <- (LENGTH<=50, LOCATION<=7, REL-L<=0, TYPE<=7) [RHS<=0]` | 4 | 5 | 11.8000 | 0.2000 | sbilanciata (somma distanze 11.8000 contro 6.2000) |
| 8273 | `CLEAR-G <- (LENGTH<=50, LOCATION<=12, MATERIAL<=2, REL-L<=0) [RHS<=0]` | 4 | 5 | 6.2000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #8273 ha la somma di distanze minima (6.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #8088 (11.8000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 12 | #2508 `LOCATION <- (LANES<=1.2, LENGTH<=80, RIVER<=1, T-OR-D<=12) [RHS<=12]` | #2564, #2604, #2613, #2658, #2720, #2737 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 12 | #2510 `LOCATION <- (ID<=2, LENGTH<=70, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=12]` | #2603, #2632, #2643, #2653, #2654, #2691, #2751, #2752, #2756 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2518 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=110, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=12]` | #2616, #2704, #2763, #2783 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 12 | #2520 `LOCATION <- (ERECTED<=7, LANES<=1.2, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #2555, #2682, #2710 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2535 `LOCATION <- (ERECTED<=12, LENGTH<=120, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=12]` | #2529 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2650 `LOCATION <- (ID<=2, LENGTH<=20, RIVER<=11, SPAN<=5) [RHS<=12]` | #2541, #2542, #2602, #2631, #2642, #2644, #2692, #2693, #2695, #2713, #2725, #2753 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 12 | #2552 `LOCATION <- (LANES<=1.2, LENGTH<=110, REL-L<=1, RIVER<=1) [RHS<=12]` | #2568, #2761 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2566 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5) [RHS<=12]` | #2702 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2598 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #2641, #2705, #2749 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2600 `LOCATION <- (LANES<=1.2, LENGTH<=120, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=12) [RHS<=12]` | #2620, #2735 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #2608 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, PURPOSE<=6, T-OR-D<=12, TYPE<=5) [RHS<=12]` | #2645, #2694, #2717, #2718, #2722, #2777 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #2754 `LOCATION <- (CLEAR-G<=12, LENGTH<=20, PURPOSE<=6, SPAN<=5, T-OR-D<=12, TYPE<=7) [RHS<=12]` | #2655, #2755 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2660 `LOCATION <- (LANES<=1.2, LENGTH<=80, RIVER<=1, SPAN<=5) [RHS<=12]` | #2736 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2714 `LOCATION <- (LANES<=1.2, LENGTH<=120, PURPOSE<=6, REL-L<=1, RIVER<=1) [RHS<=12]` | #2673, #2712, #2758 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #2680 `LOCATION <- (ID<=2, LENGTH<=80, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=12]` | #2674, #2730 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2757 `LOCATION <- (ID<=2, LENGTH<=20, REL-L<=0, RIVER<=11) [RHS<=12]` | #2729 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2793 `LOCATION <- (ID<=2, LENGTH<=50, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=11]` | #2877, #2919 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #2797 `LOCATION <- (ID<=1, LANES<=1.2, PURPOSE<=6, REL-L<=12, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=11]` | #2881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2826 `LOCATION <- (ERECTED<=12, ID<=1, LANES<=1.2, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=11]` | #2915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2841 `LOCATION <- (LENGTH<=40, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=11]` | #2828 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2829 `LOCATION <- (LANES<=1.2, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=11]` | #2859, #2887, #2892 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 11 | #2899 `LOCATION <- (ERECTED<=12, ID<=1, LANES<=1.2, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=11]` | #2839, #2896 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #2868 `LOCATION <- (ERECTED<=7, LANES<=1.2, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=11]` | #2852, #2910 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2875 `LOCATION <- (ID<=2, LENGTH<=50, RIVER<=1, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=11]` | #2872, #2876, #2918, #2921, #2922 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2882 `LOCATION <- (ERECTED<=7, LANES<=1.2, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=11]` | #2873, #2902 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2883 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, REL-L<=0, TYPE<=6) [RHS<=11]` | #2904 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2884 `LOCATION <- (CLEAR-G<=12, LENGTH<=50, PURPOSE<=6, SPAN<=3, T-OR-D<=12, TYPE<=6) [RHS<=11]` | #2885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2886 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=30, PURPOSE<=6, T-OR-D<=12, TYPE<=6) [RHS<=11]` | #2923 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #2945 `LOCATION <- (ERECTED<=7, LANES<=1.2, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=10]` | #2938, #2963 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 10 | #2940 `LOCATION <- (ID<=3, LENGTH<=120, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=10]` | #2946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #2975 `LOCATION <- (ERECTED<=12, ID<=1, LANES<=1.2, MATERIAL<=4, RIVER<=1, SPAN<=5) [RHS<=10]` | #2942 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #2949 `LOCATION <- (ERECTED<=7, LANES<=1.2, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=10]` | #2944 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 9 | #2986 `LOCATION <- (LANES<=1.2, LENGTH<=20, RIVER<=11) [RHS<=9]` | #2981, #2984, #2987 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 9 | #2988 `LOCATION <- (ERECTED<=12, ID<=1, LENGTH<=120, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=9]` | #2994 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #2999 `LOCATION <- (LANES<=1.2, LENGTH<=50, RIVER<=1, T-OR-D<=12) [RHS<=8]` | #3070 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #3009 `LOCATION <- (CLEAR-G<=12, ID<=2, LENGTH<=50, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=8]` | #3086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #3049 `LOCATION <- (LANES<=1.2, LENGTH<=50, RIVER<=1, SPAN<=5) [RHS<=8]` | #3013 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #3043 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #3034, #3046, #3058, #3079 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 8 | #3035 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=8]` | #3059, #3060, #3061 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 8 | #3045 `LOCATION <- (CLEAR-G<=12, ID<=2, LENGTH<=50, PURPOSE<=6, SPAN<=3, T-OR-D<=12, TYPE<=6) [RHS<=8]` | #3078 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #3056 `LOCATION <- (ID<=2, LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #3073, #3075, #3088 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #3099 `LOCATION <- (LANES<=1.2, LENGTH<=40, RIVER<=1, T-OR-D<=12) [RHS<=7]` | #3100, #3110, #3192, #3215, #3231, #3267, #3272, #3298, #3326, #3352 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3104 `LOCATION <- (ID<=2, LENGTH<=20, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=7]` | #3212, #3257, #3265, #3351 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #3105 `LOCATION <- (ID<=2, LENGTH<=30, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=7]` | #3323, #3398 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #3344 `LOCATION <- (LANES<=1.2, LENGTH<=110, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=7]` | #3106, #3107, #3310, #3349, #3365, #3394, #3401, #3432 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 7 | #3129 `LOCATION <- (LANES<=1.2, LENGTH<=120, PURPOSE<=6, REL-L<=0, RIVER<=1, T-OR-D<=12) [RHS<=7]` | #3196 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3160 `LOCATION <- (CLEAR-G<=12, ID<=2, LANES<=1.2, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=7]` | #3238, #3291 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #3229 `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=100, PURPOSE<=6, T-OR-D<=12, TYPE<=5) [RHS<=7]` | #3161, #3280, #3353, #3421 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3174 `LOCATION <- (LENGTH<=20, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=7]` | #3163, #3403 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #3164 `LOCATION <- (LANES<=1.2, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | #3198, #3221, #3302, #3377, #3408, #3414 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 7 | #3165 `LOCATION <- (LANES<=1.2, LENGTH<=50, REL-L<=1, RIVER<=1) [RHS<=7]` | #3220, #3228, #3250, #3282, #3289, #3290, #3328, #3376, #3395 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #3399 `LOCATION <- (CLEAR-G<=12, LENGTH<=20, PURPOSE<=6, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=7]` | #3281, #3397 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #3318 `LOCATION <- (ID<=2, LENGTH<=40, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=7]` | #3426 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #3798 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #3450 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #3722 `LOCATION <- (LANES<=1.2, LENGTH<=70, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #3451, #3499, #3526, #3604, #3723, #3739, #3741, #3807, #3830, #3867 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3495 `LOCATION <- (LENGTH<=40, MATERIAL<=2, PURPOSE<=6, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=6]` | #3650, #3689, #3820, #3855 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #3509 `LOCATION <- (CLEAR-G<=12, ID<=2, LENGTH<=100, REL-L<=0, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=6]` | #3737, #3755, #3805 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 6 | #3540 `LOCATION <- (ERECTED<=12, ID<=1, LENGTH<=120, MATERIAL<=4, RIVER<=1, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=6]` | #3862 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3545 `LOCATION <- (ID<=2, LENGTH<=20, PURPOSE<=6, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=6]` | #3758, #3797 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3560 `LOCATION <- (ID<=2, LENGTH<=120, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=6]` | #3611, #3804 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #3658 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #3561, #3620, #3631, #3725, #3726, #3729, #3756 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 5 | #3957 `LOCATION <- (LANES<=1.2, LENGTH<=20, REL-L<=1, RIVER<=11) [RHS<=5]` | #3943 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #4035 `LOCATION <- (CLEAR-G<=12, LENGTH<=30, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=5]` | #3946, #3978, #4057, #4063 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 5 | #4058 `LOCATION <- (LENGTH<=20, PURPOSE<=6, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=5]` | #4023, #4062 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 4 | #4250 `LOCATION <- (ERECTED<=12, ID<=1, LENGTH<=70, PURPOSE<=6, T-OR-D<=12, TYPE<=5) [RHS<=4]` | #4165, #4168, #4198 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 3 | #4443 `LOCATION <- (ERECTED<=3, LENGTH<=30, PURPOSE<=6, T-OR-D<=12, TYPE<=6) [RHS<=3]` | #4407, #4444, #4459, #4460 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #4549 `LOCATION <- (CLEAR-G<=12, ERECTED<=2, LENGTH<=30, PURPOSE<=6, T-OR-D<=12) [RHS<=2]` | #4551, #4631, #4716, #4721 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #4632 `LOCATION <- (CLEAR-G<=12, ERECTED<=12, ID<=1, LENGTH<=100, PURPOSE<=6, T-OR-D<=12, TYPE<=5) [RHS<=2]` | #4676, #4688 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 8 | #4839 `PURPOSE <- (T-OR-D<=12) [RHS<=8]` | #4840, #4843, #4844, #4845, #4847 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 7 | #4853 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #4854, #4866, #4867, #4888, #4951, #5011 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4872 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #4856, #4875, #4878, #4881, #4887, #4943, #4944, #4955, #4970, #5027 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #4857 `PURPOSE <- (ERECTED<=0, ID<=1) [RHS<=7]` | #4908 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #5012 `PURPOSE <- (ERECTED<=6, LOCATION<=9, SPAN<=5) [RHS<=7]` | #4858, #4895 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #5014 `PURPOSE <- (ERECTED<=6, LOCATION<=12, SPAN<=3) [RHS<=7]` | #4859, #4945, #4964, #5013 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #4861 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, LOCATION<=12, SPAN<=12) [RHS<=7]` | #4903, #4967 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #4873 `PURPOSE <- (ERECTED<=3, LOCATION<=7, MATERIAL<=4) [RHS<=7]` | #4885, #4889, #4929, #4930, #4938, #4968, #5001 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #4874 `PURPOSE <- (ERECTED<=4, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #4924 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #5023 `PURPOSE <- (ERECTED<=4, RIVER<=11, SPAN<=5) [RHS<=7]` | #4893, #4961, #5010, #5024 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4901 `PURPOSE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #4905, #4957, #5020 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4906 `PURPOSE <- (ERECTED<=1, ID<=1, REL-L<=0) [RHS<=7]` | #4988, #4991, #4996 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #5004 `PURPOSE <- (ERECTED<=2, LENGTH<=120, MATERIAL<=4) [RHS<=7]` | #4912, #4918, #4919, #4958, #4960, #4975, #4978, #4985 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=PURPOSE, soglia 7 | #4914 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, LOCATION<=9, RIVER<=11) [RHS<=7]` | #4953 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4915 `PURPOSE <- (ERECTED<=2, RIVER<=11, TYPE<=7) [RHS<=7]` | #4925 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4920 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #4942 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5005 `PURPOSE <- (ERECTED<=12, LENGTH<=120, MATERIAL<=2) [RHS<=7]` | #4921, #5003 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4922 `PURPOSE <- (ERECTED<=3, RIVER<=11, T-OR-D<=12, TYPE<=7) [RHS<=7]` | #4962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4926 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, ID<=1, LOCATION<=9) [RHS<=7]` | #4927, #4940, #4941 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #4976 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #4939 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4947 `PURPOSE <- (LENGTH<=20, MATERIAL<=2, RIVER<=11) [RHS<=7]` | #5025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4999 `PURPOSE <- (ERECTED<=3, MATERIAL<=4, RIVER<=11, T-OR-D<=12) [RHS<=7]` | #4954 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #5026 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #4956 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4998 `PURPOSE <- (ERECTED<=4, MATERIAL<=2, RIVER<=11, T-OR-D<=12) [RHS<=7]` | #4963 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4969 `PURPOSE <- (ERECTED<=4, ID<=1, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #5006 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4974 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=4) [RHS<=7]` | #4971, #4981, #4989, #5000 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #4993 `PURPOSE <- (ERECTED<=6, ID<=1, LOCATION<=9, SPAN<=5) [RHS<=7]` | #4995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5029 `PURPOSE <- (ERECTED<=1, LENGTH<=120) [RHS<=7]` | #5017, #5022 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 6 | #5033 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #5034, #5035, #5037, #5038, #5039, #5040, #5041, #5042, #5044, #5045, #5046, #5047, #5048, #5049, #5050, #5051, #5052, #5053, #5054, #5055, #5057, #5058, #5062, #5063, #5066, #5067, #5068, #5070, #5071 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=PURPOSE, soglia 4 | #5073 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #5074, #5075, #5077, #5078, #5080, #5081, #5082, #5083, #5084, #5085, #5086, #5087, #5088, #5090, #5091, #5093, #5095, #5096, #5097, #5098, #5099, #5100, #5102, #5103 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 0 | #5829 `PURPOSE <- (ERECTED<=0, LENGTH<=120) [RHS<=0]` | #5104, #5105, #5110, #5113, #5114, #5115, #5116, #5143, #5145, #5147, #5149, #5153, #5156, #5161, #5163, #5171, #5176, #5177, #5178, #5179, #5186, #5189, #5190, #5192, #5195, #5198, #5199, #5201, #5217, #5220, #5223, #5225, #5227, #5240, #5242, #5247, #5248, #5270, #5272, #5273, #5298, #5310, #5312, #5349, #5354, #5376, #5382, #5390, #5393, #5394, #5424, #5426, #5427, #5428, #5429, #5430, #5437, #5461, #5463, #5464, #5465, #5473, #5476, #5487, #5488, #5490, #5507, #5512, #5513, #5519, #5534, #5535, #5536, #5548, #5549, #5556, #5559, #5563, #5564, #5568, #5570, #5571, #5575, #5589, #5590, #5604, #5606, #5619, #5620, #5632, #5636, #5638, #5641, #5642, #5646, #5650, #5651, #5652, #5681, #5682, #5683, #5690, #5693, #5697, #5700, #5702, #5721, #5724, #5725, #5726, #5727, #5751, #5760, #5784, #5812, #5822, #5841, #5843 | condizione ridondante × 118 |
| RHS=PURPOSE, soglia 0 | #5131 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=12, TYPE<=5) [RHS<=0]` | #5144, #5146, #5148, #5152, #5155, #5157, #5162, #5170, #5172, #5185, #5194, #5197, #5216, #5219, #5221, #5224, #5226, #5239, #5241, #5249, #5290, #5309, #5311, #5368, #5381, #5383, #5423, #5425, #5460, #5472, #5475, #5484, #5506, #5566, #5572, #5599, #5605, #5635, #5637, #5640, #5645, #5663, #5691, #5694, #5698, #5701, #5730, #5761, #5762, #5763, #5811, #5816, #5817, #5818, #5819, #5820 | condizione ridondante × 52; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #5133 `PURPOSE <- (ERECTED<=0, LANES<=1.2, REL-L<=0, T-OR-D<=12) [RHS<=0]` | #5136, #5154, #5164, #5191, #5375, #5387, #5402, #5467, #5528, #5547, #5666, #5739 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 0 | #5278 `PURPOSE <- (LANES<=0.9, LENGTH<=20, REL-L<=0, T-OR-D<=12, TYPE<=7) [RHS<=0]` | #5142, #5359, #5470, #5748 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5468 `PURPOSE <- (ERECTED<=0, ID<=2, REL-L<=0, RIVER<=12, T-OR-D<=12) [RHS<=0]` | #5546, #5616, #5667, #5689 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5835 `PURPOSE <- (LANES<=0.9, LENGTH<=120, LOCATION<=3, TYPE<=4) [RHS<=0]` | #5692, #5704, #5795, #5842 | condizione ridondante × 4 |
| RHS=LENGTH, soglia 100 | #5846 `LENGTH <- (ID<=1, LOCATION<=0, REL-L<=0, SPAN<=12, TYPE<=4) [RHS<=100]` | #5844 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 50 | #5903 `LENGTH <- (ID<=1, LOCATION<=0, PURPOSE<=7, REL-L<=0, TYPE<=5) [RHS<=50]` | #5897, #5899, #5900, #5901, #5902, #5904, #5905, #5906, #5907, #5908, #5909, #5910, #5911, #5912, #5913 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 0 | #6132 `LENGTH <- (ID<=1, LOCATION<=0, REL-L<=0, SPAN<=5, T-OR-D<=12, TYPE<=4) [RHS<=0]` | #6016, #6068, #6073, #6085, #6092, #6093, #6150, #6169 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6218 `LANES <- (CLEAR-G<=12, ERECTED<=9, LENGTH<=70, LOCATION<=6) [RHS<=1]` | #6355, #6406, #6427 | condizione ridondante × 3 |
| RHS=LANES, soglia 1 | #6220 `LANES <- (CLEAR-G<=12, ERECTED<=4, LENGTH<=70, LOCATION<=10) [RHS<=1]` | #6298, #6426, #6428, #6435, #6492, #6494 | condizione ridondante × 6 |
| RHS=LANES, soglia 1 | #6221 `LANES <- (CLEAR-G<=12, ERECTED<=5, LENGTH<=30, LOCATION<=12) [RHS<=1]` | #6493 | condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #6322 `LANES <- (ERECTED<=7, ID<=1, LENGTH<=100, MATERIAL<=4, SPAN<=5) [RHS<=1]` | #6286, #6518 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #7180 `LANES <- (CLEAR-G<=12, ERECTED<=9, LENGTH<=90, LOCATION<=6, TYPE<=5) [RHS<=0]` | #6560, #6570, #6597, #6598, #6609, #6669, #6712, #6970, #6971, #6972, #6973, #6975, #7064, #7166, #7167, #7168, #7169, #7181, #7182, #7183, #7235, #7236, #7237, #7238, #7239, #7243, #7244, #7245, #7288, #7299, #7314, #7315, #7344, #7373, #7410, #7412, #7415, #7438, #7439, #7440, #7441, #7487, #7599, #7602, #7703, #7705, #7706 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=LANES, soglia 0 | #6755 `LANES <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=30, LOCATION<=12) [RHS<=0]` | #6756, #6978, #7117 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #7045 `LANES <- (ERECTED<=7, ID<=1, LENGTH<=100, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #6912, #7468 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7733 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #7732, #7738, #7770, #7796, #7848, #7925, #8046, #8087, #8179, #8263, #8298, #8301, #8334 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #7734 `CLEAR-G <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #7739, #7799, #7829, #7849, #7971, #7994, #8008, #8186, #8187, #8208, #8212, #8286, #8307 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=CLEAR-G, soglia 0 | #7736 `CLEAR-G <- (LENGTH<=120, LOCATION<=1, MATERIAL<=4, TYPE<=6) [RHS<=0]` | #7747, #7760, #7872, #7911, #7946, #8036, #8086, #8230, #8283 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #7737 `CLEAR-G <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #7740, #7757, #7792, #7934, #7935, #7991, #7993, #8027, #8058, #8077, #8090, #8174, #8176, #8185, #8248, #8285, #8351, #8397, #8400 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7947 `CLEAR-G <- (ID<=1, LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #7741, #7743, #7779, #7907, #7929, #7948, #7975, #7987, #7988, #7989, #8037, #8080, #8138, #8308, #8391, #8414 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7782 `CLEAR-G <- (ERECTED<=12, LENGTH<=70, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #7742, #7880, #7881, #7927, #8005, #8042, #8051, #8168, #8169, #8213, #8277, #8278, #8279, #8287, #8422 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=CLEAR-G, soglia 0 | #8155 `CLEAR-G <- (ID<=1, LENGTH<=70, LOCATION<=3, TYPE<=5) [RHS<=0]` | #7745, #7794, #7803, #7839, #7858, #7859, #7860, #7862, #7882, #7898, #7910, #7941, #7942, #7954, #7955, #7960, #8054, #8066, #8101, #8102, #8103, #8116, #8142, #8143, #8182, #8189, #8190, #8229, #8313, #8342, #8362, #8369 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7751 `CLEAR-G <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=0]` | #7852, #7854, #7855, #7980, #8321, #8323, #8354, #8355, #8424, #8425, #8426 | condizione ridondante × 11 |
| RHS=CLEAR-G, soglia 0 | #8014 `CLEAR-G <- (ERECTED<=7, LENGTH<=80, LOCATION<=1) [RHS<=0]` | #7755, #7841, #7897, #7998, #8038, #8062, #8113, #8158, #8238, #8266, #8276, #8390 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #8096 `CLEAR-G <- (ERECTED<=12, LENGTH<=40, TYPE<=4) [RHS<=0]` | #7756, #7783, #7785, #7815, #7816, #7817, #7836, #7840, #7857, #7870, #7873, #7943, #8065, #8098, #8151, #8156, #8167, #8280, #8353 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7879 `CLEAR-G <- (LENGTH<=40, LOCATION<=12, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #7758, #7777, #8030, #8060, #8145, #8236, #8271 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8273 `CLEAR-G <- (LENGTH<=50, LOCATION<=12, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #7759, #7769, #7772, #7790, #7791, #7793, #7805, #7808, #7809, #7826, #7864, #7865, #7876, #7901, #7902, #7903, #7908, #7912, #7922, #7931, #7932, #7936, #7937, #7977, #7978, #7981, #8025, #8026, #8041, #8047, #8048, #8049, #8056, #8057, #8059, #8081, #8082, #8084, #8088, #8089, #8162, #8166, #8175, #8203, #8204, #8216, #8220, #8222, #8223, #8226, #8227, #8231, #8232, #8233, #8239, #8249, #8256, #8259, #8262, #8264, #8284, #8291, #8299, #8309, #8311, #8315, #8349, #8356, #8388, #8396, #8398, #8399 | condizione ridondante × 67; sbilanciata × 5 |
| RHS=CLEAR-G, soglia 0 | #7761 `CLEAR-G <- (ERECTED<=12, LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #7784, #7833, #7997, #8122, #8123, #8196, #8214 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=CLEAR-G, soglia 0 | #7763 `CLEAR-G <- (ERECTED<=7, LENGTH<=50, RIVER<=1) [RHS<=0]` | #7764, #7765, #7781, #7795, #7856, #7909, #7945, #7984, #7985, #7986, #8016, #8017, #8019, #8052, #8095, #8127, #8146, #8157, #8160, #8161, #8170, #8192, #8193, #8194, #8215, #8261 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=CLEAR-G, soglia 0 | #7891 `CLEAR-G <- (LENGTH<=40, LOCATION<=12, SPAN<=3, TYPE<=4) [RHS<=0]` | #7766, #7776, #7895, #7923, #7938, #8069, #8125, #8206, #8242, #8383 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7768 `CLEAR-G <- (LANES<=1.2, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #7831, #7962, #8071, #8209 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #7771 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, MATERIAL<=4, REL-L<=0, TYPE<=7) [RHS<=0]` | #7801, #8045 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7868 `CLEAR-G <- (ERECTED<=12, LENGTH<=70, LOCATION<=2, TYPE<=5) [RHS<=0]` | #7775, #7869, #7957, #8121, #8197, #8411 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #7878 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #7778, #7780, #7823, #7896, #7905, #7964, #8003, #8076, #8274, #8288, #8350, #8380 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7996 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #7786, #8129, #8148, #8296, #8348, #8352 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8253 `CLEAR-G <- (LANES<=1.2, LENGTH<=20, LOCATION<=12, REL-L<=0) [RHS<=0]` | #7787, #7807, #7886, #7921, #7995, #8033, #8044, #8078, #8126, #8219, #8221, #8237, #8310, #8345, #8406 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7788 `CLEAR-G <- (ERECTED<=12, LANES<=1.2, LENGTH<=70, MATERIAL<=4, RIVER<=1) [RHS<=0]` | #8067, #8295 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8111 `CLEAR-G <- (LENGTH<=10, LOCATION<=7, MATERIAL<=2) [RHS<=0]` | #7797, #7812, #7813, #7820, #7822, #7900, #7961, #7965, #7982, #8004, #8075, #8105, #8177, #8217, #8250, #8265, #8269, #8270, #8290, #8303, #8359 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7846 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | #7798, #7828, #7970, #8028, #8289, #8297, #8306 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #8431 `CLEAR-G <- (ERECTED<=11, LENGTH<=0) [RHS<=0]` | #7806, #7952, #8099, #8245 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #7814 `CLEAR-G <- (ID<=1, LANES<=1.2, LOCATION<=0) [RHS<=0]` | #8389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7818 `CLEAR-G <- (ERECTED<=3, ID<=1, LANES<=1.2, LOCATION<=1) [RHS<=0]` | #7827, #8024, #8218, #8225 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7890 `CLEAR-G <- (LENGTH<=10, LOCATION<=5, SPAN<=3, TYPE<=7) [RHS<=0]` | #7824, #7906, #7974, #8039, #8107, #8139, #8234, #8241, #8246, #8267, #8329, #8385, #8387 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #8403 `CLEAR-G <- (LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=0]` | #7830, #7953, #8100, #8199, #8202, #8327, #8328, #8335 | condizione ridondante × 8 |
| RHS=CLEAR-G, soglia 0 | #8402 `CLEAR-G <- (LENGTH<=70, REL-L<=1, SPAN<=3, TYPE<=3) [RHS<=0]` | #7832, #7894, #7917, #7920, #7944, #7963, #7972, #8011, #8140, #8178, #8180, #8181, #8200, #8201, #8205, #8326, #8332, #8333, #8344, #8346, #8384, #8407, #8429 | condizione ridondante × 23 |
| RHS=CLEAR-G, soglia 0 | #7842 `CLEAR-G <- (ERECTED<=11, LENGTH<=70, LOCATION<=12, REL-L<=0) [RHS<=0]` | #7844, #7845, #7871, #8001, #8002, #8198, #8410 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=CLEAR-G, soglia 0 | #7843 `CLEAR-G <- (ERECTED<=12, LENGTH<=70, LOCATION<=3, REL-L<=12) [RHS<=0]` | #8000, #8131 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8009 `CLEAR-G <- (LENGTH<=70, LOCATION<=2, MATERIAL<=4, T-OR-D<=12) [RHS<=0]` | #7863, #7979, #8074, #8079, #8085, #8272 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #8371 `CLEAR-G <- (ERECTED<=12, LENGTH<=70, SPAN<=3, TYPE<=5) [RHS<=0]` | #7866, #7877, #7967, #8153, #8173, #8255, #8372 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8063 `CLEAR-G <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #7887, #7893, #8073, #8144 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #7904 `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, REL-L<=1, RIVER<=11) [RHS<=0]` | #7973, #7992, #8055, #8104, #8106, #8117, #8195, #8207, #8211, #8316, #8319, #8320 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7939 `CLEAR-G <- (ERECTED<=11, LENGTH<=70, RIVER<=1, SPAN<=5) [RHS<=0]` | #7913, #7914, #7916, #7940, #7949, #7950, #7951, #7966, #8136, #8163, #8164, #8364, #8365, #8366, #8432 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #8336 `CLEAR-G <- (ERECTED<=11, LENGTH<=40, REL-L<=0) [RHS<=0]` | #7924, #8064, #8128, #8337 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7928 `CLEAR-G <- (ID<=1, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #8240 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #7976 `CLEAR-G <- (LANES<=1.2, LOCATION<=1, MATERIAL<=4, REL-L<=12, TYPE<=5) [RHS<=0]` | #8374 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8018 `CLEAR-G <- (ERECTED<=3, LENGTH<=70, LOCATION<=7) [RHS<=0]` | #7999, #8093, #8097, #8120, #8152, #8159, #8171, #8281 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #8006 `CLEAR-G <- (ERECTED<=7, LENGTH<=70, RIVER<=1, T-OR-D<=12) [RHS<=0]` | #8109, #8110, #8165, #8188 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #8114 `CLEAR-G <- (LENGTH<=10, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #8010, #8247 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #8130 `CLEAR-G <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #8330, #8331 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #8134 `CLEAR-G <- (ERECTED<=12, LANES<=1.2, LOCATION<=1, TYPE<=5) [RHS<=0]` | #8224, #8343 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8183 `CLEAR-G <- (LANES<=1.2, LOCATION<=1, REL-L<=12, SPAN<=5, TYPE<=4) [RHS<=0]` | #8184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8304 `CLEAR-G <- (ID<=1, LENGTH<=50, MATERIAL<=4, RIVER<=1) [RHS<=0]` | #8210 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8252 `CLEAR-G <- (LANES<=1.2, LENGTH<=120, LOCATION<=1, REL-L<=0) [RHS<=0]` | #8282, #8392 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8305 `CLEAR-G <- (ID<=1, LENGTH<=40, MATERIAL<=4, RIVER<=11) [RHS<=0]` | #8412, #8413 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #8347 `CLEAR-G <- (ERECTED<=12, ID<=1, LENGTH<=70, LOCATION<=12, REL-L<=0) [RHS<=0]` | #8408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8434 `T-OR-D <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8563, #8623, #8776, #8863, #8934 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #8451 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #8435 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8454 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=4, PURPOSE<=6, REL-L<=12, TYPE<=5) [RHS<=0]` | #8442, #8443, #8456, #8586, #8588, #8595, #8791, #8845, #9032, #9033 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8444 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #8447, #8554, #8668, #8671, #8697, #8724, #8830 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #8906 `T-OR-D <- (ID<=1, LENGTH<=30, SPAN<=5) [RHS<=0]` | #8449, #8457, #8468, #8572, #8723, #8735, #8747, #9053 | condizione ridondante × 8 |
| RHS=T-OR-D, soglia 0 | #8524 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #8450, #8493, #8505, #8630, #8632, #8642, #8700, #8701, #8702, #8778, #8878, #8967 | condizione ridondante × 12 |
| RHS=T-OR-D, soglia 0 | #8455 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=9, PURPOSE<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #8477, #8478, #8497, #8596, #8684, #8814, #8846, #8894, #8964, #9040 | condizione ridondante × 10 |
| RHS=T-OR-D, soglia 0 | #8458 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=120, LOCATION<=7) [RHS<=0]` | #8677, #9016 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8567 `T-OR-D <- (ERECTED<=7, ID<=1, LENGTH<=70, TYPE<=5) [RHS<=0]` | #8460, #8523, #8568, #8694, #8739, #8827, #8968 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8939 `T-OR-D <- (ERECTED<=12, LENGTH<=120, RIVER<=1, TYPE<=5) [RHS<=0]` | #8462, #8573, #8612, #8773, #8774, #8775, #8805, #8880, #8940, #8951, #8953, #9052, #9092, #9093, #9096, #9097 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8820 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=2, SPAN<=5) [RHS<=0]` | #8464, #8465, #8551 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8494 `T-OR-D <- (CLEAR-G<=12, LENGTH<=40, LOCATION<=11, TYPE<=5) [RHS<=0]` | #8466, #8576, #8578, #8581, #8928 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8467 `T-OR-D <- (ERECTED<=12, LENGTH<=20, RIVER<=11) [RHS<=0]` | #8629, #8725, #9022, #9065 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8647 `T-OR-D <- (ERECTED<=0, ID<=1, LOCATION<=4) [RHS<=0]` | #8469, #9036, #9048 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8676 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=1, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #8470, #8475, #9018 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8900 `T-OR-D <- (ERECTED<=0, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8471, #8498 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #9037 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=2, SPAN<=5) [RHS<=0]` | #8480, #9030 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8584 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=10, RIVER<=12, TYPE<=5) [RHS<=0]` | #8483, #8501, #8749, #8943 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8768 `T-OR-D <- (LANES<=1.2, LENGTH<=120, RIVER<=1, TYPE<=5) [RHS<=0]` | #8486, #8583, #8613, #8826, #8902, #9074, #9100 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8769 `T-OR-D <- (LANES<=1.2, LENGTH<=50, RIVER<=12, TYPE<=4) [RHS<=0]` | #8487, #8721, #8767, #8806, #8918, #8982, #9085 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8653 `T-OR-D <- (LENGTH<=0, TYPE<=4) [RHS<=0]` | #8488, #8625, #8704, #8754, #8765, #8771, #8840, #8919, #8988, #9044, #9083, #9084 | condizione ridondante × 12 |
| RHS=T-OR-D, soglia 0 | #8492 `T-OR-D <- (ERECTED<=9, ID<=1, LANES<=1.2, LENGTH<=120) [RHS<=0]` | #8641, #8761, #8992 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8945 `T-OR-D <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=80, LOCATION<=4, TYPE<=6) [RHS<=0]` | #8503, #8548, #8680, #8681, #8946 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8643 `T-OR-D <- (ERECTED<=9, LANES<=1.2, LENGTH<=120, REL-L<=1) [RHS<=0]` | #8504, #8922 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8534 `T-OR-D <- (ERECTED<=5, LENGTH<=120, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #8507, #8580, #8594, #8876, #8950 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8608 `T-OR-D <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #8513, #8916, #8932, #9077 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8549 `T-OR-D <- (ERECTED<=7, LENGTH<=80, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8514, #8555, #8737, #8738, #8763, #8764, #8850, #8896, #8897, #9014, #9019 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8515 `T-OR-D <- (CLEAR-G<=12, ERECTED<=2, LANES<=1.2, LOCATION<=4, REL-L<=1) [RHS<=0]` | #8516, #8528 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8536 `T-OR-D <- (CLEAR-G<=12, ERECTED<=0, LANES<=1.2, LOCATION<=2) [RHS<=0]` | #8525, #8526, #8744, #8913, #8957, #8958 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #8732 `T-OR-D <- (ERECTED<=7, LENGTH<=120, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #8529, #8762, #8819, #8895, #8898, #9078 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8649 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=1) [RHS<=0]` | #8537, #9039, #9046, #9047 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8545 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #8993 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8809 `T-OR-D <- (ERECTED<=4, ID<=1, LENGTH<=80, REL-L<=1) [RHS<=0]` | #8552, #8883, #8969 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #9007 `T-OR-D <- (ERECTED<=3, LENGTH<=120, REL-L<=1) [RHS<=0]` | #8553, #8662, #8698, #8808, #8843, #8844, #8877 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #8556 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=12, REL-L<=0) [RHS<=0]` | #8707, #8910 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8559 `T-OR-D <- (LENGTH<=40, MATERIAL<=4, RIVER<=1, TYPE<=5) [RHS<=0]` | #8644, #8796, #8990, #9028, #9043 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #8561 `T-OR-D <- (CLEAR-G<=12, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #9057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8564 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=4, REL-L<=0, RIVER<=12, SPAN<=5) [RHS<=0]` | #8750, #8751, #8891, #8892, #8935 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #8574 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=10, TYPE<=5) [RHS<=0]` | #8577, #8678, #8881, #9024 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8575 `T-OR-D <- (ERECTED<=9, LENGTH<=120, LOCATION<=12, TYPE<=5) [RHS<=0]` | #8720, #8795, #8872, #8873, #8874, #8875, #8925, #8926, #8927, #8949, #8999 | condizione ridondante × 11 |
| RHS=T-OR-D, soglia 0 | #8606 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #8915 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8609 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=120, RIVER<=11) [RHS<=0]` | #8626, #8663 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8610 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=40, RIVER<=12) [RHS<=0]` | #8631, #8672, #8966 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9008 `T-OR-D <- (ERECTED<=4, LENGTH<=80, REL-L<=1) [RHS<=0]` | #8615 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8718 `T-OR-D <- (ERECTED<=12, LANES<=1.2, LOCATION<=0, MATERIAL<=4) [RHS<=0]` | #8620, #8688 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8656 `T-OR-D <- (ID<=2, LENGTH<=40, PURPOSE<=6, RIVER<=12, TYPE<=4) [RHS<=0]` | #8828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9091 `T-OR-D <- (ERECTED<=12, LENGTH<=10) [RHS<=0]` | #8670, #8673, #8756, #9006 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8871 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=8, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #8695, #8727 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8696 `T-OR-D <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=120, REL-L<=1, RIVER<=11) [RHS<=0]` | #9021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8705 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=1) [RHS<=0]` | #8909, #9058 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8860 `T-OR-D <- (LANES<=1.2, LENGTH<=50, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #8708, #8890, #8921 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8859 `T-OR-D <- (LANES<=1.2, LENGTH<=40, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8710, #8801, #8991 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8905 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=3, SPAN<=5, TYPE<=6) [RHS<=0]` | #8742, #9072 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8743 `T-OR-D <- (LANES<=1.2, LENGTH<=80, LOCATION<=10, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=0]` | #9075 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8746 `T-OR-D <- (ERECTED<=11, LANES<=1.2, LOCATION<=0) [RHS<=0]` | #8817, #8933, #8996, #9070, #9079 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8780 `T-OR-D <- (ERECTED<=1, LENGTH<=120, TYPE<=6) [RHS<=0]` | #8816 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8815 `T-OR-D <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, SPAN<=12) [RHS<=0]` | #8853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8849 `T-OR-D <- (ERECTED<=12, ID<=1, LENGTH<=120, LOCATION<=4) [RHS<=0]` | #9005, #9055 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8904 `T-OR-D <- (LANES<=1.2, LENGTH<=80, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #8862, #9073 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8920 `T-OR-D <- (LANES<=1.2, LENGTH<=120, REL-L<=1, TYPE<=4) [RHS<=0]` | #8889, #8914 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 5 | #9106 `MATERIAL <- (ERECTED<=12, LOCATION<=0) [RHS<=5]` | #9112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #9107 `MATERIAL <- (T-OR-D<=12) [RHS<=5]` | #9108, #9111 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9137 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #9174, #9224, #9279, #9338, #9426, #9514 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #9138 `MATERIAL <- (ERECTED<=12, LOCATION<=0, REL-L<=0) [RHS<=3]` | #9189, #9238, #9258, #9272, #9429, #9470 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #9163 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, SPAN<=5) [RHS<=3]` | #9142, #9171, #9201, #9329, #9363, #9465, #9512, #9522 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #9310 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=6, SPAN<=3) [RHS<=3]` | #9177 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9239 `MATERIAL <- (LANES<=1.2, LENGTH<=120, LOCATION<=11, REL-L<=0, TYPE<=7) [RHS<=3]` | #9242, #9276, #9282, #9367, #9368, #9369, #9370, #9411, #9421, #9463, #9474 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 3 | #9240 `MATERIAL <- (LANES<=1.2, LENGTH<=90, LOCATION<=12, REL-L<=0, TYPE<=7) [RHS<=3]` | #9464 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9321 `MATERIAL <- (LENGTH<=120, LOCATION<=1, REL-L<=0, TYPE<=6) [RHS<=3]` | #9241, #9409, #9516 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9404 `MATERIAL <- (ERECTED<=12, LANES<=0.9, LENGTH<=120) [RHS<=3]` | #9263, #9304, #9382, #9458 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #9318 `MATERIAL <- (LENGTH<=40, LOCATION<=1, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=3]` | #9427, #9428, #9475 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9322 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=110, LOCATION<=10) [RHS<=3]` | #9323 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9551 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #9830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9559 `MATERIAL <- (LENGTH<=40, LOCATION<=1, TYPE<=4) [RHS<=0]` | #9736, #9737, #9744, #9837, #9838, #9943, #9944, #9951, #9952, #10191, #10194, #10197, #10214, #10215 | condizione ridondante × 14 |
| RHS=MATERIAL, soglia 0 | #10126 `MATERIAL <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, TYPE<=5) [RHS<=0]` | #9575, #9576, #9790, #9793, #9858, #10047, #10130, #10138, #10196, #10212 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 0 | #9583 `MATERIAL <- (ERECTED<=6, LOCATION<=0, REL-L<=0) [RHS<=0]` | #9620, #9665, #9786, #9818, #9947, #10028, #10091, #10135, #10139, #10152 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #9585 `MATERIAL <- (ERECTED<=0, LOCATION<=12, REL-L<=0) [RHS<=0]` | #9699, #10026, #10073, #10183, #10307 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #10182 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #9698, #9873, #9946, #10209 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #9706 `MATERIAL <- (ERECTED<=12, LENGTH<=120, LOCATION<=6, TYPE<=5) [RHS<=0]` | #9857, #10040, #10042, #10043, #10252, #10303 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9795 `MATERIAL <- (LANES<=0.9, LENGTH<=20, REL-L<=0, RIVER<=11) [RHS<=0]` | #9774, #9775, #9794, #9825, #9878, #10003, #10046, #10117, #10129 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 0 | #9953 `MATERIAL <- (LENGTH<=120, LOCATION<=1, REL-L<=0, TYPE<=5) [RHS<=0]` | #9791 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10189 `MATERIAL <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=80, LOCATION<=1, SPAN<=5) [RHS<=0]` | #9852 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9987 `MATERIAL <- (CLEAR-G<=12, LOCATION<=0, REL-L<=0, TYPE<=4) [RHS<=0]` | #10118 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10354 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=11) [RHS<=6]` | #10314, #10317, #10331, #10358, #10384, #10400, #10417, #10419, #10445, #10454, #10457, #10482, #10506 | condizione ridondante × 13 |
| RHS=SPAN, soglia 6 | #10339 `SPAN <- (LENGTH<=120, LOCATION<=3, REL-L<=0) [RHS<=6]` | #10315, #10318 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10340 `SPAN <- (LENGTH<=40, LOCATION<=12, REL-L<=0) [RHS<=6]` | #10319, #10387 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=SPAN, soglia 6 | #10323 `SPAN <- (ERECTED<=0, LANES<=1.2, LOCATION<=12) [RHS<=6]` | #10320, #10322, #10342, #10352, #10361, #10409, #10442, #10486 | condizione ridondante × 8 |
| RHS=SPAN, soglia 6 | #10435 `SPAN <- (ERECTED<=5, ID<=1, LANES<=0.9, LOCATION<=2, T-OR-D<=12) [RHS<=6]` | #10321, #10335, #10370, #10421 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #10325 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=1) [RHS<=6]` | #10437, #10441, #10460, #10508 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #10458 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #10328, #10345, #10346, #10347, #10376, #10377, #10378, #10396, #10397, #10403, #10434, #10436, #10461, #10462, #10463, #10471, #10473, #10501 | condizione ridondante × 18 |
| RHS=SPAN, soglia 6 | #10367 `SPAN <- (ERECTED<=1, LOCATION<=5, PURPOSE<=3, REL-L<=0, RIVER<=12) [RHS<=6]` | #10332, #10360, #10382, #10383, #10392, #10418, #10477, #10483 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #10333 `SPAN <- (ERECTED<=4, LANES<=1.2, LOCATION<=3, MATERIAL<=2, REL-L<=12) [RHS<=6]` | #10343, #10351, #10369, #10389, #10393, #10406, #10440, #10485, #10491, #10492 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #10336 `SPAN <- (ERECTED<=12, LENGTH<=90, RIVER<=1) [RHS<=6]` | #10394, #10510, #10511 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10524 `SPAN <- (ERECTED<=9, LENGTH<=80) [RHS<=6]` | #10337, #10356, #10455 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #10427 `SPAN <- (LENGTH<=120, LOCATION<=1) [RHS<=6]` | #10338 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10522 `SPAN <- (ERECTED<=1, LENGTH<=120) [RHS<=6]` | #10341, #10349, #10401, #10449 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #10350 `SPAN <- (ERECTED<=4, LANES<=1.2, LOCATION<=7, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=6]` | #10407, #10408 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #10355 `SPAN <- (ERECTED<=12, ID<=1, LENGTH<=90) [RHS<=6]` | #10503 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10359 `SPAN <- (ERECTED<=2, ID<=1, LANES<=1.2, PURPOSE<=6, REL-L<=12, RIVER<=11) [RHS<=6]` | #10398, #10424, #10479 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10365 `SPAN <- (ERECTED<=0, RIVER<=11) [RHS<=6]` | #10415, #10466, #10474, #10490, #10493, #10520 | condizione ridondante × 6 |
| RHS=SPAN, soglia 6 | #10368 `SPAN <- (ERECTED<=3, LOCATION<=7, PURPOSE<=3, REL-L<=0, RIVER<=11) [RHS<=6]` | #10484, #10509 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10420 `SPAN <- (ERECTED<=4, LANES<=1.2, LOCATION<=3, T-OR-D<=12, TYPE<=5) [RHS<=6]` | #10371, #10494, #10526 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10523 `SPAN <- (ERECTED<=3, LENGTH<=90) [RHS<=6]` | #10372, #10468, #10495 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #10518 `SPAN <- (LENGTH<=120, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #10373, #10374, #10411, #10444 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #10379 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #10391, #10456, #10467 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #10390 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=12) [RHS<=6]` | #10504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10514 `SPAN <- (ERECTED<=12, LENGTH<=90, REL-L<=1, TYPE<=5) [RHS<=6]` | #10395, #10469, #10470 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #10404 `SPAN <- (ERECTED<=4, LANES<=1.2, LOCATION<=2, T-OR-D<=12) [RHS<=6]` | #10472, #10502 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10416 `SPAN <- (ERECTED<=12, ID<=1, LOCATION<=3, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=6]` | #10422, #10423, #10446, #10447 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #10432 `SPAN <- (ERECTED<=5, ID<=1, LANES<=0.9, LOCATION<=3, REL-L<=1) [RHS<=6]` | #10433, #10439 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #10443 `SPAN <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=12) [RHS<=6]` | #10448, #10521 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10481 `SPAN <- (LENGTH<=120, LOCATION<=2, RIVER<=12) [RHS<=6]` | #10512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10513 `SPAN <- (ID<=1, LENGTH<=120, LOCATION<=4) [RHS<=6]` | #10496 | condizione ridondante × 1 |
| RHS=SPAN, soglia 4 | #10535 `SPAN <- (ERECTED<=0, LENGTH<=120) [RHS<=4]` | #10528, #10533, #10534 | condizione ridondante × 3 |
| RHS=SPAN, soglia 0 | #10568 `SPAN <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=0]` | #10544, #10547, #10550, #10557, #10572, #10582, #10589, #10594, #10602, #10606, #10622, #10626, #10633, #10654, #10663, #10673, #10685, #10697, #10734, #10736, #10757, #10783, #10815, #10829, #10842, #10845, #10847, #10873, #10880, #10926 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #10561 `SPAN <- (ERECTED<=0, LENGTH<=120, RIVER<=11) [RHS<=0]` | #10545, #10552, #10571, #10581, #10588, #10592, #10611, #10624, #10631, #10637, #10659, #10669, #10687, #10717, #10739, #10758, #10806, #10825, #10836, #10846, #10872, #10879, #10901, #10930 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #10719 `SPAN <- (ERECTED<=1, LENGTH<=120, LOCATION<=3) [RHS<=0]` | #10546, #10556, #10570, #10579, #10583, #10590, #10596, #10618, #10625, #10632, #10640, #10643, #10660, #10672, #10694, #10749, #10761, #10807, #10826, #10840, #10852, #10877, #10917, #10924 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #10603 `SPAN <- (ERECTED<=0, ID<=1, LANES<=1.2, LOCATION<=8) [RHS<=0]` | #10560, #10577, #10578, #10730, #10731, #10882 | condizione ridondante × 6 |
| RHS=SPAN, soglia 0 | #10574 `SPAN <- (CLEAR-G<=12, ID<=1, LENGTH<=0, REL-L<=0, TYPE<=7) [RHS<=0]` | #10751 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10928 `SPAN <- (ID<=1, LENGTH<=0, LOCATION<=1) [RHS<=0]` | #10580, #10670, #10695, #10728, #10760, #10809, #10812, #10883, #10893 | condizione ridondante × 9 |
| RHS=SPAN, soglia 0 | #10585 `SPAN <- (CLEAR-G<=12, ID<=1, LENGTH<=120, LOCATION<=1, PURPOSE<=7) [RHS<=0]` | #10586, #10587, #10677, #10791, #10889, #10890, #10922 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=SPAN, soglia 0 | #10785 `SPAN <- (ERECTED<=2, LANES<=1.2, LOCATION<=1, TYPE<=7) [RHS<=0]` | #10591, #10644, #10691, #10753, #10764, #10786, #10787, #10858, #10859 | condizione ridondante × 9 |
| RHS=SPAN, soglia 0 | #10796 `SPAN <- (ERECTED<=2, ID<=1, LOCATION<=3, MATERIAL<=4, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #10642, #10714, #10729, #10940 | condizione ridondante × 4 |
| RHS=SPAN, soglia 0 | #10699 `SPAN <- (ERECTED<=2, LANES<=1.2, LOCATION<=1, MATERIAL<=2) [RHS<=0]` | #10645, #10647, #10648, #10653, #10692, #10856, #10870, #10874, #10925 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #10646 `SPAN <- (ERECTED<=2, LANES<=1.2, LOCATION<=2, MATERIAL<=4, PURPOSE<=6, T-OR-D<=12) [RHS<=0]` | #10690, #10744, #10798 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #10679 `SPAN <- (CLEAR-G<=12, ERECTED<=0, LENGTH<=120) [RHS<=0]` | #10657, #10666, #10705, #10735, #10756, #10805, #10816, #10830, #10841, #10857, #10896, #10929 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10851 `SPAN <- (ERECTED<=1, LANES<=1.2, LENGTH<=120) [RHS<=0]` | #10676, #10726, #10750, #10789, #10819, #10831, #10876, #10916 | condizione ridondante × 8 |
| RHS=SPAN, soglia 0 | #10867 `SPAN <- (ERECTED<=0, ID<=1, LANES<=1.2, LOCATION<=12, REL-L<=1) [RHS<=0]` | #10905, #10944 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10931 `SPAN <- (ERECTED<=2, LENGTH<=90, REL-L<=0, TYPE<=6) [RHS<=0]` | #10902 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10946 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #11137, #11148 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #10948 `REL-L <- (LENGTH<=60, LOCATION<=12, MATERIAL<=4, TYPE<=6) [RHS<=2]` | #11043 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11058 `REL-L <- (LENGTH<=110, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #10949, #10961, #10975, #10977 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #10950 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10951 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #10981, #11026, #11106 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #10953 `REL-L <- (ERECTED<=12, LOCATION<=11, MATERIAL<=4, PURPOSE<=6, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #10954 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10956 `REL-L <- (ID<=1, LENGTH<=120, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #11158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10957 `REL-L <- (ID<=1, LENGTH<=30, RIVER<=11) [RHS<=2]` | #11232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10958 `REL-L <- (LENGTH<=0, LOCATION<=12, TYPE<=7) [RHS<=2]` | #11070 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10959 `REL-L <- (LENGTH<=30, LOCATION<=12, TYPE<=5) [RHS<=2]` | #10974, #10978, #10979 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #10960 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #11071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10963 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #10965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10966 `REL-L <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=70, RIVER<=11) [RHS<=2]` | #11152 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10967 `REL-L <- (ERECTED<=7, LENGTH<=70, RIVER<=11) [RHS<=2]` | #11080, #11081, #11088, #11091, #11103, #11110, #11122, #11154, #11155, #11163 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #10968 `REL-L <- (ERECTED<=12, LENGTH<=0, RIVER<=11) [RHS<=2]` | #11089, #11123 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #10969 `REL-L <- (ERECTED<=5, LENGTH<=120, RIVER<=11) [RHS<=2]` | #11025, #11213 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #10970 `REL-L <- (ID<=2, LENGTH<=40, RIVER<=11, SPAN<=5, TYPE<=7) [RHS<=2]` | #11147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11068 `REL-L <- (ID<=1, LENGTH<=120, TYPE<=4) [RHS<=2]` | #10971 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10976 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #10973, #11044 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11225 `REL-L <- (ERECTED<=12, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #10980, #11005, #11111, #11132, #11166, #11183, #11184, #11218 | condizione ridondante × 8 |
| RHS=REL-L, soglia 2 | #11096 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #10983, #11107, #11117, #11129 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #10985 `REL-L <- (LENGTH<=10, MATERIAL<=4, SPAN<=5, TYPE<=7) [RHS<=2]` | #10986, #11028, #11118, #11211 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #10987 `REL-L <- (ERECTED<=8, ID<=1, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11173 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10988 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=12, T-OR-D<=12, TYPE<=7) [RHS<=2]` | #10992, #11203 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11149 `REL-L <- (LENGTH<=70, LOCATION<=12, MATERIAL<=4, SPAN<=5) [RHS<=2]` | #10989, #11159 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #10994 `REL-L <- (ERECTED<=8, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11175 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10995 `REL-L <- (LENGTH<=20, PURPOSE<=7, RIVER<=11, T-OR-D<=12, TYPE<=7) [RHS<=2]` | #10996, #11051, #11052 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #11143 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, RIVER<=11) [RHS<=2]` | #10997 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10998 `REL-L <- (ID<=2, LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #11099 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11000 `REL-L <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #11036, #11102, #11115 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11002 `REL-L <- (ERECTED<=12, ID<=1, LANES<=1.2, LENGTH<=120, LOCATION<=12) [RHS<=2]` | #11198, #11209 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11018 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=11, SPAN<=12) [RHS<=2]` | #11003, #11023, #11074, #11222 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #11090 `REL-L <- (ERECTED<=5, LENGTH<=120, LOCATION<=6) [RHS<=2]` | #11006, #11017, #11083, #11092, #11094, #11095, #11124, #11125, #11144, #11161, #11162, #11217, #11224 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=REL-L, soglia 2 | #11007 `REL-L <- (LENGTH<=10, MATERIAL<=2, SPAN<=5) [RHS<=2]` | #11073 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11156 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #11008 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11010 `REL-L <- (ID<=1, LANES<=1.2, LOCATION<=10, SPAN<=12, TYPE<=4) [RHS<=2]` | #11039, #11176 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11012 `REL-L <- (LENGTH<=70, MATERIAL<=4, RIVER<=11, TYPE<=5) [RHS<=2]` | #11215 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11013 `REL-L <- (LENGTH<=110, MATERIAL<=4, RIVER<=11, TYPE<=4) [RHS<=2]` | #11016, #11168 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11022 `REL-L <- (ERECTED<=0, PURPOSE<=6, RIVER<=11) [RHS<=2]` | #11014, #11097 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11140 `REL-L <- (LENGTH<=30, LOCATION<=12, MATERIAL<=4) [RHS<=2]` | #11015 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11214 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=12, SPAN<=12) [RHS<=2]` | #11019, #11182 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11126 `REL-L <- (ERECTED<=12, LENGTH<=120, TYPE<=4) [RHS<=2]` | #11021, #11145, #11167 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11032 `REL-L <- (ID<=2, LENGTH<=40, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=2]` | #11098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11035 `REL-L <- (LANES<=1.2, LENGTH<=120, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #11241 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11113 `REL-L <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=12, RIVER<=11) [RHS<=2]` | #11038, #11049, #11201 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11133 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #11040, #11041, #11042 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11048 `REL-L <- (ERECTED<=0, ID<=1, LOCATION<=12) [RHS<=2]` | #11199 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11054 `REL-L <- (ERECTED<=5, LENGTH<=120, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #11189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11134 `REL-L <- (LANES<=1.2, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #11055 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11078 `REL-L <- (LENGTH<=10, MATERIAL<=2, PURPOSE<=7) [RHS<=2]` | #11056, #11057, #11207, #11208 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #11059 `REL-L <- (ID<=1, LANES<=1.2, LOCATION<=4, MATERIAL<=4, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11063 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=7, T-OR-D<=12) [RHS<=2]` | #11116 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11127 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=110, LOCATION<=12) [RHS<=2]` | #11065 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11237 `REL-L <- (LENGTH<=30, LOCATION<=12, PURPOSE<=6) [RHS<=2]` | #11066, #11186 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11165 `REL-L <- (LENGTH<=70, MATERIAL<=4, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #11072, #11195 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #11138 `REL-L <- (ERECTED<=12, RIVER<=11, SPAN<=12, TYPE<=4) [RHS<=2]` | #11079 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11223 `REL-L <- (LANES<=1.2, LOCATION<=6, MATERIAL<=4, SPAN<=12, TYPE<=4) [RHS<=2]` | #11084, #11190 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11093 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=120, RIVER<=11, SPAN<=5) [RHS<=2]` | #11150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11105 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=11, SPAN<=12) [RHS<=2]` | #11227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11109 `REL-L <- (CLEAR-G<=12, LANES<=1.2, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11130 `REL-L <- (CLEAR-G<=12, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #11112, #11131 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11119 `REL-L <- (LANES<=1.2, LOCATION<=0, MATERIAL<=4) [RHS<=2]` | #11221 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11141 `REL-L <- (LENGTH<=70, LOCATION<=4, MATERIAL<=4) [RHS<=2]` | #11139, #11177 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11170 `REL-L <- (LENGTH<=10, MATERIAL<=4, RIVER<=11) [RHS<=2]` | #11153 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11192 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=12) [RHS<=2]` | #11160, #11164, #11228 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11210 `REL-L <- (ERECTED<=8, PURPOSE<=6, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11171 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11172 `REL-L <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=20, TYPE<=7) [RHS<=2]` | #11236 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11188 `REL-L <- (ERECTED<=12, LOCATION<=12, SPAN<=12, TYPE<=4) [RHS<=2]` | #11180 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11194 `REL-L <- (LANES<=1.2, LENGTH<=70, MATERIAL<=4, RIVER<=11) [RHS<=2]` | #11185 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11191 `REL-L <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #11187 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11235 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #11197 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11202 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=110, RIVER<=11) [RHS<=2]` | #11230 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11255 `REL-L <- (LENGTH<=10, LOCATION<=7, TYPE<=4) [RHS<=1]` | #11245, #11246, #11258, #11296, #11313, #11337, #11340, #11342, #11402, #11418, #11430, #11431, #11432, #11439, #11440, #11533, #11549, #11564, #11565, #11605, #11644, #11688, #11690 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11247 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11405, #11433, #11608 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #11329 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #11248, #11321, #11322, #11381, #11382 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #11359 `REL-L <- (ERECTED<=5, ID<=1, LOCATION<=6, PURPOSE<=5, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11249, #11361, #11408, #11463 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11499 `REL-L <- (ERECTED<=3, LENGTH<=30, TYPE<=5) [RHS<=1]` | #11250, #11251, #11252, #11263, #11265, #11266, #11267, #11268, #11269, #11270, #11271, #11273, #11274, #11297, #11298, #11299, #11300, #11301, #11302, #11303, #11304, #11315, #11328, #11345, #11346, #11348, #11352, #11353, #11354, #11355, #11356, #11357, #11358, #11360, #11362, #11368, #11386, #11403, #11407, #11420, #11422, #11441, #11455, #11507, #11509, #11532, #11538, #11551, #11559, #11562, #11566, #11567, #11572, #11574, #11576, #11591, #11598, #11599, #11613, #11616, #11618, #11620, #11622, #11624, #11626, #11670, #11686, #11708 | condizione ridondante × 68 |
| RHS=REL-L, soglia 1 | #11316 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=11, SPAN<=12, TYPE<=5) [RHS<=1]` | #11253, #11410, #11427, #11444, #11484, #11518 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=REL-L, soglia 1 | #11705 `REL-L <- (ID<=1, LENGTH<=20, LOCATION<=2) [RHS<=1]` | #11254 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11256 `REL-L <- (LENGTH<=0, LOCATION<=12, TYPE<=4) [RHS<=1]` | #11282, #11312, #11338, #11341, #11419, #11550 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11257 `REL-L <- (LENGTH<=0, LOCATION<=10, TYPE<=5) [RHS<=1]` | #11260, #11294, #11689, #11691, #11694, #11700 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11259 `REL-L <- (LENGTH<=120, LOCATION<=0, TYPE<=4) [RHS<=1]` | #11314, #11339, #11693 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #11525 `REL-L <- (LENGTH<=0, LOCATION<=2, MATERIAL<=2) [RHS<=1]` | #11261, #11367, #11426, #11692, #11712 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #11278 `REL-L <- (ERECTED<=12, LOCATION<=1, MATERIAL<=4, TYPE<=4) [RHS<=1]` | #11306, #11570 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11481 `REL-L <- (LENGTH<=10, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=1]` | #11281, #11308, #11681 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 1 | #11283 `REL-L <- (CLEAR-G<=12, ERECTED<=0, LANES<=1.2, TYPE<=4) [RHS<=1]` | #11582, #11646 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11482 `REL-L <- (LANES<=1.2, LENGTH<=10, RIVER<=11, TYPE<=5) [RHS<=1]` | #11284, #11330, #11331, #11363, #11364, #11365, #11706, #11711, #11713 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11325 `REL-L <- (CLEAR-G<=12, ERECTED<=5, LANES<=1.2, LOCATION<=1) [RHS<=1]` | #11287, #11496, #11650 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #11288 `REL-L <- (ERECTED<=4, ID<=1, LOCATION<=4, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11392, #11436, #11437, #11513, #11606 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #11289 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=6, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11395, #11470, #11519, #11569, #11651, #11658, #11659, #11660 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 1 | #11290 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=2, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11379, #11414, #11438, #11514, #11610 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11698 `REL-L <- (LENGTH<=10, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=1]` | #11292, #11293, #11679, #11680, #11699 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11464 `REL-L <- (ERECTED<=3, LANES<=1.2, LOCATION<=1) [RHS<=1]` | #11324, #11434, #11530 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #11552 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=1]` | #11333, #11334, #11401, #11553, #11555, #11663, #11664 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11631 `REL-L <- (ERECTED<=12, LOCATION<=1, SPAN<=12, TYPE<=4) [RHS<=1]` | #11378, #11611 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11561 `REL-L <- (ERECTED<=3, LANES<=1.2, LENGTH<=90, TYPE<=4) [RHS<=1]` | #11390, #11409, #11421, #11424, #11453, #11456, #11506, #11508, #11510, #11537, #11542, #11558, #11563, #11571, #11573, #11575, #11577, #11602, #11614, #11617, #11621, #11623, #11625, #11627, #11671, #11707, #11709 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11416 `REL-L <- (ID<=1, LENGTH<=10, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11450 `REL-L <- (ID<=1, LANES<=1.2, LOCATION<=1, TYPE<=4) [RHS<=1]` | #11695 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11531 `REL-L <- (LENGTH<=0, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=1]` | #11459, #11593 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11639 `REL-L <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LANES<=1.2, LOCATION<=1) [RHS<=1]` | #11471 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11483 `REL-L <- (ERECTED<=0, ID<=1, RIVER<=12, TYPE<=5) [RHS<=1]` | #11597 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11609 `REL-L <- (ERECTED<=1, ID<=1, LANES<=1.2, LOCATION<=12, T-OR-D<=12) [RHS<=1]` | #11486, #11517, #11656 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11652 `REL-L <- (ERECTED<=12, ID<=1, LOCATION<=4, SPAN<=5, TYPE<=4) [RHS<=1]` | #11487 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11489 `REL-L <- (ID<=1, LENGTH<=120, PURPOSE<=6, T-OR-D<=12, TYPE<=4) [RHS<=1]` | #11490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11641 `REL-L <- (ERECTED<=5, LOCATION<=1, TYPE<=5) [RHS<=1]` | #11588, #11590, #11596, #11642, #11677 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #12229 `REL-L <- (ID<=1, LENGTH<=40, LOCATION<=4, TYPE<=5) [RHS<=0]` | #11717, #11775, #11789, #11831, #11857, #11904, #11906, #11973, #11974, #11975, #11976, #12026, #12081, #12103, #12142, #12143, #12165, #12227, #12379, #12448, #12449, #12488 | condizione ridondante × 22 |
| RHS=REL-L, soglia 0 | #11733 `REL-L <- (LENGTH<=120, LOCATION<=0, TYPE<=3) [RHS<=0]` | #11718, #11719, #11725, #11734, #11735, #11736, #11782, #11814, #11861, #11862, #11863, #11864, #11959, #11968, #12010, #12027, #12028, #12188, #12189, #12206, #12361, #12435, #12549, #12553 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 0 | #11825 `REL-L <- (ERECTED<=12, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #11720, #11721, #11723, #11726, #11727, #11728, #11743, #11744, #11746, #11747, #11763, #11774, #11788, #11792, #11793, #11794, #11795, #11796, #11797, #11798, #11799, #11802, #11803, #11809, #11810, #11811, #11812, #11827, #11828, #11829, #11839, #11855, #11856, #11858, #11859, #11860, #11870, #11878, #11879, #11880, #11881, #11883, #11884, #11885, #11891, #11892, #11893, #11909, #11910, #11912, #11913, #11963, #11990, #11991, #11992, #11993, #11994, #11995, #11996, #12006, #12007, #12008, #12009, #12018, #12019, #12034, #12035, #12036, #12037, #12038, #12039, #12062, #12065, #12072, #12073, #12097, #12099, #12105, #12167, #12177, #12180, #12181, #12182, #12184, #12185, #12195, #12208, #12218, #12219, #12228, #12231, #12249, #12250, #12251, #12255, #12256, #12257, #12267, #12268, #12289, #12290, #12291, #12294, #12295, #12296, #12297, #12298, #12300, #12301, #12302, #12353, #12368, #12369, #12380, #12381, #12382, #12392, #12393, #12395, #12396, #12397, #12399, #12400, #12401, #12405, #12439, #12440, #12441, #12442, #12443, #12460, #12461, #12462, #12463, #12489, #12490, #12491, #12492, #12493, #12494, #12495, #12510, #12511, #12512, #12539, #12540, #12541, #12544, #12545 | condizione ridondante × 130; a parità di distanza, si tiene la prima nell'ordine del file × 19 |
| RHS=REL-L, soglia 0 | #12050 `REL-L <- (ERECTED<=12, LENGTH<=0, LOCATION<=2) [RHS<=0]` | #11737, #12012, #12032, #12051, #12246, #12304, #12306, #12529 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #11738 `REL-L <- (ERECTED<=7, ID<=1, LANES<=1.2, LOCATION<=2, MATERIAL<=2, T-OR-D<=12) [RHS<=0]` | #11742, #11777, #11806, #11807, #12044, #12045, #12116, #12150, #12151, #12212, #12307 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #11741 `REL-L <- (ERECTED<=7, ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=4, T-OR-D<=12) [RHS<=0]` | #11776, #11783, #12197, #12339 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #11748 `REL-L <- (ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #12276, #12525 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #11769 `REL-L <- (LENGTH<=10, RIVER<=11, SPAN<=3, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #11920, #11988, #12293 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #11778 `REL-L <- (ERECTED<=3, ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=4) [RHS<=0]` | #12198, #12213, #12486, #12530 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #11781 `REL-L <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=0, TYPE<=5) [RHS<=0]` | #11813 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #12548 `REL-L <- (LANES<=1.2, LENGTH<=20, LOCATION<=4, TYPE<=4) [RHS<=0]` | #11790, #11830, #11853, #11854, #11921, #11983, #11984, #11985, #11999, #12000, #12183, #12310, #12329, #12330, #12377, #12385, #12386, #12387, #12388, #12412, #12432, #12434, #12436, #12437, #12534, #12535, #12550, #12551 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #12052 `REL-L <- (ERECTED<=7, LENGTH<=10, LOCATION<=2) [RHS<=0]` | #11816, #11818, #11819, #11820, #11821, #11838, #11977, #12031, #12064, #12164, #12245, #12247, #12248, #12303, #12357, #12404 | condizione ridondante × 16 |
| RHS=REL-L, soglia 0 | #12374 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=10, LOCATION<=12, TYPE<=5) [RHS<=0]` | #11822, #11946, #11982, #12536 | condizione ridondante × 4 |
| RHS=REL-L, soglia 0 | #12016 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=120, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #11875, #11876, #12017, #12024, #12144, #12360, #12459 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #11905 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=10, LOCATION<=12, TYPE<=5) [RHS<=0]` | #11987 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #11958 `REL-L <- (LANES<=1.2, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #11981, #12328, #12383, #12516, #12552 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #12013 `REL-L <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=70, LOCATION<=1) [RHS<=0]` | #12230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #12057 `REL-L <- (ID<=1, LENGTH<=120, LOCATION<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #12059, #12089, #12091, #12284, #12343, #12344 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #12417 `REL-L <- (ERECTED<=0, ID<=1, MATERIAL<=4, SPAN<=12, TYPE<=4) [RHS<=0]` | #12074, #12418 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #12075 `REL-L <- (LANES<=1.2, LENGTH<=0, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #12376, #12378, #12384, #12433 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #12277 `REL-L <- (ERECTED<=12, LOCATION<=1, MATERIAL<=4, SPAN<=5, TYPE<=4) [RHS<=0]` | #12119 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #12438 `REL-L <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=4) [RHS<=0]` | #12309, #12484 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #12532 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #12342, #12533 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #12375 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, LOCATION<=2, TYPE<=4) [RHS<=0]` | #12482 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #12559 `TYPE <- (T-OR-D<=12) [RHS<=8]` | #12562, #12575 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #12570 `TYPE <- (CLEAR-G<=12, ID<=1, LOCATION<=2) [RHS<=8]` | #12567 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12923 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, LOCATION<=4, PURPOSE<=6) [RHS<=7]` | #12576, #12625, #12641, #12783, #12865, #12940 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=TYPE, soglia 7 | #12579 `TYPE <- (ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #12577, #12612, #12622, #12824 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #12840 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=7]` | #12578, #12671, #12730, #12909, #12921, #12939 | condizione ridondante × 6 |
| RHS=TYPE, soglia 7 | #12950 `TYPE <- (LANES<=1.2, LENGTH<=70, MATERIAL<=4, RIVER<=11) [RHS<=7]` | #12580, #12629, #12964 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12581 `TYPE <- (ID<=1, LENGTH<=120, RIVER<=11, SPAN<=5) [RHS<=7]` | #12804 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12731 `TYPE <- (LANES<=0.9, LENGTH<=120, MATERIAL<=4, REL-L<=0, SPAN<=5) [RHS<=7]` | #12582, #12647, #12695, #12704, #12729, #12795, #12900, #12977 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=TYPE, soglia 7 | #12682 `TYPE <- (LENGTH<=100, LOCATION<=11, PURPOSE<=6, REL-L<=0) [RHS<=7]` | #12584, #12610, #12611, #12630, #12640, #12715, #12756, #12758, #12787, #12812, #12814, #12864, #12877, #12878, #12941, #12945, #12951, #12952, #12991 | condizione ridondante × 18; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #12680 `TYPE <- (LENGTH<=120, LOCATION<=1, PURPOSE<=7, REL-L<=0) [RHS<=7]` | #12585, #12596, #12599, #12798, #12816, #13017 | condizione ridondante × 6 |
| RHS=TYPE, soglia 7 | #12594 `TYPE <- (ERECTED<=6, LENGTH<=80, RIVER<=11) [RHS<=7]` | #12586, #12707, #12973, #12974, #13015 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12587 `TYPE <- (ERECTED<=12, LENGTH<=30, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #12606, #12637, #12656, #12659, #12714, #12738, #12744, #12757, #12767, #12768, #12799, #12801, #12842, #12845, #12846, #12847, #12849, #12857, #12858, #12872, #12927, #12929, #13000, #13007, #13010 | a parità di distanza, si tiene la prima nell'ordine del file × 13; condizione ridondante × 12 |
| RHS=TYPE, soglia 7 | #12595 `TYPE <- (ERECTED<=11, LENGTH<=70, RIVER<=11) [RHS<=7]` | #12590, #12896, #12949 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12592 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=2) [RHS<=7]` | #12634 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12593 `TYPE <- (CLEAR-G<=12, LENGTH<=30, LOCATION<=8) [RHS<=7]` | #12696, #12782, #12920 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12838 `TYPE <- (LENGTH<=30, LOCATION<=12, MATERIAL<=2) [RHS<=7]` | #12597, #12683, #12694, #12764, #12932 | condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #12598 `TYPE <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=1, PURPOSE<=6, REL-L<=1) [RHS<=7]` | #13022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12600 `TYPE <- (CLEAR-G<=12, LENGTH<=100, LOCATION<=7, PURPOSE<=7, REL-L<=0) [RHS<=7]` | #12614, #12692, #12817 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12837 `TYPE <- (LENGTH<=70, LOCATION<=10, MATERIAL<=2) [RHS<=7]` | #12601, #12718, #12933 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12755 `TYPE <- (LANES<=1.2, LENGTH<=120, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #12603 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12607 `TYPE <- (ERECTED<=4, LENGTH<=120, PURPOSE<=7, RIVER<=11) [RHS<=7]` | #12627, #12705, #12706, #12716, #12721, #12727, #12889, #12894, #12993, #13020, #13025 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #12697 `TYPE <- (LANES<=1.2, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #12608, #12794, #12861, #12961 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #13002 `TYPE <- (LENGTH<=100, MATERIAL<=2, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=7]` | #12609 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12712 `TYPE <- (ERECTED<=4, LENGTH<=120, RIVER<=11, SPAN<=5) [RHS<=7]` | #12613, #12948 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12699 `TYPE <- (LANES<=1.2, LENGTH<=70, LOCATION<=12, MATERIAL<=4) [RHS<=7]` | #12615, #12618, #12673, #12674, #12907, #12943 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=TYPE, soglia 7 | #12643 `TYPE <- (ERECTED<=7, LOCATION<=1, REL-L<=0, SPAN<=5) [RHS<=7]` | #12616, #12645, #12710 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12617 `TYPE <- (CLEAR-G<=12, LENGTH<=40, REL-L<=0, RIVER<=11) [RHS<=7]` | #12633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12691 `TYPE <- (ID<=1, LENGTH<=40, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #12619, #12623, #12670, #12735, #12854, #12881, #12882, #12959, #12960, #12988 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #12989 `TYPE <- (LENGTH<=100, LOCATION<=12, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #12620, #12944 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12652 `TYPE <- (LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=7]` | #12621, #12681, #12946, #12992 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #12677 `TYPE <- (ERECTED<=12, LANES<=1.2, LENGTH<=120, RIVER<=11, SPAN<=5) [RHS<=7]` | #12624, #12722, #12850, #13019 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12626 `TYPE <- (ERECTED<=0, LANES<=0.9, RIVER<=11) [RHS<=7]` | #12741, #12763, #12797, #12892, #12905, #12935 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #12936 `TYPE <- (LENGTH<=100, LOCATION<=12, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #12628, #12672, #12723, #12965 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #12635 `TYPE <- (CLEAR-G<=12, LENGTH<=90, LOCATION<=11, REL-L<=0) [RHS<=7]` | #12675, #12685, #12828, #12829 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #12644 `TYPE <- (CLEAR-G<=12, ERECTED<=0, LANES<=1.2, RIVER<=11) [RHS<=7]` | #12648 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12646 `TYPE <- (LOCATION<=0, REL-L<=0, SPAN<=5, T-OR-D<=12) [RHS<=7]` | #13004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12649 `TYPE <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, RIVER<=11) [RHS<=7]` | #12734 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12650 `TYPE <- (LENGTH<=100, MATERIAL<=2, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #12651, #12736, #12737, #12884 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #12963 `TYPE <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=7]` | #12653, #12883, #12925 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12667 `TYPE <- (ERECTED<=7, LENGTH<=120, LOCATION<=11, REL-L<=0) [RHS<=7]` | #12654, #12655, #12739, #12765, #12771, #12898, #12915 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #12806 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=10, SPAN<=3) [RHS<=7]` | #12663, #12862 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12807 `TYPE <- (CLEAR-G<=12, LENGTH<=30, LOCATION<=12, SPAN<=5) [RHS<=7]` | #12664, #12733, #12901 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #12666 `TYPE <- (ERECTED<=11, LENGTH<=120, LOCATION<=4, REL-L<=0) [RHS<=7]` | #12668, #12669, #12740, #12745, #12769, #12770, #12859, #12997, #13030 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #12809 `TYPE <- (LENGTH<=120, LOCATION<=0, REL-L<=0) [RHS<=7]` | #12679, #12700, #12724, #12839, #12937, #12938, #12942, #12984, #12985 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12810 `TYPE <- (LENGTH<=90, LOCATION<=1, REL-L<=0) [RHS<=7]` | #12687 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12688 `TYPE <- (CLEAR-G<=12, LENGTH<=100, LOCATION<=4, PURPOSE<=6) [RHS<=7]` | #12813, #12924 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12689 `TYPE <- (CLEAR-G<=12, LENGTH<=110, LOCATION<=1, PURPOSE<=6) [RHS<=7]` | #12863, #12990 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12693 `TYPE <- (LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=7]` | #12747 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12698 `TYPE <- (LENGTH<=100, PURPOSE<=6, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=7]` | #12702, #12957, #12979 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12919 `TYPE <- (LENGTH<=0, MATERIAL<=2, RIVER<=11) [RHS<=7]` | #12701, #12956 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12719 `TYPE <- (ID<=1, LENGTH<=100, LOCATION<=12, MATERIAL<=4) [RHS<=7]` | #12708, #12711, #12746, #12793, #12823, #13024 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #12728 `TYPE <- (ID<=1, LENGTH<=20, MATERIAL<=2) [RHS<=7]` | #12709 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12717 `TYPE <- (ID<=1, LENGTH<=120, LOCATION<=4, MATERIAL<=4) [RHS<=7]` | #12732, #12792, #12822, #12987 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #12720 `TYPE <- (ERECTED<=5, LANES<=1.2, LENGTH<=120, REL-L<=12, SPAN<=5) [RHS<=7]` | #12805 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12868 `TYPE <- (ERECTED<=11, LENGTH<=100, REL-L<=0, SPAN<=5) [RHS<=7]` | #12726, #12785, #12786, #13011, #13012 | condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #12908 `TYPE <- (CLEAR-G<=12, LENGTH<=30, LOCATION<=12, MATERIAL<=4) [RHS<=7]` | #12742, #13027 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12748 `TYPE <- (CLEAR-G<=12, ERECTED<=8, LENGTH<=120, LOCATION<=2) [RHS<=7]` | #12749, #12753, #12966, #12968, #12969 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #12750 `TYPE <- (CLEAR-G<=12, ERECTED<=7, LENGTH<=120, LOCATION<=11) [RHS<=7]` | #12820 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12751 `TYPE <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=100, LOCATION<=11) [RHS<=7]` | #12821 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12752 `TYPE <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=40, LOCATION<=12) [RHS<=7]` | #12802, #12902 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12754 `TYPE <- (CLEAR-G<=12, ERECTED<=6, LENGTH<=120, LOCATION<=12) [RHS<=7]` | #12930 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12759 `TYPE <- (ERECTED<=6, ID<=1, LENGTH<=120, RIVER<=11) [RHS<=7]` | #12826, #12870, #12871, #12885, #12958, #12981 | condizione ridondante × 6 |
| RHS=TYPE, soglia 7 | #12761 `TYPE <- (ID<=1, LANES<=1.2, LENGTH<=100, MATERIAL<=2) [RHS<=7]` | #12922, #13026 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #12762 `TYPE <- (ERECTED<=6, LANES<=1.2, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #12914 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12774 `TYPE <- (ERECTED<=11, LENGTH<=80, LOCATION<=5) [RHS<=7]` | #12776, #12777, #12897, #12899, #12904 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #12775 `TYPE <- (ERECTED<=10, LENGTH<=80, LOCATION<=7) [RHS<=7]` | #12903, #12975 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12917 `TYPE <- (CLEAR-G<=12, LENGTH<=100, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=7]` | #12778, #12978 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #13018 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, LOCATION<=12) [RHS<=7]` | #12784, #12855, #12866 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #12815 `TYPE <- (LANES<=1.2, LOCATION<=0, MATERIAL<=2) [RHS<=7]` | #12788 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12852 `TYPE <- (ERECTED<=7, ID<=1, LENGTH<=100, MATERIAL<=2) [RHS<=7]` | #12790, #12818, #12819, #12831, #12971 | condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #12791 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #12879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12811 `TYPE <- (LENGTH<=0, LOCATION<=1, REL-L<=12) [RHS<=7]` | #12832 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12827 `TYPE <- (ERECTED<=0, ID<=1, PURPOSE<=6) [RHS<=7]` | #12962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12835 `TYPE <- (ERECTED<=6, ID<=1, LENGTH<=100, REL-L<=12) [RHS<=7]` | #12869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12844 `TYPE <- (ERECTED<=12, LENGTH<=100, LOCATION<=11, PURPOSE<=6) [RHS<=7]` | #12888, #12895, #12982, #13001, #13009 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12890 `TYPE <- (ERECTED<=11, LENGTH<=100, MATERIAL<=4, RIVER<=11) [RHS<=7]` | #12893, #12998 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12891 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=7]` | #12910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12916 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, LOCATION<=12, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #12934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12955 `TYPE <- (ID<=1, LENGTH<=90, MATERIAL<=4, RIVER<=11) [RHS<=7]` | #12970 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13294 `TYPE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=100, REL-L<=1, RIVER<=1) [RHS<=6]` | #13031, #13117, #13340, #13351, #13352, #13401, #13567, #13596 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13379 `TYPE <- (ERECTED<=6, ID<=1, LENGTH<=60, REL-L<=1) [RHS<=6]` | #13032, #13036, #13189, #13193, #13303, #13345, #13615 | condizione ridondante × 7 |
| RHS=TYPE, soglia 6 | #13033 `TYPE <- (CLEAR-G<=12, ERECTED<=12, LOCATION<=0, SPAN<=12) [RHS<=6]` | #13219, #13285, #13287, #13446, #13526 | condizione ridondante × 5 |
| RHS=TYPE, soglia 6 | #13115 `TYPE <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=3, REL-L<=0) [RHS<=6]` | #13034, #13121, #13284, #13324, #13373, #13494, #13495, #13496, #13515, #13546 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #13288 `TYPE <- (ERECTED<=12, LENGTH<=80, LOCATION<=2) [RHS<=6]` | #13039, #13056, #13136, #13139, #13144, #13236, #13259, #13291, #13331, #13424, #13457, #13474, #13528, #13586 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13337 `TYPE <- (ERECTED<=12, LANES<=1.2, LENGTH<=20, LOCATION<=12) [RHS<=6]` | #13040, #13133, #13308, #13434, #13467, #13477, #13538, #13590 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13430 `TYPE <- (CLEAR-G<=12, ERECTED<=6, LENGTH<=60, LOCATION<=12, T-OR-D<=12) [RHS<=6]` | #13041 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13641 `TYPE <- (ID<=1, LENGTH<=110, LOCATION<=4, SPAN<=5) [RHS<=6]` | #13042, #13070, #13132, #13234, #13338, #13339, #13356, #13440, #13506, #13568, #13604 | condizione ridondante × 11 |
| RHS=TYPE, soglia 6 | #13527 `TYPE <- (LANES<=1.2, LENGTH<=70, LOCATION<=4, MATERIAL<=4, T-OR-D<=12) [RHS<=6]` | #13043, #13106, #13192, #13254, #13295, #13355, #13402, #13625 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #13044 `TYPE <- (ID<=2, LANES<=1.2, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #13091, #13150, #13151, #13196, #13375, #13483 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #13046 `TYPE <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=100, MATERIAL<=2, RIVER<=12, SPAN<=5) [RHS<=6]` | #13250, #13316, #13449 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #13500 `TYPE <- (LANES<=0.9, LENGTH<=120, LOCATION<=1, REL-L<=0) [RHS<=6]` | #13047, #13080, #13186, #13412, #13484, #13548, #13632 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13553 `TYPE <- (LENGTH<=70, LOCATION<=4, PURPOSE<=6, REL-L<=0, SPAN<=5) [RHS<=6]` | #13048, #13122, #13148, #13191 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #13232 `TYPE <- (ID<=1, LENGTH<=0, MATERIAL<=2) [RHS<=6]` | #13049, #13088, #13093, #13094, #13159, #13209, #13217, #13239, #13301, #13313, #13346, #13353, #13365, #13421, #13510, #13550, #13552, #13560, #13599, #13638 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13050 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=4, PURPOSE<=6, T-OR-D<=12) [RHS<=6]` | #13065 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13423 `TYPE <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=70, LOCATION<=6, T-OR-D<=12) [RHS<=6]` | #13052 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13509 `TYPE <- (ID<=1, LOCATION<=0, SPAN<=12) [RHS<=6]` | #13053, #13095, #13216, #13302 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #13627 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, LOCATION<=2) [RHS<=6]` | #13054, #13498 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13061 `TYPE <- (ERECTED<=11, LENGTH<=20, RIVER<=11) [RHS<=6]` | #13055, #13137, #13141, #13153, #13157, #13190, #13237, #13262, #13266, #13269, #13290, #13329, #13334, #13405, #13455, #13473, #13479, #13536, #13588, #13610 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13057 `TYPE <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=2) [RHS<=6]` | #13066, #13520 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13058 `TYPE <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=3) [RHS<=6]` | #13114, #13392, #13519, #13628 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #13059 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=1) [RHS<=6]` | #13152, #13367 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13062 `TYPE <- (LANES<=1.2, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #13172, #13233, #13607 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13067 `TYPE <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=6]` | #13069, #13083, #13118, #13147, #13247, #13611 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #13079 `TYPE <- (ERECTED<=12, LENGTH<=20, PURPOSE<=6, RIVER<=11) [RHS<=6]` | #13073, #13077, #13149, #13155, #13163, #13164, #13165, #13167, #13168, #13170, #13188, #13235, #13240, #13242, #13265, #13268, #13280, #13325, #13326, #13335, #13354, #13384, #13385, #13386, #13439, #13461, #13470, #13472, #13493, #13537, #13589, #13593, #13614 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=TYPE, soglia 6 | #13253 `TYPE <- (LANES<=1.2, LENGTH<=110, LOCATION<=4, MATERIAL<=2, REL-L<=1) [RHS<=6]` | #13075, #13089, #13090, #13105, #13110, #13183 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=TYPE, soglia 6 | #13081 `TYPE <- (LANES<=1.2, LENGTH<=110, LOCATION<=2, MATERIAL<=4, PURPOSE<=6) [RHS<=6]` | #13187, #13252, #13441 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #13562 `TYPE <- (ERECTED<=1, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #13082, #13086, #13178, #13179, #13185, #13311, #13391, #13413 | condizione ridondante × 8 |
| RHS=TYPE, soglia 6 | #13084 `TYPE <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LANES<=1.2, LENGTH<=120, RIVER<=11) [RHS<=6]` | #13184, #13400, #13621 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13087 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #13176 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13363 `TYPE <- (CLEAR-G<=12, ID<=1, LENGTH<=120, LOCATION<=1) [RHS<=6]` | #13092, #13248, #13296, #13360, #13393, #13399, #13422, #13535, #13561, #13642, #13643 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 6 | #13107 `TYPE <- (LANES<=0.9, LENGTH<=100, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=6]` | #13096, #13097, #13098, #13134, #13214, #13255, #13271, #13341, #13459, #13503, #13547, #13626 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #13099 `TYPE <- (ERECTED<=0, ID<=1, PURPOSE<=6, RIVER<=11) [RHS<=6]` | #13198, #13342, #13544 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13347 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=2, SPAN<=5) [RHS<=6]` | #13100, #13395, #13497, #13517 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #13174 `TYPE <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=11, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #13108, #13368, #13432 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #13109 `TYPE <- (ID<=1, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #13244, #13390, #13534, #13570 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #13289 `TYPE <- (ERECTED<=11, LENGTH<=10, LOCATION<=12) [RHS<=6]` | #13125, #13138, #13142, #13154, #13158, #13199, #13238, #13263, #13267, #13279, #13327, #13332, #13372, #13454, #13469, #13478, #13529, #13559, #13609 | condizione ridondante × 19 |
| RHS=TYPE, soglia 6 | #13574 `TYPE <- (ERECTED<=7, LENGTH<=20, REL-L<=0) [RHS<=6]` | #13126, #13140, #13143, #13225, #13230, #13281, #13282, #13307, #13330, #13333, #13426, #13456, #13468, #13476, #13530, #13541, #13587 | condizione ridondante × 17 |
| RHS=TYPE, soglia 6 | #13127 `TYPE <- (ERECTED<=0, ID<=2, REL-L<=0, T-OR-D<=12) [RHS<=6]` | #13304, #13359, #13370 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13160 `TYPE <- (CLEAR-G<=12, ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=6]` | #13162, #13224, #13270, #13644 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 6 | #13380 `TYPE <- (LENGTH<=60, LOCATION<=2, MATERIAL<=4) [RHS<=6]` | #13161, #13194 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13171 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #13299, #13431, #13533, #13623 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #13175 `TYPE <- (CLEAR-G<=12, LENGTH<=100, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #13481 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13177 `TYPE <- (LENGTH<=0, LOCATION<=0) [RHS<=6]` | #13366 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13181 `TYPE <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=8, PURPOSE<=6) [RHS<=6]` | #13203, #13505 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13182 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #13256 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13381 `TYPE <- (LENGTH<=20, LOCATION<=3, MATERIAL<=4) [RHS<=6]` | #13195, #13204, #13213, #13549 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #13321 `TYPE <- (ERECTED<=7, ID<=1, LENGTH<=100, REL-L<=1, RIVER<=12, SPAN<=5) [RHS<=6]` | #13208 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13215 `TYPE <- (ID<=1, LENGTH<=70, LOCATION<=4, MATERIAL<=4) [RHS<=6]` | #13210, #13276, #13312, #13361, #13507, #13603 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #13218 `TYPE <- (ID<=1, LENGTH<=110, LOCATION<=3, MATERIAL<=4) [RHS<=6]` | #13211, #13277, #13315, #13364, #13404, #13582, #13634, #13637 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #13521 `TYPE <- (CLEAR-G<=12, ERECTED<=6, LOCATION<=0) [RHS<=6]` | #13257, #13427, #13522, #13523, #13524, #13564 | condizione ridondante × 6 |
| RHS=TYPE, soglia 6 | #13258 `TYPE <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=110, LOCATION<=2) [RHS<=6]` | #13260, #13286, #13425, #13525, #13565, #13566 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13275 `TYPE <- (ID<=1, LOCATION<=1, REL-L<=0, SPAN<=5) [RHS<=6]` | #13419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13314 `TYPE <- (ID<=1, LENGTH<=120, LOCATION<=1, REL-L<=1) [RHS<=6]` | #13300, #13602 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13349 `TYPE <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=6]` | #13369, #13499 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13350 `TYPE <- (LENGTH<=70, LOCATION<=1, REL-L<=0) [RHS<=6]` | #13376, #13411, #13501 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #13362 `TYPE <- (CLEAR-G<=12, ID<=1, LENGTH<=20, LOCATION<=12) [RHS<=6]` | #13584 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13382 `TYPE <- (LENGTH<=70, LOCATION<=1, MATERIAL<=4) [RHS<=6]` | #13502 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13420 `TYPE <- (LANES<=1.2, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #13516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13428 `TYPE <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=60, LOCATION<=11, T-OR-D<=12) [RHS<=6]` | #13429, #13445, #13447, #13460, #13569 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13485 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=110, LOCATION<=2, PURPOSE<=6) [RHS<=6]` | #13511 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13486 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=20, LOCATION<=12, PURPOSE<=6) [RHS<=6]` | #13513 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13551 `TYPE <- (LANES<=1.2, LENGTH<=70, MATERIAL<=4, RIVER<=1, T-OR-D<=12) [RHS<=6]` | #13618 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13594 `TYPE <- (CLEAR-G<=12, ERECTED<=0, LANES<=1.2, RIVER<=11, T-OR-D<=12) [RHS<=6]` | #13612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13639 `TYPE <- (LENGTH<=0, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #13608 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #13776 `TYPE <- (LENGTH<=70, LOCATION<=4, PURPOSE<=6, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=5]` | #13645, #13671, #13672, #13708, #13714, #13777, #13779, #13780, #13793 | condizione ridondante × 9 |
| RHS=TYPE, soglia 5 | #13646 `TYPE <- (ID<=1, LANES<=1.2, LOCATION<=0, MATERIAL<=2) [RHS<=5]` | #13661, #13688, #13695, #13745, #13766, #13819, #13830 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13647 `TYPE <- (ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #13682, #13693, #13696, #13736, #13740, #13764, #13798, #13799, #13800, #13807, #13812, #13813, #13820 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 5 | #13648 `TYPE <- (ERECTED<=6, ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #13650, #13827 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 5 | #13649 `TYPE <- (CLEAR-G<=12, ERECTED<=0, LANES<=1.2, LOCATION<=7, T-OR-D<=12) [RHS<=5]` | #13748, #13768, #13794, #13832 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #13721 `TYPE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=80, LOCATION<=4, REL-L<=1) [RHS<=5]` | #13651, #13670, #13703, #13712, #13774, #13822 | condizione ridondante × 6 |
| RHS=TYPE, soglia 5 | #13789 `TYPE <- (LANES<=1.2, LENGTH<=120, LOCATION<=4, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=5]` | #13652, #13755 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #13653 `TYPE <- (ERECTED<=12, LENGTH<=70, LOCATION<=6, PURPOSE<=6, REL-L<=1) [RHS<=5]` | #13655, #13713, #13719, #13771 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13657 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1) [RHS<=5]` | #13656, #13662, #13663, #13664, #13683, #13690, #13723, #13735, #13750, #13762, #13775, #13778, #13781, #13782, #13783, #13784, #13790, #13816, #13817, #13818 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=TYPE, soglia 5 | #13686 `TYPE <- (LANES<=1.2, LENGTH<=70, LOCATION<=1, MATERIAL<=2) [RHS<=5]` | #13658, #13734, #13749, #13796, #13814, #13824 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13835 `TYPE <- (LANES<=1.2, LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1, T-OR-D<=12) [RHS<=5]` | #13659, #13660, #13691, #13709 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=TYPE, soglia 5 | #13665 `TYPE <- (ID<=1, LENGTH<=120, LOCATION<=2, MATERIAL<=2, PURPOSE<=6) [RHS<=5]` | #13666, #13667, #13679, #13707, #13741, #13744, #13747, #13757, #13788, #13797 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #13694 `TYPE <- (LANES<=0.9, LENGTH<=80, LOCATION<=4, MATERIAL<=4, REL-L<=1) [RHS<=5]` | #13675, #13676, #13677, #13678, #13700, #13701, #13727, #13733, #13742, #13767, #13787, #13792, #13795, #13802, #13808, #13821, #13823, #13834 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=TYPE, soglia 5 | #13803 `TYPE <- (CLEAR-G<=12, ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=12) [RHS<=5]` | #13685, #13728, #13743, #13826 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13687 `TYPE <- (ID<=1, LENGTH<=110, LOCATION<=2, MATERIAL<=2) [RHS<=5]` | #13805 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #13692 `TYPE <- (LANES<=1.2, LENGTH<=90, LOCATION<=4, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #13763 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #13724 `TYPE <- (ERECTED<=0, LOCATION<=12, PURPOSE<=6, REL-L<=0, T-OR-D<=12) [RHS<=5]` | #13722, #13760 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13729 `TYPE <- (CLEAR-G<=12, LENGTH<=40, LOCATION<=11, PURPOSE<=6, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=5]` | #13730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13806 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=80, LOCATION<=2, MATERIAL<=4) [RHS<=5]` | #13825 | condizione ridondante × 1 |
| RHS=TYPE, soglia 4 | #13847 `TYPE <- (ID<=1, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #13839, #13842, #13843, #13844, #13846, #13848 | condizione ridondante × 6 |
| RHS=TYPE, soglia 4 | #13840 `TYPE <- (LANES<=1.2, LENGTH<=0, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #13841, #13849 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #13854 `TYPE <- (ID<=1, LANES<=0.9, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #13863, #13864, #13896, #13897, #13898, #13909, #13911, #13919, #13951, #13964, #13967, #14223, #14245, #14255, #14257, #14269, #14270, #14272, #14311, #14319, #14321, #14332, #14339, #14365, #14375, #14426, #14442, #14447, #14456, #14459, #14462, #14484, #14490, #14528, #14539, #14559, #14560, #14616, #14624, #14643, #14648, #14668 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=TYPE, soglia 0 | #13874 `TYPE <- (LANES<=1.2, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #13856, #13868, #13925, #13926, #13966, #14004, #14013, #14029, #14031, #14240, #14243, #14280, #14323, #14436, #14494, #14510, #14613, #14641 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #13857 `TYPE <- (ERECTED<=12, ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #13862, #13922, #13948, #14374, #14660 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #13963 `TYPE <- (LANES<=0.9, LENGTH<=20, LOCATION<=6, REL-L<=0, T-OR-D<=12) [RHS<=0]` | #13861, #13906, #13933, #13949, #14027, #14032, #14106, #14121, #14191, #14211, #14225, #14242, #14249, #14291, #14364, #14379, #14429, #14492, #14506, #14520, #14523, #14527, #14563, #14609, #14628, #14650, #14655, #14677, #14689, #14690, #14691, #14692, #14693 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=TYPE, soglia 0 | #13870 `TYPE <- (ERECTED<=12, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #13865, #13866, #13881, #13882, #13886, #13887, #13889, #13894, #13895, #13912, #13913, #13915, #13945, #13958, #13979, #13994, #13995, #13996, #14006, #14050, #14064, #14089, #14104, #14123, #14124, #14125, #14126, #14128, #14132, #14133, #14135, #14136, #14137, #14138, #14150, #14157, #14160, #14162, #14163, #14207, #14217, #14231, #14232, #14251, #14264, #14265, #14266, #14299, #14300, #14301, #14302, #14303, #14304, #14305, #14335, #14336, #14337, #14338, #14341, #14416, #14417, #14418, #14474, #14476, #14478, #14479, #14481, #14531, #14581, #14582, #14587, #14602, #14604, #14618, #14622, #14708, #14710 | condizione ridondante × 73; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 0 | #13965 `TYPE <- (LENGTH<=20, LOCATION<=6, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #13867, #13902, #13907, #13938, #13950, #14030, #14033, #14065, #14066, #14190, #14241, #14244, #14259, #14292, #14378, #14427, #14440, #14493, #14505, #14511, #14525, #14545, #14570, #14571, #14608, #14615, #14645, #14678 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #14005 `TYPE <- (ID<=1, LENGTH<=60, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #13873, #13976, #13977, #14008, #14267, #14421, #14543, #14557, #14568, #14625, #14626, #14627, #14651, #14676 | condizione ridondante × 14 |
| RHS=TYPE, soglia 0 | #14253 `TYPE <- (ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #13876, #13921, #14067, #14074, #14140, #14175, #14310, #14350, #14441, #14486, #14547, #14596, #14597 | condizione ridondante × 13 |
| RHS=TYPE, soglia 0 | #14060 `TYPE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=0, REL-L<=1, RIVER<=11) [RHS<=0]` | #13877, #13878, #13918, #13939, #13940, #13997, #14114, #14118, #14119, #14165, #14193, #14195, #14347, #14362, #14629, #14639 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #14108 `TYPE <- (LENGTH<=70, LOCATION<=0, REL-L<=0) [RHS<=0]` | #13899, #13903, #13924, #13954, #14052, #14069, #14109, #14120, #14143, #14219, #14224, #14248, #14250, #14268, #14290, #14297, #14331, #14334, #14377, #14428, #14514, #14536, #14649, #14673 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #14026 `TYPE <- (LANES<=1.2, LENGTH<=70, LOCATION<=3, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #13900, #13908, #14117, #14363 | condizione ridondante × 4 |
| RHS=TYPE, soglia 0 | #13937 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=0, REL-L<=1) [RHS<=0]` | #13904, #13981, #13985, #14044, #14068, #14210, #14220, #14327, #14524, #14591 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #13942 `TYPE <- (CLEAR-G<=12, ERECTED<=6, LANES<=1.2, LOCATION<=0) [RHS<=0]` | #14036, #14037, #14038, #14186, #14642, #14652, #14661, #14703 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=TYPE, soglia 0 | #14326 `TYPE <- (CLEAR-G<=12, ID<=2, LANES<=0.9, LENGTH<=70, LOCATION<=4, REL-L<=1) [RHS<=0]` | #13962, #14012, #14238 | condizione ridondante × 3 |
| RHS=TYPE, soglia 0 | #14289 `TYPE <- (ID<=2, LANES<=1.2, LENGTH<=80, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #13968, #13969, #13970, #14061, #14355, #14376, #14394, #14395, #14460, #14463, #14513, #14555, #14606 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #13983 `TYPE <- (LANES<=1.2, LENGTH<=120, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #13999, #14010, #14154, #14237, #14246, #14281, #14439, #14444, #14614, #14631, #14669 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #13984 `TYPE <- (LANES<=1.2, LENGTH<=60, LOCATION<=1, MATERIAL<=2) [RHS<=0]` | #14011, #14019, #14020, #14023, #14025, #14028, #14062, #14110, #14111, #14112, #14113, #14155, #14204, #14205, #14239, #14254, #14256, #14258, #14282, #14309, #14318, #14320, #14322, #14333, #14354, #14366, #14425, #14433, #14443, #14455, #14458, #14461, #14464, #14489, #14526, #14538, #14554, #14607, #14617, #14632, #14644, #14659, #14674 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #14503 `TYPE <- (LENGTH<=0, LOCATION<=0, SPAN<=5) [RHS<=0]` | #13998, #14448, #14473, #14522, #14537, #14549, #14550, #14558, #14562, #14575, #14610, #14658, #14706 | condizione ridondante × 13 |
| RHS=TYPE, soglia 0 | #14164 `TYPE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=70, LOCATION<=3, REL-L<=1) [RHS<=0]` | #14000, #14079, #14115, #14166, #14194, #14298, #14420, #14553, #14630, #14640 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #14002 `TYPE <- (CLEAR-G<=12, ERECTED<=6, ID<=1, LENGTH<=120, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=0]` | #14396, #14430 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #14009 `TYPE <- (ID<=1, LENGTH<=110, LOCATION<=3, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #14017, #14556, #14675 | condizione ridondante × 3 |
| RHS=TYPE, soglia 0 | #14014 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=0, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #14078, #14446 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #14018 `TYPE <- (ID<=2, LANES<=1.2, LENGTH<=70, LOCATION<=4, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #14349, #14372 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #14215 `TYPE <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=60, REL-L<=1) [RHS<=0]` | #14024 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #14402 `TYPE <- (ERECTED<=0, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #14174, #14229, #14340, #14353, #14358, #14359, #14360, #14361, #14434, #14452, #14453, #14504, #14637, #14638 | condizione ridondante × 14 |
| RHS=TYPE, soglia 0 | #14271 `TYPE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=10, LOCATION<=2, SPAN<=5) [RHS<=0]` | #14435, #14611, #14612 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #14397 `TYPE <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=1, RIVER<=12, SPAN<=5) [RHS<=0]` | #14431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=TYPE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 12556 | `TYPE <- (LANES<=1.2) [RHS<=8]` | 249 |
| 12562 | `TYPE <- (SPAN<=12) [RHS<=8]` | 486 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 42.57%; il minimo è 42.57%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 14711 a 11094 regole riduce il termine quadratico di circa **1.8 volte** ((14711/11094)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 10224 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_56_3/soglia_12/rfd_potate_bridges_56_3_soglia_12.csv`
