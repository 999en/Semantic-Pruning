# Potatura semantica delle RFD — bridges_28_5, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_bridges.csv`
- Dataset: `bridges_28_5.csv`
- Tolleranza sulle coperture: epsilon = 0.3
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5381 |
| RFD dopo il pruning | 4639 |
| RFD rimosse | 742 |
| Riduzione | 13.8% |
| Gruppi (RHS, soglia RHS) | 38 |
| Cluster totali | 4639 |
| Cluster con più di una RFD | 96 |
| Cluster da una sola RFD | 4543 |
| RFD con donor set vuoto (non fuse) | 4489 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.35x |

## Lettura del risultato

La riduzione è 13.8% (742 regole su 5381). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 96 cluster fusi la copertura reciproca minima è 0.7143, sopra la soglia 0.70.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=SPAN, soglia RHS=6. Cluster di 4 regole; rappresentante scelta: #3718 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=6) [RHS<=6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3705 | `SPAN <- (ERECTED<=3, ID<=1, LANES<=0.6, MATERIAL<=2, PURPOSE<=6, REL-L<=6, RIVER<=6) [RHS<=6]` | 7 | 4 | 0.2500 | 0.0000 | condizione ridondante (2 attributo/i in più del rappresentante) |
| 3718 | `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=6) [RHS<=6]` | 5 | 5 | 0.2500 | 0.0000 | **rappresentante** |

La regola #3705 ha 7 attributi LHS contro 5 di #3718, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Nessun cluster con estremi numerici tra regole a parità di dimensionalità: non c'è un esempio del Criterio 2.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 5 | #951 `LOCATION <- (LANES<=0.6, LENGTH<=10, RIVER<=6) [RHS<=5]` | #960, #976, #1014, #1049, #1053 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 5 | #1082 `LOCATION <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=10, PURPOSE<=6, TYPE<=5) [RHS<=5]` | #1016, #1083 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #1089 `LOCATION <- (ERECTED<=6, ID<=1, LENGTH<=60, PURPOSE<=6, TYPE<=5) [RHS<=4]` | #1092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #1161 `LOCATION <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=0, RIVER<=6) [RHS<=3]` | #1200, #1212 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 2 | #1253 `LOCATION <- (CLEAR-G<=6, ID<=1, LENGTH<=0, RIVER<=6, TYPE<=5) [RHS<=2]` | #1270, #1275, #1288 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #1411 `PURPOSE <- (ERECTED<=2, LOCATION<=2, MATERIAL<=2, REL-L<=0, T-OR-D<=6) [RHS<=6]` | #1381, #1382, #1408, #1412 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #1393 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, T-OR-D<=6, TYPE<=6) [RHS<=6]` | #1383, #1384, #1388, #1389, #1390, #1404 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #1413 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #1415, #1417, #1420, #1421, #1424, #1425, #1427, #1428, #1431, #1433, #1441 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #1450 `PURPOSE <- (ERECTED<=2, LANES<=0.6, LOCATION<=2, REL-L<=0, SPAN<=5, T-OR-D<=6) [RHS<=0]` | #1442, #1443, #1495, #1511, #1548, #1633, #1634, #1688, #1708, #1710, #1713, #1770 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #1479 `PURPOSE <- (ERECTED<=0, MATERIAL<=4, RIVER<=6, TYPE<=4) [RHS<=0]` | #1445 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1474 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #1446, #1477, #1492, #1494, #1497, #1499, #1504, #1509, #1510, #1539, #1545, #1572, #1612, #1627, #1636, #1637, #1657, #1662, #1668, #1672, #1673, #1716, #1731, #1759, #1760, #1820, #1829, #1839, #1840 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #1538 `PURPOSE <- (ERECTED<=5, LOCATION<=5, MATERIAL<=4, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #1447, #1594, #1609, #1611, #1613, #1614, #1626 | condizione ridondante × 7 |
| RHS=PURPOSE, soglia 0 | #1578 `PURPOSE <- (ERECTED<=2, LOCATION<=5, REL-L<=0, SPAN<=3, T-OR-D<=6) [RHS<=0]` | #1449, #1547, #1703, #1774 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #1579 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=5, T-OR-D<=6) [RHS<=0]` | #1451, #1486, #1503, #1512, #1516, #1534, #1689, #1697, #1704, #1707, #1775 | condizione ridondante × 11 |
| RHS=PURPOSE, soglia 0 | #1580 `PURPOSE <- (ERECTED<=1, LOCATION<=5, REL-L<=0, SPAN<=5, T-OR-D<=6) [RHS<=0]` | #1452, #1733, #1776, #1818 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1456 `PURPOSE <- (ERECTED<=0, LANES<=0.6, REL-L<=0, T-OR-D<=6) [RHS<=0]` | #1466, #1467, #1468, #1480, #1484, #1487, #1488, #1519, #1526, #1528, #1529, #1549, #1552, #1554, #1556, #1557, #1576, #1595, #1600, #1601, #1608, #1629, #1630, #1635, #1641, #1651, #1652, #1654, #1665, #1666, #1671, #1709, #1741, #1746, #1761, #1783, #1800, #1803, #1809, #1812, #1833, #1841 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=PURPOSE, soglia 0 | #1682 `PURPOSE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=0, RIVER<=6) [RHS<=0]` | #1470, #1506, #1550, #1559, #1753, #1773, #1810, #1821 | condizione ridondante × 8 |
| RHS=PURPOSE, soglia 0 | #1471 `PURPOSE <- (ERECTED<=0, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #1478, #1644, #1794, #1795 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #1472 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #1475, #1718, #1828 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #1473 `PURPOSE <- (ERECTED<=0, LOCATION<=6, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #1485, #1551, #1638, #1676, #1730, #1817, #1830 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1711 `PURPOSE <- (ERECTED<=2, LOCATION<=5, MATERIAL<=2, REL-L<=0, SPAN<=5, T-OR-D<=6) [RHS<=0]` | #1513, #1514, #1712 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1527 `PURPOSE <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, REL-L<=6) [RHS<=0]` | #1687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1819 `PURPOSE <- (ERECTED<=2, LOCATION<=5, REL-L<=0, SPAN<=3, TYPE<=5) [RHS<=0]` | #1592 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1678 `PURPOSE <- (ID<=1, LANES<=0.6, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #1639, #1659, #1660, #1764, #1797, #1831 | condizione ridondante × 6 |
| RHS=PURPOSE, soglia 0 | #1719 `PURPOSE <- (ERECTED<=1, LOCATION<=5, MATERIAL<=4, SPAN<=6, TYPE<=4) [RHS<=0]` | #1655 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1679 `PURPOSE <- (ID<=1, LANES<=0.6, LOCATION<=1, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #1661 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 50 | #1845 `LENGTH <- (ID<=1, LOCATION<=0, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=50]` | #1842, #1843, #1844, #1847, #1848, #1849, #1850, #1851, #1852 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2132 `LANES <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LOCATION<=6, TYPE<=6) [RHS<=0]` | #2031, #2032, #2100, #2355 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #2066 `LANES <- (CLEAR-G<=6, ERECTED<=6, LENGTH<=60, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=0]` | #2131 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2134 `LANES <- (CLEAR-G<=6, ID<=1, LOCATION<=0, PURPOSE<=6, REL-L<=6, T-OR-D<=6) [RHS<=0]` | #2086 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #2272 `LANES <- (CLEAR-G<=6, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #2369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2503 `CLEAR-G <- (LENGTH<=60, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #2391, #2427, #2454, #2744 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2392 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #2422, #2455, #2512 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2415 `CLEAR-G <- (ERECTED<=5, LENGTH<=60, RIVER<=1) [RHS<=0]` | #2394, #2399, #2416, #2417, #2419, #2432, #2433, #2443, #2457, #2468, #2469, #2476, #2477, #2486, #2529, #2530, #2543, #2548, #2558, #2566, #2572, #2573, #2577, #2581, #2589, #2591, #2592, #2612, #2614, #2646, #2654, #2656, #2673, #2695, #2698, #2699, #2701, #2707, #2728, #2733, #2741, #2746, #2748, #2758, #2759, #2762, #2767, #2781, #2799, #2812, #2816, #2829, #2830 | condizione ridondante × 48; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #2412 `CLEAR-G <- (ID<=1, LANES<=0.6, LOCATION<=1, MATERIAL<=4, TYPE<=6) [RHS<=0]` | #2408, #2458, #2478, #2629 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2450 `CLEAR-G <- (LENGTH<=0, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #2410, #2431, #2438, #2508, #2509, #2510, #2511, #2534, #2620, #2622, #2661, #2662, #2688, #2691, #2737, #2786, #2787, #2788, #2803, #2820 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2411 `CLEAR-G <- (ERECTED<=6, LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #2460, #2507, #2517, #2533, #2641, #2651, #2675, #2761 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2613 `CLEAR-G <- (LENGTH<=50, LOCATION<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #2418, #2437, #2439, #2444, #2459, #2481, #2482, #2514, #2521, #2551, #2553, #2588, #2590, #2706, #2708, #2734, #2752, #2754, #2760, #2764, #2813 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2485 `CLEAR-G <- (LENGTH<=60, LOCATION<=6, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #2436, #2480, #2498, #2499, #2506, #2519, #2526, #2540, #2550, #2552, #2554, #2564, #2576, #2586, #2597, #2618, #2663, #2681, #2682, #2704, #2711, #2712, #2722, #2729, #2747, #2751, #2800, #2807 | condizione ridondante × 28 |
| RHS=CLEAR-G, soglia 0 | #2841 `CLEAR-G <- (ERECTED<=6, LENGTH<=0) [RHS<=0]` | #2442, #2484, #2531, #2545, #2644, #2690, #2783, #2802, #2821 | condizione ridondante × 9 |
| RHS=CLEAR-G, soglia 0 | #2535 `CLEAR-G <- (LANES<=0.6, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #2501, #2532, #2549, #2556, #2642, #2671, #2672, #2679, #2680, #2709, #2797, #2805 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2631 `CLEAR-G <- (LENGTH<=10, LOCATION<=6, MATERIAL<=2) [RHS<=0]` | #2504, #2523, #2546, #2563, #2568, #2639, #2693, #2694, #2696, #2697, #2724, #2753, #2757 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2505 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #2547, #2579, #2611, #2743 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2621 `CLEAR-G <- (ERECTED<=6, LENGTH<=30, TYPE<=6) [RHS<=0]` | #2527, #2628, #2782 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2792 `CLEAR-G <- (LENGTH<=60, LOCATION<=4, MATERIAL<=2, REL-L<=1, RIVER<=6) [RHS<=0]` | #2596 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2801 `CLEAR-G <- (ERECTED<=6, LENGTH<=60, SPAN<=5, TYPE<=3) [RHS<=0]` | #2689 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2732 `CLEAR-G <- (LANES<=0.6, LENGTH<=60, REL-L<=0, RIVER<=1, TYPE<=6) [RHS<=0]` | #2791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2848 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #2851, #2877, #2879, #2884, #2889, #2892, #2922, #2923, #2958, #2962, #2969, #2990, #2992, #3014, #3047, #3048, #3049, #3056, #3082, #3083, #3096, #3099, #3118, #3119, #3165, #3167, #3190, #3197, #3198, #3204, #3205, #3224 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #2857 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=4, PURPOSE<=6, REL-L<=6, TYPE<=5) [RHS<=0]` | #2935, #3038, #3157 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2858 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=6, PURPOSE<=6, REL-L<=6, TYPE<=4) [RHS<=0]` | #2870, #2936, #3158 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2908 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=6, SPAN<=6) [RHS<=0]` | #2867, #2880, #2882, #2932, #2948, #2951, #2977, #2986, #2988, #3001, #3003, #3059, #3150 | condizione ridondante × 13 |
| RHS=T-OR-D, soglia 0 | #2968 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=1) [RHS<=0]` | #2881, #2931, #2949, #2950, #3011, #3041, #3042, #3043, #3058, #3061, #3069, #3070, #3098, #3103, #3146, #3161, #3175, #3187, #3188, #3189 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2910 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #2953 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2911 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #3105 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3170 `T-OR-D <- (ERECTED<=6, ID<=1, LOCATION<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #2921 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3039 `T-OR-D <- (ID<=1, LANES<=0.6, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #3066 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #3228 `MATERIAL <- (ERECTED<=6, LOCATION<=6) [RHS<=5]` | #3243 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #3229 `MATERIAL <- (T-OR-D<=6) [RHS<=5]` | #3233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #3235 `MATERIAL <- (ID<=1, LOCATION<=3, REL-L<=0) [RHS<=5]` | #3240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3246 `MATERIAL <- (ID<=1, LENGTH<=60, LOCATION<=6, REL-L<=0) [RHS<=3]` | #3255, #3257, #3265, #3266, #3287, #3296, #3297, #3306, #3314, #3328, #3335, #3358, #3360 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 3 | #3342 `MATERIAL <- (ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0) [RHS<=3]` | #3249, #3267, #3275, #3283, #3295, #3307, #3331, #3341, #3349 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 3 | #3252 `MATERIAL <- (CLEAR-G<=6, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #3282, #3316, #3348 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3253 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=1) [RHS<=3]` | #3254, #3354 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #3377 `MATERIAL <- (CLEAR-G<=6, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #3378, #3542, #3600, #3665 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3573 `MATERIAL <- (ID<=1, LENGTH<=60, LOCATION<=4, TYPE<=5) [RHS<=0]` | #3395, #3441, #3448, #3455, #3501, #3511, #3604, #3634, #3635, #3637, #3638, #3640, #3647, #3657, #3674 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #3559 `MATERIAL <- (CLEAR-G<=6, LOCATION<=0, REL-L<=0, TYPE<=4) [RHS<=0]` | #3552 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3795 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #3686, #3689, #3692, #3694, #3696, #3697, #3699, #3701, #3709, #3710, #3712, #3713, #3714, #3716, #3717, #3722, #3723, #3726, #3727, #3731, #3732, #3733, #3737, #3738, #3743, #3744, #3746, #3748, #3749, #3750, #3752, #3754, #3755, #3759, #3763, #3764, #3765, #3766, #3767, #3773, #3774, #3775, #3776, #3777, #3778, #3780, #3781, #3786, #3787, #3788, #3789, #3790, #3792, #3798, #3799, #3801, #3802, #3806, #3807, #3808, #3809, #3812, #3814, #3815, #3821, #3822, #3823, #3824, #3832, #3837, #3838, #3850 | condizione ridondante × 72 |
| RHS=SPAN, soglia 6 | #3791 `SPAN <- (LANES<=0.6, LOCATION<=0, MATERIAL<=2, T-OR-D<=6) [RHS<=6]` | #3688, #3826, #3827, #3836 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #3734 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #3691, #3708, #3828, #3829 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #3693 `SPAN <- (ID<=1, LENGTH<=50, PURPOSE<=6) [RHS<=6]` | #3794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3783 `SPAN <- (CLEAR-G<=6, ERECTED<=0, LOCATION<=6) [RHS<=6]` | #3702, #3703, #3745, #3753, #3810, #3811, #3813, #3818, #3819, #3833, #3834, #3840 | condizione ridondante × 12 |
| RHS=SPAN, soglia 6 | #3718 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=6) [RHS<=6]` | #3705, #3720, #3721 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #3724 `SPAN <- (ERECTED<=0, RIVER<=6) [RHS<=6]` | #3747, #3797, #3843 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #3725 `SPAN <- (ERECTED<=3, LOCATION<=6, PURPOSE<=3, REL-L<=0, RIVER<=6) [RHS<=6]` | #3760, #3761, #3762 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #3735 `SPAN <- (CLEAR-G<=6, LOCATION<=0, PURPOSE<=6, T-OR-D<=6, TYPE<=4) [RHS<=6]` | #3736, #3758, #3768, #3769 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=SPAN, soglia 6 | #3849 `SPAN <- (ERECTED<=6, LENGTH<=60) [RHS<=6]` | #3740 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3782 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=6, TYPE<=4) [RHS<=6]` | #3772, #3820, #3848 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #3785 `SPAN <- (ERECTED<=4, ID<=1, LANES<=0.6, MATERIAL<=2, PURPOSE<=6, RIVER<=6, T-OR-D<=6) [RHS<=6]` | #3817, #3847 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 4 | #3851 `SPAN <- (ERECTED<=1, ID<=1, LENGTH<=60) [RHS<=4]` | #3852 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #3861 `SPAN <- (ERECTED<=0, LANES<=0.6, LOCATION<=2) [RHS<=0]` | #3857, #3858, #3867, #3868, #3869, #3872, #3874, #3875, #3876, #3877, #3878, #3884, #3889, #3892, #3893, #3895, #3896, #3897, #3903, #3904, #3906, #3907, #3908, #3909, #3916, #3919, #3920, #3925, #3926, #3931, #3932, #3933, #3934, #3935, #3936, #3938, #3943, #3944, #3951, #3957, #3958, #3959, #3960, #3965, #3966, #3967, #3972, #3978, #3982, #3984, #3995, #3997, #4001, #4002, #4005, #4018, #4019, #4028, #4034, #4037, #4041, #4042, #4051, #4056, #4057, #4069, #4077, #4080, #4082, #4087 | condizione ridondante × 66; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=SPAN, soglia 0 | #3976 `SPAN <- (ERECTED<=2, LANES<=0.6, LENGTH<=60) [RHS<=0]` | #3879, #3913, #3961, #4023, #4025, #4047, #4061, #4072 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #3912 `SPAN <- (ERECTED<=0, ID<=1, LANES<=0.6, RIVER<=6) [RHS<=0]` | #3923, #3993, #4011, #4031, #4038, #4044 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #3950 `SPAN <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LOCATION<=6) [RHS<=0]` | #3963, #3971, #3974, #3980, #3983, #3988, #3996, #4010, #4033, #4054, #4067, #4079, #4081, #4086 | condizione ridondante × 14 |
| RHS=SPAN, soglia 0 | #4009 `SPAN <- (CLEAR-G<=6, ERECTED<=2, ID<=1, LOCATION<=6, MATERIAL<=4, PURPOSE<=3, REL-L<=0, RIVER<=6, TYPE<=6) [RHS<=0]` | #4065 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4088 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #4130, #4142 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4091 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4100 `REL-L <- (CLEAR-G<=6, LANES<=0.6, RIVER<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4122 `REL-L <- (CLEAR-G<=6, LENGTH<=10, SPAN<=5, TYPE<=6) [RHS<=2]` | #4102, #4123, #4165 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4106 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4177, #4197 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4116 `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4128, #4198 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4215 `REL-L <- (CLEAR-G<=6, LENGTH<=60, RIVER<=6, TYPE<=5) [RHS<=2]` | #4151, #4236 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #4380 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, SPAN<=5) [RHS<=1]` | #4246, #4320, #4427 | condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #4526 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=1, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #4710, #4727, #4745 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4644 `REL-L <- (CLEAR-G<=6, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #4771 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4932 `TYPE <- (ERECTED<=0, LANES<=0.6, REL-L<=0) [RHS<=6]` | #4855, #4891, #4928 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #4899 `TYPE <- (ERECTED<=0, LANES<=0.6, PURPOSE<=6, T-OR-D<=6) [RHS<=6]` | #4885, #4912 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 3229 | `MATERIAL <- (T-OR-D<=6) [RHS<=5]` | 168 |
| 3230 | `MATERIAL <- (TYPE<=6) [RHS<=5]` | 98 |

Copertura: Cov(A→B) = 44.58%, Cov(B→A) = 78.72%; il minimo è 44.58%, sotto la soglia 70%. Le soglie selezionano donatori troppo diversi: restano separate.


## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5381 a 4639 regole riduce il termine quadratico di circa **1.3 volte** ((5381/4639)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 4489 regole hanno donor set vuoto: nessuna coppia asimmetrica soddisfa il LHS, oppure il RHS non ha valori mancanti su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/epsilon 0.30/bridges/bridges_28_5/soglia_6/rfd_potate_bridges_28_5_soglia_6.csv`
