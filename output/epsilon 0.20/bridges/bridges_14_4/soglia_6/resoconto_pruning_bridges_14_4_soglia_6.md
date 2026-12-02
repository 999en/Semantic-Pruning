# Potatura semantica delle RFD — bridges_14_4, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_bridges.csv`
- Dataset: `bridges_14_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5381 |
| RFD dopo il pruning | 4795 |
| RFD rimosse | 586 |
| Riduzione | 10.9% |
| Gruppi (RHS, soglia RHS) | 38 |
| Cluster totali | 4795 |
| Cluster con più di una RFD | 84 |
| Cluster da una sola RFD | 4711 |
| RFD con donor set vuoto (non fuse) | 4670 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.26x |

## Lettura del risultato

La riduzione è 10.9% (586 regole su 5381). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 84 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=MATERIAL, soglia RHS=0. Cluster di 7 regole; rappresentante scelta: #3605 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, TYPE<=5) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3465 | `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, TYPE<=4) [RHS<=0]` | 4 | 8 | 0.6250 | 0.1250 | sbilanciata (somma distanze 0.6250 contro 0.3750) |
| 3599 | `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, REL-L<=1, TYPE<=6) [RHS<=0]` | 5 | 7 | 0.3750 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 3605 | `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, TYPE<=5) [RHS<=0]` | 4 | 7 | 0.3750 | 0.0000 | **rappresentante** |

La regola #3599 ha 5 attributi LHS contro 4 di #3605, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=CLEAR-G, soglia RHS=0. Cluster di 8 regole; rappresentante scelta: #2540 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=6) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 2540 | `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=6) [RHS<=0]` | 5 | 6 | 0.5000 | 0.0000 | **rappresentante** |
| 2541 | `CLEAR-G <- (LENGTH<=40, MATERIAL<=4, PURPOSE<=6, RIVER<=6, T-OR-D<=6) [RHS<=0]` | 5 | 6 | 0.5000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 2666 | `CLEAR-G <- (LENGTH<=40, LOCATION<=6, MATERIAL<=4, PURPOSE<=6, T-OR-D<=6) [RHS<=0]` | 5 | 5 | 0.8333 | 0.1667 | sbilanciata (somma distanze 0.8333 contro 0.5000) |
| 2752 | `CLEAR-G <- (LANES<=0.6, LENGTH<=60, LOCATION<=6, MATERIAL<=4, T-OR-D<=6) [RHS<=0]` | 5 | 5 | 0.8333 | 0.1667 | sbilanciata (somma distanze 0.8333 contro 0.5000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #2540 ha la somma di distanze minima (0.5000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #2666 (0.8333). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 6 | #754 `LOCATION <- (ERECTED<=5, LENGTH<=30, RIVER<=1) [RHS<=6]` | #747, #748, #749, #750, #752, #756, #765, #769, #771, #773, #779, #781, #785, #786, #789, #792, #798, #799, #801, #808, #810, #819, #821, #822, #823, #826, #829, #831, #833, #838, #839, #843, #844, #848, #856, #863, #864, #865, #866, #867, #869, #872, #874, #881, #883, #885, #888, #889, #896, #908, #917, #922, #927, #933 | condizione ridondante × 54 |
| RHS=LOCATION, soglia 6 | #876 `LOCATION <- (CLEAR-G<=6, LENGTH<=40, PURPOSE<=6, SPAN<=5, T-OR-D<=6, TYPE<=4) [RHS<=6]` | #759, #854, #855, #906 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 6 | #824 `LOCATION <- (ID<=1, LENGTH<=40, REL-L<=0, RIVER<=6, SPAN<=5, TYPE<=6) [RHS<=6]` | #762, #778, #875 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 6 | #868 `LOCATION <- (LENGTH<=60, REL-L<=0, SPAN<=5, T-OR-D<=6, TYPE<=3) [RHS<=6]` | #763, #770, #772, #774, #776, #777, #780, #784, #787, #790, #796, #797, #804, #809, #811, #820, #827, #830, #832, #834, #842, #847, #852, #862, #871, #878, #882, #884, #886, #893, #897, #905, #914, #915, #916, #918, #925 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #782 `LOCATION <- (LANES<=0.6, LENGTH<=60, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #873 `LOCATION <- (ERECTED<=3, LANES<=0.6, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #935 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1038 `LOCATION <- (CLEAR-G<=6, LENGTH<=30, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=5]` | #938, #968, #1016, #1083 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1022 `LOCATION <- (LANES<=0.6, LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=5]` | #940, #944, #945, #948, #949, #954, #959, #961, #963, #966, #967, #970, #972, #977, #980, #981, #985, #987, #991, #992, #993, #994, #995, #999, #1000, #1001, #1002, #1012, #1013, #1015, #1018, #1020, #1024, #1025, #1026, #1027, #1032, #1033, #1035, #1043, #1049, #1050, #1054, #1056, #1057, #1058, #1062, #1063, #1064, #1067, #1069, #1070, #1071, #1074, #1075, #1076, #1077, #1078, #1079, #1081, #1084 | condizione ridondante × 58; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 5 | #1045 `LOCATION <- (ERECTED<=1, ID<=1, LANES<=0.6, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=5]` | #1005, #1040, #1041, #1042 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 4 | #1090 `LOCATION <- (ERECTED<=6, LENGTH<=20, RIVER<=6) [RHS<=4]` | #1087, #1088, #1091, #1092, #1093, #1095, #1098, #1099, #1100, #1101, #1102, #1103, #1104, #1110, #1111, #1112, #1113, #1114, #1115, #1120, #1121, #1123, #1124, #1125, #1127, #1128, #1129, #1132, #1133, #1134 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #1395 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, TYPE<=6) [RHS<=6]` | #1383, #1389, #1392, #1397, #1404, #1409 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #1413 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #1414, #1422, #1423, #1428, #1429, #1430, #1431, #1433, #1435, #1437, #1438, #1439 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1472 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #1454, #1474, #1475, #1477, #1481, #1482, #1484, #1488, #1492, #1494, #1510, #1515, #1518, #1519, #1520, #1522, #1523, #1556, #1557, #1600, #1642, #1644, #1645, #1651, #1652, #1653, #1654, #1655, #1657, #1660, #1666, #1667, #1668, #1695, #1718, #1719, #1724, #1725, #1727, #1728, #1733, #1739, #1740, #1754, #1759, #1760, #1795, #1796, #1798, #1803, #1804, #1805, #1828, #1829, #1831, #1832 | condizione ridondante × 55; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1601 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=6, T-OR-D<=6) [RHS<=0]` | #1487 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1678 `PURPOSE <- (ID<=1, LANES<=0.6, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #1639, #1764 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #2132 `LANES <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LOCATION<=6, TYPE<=6) [RHS<=0]` | #2031, #2032, #2100, #2355 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #2051 `LANES <- (CLEAR-G<=6, ERECTED<=6, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2040, #2066, #2131, #2291, #2367 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #2272 `LANES <- (CLEAR-G<=6, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #2369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2841 `CLEAR-G <- (ERECTED<=6, LENGTH<=0) [RHS<=0]` | #2392, #2410, #2411, #2422, #2431, #2438, #2442, #2450, #2508, #2511, #2517, #2531, #2534, #2620, #2628, #2686, #2688, #2689, #2782, #2783, #2787, #2788, #2801, #2821 | condizione ridondante × 24 |
| RHS=CLEAR-G, soglia 0 | #2393 `CLEAR-G <- (LENGTH<=60, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2394, #2396, #2432, #2435, #2469, #2472, #2543, #2568, #2577, #2674, #2675, #2694, #2697 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=CLEAR-G, soglia 0 | #2407 `CLEAR-G <- (LENGTH<=20, LOCATION<=0, TYPE<=6) [RHS<=0]` | #2395, #2446, #2451, #2471, #2473, #2474, #2518, #2557, #2625, #2630, #2632, #2634, #2755, #2768, #2769, #2794, #2795, #2796, #2834, #2835, #2839 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2401 `CLEAR-G <- (ID<=1, LENGTH<=40, RIVER<=6, SPAN<=5) [RHS<=0]` | #2398, #2399, #2445, #2467, #2483, #2502, #2525, #2529, #2537, #2558, #2559, #2580, #2593, #2646, #2650, #2659, #2677, #2695, #2710, #2758, #2759, #2822, #2833 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #2449 `CLEAR-G <- (ERECTED<=3, ID<=1, LANES<=0.6, LOCATION<=1) [RHS<=0]` | #2403, #2412, #2496, #2575, #2638, #2642, #2735, #2745 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #2430 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=0]` | #2513, #2538, #2647, #2703, #2793, #2809 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2621 `CLEAR-G <- (ERECTED<=6, LENGTH<=30, TYPE<=6) [RHS<=0]` | #2456, #2459, #2484, #2494, #2507, #2510, #2512, #2527, #2533, #2545, #2622, #2644, #2651, #2661, #2662, #2690, #2737, #2786, #2802, #2803, #2820 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2495 `CLEAR-G <- (LENGTH<=40, MATERIAL<=4, SPAN<=5, T-OR-D<=6, TYPE<=6) [RHS<=0]` | #2691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2509 `CLEAR-G <- (ID<=1, LENGTH<=40, MATERIAL<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #2641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2535 `CLEAR-G <- (LANES<=0.6, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #2549 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2540 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=6) [RHS<=0]` | #2541, #2666, #2685, #2752, #2760, #2761, #2807 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2; condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2544 `CLEAR-G <- (LENGTH<=30, MATERIAL<=4, RIVER<=6, T-OR-D<=6, TYPE<=6) [RHS<=0]` | #2676 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2569 `CLEAR-G <- (LENGTH<=60, LOCATION<=2, MATERIAL<=4, T-OR-D<=6) [RHS<=0]` | #2665 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2570 `CLEAR-G <- (LENGTH<=30, LOCATION<=3, MATERIAL<=4, T-OR-D<=6) [RHS<=0]` | #2731 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2790 `CLEAR-G <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #2842 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2920 `T-OR-D <- (CLEAR-G<=6, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #3195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #3229 `MATERIAL <- (T-OR-D<=6) [RHS<=5]` | #3233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #3236 `MATERIAL <- (ID<=2, LOCATION<=2, REL-L<=0) [RHS<=5]` | #3239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #3240 `MATERIAL <- (CLEAR-G<=6, ID<=1, LOCATION<=2) [RHS<=5]` | #3237 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3245 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60) [RHS<=3]` | #3274 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3293 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, REL-L<=0) [RHS<=3]` | #3252, #3270, #3282, #3316, #3348 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #3253 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=1) [RHS<=3]` | #3255, #3256, #3257, #3287, #3347 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #3350 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=40, REL-L<=0) [RHS<=3]` | #3266 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3313 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #3276 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3278 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, SPAN<=5) [RHS<=3]` | #3321, #3326, #3343, #3344 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #3296 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, REL-L<=0, SPAN<=5) [RHS<=3]` | #3338 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3363 `MATERIAL <- (ERECTED<=6, LENGTH<=20) [RHS<=3]` | #3300 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3354 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, TYPE<=6) [RHS<=3]` | #3319 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3559 `MATERIAL <- (CLEAR-G<=6, LOCATION<=0, REL-L<=0, TYPE<=4) [RHS<=0]` | #3377, #3378, #3542, #3552, #3600, #3665 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #3393 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #3408, #3563, #3589 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3395 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=60, REL-L<=0, TYPE<=5) [RHS<=0]` | #3459, #3502, #3527 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #3398 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #3526, #3620 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3669 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, TYPE<=5) [RHS<=0]` | #3418, #3466 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3455 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #3495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3513 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, REL-L<=1, RIVER<=6) [RHS<=0]` | #3463, #3464, #3551, #3590 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3605 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, TYPE<=5) [RHS<=0]` | #3465, #3489, #3560, #3561, #3599, #3680 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=MATERIAL, soglia 0 | #3642 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #3468, #3469, #3659, #3660 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #3512 `MATERIAL <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=0]` | #3470, #3485, #3514, #3568, #3619, #3656, #3673 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3479 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=20, RIVER<=6, SPAN<=5) [RHS<=0]` | #3504, #3627, #3628, #3629 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3562 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #3645, #3652 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3791 `SPAN <- (LANES<=0.6, LOCATION<=0, MATERIAL<=2, T-OR-D<=6) [RHS<=6]` | #3688, #3736, #3758, #3768, #3826, #3836 | condizione ridondante × 6 |
| RHS=SPAN, soglia 6 | #3734 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #3691, #3708, #3740, #3741, #3742, #3794, #3803, #3804, #3828, #3829, #3849 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3695 `SPAN <- (ERECTED<=5, LANES<=0.6, LOCATION<=1) [RHS<=6]` | #3713, #3731, #3750, #3774, #3798, #3837, #3839, #3850 | condizione ridondante × 8 |
| RHS=SPAN, soglia 6 | #3700 `SPAN <- (LENGTH<=40, PURPOSE<=6, RIVER<=6) [RHS<=6]` | #3719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3783 `SPAN <- (CLEAR-G<=6, ERECTED<=0, LOCATION<=6) [RHS<=6]` | #3702 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3833 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=3, REL-L<=1) [RHS<=6]` | #3703, #3811, #3834 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3753 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=2, T-OR-D<=6) [RHS<=6]` | #3745, #3818, #3819, #3840 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #3793 `SPAN <- (CLEAR-G<=6, LOCATION<=0, MATERIAL<=2, PURPOSE<=6, T-OR-D<=6) [RHS<=6]` | #3827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 4 | #3851 `SPAN <- (ERECTED<=1, ID<=1, LENGTH<=60) [RHS<=4]` | #3852 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #3976 `SPAN <- (ERECTED<=2, LANES<=0.6, LENGTH<=60) [RHS<=0]` | #3879, #3913, #3961, #3986, #4023, #4025, #4047, #4061, #4066, #4072 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4088 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #4130, #4142, #4204 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4091 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4200 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=6, T-OR-D<=6) [RHS<=2]` | #4093 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4100 `REL-L <- (CLEAR-G<=6, LANES<=0.6, RIVER<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4122 `REL-L <- (CLEAR-G<=6, LENGTH<=10, SPAN<=5, TYPE<=6) [RHS<=2]` | #4102, #4123, #4165 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4106 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4177, #4197 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4116 `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4128, #4198 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4141 `REL-L <- (ERECTED<=6, LOCATION<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4149 `REL-L <- (ERECTED<=5, LOCATION<=4, MATERIAL<=4, T-OR-D<=6) [RHS<=2]` | #4225 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4202 `REL-L <- (ERECTED<=5, LOCATION<=1) [RHS<=2]` | #4156, #4186, #4189, #4229 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #4380 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, SPAN<=5) [RHS<=1]` | #4246, #4320, #4427 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #4435 `REL-L <- (ERECTED<=5, LOCATION<=1, TYPE<=5) [RHS<=1]` | #4265, #4266, #4267, #4280, #4300, #4301, #4302, #4340, #4341, #4351, #4401, #4410, #4428, #4430 | condizione ridondante × 14 |
| RHS=REL-L, soglia 0 | #4644 `REL-L <- (CLEAR-G<=6, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #4770, #4771 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #4860 `TYPE <- (ERECTED<=0, ID<=1, LENGTH<=60) [RHS<=6]` | #4859, #4865, #4880, #4885, #4892, #4945 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #4861 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #4887, #4901, #4902, #4908, #4949, #4970, #4976, #4995 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 5 | #5032 `TYPE <- (CLEAR-G<=6, ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=6) [RHS<=5]` | #5014, #5036, #5046, #5047 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 3227 | `MATERIAL <- (LANES<=0.6) [RHS<=5]` | 60 |
| 3233 | `MATERIAL <- (SPAN<=6) [RHS<=5]` | 89 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 63.29%; il minimo è 63.29%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5381 a 4795 regole riduce il termine quadratico di circa **1.3 volte** ((5381/4795)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 4670 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_14_4/soglia_6/rfd_potate_bridges_14_4_soglia_6.csv`
