# Potatura semantica delle RFD — bridges_14_2, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_bridges.csv`
- Dataset: `bridges_14_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 14711 |
| RFD dopo il pruning | 13309 |
| RFD rimosse | 1402 |
| Riduzione | 9.5% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 13309 |
| Cluster con più di una RFD | 208 |
| Cluster da una sola RFD | 13101 |
| RFD con donor set vuoto (non fuse) | 12974 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.22x |

## Lettura del risultato

La riduzione è 9.5% (1402 regole su 14711). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 208 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=SPAN, soglia RHS=6. Cluster di 4 regole; rappresentante scelta: #10379 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 10379 | `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | 2 | 8 | 0.2222 | 0.0000 | **rappresentante** |
| 10456 | `SPAN <- (ID<=1, LENGTH<=50, T-OR-D<=12) [RHS<=6]` | 3 | 8 | 0.2222 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #10456 ha 3 attributi LHS contro 2 di #10379, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=PURPOSE, soglia RHS=8. Cluster di 8 regole; rappresentante scelta: #4839 `PURPOSE <- (T-OR-D<=12) [RHS<=8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4838 | `PURPOSE <- (RIVER<=12) [RHS<=8]` | 1 | 89 | 1.1341 | 0.1400 | sbilanciata (somma distanze 1.1341 contro 0.1400) |
| 4839 | `PURPOSE <- (T-OR-D<=12) [RHS<=8]` | 1 | 100 | 0.1400 | 0.0000 | **rappresentante** |
| 4845 | `PURPOSE <- (CLEAR-G<=12) [RHS<=8]` | 1 | 105 | 0.1714 | 0.0000 | sbilanciata (somma distanze 0.1714 contro 0.1400) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #4839 ha la somma di distanze minima (0.1400). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #4838 (1.1341). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 12 | #2508 `LOCATION <- (LANES<=1.2, LENGTH<=80, RIVER<=1, T-OR-D<=12) [RHS<=12]` | #2720 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2572 `LOCATION <- (LANES<=1.2, LENGTH<=80, RIVER<=1, TYPE<=5) [RHS<=12]` | #2510, #2511, #2514, #2516, #2517, #2532, #2533, #2562, #2563, #2577, #2586, #2595, #2597, #2602, #2603, #2604, #2626, #2642, #2643, #2644, #2656, #2660, #2680, #2681, #2711, #2724, #2729, #2730, #2731, #2736, #2737, #2750, #2769, #2782, #2785 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #2709 `LOCATION <- (ERECTED<=7, LENGTH<=100, REL-L<=1, RIVER<=1) [RHS<=12]` | #2547, #2548, #2666, #2746 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2599 `LOCATION <- (LANES<=1.2, LENGTH<=110, PURPOSE<=6, RIVER<=1, T-OR-D<=12) [RHS<=12]` | #2600, #2620, #2714, #2735 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2612 `LOCATION <- (LANES<=1.2, LENGTH<=110, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=12]` | #2761 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2664 `LOCATION <- (ERECTED<=1, LANES<=1.2, RIVER<=1, SPAN<=12) [RHS<=12]` | #2707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2772 `LOCATION <- (LENGTH<=100, REL-L<=1, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=12]` | #2738 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2792 `LOCATION <- (ID<=1, LENGTH<=90, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #2838, #2883, #2906, #2920 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2797 `LOCATION <- (ID<=1, LANES<=1.2, PURPOSE<=6, REL-L<=12, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=11]` | #2816, #2881 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2829 `LOCATION <- (LANES<=1.2, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=11]` | #2892 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2836 `LOCATION <- (ERECTED<=4, LENGTH<=120, REL-L<=1, RIVER<=1) [RHS<=11]` | #2837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2849 `LOCATION <- (ERECTED<=5, LANES<=1.2, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=11]` | #2912 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2863 `LOCATION <- (ID<=1, LENGTH<=100, RIVER<=11, TYPE<=5) [RHS<=11]` | #2859, #2887 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 10 | #2964 `LOCATION <- (ID<=1, LANES<=1.2, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=10]` | #2965 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #2972 `LOCATION <- (ID<=2, LANES<=1.2, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=10]` | #2977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 9 | #2986 `LOCATION <- (LANES<=1.2, LENGTH<=20, RIVER<=11) [RHS<=9]` | #2981, #2984, #2987 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #2999 `LOCATION <- (LANES<=1.2, LENGTH<=50, RIVER<=1, T-OR-D<=12) [RHS<=8]` | #3070 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #3030 `LOCATION <- (LANES<=1.2, LENGTH<=70, MATERIAL<=4, REL-L<=0, TYPE<=5) [RHS<=8]` | #3016 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #3020 `LOCATION <- (ID<=1, LENGTH<=110, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #3021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3099 `LOCATION <- (LANES<=1.2, LENGTH<=40, RIVER<=1, T-OR-D<=12) [RHS<=7]` | #3100, #3192, #3230, #3388, #3389 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3106 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=110, REL-L<=0, RIVER<=1, T-OR-D<=12) [RHS<=7]` | #3107, #3160, #3238, #3394, #3432 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=LOCATION, soglia 7 | #3237 `LOCATION <- (LENGTH<=110, REL-L<=0, RIVER<=1, TYPE<=4) [RHS<=7]` | #3108, #3227, #3409 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #3111 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=110, RIVER<=11, TYPE<=5) [RHS<=7]` | #3121, #3146, #3437 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3118 `LOCATION <- (ID<=1, LENGTH<=100, MATERIAL<=4, RIVER<=11, TYPE<=4) [RHS<=7]` | #3127, #3147, #3178, #3194, #3218, #3316, #3365, #3400, #3417, #3436 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #3164 `LOCATION <- (LANES<=1.2, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | #3119, #3141, #3143, #3145, #3169, #3171, #3209, #3213, #3219, #3250, #3252, #3258, #3278, #3303, #3313, #3317, #3330, #3339, #3360, #3374, #3376, #3377, #3386, #3396, #3408, #3414 | condizione ridondante × 26 |
| RHS=LOCATION, soglia 7 | #3123 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #3129, #3134, #3175, #3248, #3249, #3251, #3253, #3291, #3344, #3411, #3421 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3152 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=110, RIVER<=1) [RHS<=7]` | #3262 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3236 `LOCATION <- (LENGTH<=100, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=7]` | #3222 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #3500 `LOCATION <- (LANES<=1.2, LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=6]` | #3451, #3460, #3467, #3475, #3499, #3511, #3518, #3528, #3543, #3575, #3576, #3582, #3604, #3614, #3616, #3674, #3676, #3706, #3709, #3711, #3713, #3716, #3722, #3739, #3744, #3807, #3831, #3842, #3844, #3848, #3867, #3870, #3871 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 6 | #3524 `LOCATION <- (ID<=2, LENGTH<=100, REL-L<=0, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=6]` | #3476, #3509, #3530, #3569, #3577, #3704, #3707, #3712, #3737, #3740, #3743, #3788, #3789, #3806, #3808, #3841, #3843, #3868, #3890, #3891, #3894, #3895 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #3529 `LOCATION <- (ID<=2, LENGTH<=110, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=6]` | #3710, #3742, #3810 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 6 | #3832 `LOCATION <- (ERECTED<=10, LANES<=1.2, LENGTH<=90, RIVER<=1) [RHS<=6]` | #3627 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #3673 `LOCATION <- (CLEAR-G<=12, ERECTED<=8, LANES<=1.2, LENGTH<=120, REL-L<=0, TYPE<=6) [RHS<=6]` | #3803, #3818 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 6 | #3755 `LOCATION <- (CLEAR-G<=12, ID<=2, LANES<=1.2, LENGTH<=110, REL-L<=0, RIVER<=1, SPAN<=5, T-OR-D<=12) [RHS<=6]` | #3805 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 8 | #4839 `PURPOSE <- (T-OR-D<=12) [RHS<=8]` | #4838, #4840, #4843, #4844, #4845, #4847, #4848 | sbilanciata × 7 |
| RHS=PURPOSE, soglia 7 | #4853 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #4892, #4923, #5009 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4854 `PURPOSE <- (LENGTH<=40, SPAN<=5, TYPE<=4) [RHS<=7]` | #4888 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #5026 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #4862, #4956, #5007 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #4948 `PURPOSE <- (LENGTH<=20, LOCATION<=0) [RHS<=7]` | #4868, #4896 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4920 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #4905, #4906, #4908, #4942, #5020, #5028 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #5008 `PURPOSE <- (LENGTH<=40, REL-L<=1, TYPE<=4) [RHS<=7]` | #4972 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4979 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #4973 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #5113 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=120, LOCATION<=4) [RHS<=0]` | #5376, #5572, #5812 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #5793 `PURPOSE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=70, LOCATION<=3) [RHS<=0]` | #5124 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #5400 `PURPOSE <- (LANES<=1.2, LENGTH<=80, LOCATION<=0) [RHS<=0]` | #5125, #5126, #5256, #5263, #5330, #5531, #5552, #5562, #5687, #5747, #5791, #5837 | condizione ridondante × 12 |
| RHS=PURPOSE, soglia 0 | #5349 `PURPOSE <- (LANES<=0.9, LENGTH<=120, LOCATION<=5, REL-L<=0, TYPE<=4) [RHS<=0]` | #5167, #5302, #5351, #5352, #5354, #5396, #5518, #5569, #5766 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=PURPOSE, soglia 0 | #5361 `PURPOSE <- (ID<=1, LENGTH<=40, LOCATION<=5, MATERIAL<=2) [RHS<=0]` | #5243, #5285, #5418, #5432, #5456, #5537, #5576, #5582, #5626, #5662, #5670, #5674, #5676, #5753, #5754, #5831, #5832 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5328 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #5261, #5834 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5401 `PURPOSE <- (LANES<=0.9, LENGTH<=120, LOCATION<=0) [RHS<=0]` | #5313, #5379, #5520, #5532, #5596, #5733, #5785, #5787, #5794, #5838 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5355 `PURPOSE <- (LANES<=1.2, LENGTH<=40, LOCATION<=4, REL-L<=1, TYPE<=4) [RHS<=0]` | #5356, #5398 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5835 `PURPOSE <- (LANES<=0.9, LENGTH<=120, LOCATION<=3, TYPE<=4) [RHS<=0]` | #5509, #5764, #5765, #5821 | condizione ridondante × 4 |
| RHS=LENGTH, soglia 0 | #6006 `LENGTH <- (ERECTED<=12, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=12) [RHS<=0]` | #6039, #6073 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #6440 `LANES <- (CLEAR-G<=12, ERECTED<=12, LOCATION<=1, REL-L<=0, SPAN<=5, T-OR-D<=12) [RHS<=1]` | #6189, #6441, #6453, #6454 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6218 `LANES <- (CLEAR-G<=12, ERECTED<=9, LENGTH<=70, LOCATION<=6) [RHS<=1]` | #6220, #6298, #6355, #6406, #6426, #6427, #6428, #6435, #6492, #6494 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #7317 `LANES <- (CLEAR-G<=12, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #6535, #6582, #6614, #6639, #6640, #6835, #6903, #7114, #7262, #7408, #7418, #7462, #7577 | condizione ridondante × 13 |
| RHS=LANES, soglia 0 | #7180 `LANES <- (CLEAR-G<=12, ERECTED<=9, LENGTH<=90, LOCATION<=6, TYPE<=5) [RHS<=0]` | #6560, #6570, #6597, #6598, #6609, #6669, #6712, #6970, #6971, #6972, #6973, #6975, #7064, #7166, #7167, #7168, #7169, #7181, #7182, #7183, #7235, #7236, #7237, #7238, #7239, #7243, #7244, #7245, #7288, #7299, #7314, #7315, #7344, #7373, #7410, #7412, #7415, #7438, #7439, #7440, #7441, #7487, #7599, #7602, #7703, #7705, #7706 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=LANES, soglia 0 | #6613 `LANES <- (CLEAR-G<=12, ERECTED<=0, ID<=2, LOCATION<=12, REL-L<=0, T-OR-D<=12) [RHS<=0]` | #6664, #6715, #6899, #7150, #7232, #7515, #7517, #7532, #7534, #7586, #7716 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LANES, soglia 0 | #6635 `LANES <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #6724, #6963, #7026 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #6714 `LANES <- (CLEAR-G<=12, ERECTED<=1, ID<=1, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #6992, #7162, #7246, #7338, #7406, #7443 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #7161 `LANES <- (CLEAR-G<=12, ERECTED<=1, REL-L<=1, RIVER<=1, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=0]` | #6734 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #7256 `LANES <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=2, REL-L<=0, T-OR-D<=12) [RHS<=0]` | #6791, #7047, #7231, #7516, #7531, #7533, #7585, #7667, #7729 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #7584 `LANES <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=1, T-OR-D<=12, TYPE<=7) [RHS<=0]` | #6869, #7005, #7148, #7149, #7384, #7385, #7407, #7513, #7514, #7529, #7530 | condizione ridondante × 11 |
| RHS=LANES, soglia 0 | #6978 `LANES <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #7117 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #7205 `LANES <- (CLEAR-G<=12, ERECTED<=1, LOCATION<=12, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=0]` | #7702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8451 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #8435, #8440, #8458, #8460, #8461, #8463, #8464, #8465, #8466, #8468, #8479, #8484, #8486, #8493, #8494, #8502, #8506, #8507, #8521, #8523, #8547, #8555, #8556, #8557, #8558, #8559, #8567, #8568, #8569, #8572, #8574, #8575, #8576, #8577, #8578, #8580, #8581, #8592, #8594, #8611, #8613, #8614, #8630, #8631, #8632, #8634, #8651, #8654, #8655, #8658, #8660, #8667, #8668, #8670, #8671, #8672, #8673, #8674, #8675, #8687, #8689, #8697, #8700, #8707, #8715, #8716, #8722, #8727, #8735, #8738, #8747, #8763, #8767, #8774, #8779, #8780, #8782, #8787, #8795, #8799, #8807, #8809, #8810, #8816, #8823, #8825, #8832, #8837, #8839, #8841, #8842, #8850, #8852, #8858, #8865, #8870, #8878, #8879, #8899, #8910, #8920, #8924, #8926, #8928, #8936, #8939, #8941, #8942, #8949, #8951, #8955, #8966, #8978, #8990, #8991, #9004, #9008, #9009, #9010, #9011, #9015, #9021, #9022, #9029, #9043, #9066, #9069, #9080, #9089 | condizione ridondante × 123; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=T-OR-D, soglia 0 | #8533 `T-OR-D <- (ERECTED<=7, LENGTH<=120, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #8439, #8517, #8518, #8539, #8597, #8732, #8974, #9024, #9078, #9092, #9094, #9097 | condizione ridondante × 12 |
| RHS=T-OR-D, soglia 0 | #8609 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=120, RIVER<=11) [RHS<=0]` | #8462, #8483, #8485, #8487, #8501, #8514, #8522, #8546, #8552, #8570, #8585, #8612, #8627, #8628, #8629, #8633, #8645, #8659, #8663, #8669, #8694, #8696, #8701, #8719, #8733, #8739, #8749, #8766, #8770, #8773, #8775, #8797, #8827, #8856, #8861, #8868, #8884, #8918, #8923, #8930, #8937, #8940, #8965, #8968, #9020, #9027, #9034, #9035, #9051, #9052, #9053, #9064, #9071, #9074, #9076, #9099, #9101, #9103 | condizione ridondante × 47; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=T-OR-D, soglia 0 | #8492 `T-OR-D <- (ERECTED<=9, ID<=1, LANES<=1.2, LENGTH<=120) [RHS<=0]` | #8504, #8553, #8641, #8643, #8662, #8698, #8761, #8843, #8877, #8992 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #8820 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=2, SPAN<=5) [RHS<=0]` | #8548, #8862, #8904, #8905, #8909, #8945, #8946, #9058, #9100 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8561 `T-OR-D <- (CLEAR-G<=12, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #9057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8768 `T-OR-D <- (LANES<=1.2, LENGTH<=120, RIVER<=1, TYPE<=5) [RHS<=0]` | #8583, #8584, #8650, #8657, #8826, #8889, #8902, #8914, #8943 | condizione ridondante × 9 |
| RHS=T-OR-D, soglia 0 | #8610 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=40, RIVER<=12) [RHS<=0]` | #8593, #8626, #8642, #8652, #8661, #8677, #8699, #8702, #8717, #8723, #8737, #8741, #8762, #8764, #8769, #8778, #8785, #8790, #8798, #8822, #8824, #8831, #8833, #8838, #8848, #8851, #8857, #8864, #8866, #8883, #8903, #8912, #8921, #8925, #8927, #8944, #8950, #8960, #8967, #8989, #9003, #9005, #9013, #9016, #9060, #9067, #9088 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 13 |
| RHS=T-OR-D, soglia 0 | #8802 `T-OR-D <- (ERECTED<=1, ID<=1, LENGTH<=120) [RHS<=0]` | #8808, #8844, #8922, #9007 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #9107 `MATERIAL <- (T-OR-D<=12) [RHS<=5]` | #9108, #9111 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #9112 `MATERIAL <- (ID<=1, LOCATION<=0) [RHS<=5]` | #9118 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #9119 `MATERIAL <- (CLEAR-G<=12, ID<=1, LOCATION<=2) [RHS<=5]` | #9116 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9154 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=110, LOCATION<=11, PURPOSE<=6) [RHS<=3]` | #9129, #9306, #9351 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9133 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=1) [RHS<=3]` | #9217, #9511 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9163 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, SPAN<=5) [RHS<=3]` | #9142, #9228, #9348, #9408, #9459, #9481 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #9402 `MATERIAL <- (ERECTED<=3, LANES<=1.2, LENGTH<=80) [RHS<=3]` | #9152, #9255, #9378, #9520 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #9346 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #9159, #9275 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9310 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=6, SPAN<=3) [RHS<=3]` | #9177, #9208, #9416 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9406 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, PURPOSE<=6, RIVER<=11, SPAN<=3) [RHS<=3]` | #9219, #9220, #9231, #9407 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9278 `MATERIAL <- (ERECTED<=7, LENGTH<=80, LOCATION<=6) [RHS<=3]` | #9232, #9257, #9262, #9263, #9267, #9279, #9303, #9304, #9338, #9341, #9342, #9343, #9344, #9379, #9381, #9382, #9422, #9426, #9457, #9458, #9477, #9486, #9487, #9489, #9498, #9499, #9514, #9541, #9542 | condizione ridondante × 29 |
| RHS=MATERIAL, soglia 3 | #9268 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=110, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #9398 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9322 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=110, LOCATION<=10) [RHS<=3]` | #9471 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9404 `MATERIAL <- (ERECTED<=12, LANES<=0.9, LENGTH<=120) [RHS<=3]` | #9491, #9537 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9554 `MATERIAL <- (ERECTED<=0, LENGTH<=120, SPAN<=3) [RHS<=0]` | #9826, #9834, #9963, #9988, #9990, #10073, #10206, #10216, #10217, #10301, #10307 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9555 `MATERIAL <- (ERECTED<=1, LENGTH<=110, SPAN<=3) [RHS<=0]` | #9615, #9827, #9901, #10111, #10112, #10113, #10232, #10234, #10245, #10302 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #9605 `MATERIAL <- (ERECTED<=6, LENGTH<=110, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #9652, #9653, #9701, #9705, #9718, #9828, #9857, #9873, #9908, #9993, #10000, #10077, #10226, #10228, #10252, #10260, #10308 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=MATERIAL, soglia 0 | #9617 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=1, TYPE<=5) [RHS<=0]` | #9730, #9783, #9852, #10189 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #9622 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=80, LOCATION<=3, PURPOSE<=7) [RHS<=0]` | #9817, #10208, #10266 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9624 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=4, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #9626, #9627 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9753 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #9625, #10070 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9959 `MATERIAL <- (ERECTED<=1, LENGTH<=110, TYPE<=5) [RHS<=0]` | #9693, #10233 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #10182 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #9698, #9704, #9706, #9803, #9829, #9907, #9992, #9995, #10075, #10080, #10227, #10243, #10258, #10261, #10310 | condizione ridondante × 15 |
| RHS=MATERIAL, soglia 0 | #10040 `MATERIAL <- (ERECTED<=12, LANES<=0.9, LENGTH<=120, TYPE<=5) [RHS<=0]` | #9719, #10012 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9904 `MATERIAL <- (ERECTED<=12, ID<=1, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #10222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10038 `MATERIAL <- (ERECTED<=6, LANES<=0.9, LENGTH<=120, TYPE<=7) [RHS<=0]` | #10011 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10198 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #10119, #10145 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10339 `SPAN <- (LENGTH<=120, LOCATION<=3, REL-L<=0) [RHS<=6]` | #10315, #10318, #10319, #10340, #10387 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #10325 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=1) [RHS<=6]` | #10317, #10321, #10331, #10333, #10343, #10363, #10370, #10389, #10395, #10400, #10402, #10408, #10421, #10435, #10437, #10441, #10465, #10478, #10484, #10491, #10500, #10508, #10509 | condizione ridondante × 23 |
| RHS=SPAN, soglia 6 | #10458 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #10323, #10341, #10342, #10352, #10396, #10397, #10403, #10449 | condizione ridondante × 8 |
| RHS=SPAN, soglia 6 | #10324 `SPAN <- (ERECTED<=4, LANES<=1.2, LOCATION<=1) [RHS<=6]` | #10404, #10503 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10519 `SPAN <- (LENGTH<=20, PURPOSE<=6) [RHS<=6]` | #10326, #10515, #10516, #10522, #10523 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #10327 `SPAN <- (ID<=1, LENGTH<=120, PURPOSE<=6, TYPE<=7) [RHS<=6]` | #10444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10443 `SPAN <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=12) [RHS<=6]` | #10332, #10382, #10383, #10392, #10448, #10483 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10334 `SPAN <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #10353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10358 `SPAN <- (ERECTED<=3, ID<=1, LANES<=1.2, PURPOSE<=6, REL-L<=1, RIVER<=11) [RHS<=6]` | #10335, #10359, #10424, #10457, #10482, #10486 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #10336 `SPAN <- (ERECTED<=12, LENGTH<=90, RIVER<=1) [RHS<=6]` | #10394, #10455, #10510, #10511 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10524 `SPAN <- (ERECTED<=9, LENGTH<=80) [RHS<=6]` | #10337, #10356, #10525 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10427 `SPAN <- (LENGTH<=120, LOCATION<=1) [RHS<=6]` | #10338 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10433 `SPAN <- (ERECTED<=5, ID<=1, LANES<=0.9, LOCATION<=2, REL-L<=12) [RHS<=6]` | #10350, #10407, #10450, #10470, #10485, #10492 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #10351 `SPAN <- (ERECTED<=6, LANES<=1.2, LOCATION<=3, PURPOSE<=6, RIVER<=12, T-OR-D<=12) [RHS<=6]` | #10406, #10460 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10354 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=11) [RHS<=6]` | #10442, #10521 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10462 `SPAN <- (ERECTED<=2, LOCATION<=4, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=6]` | #10372, #10495 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10379 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #10391, #10456, #10467 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #10381 `SPAN <- (CLEAR-G<=12, LOCATION<=0, PURPOSE<=5, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #10425 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10390 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=12) [RHS<=6]` | #10504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10481 `SPAN <- (LENGTH<=120, LOCATION<=2, RIVER<=12) [RHS<=6]` | #10512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 4 | #10530 `SPAN <- (ERECTED<=1, ID<=1, LENGTH<=70) [RHS<=4]` | #10529 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #10536 `SPAN <- (ERECTED<=12, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=12) [RHS<=0]` | #10601, #10639, #10768 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #10591 `SPAN <- (CLEAR-G<=12, ERECTED<=6, LANES<=1.2, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #10551, #10645, #10647, #10648, #10700, #10746, #10753, #10764, #10787, #10822, #10843, #10848, #10858, #10874, #10925 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #10574 `SPAN <- (CLEAR-G<=12, ID<=1, LENGTH<=0, REL-L<=0, TYPE<=7) [RHS<=0]` | #10751 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10941 `SPAN <- (ERECTED<=1, LENGTH<=30) [RHS<=0]` | #10579, #10592, #10608, #10734, #10774, #10775, #10795, #10816, #10850, #10851, #10852, #10907, #10923 | condizione ridondante × 13 |
| RHS=SPAN, soglia 0 | #10928 `SPAN <- (ID<=1, LENGTH<=0, LOCATION<=1) [RHS<=0]` | #10580, #10617, #10621, #10670, #10695, #10728, #10733, #10760, #10767, #10809, #10812, #10866, #10883, #10893 | condizione ridondante × 14 |
| RHS=SPAN, soglia 0 | #10588 `SPAN <- (ERECTED<=0, LOCATION<=4, T-OR-D<=12, TYPE<=4) [RHS<=0]` | #10590, #10641, #10655, #10656, #10666, #10667, #10735, #10842, #10857, #10873, #10901 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10676 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=12, T-OR-D<=12) [RHS<=0]` | #10819, #10902 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10946 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #11137, #11148 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11139 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #10948 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11058 `REL-L <- (LENGTH<=110, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #10949, #10977, #11035, #11177 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #10950 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10951 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #10981, #11023 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11075 `REL-L <- (ERECTED<=12, ID<=1, MATERIAL<=4, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #10952, #11151, #11166 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10953 `REL-L <- (ERECTED<=12, LOCATION<=11, MATERIAL<=4, PURPOSE<=6, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11084, #11190 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #11136 `REL-L <- (ERECTED<=8, LOCATION<=12, PURPOSE<=6, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #10954 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10959 `REL-L <- (LENGTH<=30, LOCATION<=12, TYPE<=5) [RHS<=2]` | #10960, #10961, #11015, #11029, #11052, #11071, #11115, #11169, #11240, #11241 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #10967 `REL-L <- (ERECTED<=7, LENGTH<=70, RIVER<=11) [RHS<=2]` | #10962, #11030, #11032, #11095, #11132, #11213 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10963 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #11113 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10966 `REL-L <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=70, RIVER<=11) [RHS<=2]` | #10989, #11086 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #10970 `REL-L <- (ID<=2, LENGTH<=40, RIVER<=11, SPAN<=5, TYPE<=7) [RHS<=2]` | #11147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11106 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=12, PURPOSE<=6, SPAN<=12) [RHS<=2]` | #10971, #11189 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11126 `REL-L <- (ERECTED<=12, LENGTH<=120, TYPE<=4) [RHS<=2]` | #10973, #10975, #10976, #10998, #11021, #11025, #11044, #11082, #11111, #11162, #11183, #11184 | condizione ridondante × 12 |
| RHS=REL-L, soglia 2 | #11096 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #10974, #10978, #10983, #11051, #11078, #11107, #11153, #11186 | condizione ridondante × 8 |
| RHS=REL-L, soglia 2 | #10980 `REL-L <- (ERECTED<=12, LENGTH<=70, PURPOSE<=7, RIVER<=11) [RHS<=2]` | #11001, #11004, #11050, #11163, #11167, #11185 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #11037 `REL-L <- (ERECTED<=12, ID<=1, SPAN<=5, TYPE<=4) [RHS<=2]` | #10987, #10988, #11039, #11203 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #10992 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=12, MATERIAL<=2, SPAN<=12) [RHS<=2]` | #11010, #11116, #11173, #11176 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11129 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=12) [RHS<=2]` | #10995, #11056, #11066, #11117, #11170, #11207 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11140 `REL-L <- (LENGTH<=30, LOCATION<=12, MATERIAL<=4) [RHS<=2]` | #10996 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10997 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, PURPOSE<=6, RIVER<=11) [RHS<=2]` | #11101, #11159 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11018 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=11, SPAN<=12) [RHS<=2]` | #11003, #11074 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11008 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=5) [RHS<=2]` | #11048, #11076 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11012 `REL-L <- (LENGTH<=70, MATERIAL<=4, RIVER<=11, TYPE<=5) [RHS<=2]` | #11013, #11043, #11149, #11216 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 2 | #11014 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #11097 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11214 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=12, SPAN<=12) [RHS<=2]` | #11019, #11182 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11022 `REL-L <- (ERECTED<=0, PURPOSE<=6, RIVER<=11) [RHS<=2]` | #11024, #11046 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11141 `REL-L <- (LENGTH<=70, LOCATION<=4, MATERIAL<=4) [RHS<=2]` | #11031, #11215 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11038 `REL-L <- (CLEAR-G<=12, LENGTH<=70, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #11201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11204 `REL-L <- (ERECTED<=5, LOCATION<=1) [RHS<=2]` | #11047, #11192, #11228 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11049 `REL-L <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #11072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11057 `REL-L <- (LENGTH<=20, MATERIAL<=2, PURPOSE<=7, T-OR-D<=12) [RHS<=2]` | #11208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11127 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=110, LOCATION<=12) [RHS<=2]` | #11065 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11130 `REL-L <- (CLEAR-G<=12, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #11067, #11131, #11172, #11236 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11077 `REL-L <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=70, LOCATION<=6) [RHS<=2]` | #11145, #11220 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11138 `REL-L <- (ERECTED<=12, RIVER<=11, SPAN<=12, TYPE<=4) [RHS<=2]` | #11079 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11081 `REL-L <- (ERECTED<=7, ID<=1, LENGTH<=120, RIVER<=11) [RHS<=2]` | #11142, #11198 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11099 `REL-L <- (LANES<=1.2, LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #11085, #11168, #11197, #11235 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11093 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=120, RIVER<=11, SPAN<=5) [RHS<=2]` | #11209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11105 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=11, SPAN<=12) [RHS<=2]` | #11227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11109 `REL-L <- (CLEAR-G<=12, LANES<=1.2, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11143 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, RIVER<=11) [RHS<=2]` | #11226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11160 `REL-L <- (ERECTED<=5, LOCATION<=4, MATERIAL<=4, T-OR-D<=12) [RHS<=2]` | #11164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11165 `REL-L <- (LENGTH<=70, MATERIAL<=4, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #11195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11210 `REL-L <- (ERECTED<=8, PURPOSE<=6, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11171 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11188 `REL-L <- (ERECTED<=12, LOCATION<=12, SPAN<=12, TYPE<=4) [RHS<=2]` | #11180 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11193 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=12) [RHS<=2]` | #11229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11199 `REL-L <- (ERECTED<=0, LOCATION<=12, PURPOSE<=6) [RHS<=2]` | #11231 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11512 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, SPAN<=5) [RHS<=1]` | #11247, #11405, #11608 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #11248 `REL-L <- (CLEAR-G<=12, ERECTED<=0, ID<=2, TYPE<=4) [RHS<=1]` | #11283, #11285, #11291, #11305, #11307, #11322, #11332, #11336, #11381, #11385, #11443, #11457, #11524, #11556, #11568, #11583, #11592, #11595, #11597, #11629, #11646, #11662, #11675, #11676, #11687 | a parità di distanza, si tiene la prima nell'ordine del file × 14; condizione ridondante × 11 |
| RHS=REL-L, soglia 1 | #11275 `REL-L <- (ERECTED<=12, ID<=1, LOCATION<=12, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=1]` | #11249, #11399, #11425, #11543, #11545 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11431 `REL-L <- (LENGTH<=60, LOCATION<=3, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #11250, #11326, #11403, #11421, #11433, #11452, #11502, #11507, #11535, #11546, #11565, #11571, #11574, #11575, #11577, #11600, #11706 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=REL-L, soglia 1 | #11368 `REL-L <- (ERECTED<=12, LANES<=1.2, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #11251, #11327, #11366, #11373, #11374, #11375, #11383, #11387, #11389, #11400, #11420, #11422, #11451, #11455, #11456, #11462, #11473, #11475, #11494, #11503, #11506, #11536, #11540, #11547, #11548, #11554, #11563, #11601, #11632, #11635, #11636, #11638, #11670, #11671, #11673, #11674, #11682, #11707, #11708, #11709 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 1 | #11253 `REL-L <- (CLEAR-G<=12, ERECTED<=12, ID<=1, LANES<=1.2, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=1]` | #11695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11320 `REL-L <- (ERECTED<=0, LANES<=1.2, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=1]` | #11264, #11272, #11335, #11391, #11435, #11479, #11480, #11492, #11521, #11522, #11619, #11672, #11697 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #11273 `REL-L <- (ERECTED<=12, ID<=1, LOCATION<=3, PURPOSE<=6, SPAN<=12, TYPE<=4) [RHS<=1]` | #11276, #11277, #11360, #11362, #11407, #11463 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11667 `REL-L <- (ERECTED<=0, LOCATION<=1) [RHS<=1]` | #11286, #11317, #11321, #11325, #11329, #11377, #11379, #11382, #11388, #11397, #11406, #11450, #11483, #11491, #11570, #11584, #11585, #11587, #11594, #11606, #11610, #11611, #11630, #11639, #11640, #11653, #11702 | condizione ridondante × 27 |
| RHS=REL-L, soglia 1 | #11287 `REL-L <- (ERECTED<=12, ID<=1, LOCATION<=3, T-OR-D<=12, TYPE<=4) [RHS<=1]` | #11411, #11415, #11434, #11438, #11487, #11513, #11650, #11652, #11661 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #11464 `REL-L <- (ERECTED<=3, LANES<=1.2, LOCATION<=1) [RHS<=1]` | #11288, #11289, #11290, #11306, #11324, #11350, #11378, #11380, #11410, #11414, #11436, #11437, #11465, #11471, #11484, #11520, #11530, #11582, #11588, #11590, #11596, #11631, #11641, #11642, #11651, #11658, #11660, #11677 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #11318 `REL-L <- (CLEAR-G<=12, ERECTED<=12, ID<=1, PURPOSE<=5, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=1]` | #11310, #11311, #11319, #11578, #11579 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11312 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #11313, #11314, #11330, #11331, #11430, #11432, #11439, #11440, #11564, #11605, #11669 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #11316 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=11, SPAN<=12, TYPE<=5) [RHS<=1]` | #11444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11392 `REL-L <- (ERECTED<=5, ID<=1, LANES<=1.2, RIVER<=11, SPAN<=12, TYPE<=4) [RHS<=1]` | #11395, #11427, #11496 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11393 `REL-L <- (ERECTED<=12, ID<=1, LANES<=1.2, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=1]` | #11394, #11497, #11696 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11408 `REL-L <- (ERECTED<=5, ID<=1, LANES<=1.2, LOCATION<=12, PURPOSE<=5, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11409, #11567 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11654 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=8, SPAN<=5, TYPE<=5) [RHS<=1]` | #11412, #11485, #11519, #11655 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11656 `REL-L <- (ERECTED<=1, ID<=1, LOCATION<=12, SPAN<=5, TYPE<=5) [RHS<=1]` | #11413, #11486 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11542 `REL-L <- (ERECTED<=5, ID<=1, PURPOSE<=6, RIVER<=11, SPAN<=12, TYPE<=5) [RHS<=1]` | #11424, #11598, #11599, #11618, #11620 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11470 `REL-L <- (ERECTED<=5, ID<=1, LANES<=1.2, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=1]` | #11472, #11514, #11515, #11517, #11569 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11609 `REL-L <- (ERECTED<=1, ID<=1, LANES<=1.2, LOCATION<=12, T-OR-D<=12) [RHS<=1]` | #11488, #11657 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11589 `REL-L <- (ERECTED<=0, LANES<=1.2, LOCATION<=4, T-OR-D<=12) [RHS<=1]` | #11518, #11659, #11704 | condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #11799 `REL-L <- (ERECTED<=12, ID<=3, LENGTH<=120, LOCATION<=3, TYPE<=4) [RHS<=0]` | #11727, #11830, #11835, #11838, #11846, #11848, #11872, #11898, #11936, #11944, #11951, #11966, #11995, #12038, #12039, #12064, #12068, #12086, #12133, #12139, #12160, #12161, #12172, #12214, #12216, #12217, #12222, #12226, #12233, #12239, #12241, #12262, #12264, #12265, #12267, #12269, #12285, #12287, #12294, #12328, #12329, #12353, #12356, #12358, #12387, #12397, #12467, #12471, #12473, #12474, #12476, #12479, #12497 | condizione ridondante × 44; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=REL-L, soglia 0 | #12376 `REL-L <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=60, LOCATION<=3, TYPE<=5) [RHS<=0]` | #11730, #11790, #11823, #11833, #11836, #11840, #11853, #11854, #11901, #11942, #11945, #11970, #11981, #11983, #11984, #12066, #12069, #12087, #12135, #12158, #12282, #12377, #12383, #12445, #12537 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #12136 `REL-L <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=4, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #11740, #11770, #11791, #12003, #12145, #12146, #12186, #12207, #12308, #12350, #12389, #12527 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 0 | #11813 `REL-L <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #11814, #12340 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #12189 `REL-L <- (LENGTH<=120, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #11929, #12126, #12203 | condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #12138 `REL-L <- (CLEAR-G<=12, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #12426 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #12375 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, LOCATION<=2, TYPE<=4) [RHS<=0]` | #12281, #12283, #12286, #12315, #12386, #12416, #12444, #12535 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #12570 `TYPE <- (CLEAR-G<=12, ID<=1, LOCATION<=2) [RHS<=8]` | #12567 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 4843 | `PURPOSE <- (SPAN<=12) [RHS<=8]` | 88 |
| 4849 | `PURPOSE <- (LANES<=1.2) [RHS<=8]` | 62 |

Copertura: Cov(A→B) = 66.23%, Cov(B→A) = 100.00%; il minimo è 66.23%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 14711 a 13309 regole riduce il termine quadratico di circa **1.2 volte** ((14711/13309)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 12974 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_14_2/soglia_12/rfd_potate_bridges_14_2_soglia_12.csv`
