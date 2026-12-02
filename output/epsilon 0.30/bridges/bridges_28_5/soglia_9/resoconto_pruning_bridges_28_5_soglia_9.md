# Potatura semantica delle RFD — bridges_28_5, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_bridges.csv`
- Dataset: `bridges_28_5.csv`
- Tolleranza sulle coperture: epsilon = 0.3
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 8961 |
| RFD dopo il pruning | 7778 |
| RFD rimosse | 1183 |
| Riduzione | 13.2% |
| Gruppi (RHS, soglia RHS) | 47 |
| Cluster totali | 7778 |
| Cluster con più di una RFD | 180 |
| Cluster da una sola RFD | 7598 |
| RFD con donor set vuoto (non fuse) | 7502 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.33x |

## Lettura del risultato

La riduzione è 13.2% (1183 regole su 8961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 180 cluster fusi la copertura reciproca minima è 0.7143, sopra la soglia 0.70.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 3 regole; rappresentante scelta: #2525 `PURPOSE <- (ERECTED<=4, MATERIAL<=2, RIVER<=9, T-OR-D<=9) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 2455 | `PURPOSE <- (ERECTED<=9, MATERIAL<=2, RIVER<=9, SPAN<=9) [RHS<=7]` | 4 | 26 | 0.5009 | 0.2400 | sbilanciata (somma distanze 0.5009 contro 0.2400) |
| 2497 | `PURPOSE <- (CLEAR-G<=9, ERECTED<=4, MATERIAL<=2, RIVER<=9, T-OR-D<=9) [RHS<=7]` | 5 | 20 | 0.2609 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 2525 | `PURPOSE <- (ERECTED<=4, MATERIAL<=2, RIVER<=9, T-OR-D<=9) [RHS<=7]` | 4 | 22 | 0.2400 | 0.0000 | **rappresentante** |

La regola #2497 ha 5 attributi LHS contro 4 di #2525, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 4 regole; rappresentante scelta: #2435 `PURPOSE <- (ERECTED<=9, LENGTH<=90, TYPE<=3) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 2435 | `PURPOSE <- (ERECTED<=9, LENGTH<=90, TYPE<=3) [RHS<=7]` | 3 | 3 | 0.2500 | 0.0000 | **rappresentante** |
| 2530 | `PURPOSE <- (ERECTED<=9, LENGTH<=90, MATERIAL<=2) [RHS<=7]` | 3 | 4 | 0.7500 | 0.2500 | sbilanciata (somma distanze 0.7500 contro 0.2500) |

Tra le regole rimaste a parità di dimensionalità (3 attributi), #2435 ha la somma di distanze minima (0.2500). Le regole con lo stesso insieme LHS del rappresentante possono avere lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi con punteggio più alto sono: nessuno; il più sbilanciato è #2530 (0.7500). L'insieme esatto degli attributi degli estremi può essere diverso: il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 9 | #1184 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=1) [RHS<=9]` | #1185, #1187, #1190 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #1201 `LOCATION <- (ID<=1, LENGTH<=10, RIVER<=9) [RHS<=8]` | #1203, #1232, #1237 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 8 | #1216 `LOCATION <- (LENGTH<=50, PURPOSE<=6, REL-L<=9, SPAN<=5, T-OR-D<=9, TYPE<=3) [RHS<=8]` | #1205, #1231, #1248 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #1262 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=8]` | #1212, #1249 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 8 | #1239 `LOCATION <- (CLEAR-G<=9, ERECTED<=3, ID<=1, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #1229, #1240 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1271 `LOCATION <- (LANES<=0.9, LENGTH<=40, RIVER<=1, T-OR-D<=9) [RHS<=7]` | #1272, #1288, #1330, #1331, #1344, #1380, #1390, #1397, #1429, #1430, #1471 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=LOCATION, soglia 7 | #1342 `LOCATION <- (CLEAR-G<=9, LENGTH<=10, REL-L<=0, TYPE<=6) [RHS<=7]` | #1281, #1416 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #1417 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, REL-L<=0, TYPE<=5) [RHS<=7]` | #1282, #1283, #1296, #1450, #1453, #1455, #1459 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 7 | #1478 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=40, PURPOSE<=6, TYPE<=4) [RHS<=7]` | #1297, #1421 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #1329 `LOCATION <- (LENGTH<=50, PURPOSE<=6, REL-L<=1, SPAN<=5, T-OR-D<=9, TYPE<=3) [RHS<=7]` | #1370 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1479 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=10, PURPOSE<=6, TYPE<=7) [RHS<=7]` | #1366, #1422 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #1381 `LOCATION <- (ID<=1, LENGTH<=70, PURPOSE<=6, T-OR-D<=9, TYPE<=3) [RHS<=7]` | #1434 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1449 `LOCATION <- (CLEAR-G<=9, ID<=2, LENGTH<=40, PURPOSE<=6, REL-L<=0, T-OR-D<=9, TYPE<=6) [RHS<=7]` | #1454 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1641 `LOCATION <- (CLEAR-G<=9, ERECTED<=2, ID<=1, MATERIAL<=4, RIVER<=9, SPAN<=5, T-OR-D<=9, TYPE<=4) [RHS<=6]` | #1636, #1642 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1783 `LOCATION <- (LANES<=0.9, LENGTH<=10, RIVER<=9) [RHS<=5]` | #1815, #1830, #1853, #1864, #1908 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 5 | #1894 `LOCATION <- (CLEAR-G<=9, ERECTED<=2, ID<=1, MATERIAL<=4, PURPOSE<=6, RIVER<=9, SPAN<=5, T-OR-D<=9, TYPE<=4) [RHS<=5]` | #1848, #1895 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1928 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=10, PURPOSE<=6, TYPE<=5) [RHS<=5]` | #1882, #1929 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #1937 `LOCATION <- (ERECTED<=6, ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=5) [RHS<=4]` | #1938, #1943, #1945, #1953, #1954, #1966, #2030 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 3 | #2082 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=0, RIVER<=9) [RHS<=3]` | #2142, #2161 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 2 | #2214 `LOCATION <- (CLEAR-G<=9, ID<=1, LENGTH<=0, RIVER<=9, TYPE<=5) [RHS<=2]` | #2243, #2250, #2268 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 8 | #2393 `PURPOSE <- (T-OR-D<=9) [RHS<=8]` | #2394, #2397, #2398, #2399, #2401, #2402 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 7 | #2404 `PURPOSE <- (ERECTED<=3, REL-L<=0, RIVER<=9, SPAN<=9) [RHS<=7]` | #2517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2405 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #2406, #2436, #2443, #2466 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2435 `PURPOSE <- (ERECTED<=9, LENGTH<=90, TYPE<=3) [RHS<=7]` | #2408, #2457, #2530 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #2409 `PURPOSE <- (ERECTED<=0, ID<=1) [RHS<=7]` | #2480, #2502, #2522 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #2410 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #2442, #2456, #2465, #2496, #2526 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2553 `PURPOSE <- (ERECTED<=6, LENGTH<=0) [RHS<=7]` | #2413, #2414, #2439, #2515 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #2421 `PURPOSE <- (LENGTH<=90, LOCATION<=0, REL-L<=0) [RHS<=7]` | #2431, #2444, #2445, #2542 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2422 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #2427 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2493 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, LOCATION<=9) [RHS<=7]` | #2423, #2505 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #2424 `PURPOSE <- (ERECTED<=4, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #2428 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2426 `PURPOSE <- (ERECTED<=3, ID<=1, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #2476 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2429 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #2462 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2433 `PURPOSE <- (ERECTED<=3, LENGTH<=90, TYPE<=7) [RHS<=7]` | #2437, #2511, #2518, #2544 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2434 `PURPOSE <- (ERECTED<=9, LENGTH<=40, TYPE<=5) [RHS<=7]` | #2527 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2531 `PURPOSE <- (LENGTH<=40, REL-L<=0, TYPE<=5) [RHS<=7]` | #2438 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2546 `PURPOSE <- (ERECTED<=6, RIVER<=9, SPAN<=3) [RHS<=7]` | #2440, #2454, #2495, #2534, #2545 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #2464 `PURPOSE <- (ERECTED<=4, RIVER<=9, T-OR-D<=9, TYPE<=5) [RHS<=7]` | #2441, #2528 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2525 `PURPOSE <- (ERECTED<=4, MATERIAL<=2, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #2455, #2497 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2459 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, LOCATION<=9, RIVER<=9) [RHS<=7]` | #2487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2460 `PURPOSE <- (ERECTED<=2, RIVER<=9, TYPE<=7) [RHS<=7]` | #2467, #2492 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #2463 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #2481, #2539 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #2468 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, ID<=1, LOCATION<=9) [RHS<=7]` | #2500 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2478 `PURPOSE <- (ERECTED<=9, ID<=1, LENGTH<=90, TYPE<=3) [RHS<=7]` | #2471, #2543 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2472 `PURPOSE <- (ERECTED<=9, LOCATION<=9, MATERIAL<=2, SPAN<=9) [RHS<=7]` | #2498 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2475 `PURPOSE <- (ERECTED<=4, ID<=1, RIVER<=9, SPAN<=5) [RHS<=7]` | #2477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2479 `PURPOSE <- (ERECTED<=4, ID<=1, LOCATION<=9, TYPE<=5) [RHS<=7]` | #2501 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2506 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #2486 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2532 `PURPOSE <- (LENGTH<=40, REL-L<=1, TYPE<=4) [RHS<=7]` | #2503 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2509 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #2504 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #2570 `PURPOSE <- (ERECTED<=2, LOCATION<=2, REL-L<=0, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #2555, #2557, #2558, #2563, #2569, #2585, #2586, #2590, #2591 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 6 | #2571 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, T-OR-D<=9, TYPE<=6) [RHS<=6]` | #2559, #2564, #2565, #2566, #2582 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #2592 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #2594, #2596, #2598, #2600, #2601, #2604, #2605, #2607, #2608, #2613, #2621 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 4 | #2593 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #2611 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 4 | #2618 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, RIVER<=9, TYPE<=5) [RHS<=4]` | #2609 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2634 `PURPOSE <- (ERECTED<=2, LANES<=0.9, LOCATION<=2, REL-L<=0, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #2622, #2623, #2624, #2625, #2682, #2695, #2701, #2756, #2786, #2812, #2835, #2865, #2877, #2878, #2907, #2908, #2909, #2938, #2952, #2969, #2970, #2983, #2985, #2987, #2989, #2990, #3060 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=PURPOSE, soglia 0 | #2663 `PURPOSE <- (ERECTED<=0, MATERIAL<=4, RIVER<=9, TYPE<=4) [RHS<=0]` | #2627, #2673 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #2658 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2628, #2661, #2681, #2684, #2691, #2703, #2704, #2745, #2753, #2841, #2844, #2845, #2868, #2880, #2881, #2897, #2911, #2925, #2931, #2932, #2936, #2992, #3008, #3047, #3117, #3128, #3137, #3138 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #2744 `PURPOSE <- (ERECTED<=5, LOCATION<=5, MATERIAL<=4, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #2629, #2815, #2836, #2838, #2842, #2843, #2864, #2867 | condizione ridondante × 8 |
| RHS=PURPOSE, soglia 0 | #2792 `PURPOSE <- (ERECTED<=2, LOCATION<=5, REL-L<=0, SPAN<=3, T-OR-D<=9) [RHS<=0]` | #2633, #2755, #2976, #3065 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #2793 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #2635, #2672, #2686, #2690, #2696, #2702, #2708, #2736, #2916, #2953, #2968, #2977, #2980, #3066 | condizione ridondante × 14 |
| RHS=PURPOSE, soglia 0 | #2794 `PURPOSE <- (ERECTED<=1, LOCATION<=5, REL-L<=0, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #2636, #3067, #3115 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2644 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=9, TYPE<=5) [RHS<=0]` | #2823 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2645 `PURPOSE <- (ERECTED<=0, LANES<=0.9, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #2650, #2651, #2652, #2664, #2669, #2671, #2675, #2694, #2706, #2712, #2724, #2726, #2727, #2729, #2730, #2747, #2757, #2760, #2762, #2765, #2766, #2790, #2816, #2822, #2833, #2839, #2871, #2872, #2879, #2887, #2899, #2900, #2902, #2920, #2930, #2940, #2967, #2982, #3023, #3036, #3074, #3093, #3097, #3106, #3109, #3131, #3134, #3139 | condizione ridondante × 41; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=PURPOSE, soglia 0 | #2946 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=0, RIVER<=9) [RHS<=0]` | #2654, #2693, #2758, #2769, #3037, #3064, #3107, #3119 | condizione ridondante × 8 |
| RHS=PURPOSE, soglia 0 | #2655 `PURPOSE <- (ERECTED<=0, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #2662, #2775, #2889, #3020, #3039, #3041, #3044, #3086, #3087, #3122 | condizione ridondante × 10 |
| RHS=PURPOSE, soglia 0 | #2656 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2659, #2679, #2994, #3011, #3048, #3127 | condizione ridondante × 6 |
| RHS=PURPOSE, soglia 0 | #2657 `PURPOSE <- (ERECTED<=0, LOCATION<=9, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2670, #2705, #2759, #2883, #2910, #2924, #2941, #2981, #3007, #3024, #3049, #3114, #3129, #3130 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2986 `PURPOSE <- (ERECTED<=2, LOCATION<=5, MATERIAL<=2, REL-L<=0, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #2674, #2697, #2698, #2813, #2834, #2863, #2866, #2988 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2728 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, REL-L<=9) [RHS<=0]` | #2951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #3116 `PURPOSE <- (ERECTED<=2, LOCATION<=5, REL-L<=0, SPAN<=3, TYPE<=5) [RHS<=0]` | #2811 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2995 `PURPOSE <- (ERECTED<=1, LOCATION<=5, MATERIAL<=4, SPAN<=9, TYPE<=4) [RHS<=0]` | #2840, #2905, #3012 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #2942 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #2884, #2913, #2914, #3052, #3089, #3132 | condizione ridondante × 6 |
| RHS=PURPOSE, soglia 0 | #2943 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #2915 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 50 | #3198 `LENGTH <- (ID<=1, LOCATION<=0, PURPOSE<=7, REL-L<=0, TYPE<=5) [RHS<=50]` | #3192, #3194, #3195, #3196, #3197, #3199, #3200, #3201, #3202, #3203, #3204, #3205, #3206, #3207, #3208 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 0 | #3415 `LENGTH <- (ID<=1, LOCATION<=0, PURPOSE<=7, REL-L<=0, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #3308, #3351, #3362, #3367 | condizione ridondante × 4 |
| RHS=LENGTH, soglia 0 | #3399 `LENGTH <- (ID<=1, LOCATION<=0, REL-L<=0, SPAN<=5, T-OR-D<=9, TYPE<=4) [RHS<=0]` | #3353, #3366, #3429 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #3442 `LANES <- (CLEAR-G<=9, ERECTED<=1, REL-L<=1, RIVER<=1, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #3443, #3554, #3642 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3647 `LANES <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #3444, #3523, #3524, #3537, #3546, #3576, #3754, #3788, #3810, #3829, #3928, #4084 | condizione ridondante × 12 |
| RHS=LANES, soglia 0 | #3504 `LANES <- (CLEAR-G<=9, ERECTED<=7, LENGTH<=70, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=0]` | #3505, #3633, #3645 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3542 `LANES <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=90, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #3658, #3912, #3975 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #3656 `LANES <- (CLEAR-G<=9, ID<=1, LOCATION<=0, PURPOSE<=7, REL-L<=9, T-OR-D<=9) [RHS<=0]` | #3544, #3545 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #3701 `LANES <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=70, LOCATION<=9) [RHS<=0]` | #3927, #4091 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4450 `CLEAR-G <- (LENGTH<=10, LOCATION<=7, MATERIAL<=2) [RHS<=0]` | #4121, #4127, #4162, #4209, #4226, #4259, #4273, #4299, #4326, #4328, #4351, #4362, #4417, #4480, #4491, #4511, #4531, #4532, #4535, #4536, #4569, #4584, #4614, #4620, #4638, #4654 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4122 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #4154, #4203, #4285, #4315, #4421, #4493, #4682 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4149 `CLEAR-G <- (ERECTED<=7, LENGTH<=50, RIVER<=1) [RHS<=0]` | #4123, #4131, #4150, #4151, #4155, #4164, #4167, #4168, #4177, #4178, #4188, #4205, #4220, #4222, #4224, #4233, #4234, #4244, #4245, #4251, #4291, #4293, #4305, #4308, #4309, #4310, #4311, #4325, #4330, #4339, #4340, #4341, #4342, #4352, #4354, #4356, #4368, #4371, #4372, #4378, #4387, #4388, #4398, #4399, #4401, #4426, #4430, #4459, #4461, #4472, #4487, #4489, #4506, #4518, #4520, #4521, #4522, #4537, #4538, #4551, #4565, #4582, #4595, #4596, #4598, #4600, #4615, #4616, #4619, #4626, #4645, #4667, #4702, #4705 | condizione ridondante × 68; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=CLEAR-G, soglia 0 | #4385 `CLEAR-G <- (LOCATION<=0, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #4125, #4229, #4432, #4437 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #4145 `CLEAR-G <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=4, TYPE<=6) [RHS<=0]` | #4141, #4206, #4236, #4449 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4438 `CLEAR-G <- (ERECTED<=3, LENGTH<=70, TYPE<=5) [RHS<=0]` | #4143, #4166, #4208, #4278, #4314, #4440, #4494, #4527, #4545, #4622, #4708 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4144 `CLEAR-G <- (ERECTED<=9, LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #4173, #4276, #4290, #4465, #4478, #4510, #4618 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4249 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #4148, #4175, #4186, #4271, #4277, #4298, #4322, #4336, #4358, #4407, #4492, #4512, #4513, #4514, #4549, #4555, #4599, #4602, #4604, #4661, #4692 | condizione ridondante × 21 |
| RHS=CLEAR-G, soglia 0 | #4275 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #4156, #4171, #4210, #4255, #4329, #4383, #4396, #4424, #4433, #4466, #4544, #4589, #4637, #4643, #4679 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4274 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #4157, #4158, #4174, #4176, #4189, #4190, #4202, #4239, #4294, #4332, #4395, #4422, #4434, #4543, #4581, #4591, #4592, #4655, #4656 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4605 `CLEAR-G <- (LANES<=0.9, LENGTH<=70, LOCATION<=9, MATERIAL<=4, T-OR-D<=9) [RHS<=0]` | #4165, #4182, #4617 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4724 `CLEAR-G <- (ERECTED<=9, LENGTH<=0) [RHS<=0]` | #4172, #4181, #4187, #4198, #4248, #4281, #4282, #4283, #4284, #4312, #4327, #4470, #4481, #4529, #4587, #4647, #4652, #4672, #4674, #4696 | condizione ridondante × 20 |
| RHS=CLEAR-G, soglia 0 | #4439 `CLEAR-G <- (ERECTED<=7, LENGTH<=30, TYPE<=6) [RHS<=0]` | #4196, #4212, #4235, #4304, #4448, #4646, #4706, #4707 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4295 `CLEAR-G <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, REL-L<=1, TYPE<=7) [RHS<=0]` | #4238, #4270, #4334, #4406, #4427, #4554, #4567, #4611, #4657 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4435 `CLEAR-G <- (LENGTH<=50, LOCATION<=9, REL-L<=0, TYPE<=5) [RHS<=0]` | #4240, #4287, #4297, #4333, #4397, #4546, #4583, #4610, #4621, #4683, #4693 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4265 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=1, T-OR-D<=9) [RHS<=0]` | #4391, #4539, #4575, #4677 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4317 `CLEAR-G <- (LANES<=0.9, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #4268, #4316, #4331, #4338, #4468, #4496, #4497, #4507, #4508, #4550, #4663, #4675 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4671 `CLEAR-G <- (ERECTED<=9, LENGTH<=40, SPAN<=3, TYPE<=6) [RHS<=0]` | #4280, #4528, #4530, #4650, #4673, #4695 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4360 `CLEAR-G <- (ERECTED<=7, LENGTH<=70, RIVER<=1, T-OR-D<=9) [RHS<=0]` | #4392, #4447, #4534 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #4547 `CLEAR-G <- (ERECTED<=9, LANES<=0.9, LOCATION<=1, T-OR-D<=9) [RHS<=0]` | #4414, #4594 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4601 `CLEAR-G <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=4, T-OR-D<=9) [RHS<=0]` | #4662 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4609 `CLEAR-G <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #4651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4749 `T-OR-D <- (ERECTED<=9, ID<=1, LOCATION<=3, REL-L<=1, SPAN<=5) [RHS<=0]` | #4728, #4741, #4750, #4759, #4797, #4834, #4839, #4884, #4899, #4974, #5113 | condizione ridondante × 11 |
| RHS=T-OR-D, soglia 0 | #4732 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #4735, #4764, #4766, #4773, #4779, #4780, #4784, #4821, #4822, #4823, #4824, #4866, #4871, #4881, #4882, #4908, #4910, #4934, #4966, #4967, #4968, #4985, #4986, #4987, #5013, #5024, #5025, #5052, #5056, #5068, #5069, #5124, #5125, #5126, #5128, #5153, #5156, #5157, #5163, #5164, #5177, #5193 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #4742 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=9, PURPOSE<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #4743, #4756, #4757, #4840, #4992, #5074, #5114 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4800 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=6, SPAN<=9) [RHS<=0]` | #4752, #4769, #4771, #4836, #4856, #4859, #4888, #4904, #4906, #4919, #4921, #4990, #5105 | condizione ridondante × 13 |
| RHS=T-OR-D, soglia 0 | #4877 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=1) [RHS<=0]` | #4770, #4857, #4929, #4969, #4970, #4971, #4989, #4996, #5007, #5050, #5102, #5117, #5136, #5150, #5151, #5152 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4803 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #4820, #4861 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4804 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=9, SPAN<=3, TYPE<=4) [RHS<=0]` | #4805, #4897, #5004, #5015, #5051 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #4858 `T-OR-D <- (ERECTED<=9, ID<=1, LOCATION<=3, PURPOSE<=5, REL-L<=1) [RHS<=0]` | #4835, #4854, #4898, #4962, #4998, #5041 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #5131 `T-OR-D <- (ERECTED<=9, ID<=1, LOCATION<=7, SPAN<=5, TYPE<=4) [RHS<=0]` | #4979 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #5202 `MATERIAL <- (T-OR-D<=9) [RHS<=5]` | #5203, #5206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #5208 `MATERIAL <- (ID<=1, LOCATION<=3, REL-L<=0) [RHS<=5]` | #5214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5222 `MATERIAL <- (CLEAR-G<=9, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #5278, #5369, #5447 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5223 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=1) [RHS<=3]` | #5224, #5236, #5297, #5301, #5302, #5462 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5261 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #5232, #5244, #5247, #5275, #5283, #5314, #5318, #5323, #5331, #5333, #5334, #5344, #5383, #5384, #5393, #5394, #5395, #5396, #5397, #5410, #5423, #5427, #5431, #5463, #5466, #5467 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=MATERIAL, soglia 3 | #5298 `MATERIAL <- (ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0) [RHS<=3]` | #5233, #5259, #5263, #5293, #5328, #5347, #5354, #5370, #5437, #5448, #5449 | condizione ridondante × 11 |
| RHS=MATERIAL, soglia 3 | #5477 `MATERIAL <- (ERECTED<=5, LENGTH<=30) [RHS<=3]` | #5251, #5303, #5310 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5350 `MATERIAL <- (CLEAR-G<=9, LOCATION<=0, REL-L<=0, SPAN<=5, TYPE<=7) [RHS<=3]` | #5470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5918 `MATERIAL <- (CLEAR-G<=9, ERECTED<=6, LOCATION<=0) [RHS<=0]` | #5480 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5490 `MATERIAL <- (CLEAR-G<=9, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #5491, #5786, #5787, #5901, #6010 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5848 `MATERIAL <- (ID<=1, LENGTH<=90, LOCATION<=4, TYPE<=5) [RHS<=0]` | #5521, #5612, #5623, #5627, #5701, #5731, #5907, #5961, #5962, #5963, #5965, #5968, #5976, #5991, #6024 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5702 `MATERIAL <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=90, LOCATION<=9) [RHS<=0]` | #5910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5811 `MATERIAL <- (CLEAR-G<=9, LOCATION<=0, REL-L<=0, TYPE<=4) [RHS<=0]` | #5807 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6083 `SPAN <- (ERECTED<=3, LOCATION<=7, PURPOSE<=3, REL-L<=0, RIVER<=9) [RHS<=6]` | #6040, #6072, #6110, #6117, #6118, #6126, #6161 | condizione ridondante × 7 |
| RHS=SPAN, soglia 6 | #6061 `SPAN <- (LENGTH<=90, LOCATION<=2, REL-L<=1) [RHS<=6]` | #6041, #6044, #6062, #6088, #6120, #6185, #6214, #6217 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=SPAN, soglia 6 | #6158 `SPAN <- (LANES<=0.9, LOCATION<=0, MATERIAL<=2, T-OR-D<=9) [RHS<=6]` | #6042, #6190, #6192, #6206 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #6163 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #6043, #6046, #6047, #6048, #6049, #6053, #6055, #6064, #6065, #6067, #6068, #6069, #6073, #6079, #6081, #6084, #6085, #6086, #6090, #6091, #6092, #6098, #6105, #6109, #6111, #6116, #6122, #6123, #6124, #6125, #6127, #6129, #6131, #6140, #6142, #6143, #6144, #6147, #6153, #6154, #6156, #6159, #6167, #6168, #6171, #6175, #6176, #6177, #6178, #6183, #6184, #6194, #6196, #6208, #6215 | condizione ridondante × 55 |
| RHS=SPAN, soglia 6 | #6093 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #6045, #6063, #6198 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #6051 `SPAN <- (ID<=1, LENGTH<=50, PURPOSE<=6) [RHS<=6]` | #6162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6052 `SPAN <- (ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=7) [RHS<=6]` | #6172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6150 `SPAN <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=9) [RHS<=6]` | #6056, #6057, #6106, #6114, #6179, #6180, #6182, #6187, #6188, #6203, #6204, #6213 | condizione ridondante × 12 |
| RHS=SPAN, soglia 6 | #6058 `SPAN <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #6071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6074 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=9) [RHS<=6]` | #6059, #6077, #6152, #6186, #6219 | condizione ridondante × 5 |
| RHS=SPAN, soglia 6 | #6060 `SPAN <- (ERECTED<=9, LENGTH<=90, RIVER<=1) [RHS<=6]` | #6108 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6221 `SPAN <- (ERECTED<=3, LENGTH<=90) [RHS<=6]` | #6075, #6197, #6212 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #6078 `SPAN <- (ERECTED<=2, ID<=1, LANES<=0.9, PURPOSE<=6, REL-L<=9, RIVER<=9) [RHS<=6]` | #6165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6094 `SPAN <- (CLEAR-G<=9, LOCATION<=0, PURPOSE<=7, T-OR-D<=9, TYPE<=4) [RHS<=6]` | #6134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6135 `SPAN <- (LENGTH<=90, LOCATION<=1) [RHS<=6]` | #6095, #6133 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6155 `SPAN <- (ERECTED<=0, LOCATION<=9, T-OR-D<=9) [RHS<=6]` | #6096, #6097, #6101, #6104, #6107, #6113, #6128, #6130, #6139, #6141, #6146, #6157, #6166, #6170, #6181, #6193, #6195, #6202, #6207, #6209, #6223 | condizione ridondante × 21 |
| RHS=SPAN, soglia 6 | #6102 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6103 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6121 `SPAN <- (LOCATION<=0, MATERIAL<=4, PURPOSE<=7, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6149 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=9, TYPE<=4) [RHS<=6]` | #6132, #6189, #6220 | condizione ridondante × 3 |
| RHS=SPAN, soglia 4 | #6224 `SPAN <- (ERECTED<=1, ID<=1, LENGTH<=90, TYPE<=6) [RHS<=4]` | #6230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 4 | #6226 `SPAN <- (ERECTED<=1, ID<=1, LENGTH<=70) [RHS<=4]` | #6225, #6227, #6228 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6253 `SPAN <- (ERECTED<=0, LENGTH<=90, RIVER<=9) [RHS<=0]` | #6235, #6236, #6238, #6239, #6244, #6246, #6249, #6250, #6251, #6252, #6259, #6261, #6262, #6263, #6267, #6268, #6273, #6274, #6275, #6278, #6279, #6282, #6283, #6289, #6296, #6307, #6313, #6314, #6315, #6317, #6325, #6326, #6329, #6332, #6334, #6339, #6340, #6345, #6350, #6353, #6357, #6363, #6364, #6366, #6376, #6378, #6384, #6388, #6398, #6406, #6407, #6408, #6411, #6421, #6422, #6423, #6424, #6428, #6433, #6439, #6441, #6442, #6443, #6444, #6445, #6446, #6447, #6449, #6450, #6463, #6464, #6465, #6470, #6471, #6472, #6473, #6476, #6481, #6488, #6496, #6497, #6512, #6520, #6524, #6525, #6527, #6544 | condizione ridondante × 78; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=SPAN, soglia 0 | #6374 `SPAN <- (ERECTED<=2, LENGTH<=70, LOCATION<=9) [RHS<=0]` | #6240, #6288, #6341, #6356, #6416, #6419, #6451, #6461, #6511 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6344 `SPAN <- (CLEAR-G<=9, ERECTED<=0, LENGTH<=90) [RHS<=0]` | #6248, #6280, #6300, #6306, #6323, #6333, #6348, #6372, #6391, #6400, #6492, #6516, #6538, #6539 | condizione ridondante × 14 |
| RHS=SPAN, soglia 0 | #6286 `SPAN <- (ID<=1, LOCATION<=0, PURPOSE<=7, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #6312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6392 `SPAN <- (ERECTED<=0, LANES<=0.9, LOCATION<=2) [RHS<=0]` | #6342, #6365, #6387, #6448, #6466, #6475, #6478, #6483, #6495, #6518, #6519, #6531, #6533, #6545, #6546, #6551 | condizione ridondante × 16 |
| RHS=SPAN, soglia 0 | #6373 `SPAN <- (CLEAR-G<=9, ERECTED<=2, ID<=1, LANES<=0.9, LOCATION<=9, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=9) [RHS<=0]` | #6462, #6502, #6547 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #6479 `SPAN <- (ERECTED<=2, LANES<=0.9, LENGTH<=90) [RHS<=0]` | #6395, #6458, #6517 | condizione ridondante × 3 |
| RHS=SPAN, soglia 0 | #6420 `SPAN <- (ERECTED<=0, ID<=1, LANES<=0.9, RIVER<=9) [RHS<=0]` | #6499, #6526, #6543 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6552 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #6719, #6730 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6555 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6566 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #6568, #6631, #6699, #6774 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6569 `REL-L <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6666, #6689 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6713 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=9) [RHS<=2]` | #6575, #6577, #6599, #6600, #6622, #6648, #6649, #6659, #6662, #6663, #6674, #6690, #6702, #6744 | condizione ridondante × 14 |
| RHS=REL-L, soglia 2 | #6625 `REL-L <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #6597 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6634 `REL-L <- (CLEAR-G<=9, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #6635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6788 `REL-L <- (CLEAR-G<=9, LENGTH<=70, RIVER<=9, TYPE<=5) [RHS<=2]` | #6673, #6739, #6771, #6806 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #6695 `REL-L <- (CLEAR-G<=9, LANES<=0.9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6712 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=2]` | #6775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6714 `REL-L <- (CLEAR-G<=9, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #6715, #6749, #6807 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6727 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7012 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, SPAN<=5) [RHS<=1]` | #6818, #6927, #7067 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #6859 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #6860, #6872, #6873, #6954, #6955 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7210 `REL-L <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7211, #7226, #7227, #7312, #7313, #7505, #7506, #7542, #7567, #7568 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #7416 `REL-L <- (CLEAR-G<=9, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #7605 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #7681 `TYPE <- (ERECTED<=6, LOCATION<=9) [RHS<=8]` | #7690, #7697, #7698 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #7683 `TYPE <- (T-OR-D<=9) [RHS<=8]` | #7686, #7699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7710 `TYPE <- (ERECTED<=1, LANES<=0.9, LOCATION<=1) [RHS<=7]` | #7802, #7816, #7894 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #7732 `TYPE <- (ERECTED<=0, PURPOSE<=6, T-OR-D<=9) [RHS<=7]` | #7864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7883 `TYPE <- (ERECTED<=6, LANES<=0.9, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #7804 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #7995 `TYPE <- (ERECTED<=0, LANES<=0.9, REL-L<=0) [RHS<=6]` | #7953, #7991, #8076 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #8125 `TYPE <- (ERECTED<=0, LANES<=0.9, PURPOSE<=6, T-OR-D<=9) [RHS<=6]` | #8112, #8143 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 2392 | `PURPOSE <- (RIVER<=9) [RHS<=8]` | 207 |
| 2399 | `PURPOSE <- (CLEAR-G<=9) [RHS<=8]` | 388 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 48.97%; il minimo è 48.97%, sotto la soglia 70%. Le soglie selezionano donatori troppo diversi: restano separate.


## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 8961 a 7778 regole riduce il termine quadratico di circa **1.3 volte** ((8961/7778)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 7502 regole hanno donor set vuoto: nessuna coppia asimmetrica soddisfa il LHS, oppure il RHS non ha valori mancanti su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_28_5/soglia_9/rfd_potate_bridges_28_5_soglia_9.csv`
