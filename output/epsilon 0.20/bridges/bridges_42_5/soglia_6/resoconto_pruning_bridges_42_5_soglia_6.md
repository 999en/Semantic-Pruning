# Potatura semantica delle RFD — bridges_42_5, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_bridges.csv`
- Dataset: `bridges_42_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5381 |
| RFD dopo il pruning | 4603 |
| RFD rimosse | 778 |
| Riduzione | 14.5% |
| Gruppi (RHS, soglia RHS) | 38 |
| Cluster totali | 4603 |
| Cluster con più di una RFD | 133 |
| Cluster da una sola RFD | 4470 |
| RFD con donor set vuoto (non fuse) | 4391 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.37x |

## Lettura del risultato

La riduzione è 14.5% (778 regole su 5381). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 133 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=TYPE, soglia RHS=5. Cluster di 14 regole; rappresentante scelta: #5023 `TYPE <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, MATERIAL<=4, REL-L<=1) [RHS<=5]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 5004 | `TYPE <- (LANES<=0.6, LENGTH<=60, LOCATION<=6, MATERIAL<=4, REL-L<=1, RIVER<=6, T-OR-D<=6) [RHS<=5]` | 7 | 5 | 0.5000 | 0.0000 | condizione ridondante (2 attributo/i in più del rappresentante) |
| 5023 | `TYPE <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, MATERIAL<=4, REL-L<=1) [RHS<=5]` | 5 | 5 | 0.5000 | 0.0000 | **rappresentante** |
| 5024 | `TYPE <- (LANES<=0.6, LENGTH<=60, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=5]` | 5 | 4 | 0.6000 | 0.0000 | sbilanciata (somma distanze 0.6000 contro 0.5000) |

La regola #5004 ha 7 attributi LHS contro 5 di #5023, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=TYPE, soglia RHS=5. Cluster di 14 regole; rappresentante scelta: #5023 `TYPE <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, MATERIAL<=4, REL-L<=1) [RHS<=5]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 5023 | `TYPE <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, MATERIAL<=4, REL-L<=1) [RHS<=5]` | 5 | 5 | 0.5000 | 0.0000 | **rappresentante** |
| 5024 | `TYPE <- (LANES<=0.6, LENGTH<=60, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=5]` | 5 | 4 | 0.6000 | 0.0000 | sbilanciata (somma distanze 0.6000 contro 0.5000) |
| 5034 | `TYPE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, LOCATION<=4, REL-L<=1) [RHS<=5]` | 5 | 6 | 2.1000 | 0.1667 | sbilanciata (somma distanze 2.1000 contro 0.5000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #5023 ha la somma di distanze minima (0.5000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #5034 (2.1000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 6 | #835 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #750, #757, #759, #765, #787, #809, #810, #811, #822, #826, #832, #833, #834, #847, #848, #854, #855, #876, #884, #885, #914, #917, #925 | condizione ridondante × 23 |
| RHS=LOCATION, soglia 5 | #958 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=5]` | #938, #940, #944, #954, #957, #962, #972, #987, #991, #995, #1001, #1018, #1021, #1024, #1025, #1027, #1038, #1054, #1055, #1056, #1063, #1064, #1067, #1069, #1070, #1071 | condizione ridondante × 26 |
| RHS=LOCATION, soglia 3 | #1154 `LOCATION <- (LENGTH<=0, RIVER<=6, SPAN<=5, TYPE<=4) [RHS<=3]` | #1147, #1166, #1180, #1187 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #1380 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #1388, #1390, #1392, #1395, #1402 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #1423 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #1417, #1427, #1430 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1574 `PURPOSE <- (ID<=1, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #1444, #1489, #1531, #1588, #1589, #1605, #1615, #1616, #1670, #1674, #1675, #1701, #1738, #1747, #1748, #1778, #1787, #1806, #1825 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 0 | #1448 `PURPOSE <- (ID<=1, LANES<=0.6, LENGTH<=60, LOCATION<=4) [RHS<=0]` | #1693, #1798, #1824 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #1751 `PURPOSE <- (LANES<=0.6, LENGTH<=20, LOCATION<=4, REL-L<=1) [RHS<=0]` | #1453, #1700, #1814 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1481 `PURPOSE <- (ERECTED<=2, ID<=1, LANES<=0.6, LOCATION<=4, MATERIAL<=2) [RHS<=0]` | #1454, #1486, #1509, #1515, #1516, #1545, #1642, #1689, #1695, #1707, #1727, #1728, #1731, #1754 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #1550 `PURPOSE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=10, RIVER<=6, TYPE<=5) [RHS<=0]` | #1470, #1669, #1767, #1773, #1810 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #1506 `PURPOSE <- (CLEAR-G<=6, ID<=1, LENGTH<=10, RIVER<=6, TYPE<=5) [RHS<=0]` | #1541, #1542, #1559, #1597, #1732, #1753, #1792, #1821 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #1607 `PURPOSE <- (LANES<=0.6, LENGTH<=60, LOCATION<=0) [RHS<=0]` | #1527, #1680, #1687, #1749 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #1563 `PURPOSE <- (LANES<=0.6, LENGTH<=20, LOCATION<=4, MATERIAL<=4) [RHS<=0]` | #1532, #1838 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1755 `PURPOSE <- (LANES<=0.6, LENGTH<=20, REL-L<=0, TYPE<=5) [RHS<=0]` | #1537 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1540 `PURPOSE <- (LANES<=0.6, LENGTH<=20, LOCATION<=6, REL-L<=0, T-OR-D<=6) [RHS<=0]` | #1582, #1602, #1658, #1723, #1762, #1768, #1772, #1779, #1784, #1785, #1813 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #1606 `PURPOSE <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #1555, #1581, #1583 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1561 `PURPOSE <- (LANES<=0.6, LENGTH<=60, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #1837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1685 `PURPOSE <- (LANES<=0.6, LENGTH<=10, RIVER<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #1569, #1646, #1714, #1715, #1745 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1586 `PURPOSE <- (LANES<=0.6, LENGTH<=20, REL-L<=0, SPAN<=5, T-OR-D<=6) [RHS<=0]` | #1587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1621 `PURPOSE <- (LANES<=0.6, LENGTH<=60, LOCATION<=5, REL-L<=1, SPAN<=5, TYPE<=5) [RHS<=0]` | #1663 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1678 `PURPOSE <- (ID<=1, LANES<=0.6, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #1639, #1660, #1661, #1679, #1764, #1831 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1659 `PURPOSE <- (ID<=1, LANES<=0.6, LOCATION<=2, MATERIAL<=2, SPAN<=6, T-OR-D<=6) [RHS<=0]` | #1797 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1682 `PURPOSE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=0, RIVER<=6) [RHS<=0]` | #1815 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1816 `PURPOSE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, LOCATION<=3) [RHS<=0]` | #1690 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1743 `PURPOSE <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #1836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2132 `LANES <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LOCATION<=6, TYPE<=6) [RHS<=0]` | #2031, #2032, #2100, #2355 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #2134 `LANES <- (CLEAR-G<=6, ID<=1, LOCATION<=0, PURPOSE<=6, REL-L<=6, T-OR-D<=6) [RHS<=0]` | #2086 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #2272 `LANES <- (CLEAR-G<=6, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #2369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2503 `CLEAR-G <- (LENGTH<=60, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #2391, #2454, #2523, #2563, #2564, #2565, #2793 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2401 `CLEAR-G <- (ID<=1, LENGTH<=40, RIVER<=6, SPAN<=5) [RHS<=0]` | #2483, #2537, #2548, #2580, #2695, #2728, #2758, #2759, #2830 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #2841 `CLEAR-G <- (ERECTED<=6, LENGTH<=0) [RHS<=0]` | #2410, #2411, #2431, #2438, #2442, #2450, #2456, #2459, #2484, #2494, #2507, #2508, #2509, #2510, #2511, #2512, #2527, #2531, #2533, #2534, #2545, #2620, #2628, #2641, #2644, #2686, #2688, #2689, #2690, #2737, #2782, #2783, #2786, #2788, #2801, #2802, #2803, #2820, #2821 | condizione ridondante × 39 |
| RHS=CLEAR-G, soglia 0 | #2485 `CLEAR-G <- (LENGTH<=60, LOCATION<=6, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #2414, #2529, #2551, #2553, #2581, #2597, #2611, #2639, #2646, #2666, #2743, #2744, #2752, #2753, #2833, #2842 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=CLEAR-G, soglia 0 | #2424 `CLEAR-G <- (ERECTED<=6, LOCATION<=0, REL-L<=0) [RHS<=0]` | #2515, #2578, #2649, #2652, #2756, #2806 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #2724 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #2429, #2451, #2453, #2504, #2546, #2579, #2693, #2694, #2696, #2697, #2757 | condizione ridondante × 11 |
| RHS=CLEAR-G, soglia 0 | #2505 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #2455, #2540, #2541, #2547, #2716, #2750, #2751 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #2460 `CLEAR-G <- (LANES<=0.6, LENGTH<=40, MATERIAL<=4, T-OR-D<=6, TYPE<=6) [RHS<=0]` | #2495, #2691, #2787 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #2535 `CLEAR-G <- (LANES<=0.6, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #2501, #2532, #2549, #2556, #2604, #2642, #2679, #2680, #2705, #2709, #2805 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2621 `CLEAR-G <- (ERECTED<=6, LENGTH<=30, TYPE<=6) [RHS<=0]` | #2622, #2651, #2661, #2662 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2671 `CLEAR-G <- (LANES<=0.6, LOCATION<=1, REL-L<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #2672, #2797 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2858 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=6, PURPOSE<=6, REL-L<=6, TYPE<=4) [RHS<=0]` | #2870, #2936, #3158 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2966 `T-OR-D <- (ERECTED<=0, ID<=1, LOCATION<=4) [RHS<=0]` | #2864, #2921, #2968, #3125, #3180, #3181, #3182, #3187, #3188, #3189 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3171 `T-OR-D <- (ERECTED<=1, ID<=1, REL-L<=0, RIVER<=6, TYPE<=4) [RHS<=0]` | #2905, #2954, #2973 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #3197 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=4) [RHS<=0]` | #2906, #2907, #2955, #2963 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #2910 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #2953, #3089 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2911 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #3066 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2920 `T-OR-D <- (CLEAR-G<=6, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #3195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2947 `T-OR-D <- (ERECTED<=0, ID<=1, SPAN<=6, TYPE<=4) [RHS<=0]` | #3051 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2964 `T-OR-D <- (ERECTED<=2, ID<=1, LANES<=0.6, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=0]` | #3044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3214 `T-OR-D <- (CLEAR-G<=6, LENGTH<=10, TYPE<=5) [RHS<=0]` | #3050 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #3229 `MATERIAL <- (T-OR-D<=6) [RHS<=5]` | #3233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #3240 `MATERIAL <- (CLEAR-G<=6, ID<=1, LOCATION<=2) [RHS<=5]` | #3237 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3389 `MATERIAL <- (ERECTED<=6, LOCATION<=0, REL-L<=0) [RHS<=0]` | #3472, #3572, #3616 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3718 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=6) [RHS<=6]` | #3686, #3847, #3848 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #3706 `SPAN <- (LENGTH<=60, LOCATION<=2, REL-L<=1) [RHS<=6]` | #3687, #3690, #3707, #3742 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3688 `SPAN <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, T-OR-D<=6, TYPE<=6) [RHS<=6]` | #3735, #3736, #3768, #3769, #3827 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=SPAN, soglia 6 | #3763 `SPAN <- (ID<=1, LOCATION<=3, MATERIAL<=2, PURPOSE<=3, REL-L<=0, RIVER<=6) [RHS<=6]` | #3689, #3748, #3765, #3787, #3815 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3830 `SPAN <- (LANES<=0.6, LENGTH<=60) [RHS<=6]` | #3693, #3784, #3794 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #3694 `SPAN <- (ERECTED<=0, LANES<=0.6, LOCATION<=6) [RHS<=6]` | #3695, #3699, #3726, #3727, #3745, #3746, #3752, #3753, #3764, #3773, #3774, #3775, #3780, #3781, #3789, #3810, #3811, #3812, #3813, #3832, #3833, #3834, #3837, #3838, #3839, #3850 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #3698 `SPAN <- (ID<=1, LENGTH<=60, PURPOSE<=6, TYPE<=6) [RHS<=6]` | #3728 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3720 `SPAN <- (ERECTED<=3, ID<=1, LANES<=0.6, PURPOSE<=6, REL-L<=1, RIVER<=6) [RHS<=6]` | #3705, #3721, #3782, #3820 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #3725 `SPAN <- (ERECTED<=3, LOCATION<=6, PURPOSE<=3, REL-L<=0, RIVER<=6) [RHS<=6]` | #3716, #3722, #3760, #3761 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #3786 `SPAN <- (ID<=1, LOCATION<=3, PURPOSE<=3, REL-L<=0, RIVER<=6, TYPE<=6) [RHS<=6]` | #3723, #3767, #3790 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #3724 `SPAN <- (ERECTED<=0, RIVER<=6) [RHS<=6]` | #3788, #3795 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3740 `SPAN <- (LENGTH<=40, REL-L<=0, RIVER<=6) [RHS<=6]` | #3741, #3835 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #3766 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=3, PURPOSE<=6, REL-L<=6, RIVER<=6, TYPE<=4) [RHS<=6]` | #3792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3770 `SPAN <- (LENGTH<=60, LOCATION<=1) [RHS<=6]` | #3771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3816 `SPAN <- (LENGTH<=60, LOCATION<=2, RIVER<=6) [RHS<=6]` | #3841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3842 `SPAN <- (ID<=1, LENGTH<=60, LOCATION<=4) [RHS<=6]` | #3828 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #4026 `SPAN <- (ERECTED<=0, LOCATION<=1) [RHS<=0]` | #3858, #3859, #3861, #3862, #3893, #3912, #3916, #3921, #3924, #3944, #3946, #3965, #3981, #3997, #4001, #4002, #4005, #4028, #4031 | condizione ridondante × 19 |
| RHS=SPAN, soglia 0 | #3871 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=1, PURPOSE<=6, REL-L<=6, TYPE<=6) [RHS<=0]` | #3955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #4073 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=0, TYPE<=6) [RHS<=0]` | #3947, #4032, #4074, #4075 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #3948 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=1, MATERIAL<=4, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #4043, #4055 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #3950 `SPAN <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LOCATION<=6) [RHS<=0]` | #3980, #3989, #4010, #4087 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #4241 `REL-L <- (ERECTED<=2, LENGTH<=60) [RHS<=2]` | #4089, #4098, #4127, #4134, #4173, #4199, #4205, #4217, #4218, #4222, #4223, #4237, #4238 | condizione ridondante × 13 |
| RHS=REL-L, soglia 2 | #4147 `REL-L <- (ERECTED<=6, RIVER<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4093, #4094, #4145, #4225 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #4097 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6) [RHS<=2]` | #4111, #4121, #4129 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4100 `REL-L <- (CLEAR-G<=6, LANES<=0.6, RIVER<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4122 `REL-L <- (CLEAR-G<=6, LENGTH<=10, SPAN<=5, TYPE<=6) [RHS<=2]` | #4102, #4123, #4165 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4114 `REL-L <- (LANES<=0.6, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #4105, #4168 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4106 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4177, #4197 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4176 `REL-L <- (ERECTED<=6, ID<=1, SPAN<=5, TYPE<=4) [RHS<=2]` | #4108 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4116 `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4160 `REL-L <- (ERECTED<=6, SPAN<=5, TYPE<=4) [RHS<=2]` | #4124, #4136, #4137, #4143 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #4125 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4179, #4193 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4130 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, SPAN<=6) [RHS<=2]` | #4142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4144 `REL-L <- (LANES<=0.6, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #4135, #4139, #4212, #4216, #4231 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #4146 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #4148, #4162 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4152 `REL-L <- (ERECTED<=2, LOCATION<=6, PURPOSE<=6, SPAN<=6) [RHS<=2]` | #4214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4227 `REL-L <- (ERECTED<=5, LOCATION<=3, SPAN<=6) [RHS<=2]` | #4154 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4161 `REL-L <- (ERECTED<=0, PURPOSE<=6, RIVER<=6) [RHS<=2]` | #4187, #4191, #4219 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #4182 `REL-L <- (ERECTED<=6, LOCATION<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4221 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4194 `REL-L <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, T-OR-D<=6) [RHS<=2]` | #4206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4202 `REL-L <- (ERECTED<=5, LOCATION<=1) [RHS<=2]` | #4220 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4215 `REL-L <- (CLEAR-G<=6, LENGTH<=60, RIVER<=6, TYPE<=5) [RHS<=2]` | #4236 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4246 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, T-OR-D<=6, TYPE<=5) [RHS<=1]` | #4320, #4427 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #4287 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #4247, #4263, #4282, #4283, #4289, #4406, #4438, #4466 | condizione ridondante × 8 |
| RHS=REL-L, soglia 1 | #4278 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=6, SPAN<=6, TYPE<=5) [RHS<=1]` | #4248, #4276, #4312, #4314, #4334, #4371, #4391, #4392, #4404, #4418, #4465 | condizione ridondante × 11 |
| RHS=REL-L, soglia 1 | #4262 `REL-L <- (LENGTH<=0, MATERIAL<=4, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #4261, #4310 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4343 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=6, T-OR-D<=6, TYPE<=4) [RHS<=1]` | #4280, #4313, #4333, #4417, #4428, #4430 | condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #4435 `REL-L <- (ERECTED<=5, LOCATION<=1, TYPE<=5) [RHS<=1]` | #4286, #4385, #4415, #4436 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4350 `REL-L <- (CLEAR-G<=6, ERECTED<=2, LANES<=0.6, LENGTH<=20) [RHS<=1]` | #4317, #4382, #4383, #4384, #4421, #4453, #4468 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #4524 `REL-L <- (CLEAR-G<=6, ERECTED<=5, LANES<=0.6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #4569, #4570, #4584, #4631, #4706, #4707, #4763, #4765, #4801, #4807 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #4526 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=1, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #4710, #4727, #4745 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4586 `REL-L <- (CLEAR-G<=6, ERECTED<=1, LENGTH<=20) [RHS<=0]` | #4577, #4582, #4625, #4634, #4678, #4721, #4753, #4767, #4798, #4803, #4811 | condizione ridondante × 11 |
| RHS=REL-L, soglia 0 | #4644 `REL-L <- (CLEAR-G<=6, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #4771 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4821 `TYPE <- (ID<=1, LENGTH<=60, LOCATION<=4, REL-L<=0) [RHS<=6]` | #4822, #4823, #4830, #4835, #4840, #4848, #4854, #4857, #4861, #4862, #4863, #4869, #4872, #4876, #4887, #4889, #4902, #4914, #4935, #4942, #4954, #4970 | a parità di distanza, si tiene la prima nell'ordine del file × 14; condizione ridondante × 8 |
| RHS=TYPE, soglia 6 | #4829 `TYPE <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=4, PURPOSE<=6, T-OR-D<=6) [RHS<=6]` | #4825, #4850, #4969, #4971 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #4903 `TYPE <- (LENGTH<=0, LOCATION<=0) [RHS<=6]` | #4826, #4843, #4864, #4897, #4907, #4968 | condizione ridondante × 6 |
| RHS=TYPE, soglia 6 | #4856 `TYPE <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=4) [RHS<=6]` | #4827, #4834, #4873, #4874, #4911, #4925, #4940, #4959, #4977, #4984, #4996 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #4839 `TYPE <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=3) [RHS<=6]` | #4838, #4849, #4871, #4875, #4882, #4920, #4921, #4978 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=TYPE, soglia 6 | #4909 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #4842, #4845, #4868, #4879, #4890, #4923, #4924, #4936, #4974, #4992, #4993 | condizione ridondante × 11 |
| RHS=TYPE, soglia 6 | #4844 `TYPE <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=6]` | #4846, #4867, #4883, #4906, #4919, #4927, #4934, #4938, #4964 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4851 `TYPE <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=6]` | #4884, #4962, #4967 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4853 `TYPE <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=6]` | #4896 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4866 `TYPE <- (LENGTH<=60, LOCATION<=2, MATERIAL<=4) [RHS<=6]` | #4963, #4990 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4881 `TYPE <- (ID<=1, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #4888, #4900, #4908, #4926, #4937, #4949, #4956, #4973, #4979, #4989, #4994, #4995, #4997, #4998 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4913 `TYPE <- (ID<=1, LOCATION<=0, SPAN<=6) [RHS<=6]` | #4901, #4933, #4941, #4952, #4957, #4976 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #5000 `TYPE <- (ID<=1, LANES<=0.6, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #5014, #5032, #5044, #5047 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #5023 `TYPE <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, MATERIAL<=4, REL-L<=1) [RHS<=5]` | #5001, #5004, #5007, #5010, #5020, #5024, #5026, #5027, #5028, #5034, #5042, #5045, #5051 | condizione ridondante × 8; sbilanciata × 5 |
| RHS=TYPE, soglia 5 | #5030 `TYPE <- (CLEAR-G<=6, ID<=1, LOCATION<=0, MATERIAL<=2, T-OR-D<=6) [RHS<=5]` | #5036, #5046, #5049 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 4 | #5056 `TYPE <- (ID<=1, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #5053, #5054, #5055, #5059 | condizione ridondante × 4 |
| RHS=TYPE, soglia 0 | #5101 `TYPE <- (ID<=2, LANES<=0.6, LENGTH<=60, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=0]` | #5061, #5075, #5135, #5158, #5160, #5179, #5216, #5267, #5347 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 0 | #5208 `TYPE <- (LENGTH<=0, LOCATION<=0, SPAN<=5) [RHS<=0]` | #5063, #5065, #5070, #5086, #5088, #5099, #5100, #5102, #5104, #5115, #5124, #5125, #5126, #5127, #5130, #5137, #5140, #5146, #5154, #5155, #5157, #5159, #5161, #5162, #5170, #5176, #5178, #5180, #5186, #5187, #5188, #5225, #5232, #5242, #5245, #5246, #5259, #5261, #5262, #5271, #5272, #5273, #5288, #5293, #5294, #5301, #5302, #5303, #5312, #5317, #5323, #5328, #5329, #5330, #5333, #5334, #5336, #5338, #5352, #5354, #5355, #5362, #5368, #5370, #5371, #5372, #5373, #5374, #5377 | condizione ridondante × 68; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5066 `TYPE <- (ERECTED<=6, ID<=1, LANES<=0.6, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #5069, #5339 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #5078 `TYPE <- (LANES<=0.6, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #5071, #5105, #5132, #5156, #5191, #5193, #5194, #5212, #5213, #5296, #5310, #5318, #5319 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #5268 `TYPE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, LOCATION<=3, REL-L<=1) [RHS<=0]` | #5081, #5082, #5168, #5220, #5236, #5269, #5348, #5367 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5209 `TYPE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=0, REL-L<=1, RIVER<=6) [RHS<=0]` | #5085, #5270 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5297 `TYPE <- (LANES<=0.6, LENGTH<=20, LOCATION<=4, REL-L<=0) [RHS<=0]` | #5092, #5096, #5097, #5128, #5138, #5189, #5190, #5244, #5275, #5321, #5325, #5364, #5365 | condizione ridondante × 13 |
| RHS=TYPE, soglia 0 | #5234 `TYPE <- (LENGTH<=60, LOCATION<=0, REL-L<=0) [RHS<=0]` | #5094, #5095, #5107, #5133, #5134, #5144, #5201, #5235, #5243, #5251, #5298, #5299, #5308, #5320, #5349 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #5131 `TYPE <- (CLEAR-G<=6, LENGTH<=0, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #5292, #5337 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5143 `TYPE <- (LANES<=0.6, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #5287, #5353 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5169 `TYPE <- (LANES<=0.6, LENGTH<=0, MATERIAL<=4, REL-L<=0, SPAN<=5) [RHS<=0]` | #5335 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #5226 `TYPE <- (LENGTH<=20, LOCATION<=3, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #5237, #5295 | condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 3227 | `MATERIAL <- (LANES<=0.6) [RHS<=5]` | 114 |
| 3230 | `MATERIAL <- (TYPE<=6) [RHS<=5]` | 112 |

Copertura: Cov(A→B) = 50.91%, Cov(B→A) = 58.95%; il minimo è 50.91%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5381 a 4603 regole riduce il termine quadratico di circa **1.4 volte** ((5381/4603)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 4391 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_42_5/soglia_6/rfd_potate_bridges_42_5_soglia_6.csv`
