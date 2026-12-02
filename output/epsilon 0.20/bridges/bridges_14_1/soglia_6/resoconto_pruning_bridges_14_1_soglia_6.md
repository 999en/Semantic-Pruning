# Potatura semantica delle RFD — bridges_14_1, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_bridges.csv`
- Dataset: `bridges_14_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5381 |
| RFD dopo il pruning | 4761 |
| RFD rimosse | 620 |
| Riduzione | 11.5% |
| Gruppi (RHS, soglia RHS) | 38 |
| Cluster totali | 4761 |
| Cluster con più di una RFD | 89 |
| Cluster da una sola RFD | 4672 |
| RFD con donor set vuoto (non fuse) | 4621 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.28x |

## Lettura del risultato

La riduzione è 11.5% (620 regole su 5381). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 89 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=REL-L, soglia RHS=2. Cluster di 3 regole; rappresentante scelta: #4097 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4097 | `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6) [RHS<=2]` | 3 | 4 | 0.0000 | 0.0000 | **rappresentante** |
| 4129 | `REL-L <- (CLEAR-G<=6, ID<=2, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | 4 | 4 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 4144 | `REL-L <- (LANES<=0.6, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | 3 | 1 | 0.0000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |

La regola #4129 ha 4 attributi LHS contro 3 di #4097, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=REL-L, soglia RHS=2. Cluster di 3 regole; rappresentante scelta: #4124 `REL-L <- (ERECTED<=6, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4124 | `REL-L <- (ERECTED<=6, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | 4 | 4 | 0.2000 | 0.0000 | **rappresentante** |
| 4159 | `REL-L <- (ERECTED<=6, ID<=1, RIVER<=6, SPAN<=6) [RHS<=2]` | 4 | 5 | 0.4000 | 0.2000 | sbilanciata (somma distanze 0.4000 contro 0.2000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #4124 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #4159 (0.4000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LENGTH, soglia 30 | #1853 `LENGTH <- (CLEAR-G<=6, ERECTED<=0, LOCATION<=4, PURPOSE<=6, SPAN<=5) [RHS<=30]` | #1854 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #2132 `LANES <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LOCATION<=6, TYPE<=6) [RHS<=0]` | #2031, #2032, #2100, #2355 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #2035 `LANES <- (ERECTED<=6, LENGTH<=20, SPAN<=5) [RHS<=0]` | #2037, #2039, #2047, #2055, #2057, #2061, #2065, #2084, #2085, #2088, #2089, #2090, #2092, #2095, #2096, #2097, #2108, #2111, #2112, #2116, #2124, #2125, #2133, #2141, #2142, #2152, #2170, #2172, #2174, #2180, #2194, #2202, #2204, #2205, #2208, #2213, #2216, #2218, #2224, #2230, #2231, #2233, #2235, #2236, #2257, #2263, #2278, #2279, #2290, #2301, #2305, #2328, #2329, #2330, #2331, #2348, #2349, #2353, #2364, #2365, #2378, #2385, #2386 | condizione ridondante × 60; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #2040 `LANES <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=4, PURPOSE<=6, T-OR-D<=6) [RHS<=0]` | #2131 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2051 `LANES <- (CLEAR-G<=6, ERECTED<=6, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2066, #2291, #2367 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #2272 `LANES <- (CLEAR-G<=6, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #2369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2841 `CLEAR-G <- (ERECTED<=6, LENGTH<=0) [RHS<=0]` | #2392, #2410, #2411, #2422, #2431, #2442, #2450, #2511, #2517, #2531, #2534, #2621, #2628, #2644, #2686, #2689, #2782, #2786, #2788, #2820 | condizione ridondante × 20 |
| RHS=CLEAR-G, soglia 0 | #2415 `CLEAR-G <- (ERECTED<=5, LENGTH<=60, RIVER<=1) [RHS<=0]` | #2394, #2399, #2401, #2416, #2417, #2420, #2421, #2425, #2430, #2432, #2433, #2457, #2469, #2483, #2491, #2513, #2522, #2523, #2529, #2543, #2558, #2563, #2566, #2572, #2573, #2577, #2580, #2592, #2593, #2605, #2636, #2639, #2646, #2654, #2656, #2675, #2695, #2698, #2699, #2701, #2718, #2741, #2746, #2748, #2752, #2753, #2754, #2758, #2759, #2760, #2761, #2790, #2798, #2809, #2810, #2816, #2833, #2842 | condizione ridondante × 54; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #2449 `CLEAR-G <- (ERECTED<=3, ID<=1, LANES<=0.6, LOCATION<=1) [RHS<=0]` | #2403, #2412, #2496, #2575, #2638, #2642, #2735, #2745 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #2620 `CLEAR-G <- (ERECTED<=3, LENGTH<=60, TYPE<=5) [RHS<=0]` | #2438, #2456, #2459, #2460, #2484, #2494, #2495, #2507, #2508, #2509, #2510, #2512, #2527, #2533, #2545, #2622, #2641, #2651, #2661, #2662, #2688, #2690, #2691, #2737, #2783, #2787, #2801, #2802, #2803, #2821 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2485 `CLEAR-G <- (LENGTH<=60, LOCATION<=6, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #2461, #2498, #2499, #2506, #2519, #2521, #2554, #2564, #2567, #2586, #2613, #2667, #2669, #2706, #2708, #2711, #2712, #2729, #2732, #2734, #2764, #2774, #2780, #2800 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2535 `CLEAR-G <- (LANES<=0.6, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #2549, #2805 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3014 `T-OR-D <- (LANES<=0.6, LENGTH<=60, SPAN<=5, TYPE<=5) [RHS<=0]` | #2844, #2874, #2886, #2897, #2970, #2981, #2998, #2999, #3021, #3026, #3027, #3035, #3054, #3055, #3085, #3100, #3108, #3116, #3118, #3119, #3120, #3122, #3130, #3147, #3148, #3168, #3215, #3220 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=T-OR-D, soglia 0 | #2869 `T-OR-D <- (ERECTED<=3, LANES<=0.6, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #2870, #2905, #2954, #2971, #2972, #2982, #3039, #3066, #3086, #3105, #3191, #3212 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #2920 `T-OR-D <- (CLEAR-G<=6, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #3195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #3229 `MATERIAL <- (T-OR-D<=6) [RHS<=5]` | #3233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #3235 `MATERIAL <- (ID<=1, LOCATION<=3, REL-L<=0) [RHS<=5]` | #3236 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3244 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=30) [RHS<=3]` | #3271 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3245 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60) [RHS<=3]` | #3296, #3338 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3252 `MATERIAL <- (CLEAR-G<=6, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #3249, #3267, #3275, #3282, #3283, #3295, #3316, #3348, #3349 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #3254 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=6) [RHS<=3]` | #3255, #3256, #3287 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #3319 `MATERIAL <- (CLEAR-G<=6, LENGTH<=30, PURPOSE<=6, TYPE<=6) [RHS<=3]` | #3274, #3343, #3344 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #3277 `MATERIAL <- (CLEAR-G<=6, LENGTH<=40, PURPOSE<=6, RIVER<=6, TYPE<=6) [RHS<=3]` | #3303, #3305 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #3342 `MATERIAL <- (ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0) [RHS<=3]` | #3284, #3307, #3331, #3341 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #3327 `MATERIAL <- (LENGTH<=50, LOCATION<=6, REL-L<=1, SPAN<=3, TYPE<=6) [RHS<=3]` | #3285, #3329, #3336, #3346 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3369 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #3440, #3497, #3522, #3562, #3645 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3370 `MATERIAL <- (ID<=1, LENGTH<=60, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #3398, #3502, #3526, #3527, #3605, #3620, #3680 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #3377 `MATERIAL <- (CLEAR-G<=6, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #3397, #3436, #3442, #3542, #3571, #3585, #3665, #3666 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3533 `MATERIAL <- (LENGTH<=20, RIVER<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #3381, #3563, #3566, #3642, #3675 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3418 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3469, #3489, #3560, #3599, #3659, #3660 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #3444 `MATERIAL <- (LENGTH<=60, LOCATION<=6, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3423, #3463, #3467, #3473, #3476, #3500, #3503, #3505, #3506, #3548, #3579, #3592, #3607, #3633, #3636, #3639, #3648 | condizione ridondante × 17 |
| RHS=MATERIAL, soglia 0 | #3669 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, TYPE<=5) [RHS<=0]` | #3465, #3466, #3561, #3582 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #3693 `SPAN <- (ID<=1, LENGTH<=50, PURPOSE<=6) [RHS<=6]` | #3698, #3728, #3742, #3784, #3794, #3803, #3805, #3828, #3842 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #3724 `SPAN <- (ERECTED<=0, RIVER<=6) [RHS<=6]` | #3694, #3788, #3789 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #3846 `SPAN <- (LENGTH<=20, PURPOSE<=6) [RHS<=6]` | #3700 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3783 `SPAN <- (CLEAR-G<=6, ERECTED<=0, LOCATION<=6) [RHS<=6]` | #3702 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3716 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=6, PURPOSE<=6, RIVER<=6, T-OR-D<=6) [RHS<=6]` | #3727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3779 `SPAN <- (ERECTED<=6, LANES<=0.6, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #3717 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3849 `SPAN <- (ERECTED<=6, LENGTH<=60) [RHS<=6]` | #3719 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3751 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=6]` | #3723, #3765 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3845 `SPAN <- (LENGTH<=60, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #3729, #3757 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3735 `SPAN <- (CLEAR-G<=6, LOCATION<=0, PURPOSE<=6, T-OR-D<=6, TYPE<=4) [RHS<=6]` | #3736, #3758 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #3770 `SPAN <- (LENGTH<=60, LOCATION<=1) [RHS<=6]` | #3816, #3841 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #3854 `SPAN <- (ID<=1, LOCATION<=0, MATERIAL<=2, PURPOSE<=5) [RHS<=0]` | #3947, #3975, #4074, #4075 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #3887 `SPAN <- (ERECTED<=6, LANES<=0.6, LOCATION<=1, PURPOSE<=6, T-OR-D<=6) [RHS<=0]` | #3922, #3992 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #3918 `SPAN <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #3955, #4029 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #4032 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=1, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #3948, #3973, #4053 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #4088 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #4130, #4142 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4091 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4104 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #4095, #4107, #4112, #4117, #4119, #4140, #4153, #4157, #4169, #4211, #4233, #4240 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 2 | #4096 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=6, SPAN<=6) [RHS<=2]` | #4225 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4097 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6) [RHS<=2]` | #4129, #4144 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4098 `REL-L <- (ID<=1, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #4126, #4192, #4209 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4099 `REL-L <- (ID<=1, LENGTH<=60, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4100 `REL-L <- (CLEAR-G<=6, LANES<=0.6, RIVER<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4122 `REL-L <- (CLEAR-G<=6, LENGTH<=10, SPAN<=5, TYPE<=6) [RHS<=2]` | #4102, #4123 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4232 `REL-L <- (LENGTH<=30, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #4109, #4206, #4242 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #4121 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=6) [RHS<=2]` | #4111, #4194 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4116 `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4241 `REL-L <- (ERECTED<=2, LENGTH<=60) [RHS<=2]` | #4118, #4134, #4145, #4155, #4158, #4172, #4222 | condizione ridondante × 7 |
| RHS=REL-L, soglia 2 | #4124 `REL-L <- (ERECTED<=6, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4147, #4159 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #4125 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4179 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4146 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #4137, #4149, #4152, #4156, #4161, #4184, #4186, #4187, #4188, #4189, #4191, #4202, #4219, #4229, #4239 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4238 `REL-L <- (ERECTED<=4, LENGTH<=60, PURPOSE<=6) [RHS<=2]` | #4139, #4217 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4141 `REL-L <- (ERECTED<=6, LOCATION<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4182, #4200, #4214 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #4148 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=5) [RHS<=2]` | #4162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4203 `REL-L <- (ERECTED<=0, LOCATION<=4) [RHS<=2]` | #4154, #4227, #4228 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #4175 `REL-L <- (LANES<=0.6, LENGTH<=20, MATERIAL<=4, TYPE<=6) [RHS<=2]` | #4180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4177 `REL-L <- (CLEAR-G<=6, LENGTH<=60, RIVER<=6, T-OR-D<=6) [RHS<=2]` | #4197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4185 `REL-L <- (LANES<=0.6, LENGTH<=60, MATERIAL<=4, RIVER<=6) [RHS<=2]` | #4190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4246 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, T-OR-D<=6, TYPE<=5) [RHS<=1]` | #4320, #4427 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #4452 `REL-L <- (ERECTED<=0, LOCATION<=1) [RHS<=1]` | #4247, #4256, #4257, #4258, #4264, #4265, #4267, #4268, #4272, #4273, #4279, #4282, #4283, #4287, #4300, #4301, #4302, #4308, #4309, #4315, #4316, #4321, #4324, #4325, #4326, #4333, #4340, #4342, #4344, #4349, #4351, #4360, #4362, #4363, #4364, #4366, #4379, #4381, #4391, #4393, #4397, #4401, #4409, #4410, #4414, #4428, #4429, #4430, #4432, #4435, #4436, #4440, #4442, #4443, #4444, #4446, #4447, #4448, #4456 | condizione ridondante × 59 |
| RHS=REL-L, soglia 1 | #4296 `REL-L <- (ERECTED<=6, ID<=1, LENGTH<=60, TYPE<=4) [RHS<=1]` | #4254, #4288, #4299, #4306, #4312, #4314, #4355, #4371, #4376, #4398, #4400, #4426, #4441, #4450, #4459 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 1 | #4310 `REL-L <- (CLEAR-G<=6, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #4261 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4402 `REL-L <- (CLEAR-G<=6, ERECTED<=0, RIVER<=1, TYPE<=4) [RHS<=1]` | #4266, #4278, #4311, #4336, #4339, #4341, #4343, #4445, #4454 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4280 `REL-L <- (CLEAR-G<=6, ERECTED<=6, ID<=1, PURPOSE<=5, RIVER<=6, T-OR-D<=6, TYPE<=5) [RHS<=1]` | #4404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4293 `REL-L <- (ERECTED<=1, ID<=1, LENGTH<=60, TYPE<=6) [RHS<=1]` | #4307, #4313, #4334, #4356, #4375, #4377, #4399, #4458 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #4353 `REL-L <- (ERECTED<=0, LANES<=0.6, LOCATION<=2) [RHS<=1]` | #4347 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4370 `REL-L <- (ERECTED<=0, LENGTH<=60, TYPE<=6) [RHS<=1]` | #4373, #4390 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #4406 `REL-L <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LANES<=0.6, TYPE<=5) [RHS<=1]` | #4466 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4434 `REL-L <- (ERECTED<=0, LOCATION<=3, TYPE<=6) [RHS<=1]` | #4431, #4455, #4469 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4768 `REL-L <- (ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #4477, #4495, #4503, #4504, #4533, #4583, #4588, #4590, #4609, #4615, #4617, #4618, #4642, #4645, #4646, #4654, #4668, #4671, #4675, #4706, #4707, #4708, #4718, #4732, #4733, #4746, #4754, #4756, #4760, #4761, #4762, #4763, #4764, #4765, #4782, #4784, #4785, #4786, #4801, #4802 | condizione ridondante × 40 |
| RHS=REL-L, soglia 0 | #4507 `REL-L <- (ERECTED<=0, LOCATION<=3, MATERIAL<=4, TYPE<=6) [RHS<=0]` | #4680, #4709 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #4597 `REL-L <- (ERECTED<=0, LANES<=0.6, LOCATION<=2, MATERIAL<=4) [RHS<=0]` | #4512, #4633, #4808 | condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #4540 `REL-L <- (ERECTED<=1, ID<=1, LENGTH<=60, TYPE<=5) [RHS<=0]` | #4522, #4523, #4541, #4544, #4545, #4546, #4594, #4600, #4610, #4611, #4628, #4661, #4697, #4699, #4717, #4734, #4750, #4752, #4766, #4776, #4779, #4791, #4792, #4794 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=REL-L, soglia 0 | #4526 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=1, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #4745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4532 `REL-L <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LANES<=0.6, PURPOSE<=6, SPAN<=6, TYPE<=5) [RHS<=0]` | #4715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4592 `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=60, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #4593, #4809, #4810 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #4644 `REL-L <- (CLEAR-G<=6, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #4770, #4771 | condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 3229 | `MATERIAL <- (T-OR-D<=6) [RHS<=5]` | 168 |
| 3230 | `MATERIAL <- (TYPE<=6) [RHS<=5]` | 153 |

Copertura: Cov(A→B) = 71.43%, Cov(B→A) = 82.19%; il minimo è 71.43%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5381 a 4761 regole riduce il termine quadratico di circa **1.3 volte** ((5381/4761)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 4621 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_14_1/soglia_6/rfd_potate_bridges_14_1_soglia_6.csv`
