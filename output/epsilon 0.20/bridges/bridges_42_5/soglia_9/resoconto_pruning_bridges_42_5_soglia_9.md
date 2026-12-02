# Potatura semantica delle RFD — bridges_42_5, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_bridges.csv`
- Dataset: `bridges_42_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 8961 |
| RFD dopo il pruning | 7414 |
| RFD rimosse | 1547 |
| Riduzione | 17.3% |
| Gruppi (RHS, soglia RHS) | 47 |
| Cluster totali | 7414 |
| Cluster con più di una RFD | 272 |
| Cluster da una sola RFD | 7142 |
| RFD con donor set vuoto (non fuse) | 7036 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.46x |

## Lettura del risultato

La riduzione è 17.3% (1547 regole su 8961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 272 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=REL-L, soglia RHS=2. Cluster di 3 regole; rappresentante scelta: #6566 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=6) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6566 | `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=6) [RHS<=2]` | 3 | 10 | 0.1000 | 0.0000 | **rappresentante** |
| 6568 | `REL-L <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=4) [RHS<=2]` | 3 | 9 | 0.2000 | 0.1000 | sbilanciata (somma distanze 0.2000 contro 0.1000) |
| 6699 | `REL-L <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=9, RIVER<=9) [RHS<=2]` | 4 | 10 | 0.1000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #6699 ha 4 attributi LHS contro 3 di #6566, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=TYPE, soglia RHS=7. Cluster di 16 regole; rappresentante scelta: #7826 `TYPE <- (LANES<=0.9, LENGTH<=70, LOCATION<=9, MATERIAL<=4) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 7754 | `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, RIVER<=9) [RHS<=7]` | 4 | 7 | 2.1905 | 0.1429 | sbilanciata (somma distanze 2.1905 contro 0.6190) |
| 7826 | `TYPE <- (LANES<=0.9, LENGTH<=70, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | 4 | 6 | 0.6190 | 0.0000 | **rappresentante** |
| 7888 | `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, LOCATION<=9) [RHS<=7]` | 4 | 7 | 2.1905 | 0.1429 | sbilanciata (somma distanze 2.1905 contro 0.6190) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #7826 ha la somma di distanze minima (0.6190). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #7754 (2.1905). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 9 | #1184 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=1) [RHS<=9]` | #1185, #1190 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1202 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #1216, #1217, #1218, #1220, #1221, #1243, #1257, #1258 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 8 | #1248 `LOCATION <- (CLEAR-G<=9, LENGTH<=50, PURPOSE<=6, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=8]` | #1205, #1231 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 8 | #1232 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, RIVER<=9, T-OR-D<=9, TYPE<=6) [RHS<=8]` | #1212 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1276 `LOCATION <- (ID<=2, LENGTH<=20, RIVER<=9, SPAN<=5, TYPE<=6) [RHS<=7]` | #1266, #1303, #1329, #1369, #1373, #1420, #1442, #1457 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1271 `LOCATION <- (LANES<=0.9, LENGTH<=40, RIVER<=1, T-OR-D<=9) [RHS<=7]` | #1272, #1335, #1359, #1390, #1477 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1273 `LOCATION <- (ERECTED<=7, LENGTH<=30, RIVER<=1) [RHS<=7]` | #1436 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #1383 `LOCATION <- (LENGTH<=30, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #1275, #1277, #1280, #1323, #1372, #1413, #1448, #1469 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 7 | #1471 `LOCATION <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=90, RIVER<=9) [RHS<=7]` | #1278, #1296, #1309, #1371, #1441, #1452, #1453, #1458, #1459 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 7 | #1328 `LOCATION <- (LENGTH<=40, PURPOSE<=6, REL-L<=9, SPAN<=5, T-OR-D<=9, TYPE<=3) [RHS<=7]` | #1279, #1365, #1370, #1379, #1419 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #1447 `LOCATION <- (LENGTH<=90, REL-L<=0, RIVER<=9, TYPE<=4) [RHS<=7]` | #1305, #1306, #1326, #1427 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #1400 `LOCATION <- (ERECTED<=5, LENGTH<=90, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=7]` | #1332, #1389, #1399, #1401, #1463, #1464 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1635 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #1492, #1497, #1500, #1513, #1557, #1588, #1589, #1591, #1609, #1617, #1631, #1633, #1634, #1651, #1653, #1666, #1667, #1696, #1706, #1709, #1746, #1752, #1761 | condizione ridondante × 23 |
| RHS=LOCATION, soglia 5 | #1851 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=5]` | #1785, #1787, #1788, #1801, #1814, #1817, #1819, #1836, #1843, #1844, #1846, #1849, #1861, #1869, #1872, #1881, #1884, #1887, #1893, #1905, #1906, #1907, #1913, #1914, #1917, #1918, #1919 | condizione ridondante × 27 |
| RHS=LOCATION, soglia 3 | #2071 `LOCATION <- (LENGTH<=0, RIVER<=9, SPAN<=5, TYPE<=4) [RHS<=3]` | #2063, #2087, #2115, #2123 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 8 | #2393 `PURPOSE <- (T-OR-D<=9) [RHS<=8]` | #2394, #2397, #2398, #2399, #2401, #2402 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 7 | #2546 `PURPOSE <- (ERECTED<=6, RIVER<=9, SPAN<=3) [RHS<=7]` | #2403, #2440, #2442, #2497, #2525 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 7 | #2404 `PURPOSE <- (ERECTED<=3, REL-L<=0, RIVER<=9, SPAN<=9) [RHS<=7]` | #2410, #2456, #2496, #2526 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 7 | #2405 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #2406, #2436 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2446 `PURPOSE <- (LENGTH<=20, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #2407 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2415 `PURPOSE <- (LENGTH<=40, MATERIAL<=4, REL-L<=1, TYPE<=5) [RHS<=7]` | #2491 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2417 `PURPOSE <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=7]` | #2447, #2485 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2484 `PURPOSE <- (LENGTH<=20, LOCATION<=0) [RHS<=7]` | #2418, #2420, #2542 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #2422 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #2423, #2468, #2493, #2500 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2467 `PURPOSE <- (CLEAR-G<=9, ERECTED<=2, RIVER<=9) [RHS<=7]` | #2426, #2427, #2459, #2492, #2502, #2524 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #2429 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #2462, #2476, #2522 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #2441 `PURPOSE <- (ERECTED<=9, RIVER<=9, SPAN<=9, TYPE<=5) [RHS<=7]` | #2455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2443 `PURPOSE <- (LENGTH<=40, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=7]` | #2533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2448 `PURPOSE <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=9, TYPE<=5) [RHS<=7]` | #2523 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2463 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #2450, #2451, #2453, #2481, #2539 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #2454 `PURPOSE <- (ERECTED<=6, MATERIAL<=4, RIVER<=9, SPAN<=5) [RHS<=7]` | #2464, #2528 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2460 `PURPOSE <- (ERECTED<=2, RIVER<=9, TYPE<=7) [RHS<=7]` | #2487 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2545 `PURPOSE <- (ERECTED<=4, RIVER<=9, SPAN<=5) [RHS<=7]` | #2465, #2495, #2534 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #2466 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #2548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2520 `PURPOSE <- (ERECTED<=2, REL-L<=0, RIVER<=9) [RHS<=7]` | #2470 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2472 `PURPOSE <- (ERECTED<=9, LOCATION<=9, MATERIAL<=2, SPAN<=9) [RHS<=7]` | #2498 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2483 `PURPOSE <- (LENGTH<=20, MATERIAL<=2, RIVER<=9) [RHS<=7]` | #2474, #2547 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #2506 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #2479, #2501 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2505 `PURPOSE <- (ERECTED<=3, LOCATION<=9, TYPE<=7) [RHS<=7]` | #2480 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2486 `PURPOSE <- (ERECTED<=4, LOCATION<=9, RIVER<=9, TYPE<=5) [RHS<=7]` | #2489 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2532 `PURPOSE <- (LENGTH<=40, REL-L<=1, TYPE<=4) [RHS<=7]` | #2503 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2509 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #2504 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #2554 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #2564, #2566, #2568, #2573, #2575, #2589 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #2603 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #2596, #2607, #2610 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2788 `PURPOSE <- (ID<=1, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #2626, #2668, #2732, #2804, #2805, #2810, #2827, #2846, #2847, #2929, #2933, #2934, #2964, #3019, #3030, #3031, #3069, #3078, #3102, #3124 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 0 | #2630 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=4) [RHS<=0]` | #2957 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2665 `PURPOSE <- (ERECTED<=2, ID<=1, LANES<=0.9, LOCATION<=4, MATERIAL<=2) [RHS<=0]` | #2631, #2672, #2702, #2703, #2707, #2708, #2753, #2888, #2953, #2962, #2980, #3004, #3005, #3008, #3040 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #2773 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #2637, #2733, #3113, #3142 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=PURPOSE, soglia 0 | #3034 `PURPOSE <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, REL-L<=1) [RHS<=0]` | #2638, #2975, #3111 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2928 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, LOCATION<=6, T-OR-D<=9) [RHS<=0]` | #2654, #2927, #3092, #3107 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2831 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #2676, #2797, #2917, #2954 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=PURPOSE, soglia 0 | #2693 `PURPOSE <- (CLEAR-G<=9, ID<=1, LENGTH<=10, RIVER<=9, TYPE<=5) [RHS<=0]` | #2748, #2749, #2769, #2818, #2972, #3009, #3037, #3084, #3118, #3119 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #2807 `PURPOSE <- (ID<=1, LENGTH<=90, LOCATION<=1, MATERIAL<=2) [RHS<=0]` | #2719, #2965 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2832 `PURPOSE <- (LANES<=0.9, LENGTH<=90, LOCATION<=0) [RHS<=0]` | #2728, #2944, #2951, #2974, #3032 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 0 | #2772 `PURPOSE <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, MATERIAL<=4) [RHS<=0]` | #2734, #3144 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #3042 `PURPOSE <- (LANES<=0.9, LENGTH<=20, REL-L<=0, TYPE<=5) [RHS<=0]` | #2742 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2746 `PURPOSE <- (LANES<=0.9, LENGTH<=20, LOCATION<=9, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #2764, #2784, #2796, #2824, #2912, #2999, #3050, #3058, #3063, #3070, #3075, #3076, #3110 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #2750 `PURPOSE <- (CLEAR-G<=9, ID<=1, LENGTH<=10, LOCATION<=9, TYPE<=5) [RHS<=0]` | #2819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2758 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=10, RIVER<=9, TYPE<=5) [RHS<=0]` | #2768, #3056, #3064 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2798 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #2763, #2795 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=PURPOSE, soglia 0 | #2949 `PURPOSE <- (LANES<=0.9, LENGTH<=10, RIVER<=9, SPAN<=5, TYPE<=5) [RHS<=0]` | #2782, #2783, #2854, #2855, #2891, #2918, #2984, #2991, #3027, #3029 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #3143 `PURPOSE <- (LANES<=0.9, LENGTH<=90, LOCATION<=3, TYPE<=4) [RHS<=0]` | #2799 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2802 `PURPOSE <- (LANES<=0.9, LENGTH<=20, REL-L<=0, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #2803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2806 `PURPOSE <- (ID<=1, LENGTH<=10, LOCATION<=9, MATERIAL<=2) [RHS<=0]` | #2935 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2942 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #2884, #2914, #2915, #2943, #3052, #3132 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2913 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=2, MATERIAL<=2, SPAN<=9, T-OR-D<=9) [RHS<=0]` | #3089 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2946 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=0, RIVER<=9) [RHS<=0]` | #3112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #3028 `PURPOSE <- (LANES<=0.9, LENGTH<=90, LOCATION<=4, SPAN<=5, TYPE<=4) [RHS<=0]` | #2971, #3080 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #3035 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=1, REL-L<=9) [RHS<=0]` | #2973 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #3140 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #3025, #3079 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 0 | #3057 `PURPOSE <- (LANES<=0.9, LENGTH<=10, LOCATION<=9, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #3055, #3062 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #3123 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=5, REL-L<=0) [RHS<=0]` | #3090 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3523 `LANES <- (CLEAR-G<=9, ERECTED<=0, ID<=2, LOCATION<=9, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #3432, #3578, #3850, #3868, #3890, #3892 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3869 `LANES <- (CLEAR-G<=9, ERECTED<=6, LOCATION<=1, REL-L<=0, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #3433, #3434, #3723, #3724, #3805, #3871, #3893, #3894, #3963 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3647 `LANES <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #3444, #3524, #3537, #3546, #3576, #3754, #3788, #3810, #3829, #3928, #4084 | condizione ridondante × 11 |
| RHS=LANES, soglia 0 | #3454 `LANES <- (CLEAR-G<=9, ID<=1, LENGTH<=70, LOCATION<=4, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #3515, #3516 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #3542 `LANES <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=90, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #3658, #3912, #3975 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #3656 `LANES <- (CLEAR-G<=9, ID<=1, LOCATION<=0, PURPOSE<=7, REL-L<=9, T-OR-D<=9) [RHS<=0]` | #3544, #3545, #3956 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #3569 `LANES <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=2, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #3718, #3867, #3870, #3891, #3998 | condizione ridondante × 5 |
| RHS=LANES, soglia 0 | #3642 `LANES <- (CLEAR-G<=9, ERECTED<=1, ID<=1, RIVER<=9, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #3666 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3927 `LANES <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #4091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4351 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #4121, #4171, #4202, #4209, #4210, #4299, #4359, #4543, #4658 | condizione ridondante × 9 |
| RHS=CLEAR-G, soglia 0 | #4122 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #4651 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4134 `CLEAR-G <- (ID<=1, LENGTH<=40, RIVER<=9, SPAN<=5) [RHS<=0]` | #4191, #4247, #4319, #4330, #4384, #4534, #4565, #4615, #4616, #4708 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4724 `CLEAR-G <- (ERECTED<=9, LENGTH<=0) [RHS<=0]` | #4143, #4144, #4172, #4181, #4187, #4198, #4204, #4235, #4248, #4263, #4280, #4281, #4282, #4283, #4284, #4285, #4304, #4312, #4314, #4315, #4327, #4438, #4448, #4465, #4470, #4481, #4525, #4527, #4528, #4529, #4587, #4646, #4647, #4650, #4652, #4671, #4672, #4673, #4674, #4695, #4696, #4706 | condizione ridondante × 42 |
| RHS=CLEAR-G, soglia 0 | #4250 `CLEAR-G <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #4147, #4148, #4156, #4158, #4174, #4421, #4422, #4433, #4501, #4589, #4591, #4602 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4249 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #4157, #4166, #4190, #4213, #4276, #4294, #4297, #4305, #4308, #4313, #4332, #4333, #4365, #4387, #4388, #4407, #4434, #4454, #4466, #4472, #4476, #4477, #4517, #4555, #4575, #4576, #4577, #4578, #4592, #4607, #4608, #4609, #4611, #4622, #4624, #4637, #4638, #4654, #4688, #4702, #4712, #4713, #4714, #4722 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=CLEAR-G, soglia 0 | #4160 `CLEAR-G <- (ERECTED<=9, LOCATION<=0, REL-L<=0) [RHS<=0]` | #4288, #4382, #4475, #4479, #4612, #4676 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #4569 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #4162, #4170, #4199, #4201, #4226, #4273, #4328, #4383, #4491, #4614, #4620, #4643 | condizione ridondante × 12 |
| RHS=CLEAR-G, soglia 0 | #4322 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=9) [RHS<=0]` | #4163, #4323 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4439 `CLEAR-G <- (ERECTED<=7, LENGTH<=30, TYPE<=6) [RHS<=0]` | #4196, #4440, #4478, #4493, #4494, #4707 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4275 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #4203, #4265, #4329, #4396, #4559, #4603, #4604, #4682 | condizione ridondante × 8 |
| RHS=CLEAR-G, soglia 0 | #4212 `CLEAR-G <- (ERECTED<=9, LENGTH<=30, PURPOSE<=7, REL-L<=1) [RHS<=0]` | #4264, #4530 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4317 `CLEAR-G <- (LANES<=0.9, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #4268, #4316, #4331, #4338, #4414, #4468, #4496, #4497, #4547, #4550, #4675 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4274 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #4358, #4395, #4544, #4679 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #4531 `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, RIVER<=9, T-OR-D<=9) [RHS<=0]` | #4326, #4532, #4535, #4536 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4617 `CLEAR-G <- (LANES<=0.9, LENGTH<=70, MATERIAL<=4, RIVER<=1, T-OR-D<=9) [RHS<=0]` | #4456, #4539, #4540, #4618 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4507 `CLEAR-G <- (LANES<=0.9, LOCATION<=1, REL-L<=9, SPAN<=5, TYPE<=4) [RHS<=0]` | #4508, #4663 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4804 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=9, SPAN<=3, TYPE<=4) [RHS<=0]` | #4742, #4743, #4756, #4757, #4840, #4897, #4992, #5015, #5074, #5114 | condizione ridondante × 10 |
| RHS=T-OR-D, soglia 0 | #4827 `T-OR-D <- (ERECTED<=9, LENGTH<=90, LOCATION<=9, TYPE<=5) [RHS<=0]` | #4747, #4828, #4848, #4961, #5034, #5059, #5078, #5087, #5191 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4875 `T-OR-D <- (ERECTED<=0, ID<=1, LOCATION<=4) [RHS<=0]` | #4749, #4820, #4877, #5076, #5142, #5143, #5145, #5150, #5151, #5152 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5132 `T-OR-D <- (ERECTED<=1, ID<=1, REL-L<=0, RIVER<=9, TYPE<=4) [RHS<=0]` | #4797, #4862, #4885 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4968 `T-OR-D <- (ERECTED<=9, LENGTH<=30, TYPE<=4) [RHS<=0]` | #4798, #4799, #4808, #4863, #4872, #5124, #5163 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4803 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #4861, #5032 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4805 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=7, SPAN<=5, TYPE<=4) [RHS<=0]` | #5004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4818 `T-OR-D <- (CLEAR-G<=9, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #5159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4855 `T-OR-D <- (ERECTED<=0, ID<=1, SPAN<=9, TYPE<=4) [RHS<=0]` | #4980 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4873 `T-OR-D <- (ERECTED<=2, ID<=1, LANES<=0.9, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=0]` | #4972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5185 `T-OR-D <- (CLEAR-G<=9, LENGTH<=10, TYPE<=5) [RHS<=0]` | #4976 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #5201 `MATERIAL <- (ERECTED<=9, LOCATION<=0) [RHS<=5]` | #5207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #5202 `MATERIAL <- (T-OR-D<=9) [RHS<=5]` | #5203, #5206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #5214 `MATERIAL <- (CLEAR-G<=9, ID<=1, LOCATION<=2) [RHS<=5]` | #5211 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5228 `MATERIAL <- (ERECTED<=9, LOCATION<=0, REL-L<=0) [RHS<=3]` | #5288, #5307 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5504 `MATERIAL <- (ERECTED<=6, LOCATION<=0, REL-L<=0) [RHS<=0]` | #5570, #5665, #5843, #5878, #5927 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6074 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=9) [RHS<=6]` | #6040, #6149, #6219, #6220 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #6061 `SPAN <- (LENGTH<=90, LOCATION<=2, REL-L<=1) [RHS<=6]` | #6041, #6044, #6062, #6103 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6042 `SPAN <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6094, #6134, #6190 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #6052 `SPAN <- (ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=7) [RHS<=6]` | #6043, #6087, #6129 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6049 `SPAN <- (ERECTED<=0, LANES<=0.9, LOCATION<=9) [RHS<=6]` | #6050, #6053, #6085, #6086, #6106, #6107, #6113, #6114, #6128, #6139, #6140, #6141, #6146, #6147, #6156, #6179, #6180, #6181, #6182, #6202, #6203, #6204, #6208, #6209, #6211, #6223 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6051 `SPAN <- (ID<=1, LENGTH<=50, PURPOSE<=6) [RHS<=6]` | #6162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6104 `SPAN <- (ERECTED<=1, LOCATION<=5, PURPOSE<=3, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6056, #6096, #6097, #6207 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #6077 `SPAN <- (ERECTED<=3, ID<=1, LANES<=0.9, PURPOSE<=6, REL-L<=1, RIVER<=9) [RHS<=6]` | #6059, #6078, #6189 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6135 `SPAN <- (LENGTH<=90, LOCATION<=1) [RHS<=6]` | #6060, #6136, #6212 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6070 `SPAN <- (ERECTED<=9, LENGTH<=90, TYPE<=5) [RHS<=6]` | #6075 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6083 `SPAN <- (ERECTED<=3, LOCATION<=7, PURPOSE<=3, REL-L<=0, RIVER<=9) [RHS<=6]` | #6072, #6079, #6117, #6118 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #6217 `SPAN <- (LENGTH<=90, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #6081, #6088, #6120, #6131, #6151, #6153, #6157 | condizione ridondante × 7 |
| RHS=SPAN, soglia 6 | #6082 `SPAN <- (ERECTED<=0, RIVER<=9) [RHS<=6]` | #6163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6095 `SPAN <- (CLEAR-G<=9, LOCATION<=0, PURPOSE<=5, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6100 `SPAN <- (LENGTH<=40, REL-L<=0, RIVER<=9) [RHS<=6]` | #6102, #6205 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6127 `SPAN <- (ID<=1, LOCATION<=3, MATERIAL<=2, PURPOSE<=3, REL-L<=0, RIVER<=9) [RHS<=6]` | #6109, #6154, #6184 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6199 `SPAN <- (LANES<=0.9, LENGTH<=90) [RHS<=6]` | #6130, #6159 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6150 `SPAN <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=9) [RHS<=6]` | #6155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6173 `SPAN <- (ID<=1, LENGTH<=90, TYPE<=5) [RHS<=6]` | #6172 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6185 `SPAN <- (LENGTH<=90, LOCATION<=2, RIVER<=9) [RHS<=6]` | #6214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6215 `SPAN <- (ID<=1, LENGTH<=90, LOCATION<=4) [RHS<=6]` | #6197 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #6242 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=1, PURPOSE<=6, REL-L<=1, TYPE<=7) [RHS<=0]` | #6243, #6469, #6474 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #6514 `SPAN <- (ERECTED<=0, LOCATION<=1) [RHS<=0]` | #6273, #6283, #6285, #6320, #6326, #6329, #6332, #6345, #6392, #6399, #6407, #6408, #6420, #6432, #6433, #6470, #6471, #6481, #6484, #6496, #6497, #6516, #6551 | condizione ridondante × 23 |
| RHS=SPAN, soglia 0 | #6383 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=0, TYPE<=7) [RHS<=0]` | #6286, #6305, #6347, #6540, #6541, #6542 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #6287 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=4, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #6349, #6530 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #6393 `SPAN <- (ERECTED<=1, LANES<=0.9, LOCATION<=1) [RHS<=0]` | #6342, #6391, #6414, #6431, #6458, #6483, #6488, #6499, #6517 | condizione ridondante × 9 |
| RHS=REL-L, soglia 2 | #6555 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6615 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=9, SPAN<=9) [RHS<=2]` | #6556, #6582, #6602, #6619, #6664 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #6630 `REL-L <- (ERECTED<=9, ID<=1, SPAN<=5, TYPE<=4) [RHS<=2]` | #6557, #6675, #6706, #6732, #6745 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #6705 `REL-L <- (LANES<=0.9, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #6565, #6624 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6566 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #6568, #6699 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6569 `REL-L <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6666 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6659 `REL-L <- (LENGTH<=30, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6575, #6599, #6600, #6662, #6690, #6744 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6650 `REL-L <- (LENGTH<=90, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #6576, #6578, #6579, #6580, #6598, #6633, #6637, #6667, #6717 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6648 `REL-L <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, T-OR-D<=9) [RHS<=2]` | #6577, #6649 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6693 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6) [RHS<=2]` | #6584 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6617 `REL-L <- (ERECTED<=9, SPAN<=5, TYPE<=4) [RHS<=2]` | #6585, #6591, #6592, #6596, #6668, #6723, #6737, #6782 | condizione ridondante × 8 |
| RHS=REL-L, soglia 2 | #6638 `REL-L <- (ERECTED<=2, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=2]` | #6588 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6607 `REL-L <- (ERECTED<=2, LOCATION<=9, PURPOSE<=6, SPAN<=9) [RHS<=2]` | #6589, #6593, #6611, #6616, #6684, #6692, #6701, #6758, #6763, #6776, #6786, #6795, #6802 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 2 | #6728 `REL-L <- (ID<=1, LENGTH<=70, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #6590, #6741, #6785 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6594 `REL-L <- (ERECTED<=9, LOCATION<=3, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6609, #6764 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6595 `REL-L <- (ERECTED<=8, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6672, #6724, #6750, #6754, #6762, #6794 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6625 `REL-L <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #6597 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6814 `REL-L <- (ERECTED<=2, LENGTH<=60) [RHS<=2]` | #6601, #6603, #6614, #6627, #6629, #6652, #6661, #6681, #6682, #6687, #6688, #6694, #6707, #6710, #6718, #6733, #6779, #6789, #6790, #6796, #6797 | condizione ridondante × 21 |
| RHS=REL-L, soglia 2 | #6736 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #6606, #6620 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6618 `REL-L <- (ERECTED<=0, PURPOSE<=6, RIVER<=9) [RHS<=2]` | #6640, #6665, #6772 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #6663 `REL-L <- (LENGTH<=20, MATERIAL<=2, SPAN<=5, T-OR-D<=9) [RHS<=2]` | #6622, #6674 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6631 `REL-L <- (CLEAR-G<=9, LENGTH<=70, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6634 `REL-L <- (CLEAR-G<=9, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #6635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6788 `REL-L <- (CLEAR-G<=9, LENGTH<=70, RIVER<=9, TYPE<=5) [RHS<=2]` | #6673, #6771, #6806 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6689 `REL-L <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=20, TYPE<=7) [RHS<=2]` | #6784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6691 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=9, SPAN<=9) [RHS<=2]` | #6799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6695 `REL-L <- (CLEAR-G<=9, LANES<=0.9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6713 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=9) [RHS<=2]` | #6702 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6712 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=2]` | #6775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6714 `REL-L <- (CLEAR-G<=9, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #6715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6719 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, SPAN<=9) [RHS<=2]` | #6730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6727 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6766 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=9) [RHS<=2]` | #6740, #6743, #6800 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6749 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, TYPE<=7) [RHS<=2]` | #6807 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6767 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=9) [RHS<=2]` | #6801 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6777 `REL-L <- (ERECTED<=5, LOCATION<=1) [RHS<=2]` | #6793 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6780 `REL-L <- (ID<=2, LENGTH<=30, MATERIAL<=4, PURPOSE<=6) [RHS<=2]` | #6781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6818 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #6927, #7067 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6871 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #6819, #6842, #6866, #6867, #6877, #7047, #7091, #7130 | condizione ridondante × 8 |
| RHS=REL-L, soglia 1 | #6861 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=9, SPAN<=9, TYPE<=5) [RHS<=1]` | #6821, #6857, #6858, #6863, #6864, #6917, #6918, #6919, #6920, #6941, #6942, #6944, #6956, #6997, #6998, #7022, #7023, #7025, #7044, #7045, #7061, #7062, #7076, #7078, #7128, #7129 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6828 `REL-L <- (ERECTED<=2, ID<=1, LANES<=0.9, LOCATION<=5, MATERIAL<=2, T-OR-D<=9) [RHS<=1]` | #6856, #6888, #6889, #6970, #7135 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6928 `REL-L <- (ERECTED<=0, ID<=1, LOCATION<=9, T-OR-D<=9) [RHS<=1]` | #6832, #6865, #6874, #6909, #6926, #6964, #6991, #7009, #7068, #7077, #7093, #7113 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7098 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=8, SPAN<=5, TYPE<=5) [RHS<=1]` | #6835, #6836, #6924, #6952, #6985, #6986, #6988, #7039, #7100, #7101 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6841 `REL-L <- (LENGTH<=0, MATERIAL<=4, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #6840, #6915 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6859 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #6860, #6872, #6873, #6954, #6955 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7088 `REL-L <- (ERECTED<=5, LOCATION<=1, TYPE<=5) [RHS<=1]` | #6870, #7017, #7056, #7059, #7089 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6965 `REL-L <- (CLEAR-G<=9, ERECTED<=2, LANES<=0.9, LENGTH<=20) [RHS<=1]` | #6923, #7013, #7014, #7015, #7066, #7112, #7133 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7145 `REL-L <- (ERECTED<=0, ID<=1, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=0]` | #7156, #7165, #7324, #7334, #7424, #7449, #7550, #7588 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #7206 `REL-L <- (CLEAR-G<=9, ERECTED<=5, LANES<=0.9, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #7290, #7291, #7315, #7369, #7399, #7425, #7500, #7501, #7541, #7597, #7599, #7657, #7664 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 4 |
| RHS=REL-L, soglia 0 | #7210 `REL-L <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7211, #7226, #7227, #7312, #7313, #7505, #7506, #7542, #7567, #7568 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #7319 `REL-L <- (CLEAR-G<=9, ERECTED<=1, LENGTH<=20) [RHS<=0]` | #7302, #7309, #7385, #7402, #7464, #7534, #7582, #7602, #7619, #7654, #7659, #7668 | condizione ridondante × 12 |
| RHS=REL-L, soglia 0 | #7416 `REL-L <- (CLEAR-G<=9, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #7605 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #7681 `TYPE <- (ERECTED<=6, LOCATION<=9) [RHS<=8]` | #7698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #7683 `TYPE <- (T-OR-D<=9) [RHS<=8]` | #7686, #7699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #7690 `TYPE <- (ERECTED<=9, ID<=2, LOCATION<=9) [RHS<=8]` | #7697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #7694 `TYPE <- (CLEAR-G<=9, ID<=1, LOCATION<=2) [RHS<=8]` | #7691 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #7693 `TYPE <- (ID<=2, LOCATION<=0, PURPOSE<=6) [RHS<=8]` | #7695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7721 `TYPE <- (ERECTED<=9, LENGTH<=70, RIVER<=9) [RHS<=7]` | #7700, #7712, #7734, #7739, #7748, #7770, #7789, #7790, #7792, #7793, #7842, #7872, #7874, #7877, #7878, #7881, #7891, #7893, #7897 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7704 `TYPE <- (ID<=1, LENGTH<=90, LOCATION<=9, REL-L<=0) [RHS<=7]` | #7701, #7758, #7780, #7841 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7890 `TYPE <- (LENGTH<=20, MATERIAL<=2, RIVER<=9, SPAN<=5) [RHS<=7]` | #7702, #7703, #7859, #7860 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #7705 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #7707, #7761, #7774, #7819, #7884 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7826 `TYPE <- (LANES<=0.9, LENGTH<=70, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #7706, #7736, #7754, #7762, #7768, #7777, #7786, #7798, #7820, #7836, #7862, #7869, #7870, #7888, #7899 | condizione ridondante × 8; sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7708 `TYPE <- (ID<=1, LENGTH<=90, RIVER<=9, SPAN<=5) [RHS<=7]` | #7725, #7733, #7742, #7755, #7781, #7788, #7813, #7837, #7843, #7846, #7847, #7850, #7858, #7867, #7889, #7904, #7905 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 8 |
| RHS=TYPE, soglia 7 | #7715 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=0) [RHS<=7]` | #7726, #7727, #7729, #7738, #7745, #7805, #7823, #7827, #7832 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 7 | #7716 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=2) [RHS<=7]` | #7767 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7722 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=9, SPAN<=3) [RHS<=7]` | #7723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7724 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=8, RIVER<=9) [RHS<=7]` | #7818, #7896 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7747 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=7]` | #7728, #7822 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7857 `TYPE <- (ID<=1, LENGTH<=20, MATERIAL<=2) [RHS<=7]` | #7741, #7772, #7801, #7816, #7879 | condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #7746 `TYPE <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #7756, #7763, #7766, #7776, #7778, #7791, #7810, #7815, #7821, #7828, #7829, #7830, #7863, #7866, #7868 | condizione ridondante × 15 |
| RHS=TYPE, soglia 7 | #7769 `TYPE <- (ERECTED<=7, LOCATION<=1, REL-L<=0, SPAN<=5) [RHS<=7]` | #7749, #7771, #7782, #7840 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7750 `TYPE <- (CLEAR-G<=9, LENGTH<=40, REL-L<=0, RIVER<=9) [RHS<=7]` | #7751, #7809, #7824, #7838, #7873, #7882 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #7817 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=4, PURPOSE<=6) [RHS<=7]` | #7759, #7800 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7765 `TYPE <- (ERECTED<=9, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=7]` | #7855, #7885, #7903 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #7775 `TYPE <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, RIVER<=9) [RHS<=7]` | #7861 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7794 `TYPE <- (CLEAR-G<=9, LENGTH<=20, RIVER<=9, SPAN<=5) [RHS<=7]` | #7900 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7831 `TYPE <- (LENGTH<=90, PURPOSE<=6, REL-L<=0, RIVER<=9, SPAN<=5) [RHS<=7]` | #7799, #7875 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7883 `TYPE <- (ERECTED<=6, LANES<=0.9, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #7804 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7806 `TYPE <- (CLEAR-G<=9, LENGTH<=90, PURPOSE<=6, RIVER<=9, SPAN<=5) [RHS<=7]` | #7811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7807 `TYPE <- (LENGTH<=20, MATERIAL<=2, RIVER<=1) [RHS<=7]` | #7825 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7808 `TYPE <- (LENGTH<=0, MATERIAL<=2, RIVER<=9) [RHS<=7]` | #7839, #7908 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7833 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=7]` | #7856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7834 `TYPE <- (LENGTH<=90, LOCATION<=9, MATERIAL<=4, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #7876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8000 `TYPE <- (ID<=1, LENGTH<=70, LOCATION<=4, MATERIAL<=4) [RHS<=6]` | #7910, #7937, #7939, #8008, #8028, #8061, #8077, #8108, #8142, #8161, #8193, #8212, #8217 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #8037 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, REL-L<=1, RIVER<=1) [RHS<=6]` | #7911, #7931, #8062, #8070, #8073, #8105, #8174, #8202 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7980 `TYPE <- (LENGTH<=0, LOCATION<=0) [RHS<=6]` | #7912, #7932, #7965, #7990, #8018, #8069, #8085, #8092, #8124, #8131, #8135, #8136, #8194, #8208 | condizione ridondante × 14 |
| RHS=TYPE, soglia 6 | #8007 `TYPE <- (ID<=1, LENGTH<=0, MATERIAL<=2) [RHS<=6]` | #7914, #7918, #7934, #7935, #7938, #7940, #7968, #7979, #8001, #8027, #8046, #8065, #8079, #8099, #8119, #8166, #8190, #8218 | condizione ridondante × 18 |
| RHS=TYPE, soglia 6 | #8068 `TYPE <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=6]` | #7915, #7924, #7948, #7964, #7976, #7989, #7999, #8083, #8091, #8148, #8164, #8195 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7916 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=4, PURPOSE<=6, T-OR-D<=9) [RHS<=6]` | #8201 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #7982 `TYPE <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=2, PURPOSE<=6) [RHS<=6]` | #7917, #8140, #8206 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7919 `TYPE <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=2) [RHS<=6]` | #8066, #8152 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #7920 `TYPE <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=3) [RHS<=6]` | #7947, #8098, #8141, #8150, #8151, #8207 | condizione ridondante × 6 |
| RHS=TYPE, soglia 6 | #7927 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=3, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #8100 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7928 `TYPE <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=6]` | #7949, #7953, #7991, #8013, #8199 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7930 `TYPE <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=6]` | #7963 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #7975 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #7936, #7941, #7943, #7985, #7987, #8019, #8024, #8039, #8122, #8128, #8144, #8159, #8160, #8165, #8167, #8203, #8205 | condizione ridondante × 17 |
| RHS=TYPE, soglia 6 | #8056 `TYPE <- (ERECTED<=9, LENGTH<=70, LOCATION<=6, T-OR-D<=9) [RHS<=6]` | #7944, #7966, #7967, #7972, #7973, #8044, #8058, #8113, #8114, #8121, #8129, #8156, #8157, #8158, #8169, #8187, #8188 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #7945 `TYPE <- (ID<=1, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #7971, #7997, #8004, #8023, #8042, #8049, #8078, #8086, #8116, #8146, #8175, #8214 | condizione ridondante × 12 |
| RHS=TYPE, soglia 6 | #7946 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=9) [RHS<=6]` | #8154 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8145 `TYPE <- (ID<=1, LOCATION<=0, SPAN<=9) [RHS<=6]` | #7969, #7996, #8002, #8009, #8040, #8047, #8071, #8080, #8104, #8171, #8210 | condizione ridondante × 11 |
| RHS=TYPE, soglia 6 | #8090 `TYPE <- (LENGTH<=60, LOCATION<=2, MATERIAL<=4) [RHS<=6]` | #7970, #7984, #7988, #8192, #8196, #8216 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7977 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #8139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8138 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=3, REL-L<=1, SPAN<=3) [RHS<=6]` | #7992 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8033 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, T-OR-D<=9) [RHS<=6]` | #8134, #8163 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #8215 `TYPE <- (ID<=1, LENGTH<=20, LOCATION<=1) [RHS<=6]` | #8041, #8048, #8072, #8096, #8118, #8155, #8186 | condizione ridondante × 7 |
| RHS=TYPE, soglia 6 | #8053 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, REL-L<=1, SPAN<=5) [RHS<=6]` | #8137, #8168 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #8102 `TYPE <- (LENGTH<=70, LOCATION<=2, MATERIAL<=4, SPAN<=5) [RHS<=6]` | #8170, #8219 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #8260 `TYPE <- (ID<=1, LENGTH<=90, LOCATION<=2, MATERIAL<=2) [RHS<=5]` | #8220, #8235, #8236, #8237, #8244, #8251, #8261, #8284, #8295, #8309, #8312, #8316, #8318, #8321, #8333 | condizione ridondante × 15 |
| RHS=TYPE, soglia 5 | #8221 `TYPE <- (ERECTED<=6, ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #8222, #8320 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 5 | #8289 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, LOCATION<=4, REL-L<=1) [RHS<=5]` | #8224, #8246, #8275, #8281, #8311 | condizione ridondante × 5 |
| RHS=TYPE, soglia 5 | #8265 `TYPE <- (LANES<=0.9, LENGTH<=90, LOCATION<=4, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #8225, #8232, #8238, #8241, #8242, #8243, #8259, #8264, #8266, #8267, #8270, #8271, #8282, #8293, #8294, #8307, #8315, #8327, #8328 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 5 | #8258 `TYPE <- (LANES<=0.9, LENGTH<=70, LOCATION<=1, MATERIAL<=2) [RHS<=5]` | #8231, #8248, #8279, #8287, #8301, #8302, #8314 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8250 `TYPE <- (LENGTH<=70, LOCATION<=4, PURPOSE<=6, REL-L<=0, RIVER<=9, SPAN<=5) [RHS<=5]` | #8272, #8273, #8283 | condizione ridondante × 3 |
| RHS=TYPE, soglia 5 | #8262 `TYPE <- (ERECTED<=0, REL-L<=0, RIVER<=1, T-OR-D<=9) [RHS<=5]` | #8256, #8332 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #8278 `TYPE <- (CLEAR-G<=9, ID<=1, LOCATION<=0, MATERIAL<=2, T-OR-D<=9) [RHS<=5]` | #8288, #8308, #8313, #8317, #8319, #8325, #8331 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #8297 `TYPE <- (CLEAR-G<=9, LENGTH<=40, LOCATION<=9, PURPOSE<=6, REL-L<=1, RIVER<=9, SPAN<=5) [RHS<=5]` | #8298, #8299 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 4 | #8340 `TYPE <- (ID<=1, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #8334, #8335, #8336, #8338, #8339, #8343 | condizione ridondante × 6 |
| RHS=TYPE, soglia 0 | #8412 `TYPE <- (ID<=2, LANES<=0.9, LENGTH<=80, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=0]` | #8344, #8357, #8435, #8436, #8492, #8493, #8543, #8546, #8576, #8624, #8636, #8740, #8792, #8895 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 0 | #8623 `TYPE <- (LENGTH<=0, LOCATION<=0, SPAN<=5) [RHS<=0]` | #8348, #8351, #8354, #8367, #8377, #8378, #8390, #8391, #8392, #8409, #8411, #8413, #8421, #8443, #8451, #8458, #8478, #8479, #8483, #8485, #8501, #8508, #8521, #8523, #8525, #8526, #8532, #8536, #8538, #8541, #8542, #8544, #8545, #8547, #8548, #8549, #8550, #8551, #8561, #8571, #8575, #8577, #8579, #8585, #8589, #8590, #8635, #8650, #8656, #8676, #8678, #8679, #8680, #8692, #8693, #8696, #8697, #8699, #8722, #8723, #8726, #8727, #8731, #8732, #8733, #8737, #8739, #8761, #8786, #8787, #8793, #8794, #8798, #8811, #8812, #8813, #8828, #8829, #8831, #8835, #8836, #8838, #8843, #8849, #8856, #8859, #8861, #8864, #8865, #8866, #8867, #8868, #8869, #8872, #8873, #8874, #8896, #8898, #8906, #8907, #8908, #8915, #8928, #8929, #8930, #8932, #8936, #8943, #8944, #8945, #8946, #8947, #8950, #8956, #8957 | condizione ridondante × 114; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8562 `TYPE <- (LANES<=0.9, LENGTH<=0, MATERIAL<=4, REL-L<=0, SPAN<=5) [RHS<=0]` | #8350, #8481, #8482, #8499, #8632, #8633, #8830, #8863 | condizione ridondante × 8 |
| RHS=TYPE, soglia 0 | #8353 `TYPE <- (ERECTED<=9, ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #8356, #8410, #8419, #8447, #8877 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #8368 `TYPE <- (LANES<=0.9, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #8361, #8362, #8417, #8422, #8494, #8537, #8595, #8596, #8597, #8629, #8630, #8671, #8675, #8764, #8765, #8766, #8767, #8796, #8797, #8800, #8826, #8833, #8844, #8845, #8886 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #8734 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, LOCATION<=3, REL-L<=1) [RHS<=0]` | #8374, #8375, #8472, #8625, #8646, #8683, #8684, #8730, #8735, #8736, #8824, #8901 | condizione ridondante × 9; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8376 `TYPE <- (CLEAR-G<=9, LENGTH<=0, LOCATION<=8, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8480, #8560, #8690, #8691, #8823, #8837, #8935 | condizione ridondante × 7 |
| RHS=TYPE, soglia 0 | #8496 `TYPE <- (LENGTH<=20, LOCATION<=6, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #8397, #8402, #8404, #8405, #8446, #8484, #8592, #8593, #8695, #8748, #8802, #8847, #8857, #8933, #8934 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8681 `TYPE <- (LENGTH<=70, LOCATION<=0, REL-L<=0) [RHS<=0]` | #8400, #8401, #8427, #8495, #8497, #8504, #8505, #8506, #8513, #8514, #8578, #8594, #8615, #8682, #8694, #8711, #8747, #8801, #8803, #8804, #8820, #8846, #8888, #8902, #8914 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #8520 `TYPE <- (CLEAR-G<=9, LENGTH<=0, LOCATION<=9, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #8408, #8522, #8776, #8777, #8778, #8814, #8815 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8534 `TYPE <- (ERECTED<=1, LOCATION<=1, REL-L<=0, SPAN<=9, T-OR-D<=9) [RHS<=0]` | #8487 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #8498 `TYPE <- (CLEAR-G<=9, LENGTH<=0, LOCATION<=2, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #8795, #8875 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8515 `TYPE <- (LANES<=0.9, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #8832, #8887, #8905 | condizione ridondante × 3 |
| RHS=TYPE, soglia 0 | #8583 `TYPE <- (ERECTED<=0, LOCATION<=2, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #8533, #8839 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #8657 `TYPE <- (LENGTH<=20, LOCATION<=3, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #8685, #8799, #8860 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 2392 | `PURPOSE <- (RIVER<=9) [RHS<=8]` | 193 |
| 2394 | `PURPOSE <- (TYPE<=9) [RHS<=8]` | 396 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 45.45%; il minimo è 45.45%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 8961 a 7414 regole riduce il termine quadratico di circa **1.5 volte** ((8961/7414)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 7036 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_42_5/soglia_9/rfd_potate_bridges_42_5_soglia_9.csv`
