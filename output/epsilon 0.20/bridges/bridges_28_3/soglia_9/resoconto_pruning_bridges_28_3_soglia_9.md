# Potatura semantica delle RFD — bridges_28_3, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_bridges.csv`
- Dataset: `bridges_28_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 8961 |
| RFD dopo il pruning | 7424 |
| RFD rimosse | 1537 |
| Riduzione | 17.2% |
| Gruppi (RHS, soglia RHS) | 47 |
| Cluster totali | 7424 |
| Cluster con più di una RFD | 224 |
| Cluster da una sola RFD | 7200 |
| RFD con donor set vuoto (non fuse) | 7102 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.46x |

## Lettura del risultato

La riduzione è 17.2% (1537 regole su 8961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 224 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=CLEAR-G, soglia RHS=0. Cluster di 6 regole; rappresentante scelta: #4466 `CLEAR-G <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2, SPAN<=5) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4351 | `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | 4 | 7 | 0.5714 | 0.1429 | sbilanciata (somma distanze 0.5714 contro 0.4286) |
| 4466 | `CLEAR-G <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2, SPAN<=5) [RHS<=0]` | 4 | 7 | 0.4286 | 0.0000 | **rappresentante** |
| 4609 | `CLEAR-G <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2, SPAN<=5, T-OR-D<=9) [RHS<=0]` | 5 | 7 | 0.4286 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #4609 ha 5 attributi LHS contro 4 di #4466, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=CLEAR-G, soglia RHS=0. Cluster di 19 regole; rappresentante scelta: #4430 `CLEAR-G <- (LENGTH<=70, LOCATION<=9, REL-L<=0, TYPE<=4) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4274 | `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | 4 | 5 | 2.6000 | 0.2000 | sbilanciata (somma distanze 2.6000 contro 1.2000) |
| 4430 | `CLEAR-G <- (LENGTH<=70, LOCATION<=9, REL-L<=0, TYPE<=4) [RHS<=0]` | 4 | 4 | 1.2000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #4430 ha la somma di distanze minima (1.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #4274 (2.6000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=PURPOSE, soglia 8 | #2392 `PURPOSE <- (RIVER<=9) [RHS<=8]` | #2400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 8 | #2393 `PURPOSE <- (T-OR-D<=9) [RHS<=8]` | #2394, #2397, #2398, #2399, #2401, #2402 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 7 | #2422 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #2410, #2426, #2427, #2442, #2456, #2459, #2460, #2465, #2467, #2468, #2475, #2476, #2477, #2480, #2487, #2489, #2492, #2493, #2496, #2497, #2500, #2501, #2502, #2505, #2521, #2524, #2526 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 7 | #2550 `PURPOSE <- (ERECTED<=1, LENGTH<=90) [RHS<=7]` | #2412, #2413, #2414, #2433, #2437, #2439, #2466, #2513, #2515, #2518, #2519, #2529, #2530, #2547, #2551 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2416 `PURPOSE <- (LENGTH<=90, LOCATION<=1, TYPE<=4) [RHS<=7]` | #2418, #2420, #2421, #2431, #2432, #2444, #2445, #2542 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2424 `PURPOSE <- (ERECTED<=4, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #2428, #2525, #2545 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2536 `PURPOSE <- (ERECTED<=6, LOCATION<=9, SPAN<=5) [RHS<=7]` | #2440, #2454, #2495, #2534, #2546 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2441 `PURPOSE <- (ERECTED<=9, RIVER<=9, SPAN<=9, TYPE<=5) [RHS<=7]` | #2498 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2549 `PURPOSE <- (ERECTED<=1, SPAN<=5) [RHS<=7]` | #2450 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2455 `PURPOSE <- (ERECTED<=9, MATERIAL<=2, RIVER<=9, SPAN<=9) [RHS<=7]` | #2472 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2481 `PURPOSE <- (CLEAR-G<=9, ERECTED<=1) [RHS<=7]` | #2463, #2539 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2506 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #2464, #2486, #2528 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #2479 `PURPOSE <- (ERECTED<=4, ID<=1, LOCATION<=9, TYPE<=5) [RHS<=7]` | #2541 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #2573 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, TYPE<=7) [RHS<=6]` | #2575, #2577, #2582, #2587 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2985 `PURPOSE <- (ERECTED<=9, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #2623, #2908 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #2996 `PURPOSE <- (ERECTED<=9, LOCATION<=1, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #2624, #2625, #2628, #2629, #2641, #2643, #2678, #2695, #2701, #2703, #2711, #2726, #2727, #2744, #2745, #2774, #2777, #2778, #2779, #2812, #2814, #2815, #2835, #2836, #2837, #2838, #2841, #2843, #2844, #2845, #2864, #2865, #2867, #2868, #2869, #2878, #2896, #2897, #2906, #2907, #2909, #2936, #2938, #2952, #2963, #2969, #2970, #2983, #2987, #2989, #3013, #3014, #3016, #3017, #3018, #3109, #3120 | condizione ridondante × 57 |
| RHS=PURPOSE, soglia 0 | #2665 `PURPOSE <- (ERECTED<=2, ID<=1, LANES<=0.9, LOCATION<=4, MATERIAL<=2) [RHS<=0]` | #2631, #2681, #2716, #2717, #2718, #2884, #2901, #2904, #2914, #2921, #2922, #2923, #2942, #3021, #3052, #3098, #3100, #3101, #3132 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2650 `PURPOSE <- (ERECTED<=0, ID<=1, LANES<=0.9, MATERIAL<=4) [RHS<=0]` | #2670, #2673, #2694, #2705, #2724, #2747, #2816, #2839, #2840, #2887, #2902, #2924, #2967, #2981, #3024, #3130 | condizione ridondante × 16 |
| RHS=PURPOSE, soglia 0 | #3125 `PURPOSE <- (ID<=1, LENGTH<=90, LOCATION<=0) [RHS<=0]` | #2683, #2754, #2807, #2965 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #2883 `PURPOSE <- (CLEAR-G<=9, ERECTED<=0, LANES<=0.9, MATERIAL<=4, REL-L<=9, RIVER<=9) [RHS<=0]` | #2712, #2765, #2822, #2899, #2900, #2910, #2920, #2941, #3097 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LANES, soglia 0 | #3433 `LANES <- (CLEAR-G<=9, ERECTED<=9, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #3724, #3805 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3442 `LANES <- (CLEAR-G<=9, ERECTED<=1, REL-L<=1, RIVER<=1, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #3443, #3642, #3666, #3678 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #3647 `LANES <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #3444, #3523, #3524, #3537, #3546, #3576, #3754, #3788, #3810, #3829, #3928, #4084 | condizione ridondante × 12 |
| RHS=LANES, soglia 0 | #3451 `LANES <- (ERECTED<=9, LENGTH<=70, LOCATION<=9, MATERIAL<=2, RIVER<=9, T-OR-D<=9) [RHS<=0]` | #3699, #4064 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3514 `LANES <- (CLEAR-G<=9, ID<=1, LENGTH<=40, LOCATION<=4, PURPOSE<=7) [RHS<=0]` | #3455, #3665 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #3470 `LANES <- (CLEAR-G<=9, ERECTED<=5, LENGTH<=90, LOCATION<=9, TYPE<=4) [RHS<=0]` | #3471, #3472, #3504, #3505, #3515, #3516, #3549, #3550, #3970, #4073, #4074 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 0 | #3813 `LANES <- (ERECTED<=7, ID<=1, LENGTH<=90, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #3483, #3503, #3542, #3659, #3682, #3683, #3716, #3855, #3912, #3923, #4003 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3794 `LANES <- (ERECTED<=7, LENGTH<=20, TYPE<=5) [RHS<=0]` | #3584, #3586, #3796, #3797, #3854 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3645 `LANES <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #3633 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4122 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #4121, #4209, #4210, #4543, #4544, #4546, #4621, #4644, #4651 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4123 `CLEAR-G <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #4128, #4144, #4148, #4158, #4174, #4186, #4190, #4220, #4249, #4250, #4269, #4272, #4277, #4294, #4297, #4321, #4333, #4337, #4347, #4349, #4358, #4359, #4381, #4407, #4424, #4433, #4434, #4435, #4441, #4474, #4503, #4513, #4514, #4523, #4524, #4568, #4588, #4591, #4602, #4690, #4692, #4693, #4701 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=CLEAR-G, soglia 0 | #4187 `CLEAR-G <- (LANES<=0.9, LENGTH<=0, MATERIAL<=4) [RHS<=0]` | #4124, #4130, #4131, #4132, #4133, #4134, #4136, #4143, #4164, #4166, #4172, #4184, #4191, #4198, #4200, #4213, #4214, #4215, #4217, #4218, #4225, #4230, #4231, #4233, #4237, #4243, #4256, #4261, #4262, #4267, #4281, #4302, #4303, #4305, #4312, #4315, #4319, #4340, #4342, #4357, #4361, #4369, #4380, #4390, #4402, #4409, #4412, #4413, #4416, #4419, #4442, #4444, #4451, #4455, #4465, #4471, #4472, #4477, #4484, #4485, #4488, #4490, #4498, #4499, #4516, #4551, #4565, #4570, #4607, #4608, #4613, #4615, #4616, #4622, #4628, #4630, #4659, #4660, #4666, #4670, #4698, #4699, #4713, #4714, #4715, #4717 | condizione ridondante × 81; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #4125 `CLEAR-G <- (LENGTH<=90, LOCATION<=1, MATERIAL<=4, TYPE<=6) [RHS<=0]` | #4279, #4292, #4317, #4345, #4418, #4432, #4496, #4497, #4557, #4585, #4634, #4665, #4716 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=CLEAR-G, soglia 0 | #4126 `CLEAR-G <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #4129, #4377, #4420, #4423, #4431, #4436, #4509, #4590, #4639, #4640 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #4450 `CLEAR-G <- (LENGTH<=10, LOCATION<=7, MATERIAL<=2) [RHS<=0]` | #4127, #4255, #4259, #4408, #4453, #4664 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4597 `CLEAR-G <- (ID<=1, LANES<=0.9, LOCATION<=1, REL-L<=0) [RHS<=0]` | #4135, #4141, #4145, #4206, #4236, #4449, #4464, #4601, #4662, #4704 | condizione ridondante × 10 |
| RHS=CLEAR-G, soglia 0 | #4724 `CLEAR-G <- (ERECTED<=9, LENGTH<=0) [RHS<=0]` | #4139, #4146, #4223, #4232, #4235, #4242, #4339, #4341, #4346, #4348, #4368, #4425, #4448, #4487, #4489, #4646, #4647, #4691, #4694 | condizione ridondante × 19 |
| RHS=CLEAR-G, soglia 0 | #4154 `CLEAR-G <- (LANES<=0.9, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #4147, #4156, #4175, #4180, #4189, #4205, #4239, #4265, #4271, #4293, #4296, #4313, #4329, #4334, #4350, #4375, #4376, #4391, #4404, #4405, #4421, #4427, #4428, #4446, #4462, #4492, #4505, #4510, #4512, #4548, #4549, #4555, #4559, #4562, #4567, #4575, #4581, #4586, #4589, #4598, #4599, #4600, #4603, #4604, #4610, #4611, #4627, #4632, #4655 | condizione ridondante × 48; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #4149 `CLEAR-G <- (ERECTED<=7, LENGTH<=50, RIVER<=1) [RHS<=0]` | #4150, #4167, #4168, #4196, #4222, #4245, #4300, #4301, #4310, #4311, #4372, #4439, #4461, #4518, #4669, #4671, #4674 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4151 `CLEAR-G <- (ERECTED<=5, LENGTH<=70, RIVER<=1) [RHS<=0]` | #4169, #4286, #4352, #4356, #4401, #4478, #4519, #4520, #4521, #4522, #4538, #4540, #4542, #4618 | condizione ridondante × 14 |
| RHS=CLEAR-G, soglia 0 | #4440 `CLEAR-G <- (ERECTED<=9, LENGTH<=40, TYPE<=5) [RHS<=0]` | #4152, #4161, #4176, #4188, #4193, #4212, #4244, #4260, #4270, #4287, #4295, #4298, #4332, #4336, #4365, #4406, #4415, #4470, #4502, #4553, #4582, #4595, #4596, #4626, #4636, #4637, #4638, #4673, #4706, #4719 | condizione ridondante × 30 |
| RHS=CLEAR-G, soglia 0 | #4181 `CLEAR-G <- (ID<=1, LENGTH<=70, SPAN<=5, TYPE<=3) [RHS<=0]` | #4153, #4178, #4234, #4247, #4276, #4291, #4307, #4343, #4344, #4379, #4384, #4483, #4576, #4577, #4579, #4648, #4688, #4712 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4430 `CLEAR-G <- (LENGTH<=70, LOCATION<=9, REL-L<=0, TYPE<=4) [RHS<=0]` | #4155, #4157, #4173, #4202, #4238, #4274, #4395, #4397, #4422, #4526, #4545, #4592, #4619, #4656, #4657, #4680, #4683, #4697 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #4531 `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, RIVER<=9, T-OR-D<=9) [RHS<=0]` | #4162 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4322 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=9) [RHS<=0]` | #4163, #4677 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4224 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | #4165, #4177, #4182, #4211, #4240, #4325, #4378, #4398, #4399, #4635, #4641, #4642 | condizione ridondante × 12 |
| RHS=CLEAR-G, soglia 0 | #4284 `CLEAR-G <- (ID<=2, LENGTH<=20, MATERIAL<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #4170, #4383, #4417, #4491, #4558, #4700 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4466 `CLEAR-G <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #4171, #4351, #4480, #4609, #4654 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #4285 `CLEAR-G <- (ERECTED<=9, LANES<=0.9, LENGTH<=40, REL-L<=1) [RHS<=0]` | #4179, #4194, #4328, #4335, #4394, #4403, #4456, #4556, #4561, #4631, #4718 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4475 `CLEAR-G <- (ID<=1, LOCATION<=0, TYPE<=3) [RHS<=0]` | #4185, #4192, #4382, #4479, #4676 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #4569 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #4199, #4226, #4584, #4614 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #4645 `CLEAR-G <- (ERECTED<=9, LENGTH<=40, REL-L<=0) [RHS<=0]` | #4201, #4248, #4289, #4309, #4494, #4566, #4705 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #4227 `CLEAR-G <- (LENGTH<=30, MATERIAL<=4, RIVER<=1, TYPE<=5) [RHS<=0]` | #4203, #4273, #4275, #4396, #4682 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4387 `CLEAR-G <- (ID<=1, LENGTH<=70, LOCATION<=7, REL-L<=0) [RHS<=0]` | #4204, #4251, #4282, #4330, #4506, #4667 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4696 `CLEAR-G <- (LENGTH<=70, REL-L<=1, SPAN<=3, TYPE<=3) [RHS<=0]` | #4207, #4280, #4283, #4304, #4327, #4525, #4527, #4528, #4529 | condizione ridondante × 9 |
| RHS=CLEAR-G, soglia 0 | #4208 `CLEAR-G <- (LANES<=0.9, LENGTH<=40, MATERIAL<=4, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #4473, #4530, #4578, #4605, #4722 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #4370 `CLEAR-G <- (ERECTED<=7, LENGTH<=70, LOCATION<=3) [RHS<=0]` | #4221, #4354, #4355, #4371, #4459, #4460 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4263 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #4650, #4652 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4264 `CLEAR-G <- (LENGTH<=40, MATERIAL<=4, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #4320, #4501 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4411 `CLEAR-G <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #4278, #4290, #4308, #4314, #4388, #4426, #4438, #4443, #4454, #4476, #4515, #4517, #4552, #4587, #4624, #4695, #4702 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4299 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, RIVER<=9, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #4658, #4679 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4362 `CLEAR-G <- (LENGTH<=30, LOCATION<=9, MATERIAL<=2, T-OR-D<=9) [RHS<=0]` | #4323, #4326, #4511, #4532, #4536 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #4410 `CLEAR-G <- (LENGTH<=70, LOCATION<=1, REL-L<=0) [RHS<=0]` | #4331, #4429, #4452, #4550, #4571, #4633, #4663, #4675, #4720 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4493 `CLEAR-G <- (ERECTED<=9, LANES<=0.9, LENGTH<=40, TYPE<=6) [RHS<=0]` | #4360, #4392, #4447, #4537 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4363 `CLEAR-G <- (LENGTH<=70, LOCATION<=2, MATERIAL<=4, T-OR-D<=9) [RHS<=0]` | #4467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4364 `CLEAR-G <- (LENGTH<=30, LOCATION<=3, MATERIAL<=4, T-OR-D<=9) [RHS<=0]` | #4500, #4574 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4572 `CLEAR-G <- (LANES<=0.9, LENGTH<=20, LOCATION<=9, REL-L<=0) [RHS<=0]` | #4389, #4445, #4463, #4533, #4560, #4681 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #4672 `CLEAR-G <- (ERECTED<=9, LENGTH<=70, SPAN<=3, TYPE<=5) [RHS<=0]` | #4481, #4504, #4554, #4583, #4661 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #4507 `CLEAR-G <- (LANES<=0.9, LOCATION<=1, REL-L<=9, SPAN<=5, TYPE<=4) [RHS<=0]` | #4508, #4563, #4629, #4653, #4689 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #4534 `CLEAR-G <- (ID<=1, LENGTH<=70, MATERIAL<=4, RIVER<=1, T-OR-D<=9) [RHS<=0]` | #4708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4707 `CLEAR-G <- (ERECTED<=9, LENGTH<=30, REL-L<=9, TYPE<=6) [RHS<=0]` | #4539, #4617 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4620 `CLEAR-G <- (LENGTH<=20, REL-L<=0, RIVER<=9, TYPE<=7) [RHS<=0]` | #4643 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4949 `T-OR-D <- (LANES<=0.9, LENGTH<=50, RIVER<=9, TYPE<=5) [RHS<=0]` | #4725, #4774, #4775, #4776, #4789, #4879, #4916, #4917, #4984, #5045, #5069, #5097, #5098, #5099 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4726 `T-OR-D <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #4962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5008 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=9, REL-L<=0, TYPE<=4) [RHS<=0]` | #4728, #4834, #4974, #4997, #4998, #5121, #5122 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #4732 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #4736, #5092 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4741 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=4, PURPOSE<=6, REL-L<=9, TYPE<=5) [RHS<=0]` | #4839, #5014, #5113 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4742 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=9, PURPOSE<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #4992 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4743 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=7, PURPOSE<=6, REL-L<=9, TYPE<=4) [RHS<=0]` | #4756, #4840, #5114 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4913 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=1) [RHS<=0]` | #4745, #4762, #4767, #4772, #4779, #4780, #4810, #4847, #4849, #4851, #4892, #4937, #4943, #4950, #5063, #5173, #5174, #5175 | condizione ridondante × 18 |
| RHS=T-OR-D, soglia 0 | #4794 `T-OR-D <- (CLEAR-G<=9, ERECTED<=0, LANES<=0.9, LOCATION<=2) [RHS<=0]` | #4749, #4777, #4778, #4781, #4785, #4786, #4787, #4788, #4795, #4820, #4854, #4939, #4940, #4969, #4971, #5007, #5061, #5062, #5076, #5093, #5095, #5131, #5145, #5150, #5151, #5197 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=T-OR-D, soglia 0 | #4800 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=6, SPAN<=9) [RHS<=0]` | #4750, #4751, #4752, #4753, #4759, #4763, #4769, #4771, #4835, #4838, #4856, #4857, #4858, #4859, #4860, #4904, #4945, #4946, #4947, #5041, #5042, #5060, #5168 | condizione ridondante × 23 |
| RHS=T-OR-D, soglia 0 | #4757 `T-OR-D <- (ID<=1, LANES<=0.9, PURPOSE<=6, REL-L<=1, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=0]` | #5051 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4784 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #4764, #4773, #4871, #4909, #4910, #5112, #5124, #5193 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4935 `T-OR-D <- (CLEAR-G<=9, ID<=1, LENGTH<=10) [RHS<=0]` | #4765, #4826, #4897, #4958, #4959, #5015, #5067, #5109 | condizione ridondante × 8 |
| RHS=T-OR-D, soglia 0 | #4894 `T-OR-D <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=9) [RHS<=0]` | #4768 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4970 `T-OR-D <- (ERECTED<=2, LOCATION<=7, REL-L<=1, TYPE<=4) [RHS<=0]` | #4782, #5030, #5169, #5198 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #4790 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=0) [RHS<=0]` | #5158 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4862 `T-OR-D <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=9, TYPE<=4) [RHS<=0]` | #4797, #4885, #4898, #5139 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4948 `T-OR-D <- (LANES<=0.9, LENGTH<=90, RIVER<=1, TYPE<=5) [RHS<=0]` | #4806, #4833, #5001, #5029, #5053, #5054, #5082, #5195 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4814 `T-OR-D <- (ERECTED<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=0]` | #4817, #4836, #4837, #4883, #4888, #4905, #4906, #4990, #4991, #5028, #5085, #5106 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #5105 `T-OR-D <- (ERECTED<=3, LOCATION<=3, PURPOSE<=6, SPAN<=9, TYPE<=5) [RHS<=0]` | #4818, #4884, #4932, #5005, #5159 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #4825 `T-OR-D <- (ERECTED<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #4855, #4875, #4877, #4960, #5038, #5090, #5096, #5100, #5102, #5137, #5138, #5142, #5152 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #4911 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #4861, #5032 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5184 `T-OR-D <- (CLEAR-G<=9, LENGTH<=20, TYPE<=4) [RHS<=0]` | #4863, #5185 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4867 `T-OR-D <- (LANES<=0.9, LOCATION<=0, REL-L<=1, SPAN<=9) [RHS<=0]` | #4993, #5021 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4881 `T-OR-D <- (LENGTH<=0, TYPE<=4) [RHS<=0]` | #4872, #5163 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4873 `T-OR-D <- (ERECTED<=2, ID<=1, LANES<=0.9, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=0]` | #4972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5160 `T-OR-D <- (ERECTED<=1, ID<=1, LANES<=0.9, REL-L<=0, TYPE<=4) [RHS<=0]` | #4874 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4878 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=7, REL-L<=1, TYPE<=5) [RHS<=0]` | #4882, #5044, #5071 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4934 `T-OR-D <- (LANES<=0.9, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #4893, #4901, #4938, #4983, #5119, #5176 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #5027 `T-OR-D <- (LANES<=0.9, LENGTH<=50, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #4895, #5075 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5110 `T-OR-D <- (CLEAR-G<=9, ID<=2, LENGTH<=30, TYPE<=4) [RHS<=0]` | #4912 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4956 `T-OR-D <- (CLEAR-G<=9, LENGTH<=40, LOCATION<=2, SPAN<=5) [RHS<=0]` | #5171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4964 `T-OR-D <- (CLEAR-G<=9, ID<=1, LENGTH<=40, LOCATION<=9) [RHS<=0]` | #5066, #5104, #5186 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4976 `T-OR-D <- (CLEAR-G<=9, LENGTH<=30, SPAN<=5, TYPE<=5) [RHS<=0]` | #5148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4977 `T-OR-D <- (ERECTED<=2, ID<=1, LANES<=0.9, LOCATION<=9, SPAN<=9, TYPE<=4) [RHS<=0]` | #5072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4978 `T-OR-D <- (ERECTED<=6, ID<=1, LANES<=0.9, LOCATION<=9, SPAN<=5, TYPE<=4) [RHS<=0]` | #4979 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4980 `T-OR-D <- (ERECTED<=0, ID<=1, LANES<=0.9, TYPE<=4) [RHS<=0]` | #5037, #5130, #5143 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4999 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=2, SPAN<=5) [RHS<=0]` | #5165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5026 `T-OR-D <- (LANES<=0.9, LENGTH<=40, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #5149 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5094 `T-OR-D <- (ERECTED<=3, LOCATION<=7, SPAN<=5, TYPE<=4) [RHS<=0]` | #5031, #5183 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5048 `T-OR-D <- (ERECTED<=1, LANES<=0.9, SPAN<=5, TYPE<=4) [RHS<=0]` | #5141 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5055 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=3, SPAN<=5, TYPE<=6) [RHS<=0]` | #5083 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #5202 `MATERIAL <- (T-OR-D<=9) [RHS<=5]` | #5203, #5206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #5214 `MATERIAL <- (CLEAR-G<=9, ID<=1, LOCATION<=2) [RHS<=5]` | #5211 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #5218 `MATERIAL <- (ERECTED<=6, RIVER<=1) [RHS<=5]` | #5217 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5273 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #5229, #5238, #5402 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #5310 `MATERIAL <- (ERECTED<=4, LENGTH<=80, LOCATION<=9) [RHS<=3]` | #5232, #5249, #5250, #5251, #5253, #5262, #5283, #5303, #5318, #5323, #5329, #5344, #5352, #5364, #5368, #5387, #5399, #5410, #5416, #5450, #5453, #5454 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5304 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #5237, #5317, #5358, #5365, #5375, #5377, #5385, #5413 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 3 | #5311 `MATERIAL <- (ERECTED<=7, LENGTH<=80, LOCATION<=6) [RHS<=3]` | #5242, #5244, #5246, #5260, #5275, #5284, #5294, #5295, #5299, #5302, #5306, #5313, #5324, #5330, #5342, #5353, #5355, #5378, #5379, #5383, #5395, #5397, #5398, #5400, #5407, #5412, #5417, #5419, #5423, #5426, #5434, #5442, #5465, #5467, #5468 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5261 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #5247, #5314, #5331, #5333, #5372, #5394, #5396, #5401, #5425, #5430, #5463 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5266 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #5280, #5286, #5300, #5305, #5308, #5346, #5361, #5362, #5380, #5389, #5458, #5460 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=MATERIAL, soglia 3 | #5408 `MATERIAL <- (LANES<=0.9, LENGTH<=90, LOCATION<=9, PURPOSE<=6, REL-L<=0) [RHS<=3]` | #5287, #5373, #5381, #5411 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5289 `MATERIAL <- (LANES<=0.9, LENGTH<=90, LOCATION<=9, REL-L<=0, TYPE<=7) [RHS<=3]` | #5309, #5393 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5360 `MATERIAL <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6, REL-L<=9, TYPE<=7) [RHS<=3]` | #5296, #5363, #5390, #5409, #5441 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5321 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90) [RHS<=3]` | #5446 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5448 `MATERIAL <- (CLEAR-G<=9, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=3, TYPE<=7) [RHS<=3]` | #5370, #5449 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5388 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, PURPOSE<=6, RIVER<=9, SPAN<=3) [RHS<=3]` | #5440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5483 `MATERIAL <- (ERECTED<=1, LENGTH<=90, SPAN<=3) [RHS<=0]` | #5498, #5508, #5514, #5521, #5524, #5530, #5533, #5537, #5547, #5562, #5565, #5577, #5582, #5586, #5591, #5594, #5601, #5602, #5603, #5604, #5612, #5623, #5626, #5631, #5649, #5678, #5681, #5684, #5693, #5695, #5701, #5724, #5731, #5743, #5749, #5758, #5768, #5781, #5791, #5796, #5803, #5815, #5820, #5827, #5828, #5831, #5832, #5851, #5856, #5871, #5899, #5919, #5925, #5947, #5948, #5952, #5953, #5955, #5962, #5963, #5968, #5977, #5983, #5988, #5991, #5999, #6002, #6004, #6015, #6024, #6029, #6030, #6031 | condizione ridondante × 69; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #5720 `MATERIAL <- (ERECTED<=3, LENGTH<=80, LOCATION<=7) [RHS<=0]` | #5489, #5500, #5502, #5512, #5515, #5517, #5539, #5544, #5567, #5578, #5583, #5598, #5650, #5651, #5680, #5702, #5707, #5708, #5709, #5710, #5725, #5736, #5740, #5744, #5745, #5752, #5754, #5756, #5777, #5817, #5825, #5839, #5845, #5849, #5885, #5886, #5893, #5894, #5896, #5931, #5949, #5971, #5985, #5987, #5998, #6011, #6027 | condizione ridondante × 44; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #5699 `MATERIAL <- (CLEAR-G<=9, ERECTED<=4, LENGTH<=90, PURPOSE<=6) [RHS<=0]` | #5513, #5516, #5529, #5581, #5737, #5738, #5746, #5810, #5824, #5841, #5873, #5897, #5933, #5980, #5992, #6013, #6034 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5536 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=6, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #6033 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5627 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #5554, #5656, #5667, #5689, #5717, #5728, #5741, #5765, #5779, #5795, #5854, #5855, #5877, #5883, #5907, #5911, #5912, #5960, #5967, #5995 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=MATERIAL, soglia 0 | #5557 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5606, #5607, #5617, #5639, #5640, #5645, #5648, #5670, #5690, #5692, #5700, #5711, #5732, #5800, #5801, #5874, #5875, #5881, #5882, #5914, #5917, #5994, #6020, #6021 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5654 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, REL-L<=1, SPAN<=5) [RHS<=0]` | #5655, #5658, #5666, #5716, #5833, #5900 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #5688 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #5657, #5661, #5793, #5853, #5859, #5879, #5928, #5940, #6006 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6099 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #6041, #6044, #6045, #6061, #6062, #6063, #6100, #6135 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6042 `SPAN <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6121, #6190, #6206 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6075 `SPAN <- (ERECTED<=9, ID<=1, LENGTH<=90) [RHS<=6]` | #6052 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6054 `SPAN <- (LENGTH<=40, PURPOSE<=6, RIVER<=9) [RHS<=6]` | #6076, #6089, #6216 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6104 `SPAN <- (ERECTED<=1, LOCATION<=5, PURPOSE<=3, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6056, #6096, #6097, #6207 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #6058 `SPAN <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #6071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6059 `SPAN <- (ERECTED<=3, ID<=1, LANES<=0.9, MATERIAL<=2, PURPOSE<=6, REL-L<=9, RIVER<=9) [RHS<=6]` | #6152 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6221 `SPAN <- (ERECTED<=3, LENGTH<=90) [RHS<=6]` | #6060 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6073 `SPAN <- (ERECTED<=6, LANES<=0.9, LOCATION<=3, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6116, #6166 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6074 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=9) [RHS<=6]` | #6077, #6186, #6219 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #6078 `SPAN <- (ERECTED<=2, ID<=1, LANES<=0.9, PURPOSE<=6, REL-L<=9, RIVER<=9) [RHS<=6]` | #6165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6095 `SPAN <- (CLEAR-G<=9, LOCATION<=0, PURPOSE<=5, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6102 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6103 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6127 `SPAN <- (ID<=1, LOCATION<=3, MATERIAL<=2, PURPOSE<=3, REL-L<=0, RIVER<=9) [RHS<=6]` | #6109, #6153, #6154, #6184 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6132 `SPAN <- (ERECTED<=4, ID<=1, LANES<=0.9, PURPOSE<=6, RIVER<=9, T-OR-D<=9, TYPE<=5) [RHS<=6]` | #6189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6136 `SPAN <- (LENGTH<=20, LOCATION<=2) [RHS<=6]` | #6185, #6214 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6150 `SPAN <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=9) [RHS<=6]` | #6155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6158 `SPAN <- (LANES<=0.9, LOCATION<=0, MATERIAL<=2, T-OR-D<=9) [RHS<=6]` | #6160, #6192 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #6342 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=9, T-OR-D<=9) [RHS<=0]` | #6458, #6517 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6704 `REL-L <- (LANES<=0.9, LOCATION<=0, MATERIAL<=4) [RHS<=2]` | #6552, #6730 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6553 `REL-L <- (CLEAR-G<=9, LENGTH<=10, RIVER<=9) [RHS<=2]` | #6567 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6555 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6630 `REL-L <- (ERECTED<=9, ID<=1, SPAN<=5, TYPE<=4) [RHS<=2]` | #6556, #6557, #6582, #6596, #6732 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #6566 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #6568, #6699 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6570 `REL-L <- (ERECTED<=7, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6581, #6645, #6669, #6670, #6679, #6726, #6735, #6742, #6770 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6617 `REL-L <- (ERECTED<=9, SPAN<=5, TYPE<=4) [RHS<=2]` | #6574, #6591, #6724 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6659 `REL-L <- (LENGTH<=30, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6575, #6577, #6599, #6600, #6622, #6663, #6674, #6690 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6723 `REL-L <- (ERECTED<=9, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6585, #6592 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6588 `REL-L <- (ERECTED<=8, ID<=1, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6608, #6692 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6589 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=9, T-OR-D<=9, TYPE<=7) [RHS<=2]` | #6602, #6664, #6758 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6615 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=9, SPAN<=9) [RHS<=2]` | #6593, #6619, #6701, #6786 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6638 `REL-L <- (ERECTED<=2, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=2]` | #6594, #6609, #6706, #6764 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #6762 `REL-L <- (ERECTED<=9, LOCATION<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6595, #6737, #6794 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6625 `REL-L <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #6597 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6607 `REL-L <- (ERECTED<=2, LOCATION<=9, PURPOSE<=6, SPAN<=9) [RHS<=2]` | #6611, #6684, #6802 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #6655 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=7, T-OR-D<=9) [RHS<=2]` | #6616, #6795 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6631 `REL-L <- (CLEAR-G<=9, LENGTH<=70, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6634 `REL-L <- (CLEAR-G<=9, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #6635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6636 `REL-L <- (LANES<=0.9, LENGTH<=70, LOCATION<=9, MATERIAL<=4) [RHS<=2]` | #6751, #6759, #6768, #6769 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6713 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=9) [RHS<=2]` | #6648, #6649, #6702 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6653 `REL-L <- (ID<=1, LANES<=0.9, LOCATION<=3, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6651, #6752, #6776 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6788 `REL-L <- (CLEAR-G<=9, LENGTH<=70, RIVER<=9, TYPE<=5) [RHS<=2]` | #6654, #6673, #6739, #6771, #6806 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #6801 `REL-L <- (ERECTED<=2, LOCATION<=4, SPAN<=9) [RHS<=2]` | #6656 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6683 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #6667, #6693, #6780, #6781 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #6763 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=9, PURPOSE<=6, T-OR-D<=9) [RHS<=2]` | #6672 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6675 `REL-L <- (ERECTED<=8, ID<=1, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6691 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=9, SPAN<=9) [RHS<=2]` | #6799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6695 `REL-L <- (CLEAR-G<=9, LANES<=0.9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6712 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=2]` | #6775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6714 `REL-L <- (CLEAR-G<=9, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #6715, #6749, #6807 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6727 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6766 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=9) [RHS<=2]` | #6740, #6743, #6800 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6750 `REL-L <- (ERECTED<=9, LOCATION<=9, MATERIAL<=4, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6845 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=6, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #6828, #6833, #6834, #6835, #6836, #6837, #6856, #6889, #6909, #6920, #6933, #6942, #6952, #6971, #6988, #7004, #7049, #7098, #7105 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #6843 `REL-L <- (ERECTED<=9, ID<=1, LOCATION<=3, T-OR-D<=9, TYPE<=4) [RHS<=1]` | #6861, #6917, #6931, #6941, #6953, #6986, #7002, #7023, #7096, #7102 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #6844 `REL-L <- (ERECTED<=4, ID<=1, LOCATION<=4, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #6874, #6888, #6896, #6898, #6899, #6919, #6932, #6937, #6939, #6951, #6985, #7001, #7022, #7038, #7039, #7097, #7104 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6846 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=2, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #6910, #6972, #7070, #7086 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6863 `REL-L <- (CLEAR-G<=9, ERECTED<=9, ID<=1, PURPOSE<=5, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=1]` | #6857, #6858, #7061 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6859 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #6860, #6872, #6873, #6954, #6955 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7076 `REL-L <- (ERECTED<=5, ID<=1, PURPOSE<=5, RIVER<=9, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #6864, #7062, #7078 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7110 `REL-L <- (ERECTED<=9, LOCATION<=0) [RHS<=1]` | #6868 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #7099 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=7, SPAN<=5, TYPE<=5) [RHS<=1]` | #6897, #6918, #6926, #6934, #6938, #6970, #6987, #7003, #7025, #7065, #7135 | condizione ridondante × 11 |
| RHS=REL-L, soglia 1 | #7054 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=1, TYPE<=5) [RHS<=1]` | #6911, #7069, #7116 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #7095 `REL-L <- (ERECTED<=9, ID<=1, LOCATION<=3, SPAN<=9, TYPE<=4) [RHS<=1]` | #6944, #6984, #6998, #7007, #7101 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6956 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=1]` | #6973, #6997, #7005, #7068, #7100 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #7089 `REL-L <- (ERECTED<=9, LOCATION<=1, TYPE<=4) [RHS<=1]` | #7053 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7176 `REL-L <- (ERECTED<=9, LOCATION<=0, MATERIAL<=4) [RHS<=0]` | #7147, #7240, #7301, #7386, #7387, #7579, #7603, #7646 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #7155 `REL-L <- (ERECTED<=7, ID<=1, LANES<=0.9, LOCATION<=2, MATERIAL<=2, T-OR-D<=9) [RHS<=0]` | #7159, #7207, #7208, #7470, #7471 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7158 `REL-L <- (ERECTED<=7, ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=4, T-OR-D<=9) [RHS<=0]` | #7194, #7457, #7523, #7612 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #7210 `REL-L <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7211, #7226, #7227, #7312, #7313, #7505, #7506, #7542, #7567, #7568 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #7416 `REL-L <- (CLEAR-G<=9, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #7605 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7458 `REL-L <- (ERECTED<=9, ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=4, RIVER<=9, TYPE<=4) [RHS<=0]` | #7522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #7681 `TYPE <- (ERECTED<=6, LOCATION<=9) [RHS<=8]` | #7698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #7683 `TYPE <- (T-OR-D<=9) [RHS<=8]` | #7686, #7699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #7690 `TYPE <- (ERECTED<=9, ID<=2, LOCATION<=9) [RHS<=8]` | #7697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #7694 `TYPE <- (CLEAR-G<=9, ID<=1, LOCATION<=2) [RHS<=8]` | #7691 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7717 `TYPE <- (CLEAR-G<=9, LENGTH<=30, LOCATION<=8) [RHS<=7]` | #7724 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7722 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=9, SPAN<=3) [RHS<=7]` | #7723, #7750, #7751, #7756, #7766, #7791, #7794, #7796, #7798, #7799, #7809, #7898, #7900, #7908 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 7 |
| RHS=TYPE, soglia 7 | #7733 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=7]` | #7754, #7762, #7847, #7888, #7899 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7772 `TYPE <- (LOCATION<=0, REL-L<=0, SPAN<=5, T-OR-D<=9) [RHS<=7]` | #7879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7818 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=8, PURPOSE<=6) [RHS<=7]` | #7811 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8078 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=20, LOCATION<=9) [RHS<=6]` | #7911, #8037, #8070, #8098, #8175, #8193, #8202, #8207, #8212 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #7945 `TYPE <- (ID<=1, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #7934, #8027, #8145 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8224 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, REL-L<=1, RIVER<=1, T-OR-D<=9) [RHS<=5]` | #8275 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #8278 `TYPE <- (CLEAR-G<=9, ID<=1, LOCATION<=0, MATERIAL<=2, T-OR-D<=9) [RHS<=5]` | #8284, #8316, #8325 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8625 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=0, REL-L<=1, RIVER<=9) [RHS<=0]` | #8354, #8374, #8375, #8480, #8508, #8560, #8646, #8722, #8736, #8836, #8901, #8936 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=TYPE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 7680 | `TYPE <- (LANES<=0.9) [RHS<=8]` | 114 |
| 7699 | `TYPE <- (MATERIAL<=9) [RHS<=8]` | 206 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 65.88%; il minimo è 65.88%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 8961 a 7424 regole riduce il termine quadratico di circa **1.5 volte** ((8961/7424)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 7102 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_28_3/soglia_9/rfd_potate_bridges_28_3_soglia_9.csv`
