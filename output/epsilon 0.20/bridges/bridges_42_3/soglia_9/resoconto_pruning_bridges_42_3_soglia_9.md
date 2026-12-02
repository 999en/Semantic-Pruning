# Potatura semantica delle RFD — bridges_42_3, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_bridges.csv`
- Dataset: `bridges_42_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 8961 |
| RFD dopo il pruning | 5934 |
| RFD rimosse | 3027 |
| Riduzione | 33.8% |
| Gruppi (RHS, soglia RHS) | 47 |
| Cluster totali | 5934 |
| Cluster con più di una RFD | 443 |
| Cluster da una sola RFD | 5491 |
| RFD con donor set vuoto (non fuse) | 5271 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.28x |

## Lettura del risultato

La riduzione è 33.8% (3027 regole su 8961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 443 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=TYPE, soglia RHS=7. Cluster di 13 regole; rappresentante scelta: #7777 `TYPE <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 7768 | `TYPE <- (LENGTH<=90, LOCATION<=9, MATERIAL<=4, PURPOSE<=6, RIVER<=9) [RHS<=7]` | 5 | 11 | 0.8561 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 7776 | `TYPE <- (LENGTH<=90, MATERIAL<=2, PURPOSE<=6, RIVER<=1) [RHS<=7]` | 4 | 10 | 1.4525 | 0.0909 | sbilanciata (somma distanze 1.4525 contro 0.8561) |
| 7777 | `TYPE <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=7]` | 4 | 11 | 0.8561 | 0.0000 | **rappresentante** |

La regola #7768 ha 5 attributi LHS contro 4 di #7777, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=REL-L, soglia RHS=2. Cluster di 19 regole; rappresentante scelta: #6572 `REL-L <- (ERECTED<=5, LENGTH<=90, RIVER<=9) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6572 | `REL-L <- (ERECTED<=5, LENGTH<=90, RIVER<=9) [RHS<=2]` | 3 | 4 | 2.2000 | 0.0000 | **rappresentante** |
| 6676 | `REL-L <- (ERECTED<=7, LENGTH<=30, LOCATION<=9) [RHS<=2]` | 3 | 5 | 2.6000 | 0.2000 | sbilanciata (somma distanze 2.6000 contro 2.2000) |
| 6679 | `REL-L <- (ERECTED<=7, LENGTH<=70, LOCATION<=6) [RHS<=2]` | 3 | 5 | 3.0000 | 0.2000 | sbilanciata (somma distanze 3.0000 contro 2.2000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #6572 ha la somma di distanze minima (2.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #6679 (3.0000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 9 | #1184 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=1) [RHS<=9]` | #1185, #1187, #1190 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 9 | #1191 `LOCATION <- (ERECTED<=1, LANES<=0.9, MATERIAL<=4, REL-L<=0, RIVER<=1) [RHS<=9]` | #1188, #1193, #1194 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 8 | #1203 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=1, T-OR-D<=9) [RHS<=8]` | #1206, #1207, #1214, #1215, #1222, #1228, #1232, #1237, #1238, #1255, #1256, #1259 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #1268 `LOCATION <- (ID<=1, LENGTH<=20, RIVER<=9, SPAN<=5) [RHS<=7]` | #1271, #1272, #1275, #1276, #1277, #1280, #1287, #1288, #1290, #1291, #1292, #1293, #1294, #1318, #1319, #1320, #1321, #1323, #1330, #1331, #1363, #1380, #1382, #1383, #1390, #1394, #1397, #1413, #1456, #1467, #1469, #1471, #1473 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=LOCATION, soglia 7 | #1298 `LOCATION <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=7]` | #1371, #1374, #1458, #1459 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1426 `LOCATION <- (CLEAR-G<=9, ERECTED<=2, LENGTH<=90, REL-L<=0) [RHS<=7]` | #1299, #1301, #1304, #1474 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #1312 `LOCATION <- (LENGTH<=90, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=7]` | #1364, #1376, #1393, #1433 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #1579 `LOCATION <- (ERECTED<=6, LENGTH<=90, REL-L<=0, RIVER<=1) [RHS<=6]` | #1496, #1506, #1522, #1524, #1540, #1562, #1564, #1585, #1598, #1700, #1703, #1740, #1750 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #1533 `LOCATION <- (LENGTH<=70, MATERIAL<=2, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #1544, #1569, #1587, #1590, #1626, #1657, #1694, #1701, #1708, #1747 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 5 |
| RHS=LOCATION, soglia 6 | #1691 `LOCATION <- (ERECTED<=3, LANES<=0.9, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #1722 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #1719 `LOCATION <- (ERECTED<=3, LANES<=0.9, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=6]` | #1769 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1900 `LOCATION <- (ERECTED<=1, ID<=1, LANES<=0.9, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=5]` | #1826, #1878, #1897, #1898 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 4 | #1988 `LOCATION <- (ERECTED<=6, ID<=1, LENGTH<=90, PURPOSE<=6, RIVER<=1) [RHS<=4]` | #1932, #1958, #1960, #1982, #1994, #2002, #2007, #2011, #2034 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 8 | #2393 `PURPOSE <- (T-OR-D<=9) [RHS<=8]` | #2394, #2397, #2398, #2399, #2401, #2402 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 7 | #2423 `PURPOSE <- (ERECTED<=3, LOCATION<=7, MATERIAL<=4) [RHS<=7]` | #2403, #2404, #2410, #2427, #2442, #2460, #2465, #2467, #2487, #2492, #2493, #2526 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 7 | #2434 `PURPOSE <- (ERECTED<=9, LENGTH<=40, TYPE<=5) [RHS<=7]` | #2408, #2457, #2530 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2422 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #2459, #2505 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2424 `PURPOSE <- (ERECTED<=4, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #2496 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2524 `PURPOSE <- (ERECTED<=2, ID<=1, RIVER<=9) [RHS<=7]` | #2426, #2468, #2477, #2502 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #2429 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #2428, #2456, #2462, #2470, #2517, #2520 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2536 `PURPOSE <- (ERECTED<=6, LOCATION<=9, SPAN<=5) [RHS<=7]` | #2440, #2454, #2455, #2534, #2546 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2449 `PURPOSE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #2514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2451 `PURPOSE <- (ERECTED<=1, ID<=1, REL-L<=0) [RHS<=7]` | #2475, #2521, #2535 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2453 `PURPOSE <- (ERECTED<=1, MATERIAL<=4, REL-L<=0) [RHS<=7]` | #2545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2463 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #2481, #2539 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #2464 `PURPOSE <- (ERECTED<=4, RIVER<=9, T-OR-D<=9, TYPE<=5) [RHS<=7]` | #2476, #2489, #2528, #2541 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2466 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #2483, #2533 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2472 `PURPOSE <- (ERECTED<=9, LOCATION<=9, MATERIAL<=2, SPAN<=9) [RHS<=7]` | #2495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2506 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #2479, #2501 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2480 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=9, TYPE<=7) [RHS<=7]` | #2500 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2486 `PURPOSE <- (ERECTED<=4, LOCATION<=9, RIVER<=9, TYPE<=5) [RHS<=7]` | #2522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2525 `PURPOSE <- (ERECTED<=4, MATERIAL<=2, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #2497 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2538 `PURPOSE <- (ERECTED<=0, MATERIAL<=4) [RHS<=7]` | #2549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #2554 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #2560, #2567, #2568, #2572, #2573, #2574, #2575, #2576, #2580, #2587, #2588 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 6 | #2570 `PURPOSE <- (ERECTED<=2, LOCATION<=2, REL-L<=0, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #2555, #2556, #2557, #2558, #2559, #2561, #2562, #2563, #2564, #2565, #2566, #2569, #2571, #2577, #2578, #2579, #2581, #2582, #2583, #2584, #2585, #2586, #2589, #2590, #2591 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=PURPOSE, soglia 4 | #2592 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #2593, #2594, #2595, #2596, #2601, #2602, #2603, #2604, #2605, #2606, #2607, #2610, #2612, #2613, #2614, #2615, #2616, #2617, #2618, #2619, #2620 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 4 | #2599 `PURPOSE <- (ERECTED<=1, LOCATION<=2, REL-L<=0, T-OR-D<=9) [RHS<=4]` | #2597, #2598, #2600, #2608, #2609, #2611, #2621 | condizione ridondante × 7 |
| RHS=PURPOSE, soglia 0 | #2823 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=9, T-OR-D<=9) [RHS<=0]` | #2623, #2624, #2625, #2642, #2643, #2673, #2674, #2725, #2726, #2755, #2756, #2757, #2775, #2776, #2777, #2778, #2779, #2786, #2789, #2790, #2792, #2793, #2794, #2812, #2813, #2826, #2834, #2835, #2836, #2839, #2840, #2842, #2843, #2844, #2845, #2879, #2907, #2908, #2909, #2938, #2976, #2977, #2985, #2986, #2987, #2988, #2989, #2990, #3010, #3011, #3015, #3016, #3017, #3018, #3039, #3041, #3044, #3045, #3130, #3131, #3134 | condizione ridondante × 60; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2644 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=9, TYPE<=5) [RHS<=0]` | #2627, #2641, #2651, #2652, #2653, #2655, #2656, #2657, #2658, #2663, #2664, #2669, #2675, #2691, #2709, #2710, #2711, #2712, #2713, #2714, #2715, #2716, #2717, #2718, #2727, #2729, #2730, #2731, #2735, #2744, #2745, #2753, #2754, #2774, #2814, #2815, #2816, #2837, #2838, #2841, #2870, #2871, #2872, #2873, #2880, #2881, #2888, #2920, #2921, #2922, #2923, #2930, #2931, #2932, #2937, #2939, #2947, #2955, #2956, #2966, #2994, #2995, #2996, #3000, #3001, #3008, #3012, #3013, #3014, #3040, #3046, #3047, #3048, #3049, #3059, #3085, #3086, #3087, #3088, #3093, #3094, #3095, #3097, #3098, #3099, #3100, #3101, #3106, #3109, #3115, #3116, #3117 | condizione ridondante × 82; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=PURPOSE, soglia 0 | #2639 `PURPOSE <- (LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=0]` | #2692, #2728, #2892, #2919, #2951 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #2887 `PURPOSE <- (ERECTED<=0, ID<=1, LOCATION<=9, MATERIAL<=4, TYPE<=7) [RHS<=0]` | #3007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 80 | #3159 `LENGTH <- (ERECTED<=0, LANES<=0.9, LOCATION<=4, PURPOSE<=6, T-OR-D<=9, TYPE<=4) [RHS<=80]` | #3160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 20 | #3251 `LENGTH <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=2, REL-L<=0, T-OR-D<=9) [RHS<=20]` | #3216, #3247, #3259, #3278, #3283, #3287, #3289 | condizione ridondante × 7 |
| RHS=LENGTH, soglia 20 | #3219 `LENGTH <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=4, PURPOSE<=6, TYPE<=4) [RHS<=20]` | #3224, #3235, #3261 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 20 | #3248 `LENGTH <- (CLEAR-G<=9, ERECTED<=1, LOCATION<=1, REL-L<=0, SPAN<=9, T-OR-D<=9) [RHS<=20]` | #3260, #3288 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LENGTH, soglia 0 | #3300 `LENGTH <- (ERECTED<=9, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #3328, #3353 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LENGTH, soglia 0 | #3307 `LENGTH <- (ERECTED<=6, ID<=1, LANES<=0.9, LOCATION<=1, PURPOSE<=6, T-OR-D<=9) [RHS<=0]` | #3313, #3337, #3338, #3341, #3352, #3406, #3410, #3411, #3418 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #4107 `LANES <- (LENGTH<=40, LOCATION<=0, PURPOSE<=6) [RHS<=0]` | #3431, #3441, #3482, #3513, #3544, #3618, #3656, #3714, #3789, #3828, #3969 | condizione ridondante × 11 |
| RHS=LANES, soglia 0 | #3459 `LANES <- (ERECTED<=3, ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #3432, #3503, #3523, #3536, #3537, #3578, #3645, #3867, #3870, #3998, #4112 | condizione ridondante × 11 |
| RHS=LANES, soglia 0 | #3522 `LANES <- (CLEAR-G<=9, ERECTED<=3, LOCATION<=1, REL-L<=0, TYPE<=4) [RHS<=0]` | #3433, #3434, #3446, #3463, #3464, #3498, #3538, #3635, #3679, #3721, #3756, #3805, #3869, #3894, #3904, #3905, #3930, #3933, #3938, #3947, #3963, #4000, #4050, #4099, #4100, #4105, #4106 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3475 `LANES <- (ERECTED<=6, LENGTH<=0, RIVER<=9) [RHS<=0]` | #3435, #3447, #3451, #3461, #3466, #3484, #3492, #3493, #3500, #3501, #3504, #3512, #3543, #3549, #3551, #3552, #3553, #3556, #3584, #3586, #3595, #3602, #3604, #3608, #3609, #3610, #3611, #3621, #3622, #3638, #3640, #3651, #3654, #3669, #3670, #3706, #3734, #3747, #3794, #3797, #3816, #3819, #3822, #3856, #3866, #3895, #3896, #3924, #3943, #3965, #3970, #3996, #4007, #4036, #4055, #4057, #4058, #4067, #4073, #4086, #4118, #4120 | condizione ridondante × 58; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LANES, soglia 0 | #3557 `LANES <- (ERECTED<=7, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3436, #3437, #3439, #3457, #3469, #3478, #3563, #3564, #3565, #3591, #3616, #3617, #3637, #3650, #3731, #3739, #3740, #3741, #3758, #3766, #3845, #3851, #3858, #3885, #3931, #3932, #3983, #3990, #4026, #4029, #4075, #4077 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3449 `LANES <- (ERECTED<=1, LENGTH<=90, SPAN<=3) [RHS<=0]` | #3438, #3440, #3462, #3474, #3477, #3489, #3559, #3571, #3588, #3643, #3667, #3668, #3692, #3772, #3949, #4003, #4010, #4028, #4083, #4088 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #3442 `LANES <- (CLEAR-G<=9, ERECTED<=1, REL-L<=1, RIVER<=1, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #3678 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3443 `LANES <- (CLEAR-G<=9, ERECTED<=1, REL-L<=1, RIVER<=9, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #3642, #3666, #3752 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #4103 `LANES <- (ERECTED<=1, LENGTH<=90, REL-L<=1, TYPE<=5) [RHS<=0]` | #3444, #3453, #3455, #3480, #3483, #3531, #3576, #3659, #3788, #3883, #3958, #4018 | condizione ridondante × 12 |
| RHS=LANES, soglia 0 | #3448 `LANES <- (ERECTED<=6, LENGTH<=20, SPAN<=5) [RHS<=0]` | #3450, #3465, #3481, #3486, #3502, #3555, #3570, #3593, #3685, #3742, #3793, #3803, #3853, #4111 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3601 `LANES <- (ERECTED<=9, LENGTH<=90, LOCATION<=3, TYPE<=5) [RHS<=0]` | #3452, #3456, #3458, #3470, #3472, #3479, #3505, #3541, #3550, #3589, #3592, #3594, #3624, #3653, #3655, #3688, #3690, #3693, #3696, #3705, #3707, #3708, #3709, #3710, #3732, #3738, #3743, #3744, #3762, #3763, #3767, #3800, #3817, #3830, #3863, #3865, #3879, #3881, #3884, #3886, #3913, #3914, #3935, #3936, #3957, #3964, #3966, #3977, #3978, #3981, #4031, #4053, #4054, #4056, #4119 | condizione ridondante × 50; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 0 | #3848 `LANES <- (ID<=1, LENGTH<=40, LOCATION<=4, PURPOSE<=6) [RHS<=0]` | #3454, #3507, #3514, #3562, #3661, #3665, #3968, #3991, #3997 | condizione ridondante × 9 |
| RHS=LANES, soglia 0 | #4008 `LANES <- (ERECTED<=2, LENGTH<=70, REL-L<=0) [RHS<=0]` | #3467, #3488, #3490, #3547, #3560, #3572, #3676, #3677, #3712, #3790, #3804, #3925, #3926, #3972, #3984, #4020, #4022, #4023, #4064, #4087, #4095 | condizione ridondante × 21 |
| RHS=LANES, soglia 0 | #3471 `LANES <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=90, LOCATION<=6, TYPE<=5) [RHS<=0]` | #3823 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #4030 `LANES <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=4, TYPE<=5) [RHS<=0]` | #3476, #3494, #3495, #3496, #3497, #3520, #3521, #3539, #3577, #3596, #3614, #3647, #3649, #3675, #3719, #3726, #3728, #3755, #3777, #3780, #3829, #3842, #3876, #3897, #3899, #3902, #3906, #3915, #3928, #3945, #3953, #3954, #3955, #3960, #3961, #3962, #3992, #4001, #4002, #4019, #4035, #4038, #4047, #4048, #4069, #4071, #4080, #4081, #4085, #4114 | condizione ridondante × 50 |
| RHS=LANES, soglia 0 | #3491 `LANES <- (ERECTED<=7, LENGTH<=30, PURPOSE<=6, RIVER<=9) [RHS<=0]` | #3485, #3689, #3691, #3694, #3695, #3699, #3798, #3820, #3821, #3826, #3862, #4065, #4066, #4068, #4074, #4110, #4117 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #4096 `LANES <- (ID<=1, LENGTH<=40, LOCATION<=0) [RHS<=0]` | #3487, #3508, #3525, #3532, #3545, #3639, #3657, #3663, #3672, #3673, #3684, #3711, #3773, #3827, #3846, #3847, #3980 | condizione ridondante × 17 |
| RHS=LANES, soglia 0 | #4006 `LANES <- (ERECTED<=0, LENGTH<=90, REL-L<=0) [RHS<=0]` | #3499, #3580, #3628, #3770, #3912, #4051, #4101 | condizione ridondante × 7 |
| RHS=LANES, soglia 0 | #3746 `LANES <- (ERECTED<=0, LENGTH<=90, LOCATION<=9) [RHS<=0]` | #3509, #3510, #3529, #3567, #3574, #3575, #3585, #3603, #3606, #3623, #3644, #3674, #3680, #3682, #3683, #3702, #3725, #3730, #3735, #3750, #3768, #3779, #3781, #3795, #3832, #3837, #3838, #3874, #3888, #3907, #3910, #3923, #3950, #4017, #4024, #4034, #4037, #4059, #4079, #4084 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #4072 `LANES <- (ID<=1, LENGTH<=90, LOCATION<=4, PURPOSE<=7, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #3515, #3516, #3632, #3662 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #3600 `LANES <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=4, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #3524, #3546, #3579, #3646, #3648, #3697, #3722, #3727, #3729, #3754, #3776, #3787, #3810, #3833, #3873, #3877, #3898, #3900, #3903, #3916, #3929, #3946, #3999, #4113 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 0 | #3813 `LANES <- (ERECTED<=7, ID<=1, LENGTH<=90, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #3526 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3844 `LANES <- (ERECTED<=5, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=0]` | #3527, #3528, #3533, #3658, #3737, #3761, #3765, #3809, #3825, #3852, #4014, #4078, #4090, #4109 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3534 `LANES <- (ERECTED<=7, LENGTH<=70, MATERIAL<=4, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #3631, #3824, #4032 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3542 `LANES <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=90, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #3590, #3850 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3569 `LANES <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=2, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #3598, #3633, #3716, #3718, #3778, #3855, #3868, #3890, #3891, #3892, #3919, #3940, #4098 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #4108 `LANES <- (LENGTH<=0, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #3581, #3582, #3620, #3703, #3937, #4033, #4040, #4041, #4042, #4044, #4045, #4093 | condizione ridondante × 12 |
| RHS=LANES, soglia 0 | #3973 `LANES <- (LENGTH<=0, LOCATION<=9, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #3583, #3634, #3715, #3802, #3831, #3887, #4102 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3784 `LANES <- (LENGTH<=40, LOCATION<=4, PURPOSE<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #3599, #3785, #3799, #3917, #3985 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3939 `LANES <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=4, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #3612 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3619 `LANES <- (LENGTH<=20, LOCATION<=2, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3757, #4043, #4094 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #3625 `LANES <- (ERECTED<=7, ID<=1, LENGTH<=30, PURPOSE<=7, RIVER<=9) [RHS<=0]` | #3920, #4061, #4063 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3636 `LANES <- (ERECTED<=5, LENGTH<=90, MATERIAL<=4, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #3629, #3759, #3989, #4076 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3760 `LANES <- (ERECTED<=7, LENGTH<=70, PURPOSE<=6, REL-L<=9, SPAN<=3) [RHS<=0]` | #3630 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3641 `LANES <- (CLEAR-G<=9, ERECTED<=0, ID<=1, REL-L<=0, RIVER<=9, SPAN<=5) [RHS<=0]` | #3791, #3806, #3857, #3901, #4070 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #3796 `LANES <- (ERECTED<=9, LENGTH<=10, TYPE<=5) [RHS<=0]` | #3652, #3704, #3769, #3807, #3854, #3864, #3880, #3908, #3934, #3944, #3986, #4060 | condizione ridondante × 12 |
| RHS=LANES, soglia 0 | #4116 `LANES <- (ERECTED<=3, LENGTH<=10) [RHS<=0]` | #3687, #3771, #3812, #3942 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #3701 `LANES <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=70, LOCATION<=9) [RHS<=0]` | #3927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3717 `LANES <- (ID<=1, LENGTH<=90, LOCATION<=3, PURPOSE<=6, T-OR-D<=9) [RHS<=0]` | #4049 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3871 `LANES <- (CLEAR-G<=9, ERECTED<=3, LOCATION<=1, REL-L<=0, SPAN<=9, T-OR-D<=9) [RHS<=0]` | #3720, #3723, #3774, #3893, #3948 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3786 `LANES <- (LENGTH<=40, LOCATION<=2, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #3918, #3987 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3808 `LANES <- (ID<=1, LENGTH<=0, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #3836, #3988 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #3843 `LANES <- (LENGTH<=0, PURPOSE<=6, SPAN<=3, TYPE<=6) [RHS<=0]` | #3889, #3967 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #3922 `LANES <- (ERECTED<=7, ID<=2, LENGTH<=90, PURPOSE<=6, RIVER<=9, SPAN<=5) [RHS<=0]` | #4016 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3974 `LANES <- (LENGTH<=0, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #3993 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #4025 `LANES <- (CLEAR-G<=9, ERECTED<=5, LENGTH<=90, MATERIAL<=4, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #3975 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4122 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #4121, #4152, #4153, #4161, #4181, #4204, #4211, #4213, #4260, #4280, #4282, #4283, #4286, #4299, #4304, #4313, #4320, #4327, #4350, #4351, #4365, #4379, #4390, #4402, #4415, #4441, #4462, #4466, #4473, #4474, #4480, #4502, #4503, #4504, #4505, #4523, #4524, #4525, #4526, #4529, #4530, #4542, #4562, #4586, #4588, #4607, #4608, #4609, #4635, #4636, #4641, #4642, #4644, #4658, #4696, #4697, #4698, #4699, #4701, #4722 | condizione ridondante × 53; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=CLEAR-G, soglia 0 | #4123 `CLEAR-G <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #4147, #4148, #4155, #4165, #4173, #4175, #4176, #4177, #4186, #4188, #4189, #4190, #4193, #4202, #4203, #4205, #4207, #4224, #4240, #4249, #4250, #4265, #4269, #4270, #4271, #4274, #4275, #4287, #4293, #4294, #4295, #4296, #4297, #4298, #4329, #4332, #4333, #4334, #4336, #4337, #4347, #4358, #4359, #4376, #4378, #4381, #4391, #4398, #4399, #4404, #4405, #4406, #4407, #4422, #4427, #4428, #4430, #4435, #4446, #4512, #4513, #4514, #4527, #4528, #4546, #4548, #4549, #4553, #4554, #4555, #4559, #4567, #4568, #4581, #4582, #4583, #4589, #4591, #4592, #4598, #4599, #4600, #4603, #4604, #4611, #4619, #4621, #4626, #4627, #4632, #4655, #4656, #4657, #4661, #4690, #4692, #4693, #4719 | condizione ridondante × 85; a parità di distanza, si tiene la prima nell'ordine del file × 13 |
| RHS=CLEAR-G, soglia 0 | #4124 `CLEAR-G <- (LENGTH<=0, LOCATION<=9, MATERIAL<=4, TYPE<=7) [RHS<=0]` | #4225 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4410 `CLEAR-G <- (LENGTH<=70, LOCATION<=1, REL-L<=0) [RHS<=0]` | #4125, #4432, #4452, #4585 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4450 `CLEAR-G <- (LENGTH<=10, LOCATION<=7, MATERIAL<=2) [RHS<=0]` | #4126, #4128, #4146, #4179, #4180, #4194, #4199, #4201, #4227, #4273, #4289, #4328, #4335, #4346, #4349, #4362, #4403, #4444, #4445, #4456, #4500, #4509, #4531, #4532, #4535, #4536, #4556, #4566, #4569, #4572, #4584, #4613, #4614, #4630, #4631, #4664, #4717, #4718 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4411 `CLEAR-G <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #4127, #4156, #4157, #4158, #4174, #4182, #4226, #4238, #4239, #4326, #4364, #4395, #4396, #4420, #4424, #4425, #4433, #4434, #4453, #4511, #4543, #4544, #4574, #4590, #4620 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4139 `CLEAR-G <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=0]` | #4129, #4230, #4231, #4232, #4285, #4348, #4377, #4423, #4436, #4493, #4537, #4659, #4660, #4691, #4694 | condizione ridondante × 15 |
| RHS=CLEAR-G, soglia 0 | #4484 `CLEAR-G <- (ID<=1, LENGTH<=40, LOCATION<=4, TYPE<=5) [RHS<=0]` | #4130, #4131, #4132, #4133, #4164, #4178, #4191, #4214, #4233, #4234, #4237, #4251, #4267, #4278, #4302, #4314, #4315, #4319, #4412, #4413, #4426, #4442, #4443, #4454, #4455, #4472, #4476, #4477, #4498, #4506, #4515, #4516, #4517, #4551, #4622, #4624, #4648, #4667, #4670, #4702 | condizione ridondante × 39; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4134 `CLEAR-G <- (ID<=1, LENGTH<=40, RIVER<=9, SPAN<=5) [RHS<=0]` | #4171, #4209, #4210, #4247, #4264, #4281, #4380, #4384, #4576, #4577, #4579, #4637, #4638, #4651, #4654, #4679, #4688, #4712, #4713, #4714 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4135 `CLEAR-G <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #4145, #4601 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4138 `CLEAR-G <- (LENGTH<=90, LOCATION<=0, TYPE<=4) [RHS<=0]` | #4140, #4228, #4229, #4345, #4385, #4429, #4437, #4665, #4689 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4151 `CLEAR-G <- (ERECTED<=5, LENGTH<=70, RIVER<=1) [RHS<=0]` | #4144, #4167, #4168, #4169, #4184, #4196, #4212, #4217, #4218, #4242, #4243, #4244, #4303, #4341, #4352, #4354, #4371, #4401, #4438, #4440, #4447, #4459, #4460, #4461, #4483, #4487, #4494, #4499, #4520, #4538, #4595, #4596, #4705 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4149 `CLEAR-G <- (ERECTED<=7, LENGTH<=50, RIVER<=1) [RHS<=0]` | #4150, #4220, #4221, #4222, #4223, #4235, #4245, #4307, #4309, #4310, #4311, #4339, #4340, #4355, #4356, #4357, #4360, #4369, #4370, #4372, #4392, #4439, #4448, #4478, #4485, #4488, #4489, #4518, #4519, #4521, #4522, #4645, #4646, #4706, #4707 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=CLEAR-G, soglia 0 | #4724 `CLEAR-G <- (ERECTED<=9, LENGTH<=0) [RHS<=0]` | #4162, #4172, #4219, #4246, #4255, #4256, #4259, #4261, #4262, #4284, #4300, #4301, #4306, #4312, #4353, #4367, #4386, #4416, #4417, #4418, #4419, #4467, #4470, #4486, #4490, #4491, #4639, #4643, #4653, #4668, #4669, #4671, #4674, #4684, #4686, #4711, #4715 | condizione ridondante × 37 |
| RHS=CLEAR-G, soglia 0 | #4208 `CLEAR-G <- (LANES<=0.9, LENGTH<=40, MATERIAL<=4, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #4163, #4322, #4323, #4501, #4539, #4540, #4578, #4605, #4617, #4618, #4677 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #4290 `CLEAR-G <- (ID<=1, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #4166, #4276, #4291, #4305, #4308, #4330, #4342, #4343, #4344, #4387, #4388, #4465, #4534, #4552, #4565, #4615, #4616, #4708 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=CLEAR-G, soglia 0 | #4197 `CLEAR-G <- (ERECTED<=3, ID<=1, LANES<=0.9, LOCATION<=1) [RHS<=0]` | #4206, #4266, #4468, #4547, #4580, #4594 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4451 `CLEAR-G <- (LENGTH<=0, LOCATION<=9, MATERIAL<=2) [RHS<=0]` | #4200, #4570, #4628, #4666 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4236 `CLEAR-G <- (ID<=1, LANES<=0.9, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #4449, #4662, #4704 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4252 `CLEAR-G <- (LENGTH<=0, LOCATION<=0) [RHS<=0]` | #4279, #4571, #4573, #4709 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #4263 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #4321, #4650, #4652, #4680 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4325 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=0]` | #4272, #4421, #4510, #4545, #4575, #4602, #4610, #4682 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #4277 `CLEAR-G <- (LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=9, TYPE<=5) [RHS<=0]` | #4375, #4397, #4492, #4683 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4317 `CLEAR-G <- (LANES<=0.9, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #4507, #4508 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4331 `CLEAR-G <- (LANES<=0.9, LOCATION<=1, MATERIAL<=4, REL-L<=9, TYPE<=5) [RHS<=0]` | #4675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4363 `CLEAR-G <- (LENGTH<=70, LOCATION<=2, MATERIAL<=4, T-OR-D<=9) [RHS<=0]` | #4431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4374 `CLEAR-G <- (ID<=1, LANES<=0.9, LOCATION<=1, TYPE<=4) [RHS<=0]` | #4464, #4541 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5027 `T-OR-D <- (LANES<=0.9, LENGTH<=50, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #4725, #4774, #4775, #4776, #4916, #4917, #5057, #5098, #5099 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4738 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #4727, #4730, #4759, #4765, #4779, #4804, #4850, #4886, #4902, #4943, #4979, #4997, #4998, #5001, #5010, #5028, #5030, #5031, #5036, #5053, #5059, #5074, #5103, #5131, #5161, #5175, #5190, #5194, #5196 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4834 `T-OR-D <- (ERECTED<=9, ID<=1, LOCATION<=9, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=0]` | #4728, #4974 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4732 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #4845, #4927, #4956, #4957, #5002, #5003, #5171 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4733 `T-OR-D <- (CLEAR-G<=9, ERECTED<=4, LANES<=0.9, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #4734, #4945, #4946, #4947, #5005, #5076, #5090 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=T-OR-D, soglia 0 | #4741 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=4, PURPOSE<=6, REL-L<=9, TYPE<=5) [RHS<=0]` | #4756, #4839, #5014, #5113 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4742 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=9, PURPOSE<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #4897, #4992, #5015 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4743 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=7, PURPOSE<=6, REL-L<=9, TYPE<=4) [RHS<=0]` | #4757, #4840, #5051, #5114 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4745 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=7) [RHS<=0]` | #4764, #4810, #4813, #4871, #4915, #5012, #5058 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4971 `T-OR-D <- (ERECTED<=2, LOCATION<=3, REL-L<=9, TYPE<=5) [RHS<=0]` | #4746, #4761, #4771, #4778, #4781, #4785, #4817, #4856, #4887, #4921, #4989 | condizione ridondante × 11 |
| RHS=T-OR-D, soglia 0 | #4910 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=40, REL-L<=1) [RHS<=0]` | #4747, #4814, #4815, #4824, #4864, #4865, #4883, #4885, #4900, #4936, #4973, #5040, #5140 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4755 `T-OR-D <- (ERECTED<=3, LANES<=0.9, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #4874 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4952 `T-OR-D <- (CLEAR-G<=9, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | #4760, #4796, #4896, #4942 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #4948 `T-OR-D <- (LANES<=0.9, LENGTH<=90, RIVER<=1, TYPE<=5) [RHS<=0]` | #4762, #4768, #4780, #4805, #4833, #4873, #4901, #4949, #4994, #5081, #5121, #5135, #5169, #5183 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4819 `T-OR-D <- (LENGTH<=40, LOCATION<=7, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #4767, #4783, #4806, #5016, #5082, #5119, #5120, #5195 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4812 `T-OR-D <- (ERECTED<=5, LENGTH<=90, LOCATION<=9, REL-L<=1) [RHS<=0]` | #4772, #4894, #5018 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4934 `T-OR-D <- (LANES<=0.9, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #4782, #4848, #4882, #4978 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #4895 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #4789, #5097, #5129 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4790 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=0) [RHS<=0]` | #4861, #4911 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4792 `T-OR-D <- (ERECTED<=7, LENGTH<=90, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #4793, #5191 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4862 `T-OR-D <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=9, TYPE<=4) [RHS<=0]` | #4797 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4807 `T-OR-D <- (ERECTED<=7, LENGTH<=80, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #4851, #4930 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4822 `T-OR-D <- (ERECTED<=7, ID<=1, LENGTH<=70, TYPE<=5) [RHS<=0]` | #4823, #4826, #4827, #4828, #4830, #4831, #4849, #4878, #5132 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4858 `T-OR-D <- (ERECTED<=9, ID<=1, LOCATION<=3, PURPOSE<=5, REL-L<=1) [RHS<=0]` | #5041 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4863 `T-OR-D <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #4912 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4867 `T-OR-D <- (LANES<=0.9, LOCATION<=0, REL-L<=1, SPAN<=9) [RHS<=0]` | #4993, #5021 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4909 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=50, REL-L<=0) [RHS<=0]` | #4879, #4884, #4924, #4964, #5009, #5071 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4967 `T-OR-D <- (ERECTED<=3, LENGTH<=90, TYPE<=5) [RHS<=0]` | #4880, #5048, #5078, #5079, #5080 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #4881 `T-OR-D <- (LENGTH<=0, TYPE<=4) [RHS<=0]` | #5067, #5110, #5184 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4890 `T-OR-D <- (ERECTED<=5, LENGTH<=90, REL-L<=1, RIVER<=9) [RHS<=0]` | #4891, #5019, #5088, #5111, #5141, #5160 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4983 `T-OR-D <- (LANES<=0.9, LENGTH<=90, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=0]` | #4893, #4984 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5125 `T-OR-D <- (ERECTED<=3, LENGTH<=90, REL-L<=1) [RHS<=0]` | #4908, #4986, #4987, #5013, #5126 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4914 `T-OR-D <- (LANES<=0.9, LENGTH<=10, LOCATION<=4) [RHS<=0]` | #5165, #5166 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5127 `T-OR-D <- (ERECTED<=7, LENGTH<=70, REL-L<=0) [RHS<=0]` | #4922, #4923, #4958, #4970, #4988, #5004, #5008, #5011, #5020, #5060, #5072, #5123, #5155, #5177 | condizione ridondante × 14 |
| RHS=T-OR-D, soglia 0 | #4955 `T-OR-D <- (CLEAR-G<=9, ERECTED<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=0]` | #5133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5066 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, TYPE<=4) [RHS<=0]` | #4959, #4977, #5094, #5122, #5157, #5170, #5189 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #5068 `T-OR-D <- (LANES<=0.9, LENGTH<=90, REL-L<=1, TYPE<=4) [RHS<=0]` | #4961, #4972, #5198 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4965 `T-OR-D <- (ERECTED<=1, LENGTH<=90, TYPE<=6) [RHS<=0]` | #5044, #5172 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5193 `T-OR-D <- (ERECTED<=9, LENGTH<=10) [RHS<=0]` | #4966, #4968, #5056 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4981 `T-OR-D <- (ERECTED<=1, ID<=1, LENGTH<=90) [RHS<=0]` | #4985, #5069, #5128 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5024 `T-OR-D <- (ERECTED<=9, LANES<=0.9, LENGTH<=90, TYPE<=4) [RHS<=0]` | #5025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5046 `T-OR-D <- (ERECTED<=9, ID<=1, LENGTH<=90, LOCATION<=7, PURPOSE<=6) [RHS<=0]` | #5047 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5186 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #5104 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #5202 `MATERIAL <- (T-OR-D<=9) [RHS<=5]` | #5203, #5206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5220 `MATERIAL <- (ERECTED<=9, LENGTH<=20, SPAN<=5) [RHS<=3]` | #5240, #5321 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5222 `MATERIAL <- (CLEAR-G<=9, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #5233, #5278, #5328, #5347, #5354, #5369, #5371, #5437, #5448 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5229 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=8, PURPOSE<=6, REL-L<=9) [RHS<=3]` | #5308, #5402, #5460 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5231 `MATERIAL <- (ERECTED<=9, LENGTH<=70, PURPOSE<=6, RIVER<=9) [RHS<=3]` | #5237, #5459, #5474 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5273 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #5238, #5363 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5312 `MATERIAL <- (ERECTED<=9, LOCATION<=1, PURPOSE<=6, TYPE<=9) [RHS<=3]` | #5259, #5263, #5356, #5370, #5403, #5447, #5449, #5455 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #5475 `MATERIAL <- (ERECTED<=7, LENGTH<=20) [RHS<=3]` | #5297, #5315, #5387, #5418, #5476, #5477 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5322 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=30) [RHS<=3]` | #5348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5361 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=3]` | #5362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5558 `MATERIAL <- (ERECTED<=9, LOCATION<=1, PURPOSE<=6, SPAN<=9) [RHS<=0]` | #5490, #5491, #5522, #5559, #5613, #5786, #5864, #5884, #6009 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5498 `MATERIAL <- (ERECTED<=1, LENGTH<=90, RIVER<=9) [RHS<=0]` | #5501, #5518, #5551, #5552, #5695, #5699, #5791, #6013, #6035 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5788 `MATERIAL <- (ERECTED<=6, LENGTH<=0, TYPE<=7) [RHS<=0]` | #5528, #5537, #5549, #5553, #5563, #5568, #5651, #5652, #5680, #5739, #5790, #5792, #5838, #5849, #5850, #5851, #5924, #5972, #5993 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #5534 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=9, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #5608 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #6036 `MATERIAL <- (LANES<=0.9, LENGTH<=40, LOCATION<=4, TYPE<=4) [RHS<=0]` | #5536, #5641, #5806, #5917, #5936, #5937 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #6039 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #5585, #5592, #5593, #5650, #5678, #5679, #5682, #5683, #5694, #5704, #5705, #5740, #5754, #5755, #5756, #5767, #5768, #5789, #5809, #5821, #5825, #5840, #5894, #5900, #5910, #5939, #5970, #5985, #5987, #5988, #6001 | condizione ridondante × 31 |
| RHS=MATERIAL, soglia 0 | #5943 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #5595, #5727, #5787, #5865, #6010 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #5642 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #5822, #6033 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #6032 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, TYPE<=5) [RHS<=0]` | #5653 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5908 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, TYPE<=5) [RHS<=0]` | #5654, #5932, #5989, #6025 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5668 `MATERIAL <- (LANES<=0.9, LENGTH<=90, LOCATION<=4, REL-L<=9, TYPE<=4) [RHS<=0]` | #5830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5819 `MATERIAL <- (ERECTED<=6, ID<=1, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #5982 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6074 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=9) [RHS<=6]` | #6040, #6126 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6062 `SPAN <- (LENGTH<=90, LOCATION<=3, REL-L<=0) [RHS<=6]` | #6044 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6063 `SPAN <- (LENGTH<=40, LOCATION<=9, REL-L<=0) [RHS<=6]` | #6045 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6114 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=2, T-OR-D<=9) [RHS<=6]` | #6047, #6055, #6072, #6073, #6106, #6110, #6146, #6152, #6165, #6187, #6188 | condizione ridondante × 11 |
| RHS=SPAN, soglia 6 | #6051 `SPAN <- (ID<=1, LENGTH<=50, PURPOSE<=6) [RHS<=6]` | #6052 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6113 `SPAN <- (ERECTED<=1, LANES<=0.9, LOCATION<=4, T-OR-D<=9) [RHS<=6]` | #6056, #6057, #6064, #6096 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #6058 `SPAN <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #6071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6202 `SPAN <- (ERECTED<=1, LANES<=0.9, LOCATION<=4, REL-L<=9) [RHS<=6]` | #6065, #6104, #6193, #6194, #6195, #6196, #6207 | condizione ridondante × 7 |
| RHS=SPAN, soglia 6 | #6084 `SPAN <- (ERECTED<=9, ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, PURPOSE<=6, T-OR-D<=9) [RHS<=6]` | #6101, #6129 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6173 `SPAN <- (ID<=1, LENGTH<=90, TYPE<=5) [RHS<=6]` | #6087, #6198 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6217 `SPAN <- (LENGTH<=90, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #6088 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6216 `SPAN <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6) [RHS<=6]` | #6089 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6093 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #6162 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6095 `SPAN <- (CLEAR-G<=9, LOCATION<=0, PURPOSE<=5, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6102 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6103 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6203 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=3, REL-L<=1) [RHS<=6]` | #6105, #6142, #6144, #6213 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #6112 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=6]` | #6201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6204 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=2, REL-L<=9) [RHS<=6]` | #6116, #6117, #6118, #6180, #6181, #6208, #6209, #6223 | condizione ridondante × 8 |
| RHS=SPAN, soglia 6 | #6119 `SPAN <- (ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, TYPE<=7) [RHS<=6]` | #6127, #6153, #6191 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6121 `SPAN <- (LOCATION<=0, MATERIAL<=4, PURPOSE<=7, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6136 `SPAN <- (LENGTH<=20, LOCATION<=2) [RHS<=6]` | #6185 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6150 `SPAN <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=9) [RHS<=6]` | #6155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6232 `SPAN <- (ERECTED<=9, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #6286, #6312, #6418 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #6531 `SPAN <- (ERECTED<=2, LANES<=0.9, LOCATION<=2, MATERIAL<=2, T-OR-D<=9) [RHS<=0]` | #6246, #6317 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #6438 `SPAN <- (ERECTED<=2, LENGTH<=30, T-OR-D<=9) [RHS<=0]` | #6288, #6415 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #6316 `SPAN <- (ERECTED<=9, LANES<=0.9, LOCATION<=1, MATERIAL<=2, PURPOSE<=5, T-OR-D<=9) [RHS<=0]` | #6319, #6362, #6477, #6494 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=SPAN, soglia 0 | #6342 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=9, T-OR-D<=9) [RHS<=0]` | #6458, #6517 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #6389 `SPAN <- (ID<=1, LOCATION<=0, MATERIAL<=2, PURPOSE<=5) [RHS<=0]` | #6541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6413 `SPAN <- (ERECTED<=9, LENGTH<=0, TYPE<=5) [RHS<=0]` | #6456, #6480 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6552 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #6719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6720 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #6554, #6721 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6555 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6556 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6582 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6557 `REL-L <- (ID<=1, LANES<=0.9, MATERIAL<=4, PURPOSE<=6, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6652 `REL-L <- (ID<=1, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #6558, #6586, #6614, #6661, #6703, #6728, #6779, #6789, #6810 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6560 `REL-L <- (LENGTH<=0, LOCATION<=9, TYPE<=7) [RHS<=2]` | #6657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6561 `REL-L <- (LENGTH<=30, LOCATION<=9, TYPE<=5) [RHS<=2]` | #6658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6563 `REL-L <- (LENGTH<=40, LOCATION<=9, TYPE<=4) [RHS<=2]` | #6610 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6564 `REL-L <- (ID<=1, LENGTH<=30, RIVER<=9) [RHS<=2]` | #6694, #6714, #6804 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6705 `REL-L <- (LANES<=0.9, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #6565, #6624, #6626, #6685, #6690, #6739, #6761, #6765 | condizione ridondante × 8 |
| RHS=REL-L, soglia 2 | #6566 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #6568 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6570 `REL-L <- (ERECTED<=7, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6569, #6581, #6666 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6572 `REL-L <- (ERECTED<=5, LENGTH<=90, RIVER<=9) [RHS<=2]` | #6636, #6642, #6670, #6671, #6676, #6678, #6679, #6680, #6682, #6696, #6725, #6726, #6742, #6746, #6759, #6768, #6791, #6792 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=REL-L, soglia 2 | #6573 `REL-L <- (ID<=2, LENGTH<=40, RIVER<=9, SPAN<=5, TYPE<=7) [RHS<=2]` | #6575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6578 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6576, #6598, #6613, #6633, #6637 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=REL-L, soglia 2 | #6599 `REL-L <- (LENGTH<=20, PURPOSE<=7, RIVER<=9, T-OR-D<=9, TYPE<=7) [RHS<=2]` | #6577, #6643 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6748 `REL-L <- (LENGTH<=10, MATERIAL<=4, RIVER<=9) [RHS<=2]` | #6579, #6734 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6717 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6580 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6693 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6) [RHS<=2]` | #6584, #6702, #6713 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6709 `REL-L <- (ERECTED<=9, LENGTH<=20, TYPE<=5) [RHS<=2]` | #6587, #6715, #6783 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6608 `REL-L <- (ID<=1, LANES<=0.9, LOCATION<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6588, #6632 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6589 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=9, T-OR-D<=9, TYPE<=7) [RHS<=2]` | #6776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6681 `REL-L <- (ERECTED<=9, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #6590, #6718, #6785, #6790 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #6786 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=9, SPAN<=9) [RHS<=2]` | #6593, #6616, #6701 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6762 `REL-L <- (ERECTED<=9, LOCATION<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6595, #6754 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6612 `REL-L <- (LENGTH<=30, LOCATION<=9, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #6600, #6644 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6601 `REL-L <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #6688, #6797 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6602 `REL-L <- (ERECTED<=7, ID<=1, RIVER<=9, SPAN<=9, TYPE<=7) [RHS<=2]` | #6664 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6707 `REL-L <- (ERECTED<=7, LENGTH<=20, TYPE<=7) [RHS<=2]` | #6603, #6629, #6733, #6741, #6749, #6784, #6807 | condizione ridondante × 7 |
| RHS=REL-L, soglia 2 | #6604 `REL-L <- (ERECTED<=4, LENGTH<=90, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6646, #6686 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6607 `REL-L <- (ERECTED<=2, LOCATION<=9, PURPOSE<=6, SPAN<=9) [RHS<=2]` | #6802 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6611 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6655 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=7, T-OR-D<=9) [RHS<=2]` | #6615, #6619, #6795 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #6778 `REL-L <- (ERECTED<=0, LOCATION<=4) [RHS<=2]` | #6618, #6772, #6813 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6736 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #6620 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6621 `REL-L <- (LENGTH<=90, LOCATION<=0) [RHS<=2]` | #6730 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6622 `REL-L <- (LENGTH<=20, MATERIAL<=4, SPAN<=5, T-OR-D<=9, TYPE<=7) [RHS<=2]` | #6697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6700 `REL-L <- (LANES<=0.9, LENGTH<=30, RIVER<=9, TYPE<=7) [RHS<=2]` | #6623, #6729, #6747, #6811 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6625 `REL-L <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #6641 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6627 `REL-L <- (ID<=2, LENGTH<=20, MATERIAL<=2, SPAN<=5) [RHS<=2]` | #6663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6774 `REL-L <- (CLEAR-G<=9, ID<=2, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6631, #6699 | sbilanciata × 2 |
| RHS=REL-L, soglia 2 | #6645 `REL-L <- (ID<=1, LENGTH<=90, LOCATION<=9, MATERIAL<=4) [RHS<=2]` | #6669, #6735, #6770 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #6716 `REL-L <- (LANES<=0.9, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6647, #6812 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6648 `REL-L <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, T-OR-D<=9) [RHS<=2]` | #6649, #6780, #6781 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #6808 `REL-L <- (LENGTH<=30, LOCATION<=9, PURPOSE<=6) [RHS<=2]` | #6659, #6760 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6751 `REL-L <- (LENGTH<=70, LOCATION<=9, MATERIAL<=4, RIVER<=9) [RHS<=2]` | #6662, #6744, #6769 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6723 `REL-L <- (ERECTED<=9, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6668, #6737 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6672 `REL-L <- (LANES<=0.9, LOCATION<=9, MATERIAL<=4, PURPOSE<=6, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6764 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6674 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=9) [RHS<=2]` | #6687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6691 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=9, SPAN<=9) [RHS<=2]` | #6799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6692 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=9, PURPOSE<=6, SPAN<=9) [RHS<=2]` | #6706, #6763 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6695 `REL-L <- (CLEAR-G<=9, LANES<=0.9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6710 `REL-L <- (ERECTED<=3, LENGTH<=60, TYPE<=7) [RHS<=2]` | #6796 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6711 `REL-L <- (ERECTED<=9, LENGTH<=90, TYPE<=4) [RHS<=2]` | #6756, #6757 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6712 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=2]` | #6775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6722 `REL-L <- (LENGTH<=70, LOCATION<=4, MATERIAL<=4) [RHS<=2]` | #6731 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6727 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6740 `REL-L <- (ERECTED<=5, LOCATION<=4, MATERIAL<=4, T-OR-D<=9) [RHS<=2]` | #6743 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6766 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=9) [RHS<=2]` | #6800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6767 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=9) [RHS<=2]` | #6801 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6806 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6771 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6814 `REL-L <- (ERECTED<=2, LENGTH<=60) [RHS<=2]` | #6793 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #6823 `REL-L <- (LENGTH<=10, LOCATION<=7, TYPE<=4) [RHS<=1]` | #6815, #6841, #6880, #6881, #6930, #7028 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6825 `REL-L <- (LENGTH<=20, LOCATION<=6, TYPE<=4) [RHS<=1]` | #6816, #6878, #7123 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #6958 `REL-L <- (ERECTED<=2, LENGTH<=90, LOCATION<=2) [RHS<=1]` | #6817, #6901, #6923, #6959, #6974, #6994, #6996, #7015, #7034, #7035, #7036, #7048, #7059, #7094, #7119, #7120, #7121, #7133, #7140 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6819 `REL-L <- (CLEAR-G<=9, ERECTED<=0, ID<=2, TYPE<=4) [RHS<=1]` | #6842, #6867, #6877, #7091, #7130 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #6828 `REL-L <- (ERECTED<=2, ID<=1, LANES<=0.9, LOCATION<=5, MATERIAL<=2, T-OR-D<=9) [RHS<=1]` | #6820, #6856, #6863, #6888, #6889, #6924, #6967, #6970, #7045, #7135 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6821 `REL-L <- (CLEAR-G<=9, ERECTED<=9, ID<=1, LANES<=0.9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=1]` | #7128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6824 `REL-L <- (LENGTH<=0, LOCATION<=9, TYPE<=5) [RHS<=1]` | #6826, #7124, #7127 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7136 `REL-L <- (ID<=1, LENGTH<=20, LOCATION<=2) [RHS<=1]` | #6829, #7016 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #7111 `REL-L <- (ERECTED<=0, LOCATION<=1) [RHS<=1]` | #6830, #6832, #6838, #6847, #6853, #6854, #6862, #6865, #6913, #6916, #6921, #6949, #6957, #6962, #6964, #6969, #6981, #6995, #7009, #7010, #7011, #7018, #7024, #7032, #7040, #7055, #7057, #7058, #7072, #7077, #7080, #7081, #7087, #7093, #7106, #7113, #7114, #7115, #7134 | condizione ridondante × 39 |
| RHS=REL-L, soglia 1 | #7099 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=7, SPAN<=5, TYPE<=5) [RHS<=1]` | #6833, #6834, #6837, #6858, #6864, #6896, #6897, #6898, #6899, #6938, #6941, #6942, #7022, #7023, #7025, #7038, #7039, #7062, #7076, #7078 | condizione ridondante × 20 |
| RHS=REL-L, soglia 1 | #7098 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=8, SPAN<=5, TYPE<=5) [RHS<=1]` | #6835, #6836, #6857, #6937, #6939, #6985, #7061 | condizione ridondante × 7 |
| RHS=REL-L, soglia 1 | #6915 `REL-L <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #6840, #6855, #6925, #7027, #7090, #7117 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6843 `REL-L <- (ERECTED<=9, ID<=1, LOCATION<=3, T-OR-D<=9, TYPE<=4) [RHS<=1]` | #6844, #6845, #6861, #6917, #6919, #6931, #6933, #6944, #6951, #6952, #6953, #6956, #6984, #6997, #7001, #7007, #7065, #7095, #7096, #7102, #7104 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=REL-L, soglia 1 | #6869 `REL-L <- (ERECTED<=3, ID<=1, LANES<=0.9, LOCATION<=1) [RHS<=1]` | #6846, #6910, #6961, #7006, #7053, #7070, #7086, #7116 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6848 `REL-L <- (CLEAR-G<=9, LENGTH<=10, LOCATION<=9, TYPE<=5) [RHS<=1]` | #7131 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6849 `REL-L <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=6, TYPE<=5) [RHS<=1]` | #7132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6879 `REL-L <- (LENGTH<=40, LOCATION<=3, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #6851, #6947, #6948, #7041, #7042, #7064 | condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #6859 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #6872, #6954 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #6860 `REL-L <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=3, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #6955 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #6871 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #6866, #7047 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #6968 `REL-L <- (ERECTED<=3, LANES<=0.9, LOCATION<=1) [RHS<=1]` | #6870, #7017, #7056, #7088, #7089 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6874 `REL-L <- (ERECTED<=1, ID<=1, LANES<=0.9, RIVER<=9, SPAN<=9, T-OR-D<=9) [RHS<=1]` | #6909 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6890 `REL-L <- (ERECTED<=9, LENGTH<=90, LOCATION<=9, TYPE<=4) [RHS<=1]` | #6892, #6906, #6908, #6976, #7071, #7073, #7079, #7083, #7084 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #6891 `REL-L <- (ERECTED<=9, LENGTH<=90, LOCATION<=6, TYPE<=4) [RHS<=1]` | #6893, #6894, #6895, #6907, #6966, #6975, #7026, #7033, #7043, #7074, #7075, #7082 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #7137 `REL-L <- (LANES<=0.9, LENGTH<=20, LOCATION<=6, TYPE<=5) [RHS<=1]` | #6900, #6946, #6963, #6979, #7046, #7060, #7063 | condizione ridondante × 7 |
| RHS=REL-L, soglia 1 | #7054 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=1, TYPE<=5) [RHS<=1]` | #6911, #6972, #7069, #7103 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #7097 `REL-L <- (ERECTED<=9, ID<=1, LOCATION<=4, SPAN<=5, TYPE<=4) [RHS<=1]` | #6918, #6920, #6932, #6934, #6987, #6998, #7004, #7105, #7129 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7049 `REL-L <- (ERECTED<=1, ID<=1, LANES<=0.9, LOCATION<=4, SPAN<=9) [RHS<=1]` | #6926, #7044 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #6929 `REL-L <- (LENGTH<=10, RIVER<=1, TYPE<=4) [RHS<=1]` | #6980, #7020, #7118, #7122 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #6971 `REL-L <- (ERECTED<=5, ID<=1, LANES<=0.9, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=1]` | #6973, #7002 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #7100 `REL-L <- (ERECTED<=1, ID<=1, LOCATION<=9, SPAN<=5, TYPE<=5) [RHS<=1]` | #6986 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #7101 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=9, SPAN<=5, TYPE<=4) [RHS<=1]` | #6988 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #7003 `REL-L <- (ERECTED<=9, ID<=1, LANES<=0.9, LOCATION<=9, SPAN<=5, TYPE<=4) [RHS<=1]` | #7005, #7037 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7214 `REL-L <- (ERECTED<=9, LENGTH<=30, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7146, #7166, #7167, #7168, #7169, #7216, #7218, #7219, #7220, #7225, #7241, #7242, #7243, #7248, #7251, #7255, #7256, #7257, #7258, #7259, #7266, #7268, #7289, #7292, #7293, #7295, #7298, #7303, #7304, #7344, #7345, #7367, #7370, #7384, #7403, #7404, #7475, #7476, #7477, #7479, #7481, #7488, #7489, #7513, #7514, #7515, #7516, #7527, #7528, #7552, #7553, #7554, #7555, #7563, #7580, #7581, #7585, #7587, #7591, #7592, #7623, #7624, #7629, #7630, #7647, #7648, #7649, #7670 | condizione ridondante × 62; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=REL-L, soglia 0 | #7148 `REL-L <- (ID<=2, LANES<=0.9, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #7209, #7447, #7652 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7155 `REL-L <- (ERECTED<=7, ID<=1, LANES<=0.9, LOCATION<=2, MATERIAL<=2, T-OR-D<=9) [RHS<=0]` | #7159, #7188, #7194, #7207, #7208, #7349, #7428, #7457, #7470, #7471, #7523, #7631 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #7351 `REL-L <- (ERECTED<=1, LENGTH<=90, LOCATION<=2) [RHS<=0]` | #7157, #7165, #7173, #7183, #7184, #7185, #7192, #7202, #7223, #7286, #7302, #7336, #7346, #7360, #7368, #7378, #7393, #7400, #7401, #7414, #7417, #7423, #7424, #7439, #7440, #7442, #7443, #7448, #7449, #7461, #7464, #7466, #7472, #7473, #7490, #7491, #7492, #7499, #7502, #7503, #7504, #7530, #7531, #7551, #7561, #7564, #7570, #7571, #7577, #7596, #7598, #7600, #7604, #7613, #7642, #7643, #7644, #7645, #7654, #7655, #7658, #7661, #7665, #7679 | condizione ridondante × 60; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #7163 `REL-L <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #7158, #7189, #7190, #7348, #7396, #7429, #7458, #7522, #7612, #7633 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7250 `REL-L <- (ERECTED<=9, LENGTH<=20, LOCATION<=9, TYPE<=5) [RHS<=0]` | #7170, #7213, #7260, #7280, #7281, #7287, #7311, #7314, #7317, #7339, #7377, #7380, #7412, #7413, #7432, #7445, #7446, #7468, #7497, #7509, #7517, #7538, #7539, #7544, #7547, #7549, #7556, #7557, #7562, #7569, #7576, #7586, #7607, #7609, #7621, #7628, #7656, #7666, #7669, #7676 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #7353 `REL-L <- (ERECTED<=2, LENGTH<=80, LOCATION<=2) [RHS<=0]` | #7206, #7233, #7236, #7246, #7247, #7249, #7252, #7253, #7254, #7267, #7269, #7290, #7291, #7297, #7315, #7326, #7329, #7337, #7338, #7340, #7342, #7343, #7347, #7355, #7358, #7364, #7366, #7369, #7382, #7388, #7389, #7391, #7392, #7394, #7399, #7402, #7405, #7406, #7425, #7454, #7455, #7467, #7478, #7480, #7495, #7501, #7507, #7508, #7511, #7512, #7520, #7521, #7525, #7532, #7533, #7537, #7540, #7559, #7560, #7565, #7572, #7575, #7597, #7599, #7602, #7610, #7611, #7618, #7638, #7640, #7641, #7650, #7651, #7668, #7672, #7677, #7678 | condizione ridondante × 75; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7210 `REL-L <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7211, #7227, #7313, #7505, #7567 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7418 `REL-L <- (ERECTED<=0, ID<=1, PURPOSE<=6, SPAN<=9, TYPE<=4) [RHS<=0]` | #7221, #7460 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #7568 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=60, LOCATION<=3, TYPE<=5) [RHS<=0]` | #7226, #7312, #7506 | condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #7387 `REL-L <- (ERECTED<=7, ID<=1, LANES<=0.9, LOCATION<=2, PURPOSE<=6, T-OR-D<=9) [RHS<=0]` | #7240 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7500 `REL-L <- (ERECTED<=5, LOCATION<=1, MATERIAL<=4, SPAN<=9, TYPE<=5) [RHS<=0]` | #7541, #7657, #7664 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7606 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=60, LOCATION<=1, SPAN<=5) [RHS<=0]` | #7542 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #7683 `TYPE <- (T-OR-D<=9) [RHS<=8]` | #7686, #7699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7700 `TYPE <- (ERECTED<=9, ID<=1, LENGTH<=90, MATERIAL<=4, PURPOSE<=6) [RHS<=7]` | #7748, #7878 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7827 `TYPE <- (LANES<=0.9, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #7701 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7821 `TYPE <- (LENGTH<=90, LOCATION<=9, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #7703, #7796, #7799, #7824, #7873, #7900 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7704 `TYPE <- (ID<=1, LENGTH<=90, LOCATION<=9, REL-L<=0) [RHS<=7]` | #7801 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7705 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #7774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7777 `TYPE <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #7706, #7736, #7768, #7776, #7786, #7820, #7826, #7836, #7862, #7863, #7868, #7870 | condizione ridondante × 7; sbilanciata × 5 |
| RHS=TYPE, soglia 7 | #7708 `TYPE <- (ID<=1, LENGTH<=90, RIVER<=9, SPAN<=5) [RHS<=7]` | #7904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7712 `TYPE <- (ERECTED<=9, LANES<=0.9, LENGTH<=90, LOCATION<=9) [RHS<=7]` | #7734, #7739, #7770, #7792, #7842, #7874, #7881 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7713 `TYPE <- (ERECTED<=7, ID<=1, LANES<=0.9, LENGTH<=90, REL-L<=9) [RHS<=7]` | #7730, #7761, #7849, #7885, #7903 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 7 | #7715 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=0) [RHS<=7]` | #7745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7721 `TYPE <- (ERECTED<=9, LENGTH<=70, RIVER<=9) [RHS<=7]` | #7789, #7790, #7793, #7877, #7893, #7897 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7722 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=9, SPAN<=3) [RHS<=7]` | #7898 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7723 `TYPE <- (CLEAR-G<=9, LENGTH<=30, LOCATION<=9, SPAN<=5) [RHS<=7]` | #7794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7725 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=90, MATERIAL<=4, PURPOSE<=6) [RHS<=7]` | #7889 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7726 `TYPE <- (LENGTH<=90, LOCATION<=1, REL-L<=0) [RHS<=7]` | #7727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7728 `TYPE <- (LANES<=0.9, LENGTH<=30, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #7779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7729 `TYPE <- (LANES<=0.9, LOCATION<=0, MATERIAL<=2) [RHS<=7]` | #7805, #7832 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7752 `TYPE <- (ERECTED<=7, ID<=1, LENGTH<=90, MATERIAL<=2) [RHS<=7]` | #7731, #7765, #7855 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7757 `TYPE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #7732 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7733 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=7]` | #7847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7737 `TYPE <- (ERECTED<=0, ID<=1, PURPOSE<=6) [RHS<=7]` | #7844 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7907 `TYPE <- (ERECTED<=2, LENGTH<=80) [RHS<=7]` | #7740, #7743, #7744, #7753, #7783, #7814, #7865, #7871, #7886, #7887, #7901, #7902 | condizione ridondante × 12 |
| RHS=TYPE, soglia 7 | #7742 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=40, PURPOSE<=6) [RHS<=7]` | #7858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7746 `TYPE <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #7815, #7838 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7747 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=7]` | #7822 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7766 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=9, REL-L<=0) [RHS<=7]` | #7751, #7756, #7809 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #7754 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, RIVER<=9) [RHS<=7]` | #7759, #7800, #7888 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7755 `TYPE <- (ID<=1, LENGTH<=30, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #7781, #7788, #7843, #7867, #7905 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7758 `TYPE <- (ID<=1, LENGTH<=40, PURPOSE<=6, REL-L<=0) [RHS<=7]` | #7780, #7819, #7841 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #7762 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, LOCATION<=9, REL-L<=1) [RHS<=7]` | #7763, #7866, #7899 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #7771 `TYPE <- (ERECTED<=6, LOCATION<=1, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #7804, #7883 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7772 `TYPE <- (LOCATION<=0, REL-L<=0, SPAN<=5, T-OR-D<=9) [RHS<=7]` | #7879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7775 `TYPE <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, RIVER<=9) [RHS<=7]` | #7861 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7778 `TYPE <- (LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=9) [RHS<=7]` | #7810, #7828, #7829, #7830, #7882 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7853 `TYPE <- (ERECTED<=7, LENGTH<=30, REL-L<=0) [RHS<=7]` | #7787 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7806 `TYPE <- (CLEAR-G<=9, LENGTH<=90, PURPOSE<=6, RIVER<=9, SPAN<=5) [RHS<=7]` | #7811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7807 `TYPE <- (LENGTH<=20, MATERIAL<=2, RIVER<=1) [RHS<=7]` | #7825 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7808 `TYPE <- (LENGTH<=0, MATERIAL<=2, RIVER<=9) [RHS<=7]` | #7839 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7813 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=90, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #7850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7818 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=8, PURPOSE<=6) [RHS<=7]` | #7896 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7859 `TYPE <- (LANES<=0.9, LENGTH<=90, MATERIAL<=2, REL-L<=0, SPAN<=5) [RHS<=7]` | #7833, #7860 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7876 `TYPE <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, RIVER<=9, SPAN<=5) [RHS<=7]` | #7834, #7875 | sbilanciata × 2 |
| RHS=TYPE, soglia 6 | #8000 `TYPE <- (ID<=1, LENGTH<=70, LOCATION<=4, MATERIAL<=4) [RHS<=6]` | #7910, #7937, #7939, #8008, #8028, #8061, #8077, #8108, #8161, #8212, #8217 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #8202 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, RIVER<=1, T-OR-D<=9) [RHS<=6]` | #7911, #8174 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #8216 `TYPE <- (LENGTH<=0, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #7912, #7990, #8018, #8085, #8135, #8136 | condizione ridondante × 6 |
| RHS=TYPE, soglia 6 | #7945 `TYPE <- (ID<=1, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #7914, #7968, #7996, #8007, #8009, #8040, #8046, #8047, #8048, #8049, #8080, #8099, #8118, #8119, #8145, #8146, #8166, #8170, #8171, #8186, #8215, #8218 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #8033 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, T-OR-D<=9) [RHS<=6]` | #7915, #7964 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #7916 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=4, PURPOSE<=6, T-OR-D<=9) [RHS<=6]` | #7946, #8062 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #8206 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, LOCATION<=2) [RHS<=6]` | #7917, #8140 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #7918 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=1) [RHS<=6]` | #7938, #7940, #8001, #8079, #8104, #8192 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #7919 `TYPE <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=2) [RHS<=6]` | #8066 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #7920 `TYPE <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=3) [RHS<=6]` | #8151, #8164 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #7923 `TYPE <- (ERECTED<=9, LENGTH<=20, RIVER<=9) [RHS<=6]` | #7958, #7959, #7960, #7961, #8005, #8016, #8017, #8029, #8031, #8034, #8035, #8036, #8055, #8057, #8120, #8132, #8179 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 6 | #7924 `TYPE <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #7989, #7999, #8134, #8163 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #8152 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=2, T-OR-D<=9) [RHS<=6]` | #7927, #8100 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #7975 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #7931, #7941, #8024, #8039, #8159, #8165 | condizione ridondante × 6 |
| RHS=TYPE, soglia 6 | #7988 `TYPE <- (LANES<=0.9, LENGTH<=70, LOCATION<=2, MATERIAL<=4) [RHS<=6]` | #7932, #7970 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #7934 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #8004, #8023 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #7943 `TYPE <- (LANES<=0.9, LENGTH<=90, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=6]` | #7936, #8037, #8070, #8205 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8113 `TYPE <- (ERECTED<=9, ID<=1, LENGTH<=70, LOCATION<=6) [RHS<=6]` | #7944, #7966, #7967, #7972, #7973, #8044, #8114, #8129, #8158, #8169, #8187, #8188 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8068 `TYPE <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=6]` | #7947, #7948, #8083, #8091, #8148, #8150 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7953 `TYPE <- (ERECTED<=0, ID<=2, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #8081, #8110 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #8069 `TYPE <- (LENGTH<=70, LOCATION<=1, REL-L<=0) [RHS<=6]` | #7965 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #7969 `TYPE <- (CLEAR-G<=9, ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=6]` | #7971, #7979, #8219 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #7982 `TYPE <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=2, PURPOSE<=6) [RHS<=6]` | #7977 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #7983 `TYPE <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=8, PURPOSE<=6) [RHS<=6]` | #7978 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #7980 `TYPE <- (LENGTH<=0, LOCATION<=0) [RHS<=6]` | #8131 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8013 `TYPE <- (ERECTED<=0, REL-L<=0, RIVER<=9) [RHS<=6]` | #7981 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8019 `TYPE <- (LANES<=0.9, LENGTH<=90, LOCATION<=4, MATERIAL<=4, REL-L<=1) [RHS<=6]` | #7985, #8105 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8167 `TYPE <- (LANES<=0.9, LENGTH<=70, MATERIAL<=4, RIVER<=1, T-OR-D<=9) [RHS<=6]` | #7987, #8128, #8203 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #8168 `TYPE <- (LENGTH<=70, LOCATION<=4, PURPOSE<=6, REL-L<=0, SPAN<=5) [RHS<=6]` | #7992 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8011 `TYPE <- (CLEAR-G<=9, ERECTED<=2, LENGTH<=20) [RHS<=6]` | #7994, #8012, #8014, #8063, #8067, #8126, #8127, #8133, #8189, #8213 | condizione ridondante × 10 |
| RHS=TYPE, soglia 6 | #8002 `TYPE <- (ID<=1, LENGTH<=20, LOCATION<=9, MATERIAL<=4) [RHS<=6]` | #8155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8027 `TYPE <- (ID<=1, LOCATION<=1, REL-L<=0, SPAN<=5) [RHS<=6]` | #8096, #8175 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8116 `TYPE <- (ID<=1, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #8042, #8065, #8086, #8190 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #8137 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=3, REL-L<=0, SPAN<=5) [RHS<=6]` | #8053, #8138 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8056 `TYPE <- (ERECTED<=9, LENGTH<=70, LOCATION<=6, T-OR-D<=9) [RHS<=6]` | #8058, #8121, #8156, #8157 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8122 `TYPE <- (LENGTH<=70, LOCATION<=4, MATERIAL<=4, PURPOSE<=6, T-OR-D<=9) [RHS<=6]` | #8073, #8144, #8160 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8090 `TYPE <- (LENGTH<=60, LOCATION<=2, MATERIAL<=4) [RHS<=6]` | #8092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8098 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, RIVER<=9) [RHS<=6]` | #8141, #8207 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8142 `TYPE <- (ID<=1, LENGTH<=90, LOCATION<=9, RIVER<=9, SPAN<=5) [RHS<=6]` | #8193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8220 `TYPE <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #8320 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #8221 `TYPE <- (ERECTED<=6, ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #8222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8224 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, REL-L<=1, RIVER<=1, T-OR-D<=9) [RHS<=5]` | #8232, #8264, #8275, #8327, #8328 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 5 | #8265 `TYPE <- (LANES<=0.9, LENGTH<=90, LOCATION<=4, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #8225, #8266, #8289 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #8258 `TYPE <- (LANES<=0.9, LENGTH<=70, LOCATION<=1, MATERIAL<=2) [RHS<=5]` | #8231, #8237, #8261, #8308, #8319 | condizione ridondante × 5 |
| RHS=TYPE, soglia 5 | #8260 `TYPE <- (ID<=1, LENGTH<=90, LOCATION<=2, MATERIAL<=2) [RHS<=5]` | #8235, #8236, #8244, #8288, #8309, #8313, #8318, #8321, #8331, #8333 | condizione ridondante × 10 |
| RHS=TYPE, soglia 5 | #8267 `TYPE <- (LANES<=0.9, LENGTH<=80, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=5]` | #8238, #8241, #8242, #8243, #8246, #8259, #8271, #8294, #8315 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 5 | #8302 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=0, MATERIAL<=2) [RHS<=5]` | #8248, #8278, #8279, #8287, #8314 | condizione ridondante × 5 |
| RHS=TYPE, soglia 5 | #8250 `TYPE <- (LENGTH<=70, LOCATION<=4, PURPOSE<=6, REL-L<=0, RIVER<=9, SPAN<=5) [RHS<=5]` | #8273, #8283, #8298 | condizione ridondante × 3 |
| RHS=TYPE, soglia 5 | #8284 `TYPE <- (CLEAR-G<=9, ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=9) [RHS<=5]` | #8251, #8295, #8316, #8317 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8270 `TYPE <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6, REL-L<=0, RIVER<=9) [RHS<=5]` | #8282, #8293, #8307 | condizione ridondante × 3 |
| RHS=TYPE, soglia 5 | #8272 `TYPE <- (LENGTH<=40, LOCATION<=9, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=9, SPAN<=5) [RHS<=5]` | #8297 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8281 `TYPE <- (CLEAR-G<=9, LENGTH<=40, LOCATION<=7, PURPOSE<=6, REL-L<=1, RIVER<=9) [RHS<=5]` | #8311 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #8291 `TYPE <- (ERECTED<=0, LOCATION<=9, PURPOSE<=6, REL-L<=0, T-OR-D<=9) [RHS<=5]` | #8332 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 4 | #8340 `TYPE <- (ID<=1, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #8334, #8339 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #8344 `TYPE <- (ID<=2, LANES<=0.9, LENGTH<=70, MATERIAL<=4, REL-L<=1, RIVER<=1, T-OR-D<=9) [RHS<=0]` | #8436, #8480, #8560 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8657 `TYPE <- (LENGTH<=20, LOCATION<=3, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #8350, #8408, #8482, #8633, #8685, #8730, #8777, #8815, #8824, #8847, #8860 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8353 `TYPE <- (ERECTED<=9, ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #8356, #8410, #8419, #8447, #8877 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #8947 `TYPE <- (ID<=1, LENGTH<=90, LOCATION<=0) [RHS<=0]` | #8354, #8377, #8378, #8409, #8411, #8443, #8478, #8479, #8501, #8504, #8505, #8506, #8523, #8525, #8532, #8536, #8538, #8541, #8542, #8544, #8545, #8547, #8548, #8549, #8550, #8551, #8571, #8585, #8589, #8590, #8678, #8679, #8680, #8722, #8723, #8732, #8733, #8737, #8761, #8786, #8787, #8793, #8811, #8812, #8813, #8828, #8829, #8831, #8835, #8836, #8849, #8864, #8865, #8866, #8867, #8868, #8869, #8887, #8888, #8898, #8905, #8907, #8908, #8928, #8929, #8930, #8932 | condizione ridondante × 67 |
| RHS=TYPE, soglia 0 | #8412 `TYPE <- (ID<=2, LANES<=0.9, LENGTH<=80, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=0]` | #8357, #8435, #8492, #8493, #8543, #8546, #8576, #8624, #8636, #8792, #8895, #8935 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 0 | #8496 `TYPE <- (LENGTH<=20, LOCATION<=6, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #8361, #8397, #8404, #8405, #8417, #8446, #8499, #8592, #8593, #8596, #8597, #8629, #8630, #8671, #8675, #8684, #8695, #8734, #8735, #8748, #8764, #8765, #8767, #8776, #8778, #8796, #8797, #8802, #8833, #8844, #8845, #8886 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8368 `TYPE <- (LANES<=0.9, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #8362, #8422, #8494, #8520, #8537, #8595, #8625, #8800, #8826 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #8484 `TYPE <- (LANES<=0.9, LENGTH<=20, LOCATION<=6, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #8374, #8375, #8402, #8646, #8857, #8901, #8933, #8934 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8495 `TYPE <- (LENGTH<=70, LOCATION<=1, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #8400, #8497, #8513, #8514, #8578, #8594, #8615, #8694, #8747, #8801, #8803, #8804, #8832, #8914 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 6 |
| RHS=TYPE, soglia 0 | #8515 `TYPE <- (LANES<=0.9, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #8401 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #8427 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=0, REL-L<=1) [RHS<=0]` | #8483, #8498, #8521, #8656, #8798, #8859 | condizione ridondante × 6 |
| RHS=TYPE, soglia 0 | #8481 `TYPE <- (LENGTH<=70, LOCATION<=3, PURPOSE<=6, REL-L<=0, RIVER<=9, SPAN<=5) [RHS<=0]` | #8472, #8632, #8683, #8814, #8830, #8863 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8522 `TYPE <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=3, PURPOSE<=7, REL-L<=1, SPAN<=5) [RHS<=0]` | #8766, #8799 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8524 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #8563 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8623 `TYPE <- (LENGTH<=0, LOCATION<=0, SPAN<=5) [RHS<=0]` | #8526, #8726, #8727, #8846, #8861 | condizione ridondante × 5 |
| RHS=TYPE, soglia 0 | #8562 `TYPE <- (LANES<=0.9, LENGTH<=0, MATERIAL<=4, REL-L<=0, SPAN<=5) [RHS<=0]` | #8736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8681 `TYPE <- (LENGTH<=70, LOCATION<=0, REL-L<=0) [RHS<=0]` | #8635, #8650, #8676, #8682, #8711, #8820, #8915 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #8690 `TYPE <- (CLEAR-G<=9, LENGTH<=30, LOCATION<=7, PURPOSE<=6, REL-L<=1, RIVER<=9) [RHS<=0]` | #8691, #8823, #8837 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8939 `TYPE <- (CLEAR-G<=9, ERECTED<=2, LENGTH<=60, T-OR-D<=9) [RHS<=0]` | #8714 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #8739 `TYPE <- (ID<=1, LENGTH<=70, LOCATION<=9, PURPOSE<=7, REL-L<=0, RIVER<=9, T-OR-D<=9) [RHS<=0]` | #8838 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8875 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=10, LOCATION<=2, SPAN<=5) [RHS<=0]` | #8795 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #8842 `TYPE <- (ERECTED<=0, ID<=1, LOCATION<=9, PURPOSE<=6, T-OR-D<=9) [RHS<=0]` | #8951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=TYPE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 7680 | `TYPE <- (LANES<=0.9) [RHS<=8]` | 211 |
| 7686 | `TYPE <- (SPAN<=9) [RHS<=8]` | 415 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 38.29%; il minimo è 38.29%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 8961 a 5934 regole riduce il termine quadratico di circa **2.3 volte** ((8961/5934)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 5271 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_42_3/soglia_9/rfd_potate_bridges_42_3_soglia_9.csv`
