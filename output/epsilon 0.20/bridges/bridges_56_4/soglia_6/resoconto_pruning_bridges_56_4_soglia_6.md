# Potatura semantica delle RFD — bridges_56_4, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_bridges.csv`
- Dataset: `bridges_56_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5381 |
| RFD dopo il pruning | 4338 |
| RFD rimosse | 1043 |
| Riduzione | 19.4% |
| Gruppi (RHS, soglia RHS) | 38 |
| Cluster totali | 4338 |
| Cluster con più di una RFD | 209 |
| Cluster da una sola RFD | 4129 |
| RFD con donor set vuoto (non fuse) | 4005 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.54x |

## Lettura del risultato

La riduzione è 19.4% (1043 regole su 5381). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 209 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=MATERIAL, soglia RHS=3. Cluster di 3 regole; rappresentante scelta: #3255 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, SPAN<=3) [RHS<=3]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3255 | `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, SPAN<=3) [RHS<=3]` | 4 | 9 | 0.1667 | 0.0000 | **rappresentante** |
| 3287 | `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, RIVER<=6, SPAN<=5) [RHS<=3]` | 5 | 9 | 0.1667 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #3287 ha 5 attributi LHS contro 4 di #3255, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=TYPE, soglia RHS=6. Cluster di 12 regole; rappresentante scelta: #4839 `TYPE <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=3) [RHS<=6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4838 | `TYPE <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=2) [RHS<=6]` | 3 | 5 | 2.1667 | 0.2000 | sbilanciata (somma distanze 2.1667 contro 0.3667) |
| 4839 | `TYPE <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=3) [RHS<=6]` | 3 | 5 | 0.3667 | 0.0000 | **rappresentante** |
| 4866 | `TYPE <- (LENGTH<=60, LOCATION<=2, MATERIAL<=4) [RHS<=6]` | 3 | 4 | 0.4000 | 0.0000 | sbilanciata (somma distanze 0.4000 contro 0.3667) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #4839 ha la somma di distanze minima (0.3667). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #4838 (2.1667). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 6 | #764 `LOCATION <- (CLEAR-G<=6, ID<=1, LANES<=0.6, LENGTH<=60, REL-L<=0, SPAN<=5) [RHS<=6]` | #758, #887 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #786 `LOCATION <- (CLEAR-G<=6, LENGTH<=30, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=6]` | #759, #854, #855, #871, #876, #881, #888, #906 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 6 | #818 `LOCATION <- (ERECTED<=1, ID<=1, LANES<=0.6, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=6]` | #901 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1006 `LOCATION <- (CLEAR-G<=6, ID<=1, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=5]` | #937, #1028, #1029, #1068, #1085 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=LOCATION, soglia 5 | #1020 `LOCATION <- (CLEAR-G<=6, LENGTH<=20, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=5]` | #938, #975, #1038 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1044 `LOCATION <- (CLEAR-G<=6, LENGTH<=10, REL-L<=0, TYPE<=5) [RHS<=5]` | #963, #968, #1000, #1012, #1016, #1082, #1083 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 3 | #1189 `LOCATION <- (CLEAR-G<=6, LENGTH<=0, REL-L<=0, TYPE<=5) [RHS<=3]` | #1164, #1175, #1203, #1214 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 3 | #1174 `LOCATION <- (CLEAR-G<=6, ID<=1, LENGTH<=0, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #1210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #1182 `LOCATION <- (CLEAR-G<=6, LENGTH<=0, REL-L<=0, SPAN<=5, TYPE<=6) [RHS<=3]` | #1187, #1188 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 2 | #1269 `LOCATION <- (CLEAR-G<=6, ID<=1, LENGTH<=0, PURPOSE<=6, REL-L<=0) [RHS<=2]` | #1242, #1257, #1277, #1279, #1295, #1308 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 6 | #1394 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=2, MATERIAL<=4, TYPE<=6) [RHS<=6]` | #1386, #1387, #1395, #1398, #1399, #1401, #1402, #1403, #1405, #1406, #1409 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 6 | #1404 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=2, T-OR-D<=6, TYPE<=6) [RHS<=6]` | #1397 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 4 | #1413 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #1414, #1433, #1437, #1438 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #1422 `PURPOSE <- (ERECTED<=1, ID<=1, LOCATION<=4, MATERIAL<=4, TYPE<=6) [RHS<=4]` | #1435, #1439 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 4 | #1431 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, T-OR-D<=6, TYPE<=6) [RHS<=4]` | #1428, #1429 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #1505 `PURPOSE <- (ID<=1, LANES<=0.6, LOCATION<=0) [RHS<=0]` | #1444, #1525, #1559, #1590, #1591, #1597, #1605, #1615, #1616, #1650, #1721, #1778, #1792, #1821, #1824, #1825, #1826 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1448 `PURPOSE <- (ID<=1, LANES<=0.6, LENGTH<=60, LOCATION<=4) [RHS<=0]` | #1596 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1751 `PURPOSE <- (LANES<=0.6, LENGTH<=20, LOCATION<=4, REL-L<=1) [RHS<=0]` | #1453, #1470, #1532, #1540, #1700, #1784, #1785, #1810, #1813 | condizione ridondante × 9 |
| RHS=PURPOSE, soglia 0 | #1736 `PURPOSE <- (ERECTED<=3, LOCATION<=1, MATERIAL<=4, SPAN<=6, T-OR-D<=6, TYPE<=6) [RHS<=0]` | #1459, #1519, #1520, #1523, #1565, #1566, #1666, #1667, #1737, #1803, #1804, #1805 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #1461 `PURPOSE <- (LANES<=0.6, LOCATION<=0, REL-L<=0) [RHS<=0]` | #1465, #1527, #1607, #1680, #1687, #1749, #1780 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1471 `PURPOSE <- (ERECTED<=0, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #1475, #1477, #1478, #1492, #1494, #1644, #1645, #1668, #1718, #1739, #1740, #1757, #1794, #1823, #1828, #1829 | condizione ridondante × 16 |
| RHS=PURPOSE, soglia 0 | #1496 `PURPOSE <- (ID<=1, LOCATION<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #1546 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1524 `PURPOSE <- (ID<=1, LANES<=0.6, LENGTH<=60, LOCATION<=5, SPAN<=5) [RHS<=0]` | #1693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1537 `PURPOSE <- (LANES<=0.6, LENGTH<=20, REL-L<=0, T-OR-D<=6, TYPE<=6) [RHS<=0]` | #1586 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1589 `PURPOSE <- (ID<=1, LENGTH<=20, LOCATION<=6, MATERIAL<=2) [RHS<=0]` | #1543, #1544, #1571, #1659, #1679, #1787, #1832 | condizione ridondante × 7 |
| RHS=PURPOSE, soglia 0 | #1551 `PURPOSE <- (ERECTED<=0, LANES<=0.6, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #1676, #1741, #1817 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #1606 `PURPOSE <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #1555, #1690, #1799 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1664 `PURPOSE <- (LANES<=0.6, LOCATION<=0, MATERIAL<=4) [RHS<=0]` | #1562, #1585, #1682, #1750, #1815 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 0 | #1563 `PURPOSE <- (LANES<=0.6, LENGTH<=20, LOCATION<=4, MATERIAL<=4) [RHS<=0]` | #1569, #1669, #1772, #1814, #1838 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #1735 `PURPOSE <- (ERECTED<=6, LOCATION<=1, MATERIAL<=4, SPAN<=5, T-OR-D<=6, TYPE<=6) [RHS<=0]` | #1567 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1574 `PURPOSE <- (ID<=1, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #1660, #1670, #1786 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #1588 `PURPOSE <- (ID<=1, LENGTH<=40, LOCATION<=5, MATERIAL<=2) [RHS<=0]` | #1661, #1765, #1831 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1678 `PURPOSE <- (ID<=1, LANES<=0.6, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #1639, #1764 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #1809 `PURPOSE <- (ERECTED<=0, ID<=1, LOCATION<=6, REL-L<=0) [RHS<=0]` | #1641 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1720 `PURPOSE <- (ERECTED<=6, LOCATION<=1, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #1656 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1743 `PURPOSE <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #1788 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1746 `PURPOSE <- (ERECTED<=0, LANES<=0.6, REL-L<=0, TYPE<=5) [RHS<=0]` | #1783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1816 `PURPOSE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, LOCATION<=3) [RHS<=0]` | #1837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 50 | #1845 `LENGTH <- (ID<=1, LOCATION<=0, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=50]` | #1842, #1843, #1848 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 50 | #1852 `LENGTH <- (CLEAR-G<=6, ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=50]` | #1844, #1846, #1850, #1851 | condizione ridondante × 4 |
| RHS=LENGTH, soglia 0 | #1954 `LENGTH <- (CLEAR-G<=6, ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0, T-OR-D<=6, TYPE<=4) [RHS<=0]` | #1952, #1960, #1961 | condizione ridondante × 3 |
| RHS=LENGTH, soglia 0 | #1994 `LENGTH <- (CLEAR-G<=6, ERECTED<=4, LOCATION<=0, T-OR-D<=6) [RHS<=0]` | #2018 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #2113 `LANES <- (CLEAR-G<=6, ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #2026, #2027, #2029, #2030, #2031, #2032, #2033, #2034, #2044, #2045, #2046, #2050, #2062, #2063, #2072, #2073, #2074, #2075, #2076, #2081, #2082, #2083, #2086, #2091, #2098, #2100, #2101, #2102, #2103, #2109, #2115, #2118, #2119, #2126, #2128, #2129, #2132, #2135, #2146, #2147, #2148, #2157, #2163, #2164, #2165, #2166, #2167, #2168, #2169, #2173, #2178, #2179, #2181, #2185, #2186, #2187, #2188, #2189, #2190, #2191, #2192, #2193, #2197, #2198, #2200, #2201, #2210, #2211, #2219, #2220, #2221, #2222, #2229, #2238, #2239, #2240, #2241, #2243, #2244, #2245, #2246, #2249, #2250, #2251, #2252, #2253, #2254, #2255, #2256, #2259, #2260, #2261, #2262, #2269, #2270, #2273, #2275, #2276, #2277, #2280, #2281, #2282, #2283, #2284, #2285, #2286, #2287, #2289, #2292, #2307, #2312, #2313, #2314, #2326, #2333, #2334, #2335, #2336, #2338, #2339, #2340, #2341, #2342, #2343, #2354, #2355, #2356, #2357, #2358, #2359, #2360, #2361, #2373, #2374, #2381, #2382, #2389, #2390 | condizione ridondante × 137; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2051 `LANES <- (CLEAR-G<=6, ERECTED<=6, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2040, #2066, #2131, #2291, #2367 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #2085 `LANES <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #2231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2272 `LANES <- (CLEAR-G<=6, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #2369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2392 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #2391, #2427, #2454, #2455, #2523, #2568, #2579, #2611, #2693, #2694, #2696, #2697, #2753 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #2393 `CLEAR-G <- (LENGTH<=60, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2394, #2674, #2675 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2600 `CLEAR-G <- (LENGTH<=60, LOCATION<=1, REL-L<=0) [RHS<=0]` | #2395, #2419, #2471, #2480, #2481, #2589, #2601, #2607, #2613, #2615, #2630, #2632, #2742, #2763 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #2447 `CLEAR-G <- (ID<=1, LANES<=0.6, LOCATION<=0) [RHS<=0]` | #2408, #2478, #2536, #2542, #2578, #2679, #2680, #2709, #2804, #2806, #2828 | condizione ridondante × 11 |
| RHS=CLEAR-G, soglia 0 | #2621 `CLEAR-G <- (ERECTED<=6, LENGTH<=30, TYPE<=6) [RHS<=0]` | #2411, #2464, #2517, #2628, #2641, #2651, #2782 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2418 `CLEAR-G <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4, REL-L<=0, TYPE<=6) [RHS<=0]` | #2588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2485 `CLEAR-G <- (LENGTH<=60, LOCATION<=6, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #2430, #2790, #2793 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #2649 `CLEAR-G <- (ID<=1, LOCATION<=0, TYPE<=3) [RHS<=0]` | #2441, #2448, #2832 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #2449 `CLEAR-G <- (ERECTED<=3, ID<=1, LANES<=0.6, LOCATION<=1) [RHS<=0]` | #2496, #2642, #2702, #2735, #2739 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2575 `CLEAR-G <- (ID<=1, LANES<=0.6, LOCATION<=1, TYPE<=4) [RHS<=0]` | #2458, #2638 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2503 `CLEAR-G <- (LENGTH<=60, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #2744 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2631 `CLEAR-G <- (LENGTH<=10, LOCATION<=6, MATERIAL<=2) [RHS<=0]` | #2504, #2505, #2546, #2547, #2724, #2743, #2757, #2791, #2792 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2506 `CLEAR-G <- (LENGTH<=60, PURPOSE<=6, REL-L<=0, RIVER<=6, TYPE<=5) [RHS<=0]` | #2590, #2663, #2786, #2788 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2740 `CLEAR-G <- (ERECTED<=3, LANES<=0.6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #2532, #2556, #2604 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #2581 `CLEAR-G <- (ID<=1, LENGTH<=60, LOCATION<=6, REL-L<=0) [RHS<=0]` | #2548 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2549 `CLEAR-G <- (LANES<=0.6, LOCATION<=1, MATERIAL<=4, REL-L<=6, TYPE<=5) [RHS<=0]` | #2805 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2563 `CLEAR-G <- (LENGTH<=60, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #2639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2671 `CLEAR-G <- (LANES<=0.6, LOCATION<=1, REL-L<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #2672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2843 `T-OR-D <- (CLEAR-G<=6, ID<=1, LANES<=0.6, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #3038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3062 `T-OR-D <- (LANES<=0.6, LENGTH<=60, LOCATION<=2, SPAN<=5) [RHS<=0]` | #2844, #2885, #2886, #2897, #2913, #2970, #2981, #2998, #2999, #3028, #3054, #3055, #3085, #3100, #3106, #3108, #3111, #3114, #3118, #3119, #3120, #3122, #3147, #3148, #3162, #3168, #3199, #3215 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #2854 `T-OR-D <- (LENGTH<=40, LOCATION<=6, TYPE<=4) [RHS<=0]` | #2845, #3222 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3099 `T-OR-D <- (ID<=1, LENGTH<=30, SPAN<=5) [RHS<=0]` | #2846, #2872, #2879, #2889, #2943, #2958, #3066, #3073, #3149, #3153 | condizione ridondante × 10 |
| RHS=T-OR-D, soglia 0 | #3043 `T-OR-D <- (ERECTED<=2, LOCATION<=3, REL-L<=6, TYPE<=5) [RHS<=0]` | #2850, #2865, #2866, #2867, #2880, #2887, #2890, #2949, #2951, #2986, #3001, #3142 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2892 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #2853, #2884, #3015, #3110, #3135 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #2855 `T-OR-D <- (LENGTH<=0, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2856, #2963, #2985, #3009, #3034, #3040, #3115, #3155, #3194, #3204 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #2857 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=4, PURPOSE<=6, REL-L<=6, TYPE<=5) [RHS<=0]` | #2935, #3074, #3157 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2858 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=6, PURPOSE<=6, REL-L<=6, TYPE<=4) [RHS<=0]` | #2936, #3158 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2860 `T-OR-D <- (ID<=1, LANES<=0.6, LENGTH<=60, LOCATION<=6) [RHS<=0]` | #2944, #2974, #3045, #3071, #3218 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3102 `T-OR-D <- (ERECTED<=1, LANES<=0.6, SPAN<=5, TYPE<=4) [RHS<=0]` | #2869 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2870 `T-OR-D <- (ID<=1, LANES<=0.6, PURPOSE<=6, REL-L<=1, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=0]` | #3105 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3026 `T-OR-D <- (LANES<=0.6, LENGTH<=60, RIVER<=1, TYPE<=5) [RHS<=0]` | #2874, #3027, #3035, #3116 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2925 `T-OR-D <- (CLEAR-G<=6, ID<=1, LANES<=0.6, LENGTH<=40) [RHS<=0]` | #2883, #3205 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2898 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=0) [RHS<=0]` | #2993, #3210 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3030 `T-OR-D <- (CLEAR-G<=6, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | #2906 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3140 `T-OR-D <- (ERECTED<=3, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #2910, #2911, #2916, #2917, #2921, #2971, #3086, #3141, #3201, #3203 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2984 `T-OR-D <- (LENGTH<=40, RIVER<=1, TYPE<=4) [RHS<=0]` | #2918, #3072 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2988 `T-OR-D <- (ERECTED<=3, LOCATION<=6, PURPOSE<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #2919, #2932, #2977, #3059, #3131 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #2950 `T-OR-D <- (ERECTED<=6, ID<=1, LOCATION<=3, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #2931, #3000, #3103, #3150 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #3217 `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #2946, #3095, #3211 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #2953 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=4, REL-L<=1, RIVER<=6, SPAN<=5) [RHS<=0]` | #3089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2959 `T-OR-D <- (LANES<=0.6, LOCATION<=0, REL-L<=1, SPAN<=6) [RHS<=0]` | #3060, #3081 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #3179 `T-OR-D <- (ERECTED<=1, ID<=1, LANES<=0.6, SPAN<=5, TYPE<=4) [RHS<=0]` | #2965 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2966 `T-OR-D <- (ERECTED<=0, ID<=1, LOCATION<=4) [RHS<=0]` | #2968, #3188, #3189 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3093 `T-OR-D <- (ERECTED<=3, LANES<=0.6, LOCATION<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #2972 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2982 `T-OR-D <- (ERECTED<=6, ID<=1, LANES<=0.6, PURPOSE<=6, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=0]` | #3191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3220 `T-OR-D <- (LANES<=0.6, LENGTH<=60, LOCATION<=6, TYPE<=4) [RHS<=0]` | #3021, #3129, #3130, #3221 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3169 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=4, SPAN<=6, TYPE<=5) [RHS<=0]` | #3023 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3041 `T-OR-D <- (ERECTED<=2, LOCATION<=4, REL-L<=1, TYPE<=5) [RHS<=0]` | #3024, #3069, #3070, #3226 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #3042 `T-OR-D <- (ERECTED<=2, LOCATION<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #3087, #3202 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3139 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #3186 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3213 `T-OR-D <- (CLEAR-G<=6, LENGTH<=20, TYPE<=4) [RHS<=0]` | #3154 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3187 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=4, REL-L<=1) [RHS<=0]` | #3225 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #3240 `MATERIAL <- (CLEAR-G<=6, ID<=1, LOCATION<=2) [RHS<=5]` | #3237 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3246 `MATERIAL <- (ID<=1, LENGTH<=60, LOCATION<=6, REL-L<=0) [RHS<=3]` | #3265, #3290, #3360 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3252 `MATERIAL <- (CLEAR-G<=6, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #3270, #3282, #3283, #3284, #3307, #3348, #3349 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3253 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=1) [RHS<=3]` | #3257 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3255 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, SPAN<=3) [RHS<=3]` | #3287, #3306 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3259 `MATERIAL <- (LENGTH<=20, LOCATION<=6, REL-L<=0) [RHS<=3]` | #3279 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3300 `MATERIAL <- (ERECTED<=6, LANES<=0.6, LENGTH<=60) [RHS<=3]` | #3260, #3310, #3312, #3332, #3333, #3334, #3355, #3357 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #3309 `MATERIAL <- (LENGTH<=10, LOCATION<=5, SPAN<=3, TYPE<=6) [RHS<=3]` | #3261, #3263, #3302, #3330, #3339, #3346 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #3350 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=40, REL-L<=0) [RHS<=3]` | #3266 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3347 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, LOCATION<=6) [RHS<=3]` | #3269, #3324 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3276 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #3277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3308 `MATERIAL <- (ID<=1, LENGTH<=40, REL-L<=0, RIVER<=6) [RHS<=3]` | #3281, #3314, #3358 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #3296 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, REL-L<=0, SPAN<=5) [RHS<=3]` | #3285, #3327, #3329, #3336 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #3303 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, RIVER<=6, SPAN<=3) [RHS<=3]` | #3304 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3315 `MATERIAL <- (ID<=1, LENGTH<=40, PURPOSE<=6, RIVER<=6, SPAN<=5) [RHS<=3]` | #3318 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3343 `MATERIAL <- (CLEAR-G<=6, LENGTH<=50, PURPOSE<=6, REL-L<=6, SPAN<=3) [RHS<=3]` | #3321, #3344 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #3353 `MATERIAL <- (ID<=1, LOCATION<=0, REL-L<=0) [RHS<=3]` | #3331, #3342 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3362 `MATERIAL <- (ERECTED<=5, LENGTH<=30) [RHS<=3]` | #3363 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3369 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #3522 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3370 `MATERIAL <- (ID<=1, LENGTH<=60, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #3399, #3419, #3448, #3482, #3494, #3657 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3559 `MATERIAL <- (CLEAR-G<=6, LOCATION<=0, REL-L<=0, TYPE<=4) [RHS<=0]` | #3377, #3378, #3552, #3665, #3666 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #3382 `MATERIAL <- (ERECTED<=6, LENGTH<=0, RIVER<=6) [RHS<=0]` | #3380, #3386, #3415, #3435, #3450, #3507, #3532, #3547, #3609, #3619, #3662 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #3674 `MATERIAL <- (LENGTH<=60, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=0]` | #3381, #3423, #3491, #3492, #3493, #3582, #3583, #3633, #3635, #3636, #3639, #3640, #3648 | condizione ridondante × 13 |
| RHS=MATERIAL, soglia 0 | #3391 `MATERIAL <- (ERECTED<=0, LOCATION<=6, REL-L<=0) [RHS<=0]` | #3387, #3413, #3421, #3517, #3626 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3452 `MATERIAL <- (LENGTH<=10, LOCATION<=5, SPAN<=3, TYPE<=5) [RHS<=0]` | #3392, #3479, #3500, #3533, #3555, #3556, #3598, #3641, #3675 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #3444 `MATERIAL <- (LENGTH<=60, LOCATION<=6, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3393, #3408, #3467, #3505, #3549, #3589, #3590 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #3430 `MATERIAL <- (ID<=1, LENGTH<=60, LOCATION<=6, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #3394, #3441, #3498, #3511, #3588, #3623 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #3395 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=60, REL-L<=0, TYPE<=5) [RHS<=0]` | #3502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3543 `MATERIAL <- (ERECTED<=6, LENGTH<=0, TYPE<=6) [RHS<=0]` | #3396, #3416, #3424, #3439, #3470, #3477, #3478, #3484, #3485, #3514, #3519, #3557, #3568, #3569, #3570, #3586, #3653, #3656, #3661, #3681 | condizione ridondante × 20 |
| RHS=MATERIAL, soglia 0 | #3401 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=1, TYPE<=5) [RHS<=0]` | #3407, #3447 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3540 `MATERIAL <- (ID<=1, LANES<=0.6, LENGTH<=60, REL-L<=0, RIVER<=6) [RHS<=0]` | #3405, #3462 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3417 `MATERIAL <- (LENGTH<=20, PURPOSE<=6, REL-L<=0, RIVER<=6) [RHS<=0]` | #3473, #3550, #3564, #3592, #3630, #3631 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #3440 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, RIVER<=6) [RHS<=0]` | #3497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3453 `MATERIAL <- (LENGTH<=40, LOCATION<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #3458, #3654 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3455 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #3501, #3548, #3638 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3457 `MATERIAL <- (LENGTH<=10, LOCATION<=5, RIVER<=6, SPAN<=3, TYPE<=5) [RHS<=0]` | #3468, #3495, #3538, #3597, #3627 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 0 | #3551 `MATERIAL <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, RIVER<=6, TYPE<=4) [RHS<=0]` | #3463, #3464, #3503, #3513, #3607 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3465 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #3560, #3561 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3669 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, TYPE<=5) [RHS<=0]` | #3466 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3469 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, REL-L<=1, SPAN<=5) [RHS<=0]` | #3506, #3594 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3683 `MATERIAL <- (LANES<=0.6, LENGTH<=40, LOCATION<=4, TYPE<=4) [RHS<=0]` | #3474, #3476, #3611, #3685 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3664 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #3480, #3535, #3593, #3601, #3621 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #3566 `MATERIAL <- (LENGTH<=20, PURPOSE<=6, SPAN<=3, TYPE<=3) [RHS<=0]` | #3483, #3524, #3579, #3580, #3608, #3668 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #3605 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, TYPE<=5) [RHS<=0]` | #3489, #3599, #3680 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #3512 `MATERIAL <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=0]` | #3499, #3673 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3545 `MATERIAL <- (ERECTED<=6, LENGTH<=20, TYPE<=5) [RHS<=0]` | #3504, #3523, #3577, #3610, #3628, #3679 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #3620 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=30, TYPE<=5) [RHS<=0]` | #3526 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3682 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #3544, #3553, #3606, #3651 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #3562 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #3645 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3724 `SPAN <- (ERECTED<=0, RIVER<=6) [RHS<=6]` | #3694, #3703, #3811, #3813, #3833 | condizione ridondante × 5 |
| RHS=SPAN, soglia 6 | #3739 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #3740, #3741, #3829 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #3795 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #3783, #3810, #3812, #3832, #3834 | condizione ridondante × 5 |
| RHS=SPAN, soglia 0 | #3861 `SPAN <- (ERECTED<=0, LANES<=0.6, LOCATION<=2) [RHS<=0]` | #3875, #3876, #3889, #3895, #3943, #4001, #4038 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4088 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #4130, #4142, #4204 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4194 `REL-L <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, T-OR-D<=6) [RHS<=2]` | #4089, #4092, #4231 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #4091 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4189 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=6) [RHS<=2]` | #4096, #4149, #4154, #4229 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #4230 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #4097, #4111, #4121 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #4099 `REL-L <- (ID<=1, LENGTH<=60, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4236 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4100 `REL-L <- (CLEAR-G<=6, LANES<=0.6, RIVER<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4105 `REL-L <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #4116, #4135, #4151, #4168 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4124 `REL-L <- (ERECTED<=6, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4147, #4159 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #4237 `REL-L <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #4127, #4179, #4218 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #4128 `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=60, PURPOSE<=6) [RHS<=2]` | #4205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4133 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #4139 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4150 `REL-L <- (LENGTH<=10, MATERIAL<=2, SPAN<=5) [RHS<=2]` | #4163, #4167, #4173, #4212 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4228 `REL-L <- (ERECTED<=2, LOCATION<=4, SPAN<=6) [RHS<=2]` | #4152, #4156, #4239 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #4157 `REL-L <- (LENGTH<=60, MATERIAL<=4, RIVER<=6, T-OR-D<=6) [RHS<=2]` | #4190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4160 `REL-L <- (ERECTED<=6, SPAN<=5, TYPE<=4) [RHS<=2]` | #4176 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4177 `REL-L <- (CLEAR-G<=6, LENGTH<=60, RIVER<=6, T-OR-D<=6) [RHS<=2]` | #4197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4180 `REL-L <- (ID<=2, LENGTH<=30, PURPOSE<=6, RIVER<=6) [RHS<=2]` | #4207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4183 `REL-L <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #4181 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4203 `REL-L <- (ERECTED<=0, LOCATION<=4) [RHS<=2]` | #4188, #4227 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #4380 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, SPAN<=5) [RHS<=1]` | #4246, #4320, #4427 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #4313 `REL-L <- (ERECTED<=6, ID<=1, LANES<=0.6, RIVER<=6, SPAN<=5, TYPE<=5) [RHS<=1]` | #4248, #4465 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #4434 `REL-L <- (ERECTED<=0, LOCATION<=3, TYPE<=6) [RHS<=1]` | #4273, #4347, #4411, #4455 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #4278 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=6, SPAN<=6, TYPE<=5) [RHS<=1]` | #4312, #4314, #4334, #4343, #4371 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4392 `REL-L <- (ERECTED<=6, ID<=1, PURPOSE<=6, RIVER<=6, SPAN<=5, TYPE<=5) [RHS<=1]` | #4280, #4404 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #4507 `REL-L <- (ERECTED<=0, LOCATION<=3, MATERIAL<=4, TYPE<=6) [RHS<=0]` | #4489, #4680, #4733, #4804, #4808 | condizione ridondante × 5 |
| RHS=REL-L, soglia 0 | #4745 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, LOCATION<=3, TYPE<=5) [RHS<=0]` | #4770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4881 `TYPE <- (ID<=1, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #4821, #4822, #4823, #4830, #4835, #4854, #4857, #4869, #4888, #4889, #4913, #4914, #4933, #4935, #4937, #4941, #4942, #4952, #4979, #4989, #4994, #4997, #4999 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #4924 `TYPE <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, MATERIAL<=4, T-OR-D<=6) [RHS<=6]` | #4825, #4923, #4936, #4971 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=TYPE, soglia 6 | #4903 `TYPE <- (LENGTH<=0, LOCATION<=0) [RHS<=6]` | #4826, #4864, #4897, #4907, #4968 | condizione ridondante × 5 |
| RHS=TYPE, soglia 6 | #4856 `TYPE <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=4) [RHS<=6]` | #4827, #4834, #4911, #4940, #4959, #4977, #4984, #4996 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #4962 `TYPE <- (ERECTED<=0, REL-L<=0, RIVER<=6) [RHS<=6]` | #4828, #4855, #4885, #4910, #4928 | condizione ridondante × 5 |
| RHS=TYPE, soglia 6 | #4841 `TYPE <- (ERECTED<=6, LENGTH<=20, RIVER<=6) [RHS<=6]` | #4829, #4833, #4842, #4886, #4895, #4905, #4946, #4988 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #4839 `TYPE <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=3) [RHS<=6]` | #4838, #4844, #4849, #4866, #4867, #4882, #4883, #4919, #4920, #4921, #4985 | condizione ridondante × 7; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4887 `TYPE <- (ID<=1, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #4840, #4863, #4901, #4902, #4908, #4957, #4995, #4998 | condizione ridondante × 8 |
| RHS=TYPE, soglia 6 | #4879 `TYPE <- (LANES<=0.6, LENGTH<=60, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=6]` | #4845, #4868, #4992 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4846 `TYPE <- (LANES<=0.6, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #4871, #4906, #4927, #4934, #4938, #4978 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=TYPE, soglia 6 | #4862 `TYPE <- (CLEAR-G<=6, ID<=1, LENGTH<=20, PURPOSE<=6) [RHS<=6]` | #4848, #4926 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4893 `TYPE <- (ERECTED<=5, LENGTH<=20, PURPOSE<=6, REL-L<=1) [RHS<=6]` | #4850, #4909, #4965, #4993 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #4958 `TYPE <- (ERECTED<=0, ID<=1, LANES<=0.6) [RHS<=6]` | #4859, #4899, #4912 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #4861 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #4949, #4970, #4976 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4916 `TYPE <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=6, PURPOSE<=6) [RHS<=6]` | #4917, #4969 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4950 `TYPE <- (ERECTED<=6, LENGTH<=60, REL-L<=1, RIVER<=1) [RHS<=6]` | #4981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #5000 `TYPE <- (ID<=1, LANES<=0.6, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #5014, #5032, #5036, #5046, #5047 | condizione ridondante × 5 |
| RHS=TYPE, soglia 5 | #5023 `TYPE <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, MATERIAL<=4, REL-L<=1) [RHS<=5]` | #5001, #5004, #5028, #5051 | condizione ridondante × 4 |
| RHS=TYPE, soglia 5 | #5024 `TYPE <- (LANES<=0.6, LENGTH<=60, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=5]` | #5007, #5026, #5027, #5034, #5042, #5045 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #5030 `TYPE <- (CLEAR-G<=6, ID<=1, LOCATION<=0, MATERIAL<=2, T-OR-D<=6) [RHS<=5]` | #5049 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 4 | #5054 `TYPE <- (ID<=1, LANES<=0.6, LENGTH<=20, REL-L<=1, SPAN<=5) [RHS<=4]` | #5059 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #5179 `TYPE <- (ID<=2, LANES<=0.6, LENGTH<=60, LOCATION<=4, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #5061, #5168 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #5208 `TYPE <- (LENGTH<=0, LOCATION<=0, SPAN<=5) [RHS<=0]` | #5063, #5070, #5088, #5104, #5115, #5125, #5130, #5140, #5154, #5161, #5169, #5170, #5178, #5187, #5188, #5232, #5242, #5245, #5246, #5262, #5272, #5301, #5303, #5333, #5334, #5336, #5338, #5368, #5370, #5371, #5372, #5373, #5374 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5066 `TYPE <- (ERECTED<=6, ID<=1, LANES<=0.6, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #5069, #5339 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #5114 `TYPE <- (ERECTED<=6, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5075, #5081, #5082, #5085, #5087, #5101, #5132, #5158, #5193, #5194, #5210, #5213, #5269, #5275, #5297, #5319, #5327, #5367 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=TYPE, soglia 0 | #5234 `TYPE <- (LENGTH<=60, LOCATION<=0, REL-L<=0) [RHS<=0]` | #5078, #5105, #5107, #5144, #5191, #5235, #5243, #5298, #5299, #5320, #5349 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5143 `TYPE <- (LANES<=0.6, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #5092, #5096, #5097, #5128, #5138, #5189, #5190, #5220, #5236, #5244, #5268, #5321, #5325, #5348, #5364, #5365 | condizione ridondante × 16 |
| RHS=TYPE, soglia 0 | #5157 `TYPE <- (ID<=1, LENGTH<=60, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #5145, #5162, #5180, #5225, #5261, #5271, #5294, #5302, #5354, #5377 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5147 `TYPE <- (ERECTED<=6, LANES<=0.6, LENGTH<=20, REL-L<=0) [RHS<=0]` | #5148, #5160, #5163, #5164, #5192, #5256, #5263, #5264, #5267, #5286, #5315, #5316, #5326, #5347, #5351 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #5251 `TYPE <- (LENGTH<=60, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #5156, #5201, #5209, #5270, #5296, #5308 | condizione ridondante × 6 |
| RHS=TYPE, soglia 0 | #5226 `TYPE <- (LENGTH<=20, LOCATION<=3, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #5237, #5295, #5337, #5376 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 3229 | `MATERIAL <- (T-OR-D<=6) [RHS<=5]` | 317 |
| 3233 | `MATERIAL <- (SPAN<=6) [RHS<=5]` | 420 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 71.43%; il minimo è 71.43%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5381 a 4338 regole riduce il termine quadratico di circa **1.5 volte** ((5381/4338)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 4005 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_56_4/soglia_6/rfd_potate_bridges_56_4_soglia_6.csv`
