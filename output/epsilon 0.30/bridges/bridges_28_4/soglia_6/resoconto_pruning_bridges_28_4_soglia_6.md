# Potatura semantica delle RFD — bridges_28_4, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_bridges.csv`
- Dataset: `bridges_28_4.csv`
- Tolleranza sulle coperture: epsilon = 0.3
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5381 |
| RFD dopo il pruning | 4618 |
| RFD rimosse | 763 |
| Riduzione | 14.2% |
| Gruppi (RHS, soglia RHS) | 38 |
| Cluster totali | 4618 |
| Cluster con più di una RFD | 124 |
| Cluster da una sola RFD | 4494 |
| RFD con donor set vuoto (non fuse) | 4411 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.36x |

## Lettura del risultato

La riduzione è 14.2% (763 regole su 5381). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 124 cluster fusi la copertura reciproca minima è 0.7143, sopra la soglia 0.70.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 5 regole; rappresentante scelta: #3217 `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3030 | `T-OR-D <- (CLEAR-G<=6, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | 3 | 9 | 0.6222 | 0.1111 | sbilanciata (somma distanze 0.6222 contro 0.5111) |
| 3095 | `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6, RIVER<=6) [RHS<=0]` | 4 | 9 | 0.5111 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 3217 | `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | 3 | 9 | 0.5111 | 0.0000 | **rappresentante** |

La regola #3095 ha 4 attributi LHS contro 3 di #3217, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 11 regole; rappresentante scelta: #2940 `T-OR-D <- (LANES<=0.6, LENGTH<=10, LOCATION<=6, PURPOSE<=6) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 2940 | `T-OR-D <- (LANES<=0.6, LENGTH<=10, LOCATION<=6, PURPOSE<=6) [RHS<=0]` | 4 | 5 | 1.1000 | 0.0000 | **rappresentante** |
| 3111 | `T-OR-D <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, REL-L<=1) [RHS<=0]` | 4 | 6 | 1.8667 | 0.2000 | sbilanciata (somma distanze 1.8667 contro 1.1000) |
| 3199 | `T-OR-D <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, LOCATION<=2) [RHS<=0]` | 4 | 6 | 1.7667 | 0.2000 | sbilanciata (somma distanze 1.7667 contro 1.1000) |

Tra le regole rimaste a parità di dimensionalità (4 attributi), #2940 ha la somma di distanze minima (1.1000). Le regole con lo stesso insieme LHS del rappresentante possono avere lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi con punteggio più alto sono: nessuno; il più sbilanciato è #3111 (1.8667). L'insieme esatto degli attributi degli estremi può essere diverso: il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 6 | #818 `LOCATION <- (ERECTED<=1, ID<=1, LANES<=0.6, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=6]` | #745, #746, #812, #813, #814, #836, #840, #841, #894, #895, #901, #911, #912, #913, #929, #930, #931 | condizione ridondante × 17 |
| RHS=LOCATION, soglia 6 | #873 `LOCATION <- (ERECTED<=3, LANES<=0.6, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #935 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #936 `LOCATION <- (ERECTED<=0, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=5]` | #939, #941, #950, #952, #953, #955, #969, #974, #979, #982, #983, #984, #986, #988, #990, #996, #997, #1003, #1004, #1007, #1008, #1009, #1010, #1011, #1036, #1037, #1039, #1042, #1045, #1060, #1065 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #1005 `LOCATION <- (ERECTED<=2, LANES<=0.6, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=5]` | #1040, #1041 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 6 | #1380 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #1385, #1391, #1408 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #1440 `PURPOSE <- (ERECTED<=1, ID<=1, LOCATION<=4, REL-L<=0) [RHS<=4]` | #1418, #1441 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #1448 `PURPOSE <- (ID<=1, LANES<=0.6, LENGTH<=60, LOCATION<=4) [RHS<=0]` | #1596 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1607 `PURPOSE <- (LANES<=0.6, LENGTH<=60, LOCATION<=0) [RHS<=0]` | #1453, #1527, #1532, #1563, #1669, #1680, #1687, #1772, #1810, #1814 | condizione ridondante × 10 |
| RHS=PURPOSE, soglia 0 | #1467 `PURPOSE <- (ERECTED<=1, ID<=1, LOCATION<=5, REL-L<=0, SPAN<=6) [RHS<=0]` | #1528, #1549, #1629, #1800 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #1588 `PURPOSE <- (ID<=1, LENGTH<=40, LOCATION<=5, MATERIAL<=2) [RHS<=0]` | #1524, #1541, #1616, #1621, #1631, #1663, #1674, #1701, #1738, #1743, #1788, #1836 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1581 `PURPOSE <- (LANES<=0.6, LENGTH<=60, LOCATION<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #1555, #1583, #1606, #1690, #1799 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=PURPOSE, soglia 0 | #1664 `PURPOSE <- (LANES<=0.6, LOCATION<=0, MATERIAL<=4) [RHS<=0]` | #1558, #1598, #1749, #1784, #1811, #1838 | condizione ridondante × 6 |
| RHS=PURPOSE, soglia 0 | #1678 `PURPOSE <- (ID<=1, LANES<=0.6, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #1639, #1679, #1764 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1659 `PURPOSE <- (ID<=1, LANES<=0.6, LOCATION<=2, MATERIAL<=2, SPAN<=6, T-OR-D<=6) [RHS<=0]` | #1797, #1798, #1832 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #1693 `PURPOSE <- (ID<=1, LANES<=0.6, LENGTH<=60, LOCATION<=5, MATERIAL<=4) [RHS<=0]` | #1824 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1816 `PURPOSE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, LOCATION<=3) [RHS<=0]` | #1837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2256 `LANES <- (CLEAR-G<=6, ERECTED<=1, LOCATION<=4, SPAN<=6, TYPE<=5) [RHS<=0]` | #2031, #2100, #2103, #2157, #2259 | condizione ridondante × 5 |
| RHS=LANES, soglia 0 | #2132 `LANES <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LOCATION<=6, TYPE<=6) [RHS<=0]` | #2032, #2355 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #2051 `LANES <- (CLEAR-G<=6, ERECTED<=6, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2040, #2066, #2131, #2291, #2367 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #2333 `LANES <- (CLEAR-G<=6, ERECTED<=0, LOCATION<=4, TYPE<=5) [RHS<=0]` | #2046, #2072, #2074, #2081, #2101, #2146, #2166, #2173, #2178, #2179, #2189, #2191, #2197, #2198, #2220, #2245, #2251, #2275, #2339, #2340, #2358, #2359, #2360 | condizione ridondante × 23 |
| RHS=LANES, soglia 0 | #2272 `LANES <- (CLEAR-G<=6, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #2369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2841 `CLEAR-G <- (ERECTED<=6, LENGTH<=0) [RHS<=0]` | #2392, #2411, #2442, #2450, #2464, #2512, #2571, #2644, #2738, #2782 | condizione ridondante × 10 |
| RHS=CLEAR-G, soglia 0 | #2406 `CLEAR-G <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=0]` | #2393, #2395, #2396, #2397, #2413, #2434, #2435, #2451, #2452, #2470, #2471, #2472, #2473, #2475, #2504, #2546, #2560, #2594, #2616, #2631, #2632, #2724, #2725, #2742, #2757, #2796, #2818 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #2394 `CLEAR-G <- (LENGTH<=40, LOCATION<=6, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2414, #2419, #2561, #2589, #2743 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2469 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | #2432, #2480, #2481, #2482, #2577, #2591, #2595, #2663, #2681, #2682, #2704, #2791, #2792 | condizione ridondante × 13 |
| RHS=CLEAR-G, soglia 0 | #2837 `CLEAR-G <- (LANES<=0.6, LENGTH<=40, LOCATION<=4, TYPE<=4) [RHS<=0]` | #2436, #2437, #2443, #2444, #2457, #2497, #2498, #2499, #2500, #2514, #2519, #2520, #2526, #2550, #2551, #2552, #2596, #2597, #2618, #2619, #2627, #2688, #2689, #2711, #2712, #2722, #2723, #2746, #2747, #2748, #2754, #2767, #2771, #2800 | condizione ridondante × 34 |
| RHS=CLEAR-G, soglia 0 | #2505 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #2547, #2716, #2750, #2751 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #3089 `T-OR-D <- (CLEAR-G<=6, ID<=1, LANES<=0.6, LOCATION<=4, REL-L<=1, SPAN<=5) [RHS<=0]` | #2843, #3125 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2940 `T-OR-D <- (LANES<=0.6, LENGTH<=10, LOCATION<=6, PURPOSE<=6) [RHS<=0]` | #2844, #2885, #2897, #2999, #3022, #3111, #3113, #3114, #3148, #3199 | condizione ridondante × 7; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2854 `T-OR-D <- (LENGTH<=40, LOCATION<=6, TYPE<=4) [RHS<=0]` | #2845, #2918, #2984, #3072 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2846 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=6, SPAN<=5) [RHS<=0]` | #2974, #3073, #3079, #3138, #3149, #3153, #3207, #3218 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2847 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=6) [RHS<=0]` | #3216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2848 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #3198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2849 `T-OR-D <- (CLEAR-G<=6, ERECTED<=4, LANES<=0.6, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #2850, #3023, #3024, #3025, #3067, #3136, #3137 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=T-OR-D, soglia 0 | #2852 `T-OR-D <- (LANES<=0.6, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #3139, #3168 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2853 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=6) [RHS<=0]` | #2860, #2925, #2943, #3038, #3208, #3209, #3210 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2855 `T-OR-D <- (LENGTH<=0, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2856, #2985, #3194 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3140 `T-OR-D <- (ERECTED<=3, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #2857, #2864, #2867, #2876, #2905, #2935, #2971, #2982, #3012, #3074, #3157, #3201 | condizione ridondante × 12 |
| RHS=T-OR-D, soglia 0 | #2868 `T-OR-D <- (ERECTED<=4, LOCATION<=3, PURPOSE<=6, REL-L<=0, SPAN<=6) [RHS<=0]` | #2858, #2865, #2880, #2916, #2920, #2931, #2934, #2936, #2950, #2951, #2952, #2954, #2978, #2986, #3001, #3002, #3057, #3059, #3086, #3103, #3104, #3107, #3150, #3158, #3191, #3195, #3212 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=T-OR-D, soglia 0 | #2859 `T-OR-D <- (LANES<=0.6, LENGTH<=20, PURPOSE<=6, RIVER<=6, SPAN<=5) [RHS<=0]` | #3029, #3186 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #2908 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=6, SPAN<=6) [RHS<=0]` | #2866, #2882, #2887, #2888, #2890, #2893, #2895, #2917, #2948, #2949, #2964, #2973, #2993, #3000, #3003, #3041, #3042, #3043, #3069, #3070, #3087, #3142, #3169, #3181, #3182, #3187, #3188, #3202, #3225, #3226 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=T-OR-D, soglia 0 | #3141 `T-OR-D <- (ERECTED<=3, LOCATION<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #2869, #2875, #2919, #2932, #2933, #2975, #2977, #2987, #2988, #3088, #3093, #3131, #3152, #3203 | condizione ridondante × 14 |
| RHS=T-OR-D, soglia 0 | #2870 `T-OR-D <- (ID<=1, LANES<=0.6, PURPOSE<=6, REL-L<=1, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=0]` | #3105 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3026 `T-OR-D <- (LANES<=0.6, LENGTH<=60, RIVER<=1, TYPE<=5) [RHS<=0]` | #2874, #3021, #3027, #3054, #3055, #3130, #3162, #3163, #3221, #3222 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #2878 `T-OR-D <- (CLEAR-G<=6, LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=0]` | #3185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2879 `T-OR-D <- (ID<=2, LENGTH<=30, SPAN<=5, TYPE<=4) [RHS<=0]` | #3204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2884 `T-OR-D <- (ID<=1, LENGTH<=30, REL-L<=1) [RHS<=0]` | #3045 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3205 `T-OR-D <- (ID<=1, LANES<=0.6, LENGTH<=50, SPAN<=5) [RHS<=0]` | #2889, #3039 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2891 `T-OR-D <- (CLEAR-G<=6, LENGTH<=40, LOCATION<=5, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #3090 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2892 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #3015 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2906 `T-OR-D <- (CLEAR-G<=6, LENGTH<=20, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #2899, #2938 | sbilanciata × 2 |
| RHS=T-OR-D, soglia 0 | #2904 `T-OR-D <- (LENGTH<=10, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #2980, #3184 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2910 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #2911, #2921, #2953, #2972, #3066, #3170 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #3165 `T-OR-D <- (ERECTED<=6, LENGTH<=50, REL-L<=1) [RHS<=0]` | #2912, #2962, #2981, #3166 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3062 `T-OR-D <- (LANES<=0.6, LENGTH<=60, LOCATION<=2, SPAN<=5) [RHS<=0]` | #2913, #3028, #3063, #3206 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=T-OR-D, soglia 0 | #2991 `T-OR-D <- (ID<=1, LANES<=0.6, LENGTH<=50, REL-L<=0) [RHS<=0]` | #2923, #2944 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2945 `T-OR-D <- (CLEAR-G<=6, LENGTH<=40, LOCATION<=2, PURPOSE<=6) [RHS<=0]` | #3033 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3217 `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #2946, #3030, #3095, #3211 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #2947 `T-OR-D <- (ERECTED<=0, ID<=1, SPAN<=6, TYPE<=4) [RHS<=0]` | #3051 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2955 `T-OR-D <- (CLEAR-G<=6, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #2994, #3020, #3053 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #2959 `T-OR-D <- (LANES<=0.6, LOCATION<=0, REL-L<=1, SPAN<=6) [RHS<=0]` | #3060, #3081 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #3065 `T-OR-D <- (LENGTH<=20, LOCATION<=4, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #2961 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3214 `T-OR-D <- (CLEAR-G<=6, LENGTH<=10, TYPE<=5) [RHS<=0]` | #2963, #3040, #3155 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #2969 `T-OR-D <- (LENGTH<=0, TYPE<=4) [RHS<=0]` | #3154, #3197, #3213 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #3220 `T-OR-D <- (LANES<=0.6, LENGTH<=60, LOCATION<=6, TYPE<=4) [RHS<=0]` | #2970, #3120 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2992 `T-OR-D <- (ID<=1, LANES<=0.6, LENGTH<=40, REL-L<=1) [RHS<=0]` | #3068 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2996 `T-OR-D <- (LANES<=0.6, LENGTH<=10, LOCATION<=4) [RHS<=0]` | #3200 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3009 `T-OR-D <- (LENGTH<=10, LOCATION<=4, SPAN<=5) [RHS<=0]` | #3034 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3016 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=6, REL-L<=1) [RHS<=0]` | #3071, #3110, #3135, #3164 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #3116 `T-OR-D <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=50, TYPE<=4) [RHS<=0]` | #3035, #3117 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3064 `T-OR-D <- (LENGTH<=40, LOCATION<=2, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #3115, #3173 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3118 `T-OR-D <- (LANES<=0.6, LENGTH<=60, REL-L<=1, TYPE<=4) [RHS<=0]` | #3085, #3100, #3119 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3102 `T-OR-D <- (ERECTED<=1, LANES<=0.6, SPAN<=5, TYPE<=4) [RHS<=0]` | #3179 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3122 `T-OR-D <- (LANES<=0.6, LENGTH<=60, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=0]` | #3129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #3230 `MATERIAL <- (TYPE<=6) [RHS<=5]` | #3233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3246 `MATERIAL <- (ID<=1, LENGTH<=60, LOCATION<=6, REL-L<=0) [RHS<=3]` | #3255, #3265, #3350, #3360 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 3 | #3252 `MATERIAL <- (CLEAR-G<=6, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #3282, #3348 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3254 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=6) [RHS<=3]` | #3313 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3259 `MATERIAL <- (LENGTH<=20, LOCATION<=6, REL-L<=0) [RHS<=3]` | #3279 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3264 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #3286 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3273 `MATERIAL <- (ERECTED<=6, ID<=1, LOCATION<=1, PURPOSE<=6) [RHS<=3]` | #3342, #3345 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #3319 `MATERIAL <- (CLEAR-G<=6, LENGTH<=30, PURPOSE<=6, TYPE<=6) [RHS<=3]` | #3274 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3278 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, SPAN<=5) [RHS<=3]` | #3326 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3331 `MATERIAL <- (ID<=1, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=5) [RHS<=3]` | #3283, #3284, #3307, #3349 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #3296 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, REL-L<=0, SPAN<=5) [RHS<=3]` | #3338, #3343 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3303 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, RIVER<=6, SPAN<=3) [RHS<=3]` | #3304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3377 `MATERIAL <- (CLEAR-G<=6, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #3378, #3665 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3512 `MATERIAL <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=0]` | #3386, #3470, #3577, #3656, #3673, #3680 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #3420 `MATERIAL <- (ERECTED<=6, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #3387, #3388, #3410, #3422, #3517, #3518, #3571, #3666 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3390 `MATERIAL <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=0]` | #3391, #3413, #3425, #3497, #3541, #3643, #3650 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #3469 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, REL-L<=1, SPAN<=5) [RHS<=0]` | #3394, #3489, #3537, #3564, #3623, #3667, #3676 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #3401 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=1, TYPE<=5) [RHS<=0]` | #3407 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3440 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, RIVER<=6) [RHS<=0]` | #3409, #3421, #3436, #3471, #3522, #3562, #3565, #3626, #3645 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #3412 `MATERIAL <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=5) [RHS<=0]` | #3414, #3644 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3664 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #3417, #3465, #3467, #3535, #3621 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #3418 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3659 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3683 `MATERIAL <- (LANES<=0.6, LENGTH<=40, LOCATION<=4, TYPE<=4) [RHS<=0]` | #3474, #3611 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3491 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=0]` | #3492 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3549 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, REL-L<=0, RIVER<=6) [RHS<=0]` | #3560, #3589, #3590 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3561 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, REL-L<=6, TYPE<=5) [RHS<=0]` | #3563 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3795 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #3686, #3689, #3692, #3694, #3696, #3697, #3699, #3701, #3703, #3710, #3712, #3713, #3714, #3716, #3717, #3722, #3723, #3725, #3726, #3727, #3731, #3732, #3733, #3737, #3738, #3743, #3744, #3747, #3749, #3750, #3752, #3753, #3754, #3755, #3759, #3761, #3762, #3764, #3766, #3772, #3774, #3776, #3777, #3778, #3781, #3782, #3788, #3789, #3798, #3799, #3806, #3807, #3808, #3809, #3812, #3814, #3819, #3822, #3832, #3837, #3843, #3848 | condizione ridondante × 62 |
| RHS=SPAN, soglia 6 | #3739 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #3687, #3690, #3691, #3706, #3707, #3708, #3770, #3771, #3816, #3841 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #3830 `SPAN <- (LANES<=0.6, LENGTH<=60) [RHS<=6]` | #3693, #3742, #3784, #3794 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #3849 `SPAN <- (ERECTED<=6, LENGTH<=60) [RHS<=6]` | #3698, #3803 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3783 `SPAN <- (CLEAR-G<=6, ERECTED<=0, LOCATION<=6) [RHS<=6]` | #3702, #3709, #3790, #3801, #3810, #3813, #3818, #3821, #3824, #3834, #3840 | condizione ridondante × 11 |
| RHS=SPAN, soglia 6 | #3724 `SPAN <- (ERECTED<=0, RIVER<=6) [RHS<=6]` | #3705, #3718, #3720, #3721, #3797, #3847 | condizione ridondante × 6 |
| RHS=SPAN, soglia 6 | #3804 `SPAN <- (ID<=1, LENGTH<=60, TYPE<=5) [RHS<=6]` | #3728, #3828, #3842 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3833 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=3, REL-L<=1) [RHS<=6]` | #3745, #3746, #3748, #3760, #3763, #3765, #3767, #3773, #3775, #3780, #3786, #3787, #3792, #3802, #3811, #3815, #3820, #3823, #3838, #3850 | condizione ridondante × 20 |
| RHS=SPAN, soglia 6 | #3785 `SPAN <- (ERECTED<=4, ID<=1, LANES<=0.6, MATERIAL<=2, PURPOSE<=6, RIVER<=6, T-OR-D<=6) [RHS<=6]` | #3817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 4 | #3853 `SPAN <- (ERECTED<=0, LENGTH<=60) [RHS<=4]` | #3851, #3852 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #3861 `SPAN <- (ERECTED<=0, LANES<=0.6, LOCATION<=2) [RHS<=0]` | #3857, #3858, #3867, #3868, #3869, #3872, #3874, #3875, #3876, #3877, #3878, #3884, #3889, #3892, #3893, #3895, #3896, #3897, #3903, #3904, #3906, #3907, #3908, #3909, #3916, #3919, #3920, #3923, #3925, #3926, #3931, #3932, #3933, #3934, #3935, #3936, #3938, #3943, #3944, #3951, #3957, #3958, #3959, #3960, #3965, #3966, #3967, #3972, #3978, #3982, #3984, #3993, #3996, #3997, #4001, #4002, #4005, #4009, #4011, #4018, #4019, #4028, #4031, #4034, #4037, #4038, #4041, #4042, #4044, #4051, #4056, #4057, #4067, #4077, #4080, #4082, #4087 | condizione ridondante × 73; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=SPAN, soglia 0 | #3880 `SPAN <- (ERECTED<=0, LENGTH<=60, RIVER<=6) [RHS<=0]` | #3879, #3913, #3976, #3986, #4023, #4025, #4036, #4047, #4050, #4066 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=SPAN, soglia 0 | #3950 `SPAN <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LOCATION<=6) [RHS<=0]` | #3963, #3971, #3974, #3980, #3983, #3988, #3995, #4010, #4033, #4054, #4065, #4069, #4079, #4081, #4086 | condizione ridondante × 15 |
| RHS=REL-L, soglia 2 | #4088 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #4130, #4142 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4091 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4100 `REL-L <- (CLEAR-G<=6, LANES<=0.6, RIVER<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4106 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4177, #4197 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4116 `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4122 `REL-L <- (CLEAR-G<=6, LENGTH<=10, SPAN<=5, TYPE<=6) [RHS<=2]` | #4123, #4165 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4215 `REL-L <- (CLEAR-G<=6, LENGTH<=60, RIVER<=6, TYPE<=5) [RHS<=2]` | #4151, #4236 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #4380 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, SPAN<=5) [RHS<=1]` | #4246, #4320, #4427 | condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #4526 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=1, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #4710, #4727, #4745, #4770 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #4913 `TYPE <- (ID<=1, LOCATION<=0, SPAN<=6) [RHS<=6]` | #4840, #4863, #4864, #4887, #4897, #4908, #4949, #4976, #4998 | condizione ridondante × 9 |
| RHS=TYPE, soglia 6 | #4968 `TYPE <- (ID<=2, LANES<=0.6, LOCATION<=0, REL-L<=0, SPAN<=6) [RHS<=6]` | #4995, #4999 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 3229 | `MATERIAL <- (T-OR-D<=6) [RHS<=5]` | 177 |
| 3230 | `MATERIAL <- (TYPE<=6) [RHS<=5]` | 283 |

Copertura: Cov(A→B) = 64.16%, Cov(B→A) = 54.15%; il minimo è 54.15%, sotto la soglia 70%. Le soglie selezionano donatori troppo diversi: restano separate.


## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5381 a 4618 regole riduce il termine quadratico di circa **1.4 volte** ((5381/4618)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 4411 regole hanno donor set vuoto: nessuna coppia asimmetrica soddisfa il LHS, oppure il RHS non ha valori mancanti su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/epsilon 0.30/bridges/bridges_28_4/soglia_6/rfd_potate_bridges_28_4_soglia_6.csv`
