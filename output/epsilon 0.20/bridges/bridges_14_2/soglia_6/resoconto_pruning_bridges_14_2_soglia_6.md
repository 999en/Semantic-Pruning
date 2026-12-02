# Potatura semantica delle RFD — bridges_14_2, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_bridges.csv`
- Dataset: `bridges_14_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5381 |
| RFD dopo il pruning | 4957 |
| RFD rimosse | 424 |
| Riduzione | 7.9% |
| Gruppi (RHS, soglia RHS) | 38 |
| Cluster totali | 4957 |
| Cluster con più di una RFD | 77 |
| Cluster da una sola RFD | 4880 |
| RFD con donor set vuoto (non fuse) | 4822 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.18x |

## Lettura del risultato

La riduzione è 7.9% (424 regole su 5381). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 77 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=SPAN, soglia RHS=6. Cluster di 5 regole; rappresentante scelta: #3770 `SPAN <- (LENGTH<=60, LOCATION<=1) [RHS<=6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3770 | `SPAN <- (LENGTH<=60, LOCATION<=1) [RHS<=6]` | 2 | 6 | 0.3333 | 0.0000 | **rappresentante** |
| 3771 | `SPAN <- (LENGTH<=20, LOCATION<=2) [RHS<=6]` | 2 | 5 | 0.5000 | 0.1667 | sbilanciata (somma distanze 0.5000 contro 0.3333) |
| 3816 | `SPAN <- (LENGTH<=60, LOCATION<=2, RIVER<=6) [RHS<=6]` | 3 | 6 | 0.3333 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #3816 ha 3 attributi LHS contro 2 di #3770, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=PURPOSE, soglia RHS=0. Cluster di 6 regole; rappresentante scelta: #1581 `PURPOSE <- (LANES<=0.6, LENGTH<=60, LOCATION<=5, REL-L<=0, TYPE<=5) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1581 | `PURPOSE <- (LANES<=0.6, LENGTH<=60, LOCATION<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | 5 | 4 | 0.4000 | 0.0000 | **rappresentante** |
| 1583 | `PURPOSE <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, REL-L<=1, TYPE<=6) [RHS<=0]` | 5 | 4 | 0.4000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 1690 | `PURPOSE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, LOCATION<=4, REL-L<=1) [RHS<=0]` | 5 | 5 | 0.8000 | 0.2000 | sbilanciata (somma distanze 0.8000 contro 0.4000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1581 ha la somma di distanze minima (0.4000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1690 (0.8000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 6 | #868 `LOCATION <- (LENGTH<=60, REL-L<=0, SPAN<=5, T-OR-D<=6, TYPE<=3) [RHS<=6]` | #763, #776, #778, #780, #796, #827, #852, #871, #875, #905, #915 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1448 `PURPOSE <- (ID<=1, LANES<=0.6, LENGTH<=60, LOCATION<=4) [RHS<=0]` | #1596, #1693, #1824 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #1607 `PURPOSE <- (LANES<=0.6, LENGTH<=60, LOCATION<=0) [RHS<=0]` | #1453, #1527, #1532, #1563, #1669, #1680, #1687, #1772, #1810, #1814 | condizione ridondante × 10 |
| RHS=PURPOSE, soglia 0 | #1588 `PURPOSE <- (ID<=1, LENGTH<=40, LOCATION<=5, MATERIAL<=2) [RHS<=0]` | #1524, #1541, #1616, #1621, #1631, #1663, #1674, #1701, #1738, #1743, #1788, #1836 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1581 `PURPOSE <- (LANES<=0.6, LENGTH<=60, LOCATION<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #1555, #1583, #1606, #1690, #1799 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=PURPOSE, soglia 0 | #1664 `PURPOSE <- (LANES<=0.6, LOCATION<=0, MATERIAL<=4) [RHS<=0]` | #1558, #1598, #1749, #1784, #1811, #1838 | condizione ridondante × 6 |
| RHS=PURPOSE, soglia 0 | #1561 `PURPOSE <- (LANES<=0.6, LENGTH<=60, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #1837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1659 `PURPOSE <- (ID<=1, LANES<=0.6, LOCATION<=2, MATERIAL<=2, SPAN<=6, T-OR-D<=6) [RHS<=0]` | #1797, #1798, #1832 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #2132 `LANES <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LOCATION<=6, TYPE<=6) [RHS<=0]` | #2031, #2032, #2100, #2355 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #2051 `LANES <- (CLEAR-G<=6, ERECTED<=6, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2040, #2066, #2131, #2291, #2367 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #2272 `LANES <- (CLEAR-G<=6, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #2369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2854 `T-OR-D <- (LENGTH<=40, LOCATION<=6, TYPE<=4) [RHS<=0]` | #2845, #2846, #2860, #2862, #2874, #2877, #2878, #2883, #2889, #2911, #2915, #2916, #2917, #2918, #2922, #2925, #2926, #2928, #2929, #2942, #2943, #2956, #2957, #2962, #2964, #2970, #2971, #2973, #2974, #2979, #2983, #2984, #2990, #2991, #2992, #2997, #3004, #3005, #3006, #3014, #3016, #3021, #3026, #3027, #3032, #3035, #3037, #3040, #3042, #3044, #3045, #3046, #3048, #3052, #3056, #3066, #3070, #3072, #3073, #3077, #3078, #3079, #3082, #3083, #3086, #3087, #3088, #3093, #3102, #3108, #3109, #3110, #3112, #3118, #3120, #3126, #3127, #3128, #3141, #3149, #3155, #3164, #3165, #3166, #3167, #3170, #3171, #3172, #3174, #3178, #3185, #3196, #3202, #3203, #3212, #3218, #3222 | condizione ridondante × 90; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=T-OR-D, soglia 0 | #2920 `T-OR-D <- (CLEAR-G<=6, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #3195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3116 `T-OR-D <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=50, TYPE<=4) [RHS<=0]` | #2923, #2972, #3119, #3130, #3156, #3179, #3192, #3205, #3220, #3226 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 5 | #3230 `MATERIAL <- (TYPE<=6) [RHS<=5]` | #3229, #3233 | sbilanciata × 2 |
| RHS=MATERIAL, soglia 5 | #3234 `MATERIAL <- (ID<=1, LOCATION<=0) [RHS<=5]` | #3239 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #3240 `MATERIAL <- (CLEAR-G<=6, ID<=1, LOCATION<=2) [RHS<=5]` | #3237 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3253 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=1) [RHS<=3]` | #3313, #3347 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3255 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, SPAN<=3) [RHS<=3]` | #3257, #3287, #3306 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3276 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #3303, #3304 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #3278 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, SPAN<=5) [RHS<=3]` | #3277, #3305, #3319, #3326 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #3401 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=1, TYPE<=5) [RHS<=0]` | #3407, #3408, #3447, #3465, #3563, #3604, #3605, #3611, #3629, #3680 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #3625 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #3420 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3562 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #3645, #3652 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3707 `SPAN <- (LENGTH<=60, LOCATION<=3, REL-L<=0) [RHS<=6]` | #3687, #3690 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3695 `SPAN <- (ERECTED<=5, LANES<=0.6, LOCATION<=1) [RHS<=6]` | #3689, #3703, #3751, #3760, #3761, #3774, #3779, #3801, #3811, #3822, #3823, #3834, #3839 | condizione ridondante × 13 |
| RHS=SPAN, soglia 6 | #3739 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #3691, #3708, #3740, #3741 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #3846 `SPAN <- (LENGTH<=20, PURPOSE<=6) [RHS<=6]` | #3693, #3715 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3795 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #3694, #3789 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3783 `SPAN <- (CLEAR-G<=6, ERECTED<=0, LOCATION<=6) [RHS<=6]` | #3702 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3830 `SPAN <- (LANES<=0.6, LENGTH<=60) [RHS<=6]` | #3704 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3720 `SPAN <- (ERECTED<=3, ID<=1, LANES<=0.6, PURPOSE<=6, REL-L<=1, RIVER<=6) [RHS<=6]` | #3705, #3721, #3772, #3785, #3797, #3817, #3820 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #3770 `SPAN <- (LENGTH<=60, LOCATION<=1) [RHS<=6]` | #3706, #3771, #3816, #3841 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=SPAN, soglia 6 | #3718 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=6) [RHS<=6]` | #3782, #3847, #3848 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #3799 `SPAN <- (ERECTED<=2, LOCATION<=4, REL-L<=0, RIVER<=6, TYPE<=4) [RHS<=6]` | #3727, #3813, #3838 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3734 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #3794 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3842 `SPAN <- (ID<=1, LENGTH<=60, LOCATION<=4) [RHS<=6]` | #3742, #3828 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #4071 `SPAN <- (ID<=1, LENGTH<=0, LOCATION<=1) [RHS<=0]` | #3855, #3891, #3941, #3956, #3985, #4007, #4016, #4020 | condizione ridondante × 8 |
| RHS=SPAN, soglia 0 | #4031 `SPAN <- (CLEAR-G<=6, ERECTED<=0, LOCATION<=4, TYPE<=4) [RHS<=0]` | #3858 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #4083 `SPAN <- (ERECTED<=1, LENGTH<=30) [RHS<=0]` | #3913, #3930, #3976, #4066 | condizione ridondante × 4 |
| RHS=SPAN, soglia 0 | #3922 `SPAN <- (CLEAR-G<=6, ERECTED<=6, LANES<=0.6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #3973, #4040 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4088 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #4130, #4142 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4089 `REL-L <- (ID<=2, LENGTH<=60, MATERIAL<=4, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #4135, #4151, #4231 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #4091 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4107 `REL-L <- (ERECTED<=6, LENGTH<=60, RIVER<=6) [RHS<=2]` | #4092, #4105, #4127, #4167, #4168, #4216, #4238 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4145 `REL-L <- (ID<=1, LANES<=0.6, MATERIAL<=4, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4094 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4096 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=6, SPAN<=6) [RHS<=2]` | #4225 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4230 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #4097, #4111, #4121, #4129, #4163, #4180, #4194, #4206, #4207 | condizione ridondante × 9 |
| RHS=REL-L, soglia 2 | #4100 `REL-L <- (CLEAR-G<=6, LANES<=0.6, RIVER<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4122 `REL-L <- (CLEAR-G<=6, LENGTH<=10, SPAN<=5, TYPE<=6) [RHS<=2]` | #4102, #4123, #4165 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4104 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #4109, #4112, #4117, #4140, #4169, #4211, #4242 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4196 `REL-L <- (ID<=1, LANES<=0.6, LOCATION<=4, MATERIAL<=4, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4113 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4116 `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4124 `REL-L <- (ERECTED<=6, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4133 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #4155, #4193, #4215 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4136 `REL-L <- (ERECTED<=6, MATERIAL<=4, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=2]` | #4137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4228 `REL-L <- (ERECTED<=2, LOCATION<=4, SPAN<=6) [RHS<=2]` | #4141, #4182 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4148 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=5) [RHS<=2]` | #4187, #4219 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4149 `REL-L <- (ERECTED<=5, LOCATION<=4, MATERIAL<=4, T-OR-D<=6) [RHS<=2]` | #4154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4153 `REL-L <- (ID<=1, LANES<=0.6, LOCATION<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4178, #4201 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4157 `REL-L <- (LENGTH<=60, MATERIAL<=4, RIVER<=6, T-OR-D<=6) [RHS<=2]` | #4190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4161 `REL-L <- (ERECTED<=0, PURPOSE<=6, RIVER<=6) [RHS<=2]` | #4162, #4184 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4177 `REL-L <- (CLEAR-G<=6, LENGTH<=60, RIVER<=6, T-OR-D<=6) [RHS<=2]` | #4197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4202 `REL-L <- (ERECTED<=5, LOCATION<=1) [RHS<=2]` | #4186, #4188, #4200, #4214, #4227 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #4380 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, SPAN<=5) [RHS<=1]` | #4246, #4320, #4427 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #4247 `REL-L <- (CLEAR-G<=6, ERECTED<=0, ID<=2, TYPE<=4) [RHS<=1]` | #4263, #4279, #4288, #4308, #4347, #4375, #4379, #4402, #4407, #4414, #4431, #4448, #4454, #4455 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #4312 `REL-L <- (ERECTED<=5, ID<=1, LANES<=0.6, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=1]` | #4248, #4314, #4334, #4371, #4465 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #4352 `REL-L <- (ERECTED<=3, LANES<=0.6, LOCATION<=1) [RHS<=1]` | #4264, #4265, #4266, #4267, #4285, #4298, #4324, #4325, #4326, #4339, #4340, #4341, #4342, #4346, #4353, #4355, #4356, #4363, #4364, #4385, #4403, #4406, #4410, #4412, #4420, #4426, #4435, #4436, #4437, #4438, #4442, #4443, #4444, #4445, #4446, #4447 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #4452 `REL-L <- (ERECTED<=0, LOCATION<=1) [RHS<=1]` | #4268, #4272, #4273, #4282, #4283, #4286, #4287, #4307, #4309, #4316, #4321, #4344, #4362, #4366, #4374, #4376, #4377, #4378, #4397, #4408, #4409, #4411, #4413, #4415, #4425, #4432, #4434, #4469, #4470 | condizione ridondante × 29 |
| RHS=REL-L, soglia 1 | #4391 `REL-L <- (ERECTED<=5, ID<=1, PURPOSE<=6, RIVER<=6, SPAN<=6, TYPE<=5) [RHS<=1]` | #4276, #4280, #4333, #4404, #4417, #4418, #4428, #4430 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #4277 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #4337 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4278 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=6, SPAN<=6, TYPE<=5) [RHS<=1]` | #4343 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4311 `REL-L <- (CLEAR-G<=6, ERECTED<=0, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=1]` | #4336, #4360, #4466 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #4642 `REL-L <- (CLEAR-G<=6, ERECTED<=0, LOCATION<=4, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #4506, #4649, #4680 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4526 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=1, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #4727 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #4644 `REL-L <- (CLEAR-G<=6, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #4771 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #4745 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, LOCATION<=3, TYPE<=5) [RHS<=0]` | #4710, #4711, #4730, #4747 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 3227 | `MATERIAL <- (LANES<=0.6) [RHS<=5]` | 58 |
| 3233 | `MATERIAL <- (SPAN<=6) [RHS<=5]` | 88 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 64.94%; il minimo è 64.94%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5381 a 4957 regole riduce il termine quadratico di circa **1.2 volte** ((5381/4957)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 4822 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_14_2/soglia_6/rfd_potate_bridges_14_2_soglia_6.csv`
