# Potatura semantica delle RFD — bridges_70_3, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_bridges.csv`
- Dataset: `bridges_70_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5381 |
| RFD dopo il pruning | 4105 |
| RFD rimosse | 1276 |
| Riduzione | 23.7% |
| Gruppi (RHS, soglia RHS) | 38 |
| Cluster totali | 4105 |
| Cluster con più di una RFD | 279 |
| Cluster da una sola RFD | 3826 |
| RFD con donor set vuoto (non fuse) | 3646 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.72x |

## Lettura del risultato

La riduzione è 23.7% (1276 regole su 5381). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 279 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=SPAN, soglia RHS=6. Cluster di 3 regole; rappresentante scelta: #3844 `SPAN <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6) [RHS<=6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3700 | `SPAN <- (LENGTH<=40, PURPOSE<=6, RIVER<=6) [RHS<=6]` | 3 | 17 | 0.1538 | 0.0769 | sbilanciata (somma distanze 0.1538 contro 0.0769) |
| 3730 | `SPAN <- (ID<=3, LENGTH<=40, LOCATION<=6, PURPOSE<=6) [RHS<=6]` | 4 | 13 | 0.0769 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 3844 | `SPAN <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6) [RHS<=6]` | 3 | 13 | 0.0769 | 0.0000 | **rappresentante** |

La regola #3730 ha 4 attributi LHS contro 3 di #3844, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=REL-L, soglia RHS=1. Cluster di 14 regole; rappresentante scelta: #4442 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=3, SPAN<=6, TYPE<=4) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4278 | `REL-L <- (ERECTED<=3, ID<=1, RIVER<=6, SPAN<=6, TYPE<=5) [RHS<=1]` | 5 | 6 | 2.1667 | 0.1667 | sbilanciata (somma distanze 2.1667 contro 0.5000) |
| 4442 | `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=3, SPAN<=6, TYPE<=4) [RHS<=1]` | 5 | 5 | 0.5000 | 0.0000 | **rappresentante** |
| 4443 | `REL-L <- (ERECTED<=5, ID<=1, LOCATION<=4, SPAN<=6, TYPE<=4) [RHS<=1]` | 5 | 5 | 0.5000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #4442 ha la somma di distanze minima (0.5000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #4278 (2.1667). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 6 | #835 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #750, #757, #759, #765, #787, #809, #810, #811, #822, #826, #832, #833, #834, #847, #848, #854, #855, #876, #884, #885, #914, #917, #925 | condizione ridondante × 23 |
| RHS=LOCATION, soglia 6 | #902 `LOCATION <- (ERECTED<=2, LENGTH<=40, REL-L<=0) [RHS<=6]` | #767, #791, #793, #794, #795, #801, #802, #803, #805, #815, #816, #849, #853, #856, #857, #869, #870, #898, #899, #900, #909, #910, #921 | condizione ridondante × 23 |
| RHS=LOCATION, soglia 6 | #782 `LOCATION <- (LANES<=0.6, LENGTH<=60, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #789 `LOCATION <- (LANES<=0.6, LENGTH<=60, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #790, #843 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #958 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=5]` | #938, #940, #944, #954, #957, #962, #972, #987, #991, #995, #1001, #1018, #1021, #1024, #1025, #1027, #1038, #1054, #1055, #1056, #1063, #1064, #1067, #1069, #1070, #1071 | condizione ridondante × 26 |
| RHS=LOCATION, soglia 5 | #1049 `LOCATION <- (LANES<=0.6, LENGTH<=20, REL-L<=1, RIVER<=6) [RHS<=5]` | #948, #1035 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 5 | #951 `LOCATION <- (LANES<=0.6, LENGTH<=10, RIVER<=6) [RHS<=5]` | #993 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1023 `LOCATION <- (ID<=1, LENGTH<=20, REL-L<=0, RIVER<=6) [RHS<=5]` | #960, #998, #1028, #1046, #1047, #1053, #1061, #1073 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 5 | #999 `LOCATION <- (LANES<=0.6, LENGTH<=40, MATERIAL<=2, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=5]` | #967 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #974 `LOCATION <- (ERECTED<=0, ID<=1, LANES<=0.6, RIVER<=1) [RHS<=5]` | #1039 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 3 | #1153 `LOCATION <- (LANES<=0.6, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=3]` | #1137, #1152, #1165, #1191, #1200, #1210, #1212 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 3 | #1154 `LOCATION <- (LENGTH<=0, RIVER<=6, SPAN<=5, TYPE<=4) [RHS<=3]` | #1147, #1166, #1180, #1187 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #1161 `LOCATION <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=0, RIVER<=6) [RHS<=3]` | #1184, #1194 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #1188 `LOCATION <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=0, REL-L<=0, SPAN<=5) [RHS<=3]` | #1203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #1268 `LOCATION <- (ID<=1, LENGTH<=0, REL-L<=0, RIVER<=6) [RHS<=2]` | #1232, #1240, #1257, #1260, #1269, #1270, #1275, #1278, #1284, #1290, #1294, #1306 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 20 | #1860 `LENGTH <- (CLEAR-G<=6, ERECTED<=0, LOCATION<=2, PURPOSE<=6, TYPE<=6) [RHS<=20]` | #1855, #1873, #1875, #1880, #1883, #1887, #1889, #1897, #1899, #1904, #1907, #1911, #1915, #1920, #1922, #1927 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LENGTH, soglia 20 | #1861 `LENGTH <- (CLEAR-G<=6, ERECTED<=0, LOCATION<=4, PURPOSE<=6, TYPE<=4) [RHS<=20]` | #1856, #1865, #1867, #1869, #1876, #1878, #1879, #1881, #1885, #1893, #1901, #1902, #1916, #1917, #1925, #1926, #1933, #1935, #1936 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LENGTH, soglia 20 | #1906 `LENGTH <- (CLEAR-G<=6, ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=20]` | #1862, #1874, #1877, #1882, #1884, #1886, #1888, #1890, #1892, #1894, #1895, #1898, #1903, #1908, #1909, #1910, #1912, #1918, #1921, #1923, #1928, #1937 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 0 | #1979 `LENGTH <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LOCATION<=4, PURPOSE<=6) [RHS<=0]` | #1939, #1984, #1988, #1989, #1995, #2002, #2004, #2011, #2013, #2016 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2392 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #2391, #2399, #2422, #2455, #2512, #2593, #2698, #2761 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #2415 `CLEAR-G <- (ERECTED<=5, LENGTH<=60, RIVER<=1) [RHS<=0]` | #2401, #2410, #2411, #2416, #2417, #2443, #2483, #2513, #2517, #2522, #2530, #2548, #2566, #2580, #2612, #2695, #2728, #2758, #2759, #2767, #2781, #2830 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #2447 `CLEAR-G <- (ID<=1, LANES<=0.6, LOCATION<=0) [RHS<=0]` | #2408, #2536, #2542, #2575, #2578, #2638, #2649, #2709, #2804, #2806, #2828, #2832 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2503 `CLEAR-G <- (LENGTH<=60, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #2418, #2588, #2639, #2744, #2790 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2469 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | #2420, #2425, #2432, #2462, #2495, #2508, #2543, #2545, #2591, #2605, #2777, #2778, #2780, #2786, #2787, #2788, #2810, #2821 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2430 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=0]` | #2461, #2463, #2494, #2523, #2686, #2809 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #2451 `CLEAR-G <- (LENGTH<=10, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #2434, #2435, #2471, #2472, #2541, #2544, #2576, #2594, #2693, #2694, #2696, #2697, #2704 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #2444 `CLEAR-G <- (LANES<=0.6, LENGTH<=50, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=0]` | #2454, #2760 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2505 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #2547, #2589 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2540 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=6) [RHS<=0]` | #2526, #2554, #2564 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2535 `CLEAR-G <- (LANES<=0.6, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #2671, #2672 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2549 `CLEAR-G <- (LANES<=0.6, LOCATION<=1, MATERIAL<=4, REL-L<=6, TYPE<=5) [RHS<=0]` | #2805 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2754 `CLEAR-G <- (LANES<=0.6, LENGTH<=60, MATERIAL<=4, RIVER<=6, TYPE<=5) [RHS<=0]` | #2550 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2563 `CLEAR-G <- (LENGTH<=60, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #2812 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2750 `CLEAR-G <- (LENGTH<=40, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=6) [RHS<=0]` | #2716 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2724 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #2757 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2993 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #2843, #3158 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2855 `T-OR-D <- (LENGTH<=0, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2845, #2856, #2985, #3194 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2846 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=6, SPAN<=5) [RHS<=0]` | #3149, #3164 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2847 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=6) [RHS<=0]` | #2891, #2945, #2946, #3095, #3211, #3216, #3217 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2916 `T-OR-D <- (ERECTED<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=0]` | #2849, #2875, #2876, #2920, #2933, #2934, #2971, #2975, #2978, #2987, #3012, #3025, #3057, #3067, #3086, #3104, #3107, #3136, #3195, #3201, #3203 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #2854 `T-OR-D <- (LENGTH<=40, LOCATION<=6, TYPE<=4) [RHS<=0]` | #2878, #3040 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2857 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=4, PURPOSE<=6, REL-L<=6, TYPE<=5) [RHS<=0]` | #2858, #2935, #2936, #3074, #3157 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #3142 `T-OR-D <- (ERECTED<=2, LOCATION<=3, SPAN<=6, TYPE<=5) [RHS<=0]` | #2865, #3087, #3131, #3150, #3169 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #2870 `T-OR-D <- (ID<=1, LANES<=0.6, PURPOSE<=6, REL-L<=1, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=0]` | #3105 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2918 `T-OR-D <- (LENGTH<=40, MATERIAL<=4, RIVER<=1, TYPE<=5) [RHS<=0]` | #2872 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3026 `T-OR-D <- (LANES<=0.6, LENGTH<=60, RIVER<=1, TYPE<=5) [RHS<=0]` | #2874, #3027 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2879 `T-OR-D <- (ID<=2, LENGTH<=30, SPAN<=5, TYPE<=4) [RHS<=0]` | #3050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2925 `T-OR-D <- (CLEAR-G<=6, ID<=1, LANES<=0.6, LENGTH<=40) [RHS<=0]` | #2883, #3205 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2892 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #2884 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2943 `T-OR-D <- (ID<=1, LANES<=0.6, LENGTH<=60, RIVER<=6) [RHS<=0]` | #2889 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2899 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, RIVER<=6) [RHS<=0]` | #2904, #2980, #3020 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3046 `T-OR-D <- (ERECTED<=1, LENGTH<=60, TYPE<=6) [RHS<=0]` | #2900, #2901, #3037, #3126, #3127, #3128, #3219 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #2954 `T-OR-D <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=6, TYPE<=4) [RHS<=0]` | #2905, #2973 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3030 `T-OR-D <- (CLEAR-G<=6, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | #2906, #2955, #2994 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #2910 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #2911, #3089 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2995 `T-OR-D <- (LANES<=0.6, LENGTH<=60, LOCATION<=1) [RHS<=0]` | #2913, #2996, #3062, #3063, #3199, #3200 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3165 `T-OR-D <- (ERECTED<=6, LENGTH<=50, REL-L<=1) [RHS<=0]` | #2922, #3056, #3166, #3167, #3178 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2924 `T-OR-D <- (ERECTED<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #3102 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2938 `T-OR-D <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #3184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2939 `T-OR-D <- (LENGTH<=40, LOCATION<=0) [RHS<=0]` | #3064, #3065, #3115, #3173, #3206 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #2947 `T-OR-D <- (ERECTED<=0, ID<=1, SPAN<=6, TYPE<=4) [RHS<=0]` | #3051, #3179 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2950 `T-OR-D <- (ERECTED<=6, ID<=1, LOCATION<=3, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #3023, #3103 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3214 `T-OR-D <- (CLEAR-G<=6, LENGTH<=10, TYPE<=5) [RHS<=0]` | #2963, #3154, #3197, #3213 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=T-OR-D, soglia 0 | #2964 `T-OR-D <- (ERECTED<=2, ID<=1, LANES<=0.6, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=0]` | #2982, #3191 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2984 `T-OR-D <- (LENGTH<=40, RIVER<=1, TYPE<=4) [RHS<=0]` | #3072, #3155, #3185 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #3009 `T-OR-D <- (LENGTH<=10, LOCATION<=4, SPAN<=5) [RHS<=0]` | #3033, #3034, #3204 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #3014 `T-OR-D <- (LANES<=0.6, LENGTH<=60, SPAN<=5, TYPE<=5) [RHS<=0]` | #3035, #3116 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3016 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=6, REL-L<=1) [RHS<=0]` | #3045, #3071, #3079, #3218 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #3220 `T-OR-D <- (LANES<=0.6, LENGTH<=60, LOCATION<=6, TYPE<=4) [RHS<=0]` | #3021, #3054, #3055, #3122, #3130, #3215 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #3036 `T-OR-D <- (ERECTED<=0, ID<=1, RIVER<=6, TYPE<=4) [RHS<=0]` | #3171 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3210 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=2, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #3038 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3042 `T-OR-D <- (ERECTED<=2, LOCATION<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #3070 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3110 `T-OR-D <- (ID<=1, LENGTH<=40, REL-L<=1, RIVER<=6) [RHS<=0]` | #3053, #3135, #3138 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #3229 `MATERIAL <- (T-OR-D<=6) [RHS<=5]` | #3233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3244 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=30) [RHS<=3]` | #3250, #3268, #3280, #3297, #3302, #3309, #3317 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3246 `MATERIAL <- (ID<=1, LENGTH<=60, LOCATION<=6, REL-L<=0) [RHS<=3]` | #3266, #3314 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3248 `MATERIAL <- (ID<=1, LENGTH<=30, RIVER<=6, SPAN<=5) [RHS<=3]` | #3269, #3288, #3323 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #3253 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=1) [RHS<=3]` | #3249, #3258, #3264, #3267, #3275, #3286, #3312, #3322, #3333, #3337, #3366 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #3252 `MATERIAL <- (CLEAR-G<=6, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #3262, #3282, #3299, #3328, #3335, #3346, #3348 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #3254 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=6) [RHS<=3]` | #3261 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3255 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, SPAN<=3) [RHS<=3]` | #3306, #3313 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #3263 `MATERIAL <- (LENGTH<=20, RIVER<=6, SPAN<=3, T-OR-D<=6, TYPE<=6) [RHS<=3]` | #3339 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3265 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=6) [RHS<=3]` | #3315 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3271 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=60, PURPOSE<=6) [RHS<=3]` | #3290, #3360 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3304 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=3]` | #3276, #3305 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3277 `MATERIAL <- (CLEAR-G<=6, LENGTH<=40, PURPOSE<=6, RIVER<=6, TYPE<=6) [RHS<=3]` | #3287 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3279 `MATERIAL <- (LENGTH<=20, REL-L<=0, RIVER<=6) [RHS<=3]` | #3352 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3281 `MATERIAL <- (ID<=1, LENGTH<=40, PURPOSE<=6, REL-L<=6, RIVER<=6, TYPE<=6) [RHS<=3]` | #3318 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3334 `MATERIAL <- (ERECTED<=6, LENGTH<=60, REL-L<=0, RIVER<=6) [RHS<=3]` | #3283, #3284, #3295, #3316, #3325, #3341 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #3363 `MATERIAL <- (ERECTED<=6, LENGTH<=20) [RHS<=3]` | #3289 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3362 `MATERIAL <- (ERECTED<=5, LENGTH<=30) [RHS<=3]` | #3300 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3343 `MATERIAL <- (CLEAR-G<=6, LENGTH<=50, PURPOSE<=6, REL-L<=6, SPAN<=3) [RHS<=3]` | #3303, #3321, #3338 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #3332 `MATERIAL <- (ERECTED<=4, LENGTH<=60, REL-L<=0) [RHS<=3]` | #3307, #3349 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3308 `MATERIAL <- (ID<=1, LENGTH<=40, REL-L<=0, RIVER<=6) [RHS<=3]` | #3350 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3354 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, TYPE<=6) [RHS<=3]` | #3319 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3364 `MATERIAL <- (LANES<=0.6, LENGTH<=20, LOCATION<=4, TYPE<=6) [RHS<=3]` | #3324 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3326 `MATERIAL <- (CLEAR-G<=6, LENGTH<=30, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #3344 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3357 `MATERIAL <- (ERECTED<=6, LENGTH<=60, REL-L<=0, TYPE<=6) [RHS<=3]` | #3327, #3329, #3336 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #3398 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #3367, #3403, #3426, #3427, #3428, #3429, #3479, #3487, #3488, #3515, #3526, #3555, #3575, #3651, #3668 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3369 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #3522 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3370 `MATERIAL <- (ID<=1, LENGTH<=60, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #3394, #3395, #3419, #3430, #3441, #3448, #3482, #3494, #3498, #3502, #3588, #3657 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3374 `MATERIAL <- (LENGTH<=40, LOCATION<=1, TYPE<=4) [RHS<=0]` | #3397, #3401, #3407, #3420, #3431, #3442, #3473, #3475, #3503, #3536, #3542, #3584, #3591, #3602, #3607, #3632, #3672, #3684 | condizione ridondante × 18 |
| RHS=MATERIAL, soglia 0 | #3451 `MATERIAL <- (LENGTH<=40, LOCATION<=2, SPAN<=5, TYPE<=4) [RHS<=0]` | #3377, #3378, #3447, #3483, #3500, #3506, #3556, #3579, #3580, #3595, #3598, #3608, #3629, #3634, #3637, #3648, #3665 | condizione ridondante × 17 |
| RHS=MATERIAL, soglia 0 | #3412 `MATERIAL <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=5) [RHS<=0]` | #3381, #3386, #3415, #3416, #3453, #3633, #3649 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #3383 `MATERIAL <- (ERECTED<=3, LENGTH<=30, RIVER<=6) [RHS<=0]` | #3478, #3514, #3544, #3606, #3681 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3384 `MATERIAL <- (ERECTED<=1, LENGTH<=60, RIVER<=6) [RHS<=0]` | #3496, #3546 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #3390 `MATERIAL <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=0]` | #3391, #3409, #3425, #3440, #3497, #3626, #3643 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #3414 `MATERIAL <- (ERECTED<=2, LOCATION<=4, REL-L<=0, SPAN<=3) [RHS<=0]` | #3393, #3408, #3569 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3396 `MATERIAL <- (ERECTED<=6, LENGTH<=60, PURPOSE<=6, RIVER<=6) [RHS<=0]` | #3484, #3519, #3570, #3656 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3422 `MATERIAL <- (ERECTED<=2, LOCATION<=4, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #3410 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3413 `MATERIAL <- (ERECTED<=1, LOCATION<=6, REL-L<=0, SPAN<=5) [RHS<=0]` | #3421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3418 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3493, #3644 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3455 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #3423, #3639 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3424 `MATERIAL <- (ERECTED<=6, LENGTH<=60, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3659 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3682 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #3435, #3463, #3474, #3476, #3513, #3551, #3564, #3592, #3611, #3631, #3683 | condizione ridondante × 11 |
| RHS=MATERIAL, soglia 0 | #3437 `MATERIAL <- (ERECTED<=6, LENGTH<=60, LOCATION<=2, TYPE<=5) [RHS<=0]` | #3438, #3439, #3491, #3492, #3660 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #3444 `MATERIAL <- (LENGTH<=60, LOCATION<=6, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3458, #3467, #3501, #3539, #3548, #3582, #3583, #3604, #3635, #3647 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 0 | #3459 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=60, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #3511, #3623 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #3617 `MATERIAL <- (ERECTED<=3, LENGTH<=10, REL-L<=6) [RHS<=0]` | #3461, #3477, #3481, #3485, #3521, #3524, #3530, #3531, #3553, #3554, #3558, #3568, #3574, #3587, #3613, #3614, #3655, #3662, #3663, #3671 | condizione ridondante × 20 |
| RHS=MATERIAL, soglia 0 | #3653 `MATERIAL <- (ERECTED<=6, LENGTH<=60, REL-L<=0, RIVER<=6, SPAN<=5) [RHS<=0]` | #3464 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3465 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #3561 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3468 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=20, REL-L<=6, SPAN<=5) [RHS<=0]` | #3495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3486 `MATERIAL <- (ERECTED<=3, LENGTH<=60, REL-L<=0, RIVER<=6) [RHS<=0]` | #3469, #3679 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3470 `MATERIAL <- (ERECTED<=6, LANES<=0.6, LENGTH<=60, REL-L<=6) [RHS<=0]` | #3504, #3577 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3541 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0, TYPE<=6) [RHS<=0]` | #3489, #3599 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3499 `MATERIAL <- (CLEAR-G<=6, ERECTED<=4, LENGTH<=60, PURPOSE<=6) [RHS<=0]` | #3586, #3661, #3673 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3596 `MATERIAL <- (ERECTED<=2, LANES<=0.6, LENGTH<=60) [RHS<=0]` | #3505, #3549 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3509 `MATERIAL <- (ERECTED<=3, LENGTH<=60, LOCATION<=6) [RHS<=0]` | #3512, #3557, #3628 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3543 `MATERIAL <- (ERECTED<=6, LENGTH<=0, TYPE<=6) [RHS<=0]` | #3545, #3619 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #3547 `MATERIAL <- (ERECTED<=5, LENGTH<=30, TYPE<=5) [RHS<=0]` | #3585, #3666 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3562 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #3645, #3652 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3650 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0, RIVER<=6, TYPE<=6) [RHS<=0]` | #3590 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3597 `MATERIAL <- (LANES<=0.6, LENGTH<=20, LOCATION<=6, SPAN<=5, TYPE<=6) [RHS<=0]` | #3627 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3605 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, TYPE<=5) [RHS<=0]` | #3680 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3618 `MATERIAL <- (ERECTED<=3, LENGTH<=60, REL-L<=0) [RHS<=0]` | #3609, #3636, #3638, #3654 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #3625 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #3640, #3674 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3713 `SPAN <- (ERECTED<=3, LOCATION<=2, REL-L<=0, TYPE<=4) [RHS<=6]` | #3686, #3699, #3714, #3731, #3733, #3744, #3748, #3755, #3762, #3763, #3777, #3778, #3787 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3706 `SPAN <- (LENGTH<=60, LOCATION<=2, REL-L<=1) [RHS<=6]` | #3687, #3690, #3707 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3688 `SPAN <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, T-OR-D<=6, TYPE<=6) [RHS<=6]` | #3758, #3826, #3836 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3708 `SPAN <- (LENGTH<=40, LOCATION<=6, REL-L<=0) [RHS<=6]` | #3691 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3789 `SPAN <- (ERECTED<=0, LOCATION<=6, TYPE<=5) [RHS<=6]` | #3692, #3696, #3697, #3701, #3712, #3732, #3747, #3749, #3765, #3773, #3774, #3775, #3780, #3781, #3840 | condizione ridondante × 15 |
| RHS=SPAN, soglia 6 | #3694 `SPAN <- (ERECTED<=0, LANES<=0.6, LOCATION<=6) [RHS<=6]` | #3703, #3810, #3813, #3833 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #3844 `SPAN <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6) [RHS<=6]` | #3700, #3730 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3788 `SPAN <- (ERECTED<=0, LOCATION<=6, T-OR-D<=6) [RHS<=6]` | #3702, #3723, #3737, #3738, #3743, #3754, #3767, #3776, #3806, #3809, #3843 | condizione ridondante × 11 |
| RHS=SPAN, soglia 6 | #3720 `SPAN <- (ERECTED<=3, ID<=1, LANES<=0.6, PURPOSE<=6, REL-L<=1, RIVER<=6) [RHS<=6]` | #3705, #3721, #3797 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3752 `SPAN <- (ERECTED<=1, LANES<=0.6, LOCATION<=4, T-OR-D<=6) [RHS<=6]` | #3709, #3710, #3717, #3726, #3727, #3745, #3746, #3750, #3753, #3759, #3764, #3815, #3819, #3821, #3822, #3823, #3824, #3837, #3838, #3850 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3716 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=6, PURPOSE<=6, RIVER<=6, T-OR-D<=6) [RHS<=6]` | #3760, #3761 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #3718 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=6) [RHS<=6]` | #3847 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3725 `SPAN <- (ERECTED<=3, LOCATION<=6, PURPOSE<=3, REL-L<=0, RIVER<=6) [RHS<=6]` | #3722 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3724 `SPAN <- (ERECTED<=0, RIVER<=6) [RHS<=6]` | #3783, #3795 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3845 `SPAN <- (LENGTH<=60, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #3729, #3757 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3735 `SPAN <- (CLEAR-G<=6, LOCATION<=0, PURPOSE<=6, T-OR-D<=6, TYPE<=4) [RHS<=6]` | #3769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3736 `SPAN <- (CLEAR-G<=6, LOCATION<=0, PURPOSE<=5, T-OR-D<=6, TYPE<=6) [RHS<=6]` | #3768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3739 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #3741 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3742 `SPAN <- (ID<=1, LENGTH<=60, RIVER<=6, T-OR-D<=6) [RHS<=6]` | #3828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3766 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=3, PURPOSE<=6, REL-L<=6, RIVER<=6, TYPE<=4) [RHS<=6]` | #3792 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3782 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=6, TYPE<=4) [RHS<=6]` | #3772, #3820, #3848 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #3785 `SPAN <- (ERECTED<=4, ID<=1, LANES<=0.6, MATERIAL<=2, PURPOSE<=6, RIVER<=6, T-OR-D<=6) [RHS<=6]` | #3817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3798 `SPAN <- (ERECTED<=3, LOCATION<=2, REL-L<=0, RIVER<=6, TYPE<=4) [RHS<=6]` | #3786, #3799, #3801, #3802, #3807, #3808, #3814, #3818 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #3791 `SPAN <- (LANES<=0.6, LOCATION<=0, MATERIAL<=2, T-OR-D<=6) [RHS<=6]` | #3793 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3832 `SPAN <- (ERECTED<=1, LANES<=0.6, LOCATION<=4, REL-L<=6) [RHS<=6]` | #3811, #3812, #3834 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3816 `SPAN <- (LENGTH<=60, LOCATION<=2, RIVER<=6) [RHS<=6]` | #3841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #3912 `SPAN <- (ERECTED<=0, ID<=1, LANES<=0.6, RIVER<=6) [RHS<=0]` | #3857, #3858, #3867, #3868, #3872, #3874, #3878, #3884, #3897, #3904, #3908, #3920, #3925, #3933, #3936, #3944, #3960, #3971, #3980, #3988, #3996, #4011, #4033, #4065, #4069, #4080 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #3861 `SPAN <- (ERECTED<=0, LANES<=0.6, LOCATION<=2) [RHS<=0]` | #3875, #3876, #3895, #4001 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #3958 `SPAN <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, REL-L<=0, TYPE<=4) [RHS<=0]` | #3869, #3877, #3896, #3906, #3919, #3931, #3932, #3935, #3966, #3974, #3983, #3984, #4009, #4019, #4037, #4041, #4042, #4081, #4087 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #3871 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=1, PURPOSE<=6, REL-L<=6, TYPE<=6) [RHS<=0]` | #3955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #3891 `SPAN <- (CLEAR-G<=6, ID<=1, LENGTH<=0, LOCATION<=6) [RHS<=0]` | #3883, #4012, #4020 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #3915 `SPAN <- (ID<=1, LENGTH<=0, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3885, #3985, #3999, #4007, #4048, #4052 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #3889 `SPAN <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=0]` | #3943, #4038 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #4002 `SPAN <- (ERECTED<=0, LOCATION<=3, TYPE<=4) [RHS<=0]` | #3892, #3893, #3903, #3907, #3909, #3916, #3923, #3926, #3934, #3938, #3951, #3959, #3965, #3972, #3982, #3995, #4010, #4031, #4054, #4067, #4079, #4086 | condizione ridondante × 22 |
| RHS=SPAN, soglia 0 | #3900 `SPAN <- (ERECTED<=6, LENGTH<=0, TYPE<=5) [RHS<=0]` | #3977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #4073 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=0, TYPE<=6) [RHS<=0]` | #3947, #4032, #4074, #4075 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #4005 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=4) [RHS<=0]` | #3950, #3957, #3963, #3967, #3978, #3993, #3997, #4018, #4028, #4034, #4044, #4051, #4056, #4057, #4077, #4082 | condizione ridondante × 16 |
| RHS=SPAN, soglia 0 | #4026 `SPAN <- (ERECTED<=0, LOCATION<=1) [RHS<=0]` | #3979, #3991, #3998, #4060 | condizione ridondante × 4 |
| RHS=SPAN, soglia 0 | #4043 `SPAN <- (CLEAR-G<=6, ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, TYPE<=6) [RHS<=0]` | #4055 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4088 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #4130, #4142 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4089 `REL-L <- (ID<=2, LENGTH<=60, MATERIAL<=4, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #4135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4095 `REL-L <- (ID<=1, LENGTH<=60, RIVER<=6, SPAN<=5) [RHS<=2]` | #4169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4230 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #4097, #4121 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4098 `REL-L <- (ID<=1, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #4201 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4099 `REL-L <- (ID<=1, LENGTH<=60, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4113 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4101 `REL-L <- (ID<=1, LENGTH<=30, RIVER<=6) [RHS<=2]` | #4226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4115 `REL-L <- (LENGTH<=10, RIVER<=6, SPAN<=5, TYPE<=6) [RHS<=2]` | #4102, #4131 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4103 `REL-L <- (LENGTH<=0, LOCATION<=6, TYPE<=6) [RHS<=2]` | #4210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4104 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #4211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4105 `REL-L <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #4151, #4168 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4106 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4177, #4197 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4107 `REL-L <- (ERECTED<=6, LENGTH<=60, RIVER<=6) [RHS<=2]` | #4222, #4233 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4109 `REL-L <- (LANES<=0.6, LENGTH<=30, RIVER<=6, TYPE<=6) [RHS<=2]` | #4242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4114 `REL-L <- (LANES<=0.6, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #4111 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4240 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=6, SPAN<=5) [RHS<=2]` | #4112, #4117 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4116 `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4118 `REL-L <- (ERECTED<=3, LENGTH<=60, TYPE<=6) [RHS<=2]` | #4119, #4120, #4134, #4141, #4158 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4122 `REL-L <- (CLEAR-G<=6, LENGTH<=10, SPAN<=5, TYPE<=6) [RHS<=2]` | #4164, #4195 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4125 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4179 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4126 `REL-L <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4192 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4237 `REL-L <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #4127, #4216, #4218 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #4139 `REL-L <- (ID<=1, LENGTH<=60, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #4140 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4153 `REL-L <- (ID<=1, LANES<=0.6, LOCATION<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4145 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4146 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #4148 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4150 `REL-L <- (LENGTH<=10, MATERIAL<=2, SPAN<=5) [RHS<=2]` | #4173 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4193 `REL-L <- (LENGTH<=60, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #4155 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4157 `REL-L <- (LENGTH<=60, MATERIAL<=4, RIVER<=6, T-OR-D<=6) [RHS<=2]` | #4190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4203 `REL-L <- (ERECTED<=0, LOCATION<=4) [RHS<=2]` | #4161 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4183 `REL-L <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #4167, #4181 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4170 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4208 `REL-L <- (ID<=1, LENGTH<=60, TYPE<=4) [RHS<=2]` | #4178 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4232 `REL-L <- (LENGTH<=30, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #4180 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4188 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=6) [RHS<=2]` | #4199 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4249 `REL-L <- (LENGTH<=20, LOCATION<=6, TYPE<=4) [RHS<=1]` | #4243, #4244, #4256, #4261, #4271, #4274, #4290, #4291, #4292, #4303, #4304, #4318, #4322, #4337, #4359, #4361, #4387, #4395, #4457, #4460, #4473 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4262 `REL-L <- (LENGTH<=0, MATERIAL<=4, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #4246, #4255, #4305, #4320, #4335 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #4287 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #4247, #4263, #4438 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #4253 `REL-L <- (ID<=1, LANES<=0.6, LENGTH<=30, LOCATION<=2) [RHS<=1]` | #4248, #4299 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4250 `REL-L <- (LENGTH<=10, LOCATION<=5, TYPE<=5) [RHS<=1]` | #4461, #4467 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #4251 `REL-L <- (LENGTH<=0, LOCATION<=6, TYPE<=5) [RHS<=1]` | #4464 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4369 `REL-L <- (ERECTED<=3, LENGTH<=30, TYPE<=5) [RHS<=1]` | #4254, #4257, #4264, #4265, #4301, #4401, #4420, #4439 | condizione ridondante × 8 |
| RHS=REL-L, soglia 1 | #4295 `REL-L <- (ERECTED<=6, ID<=1, LENGTH<=20, TYPE<=5) [RHS<=1]` | #4266, #4296, #4300, #4302, #4327, #4330, #4331, #4351, #4355, #4356, #4400, #4403, #4422, #4424 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 1 | #4388 `REL-L <- (ID<=1, LENGTH<=10, RIVER<=6, TYPE<=5) [RHS<=1]` | #4267, #4425 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #4280 `REL-L <- (CLEAR-G<=6, ERECTED<=6, ID<=1, PURPOSE<=5, RIVER<=6, T-OR-D<=6, TYPE<=5) [RHS<=1]` | #4276, #4329, #4404, #4417, #4418 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4277 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #4333 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4442 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=3, SPAN<=6, TYPE<=4) [RHS<=1]` | #4278, #4312, #4314, #4324, #4326, #4339, #4374, #4375, #4377, #4443, #4445, #4447, #4465 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=REL-L, soglia 1 | #4282 `REL-L <- (ERECTED<=0, ID<=1, T-OR-D<=6, TYPE<=5) [RHS<=1]` | #4283, #4406 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4352 `REL-L <- (ERECTED<=3, LANES<=0.6, LOCATION<=1) [RHS<=1]` | #4285, #4286, #4385, #4410, #4437 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #4289 `REL-L <- (ERECTED<=0, LANES<=0.6, PURPOSE<=6, T-OR-D<=6, TYPE<=5) [RHS<=1]` | #4466 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4408 `REL-L <- (ERECTED<=6, ID<=1, LANES<=0.6, LOCATION<=2, SPAN<=5) [RHS<=1]` | #4297, #4298, #4354, #4470 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #4323 `REL-L <- (LENGTH<=0, RIVER<=6, TYPE<=4) [RHS<=1]` | #4372, #4396, #4462, #4463 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4444 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=1]` | #4325, #4364, #4376 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #4386 `REL-L <- (ID<=1, LENGTH<=30, LOCATION<=2, PURPOSE<=6) [RHS<=1]` | #4334, #4340, #4341, #4342, #4363, #4371 | condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #4343 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=6, T-OR-D<=6, TYPE<=4) [RHS<=1]` | #4391 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4362 `REL-L <- (ERECTED<=0, ID<=1, RIVER<=6, TYPE<=5) [RHS<=1]` | #4344, #4366, #4397, #4402 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4345 `REL-L <- (LENGTH<=60, LOCATION<=0, SPAN<=5) [RHS<=1]` | #4357, #4358 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #4389 `REL-L <- (LENGTH<=0, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=1]` | #4348 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4398 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=1]` | #4365, #4450 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #4373 `REL-L <- (ERECTED<=0, ID<=1, LENGTH<=60) [RHS<=1]` | #4390 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4446 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=2, SPAN<=6, TYPE<=5) [RHS<=1]` | #4378 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4428 `REL-L <- (ERECTED<=5, ID<=1, PURPOSE<=5, RIVER<=6, T-OR-D<=6, TYPE<=5) [RHS<=1]` | #4430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4435 `REL-L <- (ERECTED<=5, LOCATION<=1, TYPE<=5) [RHS<=1]` | #4436 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4471 `REL-L <- (ID<=1, LENGTH<=20, LOCATION<=2) [RHS<=1]` | #4449 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #4483 `REL-L <- (LENGTH<=60, LOCATION<=0, TYPE<=4) [RHS<=0]` | #4474, #4475, #4484, #4485, #4519, #4536, #4537, #4538, #4573, #4591, #4598, #4616, #4669, #4670, #4681, #4774, #4789, #4820 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #4606 `REL-L <- (ERECTED<=6, LENGTH<=10, LOCATION<=2) [RHS<=0]` | #4476, #4478, #4487, #4490, #4491, #4494, #4496, #4503, #4513, #4521, #4522, #4523, #4527, #4529, #4530, #4531, #4534, #4543, #4544, #4545, #4552, #4554, #4571, #4600, #4614, #4627, #4682, #4694, #4698, #4701, #4712, #4713, #4716, #4740, #4741, #4750, #4752, #4794 | condizione ridondante × 38 |
| RHS=REL-L, soglia 0 | #4480 `REL-L <- (ID<=2, LANES<=0.6, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #4525, #4579, #4667, #4704, #4796 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #4493 `REL-L <- (ID<=1, LANES<=0.6, LOCATION<=1, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #4706, #4786 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #4504 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=2, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #4659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4630 `REL-L <- (ERECTED<=3, ID<=1, LANES<=0.6, LOCATION<=2, MATERIAL<=4, SPAN<=6) [RHS<=0]` | #4509, #4603, #4654, #4784 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4510 `REL-L <- (ERECTED<=3, ID<=1, LANES<=0.6, LOCATION<=1, MATERIAL<=4) [RHS<=0]` | #4514, #4775, #4801, #4807 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4645 `REL-L <- (ERECTED<=0, ID<=1, PURPOSE<=6, SPAN<=6, TYPE<=4) [RHS<=0]` | #4532, #4675 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #4695 `REL-L <- (ID<=1, LENGTH<=40, LOCATION<=4, TYPE<=5) [RHS<=0]` | #4535, #4542, #4549, #4580, #4592, #4593, #4647, #4648, #4661, #4737, #4777 | condizione ridondante × 11 |
| RHS=REL-L, soglia 0 | #4572 `REL-L <- (LANES<=0.6, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #4556, #4660, #4665, #4730, #4744, #4747, #4748, #4754, #4758, #4772, #4773, #4812, #4818, #4819 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #4806 `REL-L <- (ID<=1, LENGTH<=20, LOCATION<=1) [RHS<=0]` | #4561, #4565, #4676, #4813 | condizione ridondante × 4 |
| RHS=REL-L, soglia 0 | #4581 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=2, MATERIAL<=4) [RHS<=0]` | #4696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4610 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #4621, #4725 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #4755 `REL-L <- (CLEAR-G<=6, LENGTH<=20, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #4619 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #4643 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=0, SPAN<=5) [RHS<=0]` | #4727, #4728 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #4809 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #4729, #4810 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4770 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, LOCATION<=1, SPAN<=5) [RHS<=0]` | #4771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4939 `TYPE <- (ERECTED<=1, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #4824, #4855, #4858, #4859, #4861, #4870, #4877, #4878, #4891, #4910, #4918, #4930, #4970 | condizione ridondante × 13 |
| RHS=TYPE, soglia 6 | #4827 `TYPE <- (ID<=1, LANES<=0.6, LENGTH<=60, MATERIAL<=4, RIVER<=6) [RHS<=6]` | #4834 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4846 `TYPE <- (LANES<=0.6, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #4871, #4938 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #4862 `TYPE <- (CLEAR-G<=6, ID<=1, LENGTH<=20, PURPOSE<=6) [RHS<=6]` | #4848, #4854, #4926, #4942, #4973 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #4851 `TYPE <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=6]` | #4853, #4884, #4896, #4962, #4967 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #4860 `TYPE <- (ERECTED<=0, ID<=1, LENGTH<=60) [RHS<=6]` | #4880 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4944 `TYPE <- (ERECTED<=3, LENGTH<=60, REL-L<=0) [RHS<=6]` | #4865, #4929, #4945, #4950, #4951, #4972, #4981, #4982 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4879 `TYPE <- (LANES<=0.6, LENGTH<=60, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=6]` | #4992 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4886 `TYPE <- (LANES<=0.6, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #4917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4887 `TYPE <- (ID<=1, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #4901, #4902, #4908, #4995 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #4952 `TYPE <- (ID<=1, LENGTH<=0, MATERIAL<=2) [RHS<=6]` | #4900, #4914, #4933, #4937, #4954, #4956 | condizione ridondante × 6 |
| RHS=TYPE, soglia 6 | #4936 `TYPE <- (LANES<=0.6, LENGTH<=60, MATERIAL<=4, RIVER<=1, T-OR-D<=6) [RHS<=6]` | #4971 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #5024 `TYPE <- (LANES<=0.6, LENGTH<=60, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=5]` | #5001, #5020, #5051 | condizione ridondante × 3 |
| RHS=TYPE, soglia 5 | #5003 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1) [RHS<=5]` | #5002, #5005, #5006, #5012, #5015, #5016, #5017, #5018, #5019, #5021, #5022, #5035, #5038, #5039, #5040, #5041, #5047, #5048, #5052 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=TYPE, soglia 4 | #5056 `TYPE <- (ID<=1, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #5053 | condizione ridondante × 1 |
| RHS=TYPE, soglia 4 | #5057 `TYPE <- (LANES<=0.6, LENGTH<=0, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #5058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5061 `TYPE <- (ID<=2, LANES<=0.6, LENGTH<=60, MATERIAL<=4, REL-L<=1, RIVER<=1, T-OR-D<=6) [RHS<=0]` | #5168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5332 `TYPE <- (ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #5062, #5139, #5184, #5215, #5252, #5289, #5290, #5313, #5356, #5375 | condizione ridondante × 10 |
| RHS=TYPE, soglia 0 | #5341 `TYPE <- (ERECTED<=3, LENGTH<=40, REL-L<=0) [RHS<=0]` | #5072, #5074, #5089, #5090, #5091, #5117, #5118, #5119, #5129, #5141, #5149, #5165, #5166, #5195, #5196, #5199, #5200, #5231, #5241, #5249, #5266, #5315, #5333, #5360 | condizione ridondante × 24 |
| RHS=TYPE, soglia 0 | #5078 `TYPE <- (LANES<=0.6, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #5102, #5105, #5124, #5126, #5137, #5140, #5154, #5156, #5176, #5187, #5188, #5209, #5259, #5288, #5310, #5352, #5374 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #5193 `TYPE <- (LANES<=0.6, LENGTH<=20, PURPOSE<=6, REL-L<=0, RIVER<=6) [RHS<=0]` | #5081, #5082, #5194, #5325, #5335, #5364, #5365 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #5101 `TYPE <- (ID<=2, LANES<=0.6, LENGTH<=60, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=0]` | #5216 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #5145 `TYPE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #5171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5245 `TYPE <- (ID<=1, LANES<=0.6, LENGTH<=60, REL-L<=0, RIVER<=1) [RHS<=0]` | #5223, #5246, #5336, #5350, #5361 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 3229 | `MATERIAL <- (T-OR-D<=6) [RHS<=5]` | 584 |
| 3230 | `MATERIAL <- (TYPE<=6) [RHS<=5]` | 496 |

Copertura: Cov(A→B) = 65.00%, Cov(B→A) = 85.05%; il minimo è 65.00%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5381 a 4105 regole riduce il termine quadratico di circa **1.7 volte** ((5381/4105)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 3646 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_70_3/soglia_6/rfd_potate_bridges_70_3_soglia_6.csv`
