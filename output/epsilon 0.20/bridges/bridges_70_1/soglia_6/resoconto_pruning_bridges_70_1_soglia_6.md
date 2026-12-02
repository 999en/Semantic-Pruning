# Potatura semantica delle RFD — bridges_70_1, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_bridges.csv`
- Dataset: `bridges_70_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5381 |
| RFD dopo il pruning | 4175 |
| RFD rimosse | 1206 |
| Riduzione | 22.4% |
| Gruppi (RHS, soglia RHS) | 38 |
| Cluster totali | 4175 |
| Cluster con più di una RFD | 253 |
| Cluster da una sola RFD | 3922 |
| RFD con donor set vuoto (non fuse) | 3810 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.66x |

## Lettura del risultato

La riduzione è 22.4% (1206 regole su 5381). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 253 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=REL-L, soglia RHS=2. Cluster di 6 regole; rappresentante scelta: #4230 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4097 | `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6) [RHS<=2]` | 3 | 10 | 0.4889 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 4230 | `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | 2 | 10 | 0.4889 | 0.0000 | **rappresentante** |

La regola #4097 ha 3 attributi LHS contro 2 di #4230, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=REL-L, soglia RHS=0. Cluster di 6 regole; rappresentante scelta: #4592 `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=60, PURPOSE<=6, TYPE<=4) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4580 | `REL-L <- (ID<=1, LENGTH<=60, PURPOSE<=6, RIVER<=6, TYPE<=5) [RHS<=0]` | 5 | 4 | 0.8000 | 0.2000 | sbilanciata (somma distanze 0.8000 contro 0.2000) |
| 4592 | `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=60, PURPOSE<=6, TYPE<=4) [RHS<=0]` | 5 | 5 | 0.2000 | 0.0000 | **rappresentante** |
| 4593 | `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=0]` | 5 | 5 | 0.2000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #4592 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #4580 (0.8000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 6 | #835 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #752, #756, #757, #763, #765, #769, #780, #822, #908, #916 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 6 | #831 `LOCATION <- (LENGTH<=60, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #770, #772, #778, #781, #788, #808, #809, #833, #846, #860, #861, #875, #878, #917, #918 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #776 `LOCATION <- (ID<=2, LENGTH<=60, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #852 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #786 `LOCATION <- (CLEAR-G<=6, LENGTH<=30, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=6]` | #777, #779, #871, #888 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 6 | #927 `LOCATION <- (LENGTH<=30, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=6]` | #796, #797, #839, #868, #915 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 6 | #905 `LOCATION <- (LENGTH<=60, REL-L<=0, RIVER<=6, SPAN<=5, TYPE<=4) [RHS<=6]` | #827 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #901 `LOCATION <- (ERECTED<=1, ID<=1, LANES<=0.6, MATERIAL<=4, REL-L<=6, RIVER<=1, TYPE<=6) [RHS<=6]` | #911, #913, #935 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 5 | #958 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=5]` | #949, #957, #962, #973, #1021, #1054, #1055, #1056, #1059 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 5 | #1044 `LOCATION <- (CLEAR-G<=6, LENGTH<=10, REL-L<=0, TYPE<=5) [RHS<=5]` | #963, #1013, #1020 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 5 | #974 `LOCATION <- (ERECTED<=0, ID<=1, LANES<=0.6, RIVER<=1) [RHS<=5]` | #997, #1045 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1050 `LOCATION <- (LENGTH<=20, REL-L<=0, RIVER<=6, TYPE<=4) [RHS<=5]` | #1051, #1058, #1078 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #1118 `LOCATION <- (CLEAR-G<=6, LENGTH<=0, REL-L<=0, TYPE<=6) [RHS<=4]` | #1122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #1154 `LOCATION <- (LENGTH<=0, RIVER<=6, SPAN<=5, TYPE<=4) [RHS<=3]` | #1142, #1144, #1158, #1180, #1201 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 3 | #1155 `LOCATION <- (LENGTH<=0, RIVER<=6, SPAN<=3, TYPE<=6) [RHS<=3]` | #1182, #1189, #1193, #1199, #1213 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 6 | #1385 `PURPOSE <- (ERECTED<=1, ID<=1, LOCATION<=4, REL-L<=0, RIVER<=6) [RHS<=6]` | #1384, #1393, #1396, #1407 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 4 | #1419 `PURPOSE <- (ERECTED<=1, LOCATION<=2, REL-L<=0, T-OR-D<=6) [RHS<=4]` | #1415, #1418, #1420, #1421, #1424, #1425, #1426, #1434, #1436, #1440, #1441 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #1588 `PURPOSE <- (ID<=1, LENGTH<=40, LOCATION<=5, MATERIAL<=2) [RHS<=0]` | #1444, #1589, #1597, #1615, #1616, #1778, #1792, #1821 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #1448 `PURPOSE <- (ID<=1, LANES<=0.6, LENGTH<=60, LOCATION<=4) [RHS<=0]` | #1524, #1596, #1693 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #1672 `PURPOSE <- (ERECTED<=1, LOCATION<=4, REL-L<=0, TYPE<=4) [RHS<=0]` | #1452, #1467, #1497, #1499, #1504, #1528, #1549, #1554, #1572, #1575, #1636, #1637, #1662, #1673, #1681, #1683, #1684, #1691, #1692, #1716, #1717, #1752, #1763, #1769, #1776, #1793, #1818, #1820, #1839, #1840 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1563 `PURPOSE <- (LANES<=0.6, LENGTH<=20, LOCATION<=4, MATERIAL<=4) [RHS<=0]` | #1453, #1532, #1669, #1772, #1784, #1810, #1814, #1838 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #1834 `PURPOSE <- (ERECTED<=0, LENGTH<=60) [RHS<=0]` | #1456, #1480, #1608, #1783 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #1461 `PURPOSE <- (LANES<=0.6, LOCATION<=0, REL-L<=0) [RHS<=0]` | #1664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1601 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=6, T-OR-D<=6) [RHS<=0]` | #1487 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1527 `PURPOSE <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, REL-L<=6) [RHS<=0]` | #1680 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1537 `PURPOSE <- (LANES<=0.6, LENGTH<=20, REL-L<=0, T-OR-D<=6, TYPE<=6) [RHS<=0]` | #1658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1806 `PURPOSE <- (ID<=1, LENGTH<=20, REL-L<=0, TYPE<=5) [RHS<=0]` | #1541, #1542, #1732, #1738, #1753 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 0 | #1558 `PURPOSE <- (LANES<=0.6, LOCATION<=0, T-OR-D<=6, TYPE<=6) [RHS<=0]` | #1687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1598 `PURPOSE <- (LANES<=0.6, LOCATION<=0, REL-L<=6, TYPE<=6) [RHS<=0]` | #1811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1743 `PURPOSE <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #1788 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1816 `PURPOSE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, LOCATION<=3) [RHS<=0]` | #1837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 50 | #1845 `LENGTH <- (ID<=1, LOCATION<=0, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=50]` | #1842, #1843, #1844, #1846, #1847, #1848, #1849, #1850, #1851, #1852 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 0 | #1944 `LENGTH <- (ID<=1, LANES<=0.6, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #1951, #1952, #1953, #1954, #1959, #1960, #1961, #1993, #1997, #2001, #2008, #2014, #2015, #2020, #2024 | condizione ridondante × 15 |
| RHS=LANES, soglia 0 | #2037 `LANES <- (ERECTED<=5, LENGTH<=30, SPAN<=5) [RHS<=0]` | #2025, #2039, #2052, #2061, #2064, #2085, #2088, #2089, #2090, #2110, #2111, #2124, #2133, #2141, #2171, #2172, #2175, #2194, #2196, #2204, #2213, #2214, #2216, #2228, #2230, #2231, #2235, #2236, #2248, #2257, #2264, #2278, #2288, #2290, #2328, #2349, #2353, #2385 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LANES, soglia 0 | #2054 `LANES <- (ERECTED<=6, LENGTH<=0, RIVER<=6) [RHS<=0]` | #2028, #2038, #2042, #2043, #2068, #2069, #2078, #2079, #2087, #2094, #2099, #2107, #2117, #2123, #2127, #2130, #2136, #2143, #2144, #2145, #2151, #2155, #2160, #2161, #2176, #2195, #2202, #2206, #2226, #2227, #2234, #2237, #2266, #2279, #2296, #2297, #2300, #2316, #2318, #2323, #2325, #2362 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #2035 `LANES <- (ERECTED<=6, LENGTH<=20, SPAN<=5) [RHS<=0]` | #2170, #2331 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #2387 `LANES <- (ERECTED<=1, LENGTH<=30) [RHS<=0]` | #2036, #2044, #2045, #2050, #2053, #2062, #2077, #2105, #2109, #2113, #2114, #2140, #2154, #2162, #2169, #2197, #2201, #2203, #2249, #2255, #2256, #2274, #2275, #2276, #2285, #2286, #2287, #2307, #2321, #2326, #2333, #2346, #2350, #2354, #2357, #2366, #2381, #2382, #2389, #2390 | condizione ridondante × 40 |
| RHS=LANES, soglia 0 | #2040 `LANES <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=4, PURPOSE<=6, T-OR-D<=6) [RHS<=0]` | #2066, #2131 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #2051 `LANES <- (CLEAR-G<=6, ERECTED<=6, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2291, #2367 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #2065 `LANES <- (ERECTED<=6, LENGTH<=30, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #2084, #2125, #2180, #2233, #2329, #2364, #2386 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2135 `LANES <- (CLEAR-G<=6, ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, T-OR-D<=6) [RHS<=0]` | #2086 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #2388 `LANES <- (ERECTED<=3, LENGTH<=10) [RHS<=0]` | #2142, #2215, #2232, #2265, #2268, #2315, #2317, #2319, #2324, #2337 | condizione ridondante × 10 |
| RHS=LANES, soglia 0 | #2153 `LANES <- (ID<=1, LENGTH<=0, TYPE<=5) [RHS<=0]` | #2183, #2199, #2322, #2363 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #2241 `LANES <- (CLEAR-G<=6, ERECTED<=3, LOCATION<=1, REL-L<=0, SPAN<=6, T-OR-D<=6) [RHS<=0]` | #2164, #2253, #2283 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2225 `LANES <- (LENGTH<=0, PURPOSE<=6, SPAN<=3, TYPE<=6) [RHS<=0]` | #2258, #2294 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #2263 `LANES <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, SPAN<=3, T-OR-D<=6, TYPE<=5) [RHS<=0]` | #2348 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #2272 `LANES <- (CLEAR-G<=6, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #2369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2392 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #2391, #2503, #2779 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2600 `CLEAR-G <- (LENGTH<=60, LOCATION<=1, REL-L<=0) [RHS<=0]` | #2395, #2419, #2471, #2481, #2607, #2615, #2631, #2724, #2743, #2757, #2791 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2744 `CLEAR-G <- (LENGTH<=60, LOCATION<=6, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #2418, #2480, #2588, #2792 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #2639 `CLEAR-G <- (LENGTH<=60, LOCATION<=6, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #2429, #2793 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2563 `CLEAR-G <- (LENGTH<=60, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #2430, #2579, #2790 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #2469 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | #2432, #2455, #2543, #2591, #2812 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #2485 `CLEAR-G <- (LENGTH<=60, LOCATION<=6, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #2482, #2506, #2577, #2590, #2595, #2614, #2663, #2681, #2704, #2762 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2601 `CLEAR-G <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #2504, #2546, #2613, #2630, #2632, #2742, #2763 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2505 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #2547, #2589, #2787 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #2621 `CLEAR-G <- (ERECTED<=6, LENGTH<=30, TYPE<=6) [RHS<=0]` | #2651 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2843 `T-OR-D <- (CLEAR-G<=6, ID<=1, LANES<=0.6, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #3038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2845 `T-OR-D <- (LENGTH<=40, LOCATION<=6, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #2872, #2918 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2846 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=6, SPAN<=5) [RHS<=0]` | #3149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2848 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #3198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3000 `T-OR-D <- (ERECTED<=2, LANES<=0.6, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #2849, #2850, #3001, #3002, #3107 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #3224 `T-OR-D <- (ERECTED<=6, LENGTH<=10) [RHS<=0]` | #2851, #2879, #2958, #3047, #3049, #3050, #3096, #3190 | condizione ridondante × 8 |
| RHS=T-OR-D, soglia 0 | #2852 `T-OR-D <- (LANES<=0.6, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #3084, #3168 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2892 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #2853, #2855, #2856, #2884, #2985, #3016, #3045, #3073, #3079, #3194, #3208 | condizione ridondante × 11 |
| RHS=T-OR-D, soglia 0 | #2854 `T-OR-D <- (LENGTH<=40, LOCATION<=6, TYPE<=4) [RHS<=0]` | #2878, #2984, #3040, #3072, #3155, #3185 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2857 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=4, PURPOSE<=6, REL-L<=6, TYPE<=5) [RHS<=0]` | #2858, #2935, #2936, #3074, #3157, #3158 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #3041 `T-OR-D <- (ERECTED<=2, LOCATION<=4, REL-L<=1, TYPE<=5) [RHS<=0]` | #2861, #2876, #2890, #2986, #3043, #3058, #3150 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2924 `T-OR-D <- (ERECTED<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #2864, #2865, #2871, #2875, #2905, #2916, #2917, #2919, #2921, #2932, #2968, #2988, #3059, #3061, #3069, #3131, #3146, #3175, #3187, #3188, #3189 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2866 `T-OR-D <- (ERECTED<=2, LOCATION<=4, PURPOSE<=6, REL-L<=1, SPAN<=6) [RHS<=0]` | #2867, #2868, #2880, #2949, #2951, #3012, #3024, #3067 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #2870 `T-OR-D <- (ID<=1, LANES<=0.6, PURPOSE<=6, REL-L<=1, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=0]` | #3105 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3225 `T-OR-D <- (ERECTED<=2, LANES<=0.6, LOCATION<=4, REL-L<=1, TYPE<=5) [RHS<=0]` | #2873, #2976, #2978 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #2908 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=6, SPAN<=6) [RHS<=0]` | #2881, #2930, #3098 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3161 `T-OR-D <- (ERECTED<=3, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #2882, #2909, #2948 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #2888 `T-OR-D <- (CLEAR-G<=6, ERECTED<=2, LANES<=0.6, LOCATION<=2, REL-L<=6) [RHS<=0]` | #2895, #3136 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2946 `T-OR-D <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #2891, #3113, #3129, #3200, #3211 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2893 `T-OR-D <- (CLEAR-G<=6, ERECTED<=3, LANES<=0.6, LOCATION<=2, SPAN<=5) [RHS<=0]` | #3137 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2903 `T-OR-D <- (CLEAR-G<=6, ERECTED<=2, LANES<=0.6, LOCATION<=1) [RHS<=0]` | #2894, #3003, #3123 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #3017 `T-OR-D <- (CLEAR-G<=6, ERECTED<=0, LANES<=0.6, LOCATION<=4, TYPE<=6) [RHS<=0]` | #2896, #3121 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2904 `T-OR-D <- (LENGTH<=10, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #2980, #3013, #3053, #3124, #3138 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #2910 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #2911, #2953, #3066, #3089 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2920 `T-OR-D <- (CLEAR-G<=6, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #3132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3048 `T-OR-D <- (ERECTED<=3, LENGTH<=60, TYPE<=5) [RHS<=0]` | #2922, #3056, #3165, #3166, #3167, #3178 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #2947 `T-OR-D <- (ERECTED<=0, ID<=1, SPAN<=6, TYPE<=4) [RHS<=0]` | #2931, #2950, #2972, #3023, #3103, #3169, #3201 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #3181 `T-OR-D <- (ERECTED<=6, ID<=1, LOCATION<=2, SPAN<=5) [RHS<=0]` | #2933, #2971, #2987, #3057, #3125, #3170 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #3142 `T-OR-D <- (ERECTED<=2, LOCATION<=3, SPAN<=6, TYPE<=5) [RHS<=0]` | #2934 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2952 `T-OR-D <- (ERECTED<=4, ID<=2, LOCATION<=3, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3025, #3104, #3195 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #2966 `T-OR-D <- (ERECTED<=0, ID<=1, LOCATION<=4) [RHS<=0]` | #2954, #2973, #3036, #3094, #3152, #3159, #3171, #3177, #3202 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3197 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=4) [RHS<=0]` | #2963 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2969 `T-OR-D <- (LENGTH<=0, TYPE<=4) [RHS<=0]` | #3117 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2981 `T-OR-D <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3144 `T-OR-D <- (ERECTED<=0, LOCATION<=3, TYPE<=5) [RHS<=0]` | #3010, #3031, #3097, #3176 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #3011 `T-OR-D <- (ERECTED<=4, LOCATION<=1, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #3087, #3151, #3180, #3203 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3014 `T-OR-D <- (LANES<=0.6, LENGTH<=60, SPAN<=5, TYPE<=5) [RHS<=0]` | #3035, #3116 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3015 `T-OR-D <- (CLEAR-G<=6, ID<=1, LENGTH<=10) [RHS<=0]` | #3153 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3042 `T-OR-D <- (ERECTED<=2, LOCATION<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #3070, #3143, #3182 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3082 `T-OR-D <- (ERECTED<=6, LANES<=0.6, LENGTH<=60, TYPE<=4) [RHS<=0]` | #3154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3214 `T-OR-D <- (CLEAR-G<=6, LENGTH<=10, TYPE<=5) [RHS<=0]` | #3083 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3140 `T-OR-D <- (ERECTED<=3, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #3088, #3141 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3093 `T-OR-D <- (ERECTED<=3, LANES<=0.6, LOCATION<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #3212 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3110 `T-OR-D <- (ID<=1, LENGTH<=40, REL-L<=1, RIVER<=6) [RHS<=0]` | #3164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3118 `T-OR-D <- (LANES<=0.6, LENGTH<=60, REL-L<=1, TYPE<=4) [RHS<=0]` | #3119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3139 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #3186 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3259 `MATERIAL <- (LENGTH<=20, LOCATION<=6, REL-L<=0) [RHS<=3]` | #3246, #3265, #3279, #3308, #3350, #3352 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #3253 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=1) [RHS<=3]` | #3262, #3291, #3311 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #3254 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=6) [RHS<=3]` | #3261, #3276, #3277, #3303, #3304, #3305, #3339 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 3 | #3255 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, SPAN<=3) [RHS<=3]` | #3256, #3287, #3306 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3257 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=2, SPAN<=5) [RHS<=3]` | #3321 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3300 `MATERIAL <- (ERECTED<=6, LANES<=0.6, LENGTH<=60) [RHS<=3]` | #3266, #3357, #3358 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #3363 `MATERIAL <- (ERECTED<=6, LENGTH<=20) [RHS<=3]` | #3268 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3332 `MATERIAL <- (ERECTED<=4, LENGTH<=60, REL-L<=0) [RHS<=3]` | #3272, #3285, #3312, #3314, #3333, #3334 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3313 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #3274, #3319, #3326, #3338, #3343, #3344 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #3278 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, SPAN<=5) [RHS<=3]` | #3354 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3349 `MATERIAL <- (CLEAR-G<=6, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=3, TYPE<=6) [RHS<=3]` | #3283, #3307 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3309 `MATERIAL <- (LENGTH<=10, LOCATION<=5, SPAN<=3, TYPE<=6) [RHS<=3]` | #3302, #3337 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3327 `MATERIAL <- (LENGTH<=50, LOCATION<=6, REL-L<=1, SPAN<=3, TYPE<=6) [RHS<=3]` | #3328, #3329, #3335, #3336 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3369 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #3522 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3371 `MATERIAL <- (ERECTED<=1, LENGTH<=60, SPAN<=3) [RHS<=0]` | #3384, #3469, #3470, #3496, #3569, #3577, #3586, #3596, #3607, #3622, #3655 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #3682 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #3383, #3396, #3440, #3499, #3509, #3512, #3519, #3557, #3606, #3656, #3673 | condizione ridondante × 11 |
| RHS=MATERIAL, soglia 0 | #3402 `MATERIAL <- (ID<=1, LENGTH<=30, SPAN<=5, TYPE<=3) [RHS<=0]` | #3385, #3392, #3406, #3468, #3479, #3495, #3520, #3521, #3526, #3527, #3533, #3555, #3671 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3391 `MATERIAL <- (ERECTED<=0, LOCATION<=6, REL-L<=0) [RHS<=0]` | #3387, #3413 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3418 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3393, #3444, #3548, #3560, #3659, #3660, #3672 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3664 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #3395, #3441, #3448, #3535, #3621, #3657 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #3625 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #3409, #3410, #3420, #3422, #3518 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #3421 `MATERIAL <- (ERECTED<=1, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #3517 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3447 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #3595 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3453 `MATERIAL <- (LENGTH<=40, LOCATION<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #3458, #3598, #3604, #3635 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #3605 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, TYPE<=5) [RHS<=0]` | #3483, #3556, #3580 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #3497 `MATERIAL <- (ERECTED<=0, REL-L<=0, RIVER<=6) [RHS<=0]` | #3486, #3513, #3540, #3579, #3599, #3618, #3653 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3562 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #3645 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3642 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #3594 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3620 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=30, TYPE<=5) [RHS<=0]` | #3675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3688 `SPAN <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, T-OR-D<=6, TYPE<=6) [RHS<=6]` | #3735, #3736, #3768, #3769, #3805, #3827 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=SPAN, soglia 6 | #3763 `SPAN <- (ID<=1, LOCATION<=3, MATERIAL<=2, PURPOSE<=3, REL-L<=0, RIVER<=6) [RHS<=6]` | #3689, #3723, #3748, #3765, #3767, #3786, #3787, #3790, #3815 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #3708 `SPAN <- (LENGTH<=40, LOCATION<=6, REL-L<=0) [RHS<=6]` | #3691, #3740, #3804, #3829 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3693 `SPAN <- (ID<=1, LENGTH<=50, PURPOSE<=6) [RHS<=6]` | #3698 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3724 `SPAN <- (ERECTED<=0, RIVER<=6) [RHS<=6]` | #3694, #3729, #3730, #3757, #3759, #3760, #3761, #3783, #3795, #3812, #3821, #3822, #3823, #3824, #3832, #3844, #3845, #3849 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #3734 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #3742, #3794, #3803, #3828 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #3741 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=6) [RHS<=6]` | #3835 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3766 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=3, PURPOSE<=6, REL-L<=6, RIVER<=6, TYPE<=4) [RHS<=6]` | #3792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3816 `SPAN <- (LENGTH<=60, LOCATION<=2, RIVER<=6) [RHS<=6]` | #3841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #4073 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=0, TYPE<=6) [RHS<=0]` | #3871, #3947, #3955, #4032, #4074, #4075 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #4083 `SPAN <- (ERECTED<=1, LENGTH<=30) [RHS<=0]` | #3880, #3881, #3976, #4036, #4061 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #4088 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #4130, #4142 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4091 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4105 `REL-L <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #4092, #4151, #4167, #4168 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #4093 `REL-L <- (ERECTED<=6, ID<=1, PURPOSE<=6, RIVER<=6, T-OR-D<=6) [RHS<=2]` | #4201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4145 `REL-L <- (ID<=1, LANES<=0.6, MATERIAL<=4, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4094 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4095 `REL-L <- (ID<=1, LENGTH<=60, RIVER<=6, SPAN<=5) [RHS<=2]` | #4240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4239 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=6, SPAN<=6) [RHS<=2]` | #4096 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4230 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #4097, #4111, #4114, #4121, #4129 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #4098 `REL-L <- (ID<=1, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #4120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4208 `REL-L <- (ID<=1, LENGTH<=60, TYPE<=4) [RHS<=2]` | #4099, #4128 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4100 `REL-L <- (CLEAR-G<=6, LANES<=0.6, RIVER<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4101 `REL-L <- (ID<=1, LENGTH<=30, RIVER<=6) [RHS<=2]` | #4158 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4122 `REL-L <- (CLEAR-G<=6, LENGTH<=10, SPAN<=5, TYPE<=6) [RHS<=2]` | #4102, #4123, #4195 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #4103 `REL-L <- (LENGTH<=0, LOCATION<=6, TYPE<=6) [RHS<=2]` | #4134, #4210 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4106 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4177, #4197 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4107 `REL-L <- (ERECTED<=6, LENGTH<=60, RIVER<=6) [RHS<=2]` | #4118, #4119, #4141, #4147, #4182, #4194, #4218, #4237, #4238 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 2 | #4108 `REL-L <- (ERECTED<=6, ID<=1, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=2]` | #4137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4109 `REL-L <- (LANES<=0.6, LENGTH<=30, RIVER<=6, TYPE<=6) [RHS<=2]` | #4175, #4206, #4242 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #4169 `REL-L <- (LENGTH<=40, LOCATION<=6, SPAN<=5, TYPE<=6) [RHS<=2]` | #4112, #4117 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4223 `REL-L <- (ERECTED<=6, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #4115 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4116 `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4125 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4165 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4126 `REL-L <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4192, #4236 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4127 `REL-L <- (ERECTED<=6, LENGTH<=60, MATERIAL<=4, PURPOSE<=6) [RHS<=2]` | #4180, #4207 | sbilanciata × 2 |
| RHS=REL-L, soglia 2 | #4150 `REL-L <- (LENGTH<=10, MATERIAL<=2, SPAN<=5) [RHS<=2]` | #4131, #4173 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4132 `REL-L <- (LENGTH<=20, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=2]` | #4164, #4212, #4213 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4133 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #4157, #4190 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4135 `REL-L <- (LANES<=0.6, LENGTH<=60, MATERIAL<=4, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #4140, #4231 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4233 `REL-L <- (ERECTED<=6, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4136 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4221 `REL-L <- (LANES<=0.6, LOCATION<=6, MATERIAL<=4, SPAN<=6, TYPE<=4) [RHS<=2]` | #4143, #4224 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4241 `REL-L <- (ERECTED<=2, LENGTH<=60) [RHS<=2]` | #4144, #4222 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4188 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=6) [RHS<=2]` | #4149 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4152 `REL-L <- (ERECTED<=2, LOCATION<=6, PURPOSE<=6, SPAN<=6) [RHS<=2]` | #4229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4153 `REL-L <- (ID<=1, LANES<=0.6, LOCATION<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4178 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4227 `REL-L <- (ERECTED<=5, LOCATION<=3, SPAN<=6) [RHS<=2]` | #4154 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4193 `REL-L <- (LENGTH<=60, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #4155, #4215 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4156 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=6, T-OR-D<=6) [RHS<=2]` | #4225 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4159 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=6, SPAN<=6) [RHS<=2]` | #4214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4161 `REL-L <- (ERECTED<=0, PURPOSE<=6, RIVER<=6) [RHS<=2]` | #4162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4163 `REL-L <- (LENGTH<=10, MATERIAL<=4, RIVER<=6) [RHS<=2]` | #4217 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4226 `REL-L <- (ID<=1, LENGTH<=30, LOCATION<=6) [RHS<=2]` | #4176 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4232 `REL-L <- (LENGTH<=30, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #4181, #4183 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4187 `REL-L <- (ERECTED<=0, ID<=1, LOCATION<=6) [RHS<=2]` | #4219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4189 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=6) [RHS<=2]` | #4228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4209 `REL-L <- (ID<=1, LENGTH<=20, TYPE<=6) [RHS<=2]` | #4200 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4264 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=3, T-OR-D<=6, TYPE<=4) [RHS<=1]` | #4243, #4248, #4257, #4258, #4276, #4300, #4313, #4314, #4329, #4331, #4341, #4355, #4371, #4376, #4377, #4392, #4404, #4418 | condizione ridondante × 18 |
| RHS=REL-L, soglia 1 | #4249 `REL-L <- (LENGTH<=20, LOCATION<=6, TYPE<=4) [RHS<=1]` | #4244, #4250, #4254, #4261, #4266, #4269, #4280, #4292, #4296, #4322, #4325, #4339, #4351, #4401, #4444 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #4369 `REL-L <- (ERECTED<=3, LENGTH<=30, TYPE<=5) [RHS<=1]` | #4245, #4271, #4277, #4290, #4299, #4306, #4317, #4394, #4422, #4424, #4458, #4468 | condizione ridondante × 12 |
| RHS=REL-L, soglia 1 | #4246 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, T-OR-D<=6, TYPE<=5) [RHS<=1]` | #4427 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4247 `REL-L <- (CLEAR-G<=6, ERECTED<=0, ID<=2, TYPE<=4) [RHS<=1]` | #4263 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4251 `REL-L <- (LENGTH<=0, LOCATION<=6, TYPE<=5) [RHS<=1]` | #4256, #4262, #4270, #4294, #4302, #4323, #4326, #4328, #4340, #4363, #4367, #4372, #4389, #4396, #4428, #4430, #4433, #4464 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #4252 `REL-L <- (ERECTED<=2, ID<=1, LANES<=0.6, LOCATION<=5, MATERIAL<=2, T-OR-D<=6) [RHS<=1]` | #4275, #4297, #4298, #4354, #4470 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #4253 `REL-L <- (ID<=1, LANES<=0.6, LENGTH<=30, LOCATION<=2) [RHS<=1]` | #4327, #4386, #4388, #4439 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 1 | #4259 `REL-L <- (ERECTED<=0, LANES<=0.6, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=1]` | #4315, #4360, #4393 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4260 `REL-L <- (LENGTH<=10, RIVER<=6, SPAN<=5, T-OR-D<=6, TYPE<=5) [RHS<=1]` | #4265, #4278, #4301, #4333, #4342, #4364, #4391, #4445 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #4332 `REL-L <- (CLEAR-G<=6, ERECTED<=2, LENGTH<=10) [RHS<=1]` | #4267, #4274, #4291, #4295, #4318, #4368, #4421, #4446 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4452 `REL-L <- (ERECTED<=0, LOCATION<=1) [RHS<=1]` | #4268, #4272, #4273, #4279, #4344, #4349, #4379, #4381, #4390, #4397, #4414, #4429, #4431, #4432, #4434, #4435, #4436, #4440, #4448, #4454, #4455, #4456, #4469 | condizione ridondante × 23 |
| RHS=REL-L, soglia 1 | #4287 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #4282, #4413 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #4370 `REL-L <- (ERECTED<=0, LENGTH<=60, TYPE<=6) [RHS<=1]` | #4283, #4309, #4423 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #4352 `REL-L <- (ERECTED<=3, LANES<=0.6, LOCATION<=1) [RHS<=1]` | #4285, #4286, #4437 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #4359 `REL-L <- (LENGTH<=10, RIVER<=6, T-OR-D<=6, TYPE<=4) [RHS<=1]` | #4303, #4361, #4387, #4395, #4457, #4460, #4461, #4467, #4473 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4304 `REL-L <- (LANES<=0.6, LENGTH<=40, LOCATION<=3, RIVER<=1, TYPE<=4) [RHS<=1]` | #4337 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4308 `REL-L <- (ERECTED<=0, ID<=1, SPAN<=5, TYPE<=5) [RHS<=1]` | #4406, #4438 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4311 `REL-L <- (CLEAR-G<=6, ERECTED<=0, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=1]` | #4336, #4466 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4343 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=6, T-OR-D<=6, TYPE<=4) [RHS<=1]` | #4312, #4324, #4330, #4334, #4356, #4374, #4375, #4403, #4417, #4420, #4447, #4465 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4348 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=1]` | #4338, #4405, #4416, #4419 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #4345 `REL-L <- (LENGTH<=60, LOCATION<=0, SPAN<=5) [RHS<=1]` | #4358 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4472 `REL-L <- (ERECTED<=2, LENGTH<=0) [RHS<=1]` | #4350, #4382, #4383, #4384, #4453 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #4362 `REL-L <- (ERECTED<=0, ID<=1, RIVER<=6, TYPE<=5) [RHS<=1]` | #4409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4398 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=1]` | #4450 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4459 `REL-L <- (ERECTED<=3, LENGTH<=60, SPAN<=5, TYPE<=5) [RHS<=1]` | #4441 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4471 `REL-L <- (ID<=1, LENGTH<=20, LOCATION<=2) [RHS<=1]` | #4442, #4443, #4449 | condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #4604 `REL-L <- (ERECTED<=2, LENGTH<=60, LOCATION<=2) [RHS<=0]` | #4478, #4496, #4527, #4529, #4541, #4543, #4544, #4545, #4546, #4568, #4578, #4602, #4611, #4613, #4614, #4628, #4634, #4636, #4687, #4688, #4689, #4690, #4691, #4692, #4693, #4710, #4711, #4712, #4713, #4719, #4734, #4741, #4743, #4752, #4767, #4781, #4787, #4788, #4795 | condizione ridondante × 39 |
| RHS=REL-L, soglia 0 | #4481 `REL-L <- (ID<=1, LENGTH<=0, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #4482, #4490, #4491, #4492, #4494, #4498, #4500, #4503, #4515, #4522, #4530, #4550, #4551, #4561, #4563, #4565, #4574, #4595, #4638, #4652, #4676, #4721, #4790 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=REL-L, soglia 0 | #4607 `REL-L <- (ERECTED<=6, LENGTH<=60, LOCATION<=1) [RHS<=0]` | #4495, #4507, #4526, #4533, #4536, #4577, #4598, #4601, #4609, #4620, #4642, #4657, #4658, #4668, #4674, #4680, #4685, #4686, #4705, #4706, #4707, #4708, #4709, #4718, #4720, #4733, #4742, #4763, #4764, #4765, #4768, #4791, #4792, #4801, #4802 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #4499 `REL-L <- (ERECTED<=2, LENGTH<=20, RIVER<=6) [RHS<=0]` | #4497, #4501, #4504, #4508, #4516, #4523, #4548, #4555, #4557, #4562, #4564, #4566, #4567, #4585, #4606, #4639, #4641, #4653, #4656, #4666, #4716, #4731, #4780, #4783, #4800 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4510 `REL-L <- (ERECTED<=3, ID<=1, LANES<=0.6, LOCATION<=1, MATERIAL<=4) [RHS<=0]` | #4509, #4630, #4775 | condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #4612 `REL-L <- (ERECTED<=2, LENGTH<=0, PURPOSE<=6) [RHS<=0]` | #4513, #4521, #4528, #4531, #4534, #4571, #4589, #4654, #4697, #4779 | condizione ridondante × 10 |
| RHS=REL-L, soglia 0 | #4583 `REL-L <- (ERECTED<=0, ID<=1, MATERIAL<=4, RIVER<=6, TYPE<=5) [RHS<=0]` | #4532, #4588, #4617, #4646, #4649, #4715, #4761, #4782 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #4695 `REL-L <- (ID<=1, LENGTH<=40, LOCATION<=4, TYPE<=5) [RHS<=0]` | #4535, #4647, #4661 | condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #4592 `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=60, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #4542, #4580, #4593, #4648, #4737 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 0 | #4549 `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=0]` | #4777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4556 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=10, RIVER<=6, TYPE<=5) [RHS<=0]` | #4665, #4744, #4748, #4758, #4772, #4812 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #4605 `REL-L <- (ERECTED<=2, LENGTH<=20, LOCATION<=6) [RHS<=0]` | #4558, #4559, #4582, #4640, #4655, #4698, #4785 | condizione ridondante × 7 |
| RHS=REL-L, soglia 0 | #4572 `REL-L <- (LANES<=0.6, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #4730, #4745, #4747, #4773, #4818, #4819 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #4581 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=2, MATERIAL<=4) [RHS<=0]` | #4662 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4622 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #4599, #4673, #4684, #4703, #4714, #4722, #4726, #4735, #4736 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=REL-L, soglia 0 | #4755 `REL-L <- (CLEAR-G<=6, LENGTH<=20, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #4619 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #4621 `REL-L <- (ID<=1, LENGTH<=60, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #4725 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #4635 `REL-L <- (LENGTH<=40, LOCATION<=2, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #4624, #4702, #4723, #4814 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #4643 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=0, SPAN<=5) [RHS<=0]` | #4727 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #4644 `REL-L <- (CLEAR-G<=6, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #4683, #4754 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #4696 `REL-L <- (ID<=1, LENGTH<=30, LOCATION<=2, TYPE<=6) [RHS<=0]` | #4740, #4784 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #4771 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=10, LOCATION<=2, SPAN<=5) [RHS<=0]` | #4728 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #4809 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #4729, #4810 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4797 `REL-L <- (CLEAR-G<=6, ERECTED<=0, LENGTH<=60, T-OR-D<=6) [RHS<=0]` | #4746, #4762, #4776, #4798 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4829 `TYPE <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=4, PURPOSE<=6, T-OR-D<=6) [RHS<=6]` | #4825, #4850, #4971 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4835 `TYPE <- (ID<=1, LANES<=0.6, LENGTH<=60, LOCATION<=1) [RHS<=6]` | #4856, #4874, #4876, #4915, #4959, #4969, #4984 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #4838 `TYPE <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=2) [RHS<=6]` | #4849 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4839 `TYPE <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=3) [RHS<=6]` | #4920 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4863 `TYPE <- (ID<=1, LANES<=0.6, LOCATION<=1, MATERIAL<=4, SPAN<=5) [RHS<=6]` | #4840, #4998 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4952 `TYPE <- (ID<=1, LENGTH<=0, MATERIAL<=2) [RHS<=6]` | #4848, #4869, #4898, #4926, #4931, #4960, #4961, #4975, #4986 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #4958 `TYPE <- (ERECTED<=0, ID<=1, LANES<=0.6) [RHS<=6]` | #4877 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4881 `TYPE <- (ID<=1, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #4913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4887 `TYPE <- (ID<=1, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #4901, #4902 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #4908 `TYPE <- (CLEAR-G<=6, ID<=1, LOCATION<=1, PURPOSE<=6, SPAN<=6) [RHS<=6]` | #4995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #5030 `TYPE <- (CLEAR-G<=6, ID<=1, LOCATION<=0, MATERIAL<=2, T-OR-D<=6) [RHS<=5]` | #5049 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5093 `TYPE <- (ERECTED<=3, ID<=1, LANES<=0.6, LOCATION<=1, MATERIAL<=2) [RHS<=0]` | #5339 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #5100 `TYPE <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=2, PURPOSE<=6) [RHS<=0]` | #5170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5127 `TYPE <- (CLEAR-G<=6, ID<=1, LOCATION<=0, MATERIAL<=2, PURPOSE<=5) [RHS<=0]` | #5155, #5355 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #5378 `TYPE <- (ERECTED<=2, LENGTH<=0) [RHS<=0]` | #5182, #5219, #5258, #5304, #5346, #5366 | condizione ridondante × 6 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 3230 | `MATERIAL <- (TYPE<=6) [RHS<=5]` | 265 |
| 3233 | `MATERIAL <- (SPAN<=6) [RHS<=5]` | 410 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 55.31%; il minimo è 55.31%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5381 a 4175 regole riduce il termine quadratico di circa **1.7 volte** ((5381/4175)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 3810 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_70_1/soglia_6/rfd_potate_bridges_70_1_soglia_6.csv`
