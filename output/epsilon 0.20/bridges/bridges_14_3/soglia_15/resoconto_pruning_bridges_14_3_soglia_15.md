# Potatura semantica delle RFD — bridges_14_3, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_bridges.csv`
- Dataset: `bridges_14_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18844 |
| RFD dopo il pruning | 16643 |
| RFD rimosse | 2201 |
| Riduzione | 11.7% |
| Gruppi (RHS, soglia RHS) | 61 |
| Cluster totali | 16643 |
| Cluster con più di una RFD | 188 |
| Cluster da una sola RFD | 16455 |
| RFD con donor set vuoto (non fuse) | 16379 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.28x |

## Lettura del risultato

La riduzione è 11.7% (2201 regole su 18844). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 188 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 4 regole; rappresentante scelta: #6841 `PURPOSE <- (ERECTED<=14, LOCATION<=15, SPAN<=15, TYPE<=5) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6794 | `PURPOSE <- (CLEAR-G<=15, ERECTED<=14, LOCATION<=15, SPAN<=15, TYPE<=5) [RHS<=7]` | 5 | 14 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 6841 | `PURPOSE <- (ERECTED<=14, LOCATION<=15, SPAN<=15, TYPE<=5) [RHS<=7]` | 4 | 14 | 0.0000 | 0.0000 | **rappresentante** |

La regola #6794 ha 5 attributi LHS contro 4 di #6841, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 7 regole; rappresentante scelta: #6747 `PURPOSE <- (ERECTED<=14, RIVER<=11, SPAN<=15, TYPE<=5) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6747 | `PURPOSE <- (ERECTED<=14, RIVER<=11, SPAN<=15, TYPE<=5) [RHS<=7]` | 4 | 7 | 0.2857 | 0.0000 | **rappresentante** |
| 6748 | `PURPOSE <- (ERECTED<=15, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=7]` | 4 | 6 | 0.7381 | 0.1429 | sbilanciata (somma distanze 0.7381 contro 0.2857) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #6747 ha la somma di distanze minima (0.2857). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #6748 (0.7381). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 15 | #3531 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, ID<=1, LENGTH<=120, REL-L<=0) [RHS<=15]` | #3403, #3490 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3405 `LOCATION <- (ERECTED<=5, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=15]` | #3410, #3411, #3413, #3416, #3424, #3425, #3428, #3431, #3432, #3436, #3437, #3438, #3439, #3440, #3441, #3442, #3443, #3444, #3448, #3454, #3468, #3469, #3470, #3471, #3472, #3474, #3475, #3478, #3481, #3482, #3487, #3489, #3491, #3498, #3500, #3505, #3507, #3508, #3509, #3510, #3513, #3514, #3518, #3520, #3521, #3522, #3528, #3529, #3533, #3535, #3537, #3542 | condizione ridondante × 48; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 15 | #3406 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1) [RHS<=15]` | #3445, #3452, #3453, #3467, #3483, #3501, #3519, #3523, #3524, #3541, #3543, #3544 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 15 | #3412 `LOCATION <- (LENGTH<=80, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=15]` | #3418, #3484 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3421 `LOCATION <- (ERECTED<=7, LANES<=1.5, RIVER<=1) [RHS<=15]` | #3426, #3466, #3494, #3502 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 15 | #3534 `LOCATION <- (ERECTED<=15, LANES<=1.5, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=15) [RHS<=15]` | #3536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3539 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=80, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=15]` | #3540 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3554 `LOCATION <- (ERECTED<=1, ID<=1, LENGTH<=150, TYPE<=5) [RHS<=14]` | #3548, #3552, #3555, #3559, #3560, #3562, #3563, #3564, #3566, #3567, #3572, #3574, #3579, #3583, #3585, #3588, #3591, #3594, #3598, #3600, #3601, #3602, #3604 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=LOCATION, soglia 14 | #3550 `LOCATION <- (ERECTED<=6, LANES<=1.5, RIVER<=1, SPAN<=5) [RHS<=14]` | #3586, #3593, #3607 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3551 `LOCATION <- (ERECTED<=8, LANES<=1.5, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=14]` | #3557, #3568 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3615 `LOCATION <- (ERECTED<=2, LANES<=1.5, RIVER<=1) [RHS<=13]` | #3610, #3612, #3625, #3631, #3633, #3637, #3639, #3642, #3660, #3661, #3662, #3669, #3670, #3677, #3684, #3685, #3692, #3699, #3705, #3713, #3717, #3723, #3724, #3727, #3731, #3733, #3734 | condizione ridondante × 27 |
| RHS=LOCATION, soglia 13 | #3667 `LOCATION <- (ERECTED<=5, LANES<=1.5, RIVER<=1, TYPE<=7) [RHS<=13]` | #3613, #3643, #3652, #3666, #3678 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 13 | #3624 `LOCATION <- (ERECTED<=7, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=13]` | #3614, #3634, #3681, #3687, #3719, #3720, #3732 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 13 | #3663 `LOCATION <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=120, REL-L<=0) [RHS<=13]` | #3616, #3618, #3619, #3632, #3640, #3641, #3644, #3664, #3672, #3673, #3674, #3697, #3701, #3707, #3709, #3726, #3729, #3730 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3738 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1, T-OR-D<=15) [RHS<=12]` | #3787, #3807, #3813, #3823, #3852, #3917, #3986, #4033 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 12 | #3868 `LOCATION <- (ERECTED<=3, LENGTH<=40, REL-L<=0) [RHS<=12]` | #3739, #3740, #3741, #3742, #3743, #3744, #3745, #3746, #3748, #3749, #3754, #3756, #3757, #3758, #3759, #3761, #3762, #3763, #3764, #3766, #3767, #3769, #3770, #3771, #3772, #3773, #3774, #3775, #3781, #3782, #3783, #3784, #3785, #3786, #3788, #3789, #3793, #3796, #3797, #3798, #3799, #3800, #3804, #3805, #3806, #3808, #3809, #3810, #3815, #3818, #3819, #3820, #3824, #3825, #3830, #3833, #3834, #3835, #3841, #3843, #3844, #3845, #3846, #3849, #3850, #3851, #3853, #3859, #3860, #3861, #3862, #3863, #3872, #3873, #3874, #3885, #3886, #3887, #3890, #3891, #3892, #3893, #3898, #3899, #3900, #3901, #3902, #3911, #3912, #3914, #3915, #3916, #3918, #3921, #3923, #3924, #3925, #3926, #3927, #3928, #3929, #3932, #3933, #3934, #3935, #3936, #3937, #3938, #3940, #3941, #3958, #3959, #3960, #3969, #3970, #3971, #3974, #3979, #3985, #3989, #3990, #3995, #3999, #4006, #4007, #4008, #4012, #4013, #4015, #4017, #4018, #4019, #4022, #4032, #4036, #4037, #4043, #4044, #4045, #4047, #4048, #4049, #4053, #4054, #4055, #4056, #4057, #4059, #4060 | condizione ridondante × 149 |
| RHS=LOCATION, soglia 12 | #3922 `LOCATION <- (ERECTED<=6, LANES<=1.5, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #3752, #3790, #3972 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #3842 `LOCATION <- (ID<=2, LENGTH<=70, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=12]` | #3896, #3897, #3998 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4110 `LOCATION <- (ERECTED<=7, LENGTH<=90, RIVER<=1, SPAN<=5) [RHS<=11]` | #4063, #4064, #4065, #4066, #4067, #4068, #4069, #4070, #4071, #4072, #4073, #4075, #4076, #4079, #4082, #4083, #4084, #4086, #4088, #4089, #4090, #4091, #4092, #4093, #4094, #4096, #4097, #4098, #4099, #4100, #4101, #4103, #4104, #4105, #4106, #4107, #4111, #4113, #4114, #4115, #4116, #4117, #4118, #4122, #4124, #4125, #4126, #4129, #4130, #4133, #4135, #4136, #4137, #4138, #4142, #4144, #4145, #4146, #4148, #4149, #4151, #4153, #4157, #4158, #4159, #4160, #4162, #4163, #4165, #4170, #4172, #4175, #4177, #4178, #4180, #4182, #4184, #4187, #4189, #4190, #4191, #4192, #4194, #4195, #4198, #4199, #4200, #4202, #4203, #4204, #4205, #4206 | condizione ridondante × 79; a parità di distanza, si tiene la prima nell'ordine del file × 13 |
| RHS=LOCATION, soglia 11 | #4109 `LOCATION <- (LANES<=1.5, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=11]` | #4141, #4169, #4173 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 11 | #4131 `LOCATION <- (ERECTED<=5, LANES<=1.5, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=11]` | #4132, #4134, #4150 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4196 `LOCATION <- (ERECTED<=7, LANES<=1.5, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=11]` | #4164, #4197 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #4242 `LOCATION <- (ERECTED<=1, LENGTH<=150, REL-L<=1, TYPE<=5) [RHS<=10]` | #4208, #4209, #4219, #4220, #4227, #4228, #4235, #4236, #4254, #4258, #4260, #4261 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 10 | #4252 `LOCATION <- (ERECTED<=5, LANES<=1.5, MATERIAL<=4, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=10]` | #4229, #4234, #4253 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 9 | #4275 `LOCATION <- (LANES<=1.5, LENGTH<=50, RIVER<=1) [RHS<=9]` | #4267, #4268, #4269, #4270, #4273, #4276, #4279, #4280, #4281, #4282, #4283, #4284, #4285, #4286, #4287, #4288, #4289, #4290, #4291 | condizione ridondante × 19 |
| RHS=LOCATION, soglia 8 | #4297 `LOCATION <- (LANES<=1.5, LENGTH<=50, RIVER<=1, T-OR-D<=15) [RHS<=8]` | #4292, #4293, #4298, #4307, #4308, #4312, #4315, #4317, #4319, #4320, #4321, #4323, #4325, #4326, #4329, #4334, #4345, #4347, #4353, #4354, #4356, #4361, #4363, #4364, #4365, #4366, #4367, #4383, #4384, #4387, #4392, #4396, #4397, #4405, #4410, #4412, #4413, #4415 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 7 | #4424 `LOCATION <- (LANES<=1.5, LENGTH<=40, RIVER<=1, T-OR-D<=15) [RHS<=7]` | #4422, #4423, #4427, #4436, #4441, #4442, #4443, #4444, #4445, #4451, #4452, #4457, #4458, #4466, #4467, #4468, #4469, #4470, #4471, #4472, #4473, #4477, #4478, #4485, #4490, #4493, #4494, #4495, #4496, #4497, #4504, #4508, #4513, #4514, #4515, #4520, #4521, #4530, #4541, #4542, #4543, #4547, #4551, #4552, #4553, #4554, #4555, #4556, #4559, #4560, #4562, #4569, #4570, #4571, #4579, #4580, #4587, #4588, #4589, #4590, #4591, #4596, #4605, #4606, #4608, #4613, #4614, #4619, #4620, #4621, #4622, #4625, #4641, #4642, #4643, #4644, #4645, #4652, #4653, #4654, #4655, #4656, #4657, #4658, #4659, #4660, #4665, #4675, #4684, #4685, #4686, #4687, #4693, #4702, #4703, #4707, #4708, #4713, #4724, #4726, #4728, #4729, #4730, #4735, #4737, #4739, #4740, #4743, #4747, #4749, #4762, #4769, #4772, #4773, #4786, #4788, #4794, #4798, #4799 | condizione ridondante × 109; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=LOCATION, soglia 7 | #4489 `LOCATION <- (LANES<=1.5, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | #4431, #4432, #4433, #4525, #4561, #4753, #4763, #4770, #4795 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 6 | #4982 `LOCATION <- (ERECTED<=2, LENGTH<=40, REL-L<=0) [RHS<=6]` | #4802, #4803, #4805, #4806, #4807, #4808, #4809, #4811, #4812, #4814, #4815, #4816, #4817, #4818, #4819, #4820, #4821, #4822, #4823, #4824, #4825, #4826, #4828, #4829, #4830, #4832, #4835, #4836, #4837, #4838, #4839, #4841, #4842, #4843, #4844, #4845, #4846, #4847, #4848, #4851, #4852, #4853, #4856, #4857, #4858, #4859, #4860, #4861, #4863, #4864, #4865, #4866, #4867, #4873, #4874, #4875, #4877, #4879, #4880, #4882, #4883, #4884, #4885, #4886, #4887, #4888, #4889, #4891, #4892, #4893, #4894, #4895, #4896, #4899, #4900, #4901, #4902, #4903, #4908, #4911, #4912, #4913, #4914, #4922, #4923, #4924, #4927, #4928, #4930, #4931, #4934, #4937, #4938, #4939, #4940, #4941, #4942, #4943, #4944, #4948, #4949, #4950, #4951, #4952, #4953, #4954, #4956, #4957, #4958, #4965, #4966, #4967, #4968, #4969, #4974, #4975, #4977, #4978, #4979, #4980, #4981, #4989, #4990, #4991, #4992, #4993, #4994, #4995, #4996, #4997, #4999, #5000, #5001, #5002, #5004, #5005, #5006, #5007, #5008, #5015, #5017, #5018, #5019, #5020, #5021, #5024, #5029, #5030, #5031, #5032, #5044, #5045, #5046, #5047, #5048, #5049, #5050, #5051, #5052, #5053, #5054, #5055, #5057, #5059, #5060, #5065, #5066, #5067, #5068, #5069, #5070, #5071, #5078, #5079, #5080, #5081, #5082, #5083, #5084, #5085, #5086, #5087, #5088, #5089, #5090, #5092, #5093, #5094, #5095, #5096, #5097, #5098, #5099, #5100, #5101, #5102, #5103, #5105, #5106, #5107, #5108, #5114, #5122, #5123, #5124, #5125, #5126, #5127, #5128, #5129, #5130, #5131, #5132, #5134, #5135, #5136, #5137, #5138, #5139, #5140, #5141, #5147, #5148, #5149, #5151, #5152, #5153, #5157, #5158, #5159, #5160, #5161, #5163, #5164, #5165, #5166, #5167, #5168, #5169, #5170, #5171, #5173, #5174, #5175, #5176, #5177, #5178, #5186, #5190, #5192, #5193, #5194, #5195, #5197, #5198, #5199, #5200, #5201, #5202, #5203, #5204, #5205, #5206, #5207, #5208, #5209, #5217, #5218, #5219, #5220, #5221, #5222, #5223, #5224, #5225, #5226, #5229, #5230, #5231, #5232, #5234, #5235, #5236, #5237, #5248, #5250, #5251, #5252, #5253, #5255, #5256, #5257, #5258, #5259, #5260, #5261, #5262, #5263, #5264, #5265, #5266, #5267, #5268, #5269, #5270, #5271, #5272, #5273, #5279, #5281, #5282, #5285, #5286, #5287 | condizione ridondante × 314 |
| RHS=ERECTED, soglia 15 | #6397 `ERECTED <- (ID<=1, LENGTH<=0, PURPOSE<=6, TYPE<=7) [RHS<=15]` | #6376, #6377, #6410, #6413, #6415, #6419, #6420, #6422, #6427, #6436, #6437, #6438, #6440, #6442, #6443, #6445, #6446, #6448, #6457, #6459, #6463, #6465, #6472, #6477, #6488, #6492, #6493, #6495, #6496, #6497, #6498, #6499, #6503, #6506, #6509, #6510, #6512, #6517, #6518, #6519, #6520, #6521, #6541, #6542, #6543, #6545, #6549, #6551, #6556, #6557, #6558, #6559, #6564, #6565, #6568, #6576, #6581, #6583, #6587, #6595, #6608, #6612, #6617, #6621, #6622, #6628, #6629, #6630, #6631, #6636, #6642, #6643, #6645, #6648, #6655, #6662, #6665, #6666, #6678 | condizione ridondante × 71; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=ERECTED, soglia 15 | #6604 `ERECTED <- (CLEAR-G<=15, ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, REL-L<=0, SPAN<=5) [RHS<=15]` | #6378, #6667, #6674 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=ERECTED, soglia 15 | #6386 `ERECTED <- (ID<=1, LENGTH<=20, LOCATION<=4, REL-L<=0) [RHS<=15]` | #6379, #6389, #6414, #6424, #6428, #6430, #6461, #6462, #6474, #6476, #6561, #6573, #6574, #6579, #6580, #6584, #6586, #6603, #6606, #6607, #6646, #6647, #6654, #6663, #6664, #6673 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=ERECTED, soglia 15 | #6412 `ERECTED <- (LENGTH<=40, LOCATION<=1, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=15]` | #6380, #6383, #6384, #6392, #6396, #6401, #6423, #6425, #6426, #6435, #6456, #6473, #6482, #6502, #6507, #6523, #6536, #6569, #6575, #6594, #6596, #6598, #6600, #6615, #6632, #6633, #6634, #6635, #6638, #6639, #6640, #6641, #6657, #6658 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=ERECTED, soglia 15 | #6528 `ERECTED <- (ID<=1, LENGTH<=0, SPAN<=3) [RHS<=15]` | #6387, #6394, #6402, #6421, #6458, #6481, #6489, #6490, #6500, #6533, #6539, #6548, #6578, #6588, #6589, #6592, #6601, #6651, #6669, #6671, #6672, #6677 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=ERECTED, soglia 15 | #6660 `ERECTED <- (ID<=1, LENGTH<=20, LOCATION<=1) [RHS<=15]` | #6388, #6407, #6429, #6431, #6432, #6433, #6460, #6508, #6516, #6560, #6571, #6585, #6593, #6602, #6605, #6611, #6652, #6653 | condizione ridondante × 18 |
| RHS=ERECTED, soglia 15 | #6400 `ERECTED <- (CLEAR-G<=15, ID<=1, LENGTH<=150, LOCATION<=0, SPAN<=5, T-OR-D<=15) [RHS<=15]` | #6403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=ERECTED, soglia 15 | #6670 `ERECTED <- (ID<=1, LENGTH<=40, LOCATION<=1, SPAN<=5) [RHS<=15]` | #6454, #6491, #6538, #6547 | condizione ridondante × 4 |
| RHS=ERECTED, soglia 15 | #6534 `ERECTED <- (LANES<=1.5, LENGTH<=40, LOCATION<=1, SPAN<=5, TYPE<=7) [RHS<=15]` | #6540, #6555, #6591, #6616, #6656, #6659, #6676 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 8 | #6682 `PURPOSE <- (T-OR-D<=15) [RHS<=8]` | #6681, #6683, #6686, #6687, #6688, #6690, #6691 | sbilanciata × 7 |
| RHS=PURPOSE, soglia 7 | #6915 `PURPOSE <- (ERECTED<=6, RIVER<=11, SPAN<=3) [RHS<=7]` | #6693, #6746, #6835, #6896 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #6732 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #6694, #6704, #6749, #6777, #6785, #6792, #6827, #6834, #6856, #6867, #6880, #6914 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #6701 `PURPOSE <- (ERECTED<=0, ID<=1) [RHS<=7]` | #6919 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6787 `PURPOSE <- (ERECTED<=4, LOCATION<=15, MATERIAL<=2, T-OR-D<=15) [RHS<=7]` | #6703, #6755, #6757, #6764, #6765, #6799 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6902 `PURPOSE <- (ERECTED<=6, LOCATION<=15, SPAN<=3) [RHS<=7]` | #6705, #6779, #6816, #6840 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #6707 `PURPOSE <- (CLEAR-G<=15, ERECTED<=3, LOCATION<=15, SPAN<=15) [RHS<=7]` | #6731, #6760, #6845, #6864, #6918 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6747 `PURPOSE <- (ERECTED<=14, RIVER<=11, SPAN<=15, TYPE<=5) [RHS<=7]` | #6718, #6720, #6748, #6795, #6837, #6838 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #6726 `PURPOSE <- (ERECTED<=2, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #6782, #6848 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6852 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=4) [RHS<=7]` | #6728, #6789, #6805, #6806, #6810, #6812, #6849, #6906 | condizione ridondante × 8 |
| RHS=PURPOSE, soglia 7 | #6759 `PURPOSE <- (ERECTED<=4, LOCATION<=15, T-OR-D<=15, TYPE<=5) [RHS<=7]` | #6859 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6807 `PURPOSE <- (ERECTED<=6, ID<=1, RIVER<=11, SPAN<=3) [RHS<=7]` | #6766, #6872 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6901 `PURPOSE <- (ERECTED<=4, LOCATION<=13, SPAN<=5) [RHS<=7]` | #6774, #6873, #6875 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6783 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #6813 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6854 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #6784, #6826, #6836, #6885 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #6832 `PURPOSE <- (CLEAR-G<=15, ERECTED<=2, LOCATION<=15) [RHS<=7]` | #6790, #6811, #6853, #6881 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6842 `PURPOSE <- (ERECTED<=15, LOCATION<=2, SPAN<=15, TYPE<=5) [RHS<=7]` | #6793 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6841 `PURPOSE <- (ERECTED<=14, LOCATION<=15, SPAN<=15, TYPE<=5) [RHS<=7]` | #6794, #6892, #6894 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6798 `PURPOSE <- (ERECTED<=6, LOCATION<=15, MATERIAL<=4, SPAN<=5) [RHS<=7]` | #6801 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 0 | #8056 `LENGTH <- (ERECTED<=15, LOCATION<=0, MATERIAL<=2, PURPOSE<=6, T-OR-D<=15) [RHS<=0]` | #8057, #8071, #8084, #8097, #8120, #8136 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 1 | #8236 `LANES <- (ERECTED<=15, LENGTH<=20, RIVER<=11, T-OR-D<=15, TYPE<=7) [RHS<=1]` | #8419, #8524, #8649 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 1 | #8241 `LANES <- (ERECTED<=11, LENGTH<=20, SPAN<=5) [RHS<=1]` | #8252, #8293, #8410, #8489, #8493, #8494, #8586, #8627, #8706, #8762 | condizione ridondante × 10 |
| RHS=LANES, soglia 1 | #8481 `LANES <- (ERECTED<=7, ID<=1, LENGTH<=100, MATERIAL<=4, SPAN<=5) [RHS<=1]` | #8259, #8411, #8699, #8702 | condizione ridondante × 4 |
| RHS=LANES, soglia 1 | #8465 `LANES <- (ERECTED<=13, LENGTH<=80, LOCATION<=4, RIVER<=13, TYPE<=6) [RHS<=1]` | #8263, #8270, #8424, #8434, #8435, #8466, #8634, #8667, #8700, #8764 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8665 `LANES <- (CLEAR-G<=15, ERECTED<=5, LOCATION<=1, REL-L<=0, SPAN<=15, T-OR-D<=15) [RHS<=1]` | #8273, #8274, #8560, #8607, #8625, #8645, #8676, #8705, #8715 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 1 | #8730 `LANES <- (ERECTED<=13, LOCATION<=0, T-OR-D<=15) [RHS<=1]` | #8278, #8545, #8605, #8614, #8619 | condizione ridondante × 5 |
| RHS=LANES, soglia 1 | #8701 `LANES <- (ID<=1, LENGTH<=0, SPAN<=3) [RHS<=1]` | #8294, #8380, #8381, #8383, #8454, #8509, #8511, #8517, #8563, #8661, #8674, #8709, #8742 | condizione ridondante × 13 |
| RHS=LANES, soglia 1 | #8304 `LANES <- (ERECTED<=9, LENGTH<=150, LOCATION<=13, MATERIAL<=4, REL-L<=1, SPAN<=5) [RHS<=1]` | #8315, #8387, #8417, #8418, #8471, #8472, #8520, #8526, #8531, #8629, #8647, #8711, #8713, #8725, #8768, #8770 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 7 |
| RHS=LANES, soglia 1 | #8306 `LANES <- (ERECTED<=6, ID<=1, LOCATION<=0) [RHS<=1]` | #8431, #8477, #8727, #8758, #8759 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8318 `LANES <- (CLEAR-G<=15, ERECTED<=9, LENGTH<=70, LOCATION<=6) [RHS<=1]` | #8536, #8603, #8638, #8639 | condizione ridondante × 4 |
| RHS=LANES, soglia 1 | #8320 `LANES <- (CLEAR-G<=15, ERECTED<=4, LENGTH<=70, LOCATION<=10) [RHS<=1]` | #8440, #8726 | condizione ridondante × 2 |
| RHS=LANES, soglia 1 | #8323 `LANES <- (CLEAR-G<=15, ERECTED<=5, LENGTH<=30, LOCATION<=15) [RHS<=1]` | #8644, #8724 | condizione ridondante × 2 |
| RHS=LANES, soglia 1 | #8388 `LANES <- (CLEAR-G<=15, ERECTED<=13, LENGTH<=140, LOCATION<=6, SPAN<=5) [RHS<=1]` | #8389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8488 `LANES <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=0, SPAN<=5) [RHS<=1]` | #8613 | condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #8544 `LANES <- (ID<=1, LENGTH<=0, REL-L<=0) [RHS<=1]` | #8618, #8662, #8707, #8716 | condizione ridondante × 4 |
| RHS=LANES, soglia 1 | #8643 `LANES <- (CLEAR-G<=15, ERECTED<=13, LENGTH<=70, LOCATION<=11, MATERIAL<=4, REL-L<=1) [RHS<=1]` | #8659, #8723 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 1 | #8664 `LANES <- (CLEAR-G<=15, ERECTED<=15, LOCATION<=1, REL-L<=0, SPAN<=5, T-OR-D<=15) [RHS<=1]` | #8677 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #9729 `LANES <- (CLEAR-G<=15, ERECTED<=3, LOCATION<=1, REL-L<=0, TYPE<=4) [RHS<=0]` | #8784, #8918, #8963, #8996, #9040, #9135, #9183, #9231, #9233, #9300, #9449, #9607, #9648, #9683, #9716, #9723, #9762, #9861, #9862, #9930, #9931, #9983, #9984, #9988, #10013, #10056, #10170, #10180, #10202, #10213, #10260, #10274, #10316, #10325, #10326, #10373, #10387, #10388, #10431 | condizione ridondante × 39 |
| RHS=LANES, soglia 0 | #8789 `LANES <- (ERECTED<=6, LENGTH<=20, SPAN<=5) [RHS<=0]` | #8852, #8853, #8855, #8856, #8999, #9009, #9010, #9139, #9279, #9514, #9526, #9621, #9622, #9755, #9757, #9758, #9759, #9864, #9994, #10024, #10230, #10262, #10397, #10399 | condizione ridondante × 24 |
| RHS=LANES, soglia 0 | #8790 `LANES <- (ERECTED<=0, LENGTH<=150, SPAN<=3) [RHS<=0]` | #8791, #8898, #9008, #9041, #9044, #9057, #9281, #9285, #9352, #9432, #9493, #9509, #9510, #9525, #9589, #9603, #9605, #9624, #9625, #9756, #9866, #9880, #9893, #9918, #9919, #9937, #9968, #10049, #10050, #10051, #10073, #10116, #10120, #10331, #10366, #10367, #10393 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #9250 `LANES <- (ERECTED<=15, LENGTH<=40, LOCATION<=6, PURPOSE<=6) [RHS<=0]` | #8797, #8806, #8818, #8820, #8835, #8837, #8858, #8859, #8860, #8874, #8880, #8906, #8926, #8933, #8935, #8938, #8948, #9083, #9084, #9086, #9147, #9180, #9181, #9185, #9191, #9207, #9208, #9209, #9219, #9221, #9222, #9223, #9224, #9226, #9338, #9341, #9357, #9387, #9388, #9409, #9441, #9451, #9453, #9455, #9456, #9461, #9489, #9490, #9511, #9565, #9567, #9574, #9613, #9614, #9655, #9657, #9666, #9753, #9754, #9821, #9826, #9827, #9897, #9943, #9947, #9952, #9954, #9956, #9960, #9963, #9964, #9965, #9966, #10004, #10005, #10006, #10019, #10074, #10093, #10095, #10096, #10125, #10131, #10165, #10166, #10187, #10243, #10296, #10298, #10299, #10301, #10304, #10305, #10306, #10425, #10426, #10451 | condizione ridondante × 97 |
| RHS=LANES, soglia 0 | #9916 `LANES <- (ERECTED<=1, LENGTH<=150, RIVER<=11, SPAN<=5) [RHS<=0]` | #8802, #9029, #9035, #9152, #9266, #9268, #9283, #9315, #9317, #9318, #9319, #9320, #9386, #9423, #9471, #9528, #9540, #9627, #9638, #9640, #9658, #9659, #9678, #9711, #9712, #9986, #9987, #9996, #9997, #10052, #10066, #10204, #10205, #10208, #10269, #10271, #10272, #10273, #10286, #10338, #10437, #10438, #10440, #10452 | condizione ridondante × 44 |
| RHS=LANES, soglia 0 | #9056 `LANES <- (ID<=1, LENGTH<=0, TYPE<=5) [RHS<=0]` | #8809, #8857, #8944, #8956, #8977, #9018, #9215, #9284, #9287, #9288, #9299, #9536, #9553, #9601, #9699, #9738, #9739, #9745, #9808, #9812, #9978, #9979, #10085, #10112, #10119, #10129, #10161, #10172, #10173, #10191 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #9689 `LANES <- (CLEAR-G<=15, ERECTED<=9, LENGTH<=90, LOCATION<=6, TYPE<=5) [RHS<=0]` | #8810, #8867, #8868, #8884, #8885, #9393, #9394, #9395, #9396, #9398, #9472, #9545, #9667, #9668, #9669, #9670, #9690, #9691, #9692, #9765, #9766, #9767, #9768, #9776, #9777, #9778, #9793, #9842, #9883, #9884, #9922, #10069, #10070, #10071, #10289, #10411, #10413 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LANES, soglia 0 | #10416 `LANES <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=0]` | #8825, #8826, #8968, #9014, #9015, #9397, #9399, #9764, #9769, #9775, #9974, #10020, #10021, #10068, #10146, #10283 | condizione ridondante × 16 |
| RHS=LANES, soglia 0 | #8854 `LANES <- (ERECTED<=3, LENGTH<=150, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #9033, #9039, #9229, #9280, #9325, #9404, #9448, #9538, #9649, #9901, #9971, #10032, #10053 | condizione ridondante × 13 |
| RHS=LANES, soglia 0 | #8920 `LANES <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #9031, #9474 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #9019 `LANES <- (CLEAR-G<=15, ERECTED<=1, ID<=1, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=0]` | #9433, #9662, #9663, #9779, #10012, #10080 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #9051 `LANES <- (CLEAR-G<=15, ERECTED<=1, LOCATION<=15, MATERIAL<=4, REL-L<=1, SPAN<=5, T-OR-D<=15, TYPE<=7) [RHS<=0]` | #9914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #9077 `LANES <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=30, LOCATION<=15) [RHS<=0]` | #9078, #9408, #9597 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #9161 `LANES <- (ERECTED<=15, LENGTH<=20, MATERIAL<=2, RIVER<=11, T-OR-D<=15) [RHS<=0]` | #9162, #9197, #9685, #10091, #10229 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #10423 `LANES <- (ERECTED<=13, LOCATION<=0, PURPOSE<=7, T-OR-D<=15) [RHS<=0]` | #9227, #9334, #9473, #9746, #9898, #10424 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #9256 `LANES <- (LENGTH<=0, PURPOSE<=6, SPAN<=3, TYPE<=6) [RHS<=0]` | #9343, #9450 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #9623 `LANES <- (ERECTED<=15, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #9369, #10231 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #9608 `LANES <- (CLEAR-G<=15, ERECTED<=13, LOCATION<=1, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #9647, #9684, #9804, #9863, #9932, #9989, #10212, #10323, #10327, #10389, #10390, #10391, #10432 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #9803 `LANES <- (CLEAR-G<=15, ERECTED<=1, LOCATION<=15, MATERIAL<=4, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #9896, #10433 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #10462 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #10479, #10485, #10486, #10495, #10541, #10552, #10554, #10685, #10791, #10800, #10803, #10843, #10844, #10854, #10930, #11073, #11074, #11125, #11190 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=CLEAR-G, soglia 0 | #10641 `CLEAR-G <- (LENGTH<=70, LOCATION<=2, MATERIAL<=4, T-OR-D<=15) [RHS<=0]` | #10478, #10540, #10642, #10684, #10801, #10846, #10885, #10888, #11070, #11124, #11192 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #10802 `CLEAR-G <- (LENGTH<=50, LOCATION<=15, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #10480, #10487, #10504, #10686, #10809, #11191 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #10483 `CLEAR-G <- (LANES<=1.5, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #10553, #10613, #10614, #10652, #10768, #10819, #10845, #10931, #10932, #10979, #10995, #11000, #11011, #11055, #11072, #11163, #11165 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #10569 `CLEAR-G <- (LENGTH<=40, MATERIAL<=4, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=0]` | #10606, #10732, #10877 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10572 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #10570, #10600, #10619, #10629, #10771, #10808, #10927, #10945, #10987, #11014, #11018, #11024, #11043, #11129, #11145, #11180, #11222 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10591 `CLEAR-G <- (ID<=2, LENGTH<=20, MATERIAL<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #10770, #10936, #11064, #11156, #11215 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10640 `CLEAR-G <- (LENGTH<=30, LOCATION<=15, MATERIAL<=2, T-OR-D<=15) [RHS<=0]` | #10739 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #11097 `CLEAR-G <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #10731 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10750 `CLEAR-G <- (LANES<=1.5, LENGTH<=40, MATERIAL<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #10950, #11101, #11166 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #11096 `CLEAR-G <- (LENGTH<=70, LOCATION<=15, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #10815, #10860, #11110, #11177, #11223 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #11755 `T-OR-D <- (CLEAR-G<=15, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #11994 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11777 `T-OR-D <- (CLEAR-G<=15, ID<=1, LENGTH<=40, REL-L<=1, RIVER<=15) [RHS<=0]` | #11835 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #12040 `MATERIAL <- (ERECTED<=6, RIVER<=1) [RHS<=5]` | #12021 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #12027 `MATERIAL <- (ERECTED<=3) [RHS<=5]` | #12022 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #12024 `MATERIAL <- (T-OR-D<=15) [RHS<=5]` | #12025, #12028 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #12030 `MATERIAL <- (ID<=1, LOCATION<=3, REL-L<=0) [RHS<=5]` | #12038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #12031 `MATERIAL <- (ID<=2, LOCATION<=2, REL-L<=0) [RHS<=5]` | #12039 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12041 `MATERIAL <- (CLEAR-G<=15, ID<=2, LENGTH<=110, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #12273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12313 `MATERIAL <- (ERECTED<=2, ID<=1, LOCATION<=1, REL-L<=0) [RHS<=3]` | #12046, #12084, #12118, #12451, #12464, #12498, #12499, #12500, #12581, #12582, #12583 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12374 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, SPAN<=5) [RHS<=3]` | #12047, #12307, #12471 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12056 `MATERIAL <- (LENGTH<=130, PURPOSE<=6, REL-L<=0, RIVER<=11, SPAN<=5, T-OR-D<=15) [RHS<=3]` | #12218, #12512, #12514 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #12075 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #12067, #12184, #12240, #12293, #12298, #12538, #12569, #12570 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12076 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, REL-L<=0) [RHS<=3]` | #12114, #12115, #12145, #12146, #12181, #12204, #12252, #12282, #12417, #12449, #12501, #12502, #12503, #12504, #12505, #12534, #12537, #12585, #12586 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #12587 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=8) [RHS<=3]` | #12082, #12096, #12097, #12098, #12201, #12219, #12220, #12230, #12242, #12243, #12268, #12269, #12270, #12274, #12312, #12314, #12315, #12323, #12432, #12433, #12434, #12447, #12457, #12539 | condizione ridondante × 24 |
| RHS=MATERIAL, soglia 3 | #12099 `MATERIAL <- (CLEAR-G<=15, LENGTH<=30, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #12489 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12107 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, LOCATION<=13, PURPOSE<=6, REL-L<=15, SPAN<=5) [RHS<=3]` | #12253 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12152 `MATERIAL <- (ERECTED<=13, LENGTH<=30, PURPOSE<=6) [RHS<=3]` | #12108, #12217, #12234, #12235, #12236, #12453, #12462, #12463, #12566, #12567, #12568 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #12238 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, PURPOSE<=6, RIVER<=11, SPAN<=3) [RHS<=3]` | #12111, #12239, #12422, #12423 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12200 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #12140, #12199, #12255, #12513 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #12147 `MATERIAL <- (ERECTED<=15, LOCATION<=1, PURPOSE<=6, TYPE<=15) [RHS<=3]` | #12485, #12592 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12319 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, RIVER<=11, T-OR-D<=15) [RHS<=3]` | #12371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12359 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #12389 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12361 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=8, PURPOSE<=6, REL-L<=15) [RHS<=3]` | #12594 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12460 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=120) [RHS<=3]` | #12540 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13416 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, TYPE<=4) [RHS<=0]` | #12604, #12651, #12652, #12656, #12660, #12669, #12679, #12736, #12737, #12738, #12739, #12740, #12744, #12745, #12750, #12751, #12759, #12762, #12763, #12777, #12786, #12827, #12828, #12829, #12831, #12846, #12859, #12924, #12925, #12948, #12949, #12950, #12953, #12968, #12969, #12970, #12971, #12973, #12975, #12993, #12994, #12995, #12996, #13003, #13017, #13024, #13050, #13052, #13055, #13065, #13066, #13082, #13083, #13084, #13103, #13104, #13106, #13121, #13141, #13142, #13221, #13227, #13243, #13245, #13246, #13248, #13249, #13271, #13284, #13302, #13303, #13305, #13334, #13335, #13336, #13344, #13345, #13347, #13372, #13373, #13374, #13387, #13409, #13410, #13418, #13422, #13429, #13466, #13467 | condizione ridondante × 89 |
| RHS=MATERIAL, soglia 0 | #12713 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #12622, #12623, #12699, #12772, #12926, #12931, #13028, #13146, #13147, #13173, #13174, #13188, #13189, #13190, #13220, #13297, #13298, #13352, #13367, #13439, #13470, #13471, #13481 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12653 `MATERIAL <- (LENGTH<=80, PURPOSE<=6, REL-L<=0, RIVER<=11, SPAN<=5, T-OR-D<=15) [RHS<=0]` | #12788, #12789, #12791, #12947, #13386, #13388, #13417 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13134 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #12671, #12672, #12673, #13149, #13150, #13192, #13273, #13317, #13431, #13432, #13437 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #13185 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #12697, #12760, #12766, #12790, #12817, #12998, #13010, #13356, #13389, #13456, #13457, #13458 | condizione ridondante × 12 |
| RHS=MATERIAL, soglia 0 | #12833 `MATERIAL <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=0]` | #12768, #12880, #12941, #12943, #12945, #13112, #13145, #13179, #13232, #13233, #13287, #13452 | condizione ridondante × 12 |
| RHS=MATERIAL, soglia 0 | #12818 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=14, PURPOSE<=6, RIVER<=11, TYPE<=5) [RHS<=0]` | #12997, #13237 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=MATERIAL, soglia 0 | #12830 `MATERIAL <- (ERECTED<=15, LOCATION<=1, PURPOSE<=6, TYPE<=7) [RHS<=0]` | #13187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12920 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #13064 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12923 `MATERIAL <- (CLEAR-G<=15, LENGTH<=130, PURPOSE<=6, RIVER<=11, TYPE<=5) [RHS<=0]` | #13161 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13058 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #12978, #12980, #12989, #13011, #13228 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #13415 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=130, TYPE<=5) [RHS<=0]` | #13120 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13490 `SPAN <- (ERECTED<=15, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=15) [RHS<=6]` | #13541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13509 `SPAN <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #13529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13553 `SPAN <- (CLEAR-G<=15, LOCATION<=0, PURPOSE<=5, T-OR-D<=15, TYPE<=7) [RHS<=6]` | #13610 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13571 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=15) [RHS<=6]` | #13695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13573 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=13, T-OR-D<=15) [RHS<=6]` | #13655, #13687 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #13734 `SPAN <- (ERECTED<=13, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=15) [RHS<=0]` | #13809, #13853, #13997 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #14205 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #14435, #14446 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14206 `REL-L <- (CLEAR-G<=15, LENGTH<=10, RIVER<=11) [RHS<=2]` | #14226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14211 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14287 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14212, #14244, #14386, #14395, #14550 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14224 `REL-L <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #14227, #14403, #14419, #14420 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14225 `REL-L <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=12) [RHS<=2]` | #14416 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14228 `REL-L <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=70, RIVER<=11) [RHS<=2]` | #14359, #14360, #14393 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #14426 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=15) [RHS<=2]` | #14235, #14263, #14264, #14348, #14394, #14407, #14412, #14504, #14525, #14528, #14529, #14530 | condizione ridondante × 12 |
| RHS=REL-L, soglia 2 | #14246 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=2]` | #14415, #14417 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14454 `REL-L <- (ERECTED<=8, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14248 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14345 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=7, T-OR-D<=15) [RHS<=2]` | #14251, #14293, #14406 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14533 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=13, SPAN<=15) [RHS<=2]` | #14252, #14258, #14517 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14324 `REL-L <- (ERECTED<=2, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=2]` | #14255, #14411 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14259 `REL-L <- (ERECTED<=15, LOCATION<=2, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14261 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14260 `REL-L <- (ERECTED<=8, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14484 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14418 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=110, LOCATION<=13) [RHS<=2]` | #14262, #14347, #14516, #14551 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14307 `REL-L <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #14265, #14480 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14292 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=11, SPAN<=15) [RHS<=2]` | #14272, #14297, #14356 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14455 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #14277, #14278, #14298, #14326, #14396, #14499, #14513, #14552 | condizione ridondante × 8 |
| RHS=REL-L, soglia 2 | #14283 `REL-L <- (ERECTED<=14, LOCATION<=3, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14284, #14541 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14314 `REL-L <- (CLEAR-G<=15, LENGTH<=70, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14317 `REL-L <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #14318 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14427 `REL-L <- (CLEAR-G<=15, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #14349, #14428, #14481, #14559 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14371 `REL-L <- (ERECTED<=8, ID<=1, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14357 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14432 `REL-L <- (ERECTED<=15, RIVER<=11, SPAN<=15, TYPE<=4) [RHS<=2]` | #14362 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14382 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=150, RIVER<=11, SPAN<=5) [RHS<=2]` | #14448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14399 `REL-L <- (CLEAR-G<=15, LANES<=1.5, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14404 `REL-L <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=6, SPAN<=5) [RHS<=2]` | #14463, #14511, #14558 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14441 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, RIVER<=11) [RHS<=2]` | #14545, #14546 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14498 `REL-L <- (ERECTED<=15, LOCATION<=15, SPAN<=15, TYPE<=4) [RHS<=2]` | #14489 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14891 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, SPAN<=5) [RHS<=1]` | #14572, #14775, #15022 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #14674 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #14573, #14618, #14619, #14666, #14667, #14685, #14745, #14867, #15008, #15124 | condizione ridondante × 10 |
| RHS=REL-L, soglia 1 | #14604 `REL-L <- (ERECTED<=10, ID<=1, LOCATION<=15, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=1]` | #14606, #15009, #15010, #15054, #15055, #15056, #15057 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #15073 `REL-L <- (ERECTED<=11, LOCATION<=1, TYPE<=4) [RHS<=1]` | #14612, #14623, #14647, #14686, #14824, #14969, #15060, #15090 | condizione ridondante × 8 |
| RHS=REL-L, soglia 1 | #14620 `REL-L <- (ERECTED<=15, ID<=1, LOCATION<=3, T-OR-D<=15, TYPE<=4) [RHS<=1]` | #14624, #14809, #14813, #15081, #15091 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #14653 `REL-L <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #14654, #14655, #14676, #14677, #14814, #14815, #15102 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #15241 `REL-L <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #15168, #15219, #15242, #15267, #15268, #15359, #15361, #15362, #15596, #15597, #15598, #15653, #15654, #15698, #16121, #16165, #16166, #16198 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #15483 `REL-L <- (ERECTED<=0, ID<=1, PURPOSE<=6, SPAN<=15, TYPE<=4) [RHS<=0]` | #15280, #15431, #15540, #15635, #15694, #15702, #15936, #15942, #15991, #16037, #16045, #16174 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #15374 `REL-L <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=20, LOCATION<=1) [RHS<=0]` | #15376, #16031, #16162, #16163 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15485 `REL-L <- (ERECTED<=15, ID<=1, LOCATION<=2, MATERIAL<=4, RIVER<=13, SPAN<=15, TYPE<=4) [RHS<=0]` | #15486 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #16226 `TYPE <- (CLEAR-G<=15, ID<=1, LOCATION<=2) [RHS<=8]` | #16223 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 6686 | `PURPOSE <- (SPAN<=15) [RHS<=8]` | 91 |
| 6689 | `PURPOSE <- (LOCATION<=15) [RHS<=8]` | 73 |

Copertura: Cov(A→B) = 66.29%, Cov(B→A) = 100.00%; il minimo è 66.29%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18844 a 16643 regole riduce il termine quadratico di circa **1.3 volte** ((18844/16643)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 16379 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_14_3/soglia_15/rfd_potate_bridges_14_3_soglia_15.csv`
