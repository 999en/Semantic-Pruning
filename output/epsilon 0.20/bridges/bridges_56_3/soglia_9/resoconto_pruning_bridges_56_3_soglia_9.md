# Potatura semantica delle RFD — bridges_56_3, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_bridges.csv`
- Dataset: `bridges_56_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 8961 |
| RFD dopo il pruning | 6622 |
| RFD rimosse | 2339 |
| Riduzione | 26.1% |
| Gruppi (RHS, soglia RHS) | 47 |
| Cluster totali | 6622 |
| Cluster con più di una RFD | 414 |
| Cluster da una sola RFD | 6208 |
| RFD con donor set vuoto (non fuse) | 6032 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.83x |

## Lettura del risultato

La riduzione è 26.1% (2339 regole su 8961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 414 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=REL-L, soglia RHS=2. Cluster di 2 regole; rappresentante scelta: #6737 `REL-L <- (ERECTED<=8, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6668 | `REL-L <- (CLEAR-G<=9, ERECTED<=9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | 5 | 20 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 6737 | `REL-L <- (ERECTED<=8, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | 4 | 24 | 0.0000 | 0.0000 | **rappresentante** |

La regola #6668 ha 5 attributi LHS contro 4 di #6737, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=CLEAR-G, soglia RHS=0. Cluster di 20 regole; rappresentante scelta: #4249 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4249 | `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | 4 | 6 | 1.5000 | 0.0000 | **rappresentante** |
| 4434 | `CLEAR-G <- (LENGTH<=50, LOCATION<=7, REL-L<=0, TYPE<=7) [RHS<=0]` | 4 | 5 | 2.9000 | 0.2000 | sbilanciata (somma distanze 2.9000 contro 1.5000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #4249 ha la somma di distanze minima (1.5000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #4434 (2.9000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 9 | #1184 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=1) [RHS<=9]` | #1185, #1187, #1190 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #1202 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #1205, #1218, #1248, #1258 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 8 | #1203 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=1, T-OR-D<=9) [RHS<=8]` | #1232 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1207 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=1, SPAN<=5) [RHS<=8]` | #1222 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1214 `LOCATION <- (ID<=2, LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #1238, #1245, #1254, #1255 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 8 | #1257 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=8]` | #1219, #1220, #1221, #1247 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #1271 `LOCATION <- (LANES<=0.9, LENGTH<=40, RIVER<=1, T-OR-D<=9) [RHS<=7]` | #1272, #1281, #1305, #1344, #1384, #1418, #1430, #1441, #1459 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #1276 `LOCATION <- (ID<=2, LENGTH<=20, RIVER<=9, SPAN<=5, TYPE<=6) [RHS<=7]` | #1365, #1413, #1457, #1469 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #1277 `LOCATION <- (ID<=2, LENGTH<=30, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=7]` | #1419 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1278 `LOCATION <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=70, PURPOSE<=6, T-OR-D<=9) [RHS<=7]` | #1434, #1452 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1420 `LOCATION <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=7]` | #1279 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1293 `LOCATION <- (LANES<=0.9, LENGTH<=40, RIVER<=1, SPAN<=5) [RHS<=7]` | #1294, #1341, #1374, #1393, #1394, #1427 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1321 `LOCATION <- (ID<=2, LENGTH<=40, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=7]` | #1456 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1390 `LOCATION <- (LANES<=0.9, LENGTH<=40, RIVER<=9, T-OR-D<=9, TYPE<=6) [RHS<=7]` | #1335, #1366, #1422, #1477 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #1343 `LOCATION <- (LANES<=0.9, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | #1360, #1446 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #1357 `LOCATION <- (LENGTH<=20, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=7]` | #1437 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #1531 `LOCATION <- (LENGTH<=40, MATERIAL<=2, PURPOSE<=6, REL-L<=9, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #1485, #1566, #1675, #1712 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #1492 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #1557, #1666, #1746, #1761 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 6 | #1635 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #1497 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #1551 `LOCATION <- (LANES<=0.9, LENGTH<=70, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #1498, #1552, #1569, #1570, #1573, #1587, #1617, #1657, #1679, #1723, #1727 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1634 `LOCATION <- (LENGTH<=20, PURPOSE<=6, REL-L<=9, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #1588, #1651 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1830 `LOCATION <- (LANES<=0.9, LENGTH<=20, REL-L<=1, RIVER<=9) [RHS<=5]` | #1816 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1893 `LOCATION <- (CLEAR-G<=9, LENGTH<=30, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=5]` | #1819, #1843, #1913, #1919 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 5 | #1914 `LOCATION <- (LENGTH<=20, PURPOSE<=6, RIVER<=9, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=5]` | #1881, #1918 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 3 | #2057 `LOCATION <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=30, PURPOSE<=6, T-OR-D<=9) [RHS<=3]` | #2068, #2109, #2166 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #2178 `LOCATION <- (CLEAR-G<=9, ERECTED<=2, LENGTH<=30, PURPOSE<=6, T-OR-D<=9) [RHS<=2]` | #2180, #2239, #2296 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 8 | #2393 `PURPOSE <- (T-OR-D<=9) [RHS<=8]` | #2394, #2398, #2402 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 8 | #2397 `PURPOSE <- (SPAN<=9) [RHS<=8]` | #2399, #2401 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #2405 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #2406, #2416, #2417, #2436, #2488, #2535 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2422 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #2408, #2423, #2427, #2429, #2433, #2435, #2437, #2470, #2471, #2478, #2482, #2490, #2500, #2522 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 7 | #2409 `PURPOSE <- (ERECTED<=0, ID<=1) [RHS<=7]` | #2453 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2536 `PURPOSE <- (ERECTED<=6, LOCATION<=9, SPAN<=5) [RHS<=7]` | #2410, #2442 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2545 `PURPOSE <- (ERECTED<=4, RIVER<=9, SPAN<=5) [RHS<=7]` | #2440, #2495, #2534, #2546 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2449 `PURPOSE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #2450, #2492, #2539 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2451 `PURPOSE <- (ERECTED<=1, ID<=1, REL-L<=0) [RHS<=7]` | #2517, #2520, #2524 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2493 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, LOCATION<=9) [RHS<=7]` | #2457, #2459, #2487, #2505 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2460 `PURPOSE <- (ERECTED<=2, RIVER<=9, TYPE<=7) [RHS<=7]` | #2467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2462 `PURPOSE <- (ERECTED<=3, LOCATION<=9, MATERIAL<=4, REL-L<=0) [RHS<=7]` | #2464, #2528 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2463 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #2481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2465 `PURPOSE <- (ERECTED<=3, RIVER<=9, T-OR-D<=9, TYPE<=7) [RHS<=7]` | #2496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2529 `PURPOSE <- (ERECTED<=2, LENGTH<=90, MATERIAL<=4) [RHS<=7]` | #2468, #2480 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2506 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #2479 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2483 `PURPOSE <- (LENGTH<=20, MATERIAL<=2, RIVER<=9) [RHS<=7]` | #2547 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2530 `PURPOSE <- (ERECTED<=9, LENGTH<=90, MATERIAL<=2) [RHS<=7]` | #2486 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2526 `PURPOSE <- (ERECTED<=3, MATERIAL<=4, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #2489 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2548 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #2491 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2525 `PURPOSE <- (ERECTED<=4, MATERIAL<=2, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #2497 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2508 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=4) [RHS<=7]` | #2502, #2511, #2518 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2550 `PURPOSE <- (ERECTED<=1, LENGTH<=90) [RHS<=7]` | #2541, #2544 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 6 | #2554 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #2555, #2556, #2558, #2559, #2560, #2561, #2563, #2564, #2565, #2566, #2567, #2568, #2569, #2570, #2571, #2572, #2573, #2574, #2576, #2577, #2581, #2582, #2585, #2586, #2587, #2589, #2590 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=PURPOSE, soglia 4 | #2592 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #2593, #2594, #2596, #2597, #2599, #2600, #2601, #2602, #2603, #2604, #2605, #2606, #2607, #2609, #2611, #2613, #2614, #2615, #2616, #2617, #2618, #2620, #2621 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 0 | #3135 `PURPOSE <- (ERECTED<=0, LENGTH<=90) [RHS<=0]` | #2622, #2627, #2630, #2631, #2632, #2644, #2655, #2656, #2657, #2658, #2659, #2660, #2661, #2662, #2663, #2665, #2666, #2667, #2670, #2671, #2672, #2679, #2680, #2681, #2684, #2686, #2687, #2688, #2691, #2699, #2702, #2703, #2704, #2705, #2706, #2707, #2708, #2723, #2737, #2738, #2753, #2759, #2795, #2799, #2817, #2821, #2826, #2829, #2848, #2849, #2851, #2859, #2877, #2879, #2880, #2881, #2887, #2888, #2889, #2890, #2893, #2895, #2910, #2911, #2916, #2930, #2931, #2932, #2945, #2948, #2953, #2955, #2956, #2957, #2959, #2962, #2980, #2981, #2982, #2992, #2993, #3003, #3004, #3005, #3007, #3008, #3020, #3021, #3036, #3038, #3039, #3041, #3044, #3045, #3047, #3048, #3049, #3059, #3061, #3085, #3086, #3087, #3088, #3106, #3122, #3127, #3129, #3130, #3131, #3134, #3138, #3143 | condizione ridondante × 112 |
| RHS=PURPOSE, soglia 0 | #2645 `PURPOSE <- (ERECTED<=0, LANES<=0.9, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #2650, #2664, #2673, #2816, #2823, #2833, #2883, #2924, #2940, #2941, #3023, #3024, #3074 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 0 | #2742 `PURPOSE <- (LANES<=0.9, LENGTH<=20, REL-L<=0, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #2654, #2802, #2885, #3076 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #3114 `PURPOSE <- (ERECTED<=0, LANES<=0.9, MATERIAL<=4, REL-L<=9, TYPE<=5) [RHS<=0]` | #3040, #3051, #3123, #3128, #3137, #3139 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=LENGTH, soglia 50 | #3198 `LENGTH <- (ID<=1, LOCATION<=0, PURPOSE<=7, REL-L<=0, TYPE<=5) [RHS<=50]` | #3192, #3194, #3195, #3196, #3197, #3199, #3200, #3201, #3202, #3203, #3204, #3205, #3206, #3207, #3208 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 0 | #3399 `LENGTH <- (ID<=1, LOCATION<=0, REL-L<=0, SPAN<=5, T-OR-D<=9, TYPE<=4) [RHS<=0]` | #3308, #3351, #3353, #3362, #3366, #3367, #3415, #3429 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3470 `LANES <- (CLEAR-G<=9, ERECTED<=5, LENGTH<=90, LOCATION<=9, TYPE<=4) [RHS<=0]` | #3454, #3471, #3472, #3504, #3505, #3515, #3516, #3549, #3550, #3633, #3645, #3970, #4073, #4074 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 0 | #3701 `LANES <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=70, LOCATION<=9) [RHS<=0]` | #3927, #4091 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3813 `LANES <- (ERECTED<=7, ID<=1, LENGTH<=90, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #4003 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4122 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #4121, #4127, #4156, #4210, #4226, #4396, #4424, #4433, #4544, #4620, #4651 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #4123 `CLEAR-G <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #4128, #4180, #4208, #4227, #4326, #4349, #4362, #4510, #4511, #4532, #4536, #4600, #4618 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=CLEAR-G, soglia 0 | #4367 `CLEAR-G <- (ERECTED<=7, LENGTH<=80, LOCATION<=1) [RHS<=0]` | #4125, #4219, #4221, #4223, #4246, #4306, #4310, #4353, #4386, #4410, #4452, #4486, #4552, #4585, #4686 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4126 `CLEAR-G <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #4129, #4146, #4175, #4295, #4296, #4334, #4346, #4348, #4377, #4406, #4423, #4436, #4500, #4509, #4513, #4567, #4599, #4657, #4691, #4694 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4483 `CLEAR-G <- (ID<=1, LENGTH<=70, LOCATION<=3, TYPE<=5) [RHS<=0]` | #4130, #4131, #4133, #4164, #4178, #4184, #4217, #4233, #4234, #4237, #4251, #4267, #4278, #4302, #4314, #4315, #4319, #4413, #4426, #4442, #4443, #4454, #4455, #4472, #4476, #4477, #4506, #4515, #4516, #4551, #4622, #4624, #4648, #4667, #4670, #4702 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4139 `CLEAR-G <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=0]` | #4230, #4231, #4232, #4335, #4632, #4659, #4660, #4717, #4718, #4719 | condizione ridondante × 10 |
| RHS=CLEAR-G, soglia 0 | #4250 `CLEAR-G <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #4147, #4162, #4381, #4408, #4491, #4558, #4572, #4589 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4591 `CLEAR-G <- (LENGTH<=50, LOCATION<=9, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #4148, #4155, #4173, #4176, #4186, #4189, #4190, #4240, #4270, #4271, #4272, #4277, #4287, #4293, #4294, #4297, #4298, #4332, #4333, #4336, #4375, #4376, #4391, #4397, #4398, #4399, #4404, #4405, #4407, #4427, #4428, #4430, #4435, #4492, #4512, #4514, #4527, #4528, #4539, #4545, #4546, #4548, #4549, #4553, #4554, #4555, #4559, #4568, #4575, #4578, #4581, #4583, #4604, #4611, #4619, #4621, #4626, #4655, #4661, #4683, #4690, #4692, #4693 | condizione ridondante × 59; sbilanciata × 4 |
| RHS=CLEAR-G, soglia 0 | #4149 `CLEAR-G <- (ERECTED<=7, LENGTH<=50, RIVER<=1) [RHS<=0]` | #4150, #4151, #4166, #4220, #4222, #4235, #4245, #4305, #4309, #4311, #4339, #4340, #4341, #4355, #4356, #4357, #4360, #4369, #4370, #4372, #4388, #4392, #4432, #4439, #4478, #4488, #4489, #4518, #4519, #4520, #4521, #4522, #4565, #4706 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=CLEAR-G, soglia 0 | #4260 `CLEAR-G <- (LENGTH<=40, LOCATION<=9, SPAN<=3, TYPE<=4) [RHS<=0]` | #4152, #4161, #4264, #4286, #4299, #4415, #4462, #4530, #4562, #4679 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4154 `CLEAR-G <- (LANES<=0.9, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #4193, #4323, #4359, #4421, #4456, #4540, #4682 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #4249 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #4157, #4158, #4163, #4165, #4174, #4182, #4202, #4239, #4274, #4322, #4358, #4395, #4422, #4434, #4543, #4592, #4602, #4656, #4677 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #4371 `CLEAR-G <- (ERECTED<=3, LENGTH<=70, LOCATION<=7) [RHS<=0]` | #4167, #4168, #4169, #4196, #4214, #4218, #4242, #4243, #4244, #4303, #4352, #4354, #4401, #4412, #4438, #4440, #4447, #4459, #4460, #4461, #4484, #4487, #4493, #4494, #4498, #4499, #4537, #4538, #4595, #4596 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4201 `CLEAR-G <- (LENGTH<=20, PURPOSE<=6, REL-L<=0, RIVER<=9) [RHS<=0]` | #4170, #4188, #4255, #4284, #4337, #4383, #4417, #4503, #4542, #4561, #4582, #4638, #4681 | condizione ridondante × 13 |
| RHS=CLEAR-G, soglia 0 | #4466 `CLEAR-G <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #4171, #4351, #4480, #4609, #4654 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #4224 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | #4177, #4205, #4207, #4325, #4378, #4598, #4605, #4610, #4617 | condizione ridondante × 9 |
| RHS=CLEAR-G, soglia 0 | #4450 `CLEAR-G <- (LENGTH<=10, LOCATION<=7, MATERIAL<=2) [RHS<=0]` | #4179, #4194, #4199, #4269, #4289, #4347, #4403, #4444, #4445, #4446, #4501, #4569, #4584, #4588, #4603, #4613, #4614, #4631, #4664 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4724 `CLEAR-G <- (ERECTED<=9, LENGTH<=0) [RHS<=0]` | #4187, #4212, #4285, #4312 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #4197 `CLEAR-G <- (ERECTED<=3, ID<=1, LANES<=0.9, LOCATION<=1) [RHS<=0]` | #4206, #4266, #4374, #4464, #4468, #4541, #4547, #4580, #4594 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4259 `CLEAR-G <- (LENGTH<=10, LOCATION<=5, SPAN<=3, TYPE<=7) [RHS<=0]` | #4203, #4275, #4329, #4389, #4463, #4533, #4560, #4566, #4586, #4643, #4700 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4697 `CLEAR-G <- (LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=0]` | #4209, #4313, #4365, #4441, #4523, #4526, #4636, #4637, #4644 | condizione ridondante × 9 |
| RHS=CLEAR-G, soglia 0 | #4696 `CLEAR-G <- (LENGTH<=70, REL-L<=1, SPAN<=3, TYPE<=3) [RHS<=0]` | #4211, #4263, #4280, #4283, #4304, #4321, #4327, #4474, #4502, #4504, #4505, #4524, #4525, #4529, #4641, #4642, #4650, #4652, #4680, #4701 | condizione ridondante × 20 |
| RHS=CLEAR-G, soglia 0 | #4363 `CLEAR-G <- (LENGTH<=70, LOCATION<=2, MATERIAL<=4, T-OR-D<=9) [RHS<=0]` | #4238, #4420, #4425, #4431, #4590 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4411 `CLEAR-G <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #4256, #4262, #4419, #4490 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #4658 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=0]` | #4265 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4273 `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, REL-L<=1, RIVER<=9) [RHS<=0]` | #4320, #4328, #4350, #4394, #4473, #4556 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #4307 `CLEAR-G <- (ID<=1, LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #4276, #4291, #4308, #4330, #4342, #4343, #4344, #4387, #4708 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4290 `CLEAR-G <- (ID<=1, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #4465 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4331 `CLEAR-G <- (LANES<=0.9, LOCATION<=1, MATERIAL<=4, REL-L<=9, TYPE<=5) [RHS<=0]` | #4675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4453 `CLEAR-G <- (LENGTH<=10, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #4364, #4574 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4645 `CLEAR-G <- (ERECTED<=9, LENGTH<=40, REL-L<=0) [RHS<=0]` | #4448, #4646 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4467 `CLEAR-G <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #4639, #4640 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4485 `CLEAR-G <- (ID<=1, LENGTH<=30, LOCATION<=4, TYPE<=7) [RHS<=0]` | #4616, #4707 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4507 `CLEAR-G <- (LANES<=0.9, LOCATION<=1, REL-L<=9, SPAN<=5, TYPE<=4) [RHS<=0]` | #4508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4531 `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, RIVER<=9, T-OR-D<=9) [RHS<=0]` | #4535, #4627, #4630 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #4615 `CLEAR-G <- (ID<=1, LENGTH<=50, MATERIAL<=4, RIVER<=1) [RHS<=0]` | #4534 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4635 `CLEAR-G <- (LENGTH<=70, LOCATION<=9, REL-L<=9, SPAN<=3, TYPE<=4) [RHS<=0]` | #4722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4726 `T-OR-D <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #4861, #4962, #5032 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4738 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #4727 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4732 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #4927, #4957, #5003, #5171 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #5052 `T-OR-D <- (ID<=1, LENGTH<=30, SPAN<=5) [RHS<=0]` | #4736, #4826, #5157 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4741 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=4, PURPOSE<=6, REL-L<=9, TYPE<=5) [RHS<=0]` | #4743, #4834, #4835, #4839, #4974, #5014 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4742 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=9, PURPOSE<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #4756, #4757, #4840, #4897, #4992, #5015, #5051 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #4745 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=7) [RHS<=0]` | #4789, #4812, #4894, #5097 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4827 `T-OR-D <- (ERECTED<=9, LENGTH<=90, LOCATION<=9, TYPE<=5) [RHS<=0]` | #4747, #4762, #4768, #4828, #4924, #5034, #5059, #5119, #5175, #5195 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4748 `T-OR-D <- (ERECTED<=9, LENGTH<=20, RIVER<=9) [RHS<=0]` | #4925 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4875 `T-OR-D <- (ERECTED<=0, ID<=1, LOCATION<=4) [RHS<=0]` | #4749, #4820, #5142, #5152 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #4907 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=1, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #4750, #4754, #5136 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5049 `T-OR-D <- (ERECTED<=0, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #4751 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5143 `T-OR-D <- (ERECTED<=9, ID<=1, LOCATION<=2, SPAN<=5) [RHS<=0]` | #4758, #5154 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4764 `T-OR-D <- (ERECTED<=9, ID<=1, LANES<=0.9, LENGTH<=90) [RHS<=0]` | #4871, #5070, #5180 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5082 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, LOCATION<=4, TYPE<=6) [RHS<=0]` | #4767, #4806, #4892, #4893, #5083 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5125 `T-OR-D <- (ERECTED<=3, LENGTH<=90, REL-L<=1) [RHS<=0]` | #4772, #4807, #4813, #4851, #4930, #5058, #5133 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #4784 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #4773, #4909, #4910, #5124, #5193 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4777 `T-OR-D <- (CLEAR-G<=9, ERECTED<=2, LANES<=0.9, LOCATION<=4, REL-L<=1) [RHS<=0]` | #4778, #4788 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4822 `T-OR-D <- (ERECTED<=7, ID<=1, LENGTH<=70, TYPE<=5) [RHS<=0]` | #4779, #4780, #4823, #4901, #4934 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4853 `T-OR-D <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #4783, #5064, #5077, #5166, #5182 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4794 `T-OR-D <- (CLEAR-G<=9, ERECTED<=0, LANES<=0.9, LOCATION<=2) [RHS<=0]` | #4785, #4786, #4939, #5062, #5089, #5090 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #4790 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=0) [RHS<=0]` | #4941, #4995, #5116, #5181 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4793 `T-OR-D <- (ERECTED<=5, LENGTH<=90, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #4830, #4831 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4877 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=1) [RHS<=0]` | #4795, #5145, #5150, #5151 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #4803 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #5113 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4999 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=2, SPAN<=5) [RHS<=0]` | #4809, #4950, #5081 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4810 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=9, SPAN<=5) [RHS<=0]` | #4915, #5112 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4816 `T-OR-D <- (LENGTH<=40, MATERIAL<=4, RIVER<=1, TYPE<=5) [RHS<=0]` | #4872, #4976, #5111, #5148, #5156 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #4818 `T-OR-D <- (CLEAR-G<=9, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #5159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4926 `T-OR-D <- (ERECTED<=9, LENGTH<=90, LOCATION<=2) [RHS<=0]` | #4829, #4833, #4848, #4943, #4948, #4961, #4983, #5001, #5053, #5078, #5087, #5155, #5191 | condizione ridondante × 13 |
| RHS=T-OR-D, soglia 0 | #4913 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=1) [RHS<=0]` | #4847, #5063, #5165 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4858 `T-OR-D <- (ERECTED<=9, ID<=1, LOCATION<=3, PURPOSE<=5, REL-L<=1) [RHS<=0]` | #4899, #4945, #5041 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4881 `T-OR-D <- (LENGTH<=0, TYPE<=4) [RHS<=0]` | #4863, #4912, #4952, #5067, #5110, #5184 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #5126 `T-OR-D <- (ERECTED<=4, LENGTH<=80, REL-L<=1) [RHS<=0]` | #4908, #4987 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5055 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=3, SPAN<=5, TYPE<=6) [RHS<=0]` | #4937, #5173 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4938 `T-OR-D <- (LANES<=0.9, LENGTH<=80, LOCATION<=9, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=0]` | #5176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4986 `T-OR-D <- (ERECTED<=3, ID<=1, LENGTH<=90, REL-L<=1) [RHS<=0]` | #4955, #5012, #5013, #5018, #5046, #5047, #5129 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #5066 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, TYPE<=4) [RHS<=0]` | #4959, #5104, #5186 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4965 `T-OR-D <- (ERECTED<=1, LENGTH<=90, TYPE<=6) [RHS<=0]` | #4981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4993 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, SPAN<=9) [RHS<=0]` | #5021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5027 `T-OR-D <- (LANES<=0.9, LENGTH<=50, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5044, #5045, #5068, #5069 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #5054 `T-OR-D <- (LANES<=0.9, LENGTH<=80, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #5029, #5174 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5164 `T-OR-D <- (LANES<=0.9, LENGTH<=0) [RHS<=0]` | #5185 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #5201 `MATERIAL <- (ERECTED<=9, LOCATION<=0) [RHS<=5]` | #5207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #5202 `MATERIAL <- (T-OR-D<=9) [RHS<=5]` | #5203, #5206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5227 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #5245, #5278, #5312, #5356, #5403, #5455 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #5228 `MATERIAL <- (ERECTED<=9, LOCATION<=0, REL-L<=0) [RHS<=3]` | #5288, #5307, #5404 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #5240 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, SPAN<=5) [RHS<=3]` | #5230, #5242, #5261, #5367, #5428, #5452, #5462 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #5236 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=1, TYPE<=6) [RHS<=3]` | #5340, #5432 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5333 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=6, SPAN<=3) [RHS<=3]` | #5247 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5289 `MATERIAL <- (LANES<=0.9, LENGTH<=90, LOCATION<=9, REL-L<=0, TYPE<=7) [RHS<=3]` | #5291, #5309, #5314, #5372, #5393, #5401, #5427, #5431 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5321 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90) [RHS<=3]` | #5446 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5487 `MATERIAL <- (LENGTH<=40, LOCATION<=1, TYPE<=4) [RHS<=0]` | #5626, #5631, #5780, #5785, #5963 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #5504 `MATERIAL <- (ERECTED<=6, LOCATION<=0, REL-L<=0) [RHS<=0]` | #5570, #5665, #5843, #5878, #5918, #5927 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #5506 `MATERIAL <- (ERECTED<=0, LOCATION<=9, REL-L<=0) [RHS<=0]` | #5596, #5696, #5944 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #5527 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=1, TYPE<=5) [RHS<=0]` | #5630, #5779, #5961, #5978 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5943 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #5595, #5727, #5775, #5979 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #5672 `MATERIAL <- (LANES<=0.9, LENGTH<=20, REL-L<=0, RIVER<=9) [RHS<=0]` | #5653, #5654, #5673, #5694, #5728, #5826, #5854, #5900, #5911 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 0 | #5908 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, TYPE<=5) [RHS<=0]` | #5667, #5671, #5717, #5855, #5912, #5917, #5965, #5976 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 0 | #5959 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, LOCATION<=1, SPAN<=5) [RHS<=0]` | #5712 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6074 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=9) [RHS<=6]` | #6040, #6043, #6055, #6077, #6098, #6126, #6127, #6161, #6165, #6186 | condizione ridondante × 10 |
| RHS=SPAN, soglia 6 | #6062 `SPAN <- (LENGTH<=90, LOCATION<=3, REL-L<=0) [RHS<=6]` | #6041, #6044 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6063 `SPAN <- (LENGTH<=40, LOCATION<=9, REL-L<=0) [RHS<=6]` | #6045, #6100 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=SPAN, soglia 6 | #6049 `SPAN <- (ERECTED<=0, LANES<=0.9, LOCATION<=9) [RHS<=6]` | #6046, #6048, #6064, #6108, #6149, #6178, #6220 | condizione ridondante × 7 |
| RHS=SPAN, soglia 6 | #6146 `SPAN <- (ERECTED<=5, ID<=1, LANES<=0.9, LOCATION<=2, T-OR-D<=9) [RHS<=6]` | #6047, #6059, #6084, #6129 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #6050 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=1) [RHS<=6]` | #6145, #6148, #6166, #6211 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #6070 `SPAN <- (ERECTED<=9, LENGTH<=90, TYPE<=5) [RHS<=6]` | #6053, #6057, #6067, #6068, #6069, #6090, #6091, #6092, #6167 | condizione ridondante × 9 |
| RHS=SPAN, soglia 6 | #6156 `SPAN <- (ERECTED<=0, LOCATION<=9, TYPE<=5) [RHS<=6]` | #6056, #6079, #6096, #6097, #6104, #6132, #6207 | condizione ridondante × 7 |
| RHS=SPAN, soglia 6 | #6060 `SPAN <- (ERECTED<=9, LENGTH<=90, RIVER<=1) [RHS<=6]` | #6212 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6185 `SPAN <- (LENGTH<=90, LOCATION<=2, RIVER<=9) [RHS<=6]` | #6061, #6214 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6065 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=3, PURPOSE<=6, T-OR-D<=9) [RHS<=6]` | #6073, #6101, #6105, #6116, #6144, #6194, #6195 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #6072 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=7, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6117, #6118 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6078 `SPAN <- (ERECTED<=2, ID<=1, LANES<=0.9, PURPOSE<=6, REL-L<=9, RIVER<=9) [RHS<=6]` | #6110, #6152 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6082 `SPAN <- (ERECTED<=0, RIVER<=9) [RHS<=6]` | #6124, #6171, #6175, #6193, #6196, #6219 | condizione ridondante × 6 |
| RHS=SPAN, soglia 6 | #6083 `SPAN <- (ERECTED<=3, LOCATION<=7, PURPOSE<=3, REL-L<=0, RIVER<=9) [RHS<=6]` | #6187, #6188, #6213 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6199 `SPAN <- (LANES<=0.9, LENGTH<=90) [RHS<=6]` | #6085, #6111, #6128, #6209 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #6173 `SPAN <- (ID<=1, LENGTH<=90, TYPE<=5) [RHS<=6]` | #6086, #6208, #6223 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #6093 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #6162, #6172 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6102 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6215 `SPAN <- (ID<=1, LENGTH<=90, LOCATION<=4) [RHS<=6]` | #6103, #6197 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6221 `SPAN <- (ERECTED<=3, LENGTH<=90) [RHS<=6]` | #6106, #6114, #6179, #6180, #6182, #6203, #6204 | condizione ridondante × 7 |
| RHS=SPAN, soglia 6 | #6163 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #6107, #6113, #6141, #6147, #6168, #6181, #6202 | condizione ridondante × 7 |
| RHS=SPAN, soglia 6 | #6125 `SPAN <- (ERECTED<=9, ID<=1, LOCATION<=3, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=6]` | #6130, #6131, #6153, #6154 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6135 `SPAN <- (LENGTH<=90, LOCATION<=1) [RHS<=6]` | #6136 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6139 `SPAN <- (ERECTED<=5, ID<=1, LANES<=0.9, LOCATION<=3, REL-L<=1) [RHS<=6]` | #6140, #6143 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6150 `SPAN <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=9) [RHS<=6]` | #6155, #6183, #6189 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 4 | #6231 `SPAN <- (ERECTED<=0, LENGTH<=90) [RHS<=4]` | #6224, #6230 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #6259 `SPAN <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=0]` | #6238, #6244, #6248, #6251, #6263, #6275, #6278, #6282, #6300, #6313, #6329, #6339, #6348, #6366, #6392, #6407, #6448, #6463, #6475, #6492, #6497, #6527 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=SPAN, soglia 0 | #6253 `SPAN <- (ERECTED<=0, LENGTH<=90, RIVER<=9) [RHS<=0]` | #6239, #6246, #6262, #6274, #6280, #6289, #6306, #6323, #6332, #6340, #6350, #6376, #6391, #6406, #6433, #6450, #6465, #6470, #6476, #6483, #6520, #6551 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6344 `SPAN <- (CLEAR-G<=9, ERECTED<=0, LENGTH<=90) [RHS<=0]` | #6250, #6261, #6273, #6296, #6307, #6334, #6357, #6378, #6395, #6408, #6449, #6464, #6478, #6496, #6516, #6531 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #6283 `SPAN <- (ERECTED<=0, ID<=1, LANES<=0.9, LOCATION<=8) [RHS<=0]` | #6252, #6267, #6268, #6326, #6499 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6361 `SPAN <- (ERECTED<=2, LANES<=0.9, LOCATION<=1, MATERIAL<=2) [RHS<=0]` | #6276, #6316, #6318, #6319, #6324, #6354, #6355, #6403, #6482, #6491, #6494, #6532 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #6439 `SPAN <- (ERECTED<=2, ID<=1, LOCATION<=3, MATERIAL<=4, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #6315, #6373, #6387, #6547 | condizione ridondante × 4 |
| RHS=SPAN, soglia 0 | #6317 `SPAN <- (ERECTED<=2, LANES<=0.9, LOCATION<=2, MATERIAL<=4, PURPOSE<=6, T-OR-D<=9) [RHS<=0]` | #6353, #6398, #6441 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #6537 `SPAN <- (ID<=1, LENGTH<=0, LOCATION<=1) [RHS<=0]` | #6336, #6358, #6410, #6452, #6454, #6500, #6509 | condizione ridondante × 7 |
| RHS=SPAN, soglia 0 | #6411 `SPAN <- (ERECTED<=0, LENGTH<=90, TYPE<=5) [RHS<=0]` | #6342, #6384, #6400, #6458, #6466, #6471, #6479, #6512, #6538 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #6420 `SPAN <- (ERECTED<=0, ID<=1, LANES<=0.9, RIVER<=9) [RHS<=0]` | #6388 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #6431 `SPAN <- (ERECTED<=2, LANES<=0.9, LOCATION<=1, TYPE<=7) [RHS<=0]` | #6414, #6432, #6484 | condizione ridondante × 3 |
| RHS=SPAN, soglia 0 | #6488 `SPAN <- (ERECTED<=0, ID<=1, LANES<=0.9, LOCATION<=9, REL-L<=1) [RHS<=0]` | #6526, #6533 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6539 `SPAN <- (ERECTED<=2, LENGTH<=90, REL-L<=0, TYPE<=6) [RHS<=0]` | #6517 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6552 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #6719, #6730 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6553 `REL-L <- (CLEAR-G<=9, LENGTH<=10, RIVER<=9) [RHS<=2]` | #6567 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6720 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #6554, #6722 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6555 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6556 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6582, #6692 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6559 `REL-L <- (ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6738 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6560 `REL-L <- (LENGTH<=0, LOCATION<=9, TYPE<=7) [RHS<=2]` | #6657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6561 `REL-L <- (LENGTH<=30, LOCATION<=9, TYPE<=5) [RHS<=2]` | #6577, #6579, #6580, #6612 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #6562 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #6563 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6564 `REL-L <- (ID<=1, LENGTH<=30, RIVER<=9) [RHS<=2]` | #6804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6566 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #6568 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6569 `REL-L <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6666, #6689, #6733 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #6570 `REL-L <- (ERECTED<=7, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6669, #6670, #6676, #6679, #6707, #6735, #6742 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #6571 `REL-L <- (ERECTED<=9, LENGTH<=0, RIVER<=9) [RHS<=2]` | #6677, #6708 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6572 `REL-L <- (ERECTED<=5, LENGTH<=90, RIVER<=9) [RHS<=2]` | #6581, #6603, #6604, #6614, #6671, #6678, #6680, #6681, #6682, #6696, #6710, #6711, #6718, #6725, #6726, #6741, #6745, #6746, #6756, #6757, #6789, #6790, #6796, #6797 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=REL-L, soglia 2 | #6573 `REL-L <- (ID<=2, LENGTH<=40, RIVER<=9, SPAN<=5, TYPE<=7) [RHS<=2]` | #6729 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6660 `REL-L <- (ID<=1, LENGTH<=90, TYPE<=4) [RHS<=2]` | #6574 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6578 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6576, #6637 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6683 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #6584, #6693, #6702, #6713 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #6723 `REL-L <- (ERECTED<=9, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6585 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6586 `REL-L <- (LENGTH<=10, MATERIAL<=4, SPAN<=5, TYPE<=7) [RHS<=2]` | #6587, #6622, #6703, #6783 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6589 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=9, T-OR-D<=9, TYPE<=7) [RHS<=2]` | #6593, #6776 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6590 `REL-L <- (LANES<=0.9, LENGTH<=70, MATERIAL<=4, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #6739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6595 `REL-L <- (ERECTED<=8, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6754 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6727 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6597, #6798 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #6598 `REL-L <- (ID<=2, LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6613 `REL-L <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6599, #6600, #6643, #6644 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #6601 `REL-L <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #6629, #6688, #6811 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6615 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=9, SPAN<=9) [RHS<=2]` | #6602, #6619, #6664 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6605 `REL-L <- (LENGTH<=10, MATERIAL<=2, SPAN<=5) [RHS<=2]` | #6663 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6736 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #6606 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6608 `REL-L <- (ID<=1, LANES<=0.9, LOCATION<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6632 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6744 `REL-L <- (LENGTH<=70, MATERIAL<=4, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6610, #6662 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6618 `REL-L <- (ERECTED<=0, PURPOSE<=6, RIVER<=9) [RHS<=2]` | #6611, #6684 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6786 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=9, SPAN<=9) [RHS<=2]` | #6616, #6655, #6701 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #6621 `REL-L <- (LENGTH<=90, LOCATION<=0) [RHS<=2]` | #6654 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6626 `REL-L <- (ID<=2, LENGTH<=40, PURPOSE<=6, RIVER<=9, SPAN<=5) [RHS<=2]` | #6685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6774 `REL-L <- (CLEAR-G<=9, ID<=2, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6631, #6641, #6699 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6717 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6633, #6634, #6635 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6636 `REL-L <- (LANES<=0.9, LENGTH<=70, LOCATION<=9, MATERIAL<=4) [RHS<=2]` | #6787 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6640 `REL-L <- (ERECTED<=0, ID<=1, LOCATION<=9) [RHS<=2]` | #6772 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6709 `REL-L <- (ERECTED<=9, LENGTH<=20, TYPE<=5) [RHS<=2]` | #6646, #6763, #6785 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6716 `REL-L <- (LANES<=0.9, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6647 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6667 `REL-L <- (LENGTH<=10, MATERIAL<=2, PURPOSE<=7) [RHS<=2]` | #6648, #6649, #6780, #6781 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #6651 `REL-L <- (ID<=1, LANES<=0.9, LOCATION<=4, MATERIAL<=4, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6732 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6656 `REL-L <- (ERECTED<=1, ID<=1, LOCATION<=9, T-OR-D<=9) [RHS<=2]` | #6802 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6658 `REL-L <- (LENGTH<=40, RIVER<=9, TYPE<=5) [RHS<=2]` | #6788 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6808 `REL-L <- (LENGTH<=30, LOCATION<=9, PURPOSE<=6) [RHS<=2]` | #6659, #6760 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6737 `REL-L <- (ERECTED<=8, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6668 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6794 `REL-L <- (LANES<=0.9, LOCATION<=6, MATERIAL<=4, SPAN<=9, TYPE<=4) [RHS<=2]` | #6672, #6764 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6691 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=9, SPAN<=9) [RHS<=2]` | #6799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6695 `REL-L <- (CLEAR-G<=9, LANES<=0.9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6714 `REL-L <- (CLEAR-G<=9, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #6697, #6715 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6698 `REL-L <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=6, SPAN<=5) [RHS<=2]` | #6731 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6704 `REL-L <- (LANES<=0.9, LOCATION<=0, MATERIAL<=4) [RHS<=2]` | #6793 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6712 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=2]` | #6775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6721 `REL-L <- (LENGTH<=30, LOCATION<=9, MATERIAL<=4) [RHS<=2]` | #6748 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6766 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=9) [RHS<=2]` | #6740 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6800 `REL-L <- (ERECTED<=5, LOCATION<=3, SPAN<=9) [RHS<=2]` | #6743, #6758 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6749 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, TYPE<=7) [RHS<=2]` | #6807 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6762 `REL-L <- (ERECTED<=9, LOCATION<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6750 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6751 `REL-L <- (LENGTH<=70, LOCATION<=9, MATERIAL<=4, RIVER<=9) [RHS<=2]` | #6769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6768 `REL-L <- (LANES<=0.9, LENGTH<=70, MATERIAL<=4, RIVER<=9) [RHS<=2]` | #6759 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6765 `REL-L <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #6761 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6806 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6771 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #6823 `REL-L <- (LENGTH<=10, LOCATION<=7, TYPE<=4) [RHS<=1]` | #6815, #6816, #6825, #6851, #6860, #6878, #6879, #6881, #6925, #6929, #6947, #6948, #6954, #6955, #7020, #7027, #7041, #7042, #7064, #7090, #7122, #7123 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6999 `REL-L <- (LENGTH<=0, LOCATION<=2, MATERIAL<=2) [RHS<=1]` | #6818, #6927, #7067, #7126 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #6871 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #6819, #6866, #6867, #6912, #6913 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #6896 `REL-L <- (ERECTED<=5, ID<=1, LOCATION<=6, PURPOSE<=5, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #6820, #6898, #6938, #6939, #6967 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6861 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=9, SPAN<=9, TYPE<=5) [RHS<=1]` | #6821, #6931, #6944, #6956, #6984, #7001, #7007, #7095, #7096 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 1 | #6994 `REL-L <- (ERECTED<=3, LENGTH<=30, TYPE<=5) [RHS<=1]` | #6822, #6827, #6833, #6834, #6852, #6884, #6885, #6887, #6890, #6891, #6892, #6893, #6894, #6895, #6897, #6899, #6937, #6941, #7021, #7022, #7029, #7033, #7035, #7036, #7038, #7039, #7043, #7061, #7062, #7071, #7073, #7074, #7075, #7076, #7078, #7079 | condizione ridondante × 36 |
| RHS=REL-L, soglia 1 | #6826 `REL-L <- (LENGTH<=10, LOCATION<=5, TYPE<=5) [RHS<=1]` | #6824, #6849, #7124, #7127, #7132 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=REL-L, soglia 1 | #6829 `REL-L <- (ID<=1, LANES<=0.9, LENGTH<=30, LOCATION<=2) [RHS<=1]` | #7016 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7125 `REL-L <- (LENGTH<=20, LOCATION<=0, RIVER<=1, TYPE<=5) [RHS<=1]` | #6831, #6902, #6943 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #7131 `REL-L <- (LENGTH<=10, LOCATION<=9, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #6840, #6848, #7117 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 1 | #6930 `REL-L <- (LENGTH<=0, RIVER<=9, TYPE<=4) [RHS<=1]` | #6841, #6859, #6880, #7028 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #6842 `REL-L <- (CLEAR-G<=9, ERECTED<=0, LANES<=0.9, TYPE<=4) [RHS<=1]` | #7047, #7091 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6870 `REL-L <- (CLEAR-G<=9, ERECTED<=5, LANES<=0.9, LOCATION<=1) [RHS<=1]` | #6843, #6846, #6911, #6933, #6953, #6972, #7002, #7069, #7086, #7104 | condizione ridondante × 10 |
| RHS=REL-L, soglia 1 | #6844 `REL-L <- (ERECTED<=4, ID<=1, LOCATION<=4, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #6917, #6951, #6952, #6997, #7065, #7103 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6845 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=6, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #6919, #6971, #6973, #7006, #7037, #7102 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6980 `REL-L <- (LENGTH<=10, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=1]` | #6855, #7118 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6968 `REL-L <- (ERECTED<=3, LANES<=0.9, LOCATION<=1) [RHS<=1]` | #6869, #6910, #6950, #7017, #7053, #7054, #7056, #7070, #7088, #7089, #7116 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6982 `REL-L <- (LANES<=0.9, LENGTH<=10, RIVER<=9, TYPE<=5) [RHS<=1]` | #6872, #6873, #6900, #6901, #7137, #7138 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #7030 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=1]` | #6875, #6876, #7031, #7107, #7108 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6935 `REL-L <- (ID<=1, LENGTH<=10, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #7092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6961 `REL-L <- (ID<=1, LANES<=0.9, LOCATION<=1, TYPE<=4) [RHS<=1]` | #7128 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #7019 `REL-L <- (LENGTH<=0, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=1]` | #6963, #7060 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #6989 `REL-L <- (ID<=1, LENGTH<=90, PURPOSE<=6, T-OR-D<=9, TYPE<=4) [RHS<=1]` | #6990 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7151 `REL-L <- (LENGTH<=90, LOCATION<=0, TYPE<=4) [RHS<=0]` | #7141, #7142, #7148, #7152, #7153, #7199, #7200, #7210, #7211, #7233, #7234, #7235, #7297, #7305, #7325, #7337, #7338, #7450, #7451, #7467, #7559, #7611, #7635, #7678 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #7214 `REL-L <- (ERECTED<=9, LENGTH<=30, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7143, #7144, #7146, #7160, #7161, #7164, #7177, #7193, #7203, #7204, #7205, #7212, #7216, #7217, #7228, #7230, #7231, #7232, #7240, #7246, #7247, #7248, #7250, #7251, #7253, #7254, #7255, #7256, #7266, #7268, #7318, #7344, #7345, #7367, #7370, #7387, #7390, #7435, #7438, #7456, #7482, #7485, #7488, #7494, #7511, #7512, #7513, #7514, #7515, #7516, #7562, #7563, #7578, #7580, #7581, #7583, #7584, #7647, #7648, #7649, #7670 | condizione ridondante × 44; a parità di distanza, si tiene la prima nell'ordine del file × 17 |
| RHS=REL-L, soglia 0 | #7155 `REL-L <- (ERECTED<=7, ID<=1, LANES<=0.9, LOCATION<=2, MATERIAL<=2, T-OR-D<=9) [RHS<=0]` | #7159, #7189, #7207, #7208, #7348, #7349, #7396, #7428, #7429, #7470, #7522, #7523, #7612, #7631 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #7190 `REL-L <- (ERECTED<=3, ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=4) [RHS<=0]` | #7158, #7188, #7194, #7457, #7458, #7471, #7541, #7657, #7664 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7163 `REL-L <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #7500, #7633 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7186 `REL-L <- (LENGTH<=10, RIVER<=9, SPAN<=3, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #7270, #7317, #7517 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7483 `REL-L <- (ID<=1, LENGTH<=40, LOCATION<=4, TYPE<=5) [RHS<=0]` | #7187, #7201, #7224, #7229, #7261, #7263, #7306, #7307, #7376, #7420, #7421, #7436, #7614, #7615, #7637 | condizione ridondante × 15 |
| RHS=REL-L, soglia 0 | #7566 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=10, LOCATION<=9, TYPE<=5) [RHS<=0]` | #7213, #7288, #7311, #7669 | condizione ridondante × 4 |
| RHS=REL-L, soglia 0 | #7271 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=10, RIVER<=9, TYPE<=5) [RHS<=0]` | #7226, #7227, #7312, #7313, #7314, #7372, #7567, #7569, #7573, #7608 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 0 | #7330 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7244, #7245, #7331, #7335, #7422, #7558, #7622 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7262 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=10, LOCATION<=9, TYPE<=5) [RHS<=0]` | #7316 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7296 `REL-L <- (LANES<=0.9, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #7652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7356 `REL-L <- (ERECTED<=7, LENGTH<=10, LOCATION<=2) [RHS<=0]` | #7308, #7327, #7341, #7487, #7518 | condizione ridondante × 5 |
| RHS=REL-L, soglia 0 | #7328 `REL-L <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=70, LOCATION<=1) [RHS<=0]` | #7484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7354 `REL-L <- (ERECTED<=9, LENGTH<=0, LOCATION<=2) [RHS<=0]` | #7342, #7355, #7519, #7521, #7663 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7361 `REL-L <- (ID<=1, LENGTH<=90, LOCATION<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #7363, #7379, #7381, #7524, #7545, #7546 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #7594 `REL-L <- (ERECTED<=0, ID<=1, MATERIAL<=4, SPAN<=9, TYPE<=4) [RHS<=0]` | #7371, #7595 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7676 `REL-L <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, TYPE<=5) [RHS<=0]` | #7446, #7539, #7540, #7568, #7572, #7574, #7575, #7576, #7590, #7607, #7609, #7610, #7677 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7666 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7544, #7667 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #7683 `TYPE <- (T-OR-D<=9) [RHS<=8]` | #7686, #7699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #7694 `TYPE <- (CLEAR-G<=9, ID<=1, LOCATION<=2) [RHS<=8]` | #7691 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7752 `TYPE <- (ERECTED<=7, ID<=1, LENGTH<=90, MATERIAL<=2) [RHS<=7]` | #7700, #7730, #7731, #7748, #7765, #7849, #7855, #7885, #7903 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7707 `TYPE <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #7701, #7725, #7738, #7742, #7755, #7758, #7780, #7781, #7788, #7819, #7858, #7884 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #7747 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=7]` | #7703, #7799, #7822 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #7704 `TYPE <- (ID<=1, LENGTH<=90, LOCATION<=9, REL-L<=0) [RHS<=7]` | #7708, #7733, #7801, #7846, #7904 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 7 | #7705 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #7774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7778 `TYPE <- (LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=9) [RHS<=7]` | #7706, #7830, #7836, #7866, #7870 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=TYPE, soglia 7 | #7709 `TYPE <- (ERECTED<=0, LANES<=0.9, LOCATION<=9) [RHS<=7]` | #7760, #7864 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7720 `TYPE <- (ERECTED<=6, LENGTH<=80, RIVER<=9) [RHS<=7]` | #7714, #7719, #7792, #7835, #7848, #7851, #7852, #7886 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #7715 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=0) [RHS<=7]` | #7729, #7745, #7761, #7816 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7716 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=2) [RHS<=7]` | #7767 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7723 `TYPE <- (CLEAR-G<=9, LENGTH<=30, LOCATION<=9, SPAN<=5) [RHS<=7]` | #7794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7726 `TYPE <- (LENGTH<=90, LOCATION<=1, REL-L<=0) [RHS<=7]` | #7741, #7813 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7727 `TYPE <- (LENGTH<=0, LOCATION<=1, REL-L<=9) [RHS<=7]` | #7805, #7823, #7832, #7850 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #7728 `TYPE <- (LANES<=0.9, LENGTH<=30, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #7825, #7890 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7735 `TYPE <- (ERECTED<=6, ID<=1, LOCATION<=1, PURPOSE<=6) [RHS<=7]` | #7782 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7810 `TYPE <- (LENGTH<=90, LOCATION<=9, PURPOSE<=6, REL-L<=0) [RHS<=7]` | #7736, #7763, #7768, #7820, #7826, #7828, #7829, #7868, #7869, #7882 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=TYPE, soglia 7 | #7737 `TYPE <- (ERECTED<=0, ID<=1, PURPOSE<=6) [RHS<=7]` | #7844 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7743 `TYPE <- (ERECTED<=6, ID<=1, LENGTH<=90, REL-L<=9) [RHS<=7]` | #7764 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7746 `TYPE <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #7796, #7815, #7900 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #7769 `TYPE <- (ERECTED<=7, LOCATION<=1, REL-L<=0, SPAN<=5) [RHS<=7]` | #7749, #7771 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7750 `TYPE <- (CLEAR-G<=9, LENGTH<=40, REL-L<=0, RIVER<=9) [RHS<=7]` | #7754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7751 `TYPE <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, RIVER<=1) [RHS<=7]` | #7756, #7766, #7791, #7798 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #7757 `TYPE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #7840 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7817 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=4, PURPOSE<=6) [RHS<=7]` | #7759, #7800, #7899 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #7888 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, LOCATION<=9) [RHS<=7]` | #7762 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7772 `TYPE <- (LOCATION<=0, REL-L<=0, SPAN<=5, T-OR-D<=9) [RHS<=7]` | #7879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7845 `TYPE <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=7]` | #7773, #7812 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7775 `TYPE <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, RIVER<=9) [RHS<=7]` | #7861 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7776 `TYPE <- (LENGTH<=90, MATERIAL<=2, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #7777, #7786, #7862, #7863 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #7853 `TYPE <- (ERECTED<=7, LENGTH<=30, REL-L<=0) [RHS<=7]` | #7787, #7789, #7893 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #7897 `TYPE <- (ERECTED<=9, LENGTH<=80, LOCATION<=7) [RHS<=7]` | #7793 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7883 `TYPE <- (ERECTED<=6, LANES<=0.9, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #7804 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7806 `TYPE <- (CLEAR-G<=9, LENGTH<=90, PURPOSE<=6, RIVER<=9, SPAN<=5) [RHS<=7]` | #7898 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7808 `TYPE <- (LENGTH<=0, MATERIAL<=2, RIVER<=9) [RHS<=7]` | #7839, #7908 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7824 `TYPE <- (LENGTH<=90, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=7]` | #7809, #7873 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7818 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=8, PURPOSE<=6) [RHS<=7]` | #7896 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7827 `TYPE <- (LANES<=0.9, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #7843, #7867, #7905 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #7831 `TYPE <- (LENGTH<=90, PURPOSE<=6, REL-L<=0, RIVER<=9, SPAN<=5) [RHS<=7]` | #7834, #7859, #7860 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #7833 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=7]` | #7856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7837 `TYPE <- (ID<=1, LENGTH<=90, MATERIAL<=4, RIVER<=9) [RHS<=7]` | #7847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7857 `TYPE <- (ID<=1, LENGTH<=20, MATERIAL<=2) [RHS<=7]` | #7841, #7889 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #8089 `TYPE <- (ERECTED<=6, ID<=1, LENGTH<=60, REL-L<=1) [RHS<=6]` | #7909, #8200 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #8007 `TYPE <- (ID<=1, LENGTH<=0, MATERIAL<=2) [RHS<=6]` | #7910, #7914, #7918, #7935, #7937, #7938, #7939, #7940, #7996, #8002, #8009, #8047, #8099, #8104, #8108, #8119, #8155, #8161, #8166, #8171, #8186, #8190, #8212, #8215, #8218 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7931 `TYPE <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=6]` | #7911, #7916, #8037, #8062, #8070, #8073, #8105, #8174, #8202 | condizione ridondante × 4; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8216 `TYPE <- (LENGTH<=0, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #7912, #7968, #7984, #8040, #8049, #8080, #8118, #8146, #8170, #8196, #8208 | condizione ridondante × 11 |
| RHS=TYPE, soglia 6 | #8153 `TYPE <- (CLEAR-G<=9, ERECTED<=6, LOCATION<=0) [RHS<=6]` | #7913 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #7924 `TYPE <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #7915, #7964, #7976, #7989, #7999, #8134, #8163, #8168, #8195 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #7982 `TYPE <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=2, PURPOSE<=6) [RHS<=6]` | #7917, #8140, #8206 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7919 `TYPE <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=2) [RHS<=6]` | #7927, #8152 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #7920 `TYPE <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=3) [RHS<=6]` | #7947, #8138, #8150, #8151 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #7921 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=1) [RHS<=6]` | #7965 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #7923 `TYPE <- (ERECTED<=9, LENGTH<=20, RIVER<=9) [RHS<=6]` | #7958, #7959, #7960, #7961, #8005, #8016, #8017, #8031, #8034, #8036, #8056, #8058, #8156, #8179 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #7928 `TYPE <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=6]` | #7930, #7949, #7963, #8013, #8199 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #7988 `TYPE <- (LANES<=0.9, LENGTH<=70, LOCATION<=2, MATERIAL<=4) [RHS<=6]` | #7932, #7970, #8124, #8192, #8194 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8172 `TYPE <- (ERECTED<=1, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #7933, #7981, #7986, #8045, #8097, #8162 | condizione ridondante × 6 |
| RHS=TYPE, soglia 6 | #7934 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #7979 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #7975 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #7936, #7941, #7943, #7985, #7987, #8019, #8024, #8039, #8122, #8128, #8144, #8159, #8160, #8165, #8167, #8203, #8205 | condizione ridondante × 17 |
| RHS=TYPE, soglia 6 | #7942 `TYPE <- (ERECTED<=0, ID<=1, PURPOSE<=6, RIVER<=9) [RHS<=6]` | #7991, #8112 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #7945 `TYPE <- (ID<=1, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #8008, #8042, #8071, #8078, #8096, #8145, #8175 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7978 `TYPE <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=9, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #7946, #7992 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #7948 `TYPE <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=3, REL-L<=0) [RHS<=6]` | #8033, #8053, #8083, #8137, #8148, #8164 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #7953 `TYPE <- (ERECTED<=0, ID<=2, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #8076, #8081, #8110 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7969 `TYPE <- (CLEAR-G<=9, ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=6]` | #7971, #8004, #8023, #8219 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 6 | #7980 `TYPE <- (LENGTH<=0, LOCATION<=0) [RHS<=6]` | #7990, #8072, #8085, #8131, #8135, #8136, #8214 | condizione ridondante × 7 |
| RHS=TYPE, soglia 6 | #8098 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, RIVER<=9) [RHS<=6]` | #7983, #8141, #8207 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8000 `TYPE <- (ID<=1, LENGTH<=70, LOCATION<=4, MATERIAL<=4) [RHS<=6]` | #7997, #8001, #8028, #8046, #8048, #8077, #8079, #8142, #8193, #8217 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #8092 `TYPE <- (LENGTH<=70, LOCATION<=1, MATERIAL<=4) [RHS<=6]` | #8018 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8027 `TYPE <- (ID<=1, LOCATION<=1, REL-L<=0, SPAN<=5) [RHS<=6]` | #8116 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8035 `TYPE <- (ERECTED<=9, LENGTH<=10, LOCATION<=9) [RHS<=6]` | #8029, #8055, #8057, #8120, #8157 | condizione ridondante × 5 |
| RHS=TYPE, soglia 6 | #8069 `TYPE <- (LENGTH<=70, LOCATION<=1, REL-L<=0) [RHS<=6]` | #8041, #8061, #8065, #8086, #8210 | condizione ridondante × 5 |
| RHS=TYPE, soglia 6 | #8066 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=2, SPAN<=5) [RHS<=6]` | #8100 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8091 `TYPE <- (LENGTH<=20, LOCATION<=3, MATERIAL<=4) [RHS<=6]` | #8068, #8090 | sbilanciata × 2 |
| RHS=TYPE, soglia 6 | #8117 `TYPE <- (LANES<=0.9, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #8149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8121 `TYPE <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=60, LOCATION<=9, T-OR-D<=9) [RHS<=6]` | #8132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8258 `TYPE <- (LANES<=0.9, LENGTH<=70, LOCATION<=1, MATERIAL<=2) [RHS<=5]` | #8220, #8231, #8248, #8279, #8287, #8302 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8221 `TYPE <- (ERECTED<=6, ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #8222, #8320 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 5 | #8230 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1) [RHS<=5]` | #8223, #8229, #8233, #8234, #8247, #8249, #8252, #8253, #8254, #8255, #8256, #8262, #8263, #8290, #8303, #8304, #8305, #8306, #8324 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=TYPE, soglia 5 | #8289 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, LOCATION<=4, REL-L<=1) [RHS<=5]` | #8224, #8246, #8275, #8281, #8311 | condizione ridondante × 5 |
| RHS=TYPE, soglia 5 | #8265 `TYPE <- (LANES<=0.9, LENGTH<=90, LOCATION<=4, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #8225, #8232, #8238, #8241, #8242, #8243, #8259, #8270, #8293, #8307 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8235 `TYPE <- (ID<=1, LENGTH<=90, LOCATION<=2, MATERIAL<=2, PURPOSE<=7) [RHS<=5]` | #8236, #8237, #8244, #8261, #8278, #8288, #8308, #8309, #8313, #8319, #8325 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #8250 `TYPE <- (LENGTH<=70, LOCATION<=4, PURPOSE<=6, REL-L<=0, RIVER<=9, SPAN<=5) [RHS<=5]` | #8272, #8273, #8283 | condizione ridondante × 3 |
| RHS=TYPE, soglia 5 | #8284 `TYPE <- (CLEAR-G<=9, ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=9) [RHS<=5]` | #8251, #8295, #8316, #8317 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8266 `TYPE <- (LANES<=0.9, LENGTH<=80, LOCATION<=4, MATERIAL<=4, REL-L<=1) [RHS<=5]` | #8264, #8267, #8271, #8282, #8294, #8315, #8327, #8328 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 5 | #8291 `TYPE <- (ERECTED<=0, LOCATION<=9, PURPOSE<=6, REL-L<=0, T-OR-D<=9) [RHS<=5]` | #8332 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8297 `TYPE <- (CLEAR-G<=9, LENGTH<=40, LOCATION<=9, PURPOSE<=6, REL-L<=1, RIVER<=9, SPAN<=5) [RHS<=5]` | #8298 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8331 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=80, LOCATION<=1, REL-L<=9) [RHS<=5]` | #8301, #8314 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #8312 `TYPE <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=2, T-OR-D<=9) [RHS<=5]` | #8318, #8321, #8333 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 4 | #8340 `TYPE <- (ID<=1, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #8334, #8335, #8336, #8338, #8339, #8343 | condizione ridondante × 6 |
| RHS=TYPE, soglia 4 | #8341 `TYPE <- (LANES<=0.9, LENGTH<=0, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #8342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8412 `TYPE <- (ID<=2, LANES<=0.9, LENGTH<=80, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=0]` | #8344, #8357, #8435, #8436, #8492, #8493, #8543, #8546, #8576, #8624, #8636, #8740, #8792, #8895 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 0 | #8871 `TYPE <- (ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #8347, #8363, #8369, #8370, #8371, #8372, #8373, #8442, #8487, #8503, #8533, #8534, #8583, #8628, #8634, #8643, #8707, #8708, #8746, #8788, #8789, #8821, #8822, #8839, #8916 | condizione ridondante × 25 |
| RHS=TYPE, soglia 0 | #8947 `TYPE <- (ID<=1, LENGTH<=90, LOCATION<=0) [RHS<=0]` | #8348, #8351, #8354, #8367, #8377, #8378, #8390, #8391, #8392, #8409, #8411, #8451, #8478, #8479, #8485, #8495, #8497, #8504, #8506, #8523, #8525, #8532, #8536, #8541, #8542, #8544, #8545, #8547, #8550, #8571, #8578, #8585, #8589, #8590, #8678, #8679, #8680, #8692, #8696, #8723, #8731, #8732, #8733, #8739, #8786, #8787, #8793, #8801, #8811, #8828, #8829, #8831, #8835, #8838, #8856, #8864, #8865, #8866, #8867, #8868, #8869, #8873, #8888, #8898, #8907, #8915, #8929, #8932, #8944 | condizione ridondante × 69 |
| RHS=TYPE, soglia 0 | #8592 `TYPE <- (LANES<=0.9, LENGTH<=70, LOCATION<=3, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #8350, #8402, #8405, #8446, #8482, #8596, #8633, #8657, #8675, #8695, #8767, #8797, #8799, #8833, #8844, #8845, #8847, #8857, #8860, #8863, #8933, #8934 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=TYPE, soglia 0 | #8353 `TYPE <- (ERECTED<=9, ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #8356, #8410, #8419, #8447, #8877 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #8496 `TYPE <- (LENGTH<=20, LOCATION<=6, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #8361, #8404, #8417, #8481, #8484, #8593, #8597, #8629, #8630, #8632, #8671, #8748, #8764, #8765, #8766, #8796, #8802, #8830 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8368 `TYPE <- (LANES<=0.9, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #8362, #8422, #8494, #8499, #8537, #8562, #8595, #8800, #8826, #8886 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #8376 `TYPE <- (CLEAR-G<=9, LENGTH<=0, LOCATION<=8, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8374, #8375, #8408, #8472, #8520, #8625, #8683, #8690, #8691, #8736, #8776, #8778, #8814, #8823, #8901 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #8397 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=2, REL-L<=1, RIVER<=9, T-OR-D<=9) [RHS<=0]` | #8685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8681 `TYPE <- (LENGTH<=70, LOCATION<=0, REL-L<=0) [RHS<=0]` | #8400, #8413, #8427, #8483, #8508, #8513, #8514, #8521, #8575, #8579, #8615, #8635, #8656, #8693, #8697, #8711, #8747, #8798, #8804, #8832, #8859, #8902 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8515 `TYPE <- (LANES<=0.9, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #8401, #8421, #8458, #8501, #8505, #8722, #8836, #8849, #8887 | condizione ridondante × 9 |
| RHS=TYPE, soglia 0 | #8538 `TYPE <- (ID<=1, LENGTH<=60, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #8443, #8548, #8549, #8551, #8737, #8761, #8812, #8813, #8908 | condizione ridondante × 9 |
| RHS=TYPE, soglia 0 | #8935 `TYPE <- (CLEAR-G<=9, ID<=2, LANES<=0.9, LENGTH<=70, LOCATION<=4, REL-L<=1) [RHS<=0]` | #8480, #8560, #8837 | condizione ridondante × 3 |
| RHS=TYPE, soglia 0 | #8498 `TYPE <- (CLEAR-G<=9, LENGTH<=0, LOCATION<=2, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #8795, #8875 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8734 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, LOCATION<=3, REL-L<=1) [RHS<=0]` | #8522, #8646, #8684, #8730, #8735, #8777, #8815, #8824 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8524 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #8563 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8623 `TYPE <- (LENGTH<=0, LOCATION<=0, SPAN<=5) [RHS<=0]` | #8526, #8561, #8577, #8594, #8650, #8676, #8682, #8694, #8699, #8726, #8727, #8794, #8803, #8820, #8843, #8846, #8861, #8874, #8896, #8906, #8936, #8945, #8950, #8956, #8957 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8914 `TYPE <- (LENGTH<=0, LOCATION<=2, MATERIAL<=2, PURPOSE<=6) [RHS<=0]` | #8872, #8905, #8928, #8930, #8943, #8946 | condizione ridondante × 6 |
| RHS=TYPE, soglia 0 | #8876 `TYPE <- (CLEAR-G<=9, ERECTED<=6, LOCATION<=0, T-OR-D<=9) [RHS<=0]` | #8948 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=TYPE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 7680 | `TYPE <- (LANES<=0.9) [RHS<=8]` | 188 |
| 7686 | `TYPE <- (SPAN<=9) [RHS<=8]` | 486 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 28.57%; il minimo è 28.57%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 8961 a 6622 regole riduce il termine quadratico di circa **1.8 volte** ((8961/6622)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 6032 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_56_3/soglia_9/rfd_potate_bridges_56_3_soglia_9.csv`
