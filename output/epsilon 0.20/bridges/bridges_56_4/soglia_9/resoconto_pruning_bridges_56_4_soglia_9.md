# Potatura semantica delle RFD — bridges_56_4, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_bridges.csv`
- Dataset: `bridges_56_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 8961 |
| RFD dopo il pruning | 6925 |
| RFD rimosse | 2036 |
| Riduzione | 22.7% |
| Gruppi (RHS, soglia RHS) | 47 |
| Cluster totali | 6925 |
| Cluster con più di una RFD | 393 |
| Cluster da una sola RFD | 6532 |
| RFD con donor set vuoto (non fuse) | 6343 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.67x |

## Lettura del risultato

La riduzione è 22.7% (2036 regole su 8961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 393 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=MATERIAL, soglia RHS=3. Cluster di 2 regole; rappresentante scelta: #5333 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=6, SPAN<=3) [RHS<=3]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 5247 | `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=6, RIVER<=9, SPAN<=5) [RHS<=3]` | 5 | 10 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 5333 | `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=6, SPAN<=3) [RHS<=3]` | 4 | 10 | 0.0000 | 0.0000 | **rappresentante** |

La regola #5247 ha 5 attributi LHS contro 4 di #5333, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=TYPE, soglia RHS=6. Cluster di 12 regole; rappresentante scelta: #7920 `TYPE <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=3) [RHS<=6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 7919 | `TYPE <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=2) [RHS<=6]` | 3 | 5 | 2.2000 | 0.2000 | sbilanciata (somma distanze 2.2000 contro 0.2000) |
| 7920 | `TYPE <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=3) [RHS<=6]` | 3 | 5 | 0.2000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #7920 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #7919 (2.2000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 9 | #1190 `LOCATION <- (LANES<=0.9, LENGTH<=40, RIVER<=9, TYPE<=6) [RHS<=9]` | #1187 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 9 | #1191 `LOCATION <- (ERECTED<=1, LANES<=0.9, MATERIAL<=4, REL-L<=0, RIVER<=1) [RHS<=9]` | #1188 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #1204 `LOCATION <- (CLEAR-G<=9, ID<=2, LENGTH<=50, PURPOSE<=6, SPAN<=3, T-OR-D<=9, TYPE<=6) [RHS<=8]` | #1252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #1209 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=8]` | #1205, #1248 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #1262 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=8]` | #1212, #1249 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 8 | #1237 `LOCATION <- (LANES<=0.9, LENGTH<=50, RIVER<=9, TYPE<=5) [RHS<=8]` | #1232, #1235, #1263 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #1341 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, REL-L<=0, SPAN<=5) [RHS<=7]` | #1266, #1295, #1303, #1373, #1374, #1398, #1406, #1419, #1432, #1442, #1465 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1271 `LOCATION <- (LANES<=0.9, LENGTH<=40, RIVER<=1, T-OR-D<=9) [RHS<=7]` | #1336, #1377, #1386, #1429, #1466 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 7 | #1272 `LOCATION <- (LANES<=0.9, LENGTH<=20, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #1293, #1294 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #1468 `LOCATION <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=40, PURPOSE<=6) [RHS<=7]` | #1278, #1309, #1434, #1445, #1452, #1458 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 7 | #1279 `LOCATION <- (CLEAR-G<=9, ID<=2, LENGTH<=40, PURPOSE<=6, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=7]` | #1366, #1440 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #1342 `LOCATION <- (CLEAR-G<=9, LENGTH<=10, REL-L<=0, TYPE<=6) [RHS<=7]` | #1281, #1283, #1284, #1356, #1416, #1417, #1418, #1422, #1449, #1450, #1453, #1459, #1479 | condizione ridondante × 13 |
| RHS=LOCATION, soglia 7 | #1478 `LOCATION <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=40, PURPOSE<=6, TYPE<=4) [RHS<=7]` | #1282, #1296, #1297, #1421, #1454, #1455 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 7 | #1362 `LOCATION <- (CLEAR-G<=9, ID<=1, LENGTH<=30, PURPOSE<=6, TYPE<=5) [RHS<=7]` | #1298, #1322, #1435 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #1344 `LOCATION <- (LANES<=0.9, LENGTH<=50, REL-L<=1, RIVER<=1) [RHS<=7]` | #1333, #1359, #1380, #1390, #1430, #1476 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1357 `LOCATION <- (LENGTH<=20, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=7]` | #1437 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #1512 `LOCATION <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=60, REL-L<=0, SPAN<=5) [RHS<=6]` | #1499, #1501, #1622, #1689, #1710, #1764 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #1553 `LOCATION <- (CLEAR-G<=9, LENGTH<=30, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=6]` | #1500, #1621, #1666, #1667, #1688, #1696, #1705, #1711, #1734, #1735 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 6 | #1595 `LOCATION <- (ERECTED<=1, ID<=1, LANES<=0.9, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=6]` | #1725 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1828 `LOCATION <- (CLEAR-G<=9, LENGTH<=10, REL-L<=0, TYPE<=5) [RHS<=5]` | #1789, #1792, #1879, #1880, #1882, #1928, #1929 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 5 | #1818 `LOCATION <- (CLEAR-G<=9, LENGTH<=20, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=5]` | #1795, #1843, #1893 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1820 `LOCATION <- (CLEAR-G<=9, ID<=1, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=5]` | #1835, #1840, #1842, #1877, #1889 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=LOCATION, soglia 4 | #2000 `LOCATION <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=70, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=4]` | #1975, #2001 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #2128 `LOCATION <- (CLEAR-G<=9, LENGTH<=0, REL-L<=0, TYPE<=5) [RHS<=3]` | #2085, #2108, #2147, #2164 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 3 | #2106 `LOCATION <- (CLEAR-G<=9, ID<=1, LENGTH<=0, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #2156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #2117 `LOCATION <- (CLEAR-G<=9, LENGTH<=0, REL-L<=0, SPAN<=5, TYPE<=6) [RHS<=3]` | #2123, #2126 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 2 | #2242 `LOCATION <- (CLEAR-G<=9, ID<=1, LENGTH<=0, PURPOSE<=6, REL-L<=0) [RHS<=2]` | #2200, #2220, #2253, #2255, #2278, #2297 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 8 | #2393 `PURPOSE <- (T-OR-D<=9) [RHS<=8]` | #2394, #2397, #2398, #2399, #2401, #2402 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 7 | #2403 `PURPOSE <- (ERECTED<=6, REL-L<=0, RIVER<=9, SPAN<=5) [RHS<=7]` | #2404, #2517, #2541 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2405 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #2415, #2420, #2436, #2504 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2509 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #2406, #2407, #2417, #2443, #2448, #2474, #2485, #2491 | condizione ridondante × 8 |
| RHS=PURPOSE, soglia 7 | #2408 `PURPOSE <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=90, TYPE<=5) [RHS<=7]` | #2543 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2409 `PURPOSE <- (ERECTED<=0, ID<=1) [RHS<=7]` | #2429, #2451, #2462, #2522 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #2546 `PURPOSE <- (ERECTED<=6, RIVER<=9, SPAN<=3) [RHS<=7]` | #2410, #2440, #2442, #2465, #2495, #2496, #2534 | condizione ridondante × 7 |
| RHS=PURPOSE, soglia 7 | #2412 `PURPOSE <- (ERECTED<=3, LENGTH<=90, SPAN<=5) [RHS<=7]` | #2433, #2439, #2518 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2413 `PURPOSE <- (ERECTED<=6, LENGTH<=40, SPAN<=5) [RHS<=7]` | #2434, #2482 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2414 `PURPOSE <- (ERECTED<=6, LENGTH<=90, SPAN<=3) [RHS<=7]` | #2515 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2416 `PURPOSE <- (LENGTH<=90, LOCATION<=1, TYPE<=4) [RHS<=7]` | #2421, #2432 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2418 `PURPOSE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=0) [RHS<=7]` | #2431, #2444, #2445 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2423 `PURPOSE <- (ERECTED<=3, LOCATION<=7, MATERIAL<=4) [RHS<=7]` | #2424, #2427, #2428 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2426 `PURPOSE <- (ERECTED<=3, ID<=1, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #2475, #2476, #2477, #2489 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2550 `PURPOSE <- (ERECTED<=1, LENGTH<=90) [RHS<=7]` | #2437, #2529, #2551 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2478 `PURPOSE <- (ERECTED<=9, ID<=1, LENGTH<=90, TYPE<=3) [RHS<=7]` | #2438, #2471, #2544 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2441 `PURPOSE <- (ERECTED<=9, RIVER<=9, SPAN<=9, TYPE<=5) [RHS<=7]` | #2455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2446 `PURPOSE <- (LENGTH<=20, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #2547 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2449 `PURPOSE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #2453 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2545 `PURPOSE <- (ERECTED<=4, RIVER<=9, SPAN<=5) [RHS<=7]` | #2454, #2456, #2497, #2525, #2526 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 7 | #2493 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, LOCATION<=9) [RHS<=7]` | #2459, #2487, #2505 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #2467 `PURPOSE <- (CLEAR-G<=9, ERECTED<=2, RIVER<=9) [RHS<=7]` | #2460, #2492 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #2463 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #2481, #2539 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #2464 `PURPOSE <- (ERECTED<=4, RIVER<=9, T-OR-D<=9, TYPE<=5) [RHS<=7]` | #2528 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2468 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, ID<=1, LOCATION<=9) [RHS<=7]` | #2480, #2500, #2501, #2521 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 7 | #2531 `PURPOSE <- (LENGTH<=40, REL-L<=0, TYPE<=5) [RHS<=7]` | #2483, #2533 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2484 `PURPOSE <- (LENGTH<=20, LOCATION<=0) [RHS<=7]` | #2488, #2523 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2506 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #2486 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2508 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=4) [RHS<=7]` | #2502 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2532 `PURPOSE <- (LENGTH<=40, REL-L<=1, TYPE<=4) [RHS<=7]` | #2503 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #2572 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=2, MATERIAL<=4, TYPE<=7) [RHS<=6]` | #2561, #2562, #2573, #2575, #2576, #2578, #2579, #2581, #2583, #2584, #2587 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 6 | #2582 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=2, T-OR-D<=9, TYPE<=6) [RHS<=6]` | #2577 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 4 | #2592 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #2593, #2613, #2617, #2618 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #2602 `PURPOSE <- (ERECTED<=1, ID<=1, LOCATION<=4, MATERIAL<=4, TYPE<=7) [RHS<=4]` | #2615, #2619 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 4 | #2611 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, T-OR-D<=9, TYPE<=6) [RHS<=4]` | #2608, #2609 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #2692 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=0) [RHS<=0]` | #2626, #2720, #2721, #2769, #2805, #2806, #2809, #2827, #2846, #2847, #2898, #2926, #2997, #3078, #3123, #3125 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2630 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=4) [RHS<=0]` | #2817 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2637 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, LOCATION<=3, RIVER<=9) [RHS<=0]` | #2654, #2975 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #3034 `PURPOSE <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, REL-L<=1) [RHS<=0]` | #2638, #2733, #2734, #2927, #3062, #3075, #3076, #3107, #3110 | condizione ridondante × 9 |
| RHS=PURPOSE, soglia 0 | #2639 `PURPOSE <- (LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=0]` | #2649, #2728, #2771, #2832, #2944, #2951, #2973, #2974, #3032, #3035, #3071 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #3015 `PURPOSE <- (ERECTED<=3, LOCATION<=1, MATERIAL<=4, SPAN<=9, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #2642, #2712, #2716, #2717, #2776, #2777, #2920, #2921, #2922, #3016, #3097, #3098, #3100 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #3017 `PURPOSE <- (ERECTED<=6, LOCATION<=1, MATERIAL<=4, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #2643, #2778 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #3135 `PURPOSE <- (ERECTED<=0, LENGTH<=90) [RHS<=0]` | #2650 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2655 `PURPOSE <- (ERECTED<=0, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #2659, #2661, #2662, #2679, #2681, #2889, #2890, #2925, #2994, #3020, #3021, #3039, #3041, #3044, #3086, #3122, #3127, #3128 | condizione ridondante × 18 |
| RHS=PURPOSE, soglia 0 | #2954 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, LOCATION<=4, REL-L<=1) [RHS<=0]` | #2676, #2763, #2831, #2917, #3091 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=PURPOSE, soglia 0 | #2683 `PURPOSE <- (ID<=1, LOCATION<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #2754 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2903 `PURPOSE <- (ERECTED<=9, ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #2709, #2713, #2904, #3089, #3099 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #3101 `PURPOSE <- (ERECTED<=9, ID<=1, LOCATION<=3, MATERIAL<=2, SPAN<=5, TYPE<=7) [RHS<=0]` | #2718, #2840, #2923 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #2759 `PURPOSE <- (ERECTED<=0, LANES<=0.9, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2724, #2747, #2940, #2941, #3023, #3024, #3114 | condizione ridondante × 7 |
| RHS=PURPOSE, soglia 0 | #2742 `PURPOSE <- (LANES<=0.9, LENGTH<=20, REL-L<=0, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #2746, #2764, #2912, #3092 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #2788 `PURPOSE <- (ID<=1, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #2751, #2752, #2785, #2804, #2810, #2913, #3069 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #2772 `PURPOSE <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, MATERIAL<=4) [RHS<=0]` | #2783, #2928, #3063, #3111, #3144 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #3011 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, SPAN<=9, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #2775 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #3018 `PURPOSE <- (ERECTED<=9, LOCATION<=1, MATERIAL<=2, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #2779 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2919 `PURPOSE <- (LANES<=0.9, LOCATION<=0, MATERIAL<=4) [RHS<=0]` | #2801, #2946, #3033, #3112 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #2807 `PURPOSE <- (ID<=1, LENGTH<=90, LOCATION<=1, MATERIAL<=2) [RHS<=0]` | #2818, #2819, #2915, #2929, #2943, #3077, #3084, #3118, #3119, #3124 | condizione ridondante × 10 |
| RHS=PURPOSE, soglia 0 | #3106 `PURPOSE <- (ERECTED<=0, ID<=1, LOCATION<=9, REL-L<=0) [RHS<=0]` | #2879, #2887, #3130, #3131, #3134 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 0 | #2942 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #2884, #2914, #3052, #3132, #3133 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 0 | #2996 `PURPOSE <- (ERECTED<=9, LOCATION<=1, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #2906, #3014, #3120 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #3025 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, SPAN<=5, TYPE<=7) [RHS<=0]` | #3079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #3143 `PURPOSE <- (LANES<=0.9, LENGTH<=90, LOCATION<=3, TYPE<=4) [RHS<=0]` | #3028, #3080 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #3036 `PURPOSE <- (ERECTED<=0, LANES<=0.9, REL-L<=0, TYPE<=5) [RHS<=0]` | #3074 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #3113 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, LOCATION<=3) [RHS<=0]` | #3142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 90 | #3147 `LENGTH <- (ERECTED<=4, LOCATION<=0, T-OR-D<=9) [RHS<=90]` | #3146 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 50 | #3198 `LENGTH <- (ID<=1, LOCATION<=0, PURPOSE<=7, REL-L<=0, TYPE<=5) [RHS<=50]` | #3192, #3194, #3195, #3196, #3203, #3204 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 50 | #3208 `LENGTH <- (CLEAR-G<=9, ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=50]` | #3197, #3199, #3206, #3207 | condizione ridondante × 4 |
| RHS=LENGTH, soglia 0 | #3300 `LENGTH <- (ERECTED<=9, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #3328, #3353 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LENGTH, soglia 0 | #3362 `LENGTH <- (CLEAR-G<=9, ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0, T-OR-D<=9, TYPE<=4) [RHS<=0]` | #3308, #3366, #3367 | condizione ridondante × 3 |
| RHS=LENGTH, soglia 0 | #3396 `LENGTH <- (CLEAR-G<=9, ERECTED<=4, LOCATION<=0, T-OR-D<=9) [RHS<=0]` | #3422 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3615 `LANES <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #3432, #3434, #3444, #3445, #3446, #3453, #3463, #3464, #3476, #3494, #3495, #3496, #3497, #3498, #3520, #3521, #3522, #3524, #3538, #3539, #3545, #3576, #3577, #3579, #3597, #3614, #3623, #3635, #3646, #3647, #3648, #3657, #3674, #3675, #3697, #3719, #3721, #3723, #3726, #3728, #3730, #3754, #3755, #3774, #3776, #3779, #3780, #3781, #3782, #3783, #3787, #3788, #3792, #3829, #3833, #3835, #3850, #3868, #3870, #3873, #3875, #3877, #3891, #3893, #3897, #3899, #3901, #3903, #3905, #3915, #3928, #3929, #3930, #3940, #3941, #3946, #3948, #3950, #3952, #3954, #3955, #3958, #3960, #3962, #3992, #3999, #4001, #4017, #4019, #4030, #4035, #4037, #4038, #4039, #4048, #4050, #4069, #4071, #4079, #4080, #4081, #4082, #4084, #4085, #4099, #4105, #4112, #4114 | condizione ridondante × 107; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3433 `LANES <- (CLEAR-G<=9, ERECTED<=9, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #3724, #3805 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3442 `LANES <- (CLEAR-G<=9, ERECTED<=1, REL-L<=1, RIVER<=1, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #3443, #3554, #3642, #3666, #3678, #3752 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3470 `LANES <- (CLEAR-G<=9, ERECTED<=5, LENGTH<=90, LOCATION<=9, TYPE<=4) [RHS<=0]` | #3454, #3471, #3472, #3504, #3505, #3515, #3516, #3549, #3550, #3633, #3645, #3970, #4073, #4074 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 0 | #3543 `LANES <- (ERECTED<=7, LENGTH<=30, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #3461, #3854 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #4003 `LANES <- (ERECTED<=7, ID<=1, LENGTH<=90, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #3483, #3682, #3923 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #3569 `LANES <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=2, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #3523, #3536, #3537, #3544, #3578, #3596, #3600, #3628, #3641, #3649, #3679, #3718, #3720, #3722, #3725, #3727, #3729, #3756, #3775, #3777, #3791, #3832, #3834, #3842, #3867, #3869, #3871, #3874, #3876, #3890, #3892, #3894, #3898, #3900, #3902, #3904, #3906, #3916, #3933, #3938, #3939, #3945, #3947, #3949, #3951, #3953, #3956, #3959, #3961, #3963, #3998, #4000, #4002, #4018, #4024, #4047, #4049, #4070, #4098, #4100, #4106, #4113 | condizione ridondante × 57; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 0 | #3542 `LANES <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=90, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #3658, #3912, #3975 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #3546 `LANES <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LOCATION<=9, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #3810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #4092 `LANES <- (ERECTED<=9, LOCATION<=0, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #3656 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3701 `LANES <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=70, LOCATION<=9) [RHS<=0]` | #3927, #4091 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4122 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #4121, #4162, #4209, #4210, #4255, #4259, #4299, #4383, #4417, #4491, #4637, #4638, #4643, #4651, #4679 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4123 `CLEAR-G <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #4126, #4509, #4510 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4125 `CLEAR-G <- (LENGTH<=90, LOCATION<=1, MATERIAL<=4, TYPE<=6) [RHS<=0]` | #4432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4450 `CLEAR-G <- (LENGTH<=10, LOCATION<=7, MATERIAL<=2) [RHS<=0]` | #4127, #4156, #4158, #4174, #4203, #4226, #4238, #4239, #4273, #4275, #4326, #4328, #4329, #4362, #4396, #4421, #4424, #4433, #4434, #4511, #4531, #4532, #4535, #4536, #4543, #4544, #4569, #4584, #4589, #4591, #4614, #4620, #4655, #4657, #4682 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4195 `CLEAR-G <- (ID<=1, LANES<=0.9, LOCATION<=0) [RHS<=0]` | #4141, #4236, #4318, #4324, #4382, #4496, #4497, #4550, #4676, #4704 | condizione ridondante × 10 |
| RHS=CLEAR-G, soglia 0 | #4439 `CLEAR-G <- (ERECTED<=7, LENGTH<=30, TYPE<=6) [RHS<=0]` | #4144, #4196, #4212, #4235, #4290, #4448, #4465, #4478, #4646, #4706, #4707 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4274 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #4157, #4165, #4182, #4202, #4395, #4422, #4592, #4656 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4249 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #4163, #4265, #4322, #4358, #4602, #4658, #4677 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #4351 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #4171, #4466, #4480, #4609, #4654 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4475 `CLEAR-G <- (ID<=1, LOCATION<=0, TYPE<=3) [RHS<=0]` | #4185, #4192, #4710 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #4197 `CLEAR-G <- (ERECTED<=3, ID<=1, LANES<=0.9, LOCATION<=1) [RHS<=0]` | #4266, #4541, #4580, #4594 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #4374 `CLEAR-G <- (ID<=1, LANES<=0.9, LOCATION<=1, TYPE<=4) [RHS<=0]` | #4206, #4464 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4385 `CLEAR-G <- (LOCATION<=0, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #4229, #4437 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4410 `CLEAR-G <- (LENGTH<=70, LOCATION<=1, REL-L<=0) [RHS<=0]` | #4230, #4363, #4364, #4411, #4420, #4425, #4431, #4452, #4453, #4574, #4585, #4590, #4659, #4691 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4263 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #4277, #4321, #4375, #4397, #4492, #4650, #4652, #4680, #4683 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #4387 `CLEAR-G <- (ID<=1, LENGTH<=70, LOCATION<=7, REL-L<=0) [RHS<=0]` | #4276, #4291, #4330, #4534, #4708 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #4593 `CLEAR-G <- (ERECTED<=3, LANES<=0.9, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #4316, #4338, #4414 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #4331 `CLEAR-G <- (LANES<=0.9, LOCATION<=1, MATERIAL<=4, REL-L<=9, TYPE<=5) [RHS<=0]` | #4675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4507 `CLEAR-G <- (LANES<=0.9, LOCATION<=1, REL-L<=9, SPAN<=5, TYPE<=4) [RHS<=0]` | #4508 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4601 `CLEAR-G <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=4, T-OR-D<=9) [RHS<=0]` | #4662 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4999 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=2, SPAN<=5) [RHS<=0]` | #4725, #4774, #4775, #4776, #4789, #4809, #4878, #4879, #4880, #4882, #4892, #4893, #4895, #4916, #4917, #4937, #4938, #4950, #4983, #4984, #5027, #5029, #5044, #5045, #5054, #5055, #5057, #5063, #5068, #5069, #5071, #5073, #5083, #5097, #5098, #5099, #5104, #5119, #5129, #5165, #5173, #5174, #5176, #5186 | condizione ridondante × 39; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #4726 `T-OR-D <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #4962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4738 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #4727, #4816, #4902, #5010, #5161, #5196 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4971 `T-OR-D <- (ERECTED<=2, LOCATION<=3, REL-L<=9, TYPE<=5) [RHS<=0]` | #4728, #4734, #4750, #4751, #4752, #4769, #4777, #4781, #4857, #4859, #4904, #4919, #5095 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4730 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=9, SPAN<=5) [RHS<=0]` | #4760, #4766, #4779, #4804, #4849, #4866, #5074 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4731 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=9) [RHS<=0]` | #5187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4784 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #4737, #4773, #4935, #4936, #5040 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #4739 `T-OR-D <- (LENGTH<=0, LOCATION<=9, TYPE<=5) [RHS<=0]` | #4740, #4872, #4903, #4927, #4957, #4973, #5065, #5111, #5156, #5162 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4741 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=4, PURPOSE<=6, REL-L<=9, TYPE<=5) [RHS<=0]` | #4839, #5014, #5113 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4742 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=9, PURPOSE<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #4743, #4756, #4840, #4897, #4992, #5015, #5114 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4745 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=7) [RHS<=0]` | #4772, #4810, #4826, #4886, #4894, #5009, #5157, #5189, #5190 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4827 `T-OR-D <- (ERECTED<=9, LENGTH<=90, LOCATION<=9, TYPE<=5) [RHS<=0]` | #4747, #4828, #4848, #4961, #5034, #5059, #5078, #5087, #5191 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #5048 `T-OR-D <- (ERECTED<=1, LANES<=0.9, SPAN<=5, TYPE<=4) [RHS<=0]` | #4755 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4757 `T-OR-D <- (ID<=1, LANES<=0.9, PURPOSE<=6, REL-L<=1, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=0]` | #5051 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4948 `T-OR-D <- (LANES<=0.9, LENGTH<=90, RIVER<=1, TYPE<=5) [RHS<=0]` | #4762, #4768, #4833, #4943, #4949, #4959, #5066, #5081, #5194 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4765 `T-OR-D <- (CLEAR-G<=9, LENGTH<=40, LOCATION<=9, TYPE<=5) [RHS<=0]` | #5148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5195 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=4, TYPE<=5) [RHS<=0]` | #4767, #4806, #5082 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4934 `T-OR-D <- (LANES<=0.9, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #4780, #4901, #5001, #5053, #5175 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #4782 `T-OR-D <- (CLEAR-G<=9, ERECTED<=2, LOCATION<=7, REL-L<=9, TYPE<=4) [RHS<=0]` | #4817, #4836, #4888, #4906, #4974, #4990, #5085 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4790 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=0) [RHS<=0]` | #4911, #5181 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4791 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, RIVER<=9) [RHS<=0]` | #4843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4952 `T-OR-D <- (CLEAR-G<=9, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | #4798 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5093 `T-OR-D <- (ERECTED<=3, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #4803, #4814, #4815, #4820, #4883, #4978, #4997, #5008, #5060, #5094, #5168, #5170 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5052 `T-OR-D <- (ID<=1, LENGTH<=30, SPAN<=5) [RHS<=0]` | #4805, #4850, #4958, #5011 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #4858 `T-OR-D <- (ERECTED<=9, ID<=1, LOCATION<=3, PURPOSE<=5, REL-L<=1) [RHS<=0]` | #4835, #4899, #4918, #5041, #5105 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #5188 `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #4853, #5035, #5182 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4861 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=4, REL-L<=1, RIVER<=9, SPAN<=5) [RHS<=0]` | #5032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4867 `T-OR-D <- (LANES<=0.9, LOCATION<=0, REL-L<=1, SPAN<=9) [RHS<=0]` | #4993, #5021 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #5141 `T-OR-D <- (ERECTED<=1, ID<=1, LANES<=0.9, SPAN<=5, TYPE<=4) [RHS<=0]` | #4874 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4875 `T-OR-D <- (ERECTED<=0, ID<=1, LOCATION<=4) [RHS<=0]` | #4877, #5151, #5152 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4884 `T-OR-D <- (ERECTED<=9, ID<=1, REL-L<=0, RIVER<=9, SPAN<=5, TYPE<=4) [RHS<=0]` | #5028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5036 `T-OR-D <- (ERECTED<=3, LANES<=0.9, LOCATION<=9, SPAN<=5, TYPE<=4) [RHS<=0]` | #4885 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4898 `T-OR-D <- (ERECTED<=9, ID<=1, LANES<=0.9, PURPOSE<=6, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=0]` | #5139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5197 `T-OR-D <- (ERECTED<=2, LANES<=0.9, LOCATION<=4, REL-L<=1, TYPE<=5) [RHS<=0]` | #4945, #5072 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4969 `T-OR-D <- (ERECTED<=2, LOCATION<=4, REL-L<=1, TYPE<=5) [RHS<=0]` | #4946, #5007, #5130, #5198 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #5138 `T-OR-D <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=7, TYPE<=4) [RHS<=0]` | #4954 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4970 `T-OR-D <- (ERECTED<=2, LOCATION<=7, REL-L<=1, TYPE<=4) [RHS<=0]` | #4977, #5030, #5169 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #5020 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=7, TYPE<=5) [RHS<=0]` | #5004, #5109 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5088 `T-OR-D <- (ID<=1, LENGTH<=40, PURPOSE<=7, RIVER<=9) [RHS<=0]` | #5103, #5123 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #5092 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #5149 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5184 `T-OR-D <- (CLEAR-G<=9, LENGTH<=20, TYPE<=4) [RHS<=0]` | #5110 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #5202 `MATERIAL <- (T-OR-D<=9) [RHS<=5]` | #5203, #5206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #5214 `MATERIAL <- (CLEAR-G<=9, ID<=1, LOCATION<=2) [RHS<=5]` | #5211 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5220 `MATERIAL <- (ERECTED<=9, LENGTH<=20, SPAN<=5) [RHS<=3]` | #5250, #5260, #5295, #5346, #5364, #5377, #5419 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5222 `MATERIAL <- (CLEAR-G<=9, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #5263, #5351, #5369, #5371, #5447 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5223 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=1) [RHS<=3]` | #5236, #5239, #5334, #5340, #5341, #5432, #5438, #5439 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 3 | #5310 `MATERIAL <- (ERECTED<=4, LENGTH<=80, LOCATION<=9) [RHS<=3]` | #5225, #5251, #5262, #5269, #5302, #5303, #5311, #5329, #5338, #5355, #5378, #5379, #5399, #5416, #5434, #5442, #5443, #5453 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5362 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #5229, #5308, #5361, #5402, #5460 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5417 `MATERIAL <- (ERECTED<=6, LENGTH<=50, REL-L<=0) [RHS<=3]` | #5231, #5253, #5294, #5317, #5359, #5454, #5474 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 3 | #5306 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=40, REL-L<=0) [RHS<=3]` | #5232, #5283, #5324, #5375, #5376, #5383, #5413 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5423 `MATERIAL <- (LENGTH<=90, LOCATION<=7, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=3]` | #5235, #5242, #5314, #5373, #5393, #5425 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5475 `MATERIAL <- (ERECTED<=7, LENGTH<=20) [RHS<=3]` | #5237, #5297, #5315 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5273 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #5238, #5266, #5396 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5323 `MATERIAL <- (ID<=1, LENGTH<=90, LOCATION<=7, REL-L<=0) [RHS<=3]` | #5241, #5244, #5275, #5400 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5333 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=6, SPAN<=3) [RHS<=3]` | #5247 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5261 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #5430 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5265 `MATERIAL <- (ERECTED<=9, ID<=1, LENGTH<=70, PURPOSE<=6, RIVER<=9) [RHS<=3]` | #5358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5268 `MATERIAL <- (LENGTH<=10, LOCATION<=5, SPAN<=3, TYPE<=7) [RHS<=3]` | #5271, #5300, #5424, #5428 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #5277 `MATERIAL <- (ID<=1, LENGTH<=40, PURPOSE<=6, RIVER<=9, SPAN<=5) [RHS<=3]` | #5281, #5319, #5410 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5342 `MATERIAL <- (ID<=1, LANES<=0.9, LENGTH<=90, REL-L<=0, RIVER<=9) [RHS<=3]` | #5279, #5365, #5450 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5289 `MATERIAL <- (LANES<=0.9, LENGTH<=90, LOCATION<=9, REL-L<=0, TYPE<=7) [RHS<=3]` | #5280, #5305, #5381, #5401, #5408 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5388 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, PURPOSE<=6, RIVER<=9, SPAN<=3) [RHS<=3]` | #5286, #5287, #5296, #5389 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5307 `MATERIAL <- (ID<=1, LOCATION<=0, REL-L<=0) [RHS<=3]` | #5293, #5298 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5411 `MATERIAL <- (LENGTH<=90, LOCATION<=7, PURPOSE<=6, REL-L<=0, SPAN<=5) [RHS<=3]` | #5299, #5426 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5309 `MATERIAL <- (LANES<=0.9, LENGTH<=90, LOCATION<=9, REL-L<=1, SPAN<=5, TYPE<=7) [RHS<=3]` | #5372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5465 `MATERIAL <- (ID<=1, LENGTH<=40, LOCATION<=9, SPAN<=3) [RHS<=3]` | #5313, #5331, #5394, #5395, #5397, #5398, #5406, #5407, #5467, #5468 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5477 `MATERIAL <- (ERECTED<=5, LENGTH<=30) [RHS<=3]` | #5316, #5418, #5459 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5318 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=3]` | #5385 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5335 `MATERIAL <- (CLEAR-G<=9, LENGTH<=30, LOCATION<=6, SPAN<=5) [RHS<=3]` | #5339, #5435 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5337 `MATERIAL <- (LENGTH<=20, LOCATION<=9, REL-L<=0) [RHS<=3]` | #5367 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5344 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=3]` | #5463 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5349 `MATERIAL <- (LANES<=0.9, LENGTH<=20, PURPOSE<=6, RIVER<=9, TYPE<=7) [RHS<=3]` | #5420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5350 `MATERIAL <- (CLEAR-G<=9, LOCATION<=0, REL-L<=0, SPAN<=5, TYPE<=7) [RHS<=3]` | #5370, #5448, #5449, #5470 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5446 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, LOCATION<=8) [RHS<=3]` | #5374, #5380, #5458 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5387 `MATERIAL <- (ERECTED<=9, LANES<=0.9, LENGTH<=90) [RHS<=3]` | #5444 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5440 `MATERIAL <- (CLEAR-G<=9, LENGTH<=50, PURPOSE<=6, REL-L<=9, SPAN<=3) [RHS<=3]` | #5409 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5429 `MATERIAL <- (CLEAR-G<=9, LENGTH<=30, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #5441 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5482 `MATERIAL <- (ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #5524, #5555, #5591, #5623, #5677, #5693, #5743, #5828, #5948, #5991 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5483 `MATERIAL <- (ERECTED<=1, LENGTH<=90, SPAN<=3) [RHS<=0]` | #5695, #5894 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5635 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=70, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #5489, #5544, #5859 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #5811 `MATERIAL <- (CLEAR-G<=9, LOCATION<=0, REL-L<=0, TYPE<=4) [RHS<=0]` | #5490, #5491, #5807, #6009, #6010 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #5496 `MATERIAL <- (ERECTED<=6, LENGTH<=0, RIVER<=9) [RHS<=0]` | #5493, #5500, #5501, #5529, #5551, #5586, #5601, #5603, #5605, #5629, #5722, #5751, #5764, #5790, #5803, #5831, #5849, #5866, #5915, #5972, #6002 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #5631 `MATERIAL <- (LENGTH<=40, LOCATION<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #5494, #5525, #5606, #5626, #5657, #5661, #5690, #5691, #5692, #5758, #5779, #5853, #5940, #5984, #6006 | condizione ridondante × 15 |
| RHS=MATERIAL, soglia 0 | #5633 `MATERIAL <- (LENGTH<=10, LOCATION<=5, SPAN<=3, TYPE<=5) [RHS<=0]` | #5495, #5625, #5660, #5673, #5774, #5826, #5827, #5909, #5957, #5969, #6012, #6025 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5502 `MATERIAL <- (ERECTED<=2, ID<=1, LOCATION<=7, REL-L<=0, SPAN<=3) [RHS<=0]` | #5746 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5506 `MATERIAL <- (ERECTED<=0, LOCATION<=9, REL-L<=0) [RHS<=0]` | #5547, #5560 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5731 `MATERIAL <- (ID<=1, LENGTH<=90, LOCATION<=9, SPAN<=5, TYPE<=5) [RHS<=0]` | #5508, #5698, #5741, #5742, #5820 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #6008 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #5509, #5556, #5644, #5672, #5783, #5804, #5805, #5892, #5904, #5930, #5935, #5946, #6019 | condizione ridondante × 13 |
| RHS=MATERIAL, soglia 0 | #5511 `MATERIAL <- (LENGTH<=20, RIVER<=9, SPAN<=3, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #5620, #5778, #5888, #5890 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5792 `MATERIAL <- (ERECTED<=5, LENGTH<=30, TYPE<=5) [RHS<=0]` | #5512, #5513, #5514, #5515, #5516, #5517, #5518, #5519, #5520, #5550, #5552, #5564, #5565, #5566, #5567, #5594, #5602, #5604, #5614, #5649, #5650, #5651, #5652, #5674, #5675, #5679, #5680, #5682, #5683, #5707, #5708, #5709, #5710, #5736, #5737, #5738, #5739, #5750, #5752, #5773, #5813, #5815, #5816, #5817, #5818, #5824, #5825, #5838, #5839, #5840, #5851, #5868, #5871, #5872, #5873, #5885, #5886, #5919, #5925, #5952, #5953, #5954, #5983, #5992, #5997, #5998, #5999, #6000, #6004, #6005, #6014, #6015, #6029, #6030, #6031, #6034, #6035 | condizione ridondante × 77 |
| RHS=MATERIAL, soglia 0 | #5521 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=90, REL-L<=0, TYPE<=5) [RHS<=0]` | #5576, #5612, #5681, #5706, #5870, #5896, #5897, #5949 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #5527 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=1, TYPE<=5) [RHS<=0]` | #5535, #5622, #5662, #5780, #5887, #5889, #5891, #5978, #5986 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 0 | #5531 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=20, LOCATION<=9, PURPOSE<=7) [RHS<=0]` | #5714, #5829 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5781 `MATERIAL <- (ID<=1, LANES<=0.9, LENGTH<=80, REL-L<=0, RIVER<=9) [RHS<=0]` | #5533, #5638, #6011 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #5616 `MATERIAL <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5534, #5617, #5645, #5648, #5715, #5732, #5733, #5857, #5874, #5875, #5876, #5914, #5923, #6003, #6020, #6021 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5536 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=6, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #5907 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5718 `MATERIAL <- (ERECTED<=9, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #5549, #5553, #5563, #5568, #5699, #5719, #6013 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #6024 `MATERIAL <- (LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=0]` | #5554, #5562, #5655, #5656, #5658, #5689, #5701, #5759, #5765, #5793, #5795, #5796, #5802, #5862, #5863, #5877, #5913, #5960, #5962, #5963, #5967, #5968 | condizione ridondante × 22 |
| RHS=MATERIAL, soglia 0 | #5768 `MATERIAL <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=90, TYPE<=5) [RHS<=0]` | #5581, #5841, #6027 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5596 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, RIVER<=9) [RHS<=0]` | #5696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5615 `MATERIAL <- (LENGTH<=20, LOCATION<=3, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #5607, #5608, #5668, #5670, #5735, #5882, #5917, #5937, #6036, #6038 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5621 `MATERIAL <- (CLEAR-G<=9, LENGTH<=30, LOCATION<=3, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #5663 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5627 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #5801, #5977 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5632 `MATERIAL <- (LENGTH<=20, LOCATION<=9, SPAN<=3, TYPE<=4) [RHS<=0]` | #5653, #5694, #5700, #5898, #5899, #5964 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #5666 `MATERIAL <- (LANES<=0.9, LENGTH<=80, LOCATION<=9, REL-L<=0, TYPE<=7) [RHS<=0]` | #5639, #5640, #5641, #5667, #5711, #5728, #5806, #5833, #5879, #5881, #5883, #5911, #5912, #5928, #5936 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 4 |
| RHS=MATERIAL, soglia 0 | #5642 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #5822, #5823 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #6032 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, TYPE<=5) [RHS<=0]` | #5643, #5821 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5654 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, REL-L<=1, SPAN<=5) [RHS<=0]` | #5716 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5835 `MATERIAL <- (LENGTH<=20, PURPOSE<=6, SPAN<=3, TYPE<=3) [RHS<=0]` | #5678, #5717, #5760, #5761, #5797, #5854, #5855, #5856 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 0 | #5688 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #5900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5939 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=30, TYPE<=5) [RHS<=0]` | #5705, #5767, #5932 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #5788 `MATERIAL <- (ERECTED<=6, LENGTH<=0, TYPE<=7) [RHS<=0]` | #5713, #5740, #5757, #5800, #5814, #5832, #5850, #5867, #5916, #5958, #6001 | condizione ridondante × 11 |
| RHS=MATERIAL, soglia 0 | #6039 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #5789, #5809, #5910, #5980 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #5812 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #5973 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5908 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, TYPE<=5) [RHS<=0]` | #6033 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5966 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #5924, #5993 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5931 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=80, PURPOSE<=7, REL-L<=0, SPAN<=5) [RHS<=0]` | #5933 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5994 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, REL-L<=1, SPAN<=3) [RHS<=0]` | #5995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6049 `SPAN <- (ERECTED<=0, LANES<=0.9, LOCATION<=9) [RHS<=6]` | #6150, #6155 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6082 `SPAN <- (ERECTED<=0, RIVER<=9) [RHS<=6]` | #6057, #6106, #6107, #6113, #6114, #6179 | condizione ridondante × 6 |
| RHS=SPAN, soglia 6 | #6058 `SPAN <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #6071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6099 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #6100, #6198 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6102 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6103 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6172, #6197 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6121 `SPAN <- (LOCATION<=0, MATERIAL<=4, PURPOSE<=7, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6163 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #6180, #6181, #6182, #6187, #6188, #6202, #6203, #6204, #6213 | condizione ridondante × 9 |
| RHS=SPAN, soglia 0 | #6232 `SPAN <- (ERECTED<=9, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #6286, #6312, #6418 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #6259 `SPAN <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=0]` | #6250, #6251, #6261, #6274, #6282, #6348, #6392, #6408, #6481, #6496, #6531, #6533 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6552 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #6654, #6719, #6730 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6555 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6556 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6582 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6558 `REL-L <- (ID<=1, LENGTH<=70, RIVER<=9, SPAN<=5) [RHS<=2]` | #6581, #6642, #6669 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #6559 `REL-L <- (ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6686, #6806 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6720 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #6565, #6590, #6624, #6645, #6731, #6739, #6747 | condizione ridondante × 7 |
| RHS=REL-L, soglia 2 | #6568 `REL-L <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=4) [RHS<=2]` | #6699 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6569 `REL-L <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6605 `REL-L <- (LENGTH<=10, MATERIAL<=2, SPAN<=5) [RHS<=2]` | #6573, #6577, #6586, #6649, #6690 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #6667 `REL-L <- (LENGTH<=10, MATERIAL<=2, PURPOSE<=7) [RHS<=2]` | #6575, #6579, #6622, #6626, #6663, #6781 | condizione ridondante × 6 |
| RHS=REL-L, soglia 2 | #6578 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6576, #6598, #6637, #6771 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #6583 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=2]` | #6779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6584 `REL-L <- (CLEAR-G<=9, ID<=2, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #6702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6737 `REL-L <- (ERECTED<=8, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6585, #6668, #6723 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #6748 `REL-L <- (LENGTH<=10, MATERIAL<=4, RIVER<=9) [RHS<=2]` | #6599, #6627, #6643, #6674, #6703, #6714, #6734, #6760 | condizione ridondante × 8 |
| RHS=REL-L, soglia 2 | #6602 `REL-L <- (ERECTED<=7, ID<=1, RIVER<=9, SPAN<=9, TYPE<=7) [RHS<=2]` | #6619, #6664 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6767 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=9) [RHS<=2]` | #6607, #6611, #6684, #6740, #6801, #6802 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6615 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=9, SPAN<=9) [RHS<=2]` | #6675 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6617 `REL-L <- (ERECTED<=9, SPAN<=5, TYPE<=4) [RHS<=2]` | #6630 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6631 `REL-L <- (CLEAR-G<=9, LENGTH<=70, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6681 `REL-L <- (ERECTED<=9, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #6633, #6718, #6790 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6641 `REL-L <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6662 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6648 `REL-L <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, T-OR-D<=9) [RHS<=2]` | #6780 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6659 `REL-L <- (LENGTH<=30, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6687 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6666 `REL-L <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=70, LOCATION<=6) [RHS<=2]` | #6689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6683 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #6693, #6713 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6743 `REL-L <- (ERECTED<=5, LOCATION<=4, MATERIAL<=4, SPAN<=9) [RHS<=2]` | #6691, #6799 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6695 `REL-L <- (CLEAR-G<=9, LANES<=0.9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6698 `REL-L <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=6, SPAN<=5) [RHS<=2]` | #6761, #6765 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6728 `REL-L <- (ID<=1, LENGTH<=70, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #6787 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6778 `REL-L <- (ERECTED<=0, LOCATION<=4) [RHS<=2]` | #6766, #6800 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #7012 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, SPAN<=5) [RHS<=1]` | #6818, #6927, #7067 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #6918 `REL-L <- (ERECTED<=9, ID<=1, LANES<=0.9, RIVER<=9, SPAN<=5, TYPE<=4) [RHS<=1]` | #6821, #7128 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #7087 `REL-L <- (ERECTED<=0, LOCATION<=3, TYPE<=6) [RHS<=1]` | #6854, #6962, #7055, #7115 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #6861 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=9, SPAN<=9, TYPE<=5) [RHS<=1]` | #6917, #6919, #6944, #6956, #6997 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7023 `REL-L <- (ERECTED<=9, ID<=1, PURPOSE<=6, RIVER<=9, SPAN<=5, TYPE<=4) [RHS<=1]` | #6863, #6864, #6942, #7025, #7044, #7045 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6872 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=60, LOCATION<=3, RIVER<=1, TYPE<=5) [RHS<=1]` | #6873 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6920 `REL-L <- (ERECTED<=7, ID<=1, LANES<=0.9, RIVER<=9, SPAN<=5, TYPE<=5) [RHS<=1]` | #6998, #7129 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #7185 `REL-L <- (ERECTED<=0, LOCATION<=3, MATERIAL<=4, TYPE<=6) [RHS<=0]` | #7157, #7466, #7551, #7661, #7665 | condizione ridondante × 5 |
| RHS=REL-L, soglia 0 | #7567 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, LOCATION<=3, TYPE<=4) [RHS<=0]` | #7226, #7227, #7568, #7606 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7245 `REL-L <- (ID<=1, LANES<=0.9, LENGTH<=60, PURPOSE<=6, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #7335, #7558 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #7683 `TYPE <- (T-OR-D<=9) [RHS<=8]` | #7686, #7699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #7694 `TYPE <- (CLEAR-G<=9, ID<=1, LOCATION<=2) [RHS<=8]` | #7691 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7753 `TYPE <- (ERECTED<=9, ID<=1, LENGTH<=60, MATERIAL<=2) [RHS<=7]` | #7700, #7748, #7758, #7849, #7878, #7885 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7827 `TYPE <- (LANES<=0.9, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #7701 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7702 `TYPE <- (ID<=3, LENGTH<=70, MATERIAL<=2, RIVER<=9, SPAN<=5) [RHS<=7]` | #7806, #7875, #7876 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #7703 `TYPE <- (LENGTH<=90, MATERIAL<=2, REL-L<=1, RIVER<=9, SPAN<=5) [RHS<=7]` | #7796, #7799, #7900 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7704 `TYPE <- (ID<=1, LENGTH<=90, LOCATION<=9, REL-L<=0) [RHS<=7]` | #7741, #7772, #7780, #7819, #7841 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 7 | #7705 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #7707, #7774 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7754 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, RIVER<=9) [RHS<=7]` | #7706, #7820, #7836 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7708 `TYPE <- (ID<=1, LENGTH<=90, RIVER<=9, SPAN<=5) [RHS<=7]` | #7768, #7813, #7837, #7847, #7850, #7904 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #7906 `TYPE <- (ERECTED<=1, LENGTH<=90) [RHS<=7]` | #7711, #7740, #7803, #7865, #7907 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7720 `TYPE <- (ERECTED<=6, LENGTH<=80, RIVER<=9) [RHS<=7]` | #7712, #7714, #7792, #7842, #7874 | condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #7715 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=0) [RHS<=7]` | #7729, #7745, #7805, #7808, #7823, #7832, #7839 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #7716 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=2) [RHS<=7]` | #7776, #7834 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7717 `TYPE <- (CLEAR-G<=9, LENGTH<=30, LOCATION<=8) [RHS<=7]` | #7739 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7719 `TYPE <- (ERECTED<=5, LENGTH<=90, MATERIAL<=4, REL-L<=0) [RHS<=7]` | #7731, #7743, #7752 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7721 `TYPE <- (ERECTED<=9, LENGTH<=70, RIVER<=9) [RHS<=7]` | #7789, #7793, #7877, #7897 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7722 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=9, SPAN<=3) [RHS<=7]` | #7777, #7862 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7723 `TYPE <- (CLEAR-G<=9, LENGTH<=30, LOCATION<=9, SPAN<=5) [RHS<=7]` | #7882 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7724 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=8, RIVER<=9) [RHS<=7]` | #7786, #7863 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7733 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=7]` | #7725, #7736, #7846 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7726 `TYPE <- (LENGTH<=90, LOCATION<=1, REL-L<=0) [RHS<=7]` | #7727, #7908 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7728 `TYPE <- (LANES<=0.9, LENGTH<=30, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #7779, #7856 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7750 `TYPE <- (CLEAR-G<=9, LENGTH<=40, REL-L<=0, RIVER<=9) [RHS<=7]` | #7734, #7778, #7784, #7785, #7831 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7737 `TYPE <- (ERECTED<=0, ID<=1, PURPOSE<=6) [RHS<=7]` | #7864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7738 `TYPE <- (LANES<=0.9, LOCATION<=1, PURPOSE<=6, REL-L<=0, SPAN<=9) [RHS<=7]` | #7816 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7746 `TYPE <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #7800, #7826, #7870, #7888 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #7747 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=7]` | #7759, #7811, #7815, #7818, #7838, #7869, #7896 | condizione ridondante × 7 |
| RHS=TYPE, soglia 7 | #7821 `TYPE <- (LENGTH<=90, LOCATION<=9, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #7751, #7756, #7762, #7763, #7766, #7791, #7809, #7824, #7866, #7873, #7899 | condizione ridondante × 8; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7764 `TYPE <- (ERECTED<=5, LENGTH<=90, REL-L<=9, SPAN<=5) [RHS<=7]` | #7817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7765 `TYPE <- (ERECTED<=9, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=7]` | #7835, #7855, #7903 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7767 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=2, REL-L<=1) [RHS<=7]` | #7822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7771 `TYPE <- (ERECTED<=6, LOCATION<=1, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #7804, #7883 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7775 `TYPE <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, RIVER<=9) [RHS<=7]` | #7794, #7861 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7781 `TYPE <- (ID<=1, LENGTH<=30, REL-L<=9, SPAN<=5) [RHS<=7]` | #7867 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7886 `TYPE <- (ERECTED<=5, LENGTH<=90, MATERIAL<=2) [RHS<=7]` | #7783 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7853 `TYPE <- (ERECTED<=7, LENGTH<=30, REL-L<=0) [RHS<=7]` | #7787, #7790, #7893 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #7798 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #7868, #7889 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7801 `TYPE <- (ID<=1, LENGTH<=70, REL-L<=0, RIVER<=9) [RHS<=7]` | #7879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7807 `TYPE <- (LENGTH<=20, MATERIAL<=2, RIVER<=1) [RHS<=7]` | #7825 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7810 `TYPE <- (LENGTH<=90, LOCATION<=9, PURPOSE<=6, REL-L<=0) [RHS<=7]` | #7814 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7872 `TYPE <- (ERECTED<=9, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=7]` | #7843 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7851 `TYPE <- (ERECTED<=4, LENGTH<=90, REL-L<=0) [RHS<=7]` | #7848, #7852, #7901 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7859 `TYPE <- (LANES<=0.9, LENGTH<=90, MATERIAL<=2, REL-L<=0, SPAN<=5) [RHS<=7]` | #7860 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8000 `TYPE <- (ID<=1, LENGTH<=70, LOCATION<=4, MATERIAL<=4) [RHS<=6]` | #7910, #7915, #7916, #7937, #8028, #8062, #8108 | condizione ridondante × 7 |
| RHS=TYPE, soglia 6 | #7932 `TYPE <- (LANES<=0.9, LENGTH<=90, LOCATION<=2, MATERIAL<=4, PURPOSE<=6) [RHS<=6]` | #7911, #7987, #8073, #8128, #8160, #8167, #8202 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #7980 `TYPE <- (LENGTH<=0, LOCATION<=0) [RHS<=6]` | #7912, #7990, #8018, #8085, #8124, #8131, #8135, #8136, #8208 | condizione ridondante × 9 |
| RHS=TYPE, soglia 6 | #7945 `TYPE <- (ID<=1, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #7914, #7996, #7997, #8007, #8040, #8041, #8046, #8047, #8048, #8049, #8072, #8096, #8118, #8119, #8145, #8146, #8166, #8175, #8210, #8214, #8215, #8218 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #7988 `TYPE <- (LANES<=0.9, LENGTH<=70, LOCATION<=2, MATERIAL<=4) [RHS<=6]` | #7917, #7938, #7970, #8140, #8206 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7918 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=1) [RHS<=6]` | #7939, #7984, #8001, #8079, #8192 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #7920 `TYPE <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=3) [RHS<=6]` | #7919, #7947, #7948, #8068, #8083, #8090, #8091, #8148, #8150, #8151, #8164 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=TYPE, soglia 6 | #7921 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=1) [RHS<=6]` | #7964, #8104, #8203 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #7923 `TYPE <- (ERECTED<=9, LENGTH<=20, RIVER<=9) [RHS<=6]` | #7931, #7941, #7956, #7957, #7959, #7960, #7972, #7976, #7983, #8014, #8017, #8036, #8056, #8117, #8165, #8179 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #7924 `TYPE <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #7999, #8098, #8134, #8163 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 6 | #8152 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=2, T-OR-D<=9) [RHS<=6]` | #7927, #7940, #7977, #8122 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #7934 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #8004, #8023, #8027 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7935 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=20, PURPOSE<=6) [RHS<=6]` | #7989, #8195 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #7943 `TYPE <- (LANES<=0.9, LENGTH<=90, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=6]` | #7936, #7985, #8019, #8037, #8070, #8205 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #8033 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, T-OR-D<=9) [RHS<=6]` | #7946, #8144 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #8034 `TYPE <- (ERECTED<=9, LENGTH<=80, LOCATION<=2) [RHS<=6]` | #7958, #8016, #8029, #8035, #8055, #8057, #8120 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7961 `TYPE <- (ERECTED<=9, LENGTH<=60, LOCATION<=7, REL-L<=1) [RHS<=6]` | #7973, #8005, #8024, #8031, #8058, #8121, #8132, #8156, #8157 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #8069 `TYPE <- (LENGTH<=70, LOCATION<=1, REL-L<=0) [RHS<=6]` | #7965 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #7975 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #7966, #7978, #7992, #8020, #8021, #8039, #8094, #8107, #8133, #8168, #8187, #8188, #8198 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 6 | #8060 `TYPE <- (ERECTED<=9, LANES<=0.9, LENGTH<=20, LOCATION<=9) [RHS<=6]` | #7967, #8022, #8129, #8183, #8191 | condizione ridondante × 5 |
| RHS=TYPE, soglia 6 | #8116 `TYPE <- (ID<=1, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #7969, #7971, #7979, #8042, #8065, #8086, #8190, #8219 | condizione ridondante × 8 |
| RHS=TYPE, soglia 6 | #8013 `TYPE <- (ERECTED<=0, REL-L<=0, RIVER<=9) [RHS<=6]` | #7981, #7991, #8050, #8076, #8112 | condizione ridondante × 5 |
| RHS=TYPE, soglia 6 | #7998 `TYPE <- (CLEAR-G<=9, ERECTED<=1, LENGTH<=90, SPAN<=5, T-OR-D<=9) [RHS<=6]` | #8101, #8103, #8147 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #8002 `TYPE <- (ID<=1, LENGTH<=20, LOCATION<=9, MATERIAL<=4) [RHS<=6]` | #8071, #8078, #8155 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8077 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=70, LOCATION<=4) [RHS<=6]` | #8008, #8061, #8142, #8193, #8212, #8217 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8010 `TYPE <- (ERECTED<=0, ID<=1, LANES<=0.9) [RHS<=6]` | #8081, #8125, #8143 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #8053 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, REL-L<=1, SPAN<=5) [RHS<=6]` | #8137, #8138 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #8196 `TYPE <- (LENGTH<=70, LOCATION<=1, MATERIAL<=4, PURPOSE<=6) [RHS<=6]` | #8066, #8100, #8161 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=TYPE, soglia 6 | #8092 `TYPE <- (LENGTH<=70, LOCATION<=1, MATERIAL<=4) [RHS<=6]` | #8154 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8102 `TYPE <- (LENGTH<=70, LOCATION<=2, MATERIAL<=4, SPAN<=5) [RHS<=6]` | #8174, #8201 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #8105 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, LOCATION<=4, REL-L<=1) [RHS<=6]` | #8159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8207 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, LOCATION<=9) [RHS<=6]` | #8141 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #8220 `TYPE <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #8251, #8284, #8295, #8316, #8317 | condizione ridondante × 5 |
| RHS=TYPE, soglia 5 | #8221 `TYPE <- (ERECTED<=6, ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #8222, #8320 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 5 | #8265 `TYPE <- (LANES<=0.9, LENGTH<=90, LOCATION<=4, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #8224, #8225, #8232, #8264, #8266, #8275, #8327, #8328 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8226 `TYPE <- (ERECTED<=9, LENGTH<=70, LOCATION<=6, PURPOSE<=6, REL-L<=1) [RHS<=5]` | #8238, #8246, #8250, #8267, #8270, #8271, #8281, #8289, #8297, #8298, #8307, #8311, #8315 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 5 | #8260 `TYPE <- (ID<=1, LENGTH<=90, LOCATION<=2, MATERIAL<=2) [RHS<=5]` | #8231, #8235, #8236, #8237, #8244, #8261, #8288, #8309, #8318, #8319, #8321, #8331, #8333 | condizione ridondante × 13 |
| RHS=TYPE, soglia 5 | #8302 `TYPE <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=0, MATERIAL<=2) [RHS<=5]` | #8248, #8314 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #8258 `TYPE <- (LANES<=0.9, LENGTH<=70, LOCATION<=1, MATERIAL<=2) [RHS<=5]` | #8308, #8313 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #8278 `TYPE <- (CLEAR-G<=9, ID<=1, LOCATION<=0, MATERIAL<=2, T-OR-D<=9) [RHS<=5]` | #8325 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8329 `TYPE <- (CLEAR-G<=9, ERECTED<=1, LENGTH<=70, T-OR-D<=9) [RHS<=5]` | #8286, #8330 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 4 | #8336 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=20, REL-L<=1, SPAN<=5) [RHS<=4]` | #8338, #8343 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #8576 `TYPE <- (ID<=2, LANES<=0.9, LENGTH<=70, LOCATION<=4, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #8344, #8560, #8935 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=TYPE, soglia 0 | #8623 `TYPE <- (LENGTH<=0, LOCATION<=0, SPAN<=5) [RHS<=0]` | #8348, #8351, #8367, #8390, #8391, #8392, #8421, #8443, #8451, #8485, #8508, #8532, #8548, #8550, #8561, #8562, #8575, #8579, #8589, #8590, #8676, #8692, #8693, #8696, #8697, #8726, #8731, #8761, #8811, #8813, #8856, #8864, #8872, #8873, #8874, #8908, #8936, #8943, #8944, #8945, #8946, #8947, #8950 | condizione ridondante × 42; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8802 `TYPE <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, REL-L<=0) [RHS<=0]` | #8352, #8357, #8366, #8374, #8375, #8385, #8412, #8472, #8500, #8596, #8646, #8683, #8721, #8735, #8748, #8845, #8857, #8899, #8901, #8937 | condizione ridondante × 20 |
| RHS=TYPE, soglia 0 | #8353 `TYPE <- (ERECTED<=9, ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #8356, #8410, #8419, #8447, #8877 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #8681 `TYPE <- (LENGTH<=70, LOCATION<=0, REL-L<=0) [RHS<=0]` | #8368, #8422, #8427, #8513, #8514, #8578, #8595, #8682, #8711, #8747, #8801, #8803, #8804, #8846 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #8448 `TYPE <- (ERECTED<=9, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #8381, #8382, #8383, #8384, #8386, #8450, #8496, #8527, #8529, #8540, #8543, #8546, #8553, #8554, #8597, #8600, #8626, #8627, #8630, #8690, #8691, #8700, #8701, #8703, #8740, #8741, #8744, #8768, #8778, #8782, #8814, #8823, #8830, #8837, #8841, #8850, #8851, #8853, #8854, #8855, #8895, #8900, #8904 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=TYPE, soglia 0 | #8515 `TYPE <- (LANES<=0.9, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #8397, #8402, #8404, #8405, #8484, #8592, #8593, #8684, #8695, #8734, #8847, #8933, #8934 | condizione ridondante × 13 |
| RHS=TYPE, soglia 0 | #8538 `TYPE <- (ID<=1, LENGTH<=60, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #8524, #8549, #8551, #8577, #8656, #8699, #8727, #8737, #8798, #8812, #8907, #8956, #8957 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8537 `TYPE <- (LANES<=0.9, LENGTH<=0, REL-L<=0, RIVER<=9) [RHS<=0]` | #8594, #8615, #8625, #8694, #8736, #8800, #8820, #8902 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #8599 `TYPE <- (ERECTED<=6, LENGTH<=60, LOCATION<=9, REL-L<=1, SPAN<=5) [RHS<=0]` | #8702, #8781, #8840, #8852, #8892, #8903 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #8657 `TYPE <- (LENGTH<=20, LOCATION<=3, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #8685, #8799, #8875, #8958 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 2392 | `PURPOSE <- (RIVER<=9) [RHS<=8]` | 339 |
| 2397 | `PURPOSE <- (SPAN<=9) [RHS<=8]` | 498 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 46.99%; il minimo è 46.99%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 8961 a 6925 regole riduce il termine quadratico di circa **1.7 volte** ((8961/6925)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 6343 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_56_4/soglia_9/rfd_potate_bridges_56_4_soglia_9.csv`
