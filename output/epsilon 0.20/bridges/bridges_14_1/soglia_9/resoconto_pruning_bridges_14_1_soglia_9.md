# Potatura semantica delle RFD — bridges_14_1, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_bridges.csv`
- Dataset: `bridges_14_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 8961 |
| RFD dopo il pruning | 7724 |
| RFD rimosse | 1237 |
| Riduzione | 13.8% |
| Gruppi (RHS, soglia RHS) | 47 |
| Cluster totali | 7724 |
| Cluster con più di una RFD | 153 |
| Cluster da una sola RFD | 7571 |
| RFD con donor set vuoto (non fuse) | 7493 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.35x |

## Lettura del risultato

La riduzione è 13.8% (1237 regole su 8961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 153 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=SPAN, soglia RHS=6. Cluster di 3 regole; rappresentante scelta: #6217 `SPAN <- (LENGTH<=90, LOCATION<=3, PURPOSE<=6) [RHS<=6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6088 | `SPAN <- (ID<=3, LENGTH<=90, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | 4 | 8 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 6217 | `SPAN <- (LENGTH<=90, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | 3 | 8 | 0.0000 | 0.0000 | **rappresentante** |

La regola #6088 ha 4 attributi LHS contro 3 di #6217, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Nessun cluster con estremi numerici tra regole a parità di dimensionalità: non c'è un esempio del Criterio 2.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LENGTH, soglia 80 | #3180 `LENGTH <- (ERECTED<=0, LANES<=0.9, LOCATION<=4, PURPOSE<=6, SPAN<=5) [RHS<=80]` | #3148 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 30 | #3209 `LENGTH <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=4, PURPOSE<=6, SPAN<=5) [RHS<=30]` | #3210 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 20 | #3277 `LENGTH <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=9) [RHS<=20]` | #3216, #3263, #3264 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #3432 `LANES <- (CLEAR-G<=9, ERECTED<=1, LOCATION<=9, MATERIAL<=4, REL-L<=0, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #3719, #3890, #3892, #3962 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3448 `LANES <- (ERECTED<=6, LENGTH<=20, SPAN<=5) [RHS<=0]` | #3435, #3436, #3437, #3439, #3450, #3451, #3452, #3456, #3457, #3458, #3461, #3465, #3469, #3478, #3479, #3481, #3484, #3485, #3486, #3491, #3492, #3493, #3500, #3501, #3502, #3512, #3527, #3528, #3533, #3534, #3535, #3541, #3543, #3551, #3552, #3553, #3555, #3557, #3563, #3564, #3565, #3570, #3584, #3586, #3589, #3591, #3592, #3593, #3594, #3595, #3599, #3602, #3604, #3608, #3609, #3610, #3611, #3616, #3617, #3621, #3622, #3624, #3629, #3630, #3631, #3634, #3636, #3637, #3638, #3640, #3650, #3651, #3653, #3654, #3655, #3669, #3670, #3685, #3688, #3689, #3690, #3691, #3693, #3694, #3695, #3696, #3699, #3704, #3705, #3706, #3707, #3708, #3709, #3710, #3715, #3731, #3734, #3737, #3738, #3739, #3740, #3741, #3742, #3743, #3744, #3758, #3759, #3760, #3761, #3762, #3763, #3764, #3765, #3766, #3767, #3769, #3784, #3793, #3794, #3797, #3798, #3799, #3800, #3802, #3803, #3807, #3809, #3816, #3819, #3820, #3821, #3822, #3823, #3824, #3825, #3826, #3830, #3831, #3844, #3845, #3851, #3852, #3853, #3854, #3856, #3858, #3859, #3862, #3863, #3864, #3865, #3866, #3879, #3880, #3881, #3884, #3885, #3886, #3887, #3895, #3896, #3908, #3913, #3914, #3917, #3922, #3924, #3931, #3932, #3934, #3935, #3936, #3943, #3944, #3957, #3964, #3965, #3966, #3977, #3978, #3981, #3983, #3985, #3989, #3990, #3996, #4014, #4016, #4025, #4026, #4029, #4031, #4032, #4036, #4054, #4055, #4056, #4057, #4058, #4060, #4065, #4066, #4067, #4068, #4075, #4076, #4077, #4078, #4086, #4090, #4102, #4109, #4110, #4111, #4117, #4118, #4119, #4120 | condizione ridondante × 215; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #3647 `LANES <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #3444, #3523, #3524, #3537, #3546, #3576, #3754, #3788, #3810, #3829, #3928, #4084 | condizione ridondante × 12 |
| RHS=LANES, soglia 0 | #3454 `LANES <- (CLEAR-G<=9, ID<=1, LENGTH<=70, LOCATION<=4, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #3515, #3516, #3633, #3645 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3470 `LANES <- (CLEAR-G<=9, ERECTED<=5, LENGTH<=90, LOCATION<=9, TYPE<=4) [RHS<=0]` | #3471, #3472, #3504, #3505, #3549, #3550, #3970, #4073, #4074 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #3542 `LANES <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=90, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #3912 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3544 `LANES <- (CLEAR-G<=9, ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=1, SPAN<=9, T-OR-D<=9) [RHS<=0]` | #3597 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3585 `LANES <- (ERECTED<=1, ID<=1, LENGTH<=90, TYPE<=5) [RHS<=0]` | #3547, #3560, #3643, #3644, #3667, #3804, #4088, #4095 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3658 `LANES <- (ERECTED<=5, LENGTH<=90, PURPOSE<=6, REL-L<=0, SPAN<=9, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #3975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3701 `LANES <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=70, LOCATION<=9) [RHS<=0]` | #3927, #4091 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #4724 `CLEAR-G <- (ERECTED<=9, LENGTH<=0) [RHS<=0]` | #4122, #4143, #4144, #4154, #4172, #4187, #4196, #4198, #4212, #4235, #4284, #4312, #4439, #4527, #4647, #4674, #4706 | condizione ridondante × 17 |
| RHS=CLEAR-G, soglia 0 | #4149 `CLEAR-G <- (ERECTED<=7, LENGTH<=50, RIVER<=1) [RHS<=0]` | #4123, #4131, #4134, #4150, #4151, #4152, #4153, #4161, #4166, #4167, #4168, #4171, #4177, #4178, #4205, #4213, #4224, #4244, #4245, #4247, #4260, #4286, #4300, #4301, #4305, #4325, #4339, #4340, #4341, #4342, #4351, #4352, #4354, #4356, #4360, #4368, #4371, #4372, #4378, #4379, #4380, #4384, #4392, #4401, #4402, #4415, #4447, #4459, #4461, #4462, #4466, #4472, #4480, #4487, #4489, #4510, #4518, #4520, #4521, #4522, #4534, #4537, #4538, #4562, #4576, #4577, #4579, #4595, #4596, #4598, #4600, #4608, #4609, #4610, #4615, #4616, #4617, #4618, #4622, #4654, #4669, #4688, #4712, #4713, #4714, #4722 | condizione ridondante × 81; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #4197 `CLEAR-G <- (ERECTED<=3, ID<=1, LANES<=0.9, LOCATION<=1) [RHS<=0]` | #4135, #4145, #4266, #4374, #4464, #4468, #4547, #4580, #4594, #4597, #4601 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #4249 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #4174, #4186, #4190, #4209, #4270, #4271, #4277, #4294, #4295, #4297, #4313, #4336, #4358, #4365, #4391, #4434, #4435, #4441, #4502, #4504, #4543, #4546, #4554, #4555, #4575, #4581, #4583, #4602, #4611, #4621, #4636, #4637, #4644, #4661, #4692, #4693 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #4438 `CLEAR-G <- (ERECTED<=3, LENGTH<=70, TYPE<=5) [RHS<=0]` | #4181, #4204, #4208, #4248, #4278, #4280, #4281, #4282, #4283, #4290, #4304, #4314, #4315, #4327, #4440, #4448, #4465, #4470, #4478, #4481, #4493, #4494, #4528, #4529, #4530, #4587, #4650, #4652, #4671, #4672, #4673, #4696 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4646 `CLEAR-G <- (ERECTED<=9, LENGTH<=10, REL-L<=1) [RHS<=0]` | #4207, #4285, #4525, #4651, #4695, #4707 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #4263 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #4264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #4299 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, RIVER<=9, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #4679, #4680 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4317 `CLEAR-G <- (LANES<=0.9, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #4331, #4675 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #4323 `CLEAR-G <- (LENGTH<=40, MATERIAL<=4, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=0]` | #4320, #4321, #4375 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4934 `T-OR-D <- (LANES<=0.9, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #4725, #4762, #4768, #4774, #4776, #4780, #4789, #4833, #4878, #4879, #4880, #4882, #4893, #4901, #4916, #4917, #4938, #4943, #4948, #4949, #4959, #4983, #4984, #5001, #5027, #5045, #5053, #5066, #5069, #5071, #5073, #5081, #5097, #5098, #5099, #5104, #5129, #5175, #5176, #5186, #5194 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=T-OR-D, soglia 0 | #4755 `T-OR-D <- (ERECTED<=3, LANES<=0.9, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #4757, #4797, #4862, #4883, #4884, #4898, #4963, #5004, #5028, #5051, #5139, #5183 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4818 `T-OR-D <- (CLEAR-G<=9, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #5159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4871 `T-OR-D <- (ERECTED<=9, LANES<=0.9, LENGTH<=90, REL-L<=1) [RHS<=0]` | #5024 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5068 `T-OR-D <- (LANES<=0.9, LENGTH<=90, REL-L<=1, TYPE<=4) [RHS<=0]` | #4895, #5044 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 5 | #5202 `MATERIAL <- (T-OR-D<=9) [RHS<=5]` | #5203, #5206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #5208 `MATERIAL <- (ID<=1, LOCATION<=3, REL-L<=0) [RHS<=5]` | #5209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #5210 `MATERIAL <- (ERECTED<=9, ID<=2, LOCATION<=9) [RHS<=5]` | #5217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5222 `MATERIAL <- (CLEAR-G<=9, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #5233, #5259, #5278, #5328, #5354, #5369, #5370, #5447, #5448, #5449 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5223 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=1) [RHS<=3]` | #5229, #5236, #5238, #5239, #5243, #5246, #5266, #5273, #5281, #5286, #5308, #5330, #5361, #5362, #5385, #5389, #5394, #5395, #5397, #5405, #5406, #5460, #5466, #5467 | condizione ridondante × 24 |
| RHS=MATERIAL, soglia 3 | #5224 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=8) [RHS<=3]` | #5335 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5230 `MATERIAL <- (LENGTH<=20, RIVER<=9, SPAN<=3, T-OR-D<=9, TYPE<=7) [RHS<=3]` | #5363, #5390, #5435 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5234 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=3]` | #5276, #5287, #5304, #5344, #5384, #5409, #5414 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5289 `MATERIAL <- (LANES<=0.9, LENGTH<=90, LOCATION<=9, REL-L<=0, TYPE<=7) [RHS<=3]` | #5235, #5242, #5280, #5300, #5305, #5309, #5346, #5372, #5373, #5374, #5381, #5401, #5408, #5411, #5425, #5430, #5444, #5458 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=MATERIAL, soglia 3 | #5333 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=6, SPAN<=3) [RHS<=3]` | #5247, #5279, #5290, #5319, #5365, #5402, #5412, #5451 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 3 | #5322 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=30) [RHS<=3]` | #5248, #5420 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5298 `MATERIAL <- (ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0) [RHS<=3]` | #5263, #5293, #5347, #5371, #5437 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #5282 `MATERIAL <- (CLEAR-G<=9, LENGTH<=30, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #5360, #5440 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5334 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=2, SPAN<=5) [RHS<=3]` | #5375, #5396, #5410, #5432, #5446 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5429 `MATERIAL <- (CLEAR-G<=9, LENGTH<=30, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #5441 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5527 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=1, TYPE<=5) [RHS<=0]` | #5478, #5507, #5532, #5535, #5536, #5572, #5573, #5622, #5662, #5677, #5686, #5712, #5729, #5730, #5731, #5749, #5776, #5848, #5860, #5861, #5920, #5922, #5959, #5975, #6007 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5481 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #5596, #5696, #5812, #5973 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5482 `MATERIAL <- (ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #5523, #5531, #5534, #5575, #5685, #5704, #5705, #5767, #5935, #5936, #5939 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5490 `MATERIAL <- (CLEAR-G<=9, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #5522, #5597, #5613, #5786, #5787, #5842, #5865, #6009, #6010 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5774 `MATERIAL <- (LENGTH<=20, RIVER<=9, SPAN<=3, TYPE<=4) [RHS<=0]` | #5494, #5495, #5511, #5835, #5924, #5966, #5984 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5617 `MATERIAL <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5525, #5562, #5606, #5607, #5639, #5640, #5645, #5648, #5666, #5667, #5670, #5700, #5711, #5715, #5716, #5717, #5732, #5765, #5793, #5795, #5800, #5801, #5853, #5854, #5855, #5857, #5879, #5881, #5882, #5883, #5911, #5912, #5913, #5923, #5928, #5940, #5960, #5967, #5977, #6003, #6005, #6006, #6020, #6021 | condizione ridondante × 44 |
| RHS=MATERIAL, soglia 0 | #5557 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5654, #5688, #5823, #5900, #5994, #5995, #5996 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #5576 `MATERIAL <- (ID<=1, LENGTH<=90, LOCATION<=9, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #5612, #5669, #5706, #5768, #6033 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 0 | #6032 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, TYPE<=5) [RHS<=0]` | #5642, #5643, #5993 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #5822 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, REL-L<=9, TYPE<=5) [RHS<=0]` | #5830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #6025 `MATERIAL <- (LENGTH<=20, REL-L<=9, SPAN<=3, TYPE<=3) [RHS<=0]` | #5863, #5902 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5907 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #5869, #5917, #5978, #6028 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5908 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, TYPE<=5) [RHS<=0]` | #5951 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6082 `SPAN <- (ERECTED<=0, RIVER<=9) [RHS<=6]` | #6049, #6156 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6051 `SPAN <- (ID<=1, LENGTH<=50, PURPOSE<=6) [RHS<=6]` | #6162, #6174 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6218 `SPAN <- (LENGTH<=20, PURPOSE<=6) [RHS<=6]` | #6054 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6150 `SPAN <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=9) [RHS<=6]` | #6056, #6096, #6097, #6104, #6155, #6207 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6058 `SPAN <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #6071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6072 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=7, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6145 `SPAN <- (ERECTED<=6, LANES<=0.9, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #6073 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6076 `SPAN <- (LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=6]` | #6089, #6216 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6112 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=6]` | #6081, #6084, #6129, #6170 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #6087 `SPAN <- (ID<=1, LENGTH<=90, LOCATION<=9, PURPOSE<=6) [RHS<=6]` | #6151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6217 `SPAN <- (LENGTH<=90, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #6088, #6120 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6095 `SPAN <- (CLEAR-G<=9, LOCATION<=0, PURPOSE<=5, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6148 `SPAN <- (ERECTED<=9, LANES<=0.9, LOCATION<=1, PURPOSE<=6, TYPE<=7) [RHS<=6]` | #6101, #6166, #6201 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6102 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6103 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6185 `SPAN <- (LENGTH<=90, LOCATION<=2, RIVER<=9) [RHS<=6]` | #6214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 4 | #6226 `SPAN <- (ERECTED<=1, ID<=1, LENGTH<=70) [RHS<=4]` | #6225 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #6270 `SPAN <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=1, PURPOSE<=7) [RHS<=0]` | #6343, #6469 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #6310 `SPAN <- (ERECTED<=9, LENGTH<=90, LOCATION<=1, TYPE<=5) [RHS<=0]` | #6276, #6370, #6403 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6286 `SPAN <- (ID<=1, LOCATION<=0, PURPOSE<=7, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #6312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6347 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=1, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #6287, #6362, #6477 | condizione ridondante × 3 |
| RHS=SPAN, soglia 0 | #6300 `SPAN <- (ERECTED<=2, ID<=1, LENGTH<=90, TYPE<=5) [RHS<=0]` | #6288, #6415, #6419, #6534 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #6397 `SPAN <- (ERECTED<=9, LANES<=0.9, LENGTH<=90, LOCATION<=1) [RHS<=0]` | #6316, #6319, #6322, #6427, #6494 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6479 `SPAN <- (ERECTED<=2, LANES<=0.9, LENGTH<=90) [RHS<=0]` | #6323, #6334 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #6342 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=9, T-OR-D<=9) [RHS<=0]` | #6458, #6517 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #6344 `SPAN <- (CLEAR-G<=9, ERECTED<=0, LENGTH<=90) [RHS<=0]` | #6527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6389 `SPAN <- (ID<=1, LOCATION<=0, MATERIAL<=2, PURPOSE<=5) [RHS<=0]` | #6540, #6541, #6542 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #6552 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #6719, #6730 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6554 `REL-L <- (LENGTH<=60, LOCATION<=9, MATERIAL<=4, TYPE<=6) [RHS<=2]` | #6636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6555 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6556 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6582 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6562 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #6558, #6570, #6572, #6573, #6575, #6581, #6642, #6658, #6669, #6678, #6679, #6680, #6726, #6732, #6735, #6746, #6752, #6756, #6757, #6770, #6792, #6810 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=REL-L, soglia 2 | #6559 `REL-L <- (ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6598, #6779 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6561 `REL-L <- (LENGTH<=30, LOCATION<=9, TYPE<=5) [RHS<=2]` | #6632, #6647, #6661, #6694, #6716, #6804 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #6563 `REL-L <- (LENGTH<=40, LOCATION<=9, TYPE<=4) [RHS<=2]` | #6608, #6660, #6671, #6731, #6812 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6566 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #6568, #6699 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6569 `REL-L <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6666 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6578 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6576, #6637 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6713 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=9) [RHS<=2]` | #6577, #6648, #6649, #6702 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #6681 `REL-L <- (ERECTED<=9, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #6580, #6603, #6709 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6601 `REL-L <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #6584, #6629, #6693, #6722 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6630 `REL-L <- (ERECTED<=9, ID<=1, SPAN<=5, TYPE<=4) [RHS<=2]` | #6585 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6595 `REL-L <- (ERECTED<=8, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6588, #6589, #6593, #6616, #6754, #6762, #6776, #6786, #6795 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6736 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #6592, #6594, #6607, #6609, #6611, #6618, #6638, #6639, #6640, #6665, #6684, #6772, #6777, #6802 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6625 `REL-L <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #6597 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6599 `REL-L <- (LENGTH<=20, PURPOSE<=7, RIVER<=9, T-OR-D<=9, TYPE<=7) [RHS<=2]` | #6600, #6662 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6602 `REL-L <- (ERECTED<=7, ID<=1, RIVER<=9, SPAN<=9, TYPE<=7) [RHS<=2]` | #6619, #6664 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6606 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=5) [RHS<=2]` | #6620 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6705 `REL-L <- (LANES<=0.9, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #6612, #6688, #6721, #6811 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6814 `REL-L <- (ERECTED<=2, LENGTH<=60) [RHS<=2]` | #6614, #6670, #6696, #6710, #6729, #6742, #6747, #6758, #6796 | condizione ridondante × 9 |
| RHS=REL-L, soglia 2 | #6631 `REL-L <- (CLEAR-G<=9, LENGTH<=70, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6650 `REL-L <- (LENGTH<=90, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #6633 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6634 `REL-L <- (CLEAR-G<=9, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #6635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6700 `REL-L <- (LANES<=0.9, LENGTH<=30, RIVER<=9, TYPE<=7) [RHS<=2]` | #6643, #6644, #6759 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6645 `REL-L <- (ID<=1, LENGTH<=90, LOCATION<=9, MATERIAL<=4) [RHS<=2]` | #6738 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6655 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=7, T-OR-D<=9) [RHS<=2]` | #6656, #6701, #6750 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6723 `REL-L <- (ERECTED<=9, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6668, #6675, #6737 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6813 `REL-L <- (ERECTED<=0, LENGTH<=70) [RHS<=2]` | #6682, #6728, #6789 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6691 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=9, SPAN<=9) [RHS<=2]` | #6799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6692 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=9, PURPOSE<=6, SPAN<=9) [RHS<=2]` | #6724, #6763 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6695 `REL-L <- (CLEAR-G<=9, LANES<=0.9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6697 `REL-L <- (CLEAR-G<=9, LENGTH<=20, SPAN<=5, T-OR-D<=9, TYPE<=7) [RHS<=2]` | #6773 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6706 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=2]` | #6745 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6714 `REL-L <- (CLEAR-G<=9, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #6715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6717 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6718, #6733, #6797 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6778 `REL-L <- (ERECTED<=0, LOCATION<=4) [RHS<=2]` | #6740, #6743, #6766, #6767, #6800, #6801 | condizione ridondante × 6 |
| RHS=REL-L, soglia 2 | #6749 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, TYPE<=7) [RHS<=2]` | #6807 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6751 `REL-L <- (LENGTH<=70, LOCATION<=9, MATERIAL<=4, RIVER<=9) [RHS<=2]` | #6768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6760 `REL-L <- (ID<=2, LENGTH<=30, PURPOSE<=6, RIVER<=9) [RHS<=2]` | #6780 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6806 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6771 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6808 `REL-L <- (LENGTH<=30, LOCATION<=9, PURPOSE<=6) [RHS<=2]` | #6781 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #6818 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #6927, #7067 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #7111 `REL-L <- (ERECTED<=0, LOCATION<=1) [RHS<=1]` | #6819, #6830, #6832, #6833, #6834, #6835, #6836, #6837, #6843, #6844, #6846, #6847, #6853, #6862, #6867, #6871, #6896, #6897, #6898, #6899, #6912, #6913, #6921, #6922, #6928, #6931, #6932, #6933, #6934, #6941, #6950, #6951, #6953, #6957, #6964, #6981, #6983, #6984, #6987, #6991, #7009, #7010, #7011, #7022, #7024, #7032, #7038, #7039, #7052, #7053, #7054, #7076, #7077, #7078, #7081, #7088, #7089, #7093, #7095, #7096, #7097, #7103, #7104, #7105, #7106, #7113, #7116 | condizione ridondante × 67 |
| RHS=REL-L, soglia 1 | #6885 `REL-L <- (ERECTED<=9, ID<=1, LENGTH<=90, TYPE<=4) [RHS<=1]` | #6827, #6852, #6874, #6887, #6890, #6891, #6893, #6894, #6895, #6906, #6907, #6908, #6917, #6919, #6944, #6945, #6973, #6974, #6975, #6976, #6998, #7003, #7005, #7030, #7031, #7034, #7035, #7036, #7043, #7068, #7074, #7075, #7079, #7082, #7083, #7084, #7094, #7107, #7108, #7120, #7121, #7140 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 15 |
| RHS=REL-L, soglia 1 | #6915 `REL-L <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #6840 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #7040 `REL-L <- (CLEAR-G<=9, ERECTED<=0, RIVER<=1, TYPE<=4) [RHS<=1]` | #6845, #6861, #6916, #6949, #6952, #6956, #6967, #6985, #6986, #6988, #7098, #7099, #7100, #7101, #7102, #7114 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6848 `REL-L <- (CLEAR-G<=9, LENGTH<=10, LOCATION<=9, TYPE<=5) [RHS<=1]` | #6935, #6989, #7092, #7117, #7131 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #7087 `REL-L <- (ERECTED<=0, LOCATION<=3, TYPE<=6) [RHS<=1]` | #6854, #7058, #7080, #7115, #7134 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6859 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #6860, #6872, #6873, #6954, #6955 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6863 `REL-L <- (CLEAR-G<=9, ERECTED<=9, ID<=1, PURPOSE<=5, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=1]` | #6864, #7044, #7045 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #6877 `REL-L <- (ERECTED<=0, LANES<=0.9, PURPOSE<=6, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #7047, #7130 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6882 `REL-L <- (ERECTED<=1, ID<=1, LENGTH<=60, TYPE<=6) [RHS<=1]` | #6909, #6918, #6920, #6971, #6997, #7002, #7004, #7007, #7033, #7119 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7023 `REL-L <- (ERECTED<=9, ID<=1, PURPOSE<=6, RIVER<=9, SPAN<=5, TYPE<=4) [RHS<=1]` | #6942, #7025 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6969 `REL-L <- (ERECTED<=0, LANES<=0.9, LOCATION<=2) [RHS<=1]` | #6962, #7055 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #6995 `REL-L <- (ERECTED<=0, LENGTH<=70, TYPE<=6) [RHS<=1]` | #7000, #7018 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7604 `REL-L <- (ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #7145, #7165, #7177, #7178, #7179, #7184, #7223, #7310, #7322, #7324, #7360, #7368, #7369, #7373, #7374, #7375, #7414, #7417, #7418, #7419, #7428, #7429, #7448, #7449, #7452, #7500, #7501, #7502, #7531, #7541, #7550, #7570, #7571, #7583, #7584, #7588, #7594, #7595, #7596, #7597, #7598, #7599, #7600, #7625, #7626, #7631, #7632, #7633, #7634, #7657, #7658 | condizione ridondante × 51 |
| RHS=REL-L, soglia 0 | #7336 `REL-L <- (ERECTED<=0, LANES<=0.9, LOCATION<=2, MATERIAL<=4) [RHS<=0]` | #7157, #7192, #7401, #7661, #7665 | condizione ridondante × 5 |
| RHS=REL-L, soglia 0 | #7185 `REL-L <- (ERECTED<=0, LOCATION<=3, MATERIAL<=4, TYPE<=6) [RHS<=0]` | #7466, #7503, #7504, #7530, #7551 | condizione ridondante × 5 |
| RHS=REL-L, soglia 0 | #7238 `REL-L <- (ERECTED<=1, ID<=1, LENGTH<=60, TYPE<=5) [RHS<=0]` | #7187, #7204, #7205, #7218, #7219, #7220, #7224, #7230, #7231, #7232, #7236, #7239, #7241, #7242, #7243, #7247, #7248, #7251, #7252, #7255, #7258, #7259, #7269, #7286, #7332, #7344, #7345, #7361, #7363, #7364, #7388, #7393, #7394, #7436, #7486, #7488, #7490, #7491, #7514, #7525, #7526, #7527, #7528, #7552, #7553, #7554, #7555, #7578, #7580, #7581, #7601, #7613, #7617, #7618, #7642, #7643, #7644, #7647, #7648, #7649, #7650, #7679 | condizione ridondante × 47; a parità di distanza, si tiene la prima nell'ordine del file × 15 |
| RHS=REL-L, soglia 0 | #7210 `REL-L <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7211, #7226, #7227, #7312, #7313, #7567, #7568 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #7262 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=10, LOCATION<=9, TYPE<=5) [RHS<=0]` | #7213, #7244, #7311, #7330, #7331, #7422, #7544, #7566, #7666, #7667 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=REL-L, soglia 0 | #7214 `REL-L <- (ERECTED<=9, LENGTH<=30, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7367 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7221 `REL-L <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LANES<=0.9, PURPOSE<=6, SPAN<=9, TYPE<=5) [RHS<=0]` | #7510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7245 `REL-L <- (ID<=1, LANES<=0.9, LENGTH<=60, PURPOSE<=6, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #7335, #7558, #7622 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7371 `REL-L <- (ERECTED<=0, ID<=1, MATERIAL<=4, SPAN<=9, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #7460 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7416 `REL-L <- (CLEAR-G<=9, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #7605, #7606 | condizione ridondante × 2 |
| RHS=TYPE, soglia 8 | #7694 `TYPE <- (CLEAR-G<=9, ID<=1, LOCATION<=2) [RHS<=8]` | #7691 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 5199 | `MATERIAL <- (LANES<=0.9) [RHS<=5]` | 80 |
| 5203 | `MATERIAL <- (TYPE<=9) [RHS<=5]` | 208 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 45.45%; il minimo è 45.45%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 8961 a 7724 regole riduce il termine quadratico di circa **1.3 volte** ((8961/7724)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 7493 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_14_1/soglia_9/rfd_potate_bridges_14_1_soglia_9.csv`
