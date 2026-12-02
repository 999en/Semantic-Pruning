# Potatura semantica delle RFD — bridges_70_2, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_bridges.csv`
- Dataset: `bridges_70_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5381 |
| RFD dopo il pruning | 4323 |
| RFD rimosse | 1058 |
| Riduzione | 19.7% |
| Gruppi (RHS, soglia RHS) | 38 |
| Cluster totali | 4323 |
| Cluster con più di una RFD | 225 |
| Cluster da una sola RFD | 4098 |
| RFD con donor set vuoto (non fuse) | 3991 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.55x |

## Lettura del risultato

La riduzione è 19.7% (1058 regole su 5381). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 225 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 6 regole; rappresentante scelta: #3116 `T-OR-D <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=50, TYPE<=4) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3035 | `T-OR-D <- (CLEAR-G<=6, ID<=2, LANES<=0.6, LENGTH<=60, TYPE<=4) [RHS<=0]` | 5 | 12 | 0.1742 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 3116 | `T-OR-D <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=50, TYPE<=4) [RHS<=0]` | 4 | 12 | 0.1742 | 0.0000 | **rappresentante** |

La regola #3035 ha 5 attributi LHS contro 4 di #3116, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 4 regole; rappresentante scelta: #3118 `T-OR-D <- (LANES<=0.6, LENGTH<=60, REL-L<=1, TYPE<=4) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3084 | `T-OR-D <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, REL-L<=1) [RHS<=0]` | 4 | 9 | 0.5111 | 0.2000 | sbilanciata (somma distanze 0.5111 contro 0.3000) |
| 3118 | `T-OR-D <- (LANES<=0.6, LENGTH<=60, REL-L<=1, TYPE<=4) [RHS<=0]` | 4 | 10 | 0.3000 | 0.0000 | **rappresentante** |
| 3119 | `T-OR-D <- (LANES<=0.6, LENGTH<=50, REL-L<=1, TYPE<=5) [RHS<=0]` | 4 | 10 | 0.3000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #3118 ha la somma di distanze minima (0.3000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #3084 (0.5111). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 6 | #750 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #748, #759, #774, #785, #787, #792, #798, #804, #821, #848, #855, #862, #876, #886, #893, #914, #925 | condizione ridondante × 17 |
| RHS=LOCATION, soglia 6 | #799 `LOCATION <- (LANES<=0.6, LENGTH<=60, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=6]` | #749, #764, #770, #771, #772, #773, #778, #781, #788, #805, #809, #819, #831, #833, #842, #845, #860, #863, #865, #878, #896, #899, #900, #917, #926 | condizione ridondante × 25 |
| RHS=LOCATION, soglia 6 | #824 `LOCATION <- (ID<=1, LENGTH<=40, REL-L<=0, RIVER<=6, SPAN<=5, TYPE<=6) [RHS<=6]` | #776, #777, #852, #875 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 6 | #782 `LOCATION <- (LANES<=0.6, LENGTH<=60, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #783, #789, #790, #808, #810, #827, #832, #838, #843, #846, #861, #864, #874, #881, #905, #918 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #873 `LOCATION <- (ERECTED<=3, LANES<=0.6, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #812, #813, #814, #836, #840, #841, #894, #895, #911, #912, #929, #930, #935 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LOCATION, soglia 5 | #1038 `LOCATION <- (CLEAR-G<=6, LENGTH<=30, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=5]` | #938, #968 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 5 | #1005 `LOCATION <- (ERECTED<=2, LANES<=0.6, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=5]` | #941, #950, #1007, #1008, #1009, #1010, #1011, #1036, #1037, #1040, #1041, #1060 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 5 | #1026 `LOCATION <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, SPAN<=5, TYPE<=3) [RHS<=5]` | #945, #967, #970, #977, #999, #1057, #1074, #1075, #1076 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 5 | #1029 `LOCATION <- (CLEAR-G<=6, ID<=1, LANES<=0.6, LENGTH<=60, PURPOSE<=6, SPAN<=5) [RHS<=5]` | #947, #961, #1035 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1082 `LOCATION <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=10, PURPOSE<=6, TYPE<=5) [RHS<=5]` | #1083 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #1106 `LOCATION <- (ID<=1, LANES<=0.6, LENGTH<=60, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=4]` | #1086, #1096, #1097, #1107, #1117, #1119, #1130 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 6 | #1380 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #1381, #1382, #1384, #1385, #1386, #1387, #1388, #1389, #1390, #1391, #1392, #1393, #1394, #1395, #1396, #1397, #1398, #1399, #1400, #1401, #1402, #1403, #1404, #1405, #1406, #1407, #1408, #1409, #1410, #1411, #1412 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=PURPOSE, soglia 4 | #1413 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #1414, #1415, #1416, #1417, #1418, #1419, #1420, #1421, #1422, #1423, #1424, #1425, #1426, #1427, #1429, #1430, #1431, #1432, #1433, #1434, #1435, #1436, #1437, #1438, #1440, #1441 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 0 | #1456 `PURPOSE <- (ERECTED<=0, LANES<=0.6, REL-L<=0, T-OR-D<=6) [RHS<=0]` | #1608, #1676, #1783 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1461 `PURPOSE <- (LANES<=0.6, LOCATION<=0, REL-L<=0) [RHS<=0]` | #1664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1466 `PURPOSE <- (ERECTED<=0, ID<=1, LANES<=0.6, MATERIAL<=4) [RHS<=0]` | #1480, #1487, #1595, #1601, #1638, #1665, #1741 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #1524 `PURPOSE <- (ID<=1, LANES<=0.6, LENGTH<=60, LOCATION<=5, SPAN<=5) [RHS<=0]` | #1555, #1596, #1693, #1824 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1527 `PURPOSE <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, REL-L<=6) [RHS<=0]` | #1680, #1687 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #1558 `PURPOSE <- (LANES<=0.6, LOCATION<=0, T-OR-D<=6, TYPE<=6) [RHS<=0]` | #1598, #1811 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #1574 `PURPOSE <- (ID<=1, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #1568, #1571, #1589, #1605, #1615, #1616, #1631, #1632, #1643, #1674, #1675, #1738, #1747, #1748, #1806 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #1588 `PURPOSE <- (ID<=1, LENGTH<=40, LOCATION<=5, MATERIAL<=2) [RHS<=0]` | #1799 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #2132 `LANES <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LOCATION<=6, TYPE<=6) [RHS<=0]` | #2031, #2032, #2100, #2355 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #2051 `LANES <- (CLEAR-G<=6, ERECTED<=6, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2040, #2066, #2131, #2291, #2367 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #2272 `LANES <- (CLEAR-G<=6, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #2369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2392 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #2391, #2787 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2393 `CLEAR-G <- (LENGTH<=60, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2674 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2394 `CLEAR-G <- (LENGTH<=40, LOCATION<=6, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2420, #2438, #2483, #2508, #2545, #2605, #2675, #2773, #2777, #2819 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #2631 `CLEAR-G <- (LENGTH<=10, LOCATION<=6, MATERIAL<=2) [RHS<=0]` | #2395, #2398, #2429, #2440, #2445, #2467, #2471, #2488, #2490, #2502, #2525, #2528, #2537, #2559, #2587, #2625, #2632, #2637, #2659, #2710, #2717, #2755, #2835 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2396 `CLEAR-G <- (LENGTH<=30, LOCATION<=6, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #2434, #2435, #2608, #2678 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #2654 `CLEAR-G <- (ERECTED<=3, ID<=1, LENGTH<=60, LOCATION<=6) [RHS<=0]` | #2399, #2459, #2507, #2593, #2646, #2656 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2401 `CLEAR-G <- (ID<=1, LENGTH<=40, RIVER<=6, SPAN<=5) [RHS<=0]` | #2425, #2456, #2509, #2529, #2558, #2580, #2687, #2830, #2833 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2622 `CLEAR-G <- (ERECTED<=6, LENGTH<=40, TYPE<=5) [RHS<=0]` | #2410, #2411, #2437, #2444, #2457, #2484, #2514, #2521, #2527, #2533, #2534, #2551, #2553, #2567, #2612, #2636, #2667, #2668, #2669, #2670, #2688, #2689, #2690, #2718, #2732, #2733, #2734, #2741, #2746, #2748, #2754, #2767, #2801, #2816 | condizione ridondante × 34 |
| RHS=CLEAR-G, soglia 0 | #2415 `CLEAR-G <- (ERECTED<=5, LENGTH<=60, RIVER<=1) [RHS<=0]` | #2416, #2417, #2513, #2522, #2566, #2572, #2573, #2592, #2651, #2661, #2698, #2699, #2701, #2761 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #2491 `CLEAR-G <- (LENGTH<=40, LOCATION<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #2418, #2421, #2439, #2543, #2548, #2581, #2744 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2469 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | #2419, #2427, #2432, #2433, #2463, #2476, #2477, #2481, #2482, #2486, #2510, #2577, #2591, #2611, #2613, #2614, #2641, #2673, #2686, #2728, #2743, #2762, #2774, #2778, #2791, #2799, #2821 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=CLEAR-G, soglia 0 | #2472 `CLEAR-G <- (LENGTH<=30, MATERIAL<=4, RIVER<=1, TYPE<=5) [RHS<=0]` | #2426, #2763, #2779 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2574 `CLEAR-G <- (ERECTED<=6, LENGTH<=60, LOCATION<=3) [RHS<=0]` | #2428, #2540, #2700 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #2430 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=0]` | #2495, #2809 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2620 `CLEAR-G <- (ERECTED<=3, LENGTH<=60, TYPE<=5) [RHS<=0]` | #2443, #2468, #2512, #2530, #2662, #2737, #2781, #2803, #2829 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2724 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #2451, #2655, #2757 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #2503 `CLEAR-G <- (LENGTH<=60, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #2454, #2461, #2462, #2494, #2588, #2590, #2707, #2708, #2764, #2780, #2786, #2788, #2812, #2813 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2505 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #2455 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2460 `CLEAR-G <- (LANES<=0.6, LENGTH<=40, MATERIAL<=4, T-OR-D<=6, TYPE<=6) [RHS<=0]` | #2691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2642 `CLEAR-G <- (ERECTED<=6, LANES<=0.6, LOCATION<=1, TYPE<=5) [RHS<=0]` | #2501, #2532, #2556, #2679, #2680, #2709, #2797 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #2511 `CLEAR-G <- (ID<=2, LENGTH<=20, MATERIAL<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #2824 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2517 `CLEAR-G <- (ID<=1, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #2547, #2695 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2563 `CLEAR-G <- (LENGTH<=60, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #2523 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2535 `CLEAR-G <- (LANES<=0.6, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #2671, #2805 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2538 `CLEAR-G <- (LENGTH<=40, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=6, TYPE<=6) [RHS<=0]` | #2647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2621 `CLEAR-G <- (ERECTED<=6, LENGTH<=30, TYPE<=6) [RHS<=0]` | #2541 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2549 `CLEAR-G <- (LANES<=0.6, LOCATION<=1, MATERIAL<=4, REL-L<=6, TYPE<=5) [RHS<=0]` | #2672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2555 `CLEAR-G <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, REL-L<=0, RIVER<=6) [RHS<=0]` | #2565, #2750 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2568 `CLEAR-G <- (LENGTH<=30, LOCATION<=6, MATERIAL<=2, T-OR-D<=6) [RHS<=0]` | #2665, #2676, #2793 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #2569 `CLEAR-G <- (LENGTH<=60, LOCATION<=2, MATERIAL<=4, T-OR-D<=6) [RHS<=0]` | #2570, #2640, #2666, #2731, #2807 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2796 `CLEAR-G <- (LENGTH<=10, LOCATION<=6, MATERIAL<=4, PURPOSE<=6) [RHS<=0]` | #2579, #2598, #2650, #2677, #2769, #2814, #2822 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #2589 `CLEAR-G <- (LENGTH<=40, MATERIAL<=4, REL-L<=1, RIVER<=6, TYPE<=6) [RHS<=0]` | #2706, #2810 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2639 `CLEAR-G <- (LENGTH<=60, LOCATION<=6, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #2753, #2790 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2685 `CLEAR-G <- (LANES<=0.6, LENGTH<=40, MATERIAL<=4, PURPOSE<=6, RIVER<=6, T-OR-D<=6) [RHS<=0]` | #2703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2798 `CLEAR-G <- (ERECTED<=6, LENGTH<=60, LOCATION<=6, SPAN<=5) [RHS<=0]` | #2752, #2760, #2802, #2842 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2758 `CLEAR-G <- (ID<=1, LENGTH<=50, MATERIAL<=4, RIVER<=1) [RHS<=0]` | #2759 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2843 `T-OR-D <- (CLEAR-G<=6, ID<=1, LANES<=0.6, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #3038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2845 `T-OR-D <- (LENGTH<=40, LOCATION<=6, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #2844, #2849, #2850, #2862, #2867, #2868, #2875, #2885, #2913, #2933, #2987, #3150 | condizione ridondante × 12 |
| RHS=T-OR-D, soglia 0 | #2846 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=6, SPAN<=5) [RHS<=0]` | #2860, #3045 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2848 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #2847, #2857, #2858, #2872, #2899, #3020 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #2851 `T-OR-D <- (ERECTED<=6, LENGTH<=20, SPAN<=5) [RHS<=0]` | #2877, #2990, #3096, #3099 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2853 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=6) [RHS<=0]` | #2859, #3013, #3218 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #2854 `T-OR-D <- (LENGTH<=40, LOCATION<=6, TYPE<=4) [RHS<=0]` | #2866, #2869, #2878, #2893, #2909, #3021, #3087 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #2855 `T-OR-D <- (LENGTH<=0, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2856, #2870, #2923, #3016, #3073 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3159 `T-OR-D <- (ERECTED<=0, LOCATION<=2, PURPOSE<=6) [RHS<=0]` | #2861, #3033, #3075, #3097 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #2863 `T-OR-D <- (ERECTED<=6, LENGTH<=20, RIVER<=6) [RHS<=0]` | #2904, #2937, #2974, #2980, #3004, #3095, #3217 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3210 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=2, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #2865, #2905 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2879 `T-OR-D <- (ID<=2, LENGTH<=30, SPAN<=5, TYPE<=4) [RHS<=0]` | #2873, #2881, #2886, #2894, #2896, #2902, #2930, #3011, #3148 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #2984 `T-OR-D <- (LENGTH<=40, RIVER<=1, TYPE<=4) [RHS<=0]` | #2874, #2876, #2908, #2970, #3026, #3027, #3067, #3072, #3120, #3185, #3220, #3222 | condizione ridondante × 12 |
| RHS=T-OR-D, soglia 0 | #2907 `T-OR-D <- (CLEAR-G<=6, LENGTH<=30, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #2880, #2882, #2897, #2948, #3002, #3114 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #3205 `T-OR-D <- (ID<=1, LANES<=0.6, LENGTH<=50, SPAN<=5) [RHS<=0]` | #2883, #2944 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2892 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #2884, #2958, #3015, #3207 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #2887 `T-OR-D <- (CLEAR-G<=6, ERECTED<=2, LANES<=0.6, LOCATION<=4, REL-L<=1) [RHS<=0]` | #2895, #2916, #3028, #3086 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2903 `T-OR-D <- (CLEAR-G<=6, ERECTED<=2, LANES<=0.6, LOCATION<=1) [RHS<=0]` | #2888, #2917, #3062, #3123 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3216 `T-OR-D <- (LENGTH<=0, LOCATION<=6, PURPOSE<=6) [RHS<=0]` | #2889, #2911, #2993, #3039 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #3166 `T-OR-D <- (ERECTED<=6, LENGTH<=60, REL-L<=0) [RHS<=0]` | #2890, #2900, #2979, #3000, #3111, #3134, #3167, #3225 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2891 `T-OR-D <- (CLEAR-G<=6, LENGTH<=40, LOCATION<=5, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #3090, #3106, #3122, #3129 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2901 `T-OR-D <- (ERECTED<=5, LENGTH<=60, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #2914, #2919, #2934, #2977, #3025, #3163 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2906 `T-OR-D <- (CLEAR-G<=6, LENGTH<=20, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #2935, #2936, #3139 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2991 `T-OR-D <- (ID<=1, LANES<=0.6, LENGTH<=50, REL-L<=0) [RHS<=0]` | #2910 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3046 `T-OR-D <- (ERECTED<=1, LENGTH<=60, TYPE<=6) [RHS<=0]` | #2912, #2920, #2978, #3037, #3047, #3048, #3049, #3124, #3165 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #2915 `T-OR-D <- (ERECTED<=5, LENGTH<=60, LOCATION<=6, REL-L<=1) [RHS<=0]` | #2938, #2952, #3001, #3054, #3057, #3104 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3008 `T-OR-D <- (ERECTED<=6, LENGTH<=60, LOCATION<=2) [RHS<=0]` | #2918, #2975, #3109 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #2924 `T-OR-D <- (ERECTED<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #2949, #3041, #3082, #3221 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #2926 `T-OR-D <- (ERECTED<=6, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2976, #2998, #3053, #3138 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #2927 `T-OR-D <- (ERECTED<=6, LENGTH<=60, LOCATION<=4, TYPE<=6) [RHS<=0]` | #2928, #2942, #3006, #3017, #3018, #3031, #3083, #3127, #3128, #3176, #3190, #3192, #3219 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=T-OR-D, soglia 0 | #2929 `T-OR-D <- (ERECTED<=6, LENGTH<=50, LOCATION<=6, TYPE<=6) [RHS<=0]` | #3024, #3050, #3091, #3133 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2931 `T-OR-D <- (ERECTED<=6, ID<=1, LOCATION<=6, PURPOSE<=6, REL-L<=6, TYPE<=4) [RHS<=0]` | #2982 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2941 `T-OR-D <- (LANES<=0.6, LENGTH<=60, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #2932, #2986, #3131 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #3007 `T-OR-D <- (ERECTED<=6, LENGTH<=20, LOCATION<=6) [RHS<=0]` | #2940, #3076, #3135, #3149 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #3208 `T-OR-D <- (ID<=1, LENGTH<=10, LOCATION<=6) [RHS<=0]` | #2943 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2945 `T-OR-D <- (CLEAR-G<=6, LENGTH<=40, LOCATION<=2, PURPOSE<=6) [RHS<=0]` | #2951, #3003, #3055, #3199 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2946 `T-OR-D <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #2961, #3029, #3063, #3113, #3200 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2950 `T-OR-D <- (ERECTED<=6, ID<=1, LOCATION<=3, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #3103, #3191 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2953 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=4, REL-L<=1, RIVER<=6, SPAN<=5) [RHS<=0]` | #3089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2954 `T-OR-D <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=6, TYPE<=4) [RHS<=0]` | #3157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2996 `T-OR-D <- (LANES<=0.6, LENGTH<=10, LOCATION<=4) [RHS<=0]` | #2955, #3071, #3209 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2959 `T-OR-D <- (LANES<=0.6, LOCATION<=0, REL-L<=1, SPAN<=6) [RHS<=0]` | #3060, #3081 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #3014 `T-OR-D <- (LANES<=0.6, LENGTH<=60, SPAN<=5, TYPE<=5) [RHS<=0]` | #2960, #2988, #3162, #3168 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #2962 `T-OR-D <- (ERECTED<=6, LANES<=0.6, LENGTH<=60, REL-L<=1) [RHS<=0]` | #3010, #3147 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3197 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=4) [RHS<=0]` | #2963, #3012, #3040, #3130 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #3069 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=4, REL-L<=6, TYPE<=5) [RHS<=0]` | #2965 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2968 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=1) [RHS<=0]` | #3188 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2969 `T-OR-D <- (LENGTH<=0, TYPE<=4) [RHS<=0]` | #3194 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3042 `T-OR-D <- (ERECTED<=2, LOCATION<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #2971, #3092, #3132, #3136, #3137, #3140, #3141, #3142, #3143, #3151, #3152, #3201, #3203, #3212 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #3064 `T-OR-D <- (LENGTH<=40, LOCATION<=2, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #2981, #3085 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3146 `T-OR-D <- (ERECTED<=2, LOCATION<=1, TYPE<=5) [RHS<=0]` | #2983, #3043, #3093 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #2985 `T-OR-D <- (LENGTH<=0, RIVER<=6, TYPE<=5) [RHS<=0]` | #3153 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2992 `T-OR-D <- (ID<=1, LANES<=0.6, LENGTH<=40, REL-L<=1) [RHS<=0]` | #3156, #3158 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3161 `T-OR-D <- (ERECTED<=3, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #2994, #3058, #3121 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #2995 `T-OR-D <- (LANES<=0.6, LENGTH<=60, LOCATION<=1) [RHS<=0]` | #3059, #3174 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2997 `T-OR-D <- (ERECTED<=6, LENGTH<=60, LOCATION<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #3186, #3226 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2999 `T-OR-D <- (LANES<=0.6, LENGTH<=50, PURPOSE<=6, REL-L<=1, RIVER<=6) [RHS<=0]` | #3107, #3195 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3224 `T-OR-D <- (ERECTED<=6, LENGTH<=10) [RHS<=0]` | #3005, #3009, #3022, #3077, #3078, #3101 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #3023 `T-OR-D <- (CLEAR-G<=6, ERECTED<=6, ID<=1, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #3074, #3105 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3030 `T-OR-D <- (CLEAR-G<=6, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | #3184 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3034 `T-OR-D <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=4, SPAN<=5) [RHS<=0]` | #3065 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3116 `T-OR-D <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=50, TYPE<=4) [RHS<=0]` | #3035, #3088, #3108, #3112, #3215 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #3223 `T-OR-D <- (ERECTED<=1, LENGTH<=20) [RHS<=0]` | #3052 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3061 `T-OR-D <- (ERECTED<=3, ID<=1, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #3175, #3189 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3068 `T-OR-D <- (ID<=1, LANES<=0.6, LENGTH<=50, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #3211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3079 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=0]` | #3110, #3164 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #3118 `T-OR-D <- (LANES<=0.6, LENGTH<=60, REL-L<=1, TYPE<=4) [RHS<=0]` | #3084, #3100, #3119 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3098 `T-OR-D <- (ERECTED<=4, LOCATION<=1, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #3102, #3177, #3202, #3206 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3115 `T-OR-D <- (CLEAR-G<=6, LENGTH<=40, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #3173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3213 `T-OR-D <- (CLEAR-G<=6, LENGTH<=20, TYPE<=4) [RHS<=0]` | #3117, #3214 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3144 `T-OR-D <- (ERECTED<=0, LOCATION<=3, TYPE<=5) [RHS<=0]` | #3126, #3183 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3154 `T-OR-D <- (CLEAR-G<=6, ID<=2, LENGTH<=30, TYPE<=4) [RHS<=0]` | #3204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3179 `T-OR-D <- (ERECTED<=1, ID<=1, LANES<=0.6, SPAN<=5, TYPE<=4) [RHS<=0]` | #3196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3248 `MATERIAL <- (ID<=1, LENGTH<=30, RIVER<=6, SPAN<=5) [RHS<=3]` | #3250, #3263 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3275 `MATERIAL <- (LANES<=0.6, LOCATION<=2, PURPOSE<=6, REL-L<=0, RIVER<=6, SPAN<=3) [RHS<=3]` | #3249, #3283, #3284, #3295, #3307, #3341, #3349 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #3252 `MATERIAL <- (CLEAR-G<=6, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #3267, #3270, #3282, #3316, #3348 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3255 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, SPAN<=3) [RHS<=3]` | #3287, #3304, #3306 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #3256 `MATERIAL <- (CLEAR-G<=6, LENGTH<=30, LOCATION<=6, SPAN<=5) [RHS<=3]` | #3305 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3362 `MATERIAL <- (ERECTED<=5, LENGTH<=30) [RHS<=3]` | #3268 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3313 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #3276 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3278 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, SPAN<=5) [RHS<=3]` | #3326 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3296 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, REL-L<=0, SPAN<=5) [RHS<=3]` | #3285, #3327, #3328, #3329, #3335, #3336, #3338, #3346, #3347 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3293 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, REL-L<=0) [RHS<=3]` | #3320, #3361 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3343 `MATERIAL <- (CLEAR-G<=6, LENGTH<=50, PURPOSE<=6, REL-L<=6, SPAN<=3) [RHS<=3]` | #3303, #3321, #3344 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3377 `MATERIAL <- (CLEAR-G<=6, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #3378, #3542, #3581, #3591, #3665 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3402 `MATERIAL <- (ID<=1, LENGTH<=30, SPAN<=5, TYPE<=3) [RHS<=0]` | #3385, #3392, #3406, #3468, #3479, #3520, #3521, #3533, #3555, #3556, #3671 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3418 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3393, #3423, #3444, #3455, #3463, #3464, #3465, #3467, #3469, #3473, #3474, #3476, #3489, #3491, #3493, #3500, #3501, #3503, #3505, #3506, #3513, #3548, #3549, #3564, #3579, #3582, #3583, #3589, #3592, #3599, #3607, #3633, #3635, #3637, #3639, #3647, #3659, #3674 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #3584 `MATERIAL <- (LANES<=0.6, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #3397, #3442, #3666 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3398 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #3553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3401 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=1, TYPE<=5) [RHS<=0]` | #3446, #3447 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3408 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #3563 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3421 `MATERIAL <- (ERECTED<=1, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #3409, #3410, #3422 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3669 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, TYPE<=5) [RHS<=0]` | #3466 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3483 `MATERIAL <- (LANES<=0.6, LENGTH<=60, REL-L<=6, SPAN<=5, TYPE<=3) [RHS<=0]` | #3580 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3490 `MATERIAL <- (LANES<=0.6, LOCATION<=0, REL-L<=0, TYPE<=3) [RHS<=0]` | #3552, #3559, #3585, #3600 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3675 `MATERIAL <- (LENGTH<=20, REL-L<=6, SPAN<=3, TYPE<=3) [RHS<=0]` | #3495 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3682 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #3499, #3606, #3651 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #3512 `MATERIAL <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=0]` | #3673 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3620 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=30, TYPE<=5) [RHS<=0]` | #3526 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3683 `MATERIAL <- (LANES<=0.6, LENGTH<=40, LOCATION<=4, TYPE<=4) [RHS<=0]` | #3551, #3631 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3562 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #3645 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3605 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, TYPE<=5) [RHS<=0]` | #3680 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3611 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, LOCATION<=4, TYPE<=5) [RHS<=0]` | #3634, #3636, #3638, #3640, #3648, #3672 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3688 `SPAN <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, T-OR-D<=6, TYPE<=6) [RHS<=6]` | #3736, #3756, #3758, #3768, #3826 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=SPAN, soglia 6 | #3763 `SPAN <- (ID<=1, LOCATION<=3, MATERIAL<=2, PURPOSE<=3, REL-L<=0, RIVER<=6) [RHS<=6]` | #3689, #3748, #3765, #3766, #3787, #3792, #3815 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3708 `SPAN <- (LENGTH<=40, LOCATION<=6, REL-L<=0) [RHS<=6]` | #3691, #3740 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3695 `SPAN <- (ERECTED<=5, LANES<=0.6, LOCATION<=1) [RHS<=6]` | #3839 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3700 `SPAN <- (LENGTH<=40, PURPOSE<=6, RIVER<=6) [RHS<=6]` | #3729, #3730, #3757, #3844, #3845 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #3783 `SPAN <- (CLEAR-G<=6, ERECTED<=0, LOCATION<=6) [RHS<=6]` | #3702 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3703 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=3, MATERIAL<=2, REL-L<=6) [RHS<=6]` | #3710, #3716, #3727, #3760, #3819, #3838 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3704 `SPAN <- (CLEAR-G<=6, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #3715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3770 `SPAN <- (LENGTH<=60, LOCATION<=1) [RHS<=6]` | #3706, #3771, #3816, #3841 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3745 `SPAN <- (ERECTED<=5, LANES<=0.6, LOCATION<=2, RIVER<=6, T-OR-D<=6) [RHS<=6]` | #3717, #3726, #3759, #3818 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #3786 `SPAN <- (ID<=1, LOCATION<=3, PURPOSE<=3, REL-L<=0, RIVER<=6, TYPE<=6) [RHS<=6]` | #3723, #3767, #3790 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #3734 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #3794 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3739 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #3741 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3753 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=2, T-OR-D<=6) [RHS<=6]` | #3761, #3764, #3822, #3823, #3850 | condizione ridondante × 5 |
| RHS=SPAN, soglia 6 | #3773 `SPAN <- (ERECTED<=5, ID<=1, LANES<=0.6, LOCATION<=3, REL-L<=1) [RHS<=6]` | #3774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3804 `SPAN <- (ID<=1, LENGTH<=60, TYPE<=5) [RHS<=6]` | #3803 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3805 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=1, PURPOSE<=6, TYPE<=6) [RHS<=6]` | #3827, #3836 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3810 `SPAN <- (ERECTED<=5, LANES<=0.6, LOCATION<=3, REL-L<=1, RIVER<=6) [RHS<=6]` | #3811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3833 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=3, REL-L<=1) [RHS<=6]` | #3834, #3840 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #4073 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=0, TYPE<=6) [RHS<=0]` | #3871, #3947, #3948, #3955, #4043, #4055, #4075 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #4084 `SPAN <- (ERECTED<=2, LENGTH<=10) [RHS<=0]` | #3879, #3899, #3900, #3961, #3962, #3976, #3986, #4008, #4048, #4078 | condizione ridondante × 10 |
| RHS=SPAN, soglia 0 | #3930 `SPAN <- (ERECTED<=2, LENGTH<=30, T-OR-D<=6) [RHS<=0]` | #3883, #4012 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #3887 `SPAN <- (ERECTED<=6, LANES<=0.6, LOCATION<=1, PURPOSE<=6, T-OR-D<=6) [RHS<=0]` | #3921, #3922, #3981, #3992, #4045, #4046 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #3891 `SPAN <- (CLEAR-G<=6, ID<=1, LENGTH<=0, LOCATION<=6) [RHS<=0]` | #4020 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #4085 `SPAN <- (ERECTED<=3, LENGTH<=0) [RHS<=0]` | #3977, #4022, #4072 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #4088 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #4130, #4142 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4091 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4160 `REL-L <- (ERECTED<=6, SPAN<=5, TYPE<=4) [RHS<=2]` | #4093, #4108, #4136, #4137, #4147, #4156, #4176, #4184, #4225 | condizione ridondante × 9 |
| RHS=REL-L, soglia 2 | #4159 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=6, SPAN<=6) [RHS<=2]` | #4096 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4230 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #4097, #4129 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4098 `REL-L <- (ID<=1, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #4139 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4208 `REL-L <- (ID<=1, LENGTH<=60, TYPE<=4) [RHS<=2]` | #4099 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4122 `REL-L <- (CLEAR-G<=6, LENGTH<=10, SPAN<=5, TYPE<=6) [RHS<=2]` | #4102, #4123 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4105 `REL-L <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #4151, #4168 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4121 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=6) [RHS<=2]` | #4111, #4190 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4125 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4114, #4165, #4179 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #4126 `REL-L <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4192 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4155 `REL-L <- (LENGTH<=60, MATERIAL<=4, RIVER<=6, TYPE<=5) [RHS<=2]` | #4215 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4163 `REL-L <- (LENGTH<=10, MATERIAL<=4, RIVER<=6) [RHS<=2]` | #4157, #4180, #4194, #4206, #4207 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #4203 `REL-L <- (ERECTED<=0, LOCATION<=4) [RHS<=2]` | #4161, #4191, #4227, #4228 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #4177 `REL-L <- (CLEAR-G<=6, LENGTH<=60, RIVER<=6, T-OR-D<=6) [RHS<=2]` | #4197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4193 `REL-L <- (LENGTH<=60, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #4185, #4236 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4237 `REL-L <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #4216, #4218 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #4246 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, T-OR-D<=6, TYPE<=5) [RHS<=1]` | #4320, #4427 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #4328 `REL-L <- (ID<=1, LENGTH<=0, TYPE<=5) [RHS<=1]` | #4270, #4327, #4365, #4439 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #4278 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=6, SPAN<=6, TYPE<=5) [RHS<=1]` | #4280, #4333, #4343, #4391, #4392, #4404, #4428, #4430 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4389 `REL-L <- (LENGTH<=0, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=1]` | #4338, #4348, #4405, #4416, #4419 | condizione ridondante × 5 |
| RHS=REL-L, soglia 0 | #4481 `REL-L <- (ID<=1, LENGTH<=0, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #4542, #4621, #4725 | condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #4592 `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=60, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #4593, #4648, #4737 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #4683 `REL-L <- (LENGTH<=0, PURPOSE<=6, SPAN<=3, TYPE<=5) [RHS<=0]` | #4619, #4622, #4714, #4726, #4736, #4755 | condizione ridondante × 6 |
| RHS=REL-L, soglia 0 | #4809 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #4729, #4810 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4851 `TYPE <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=6]` | #4824, #4828, #4853, #4861, #4870, #4877, #4878, #4885, #4896, #4902, #4910, #4918, #4930, #4939, #4962, #4967, #4970 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #4855 `TYPE <- (ERECTED<=0, PURPOSE<=6, REL-L<=0, T-OR-D<=6) [RHS<=6]` | #4859, #4884, #4887, #4891, #4928, #4949, #4995 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #4960 `TYPE <- (CLEAR-G<=6, ERECTED<=2, LENGTH<=20) [RHS<=6]` | #4862, #4905, #4955, #4965, #4986 | condizione ridondante × 5 |
| RHS=TYPE, soglia 6 | #4867 `TYPE <- (LENGTH<=20, LOCATION<=3, MATERIAL<=4) [RHS<=6]` | #4927, #4934, #4964 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #4879 `TYPE <- (LANES<=0.6, LENGTH<=60, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=6]` | #4936, #4971, #4992 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #4888 `TYPE <- (ID<=1, LENGTH<=20, REL-L<=1, SPAN<=5) [RHS<=6]` | #4889, #4994 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4932 `TYPE <- (ERECTED<=0, LANES<=0.6, REL-L<=0) [RHS<=6]` | #4899, #4912 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #4976 `TYPE <- (ID<=1, LOCATION<=1, REL-L<=0, SPAN<=5) [RHS<=6]` | #4998 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #5024 `TYPE <- (LANES<=0.6, LENGTH<=60, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=5]` | #5001, #5020, #5031, #5051 | condizione ridondante × 4 |
| RHS=TYPE, soglia 5 | #5003 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1) [RHS<=5]` | #5002, #5005, #5006, #5012, #5015, #5016, #5017, #5018, #5019, #5021, #5022, #5035, #5038, #5039, #5040, #5041, #5048, #5052 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=TYPE, soglia 0 | #5332 `TYPE <- (ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #5062, #5067, #5079, #5083, #5084, #5112, #5136, #5139, #5152, #5153, #5184, #5211, #5215, #5218, #5252, #5289, #5290, #5309, #5313, #5314, #5356, #5375 | condizione ridondante × 22 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 3230 | `MATERIAL <- (TYPE<=6) [RHS<=5]` | 454 |
| 3233 | `MATERIAL <- (SPAN<=6) [RHS<=5]` | 486 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 70.18%; il minimo è 70.18%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5381 a 4323 regole riduce il termine quadratico di circa **1.5 volte** ((5381/4323)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 3991 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_70_2/soglia_6/rfd_potate_bridges_70_2_soglia_6.csv`
