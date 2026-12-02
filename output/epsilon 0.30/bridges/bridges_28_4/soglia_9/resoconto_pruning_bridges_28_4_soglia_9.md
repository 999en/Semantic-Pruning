# Potatura semantica delle RFD — bridges_28_4, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_bridges.csv`
- Dataset: `bridges_28_4.csv`
- Tolleranza sulle coperture: epsilon = 0.3
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 8961 |
| RFD dopo il pruning | 7725 |
| RFD rimosse | 1236 |
| Riduzione | 13.8% |
| Gruppi (RHS, soglia RHS) | 47 |
| Cluster totali | 7725 |
| Cluster con più di una RFD | 223 |
| Cluster da una sola RFD | 7502 |
| RFD con donor set vuoto (non fuse) | 7383 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.35x |

## Lettura del risultato

La riduzione è 13.8% (1236 regole su 8961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 223 cluster fusi la copertura reciproca minima è 0.7143, sopra la soglia 0.70.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 5 regole; rappresentante scelta: #5188 `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4952 | `T-OR-D <- (CLEAR-G<=9, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | 3 | 9 | 0.6222 | 0.1111 | sbilanciata (somma distanze 0.6222 contro 0.5111) |
| 5035 | `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6, RIVER<=9) [RHS<=0]` | 4 | 9 | 0.5111 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 5188 | `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | 3 | 9 | 0.5111 | 0.0000 | **rappresentante** |

La regola #5035 ha 4 attributi LHS contro 3 di #5188, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 13 regole; rappresentante scelta: #2511 `PURPOSE <- (ERECTED<=3, LENGTH<=90, REL-L<=0) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 2429 | `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | 3 | 4 | 2.5000 | 0.0000 | sbilanciata (somma distanze 2.5000 contro 1.2500) |
| 2433 | `PURPOSE <- (ERECTED<=3, LENGTH<=90, TYPE<=7) [RHS<=7]` | 3 | 4 | 2.0000 | 0.2500 | sbilanciata (somma distanze 2.0000 contro 1.2500) |
| 2511 | `PURPOSE <- (ERECTED<=3, LENGTH<=90, REL-L<=0) [RHS<=7]` | 3 | 3 | 1.2500 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (3 attributi), #2511 ha la somma di distanze minima (1.2500). Le regole con lo stesso insieme LHS del rappresentante possono avere lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi con punteggio più alto sono: nessuno; il più sbilanciato è #2429 (2.5000). L'insieme esatto degli attributi degli estremi può essere diverso: il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 9 | #1191 `LOCATION <- (ERECTED<=1, LANES<=0.9, MATERIAL<=4, REL-L<=0, RIVER<=1) [RHS<=9]` | #1186, #1188, #1192, #1194 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 9 | #1189 `LOCATION <- (ERECTED<=3, LANES<=0.9, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=9]` | #1193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #1225 `LOCATION <- (ERECTED<=0, LANES<=0.9, REL-L<=0, RIVER<=1) [RHS<=8]` | #1196, #1197, #1199, #1208, #1229, #1239, #1240, #1260 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 6 | #1595 `LOCATION <- (ERECTED<=1, ID<=1, LANES<=0.9, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=6]` | #1482, #1483, #1592, #1593, #1594, #1636, #1641, #1642, #1718, #1725, #1742, #1744, #1768, #1770 | condizione ridondante × 14 |
| RHS=LOCATION, soglia 6 | #1691 `LOCATION <- (ERECTED<=3, LANES<=0.9, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #1719, #1722, #1743, #1769, #1775 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=LOCATION, soglia 5 | #1804 `LOCATION <- (ERECTED<=0, ID<=1, RIVER<=1, SPAN<=5) [RHS<=5]` | #1779, #1784, #1786, #1797, #1798, #1799, #1800, #1806, #1807, #1808, #1809, #1810, #1811, #1812, #1832, #1841, #1847, #1848, #1852, #1859, #1862, #1865, #1866, #1868, #1871, #1894, #1895, #1896, #1898, #1900, #1916 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #1878 `LOCATION <- (ERECTED<=2, LANES<=0.9, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=5]` | #1826, #1897 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 8 | #2393 `PURPOSE <- (T-OR-D<=9) [RHS<=8]` | #2394, #2397, #2398, #2399, #2401, #2402 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 7 | #2546 `PURPOSE <- (ERECTED<=6, RIVER<=9, SPAN<=3) [RHS<=7]` | #2403, #2440, #2454, #2495, #2534, #2545 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #2404 `PURPOSE <- (ERECTED<=3, REL-L<=0, RIVER<=9, SPAN<=9) [RHS<=7]` | #2517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2405 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #2436 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2413 `PURPOSE <- (ERECTED<=6, LENGTH<=40, SPAN<=5) [RHS<=7]` | #2408, #2419, #2434, #2435, #2438, #2457, #2471, #2478, #2479, #2482, #2486, #2490, #2510, #2527, #2544 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #2410 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #2442, #2456, #2465, #2496, #2497, #2525, #2526 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2412 `PURPOSE <- (ERECTED<=3, LENGTH<=90, SPAN<=5) [RHS<=7]` | #2414, #2439, #2452, #2515, #2521, #2540 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #2531 `PURPOSE <- (LENGTH<=40, REL-L<=0, TYPE<=5) [RHS<=7]` | #2415 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2484 `PURPOSE <- (LENGTH<=20, LOCATION<=0) [RHS<=7]` | #2418, #2445 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2422 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #2427, #2428, #2459, #2487 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #2423 `PURPOSE <- (ERECTED<=3, LOCATION<=7, MATERIAL<=4) [RHS<=7]` | #2424, #2493, #2505 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #2520 `PURPOSE <- (ERECTED<=2, REL-L<=0, RIVER<=9) [RHS<=7]` | #2426, #2476, #2489, #2524 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2511 `PURPOSE <- (ERECTED<=3, LENGTH<=90, REL-L<=0) [RHS<=7]` | #2429, #2433, #2437, #2462, #2468, #2480, #2500, #2501, #2518, #2522, #2529, #2530 | sbilanciata × 6; condizione ridondante × 6 |
| RHS=PURPOSE, soglia 7 | #2441 `PURPOSE <- (ERECTED<=9, RIVER<=9, SPAN<=9, TYPE<=5) [RHS<=7]` | #2477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2446 `PURPOSE <- (LENGTH<=20, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #2483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2448 `PURPOSE <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=9, TYPE<=5) [RHS<=7]` | #2504, #2523 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2549 `PURPOSE <- (ERECTED<=1, SPAN<=5) [RHS<=7]` | #2451, #2453 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2460 `PURPOSE <- (ERECTED<=2, RIVER<=9, TYPE<=7) [RHS<=7]` | #2467, #2492 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #2463 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #2481, #2539 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #2464 `PURPOSE <- (ERECTED<=4, RIVER<=9, T-OR-D<=9, TYPE<=5) [RHS<=7]` | #2528, #2541 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2466 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #2533 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2550 `PURPOSE <- (ERECTED<=1, LENGTH<=90) [RHS<=7]` | #2470, #2502 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2548 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #2491 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2532 `PURPOSE <- (LENGTH<=40, REL-L<=1, TYPE<=4) [RHS<=7]` | #2503 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2506 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #2519, #2543 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2513 `PURPOSE <- (ID<=1, LENGTH<=40, MATERIAL<=2) [RHS<=7]` | #2516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #2554 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #2555, #2560, #2567, #2568, #2573, #2575, #2586, #2587, #2589 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 4 | #2620 `PURPOSE <- (ERECTED<=1, ID<=1, LOCATION<=4, REL-L<=0) [RHS<=4]` | #2597, #2602, #2615, #2619, #2621 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 0 | #2630 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=4) [RHS<=0]` | #2817 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #3113 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, LOCATION<=3) [RHS<=0]` | #2637, #3142 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=PURPOSE, soglia 0 | #2832 `PURPOSE <- (LANES<=0.9, LENGTH<=90, LOCATION<=0) [RHS<=0]` | #2638, #2728, #2734, #2772, #2927, #2944, #2951, #3035, #3075, #3111 | condizione ridondante × 10 |
| RHS=PURPOSE, soglia 0 | #2859 `PURPOSE <- (ERECTED<=1, LENGTH<=90, LOCATION<=5) [RHS<=0]` | #2651, #2674, #2687, #2688, #2699, #2712, #2716, #2723, #2725, #2729, #2738, #2757, #2821, #2829, #2848, #2849, #2851, #2871, #2893, #2959, #3061, #3093 | condizione ridondante × 22 |
| RHS=PURPOSE, soglia 0 | #2742 `PURPOSE <- (LANES<=0.9, LENGTH<=20, REL-L<=0, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #2654, #2746, #2764, #2783, #2802, #2885, #2912, #3076, #3092, #3110 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #3045 `PURPOSE <- (ERECTED<=0, LOCATION<=2, MATERIAL<=4, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #2673, #3039, #3041, #3130 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #2795 `PURPOSE <- (LANES<=0.9, LENGTH<=90, LOCATION<=5, REL-L<=0, TYPE<=4) [RHS<=0]` | #2676, #2763, #2797, #2798, #2799, #2831, #2917, #2954, #3091 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=PURPOSE, soglia 0 | #2804 `PURPOSE <- (ID<=1, LENGTH<=40, LOCATION<=5, MATERIAL<=2) [RHS<=0]` | #2719, #2748, #2847, #2855, #2874, #2918, #2933, #2964, #2971, #3019, #3025, #3028, #3079, #3080, #3140 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2773 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #2733 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2919 `PURPOSE <- (LANES<=0.9, LOCATION<=0, MATERIAL<=4) [RHS<=0]` | #2767, #2820, #2973, #3062, #3107, #3108, #3144 | condizione ridondante × 7 |
| RHS=PURPOSE, soglia 0 | #2942 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #2884, #2914, #2915, #2943, #3052, #3132 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2913 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=2, MATERIAL<=2, SPAN<=9, T-OR-D<=9) [RHS<=0]` | #3089 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2928 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, LOCATION<=6, T-OR-D<=9) [RHS<=0]` | #3063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2957 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=5, MATERIAL<=4) [RHS<=0]` | #3123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #3143 `PURPOSE <- (LANES<=0.9, LENGTH<=90, LOCATION<=3, TYPE<=4) [RHS<=0]` | #3090, #3133 | condizione ridondante × 2 |
| RHS=LENGTH, soglia 0 | #3300 `LENGTH <- (ERECTED<=9, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #3328, #3353 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3442 `LANES <- (CLEAR-G<=9, ERECTED<=1, REL-L<=1, RIVER<=1, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #3443, #3554, #3642, #3666, #3678, #3752 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3900 `LANES <- (CLEAR-G<=9, ERECTED<=1, LOCATION<=4, SPAN<=9, TYPE<=5) [RHS<=0]` | #3444, #3578, #3788, #3833, #3876, #3891, #3903, #4049 | condizione ridondante × 8 |
| RHS=LANES, soglia 0 | #3520 `LANES <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=9, REL-L<=0, TYPE<=5) [RHS<=0]` | #3453, #3674, #3718, #4080 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #3470 `LANES <- (CLEAR-G<=9, ERECTED<=5, LENGTH<=90, LOCATION<=9, TYPE<=4) [RHS<=0]` | #3454, #3471, #3472, #3504, #3505, #3515, #3516, #3549, #3550, #3633, #3645, #3970, #4073, #4074 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 0 | #3497 `LANES <- (CLEAR-G<=9, ERECTED<=1, LOCATION<=9, REL-L<=0, RIVER<=9, TYPE<=4) [RHS<=0]` | #4069 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3523 `LANES <- (CLEAR-G<=9, ERECTED<=0, ID<=2, LOCATION<=9, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #3537, #3576, #3754 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #3647 `LANES <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #3524, #3546, #3810, #3829, #3928, #4084 | condizione ridondante × 6 |
| RHS=LANES, soglia 0 | #4030 `LANES <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=4, TYPE<=5) [RHS<=0]` | #3577, #3697, #3725, #3755, #3779, #3781, #3787, #3939, #4037, #4038, #4079, #4081 | condizione ridondante × 12 |
| RHS=LANES, soglia 0 | #3701 `LANES <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=70, LOCATION<=9) [RHS<=0]` | #3927, #4091 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4724 `CLEAR-G <- (ERECTED<=9, LENGTH<=0) [RHS<=0]` | #4122, #4144, #4187, #4198, #4212, #4285, #4361, #4470, #4588, #4646 | condizione ridondante × 10 |
| RHS=CLEAR-G, soglia 0 | #4123 `CLEAR-G <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #4147, #4156, #4347, #4589 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4139 `CLEAR-G <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=0]` | #4124, #4126, #4127, #4128, #4129, #4146, #4179, #4180, #4199, #4200, #4225, #4226, #4227, #4230, #4231, #4232, #4273, #4328, #4346, #4348, #4349, #4377, #4403, #4423, #4436, #4450, #4451, #4453, #4569, #4570, #4584, #4590, #4614, #4664, #4666, #4691, #4694 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #4719 `CLEAR-G <- (LANES<=0.9, LENGTH<=40, LOCATION<=4, TYPE<=4) [RHS<=0]` | #4175, #4176, #4188, #4189, #4205, #4269, #4270, #4271, #4272, #4287, #4295, #4296, #4298, #4332, #4334, #4406, #4407, #4427, #4428, #4446, #4527, #4528, #4553, #4554, #4555, #4567, #4568, #4598, #4599, #4600, #4610, #4626, #4627, #4632, #4661 | condizione ridondante × 35 |
| RHS=CLEAR-G, soglia 0 | #4224 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | #4177, #4238, #4239, #4240, #4378, #4398, #4399, #4404, #4405, #4492, #4512, #4513, #4514, #4548, #4549, #4655, #4657 | condizione ridondante × 17 |
| RHS=CLEAR-G, soglia 0 | #4275 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #4329, #4396, #4559, #4603, #4604 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #4846 `T-OR-D <- (LANES<=0.9, LENGTH<=10, LOCATION<=7, PURPOSE<=6) [RHS<=0]` | #4725, #4775, #4789, #4917, #4944, #5064, #5077, #5098 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5032 `T-OR-D <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LOCATION<=4, REL-L<=1, SPAN<=5) [RHS<=0]` | #4726, #5076 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4738 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #4727, #4816, #4902, #5010, #5161 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5093 `T-OR-D <- (ERECTED<=3, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #4728, #4741, #4749, #4752, #4763, #4797, #4839, #4883, #4932, #5014, #5168 | condizione ridondante × 11 |
| RHS=T-OR-D, soglia 0 | #4730 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=9, SPAN<=5) [RHS<=0]` | #4886, #5011, #5020, #5103, #5167, #5189, #5190 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4731 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=9) [RHS<=0]` | #5187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4732 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #5164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4733 `T-OR-D <- (CLEAR-G<=9, ERECTED<=4, LANES<=0.9, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #4734, #4945, #4946, #4947, #5005, #5089, #5090 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=T-OR-D, soglia 0 | #4736 `T-OR-D <- (LANES<=0.9, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #5092, #5129 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4737 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=9) [RHS<=0]` | #4745, #4826, #4849, #4935, #4962, #5172, #5178, #5179, #5181 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4739 `T-OR-D <- (LENGTH<=0, LOCATION<=9, TYPE<=5) [RHS<=0]` | #4740, #4903, #5162 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4742 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=9, PURPOSE<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #4756, #4757, #4840, #4897, #4992, #5015, #5051 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #4753 `T-OR-D <- (ERECTED<=4, LOCATION<=3, PURPOSE<=6, REL-L<=0, SPAN<=9) [RHS<=0]` | #4743, #4750, #4769, #4814, #4818, #4835, #4838, #4859, #4860, #4862, #4899, #4904, #4974, #4990, #4991, #5042, #5105, #5139, #5159 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=T-OR-D, soglia 0 | #4744 `T-OR-D <- (LANES<=0.9, LENGTH<=20, PURPOSE<=6, RIVER<=9, SPAN<=5) [RHS<=0]` | #4951, #5108, #5149 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4747 `T-OR-D <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=90, LOCATION<=9, TYPE<=6) [RHS<=0]` | #4900, #4961, #5140 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4800 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=6, SPAN<=9) [RHS<=0]` | #4751, #4771, #4777, #4778, #4781, #4782, #4786, #4788, #4815, #4856, #4857, #4873, #4885, #4911, #4918, #4921, #4969, #4970, #4971, #4975, #4977, #5007, #5030, #5060, #5095, #5130, #5143, #5145, #5150, #5151, #5169 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=T-OR-D, soglia 0 | #5094 `T-OR-D <- (ERECTED<=3, LOCATION<=7, SPAN<=5, TYPE<=4) [RHS<=0]` | #4755, #4817, #4836, #4837, #4888, #4905, #4906, #5031, #5036, #5085, #5106, #5170 | condizione ridondante × 12 |
| RHS=T-OR-D, soglia 0 | #5074 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=9, MATERIAL<=4, SPAN<=5, TYPE<=4) [RHS<=0]` | #4759 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4948 `T-OR-D <- (LANES<=0.9, LENGTH<=90, RIVER<=1, TYPE<=5) [RHS<=0]` | #4762, #4767, #4768, #4806, #4833, #4892, #4943, #4983, #5081, #5119, #5195 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4965 `T-OR-D <- (ERECTED<=1, LENGTH<=90, TYPE<=6) [RHS<=0]` | #4764, #4908, #4981, #5025 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4765 `T-OR-D <- (CLEAR-G<=9, LENGTH<=40, LOCATION<=9, TYPE<=5) [RHS<=0]` | #5148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4766 `T-OR-D <- (ID<=2, LENGTH<=30, SPAN<=5, TYPE<=4) [RHS<=0]` | #5156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4773 `T-OR-D <- (ID<=1, LENGTH<=30, REL-L<=1) [RHS<=0]` | #4964, #5123 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5157 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=50, SPAN<=5) [RHS<=0]` | #4779, #4963 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4934 `T-OR-D <- (LANES<=0.9, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #4780, #4901 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4783 `T-OR-D <- (CLEAR-G<=9, LENGTH<=40, LOCATION<=5, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #5033 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4784 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #4894 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4791 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, RIVER<=9) [RHS<=0]` | #4798, #4842, #4843 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4796 `T-OR-D <- (LENGTH<=10, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #4896, #5022, #5146 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4799 `T-OR-D <- (CLEAR-G<=9, LENGTH<=30, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #4844 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4803 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #4804, #4805, #4820, #4861, #4884, #4978, #4979, #4997, #4998, #5004, #5121, #5122, #5131 | condizione ridondante × 9; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #5127 `T-OR-D <- (ERECTED<=7, LENGTH<=70, REL-L<=0) [RHS<=0]` | #4807, #5128 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4999 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=2, SPAN<=5) [RHS<=0]` | #4809, #4950, #5171 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #4819 `T-OR-D <- (LENGTH<=40, LOCATION<=7, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #4863, #4912, #4982, #5016 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4909 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=50, REL-L<=0) [RHS<=0]` | #4824, #4851 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4926 `T-OR-D <- (ERECTED<=9, LENGTH<=90, LOCATION<=2) [RHS<=0]` | #4827, #4828, #4829, #4848, #4893, #4924, #4937, #4938, #5001, #5029, #5034, #5053, #5054, #5055, #5059, #5078, #5082, #5083, #5087, #5155, #5173, #5174, #5175, #5176, #5191 | condizione ridondante × 25 |
| RHS=T-OR-D, soglia 0 | #4919 `T-OR-D <- (ERECTED<=3, LANES<=0.9, LOCATION<=3, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #4834, #4854, #4889, #5028, #5043, #5114 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #4852 `T-OR-D <- (CLEAR-G<=9, LENGTH<=40, LOCATION<=2, PURPOSE<=6) [RHS<=0]` | #4956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5188 `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #4853, #4952, #5035, #5182 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #4855 `T-OR-D <- (ERECTED<=0, ID<=1, SPAN<=9, TYPE<=4) [RHS<=0]` | #4980 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4858 `T-OR-D <- (ERECTED<=9, ID<=1, LOCATION<=3, PURPOSE<=5, REL-L<=1) [RHS<=0]` | #4898, #4920, #5041, #5113, #5183 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4865 `T-OR-D <- (CLEAR-G<=9, ERECTED<=9, ID<=1, LENGTH<=90, RIVER<=9) [RHS<=0]` | #4955, #5058 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4867 `T-OR-D <- (LANES<=0.9, LOCATION<=0, REL-L<=1, SPAN<=9) [RHS<=0]` | #4993, #5021 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4868 `T-OR-D <- (LENGTH<=10, LOCATION<=9, MATERIAL<=4, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #4933 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5003 `T-OR-D <- (LENGTH<=20, LOCATION<=4, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #4870 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4871 `T-OR-D <- (ERECTED<=9, LANES<=0.9, LENGTH<=90, REL-L<=1) [RHS<=0]` | #4895 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5185 `T-OR-D <- (CLEAR-G<=9, LENGTH<=10, TYPE<=5) [RHS<=0]` | #4872, #4973, #5111 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #5194 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=7, TYPE<=4) [RHS<=0]` | #4878, #4879, #4880, #5071 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #4881 `T-OR-D <- (LENGTH<=0, TYPE<=4) [RHS<=0]` | #5110, #5163, #5184 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4910 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=40, REL-L<=1) [RHS<=0]` | #5006 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4914 `T-OR-D <- (LANES<=0.9, LENGTH<=10, LOCATION<=4) [RHS<=0]` | #5000, #5166 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4927 `T-OR-D <- (LENGTH<=10, LOCATION<=4, SPAN<=5) [RHS<=0]` | #4957 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4931 `T-OR-D <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6, REL-L<=0, RIVER<=9) [RHS<=0]` | #5091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4936 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=9, REL-L<=1) [RHS<=0]` | #5009, #5040, #5088 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4949 `T-OR-D <- (LANES<=0.9, LENGTH<=50, RIVER<=9, TYPE<=5) [RHS<=0]` | #4984, #5120, #5196 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5066 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, TYPE<=4) [RHS<=0]` | #4959, #5067 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5002 `T-OR-D <- (LENGTH<=40, LOCATION<=2, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #5065, #5134 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5008 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=9, REL-L<=0, TYPE<=4) [RHS<=0]` | #5072, #5197, #5198 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5024 `T-OR-D <- (ERECTED<=9, LANES<=0.9, LENGTH<=90, TYPE<=4) [RHS<=0]` | #5044 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5027 `T-OR-D <- (LANES<=0.9, LENGTH<=50, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5180 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5069 `T-OR-D <- (LANES<=0.9, LENGTH<=50, REL-L<=1, TYPE<=5) [RHS<=0]` | #5045, #5068 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #5048 `T-OR-D <- (ERECTED<=1, LANES<=0.9, SPAN<=5, TYPE<=4) [RHS<=0]` | #5141 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5052 `T-OR-D <- (ID<=1, LENGTH<=30, SPAN<=5) [RHS<=0]` | #5109 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5165 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, LOCATION<=2) [RHS<=0]` | #5057, #5063 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #5200 `MATERIAL <- (ERECTED<=6, LOCATION<=9) [RHS<=5]` | #5218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #5202 `MATERIAL <- (T-OR-D<=9) [RHS<=5]` | #5203, #5206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #5210 `MATERIAL <- (ERECTED<=9, ID<=2, LOCATION<=9) [RHS<=5]` | #5217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5222 `MATERIAL <- (CLEAR-G<=9, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #5369, #5447 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5224 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=8) [RHS<=3]` | #5274 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5227 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #5245 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5273 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #5229, #5460 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5230 `MATERIAL <- (LENGTH<=20, RIVER<=9, SPAN<=3, T-OR-D<=9, TYPE<=7) [RHS<=3]` | #5435 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5306 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=40, REL-L<=0) [RHS<=3]` | #5232, #5246, #5283, #5304, #5323, #5324, #5333, #5373, #5375, #5394, #5395, #5407, #5410, #5413, #5425, #5426, #5430, #5450, #5465, #5467, #5468 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=MATERIAL, soglia 3 | #5235 `MATERIAL <- (LENGTH<=90, PURPOSE<=6, REL-L<=0, RIVER<=9, SPAN<=5, T-OR-D<=9) [RHS<=3]` | #5242, #5380 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5316 `MATERIAL <- (ERECTED<=9, LENGTH<=30, PURPOSE<=6) [RHS<=3]` | #5237, #5387, #5459 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5240 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, SPAN<=5) [RHS<=3]` | #5429 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5261 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #5440, #5441 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5293 `MATERIAL <- (ID<=1, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=5) [RHS<=3]` | #5263, #5326, #5370, #5371, #5448 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5282 `MATERIAL <- (CLEAR-G<=9, LENGTH<=30, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #5360 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5289 `MATERIAL <- (LANES<=0.9, LENGTH<=90, LOCATION<=9, REL-L<=0, TYPE<=7) [RHS<=3]` | #5309, #5365, #5376, #5381, #5393, #5406, #5408, #5411 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 3 | #5296 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, REL-L<=9, SPAN<=3, T-OR-D<=9) [RHS<=3]` | #5409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5298 `MATERIAL <- (ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0) [RHS<=3]` | #5357, #5436, #5449 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5308 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=9, PURPOSE<=6, RIVER<=9, TYPE<=6) [RHS<=3]` | #5402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5312 `MATERIAL <- (ERECTED<=9, LOCATION<=1, PURPOSE<=6, TYPE<=9) [RHS<=3]` | #5356, #5455 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5314 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, REL-L<=0, RIVER<=9, SPAN<=5) [RHS<=3]` | #5374 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5318 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=3]` | #5385 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5337 `MATERIAL <- (LENGTH<=20, LOCATION<=9, REL-L<=0) [RHS<=3]` | #5367, #5458 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5361 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=3]` | #5362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5401 `MATERIAL <- (LANES<=0.9, LENGTH<=90, REL-L<=0, RIVER<=9, TYPE<=7) [RHS<=3]` | #5372, #5423 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5388 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, PURPOSE<=6, RIVER<=9, SPAN<=3) [RHS<=3]` | #5389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5490 `MATERIAL <- (CLEAR-G<=9, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #5491, #6010 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5719 `MATERIAL <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=0]` | #5501, #5550, #5614, #5651, #5849, #5851, #5992, #6013, #6033 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 0 | #5559 `MATERIAL <- (ERECTED<=9, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #5502, #5503, #5542, #5561, #5746, #5747, #5842, #6009 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5505 `MATERIAL <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=0]` | #5506, #5547, #5569, #5696, #5775, #5955, #5979 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5654 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, REL-L<=1, SPAN<=5) [RHS<=0]` | #5508, #5544, #5554, #5581, #5655, #5656, #5658, #5666, #5688, #5716, #5793, #5833, #5870, #5896, #5900, #5940, #5949 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=MATERIAL, soglia 0 | #6008 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #5509, #5534, #5556, #5615, #5642, #5644, #5645, #5648, #5732, #5733, #5735, #5783, #5804, #5821, #5914, #5946, #6019, #6020, #6021 | condizione ridondante × 19 |
| RHS=MATERIAL, soglia 0 | #5523 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #5531, #5714, #5829 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #5715 `MATERIAL <- (LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=9, T-OR-D<=9) [RHS<=0]` | #5525, #5857, #5874, #5875, #5876, #5913 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #5596 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, RIVER<=9) [RHS<=0]` | #5541, #5560, #5595, #5597, #5664, #5812, #5819, #5834, #5973, #5982 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5546 `MATERIAL <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=5) [RHS<=0]` | #5548, #5956 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5557 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5994, #5995 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5943 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #5558, #5727 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #6036 `MATERIAL <- (LANES<=0.9, LENGTH<=40, LOCATION<=4, TYPE<=4) [RHS<=0]` | #5608, #5668, #5917, #5937 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #5616 `MATERIAL <- (LENGTH<=40, LOCATION<=9, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5617, #5853, #5859, #5923, #6006 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5620 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=9, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #5660, #5877 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5657 `MATERIAL <- (CLEAR-G<=9, LENGTH<=80, LOCATION<=7, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #5661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5667 `MATERIAL <- (LANES<=0.9, LENGTH<=90, LOCATION<=9, REL-L<=0, TYPE<=5) [RHS<=0]` | #5678, #5717, #5728, #5854, #5855, #5856, #5911, #5912, #5962, #5968 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #5689 `MATERIAL <- (CLEAR-G<=9, LENGTH<=80, PURPOSE<=7, REL-L<=0, RIVER<=9, SPAN<=5) [RHS<=0]` | #5692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5690 `MATERIAL <- (CLEAR-G<=9, LENGTH<=80, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=0]` | #5691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5928 `MATERIAL <- (LANES<=0.9, LENGTH<=80, LOCATION<=9, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5777, #5796, #5841, #5879, #5897, #5948, #5985, #6011, #6027 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5822 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, REL-L<=9, TYPE<=5) [RHS<=0]` | #5830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5931 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=80, PURPOSE<=7, REL-L<=0, SPAN<=5) [RHS<=0]` | #5933 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5966 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #5993 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6163 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #6040, #6043, #6046, #6048, #6053, #6057, #6060, #6065, #6067, #6068, #6069, #6079, #6081, #6083, #6084, #6085, #6086, #6088, #6090, #6091, #6092, #6098, #6101, #6105, #6108, #6110, #6111, #6113, #6116, #6117, #6118, #6120, #6122, #6123, #6124, #6125, #6126, #6130, #6142, #6143, #6144, #6149, #6156, #6167, #6168, #6175, #6176, #6177, #6178, #6183, #6193, #6204, #6217, #6220 | condizione ridondante × 54 |
| RHS=SPAN, soglia 6 | #6049 `SPAN <- (ERECTED<=0, LANES<=0.9, LOCATION<=9) [RHS<=6]` | #6041, #6044, #6047, #6055, #6061, #6062, #6107, #6185, #6195, #6209, #6214 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=SPAN, soglia 6 | #6099 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #6045, #6063, #6135, #6136 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6051 `SPAN <- (ID<=1, LENGTH<=50, PURPOSE<=6) [RHS<=6]` | #6162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6075 `SPAN <- (ERECTED<=9, ID<=1, LENGTH<=90) [RHS<=6]` | #6052, #6059, #6165 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #6150 `SPAN <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=9) [RHS<=6]` | #6056, #6064, #6096, #6097, #6104, #6132, #6140, #6146, #6155, #6161, #6179, #6187, #6196, #6207 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6070 `SPAN <- (ERECTED<=9, LENGTH<=90, TYPE<=5) [RHS<=6]` | #6072, #6131, #6139, #6141, #6147, #6157, #6166, #6180, #6188, #6202, #6223 | condizione ridondante × 11 |
| RHS=SPAN, soglia 6 | #6173 `SPAN <- (ID<=1, LENGTH<=90, TYPE<=5) [RHS<=6]` | #6073, #6087, #6128, #6129, #6182, #6189, #6203, #6212, #6215 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6082 `SPAN <- (ERECTED<=0, RIVER<=9) [RHS<=6]` | #6074, #6077, #6078, #6151, #6199, #6221 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6102 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6103 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6114 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=2, T-OR-D<=9) [RHS<=6]` | #6106, #6109, #6127, #6153, #6154, #6159, #6170, #6181, #6184, #6194, #6208 | condizione ridondante × 11 |
| RHS=SPAN, soglia 6 | #6121 `SPAN <- (LOCATION<=0, MATERIAL<=4, PURPOSE<=7, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6152 `SPAN <- (ERECTED<=4, ID<=1, LANES<=0.9, MATERIAL<=2, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6197 `SPAN <- (ID<=1, LENGTH<=90, LOCATION<=9, T-OR-D<=9) [RHS<=6]` | #6171, #6213 | condizione ridondante × 2 |
| RHS=SPAN, soglia 4 | #6231 `SPAN <- (ERECTED<=0, LENGTH<=90) [RHS<=4]` | #6224, #6230 | condizione ridondante × 2 |
| RHS=SPAN, soglia 4 | #6226 `SPAN <- (ERECTED<=1, ID<=1, LENGTH<=70) [RHS<=4]` | #6225, #6227, #6228 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6232 `SPAN <- (ERECTED<=9, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #6286, #6312, #6418 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #6259 `SPAN <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=0]` | #6235, #6236, #6238, #6239, #6244, #6246, #6249, #6250, #6251, #6252, #6261, #6262, #6263, #6267, #6268, #6273, #6274, #6275, #6278, #6279, #6280, #6282, #6283, #6289, #6296, #6300, #6306, #6307, #6313, #6314, #6315, #6317, #6325, #6326, #6329, #6332, #6333, #6339, #6340, #6345, #6348, #6350, #6353, #6363, #6364, #6366, #6372, #6376, #6378, #6384, #6388, #6392, #6398, #6406, #6407, #6408, #6411, #6421, #6422, #6423, #6424, #6428, #6433, #6439, #6441, #6442, #6443, #6444, #6445, #6446, #6447, #6449, #6450, #6462, #6463, #6464, #6465, #6466, #6470, #6471, #6472, #6473, #6475, #6476, #6478, #6481, #6483, #6488, #6492, #6495, #6496, #6497, #6499, #6502, #6516, #6518, #6520, #6524, #6525, #6526, #6533, #6538, #6543, #6544, #6546, #6551 | condizione ridondante × 99; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=SPAN, soglia 0 | #6511 `SPAN <- (ERECTED<=2, LENGTH<=70, REL-L<=0) [RHS<=0]` | #6240, #6288, #6341, #6356, #6415, #6416, #6419, #6486, #6534 | condizione ridondante × 9 |
| RHS=SPAN, soglia 0 | #6253 `SPAN <- (ERECTED<=0, LENGTH<=90, RIVER<=9) [RHS<=0]` | #6248, #6323, #6334, #6344, #6357, #6420, #6479, #6512, #6527, #6539 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=SPAN, soglia 0 | #6342 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=9, T-OR-D<=9) [RHS<=0]` | #6365, #6373, #6387, #6391, #6395, #6400, #6448, #6458, #6517, #6519, #6531, #6545, #6547 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6552 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #6719, #6730 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6555 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6566 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #6568, #6631, #6699, #6774 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6569 `REL-L <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6666, #6689 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6659 `REL-L <- (LENGTH<=30, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6575, #6599, #6600, #6690, #6702 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6625 `REL-L <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #6597, #6673, #6698, #6739, #6771, #6788, #6806 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6634 `REL-L <- (CLEAR-G<=9, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #6635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6695 `REL-L <- (CLEAR-G<=9, LANES<=0.9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6713 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=9) [RHS<=2]` | #6697 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6712 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=2]` | #6775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6714 `REL-L <- (CLEAR-G<=9, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #6715, #6749, #6807 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6727 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7012 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, SPAN<=5) [RHS<=1]` | #6818, #6927, #7067 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #6859 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #6860, #6872, #6873, #6954, #6955 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7210 `REL-L <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7211, #7226, #7227, #7312, #7313, #7505, #7506, #7542, #7567, #7568, #7606 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 8 | #7683 `TYPE <- (T-OR-D<=9) [RHS<=8]` | #7686, #7699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #7689 `TYPE <- (ID<=2, LOCATION<=2, REL-L<=0) [RHS<=8]` | #7693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #7696 `TYPE <- (ERECTED<=9, ID<=1, RIVER<=9) [RHS<=8]` | #7697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7741 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, SPAN<=3) [RHS<=7]` | #7701, #7738, #7772, #7823, #7832 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7774 `TYPE <- (ID<=1, LOCATION<=1, PURPOSE<=6, SPAN<=9) [RHS<=7]` | #7805, #7879 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #8145 `TYPE <- (ID<=1, LOCATION<=0, SPAN<=9) [RHS<=6]` | #7979, #8004, #8027, #8042, #8085, #8086, #8116 | condizione ridondante × 7 |
| RHS=TYPE, soglia 6 | #8018 `TYPE <- (ID<=2, LANES<=0.9, LOCATION<=0, REL-L<=0, SPAN<=9) [RHS<=6]` | #8041, #8065, #8124, #8219 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 2392 | `PURPOSE <- (RIVER<=9) [RHS<=8]` | 253 |
| 2398 | `PURPOSE <- (REL-L<=9) [RHS<=8]` | 490 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 48.78%; il minimo è 48.78%, sotto la soglia 70%. Le soglie selezionano donatori troppo diversi: restano separate.


## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 8961 a 7725 regole riduce il termine quadratico di circa **1.3 volte** ((8961/7725)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 7383 regole hanno donor set vuoto: nessuna coppia asimmetrica soddisfa il LHS, oppure il RHS non ha valori mancanti su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_28_4/soglia_9/rfd_potate_bridges_28_4_soglia_9.csv`
