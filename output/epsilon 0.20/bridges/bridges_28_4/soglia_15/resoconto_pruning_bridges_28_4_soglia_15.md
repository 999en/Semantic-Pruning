# Potatura semantica delle RFD — bridges_28_4, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_bridges.csv`
- Dataset: `bridges_28_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18844 |
| RFD dopo il pruning | 16496 |
| RFD rimosse | 2348 |
| Riduzione | 12.5% |
| Gruppi (RHS, soglia RHS) | 61 |
| Cluster totali | 16496 |
| Cluster con più di una RFD | 392 |
| Cluster da una sola RFD | 16104 |
| RFD con donor set vuoto (non fuse) | 15855 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.30x |

## Lettura del risultato

La riduzione è 12.5% (2348 regole su 18844). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 392 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 4 regole; rappresentante scelta: #6771 `PURPOSE <- (ERECTED<=14, MATERIAL<=2, RIVER<=11, SPAN<=15) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6715 | `PURPOSE <- (ERECTED<=14, MATERIAL<=2, RIVER<=11, SPAN<=15, T-OR-D<=15) [RHS<=7]` | 5 | 25 | 0.1200 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 6771 | `PURPOSE <- (ERECTED<=14, MATERIAL<=2, RIVER<=11, SPAN<=15) [RHS<=7]` | 4 | 27 | 0.1481 | 0.0000 | **rappresentante** |

La regola #6715 ha 5 attributi LHS contro 4 di #6771, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=MATERIAL, soglia RHS=3. Cluster di 14 regole; rappresentante scelta: #12171 `MATERIAL <- (ERECTED<=15, LANES<=0.9, LENGTH<=150, LOCATION<=5) [RHS<=3]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 12171 | `MATERIAL <- (ERECTED<=15, LANES<=0.9, LENGTH<=150, LOCATION<=5) [RHS<=3]` | 4 | 5 | 0.9667 | 0.0000 | **rappresentante** |
| 12173 | `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=150, LOCATION<=15) [RHS<=3]` | 4 | 5 | 0.9667 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 12567 | `MATERIAL <- (ERECTED<=13, LANES<=1.5, LENGTH<=150, PURPOSE<=6) [RHS<=3]` | 4 | 5 | 2.4000 | 0.2000 | sbilanciata (somma distanze 2.4000 contro 0.9667) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #12171 ha la somma di distanze minima (0.9667). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #12567 (2.4000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 15 | #3407 `LOCATION <- (ERECTED<=7, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=15]` | #3414, #3415, #3417, #3424, #3431, #3448, #3450, #3456, #3459, #3461, #3462, #3463, #3464, #3465, #3492, #3493, #3503, #3504, #3506 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=LOCATION, soglia 15 | #3408 `LOCATION <- (ERECTED<=12, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=5) [RHS<=15]` | #3485, #3496 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3409 `LOCATION <- (ERECTED<=15, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=4) [RHS<=15]` | #3473 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3420 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1) [RHS<=15]` | #3413, #3419, #3427, #3486, #3497, #3512, #3515 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 15 | #3531 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, ID<=1, LENGTH<=120, REL-L<=0) [RHS<=15]` | #3423, #3490 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3487 `LOCATION <- (ERECTED<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=15]` | #3425 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3426 `LOCATION <- (ERECTED<=8, LANES<=1.5, RIVER<=1, SPAN<=15) [RHS<=15]` | #3502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3466 `LOCATION <- (ERECTED<=9, LANES<=1.5, REL-L<=0, RIVER<=1, SPAN<=15) [RHS<=15]` | #3494 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3488 `LOCATION <- (ERECTED<=0, RIVER<=1) [RHS<=15]` | #3480 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3534 `LOCATION <- (ERECTED<=15, LANES<=1.5, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=15) [RHS<=15]` | #3536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3566 `LOCATION <- (ERECTED<=7, LENGTH<=150, REL-L<=0, RIVER<=1) [RHS<=14]` | #3552, #3563, #3573, #3581, #3583, #3587, #3588, #3589, #3590, #3596, #3601, #3606 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3557 `LOCATION <- (ERECTED<=15, LANES<=1.5, MATERIAL<=2, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=14]` | #3568 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3586 `LOCATION <- (ERECTED<=9, LANES<=1.5, MATERIAL<=2, RIVER<=1, TYPE<=7) [RHS<=14]` | #3607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3610 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=13]` | #3734 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3644 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, ID<=1, LENGTH<=120, REL-L<=0, TYPE<=7) [RHS<=13]` | #3632, #3674, #3707, #3709 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3633 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=1.5, RIVER<=1, SPAN<=15, TYPE<=7) [RHS<=13]` | #3639, #3699, #3705, #3727 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3634 `LOCATION <- (ERECTED<=12, LANES<=1.5, PURPOSE<=6, RIVER<=1, SPAN<=15, TYPE<=7) [RHS<=13]` | #3687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3723 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=0.9, RIVER<=1, TYPE<=5) [RHS<=13]` | #3637, #3724 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3638 `LOCATION <- (ERECTED<=7, ID<=1, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=13]` | #3679, #3691, #3718 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 13 | #3652 `LOCATION <- (ERECTED<=9, LANES<=1.5, REL-L<=0, RIVER<=1, SPAN<=15, TYPE<=7) [RHS<=13]` | #3643, #3666, #3678 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=LOCATION, soglia 13 | #3733 `LOCATION <- (CLEAR-G<=15, ERECTED<=5, ID<=1, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=13]` | #3656, #3680, #3712 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 13 | #3686 `LOCATION <- (CLEAR-G<=15, ERECTED<=12, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=13]` | #3657 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3732 `LOCATION <- (ERECTED<=15, LANES<=1.5, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=13]` | #3681, #3719, #3720 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 13 | #3704 `LOCATION <- (ERECTED<=15, LANES<=1.5, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=5) [RHS<=13]` | #3728 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3739 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=12]` | #4055 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3922 `LOCATION <- (ERECTED<=6, LANES<=1.5, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #3752, #3790, #3972 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #3958 `LOCATION <- (ERECTED<=4, LENGTH<=150, RIVER<=1, SPAN<=5) [RHS<=12]` | #3770, #3784, #3821, #3825, #3859, #3864, #3962, #3978, #3979, #4017, #4019, #4038 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 12 | #4059 `LOCATION <- (ERECTED<=2, LANES<=1.5, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=12]` | #3786, #3791, #3837, #3942, #4051, #4056 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 12 | #3849 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, ID<=1, LENGTH<=120, REL-L<=0, RIVER<=13, TYPE<=7) [RHS<=12]` | #4012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3863 `LOCATION <- (ERECTED<=1, LANES<=1.5, RIVER<=1, TYPE<=4) [RHS<=12]` | #3921, #3970, #4016 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 11 | #4116 `LOCATION <- (ERECTED<=4, LENGTH<=150, REL-L<=1, RIVER<=1) [RHS<=11]` | #4063, #4074, #4085, #4090, #4092, #4107, #4119, #4124, #4129, #4142, #4161, #4182, #4183, #4184, #4194 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4113 `LOCATION <- (ERECTED<=1, LANES<=1.5, REL-L<=1, RIVER<=1) [RHS<=11]` | #4083, #4087, #4095, #4106, #4120, #4140, #4151, #4152, #4155, #4156, #4175, #4186, #4191, #4195, #4198, #4199 | condizione ridondante × 16 |
| RHS=LOCATION, soglia 11 | #4132 `LOCATION <- (ERECTED<=6, LANES<=1.5, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=11]` | #4134, #4150, #4164, #4196, #4197 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 11 | #4192 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #4138 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #4255 `LOCATION <- (ERECTED<=0, RIVER<=1, SPAN<=5) [RHS<=10]` | #4208, #4216, #4217, #4223, #4224, #4227, #4235, #4248, #4249, #4251, #4256, #4260 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 10 | #4209 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, MATERIAL<=4, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=10]` | #4254 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #4219 `LOCATION <- (ERECTED<=6, LENGTH<=150, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=10]` | #4210, #4236, #4239, #4243, #4250, #4261, #4262 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 10 | #4215 `LOCATION <- (ERECTED<=0, LANES<=1.5, RIVER<=1) [RHS<=10]` | #4238 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #4253 `LOCATION <- (ERECTED<=6, LANES<=1.5, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=10]` | #4229, #4230, #4234 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 9 | #4284 `LOCATION <- (ERECTED<=1, LANES<=1.5, MATERIAL<=4, REL-L<=0, RIVER<=1) [RHS<=9]` | #4266, #4269, #4271, #4286 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 9 | #4279 `LOCATION <- (ERECTED<=6, LENGTH<=150, REL-L<=0, RIVER<=1) [RHS<=9]` | #4268, #4273, #4276, #4280, #4282, #4283, #4285, #4289, #4290, #4291 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 8 | #4382 `LOCATION <- (ERECTED<=0, LANES<=1.5, REL-L<=0, RIVER<=1) [RHS<=8]` | #4292, #4293, #4300, #4325, #4326, #4347, #4383, #4416 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 7 | #4447 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #4645, #4652 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4459 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=120, PURPOSE<=6, REL-L<=1) [RHS<=7]` | #4500, #4778 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #4879 `LOCATION <- (ERECTED<=1, ID<=1, LANES<=1.5, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=6]` | #4802, #4803, #4912, #4913, #4974, #4981, #5017, #5019, #5147, #5148, #5149, #5186, #5266, #5268 | condizione ridondante × 14 |
| RHS=LOCATION, soglia 6 | #5082 `LOCATION <- (ERECTED<=7, LENGTH<=150, REL-L<=0, RIVER<=1, TYPE<=7) [RHS<=6]` | #4831, #4955, #4967, #4975, #4976, #4994, #5018, #5023, #5040, #5165, #5223, #5267 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 6 | #4856 `LOCATION <- (CLEAR-G<=15, ERECTED<=5, ID<=1, LENGTH<=120, REL-L<=0, RIVER<=11) [RHS<=6]` | #4853, #5051, #5202, #5236 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #5320 `LOCATION <- (ERECTED<=0, ID<=1, RIVER<=1, SPAN<=5) [RHS<=5]` | #5291, #5297, #5298, #5311, #5313, #5314, #5317, #5323, #5324, #5325, #5326, #5327, #5328, #5329, #5350, #5352, #5353, #5354, #5367, #5374, #5376, #5377, #5381, #5388, #5395, #5398, #5399, #5404, #5408, #5430, #5431, #5432, #5434, #5436, #5450, #5453 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #5300 `LOCATION <- (ERECTED<=13, ID<=1, LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1) [RHS<=5]` | #5302, #5342, #5346, #5347, #5414, #5421, #5433 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #5357 `LOCATION <- (CLEAR-G<=15, ERECTED<=15, ID<=1, LANES<=1.5, LENGTH<=120, PURPOSE<=6, RIVER<=11) [RHS<=5]` | #5322 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #5559 `LOCATION <- (ERECTED<=6, ID<=1, LENGTH<=150, PURPOSE<=6, RIVER<=1) [RHS<=4]` | #5472, #5473, #5483, #5487, #5515, #5569, #5625, #5645, #5669, #5699, #5711, #5712, #5730, #5741, #5754, #5793 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #5544 `LOCATION <- (CLEAR-G<=15, ERECTED<=5, ID<=1, LENGTH<=120, PURPOSE<=6, RIVER<=11) [RHS<=4]` | #5554, #5610 | condizione ridondante × 2 |
| RHS=ERECTED, soglia 15 | #6465 `ERECTED <- (ID<=1, LANES<=0.9, LOCATION<=3, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=15]` | #6378, #6436, #6472, #6492, #6503, #6520, #6543, #6558, #6559, #6604, #6667, #6674 | condizione ridondante × 12 |
| RHS=ERECTED, soglia 15 | #6591 `ERECTED <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=60, LOCATION<=1, SPAN<=5) [RHS<=15]` | #6425, #6426, #6536, #6594 | condizione ridondante × 4 |
| RHS=ERECTED, soglia 15 | #6505 `ERECTED <- (CLEAR-G<=15, ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=7, REL-L<=1, SPAN<=5, T-OR-D<=15) [RHS<=15]` | #6504 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 8 | #6682 `PURPOSE <- (T-OR-D<=15) [RHS<=8]` | #6681, #6683, #6686, #6687, #6688, #6690, #6691 | sbilanciata × 7 |
| RHS=PURPOSE, soglia 7 | #6915 `PURPOSE <- (ERECTED<=6, RIVER<=11, SPAN<=3) [RHS<=7]` | #6693, #6746, #6770, #6835, #6896, #6914 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #6694 `PURPOSE <- (ERECTED<=3, REL-L<=0, RIVER<=11, SPAN<=15) [RHS<=7]` | #6867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6699 `PURPOSE <- (CLEAR-G<=15, ERECTED<=14, LENGTH<=150, TYPE<=5) [RHS<=7]` | #6775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6808 `PURPOSE <- (ERECTED<=15, ID<=1, LENGTH<=150, TYPE<=3) [RHS<=7]` | #6700, #6742, #6796, #6804, #6809, #6829, #6858, #6911, #6912 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 7 | #6800 `PURPOSE <- (ERECTED<=15, LOCATION<=2, MATERIAL<=2, SPAN<=15) [RHS<=7]` | #6702 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6799 `PURPOSE <- (ERECTED<=14, LOCATION<=15, MATERIAL<=2, SPAN<=15) [RHS<=7]` | #6703, #6764 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6704 `PURPOSE <- (CLEAR-G<=15, ERECTED<=3, RIVER<=11, T-OR-D<=15) [RHS<=7]` | #6749, #6773, #6785, #6836, #6839, #6878, #6879 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6901 `PURPOSE <- (ERECTED<=4, LOCATION<=13, SPAN<=5) [RHS<=7]` | #6705, #6779, #6798, #6816, #6840, #6902 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6707 `PURPOSE <- (CLEAR-G<=15, ERECTED<=3, LOCATION<=15, SPAN<=15) [RHS<=7]` | #6760, #6787, #6845, #6864 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #6771 `PURPOSE <- (ERECTED<=14, MATERIAL<=2, RIVER<=11, SPAN<=15) [RHS<=7]` | #6708, #6715, #6895 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6886 `PURPOSE <- (LENGTH<=40, REL-L<=0, TYPE<=5) [RHS<=7]` | #6709 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6710 `PURPOSE <- (ERECTED<=3, LENGTH<=150, SPAN<=5) [RHS<=7]` | #6817, #6872, #6873, #6874, #6875, #6877, #6907 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6711 `PURPOSE <- (ERECTED<=6, LENGTH<=40, SPAN<=5) [RHS<=7]` | #6719, #6737, #6759, #6763, #6869, #6913 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6712 `PURPOSE <- (ERECTED<=6, LENGTH<=150, SPAN<=3) [RHS<=7]` | #6743, #6769, #6865 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6716 `PURPOSE <- (ERECTED<=15, LENGTH<=150, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #6891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6822 `PURPOSE <- (LENGTH<=20, LOCATION<=0) [RHS<=7]` | #6717, #6750 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6747 `PURPOSE <- (ERECTED<=14, RIVER<=11, SPAN<=15, TYPE<=5) [RHS<=7]` | #6718, #6720, #6766 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6724 `PURPOSE <- (ERECTED<=3, LOCATION<=7, MATERIAL<=4) [RHS<=7]` | #6725, #6834, #6856 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #6726 `PURPOSE <- (ERECTED<=2, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #6832, #6853 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6728 `PURPOSE <- (ERECTED<=3, ID<=1, RIVER<=11, T-OR-D<=15) [RHS<=7]` | #6806, #6828 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6729 `PURPOSE <- (ERECTED<=3, LOCATION<=9, MATERIAL<=4, RIVER<=11) [RHS<=7]` | #6777, #6827, #6920 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6732 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #6731, #6781, #6918 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6736 `PURPOSE <- (ERECTED<=3, LENGTH<=150, TYPE<=7) [RHS<=7]` | #6741, #6868, #6888 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #6738 `PURPOSE <- (ERECTED<=14, LENGTH<=150, TYPE<=3) [RHS<=7]` | #6882, #6883 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6748 `PURPOSE <- (ERECTED<=15, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=7]` | #6795 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6751 `PURPOSE <- (LENGTH<=20, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #6821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6754 `PURPOSE <- (CLEAR-G<=15, LENGTH<=20, LOCATION<=15, TYPE<=5) [RHS<=7]` | #6851, #6871 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6890 `PURPOSE <- (ERECTED<=14, LENGTH<=150, MATERIAL<=2) [RHS<=7]` | #6756 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6767 `PURPOSE <- (ERECTED<=1, MATERIAL<=4, REL-L<=0) [RHS<=7]` | #6768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6778 `PURPOSE <- (ERECTED<=2, RIVER<=11, TYPE<=7) [RHS<=7]` | #6788, #6831 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6860 `PURPOSE <- (ERECTED<=3, LENGTH<=150, REL-L<=0) [RHS<=7]` | #6782, #6789, #6790, #6811, #6812, #6846, #6847, #6848, #6880, #6881, #6898 | condizione ridondante × 11 |
| RHS=PURPOSE, soglia 7 | #6783 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #6813, #6909 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6784 `PURPOSE <- (ERECTED<=4, RIVER<=11, T-OR-D<=15, TYPE<=5) [RHS<=7]` | #6885, #6906 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6786 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #6893 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6921 `PURPOSE <- (ERECTED<=1, LENGTH<=150) [RHS<=7]` | #6792, #6849 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6841 `PURPOSE <- (ERECTED<=14, LOCATION<=15, SPAN<=15, TYPE<=5) [RHS<=7]` | #6794, #6892 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6810 `PURPOSE <- (ERECTED<=4, ID<=1, LOCATION<=9, TYPE<=5) [RHS<=7]` | #6826, #6838, #6884 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6917 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #6830 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6887 `PURPOSE <- (LENGTH<=40, REL-L<=1, TYPE<=4) [RHS<=7]` | #6850 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6854 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #6910 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6870 `PURPOSE <- (ERECTED<=2, REL-L<=0, RIVER<=11) [RHS<=7]` | #6876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #6925 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #6926, #6933, #6940, #6941, #6946, #6948, #6959, #6960, #6962 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 4 | #6994 `PURPOSE <- (ERECTED<=1, ID<=1, LOCATION<=4, REL-L<=0) [RHS<=4]` | #6970, #6975, #6989, #6993, #6995 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 0 | #7376 `PURPOSE <- (ERECTED<=1, LENGTH<=150, LOCATION<=5) [RHS<=0]` | #7004, #7005, #7009, #7012, #7037, #7064, #7067, #7069, #7070, #7090, #7099, #7101, #7102, #7108, #7109, #7110, #7128, #7129, #7134, #7135, #7147, #7151, #7165, #7166, #7169, #7177, #7194, #7214, #7257, #7258, #7292, #7310, #7311, #7314, #7315, #7325, #7326, #7332, #7358, #7359, #7362, #7363, #7402, #7413, #7414, #7415, #7428, #7514, #7527, #7552, #7553, #7562, #7590, #7591, #7592, #7612, #7639, #7640, #7659, #7660, #7721, #7724, #7733, #7734, #7747, #7750, #7751, #7757, #7772, #7834, #7835 | condizione ridondante × 71 |
| RHS=PURPOSE, soglia 0 | #7008 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=150, LOCATION<=4) [RHS<=0]` | #7305, #7819 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #7796 `PURPOSE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=70, LOCATION<=3) [RHS<=0]` | #7021 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #7333 `PURPOSE <- (LANES<=1.5, LENGTH<=80, LOCATION<=0) [RHS<=0]` | #7022, #7023, #7176, #7183, #7253, #7465, #7480, #7508, #7518, #7670, #7743, #7794, #7847 | condizione ridondante × 13 |
| RHS=PURPOSE, soglia 0 | #7198 `PURPOSE <- (LANES<=0.9, LENGTH<=20, REL-L<=0, T-OR-D<=15, TYPE<=7) [RHS<=0]` | #7040, #7203, #7223, #7285, #7409, #7426, #7453, #7726, #7744, #7769, #7792, #7793 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 0 | #7681 `PURPOSE <- (ERECTED<=0, LOCATION<=2, MATERIAL<=4, T-OR-D<=15, TYPE<=7) [RHS<=0]` | #7058, #7674, #7676, #7826 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #7274 `PURPOSE <- (LANES<=0.9, LENGTH<=150, LOCATION<=4, REL-L<=1, TYPE<=4) [RHS<=0]` | #7066, #7222, #7275, #7277, #7278, #7281, #7328, #7463, #7528, #7768 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4; sbilanciata × 1 |
| RHS=PURPOSE, soglia 0 | #7287 `PURPOSE <- (ID<=1, LENGTH<=40, LOCATION<=5, MATERIAL<=2) [RHS<=0]` | #7158, #7205, #7353, #7371, #7394, #7486, #7536, #7596, #7637, #7652, #7657, #7749, #7811, #7813, #7851, #7852 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7251 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #7181 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #7334 `PURPOSE <- (LANES<=0.9, LENGTH<=150, LOCATION<=0) [RHS<=0]` | #7235, #7308, #7468, #7559, #7727, #7787, #7789, #7797, #7848 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7280 `PURPOSE <- (LANES<=1.5, LENGTH<=40, LOCATION<=4, REL-L<=1, TYPE<=4) [RHS<=0]` | #7282, #7330 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #7506 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #7408, #7455, #7456, #7507, #7693 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7454 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=2, MATERIAL<=2, SPAN<=15, T-OR-D<=15) [RHS<=0]` | #7767 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #7842 `PURPOSE <- (LANES<=0.9, LENGTH<=150, LOCATION<=2, TYPE<=4) [RHS<=0]` | #7464, #7766, #7828 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #7651 `PURPOSE <- (LANES<=0.9, LENGTH<=140, LOCATION<=4, SPAN<=5, TYPE<=4) [RHS<=0]` | #7545, #7752 | condizione ridondante × 2 |
| RHS=LENGTH, soglia 0 | #8056 `LENGTH <- (ERECTED<=15, LOCATION<=0, MATERIAL<=2, PURPOSE<=6, T-OR-D<=15) [RHS<=0]` | #8057, #8071, #8084, #8097, #8120, #8136 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 1 | #8236 `LANES <- (ERECTED<=15, LENGTH<=20, RIVER<=11, T-OR-D<=15, TYPE<=7) [RHS<=1]` | #8419, #8524, #8649 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 1 | #8345 `LANES <- (ERECTED<=3, LENGTH<=150, LOCATION<=3) [RHS<=1]` | #8253, #8254, #8265, #8267, #8268, #8403, #8427, #8429, #8430, #8513, #8571, #8573, #8616, #8652, #8653, #8681, #8685, #8691, #8728, #8737 | condizione ridondante × 20 |
| RHS=LANES, soglia 1 | #8771 `LANES <- (ERECTED<=11, LENGTH<=80, LOCATION<=15, MATERIAL<=4, SPAN<=5) [RHS<=1]` | #8269, #8501, #8502, #8522, #8722, #8764 | condizione ridondante × 6 |
| RHS=LANES, soglia 1 | #8318 `LANES <- (CLEAR-G<=15, ERECTED<=9, LENGTH<=70, LOCATION<=6) [RHS<=1]` | #8536, #8603, #8638, #8639, #8642 | condizione ridondante × 5 |
| RHS=LANES, soglia 1 | #8320 `LANES <- (CLEAR-G<=15, ERECTED<=4, LENGTH<=70, LOCATION<=10) [RHS<=1]` | #8440, #8643, #8659, #8724, #8726 | condizione ridondante × 5 |
| RHS=LANES, soglia 1 | #8323 `LANES <- (CLEAR-G<=15, ERECTED<=5, LENGTH<=30, LOCATION<=15) [RHS<=1]` | #8644, #8723 | condizione ridondante × 2 |
| RHS=LANES, soglia 1 | #8388 `LANES <- (CLEAR-G<=15, ERECTED<=13, LENGTH<=140, LOCATION<=6, SPAN<=5) [RHS<=1]` | #8389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8730 `LANES <- (ERECTED<=13, LOCATION<=0, T-OR-D<=15) [RHS<=1]` | #8545, #8605, #8614, #8619 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #10194 `LANES <- (ERECTED<=12, LENGTH<=150, REL-L<=0, RIVER<=1, SPAN<=15, TYPE<=5) [RHS<=0]` | #8782, #8873, #8960, #9178, #10206, #10211, #10372 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #9121 `LANES <- (ERECTED<=1, LENGTH<=150, LOCATION<=3) [RHS<=0]` | #8788, #8821, #8823, #8824, #8836, #8839, #8840, #8863, #8865, #8934, #8939, #8941, #8969, #8978, #8983, #9073, #9075, #9109, #9126, #9145, #9160, #9169, #9171, #9177, #9182, #9192, #9194, #9195, #9196, #9244, #9306, #9350, #9356, #9372, #9374, #9375, #9376, #9391, #9392, #9400, #9401, #9499, #9542, #9543, #9561, #9570, #9579, #9618, #9693, #9751, #9786, #9787, #9789, #9802, #9813, #9819, #9824, #9847, #9936, #9946, #9949, #9970, #9991, #10015, #10041, #10062, #10063, #10103, #10104, #10109, #10110, #10135, #10137, #10138, #10143, #10215, #10266, #10300, #10311, #10349, #10350, #10361, #10401, #10402, #10404, #10406, #10407, #10409 | condizione ridondante × 86; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #9689 `LANES <- (CLEAR-G<=15, ERECTED<=9, LENGTH<=90, LOCATION<=6, TYPE<=5) [RHS<=0]` | #8810, #8825, #8826, #8867, #8868, #8884, #8885, #8968, #9014, #9015, #9393, #9394, #9395, #9396, #9397, #9398, #9399, #9472, #9545, #9667, #9668, #9669, #9670, #9690, #9691, #9692, #9764, #9765, #9766, #9767, #9768, #9769, #9775, #9776, #9777, #9778, #9793, #9842, #9858, #9883, #9884, #9922, #9974, #10020, #10021, #10068, #10069, #10070, #10071, #10146, #10289, #10411, #10413, #10416 | condizione ridondante × 47; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=LANES, soglia 0 | #9886 `LANES <- (CLEAR-G<=15, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #8843, #8894, #8924, #8925, #9590, #10035, #10113, #10258 | condizione ridondante × 8 |
| RHS=LANES, soglia 0 | #8893 `LANES <- (CLEAR-G<=15, ERECTED<=0, ID<=2, LOCATION<=12, REL-L<=0, T-OR-D<=15) [RHS<=0]` | #9761, #9801, #10014 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #10446 `LANES <- (ERECTED<=13, LENGTH<=80, LOCATION<=15, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #8930, #8931, #8947, #9082, #9083, #9185, #9264, #9488, #9490, #9527, #9529, #9631, #9869, #10017, #10282, #10426, #10436 | condizione ridondante × 17 |
| RHS=LANES, soglia 0 | #9019 `LANES <- (CLEAR-G<=15, ERECTED<=1, ID<=1, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=0]` | #9051, #9433, #9662, #9663, #9779, #9914, #10012, #10080 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #9727 `LANES <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=12, REL-L<=0, TYPE<=5) [RHS<=0]` | #9049, #9120, #9714, #9772, #10403, #10405, #10418 | condizione ridondante × 7 |
| RHS=LANES, soglia 0 | #9077 `LANES <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=30, LOCATION<=15) [RHS<=0]` | #9078, #9408, #9597 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #9161 `LANES <- (ERECTED<=15, LENGTH<=20, MATERIAL<=2, RIVER<=11, T-OR-D<=15) [RHS<=0]` | #9162, #9197, #9685, #10091, #10229 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #10423 `LANES <- (ERECTED<=13, LOCATION<=0, PURPOSE<=7, T-OR-D<=15) [RHS<=0]` | #9227, #9334, #9473, #9746, #10424 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #9715 `LANES <- (CLEAR-G<=15, ERECTED<=1, LOCATION<=14, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=0]` | #10410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10908 `CLEAR-G <- (ERECTED<=11, LENGTH<=0) [RHS<=0]` | #10462, #10517, #10518, #10531, #10654, #10714, #10773, #10791, #10849, #10879, #10943, #11032, #11092 | condizione ridondante × 13 |
| RHS=CLEAR-G, soglia 0 | #10470 `CLEAR-G <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=0]` | #10478, #10508, #10509, #10511, #10571, #10623, #10625, #10626, #10696, #10697, #10699, #10788, #10801, #10865, #10867, #10885, #10888, #10911, #10913, #10914, #10915, #10916, #10941, #10942, #10965, #10966, #10967, #10970, #10972, #10973, #11015, #11022, #11033, #11051, #11060, #11076, #11159, #11160, #11179 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #10473 `CLEAR-G <- (ERECTED<=15, LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #10483, #10593 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10800 `CLEAR-G <- (LENGTH<=40, LOCATION<=15, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #10479, #10485, #10624, #10910 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #11079 `CLEAR-G <- (ERECTED<=13, LENGTH<=40, TYPE<=4) [RHS<=0]` | #10491, #10496, #10497, #10502, #10512, #10513, #10519, #10520, #10543, #10544, #10574, #10575, #10576, #10577, #10613, #10615, #10631, #10632, #10638, #10639, #10659, #10671, #10672, #10687, #10688, #10702, #10703, #10726, #10727, #10728, #10730, #10742, #10743, #10747, #10748, #10766, #10767, #10768, #10776, #10777, #10784, #10792, #10793, #10794, #10796, #10806, #10813, #10814, #10816, #10830, #10831, #10836, #10870, #10873, #10874, #10894, #10909, #10917, #10937, #10947, #10963, #10978, #10982, #10984, #10989, #10992, #10997, #10998, #11007, #11054, #11055, #11088, #11099, #11107, #11132, #11133, #11138, #11149, #11150, #11151, #11152, #11174, #11175, #11176, #11193, #11194, #11227 | condizione ridondante × 87 |
| RHS=CLEAR-G, soglia 0 | #10964 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | #10510, #10540, #10541, #10542, #10741, #11034, #11046, #11047, #11052, #11053, #11116, #11124, #11125, #11143, #11144, #11190, #11192 | condizione ridondante × 17 |
| RHS=CLEAR-G, soglia 0 | #10573 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #10807, #11023, #11044 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #10808 `CLEAR-G <- (LENGTH<=50, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=1) [RHS<=0]` | #10771 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11438 `T-OR-D <- (LANES<=1.5, LENGTH<=10, PURPOSE<=6, RIVER<=13) [RHS<=0]` | #11232, #11296, #11297, #11507, #11537, #11825, #11947 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #11950 `T-OR-D <- (ERECTED<=3, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #11233, #11234, #11255, #11256, #11257, #11279, #11326, #11327, #11328, #11333, #11351, #11353, #11394, #11406, #11407, #11528, #11529, #11579, #11598, #11686, #11696, #11706, #11751, #11782, #11783, #11812, #11865, #11867, #11984 | condizione ridondante × 29 |
| RHS=T-OR-D, soglia 0 | #11861 `T-OR-D <- (ERECTED<=3, LENGTH<=150, TYPE<=5) [RHS<=0]` | #11235, #11240, #11245, #11262, #11283, #11329, #11393, #11404, #11490, #11655, #11674 | condizione ridondante × 11 |
| RHS=T-OR-D, soglia 0 | #11443 `T-OR-D <- (CLEAR-G<=15, ERECTED<=11, ID<=1, LOCATION<=4, PURPOSE<=5, REL-L<=1) [RHS<=0]` | #11236, #11444, #11445, #11446, #11582, #11583, #11680, #11681, #11892 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11315 `T-OR-D <- (ERECTED<=9, LENGTH<=150, LOCATION<=15, TYPE<=5) [RHS<=0]` | #11238, #11412, #11540 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11241 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #11395, #11493, #11643, #11673, #11753, #11794 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11242 `T-OR-D <- (LENGTH<=0, LOCATION<=15, TYPE<=5) [RHS<=0]` | #11243, #11396, #11644 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11244 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #11657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #12005 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=4) [RHS<=0]` | #11246, #11848 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11319 `T-OR-D <- (ERECTED<=15, LENGTH<=150, LOCATION<=7, TYPE<=5) [RHS<=0]` | #11250, #11321, #11462, #11558, #11575, #11577 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11665 `T-OR-D <- (ERECTED<=15, LENGTH<=0) [RHS<=0]` | #11251, #11264, #11288, #11306, #11360, #11555, #11557, #11614, #11624, #11639, #11660, #11842, #11851, #11909, #12008 | condizione ridondante × 15 |
| RHS=T-OR-D, soglia 0 | #11340 `T-OR-D <- (LENGTH<=40, LOCATION<=13, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #11253, #11698 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11923 `T-OR-D <- (ID<=1, LENGTH<=30, SPAN<=5) [RHS<=0]` | #11254, #11738 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11260 `T-OR-D <- (ERECTED<=3, LANES<=1.5, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #11480, #11522, #11705, #11799, #11898, #11906, #12000 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11318 `T-OR-D <- (ERECTED<=13, LENGTH<=150, LOCATION<=10, TYPE<=5) [RHS<=0]` | #11261, #11513, #11518, #11816, #11888, #11890 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #11344 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=150, RIVER<=11) [RHS<=0]` | #11263, #11355, #11380, #11809 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11267 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=150, RIVER<=13, TYPE<=4) [RHS<=0]` | #11458, #11831 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11457 `T-OR-D <- (LANES<=1.5, LENGTH<=130, RIVER<=1, TYPE<=5) [RHS<=0]` | #11268, #11276, #11278, #11303, #11304, #11565, #11567, #11568, #11701, #11769, #11849, #12015 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11454 `T-OR-D <- (LANES<=1.5, LENGTH<=50, RIVER<=13, TYPE<=4) [RHS<=0]` | #11269, #11459, #11938 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11456 `T-OR-D <- (LANES<=1.5, LENGTH<=10, RIVER<=13, TYPE<=5) [RHS<=0]` | #11270, #11939 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11271 `T-OR-D <- (ERECTED<=9, ID<=1, LANES<=1.5, LENGTH<=150) [RHS<=0]` | #11357, #11800 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11559 `T-OR-D <- (ERECTED<=9, LENGTH<=150, RIVER<=11, TYPE<=5) [RHS<=0]` | #11273, #11313, #11346, #11347, #11352, #11385, #11387, #11388, #11435, #11436, #11478, #11515, #11541, #11611, #11647, #11648, #11649, #11650, #11651, #11666, #11667, #11671, #11894, #11903, #11919, #11920, #11921 | condizione ridondante × 27 |
| RHS=T-OR-D, soglia 0 | #11455 `T-OR-D <- (LANES<=1.5, LENGTH<=50, RIVER<=11, TYPE<=5) [RHS<=0]` | #11277, #11563, #11564, #11702, #11764, #11765, #12016 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11629 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=2, SPAN<=5) [RHS<=0]` | #11281, #11293, #11370, #11377, #11402, #11405, #11408, #11487, #11511, #11534, #11551, #11631, #11636, #11637, #11695, #11718, #11719, #11739, #11752, #11779, #11780, #11853, #11854, #11855, #11869, #11952, #11973, #12002, #12018, #12019 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=T-OR-D, soglia 0 | #11335 `T-OR-D <- (ID<=1, LANES<=1.5, LOCATION<=10, PURPOSE<=6, REL-L<=15, RIVER<=13, TYPE<=4) [RHS<=0]` | #11282, #11627, #11699, #11955 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11322 `T-OR-D <- (ERECTED<=5, LENGTH<=150, LOCATION<=15, TYPE<=6) [RHS<=0]` | #11284, #11285, #11481, #11482, #11642, #11675, #11728, #11742, #11760, #11818, #11925, #11926 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11320 `T-OR-D <- (ERECTED<=13, LENGTH<=70, LOCATION<=11, TYPE<=5) [RHS<=0]` | #11286, #11410, #11411, #11453, #11505, #11612, #11672, #11722, #11766, #11768, #11807, #11914, #11916, #12014 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #11287 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #11431, #11683 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11430 `T-OR-D <- (LANES<=1.5, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #11289, #11477, #11815 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11290 `T-OR-D <- (CLEAR-G<=15, LENGTH<=40, LOCATION<=5, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #11905 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11801 `T-OR-D <- (ERECTED<=9, LENGTH<=150, REL-L<=0, RIVER<=11) [RHS<=0]` | #11291, #11292, #11308, #11358, #11828 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11546 `T-OR-D <- (CLEAR-G<=15, ERECTED<=4, LENGTH<=150, REL-L<=1) [RHS<=0]` | #11295, #11584 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11437 `T-OR-D <- (ERECTED<=11, LANES<=1.5, LOCATION<=0) [RHS<=0]` | #11300, #11933, #12003 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11554 `T-OR-D <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #11301 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11302 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, RIVER<=11) [RHS<=0]` | #11338, #11339, #11736 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11617 `T-OR-D <- (ERECTED<=7, LENGTH<=70, REL-L<=0) [RHS<=0]` | #11305, #11618, #11804 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11884 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=2, SPAN<=5) [RHS<=0]` | #11307, #11441, #11536 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11485 `T-OR-D <- (ID<=1, LANES<=1.5, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=0]` | #11310, #11311, #11376, #11732, #11734, #11784, #11817, #11974 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11659 `T-OR-D <- (ERECTED<=15, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #11312, #11622 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11425 `T-OR-D <- (ERECTED<=15, ID<=1, LENGTH<=150, LOCATION<=8, SPAN<=5) [RHS<=0]` | #11330, #11399, #11521, #11720, #11897 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11951 `T-OR-D <- (ERECTED<=3, LOCATION<=7, SPAN<=5, TYPE<=4) [RHS<=0]` | #11331, #11332, #11469, #11470, #11512, #11570, #11754, #11797, #11813, #11814, #11962 | condizione ridondante × 11 |
| RHS=T-OR-D, soglia 0 | #11694 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=3, REL-L<=1, SPAN<=5) [RHS<=0]` | #11334, #11375, #11510, #11578, #11597, #11677, #11684, #11697, #11727, #11811, #11839, #11895, #11961, #12001 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11940 `T-OR-D <- (ID<=1, LENGTH<=40, REL-L<=0, RIVER<=15) [RHS<=0]` | #11341, #11965 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11345 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=40, RIVER<=13) [RHS<=0]` | #11401, #11763 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11348 `T-OR-D <- (ERECTED<=15, LENGTH<=70, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=0]` | #11542 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11658 `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #11350, #11439, #11526, #12010 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #11354 `T-OR-D <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #11379, #11409, #11422, #11424, #11466, #11484, #11581, #11821, #12007 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11601 `T-OR-D <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=150, REL-L<=1) [RHS<=0]` | #11356 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11361 `T-OR-D <- (ERECTED<=15, ID<=1, LENGTH<=70, REL-L<=0, RIVER<=15) [RHS<=0]` | #11475, #11776 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11362 `T-OR-D <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LENGTH<=150, RIVER<=11) [RHS<=0]` | #11363, #11449, #11450, #11988 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #11364 `T-OR-D <- (LANES<=1.5, LOCATION<=0, REL-L<=1, SPAN<=15) [RHS<=0]` | #11881, #11900 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11365 `T-OR-D <- (ID<=2, LENGTH<=20, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #11366 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11367 `T-OR-D <- (ERECTED<=15, LANES<=1.5, LENGTH<=150, REL-L<=0) [RHS<=0]` | #11586 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11368 `T-OR-D <- (ERECTED<=15, LANES<=1.5, LENGTH<=40, REL-L<=1) [RHS<=0]` | #11608 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11369 `T-OR-D <- (ERECTED<=9, LANES<=1.5, LENGTH<=150, REL-L<=1) [RHS<=0]` | #11585 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11378 `T-OR-D <- (LANES<=1.5, LENGTH<=130, REL-L<=1, SPAN<=5, TYPE<=5) [RHS<=0]` | #11382, #11678, #11902 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11610 `T-OR-D <- (LANES<=1.5, LENGTH<=40, LOCATION<=7, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #11383, #11384, #11873, #11912, #11913 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11685 `T-OR-D <- (ID<=1, LANES<=1.5, LOCATION<=9, PURPOSE<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #11389, #11700, #11880, #11896, #11932 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #11390 `T-OR-D <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=80, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #11607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11872 `T-OR-D <- (ERECTED<=1, ID<=1, LENGTH<=150) [RHS<=0]` | #11391, #11392, #11472, #11820, #11907 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #11400 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=50, REL-L<=0) [RHS<=0]` | #11857 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11421 `T-OR-D <- (ERECTED<=7, LENGTH<=150, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #11743 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11432 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=15, REL-L<=1) [RHS<=0]` | #11463, #11613, #11893, #11941, #11948 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #11442 `T-OR-D <- (LANES<=1.5, LENGTH<=20, LOCATION<=7, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #11596, #11687, #11989 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11447 `T-OR-D <- (CLEAR-G<=15, ERECTED<=15, ID<=1, LENGTH<=150, LOCATION<=8) [RHS<=0]` | #11448, #11967 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11460 `T-OR-D <- (CLEAR-G<=15, ERECTED<=7, LENGTH<=150, RIVER<=11, TYPE<=6) [RHS<=0]` | #11691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11461 `T-OR-D <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=100, RIVER<=11, TYPE<=6) [RHS<=0]` | #11837 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11464 `T-OR-D <- (CLEAR-G<=15, LENGTH<=30, SPAN<=5, TYPE<=5) [RHS<=0]` | #11971 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11465 `T-OR-D <- (ERECTED<=0, ID<=1, LANES<=1.5, TYPE<=4) [RHS<=0]` | #11778 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11479 `T-OR-D <- (ERECTED<=15, LANES<=1.5, LENGTH<=150, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #11958 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11483 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=15, REL-L<=0, SPAN<=15, TYPE<=4) [RHS<=0]` | #11877 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11747 `T-OR-D <- (ERECTED<=15, LENGTH<=130, LOCATION<=15, REL-L<=0) [RHS<=0]` | #11488, #11509, #11517 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11489 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=9, REL-L<=0, TYPE<=4) [RHS<=0]` | #11514, #11621, #11876 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #12012 `T-OR-D <- (CLEAR-G<=15, LENGTH<=20, TYPE<=4) [RHS<=0]` | #11491, #11600, #11635, #11645, #11966 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #11492 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=13, TYPE<=5) [RHS<=0]` | #11793 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11494 `T-OR-D <- (ERECTED<=7, LENGTH<=150, REL-L<=0, SPAN<=5) [RHS<=0]` | #11495, #11502, #11519, #11520, #11623, #11745, #11746, #11976, #11978 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #11496 `T-OR-D <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=0]` | #11756, #11822 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11497 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=7, TYPE<=5) [RHS<=0]` | #11535, #11661, #11662, #11679, #11959 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11632 `T-OR-D <- (LENGTH<=10, LOCATION<=7, MATERIAL<=4, PURPOSE<=6) [RHS<=0]` | #11503, #11735, #11810 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11859 `T-OR-D <- (ERECTED<=1, LENGTH<=150, TYPE<=6) [RHS<=0]` | #11506 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11508 `T-OR-D <- (LANES<=1.5, LENGTH<=50, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #11652 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11781 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=3, PURPOSE<=5, REL-L<=1) [RHS<=0]` | #11527, #11530, #11580, #11676, #11755, #11798, #11864, #11866, #11986, #11994, #12011 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11532 `T-OR-D <- (CLEAR-G<=15, ERECTED<=12, LENGTH<=150, LOCATION<=15, REL-L<=1) [RHS<=0]` | #11935 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11538 `T-OR-D <- (CLEAR-G<=15, LENGTH<=40, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #11619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11539 `T-OR-D <- (ERECTED<=15, LENGTH<=150, LOCATION<=8, SPAN<=5, TYPE<=6) [RHS<=0]` | #11543, #11692, #11870 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11544 `T-OR-D <- (LANES<=1.5, LENGTH<=150, REL-L<=1, TYPE<=4) [RHS<=0]` | #11547, #11549 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11545 `T-OR-D <- (LANES<=1.5, LENGTH<=50, REL-L<=1, TYPE<=5) [RHS<=0]` | #11548, #11833, #11875, #11924 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11929 `T-OR-D <- (ERECTED<=1, LANES<=1.5, SPAN<=5, TYPE<=4) [RHS<=0]` | #11550, #11626 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11556 `T-OR-D <- (ERECTED<=15, LENGTH<=70, RIVER<=11, TYPE<=5) [RHS<=0]` | #11560, #11562, #11571, #11572, #11573, #11576 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11587 `T-OR-D <- (ERECTED<=15, ID<=1, LENGTH<=150, RIVER<=15, SPAN<=5, TYPE<=5) [RHS<=0]` | #11850 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11773 `T-OR-D <- (LANES<=1.5, LENGTH<=10, LOCATION<=7, PURPOSE<=6) [RHS<=0]` | #11592, #11595, #11714, #11824 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11599 `T-OR-D <- (LENGTH<=40, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=0]` | #11708, #11788, #11852 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11606 `T-OR-D <- (ERECTED<=15, LENGTH<=150, PURPOSE<=6, REL-L<=1, RIVER<=1) [RHS<=0]` | #11609, #11641, #11832 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11615 `T-OR-D <- (ERECTED<=3, LENGTH<=150, REL-L<=1) [RHS<=0]` | #11716, #11717, #11750 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11620 `T-OR-D <- (ERECTED<=9, LENGTH<=100, PURPOSE<=6, RIVER<=15, SPAN<=5, TYPE<=6) [RHS<=0]` | #11899 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11634 `T-OR-D <- (CLEAR-G<=15, LENGTH<=40, RIVER<=11, TYPE<=5) [RHS<=0]` | #11707, #11770 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11640 `T-OR-D <- (ERECTED<=15, LANES<=1.5, LENGTH<=70, RIVER<=13, TYPE<=4) [RHS<=0]` | #11761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #12004 `T-OR-D <- (ID<=1, LENGTH<=10, LOCATION<=7) [RHS<=0]` | #11653, #11654 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11668 `T-OR-D <- (ERECTED<=9, LENGTH<=150, PURPOSE<=6, RIVER<=15, TYPE<=4) [RHS<=0]` | #11771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11748 `T-OR-D <- (ERECTED<=15, LENGTH<=50, LOCATION<=10, REL-L<=1) [RHS<=0]` | #11670, #11803, #11891 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11682 `T-OR-D <- (LANES<=1.5, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #11688, #11949, #11972 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #11689 `T-OR-D <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=150, LOCATION<=8, TYPE<=6) [RHS<=0]` | #11836 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11690 `T-OR-D <- (CLEAR-G<=15, ERECTED<=7, LENGTH<=150, LOCATION<=15, TYPE<=6) [RHS<=0]` | #11844 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11730 `T-OR-D <- (ERECTED<=5, LENGTH<=150, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #11704, #11999 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11709 `T-OR-D <- (ID<=2, LENGTH<=30, SPAN<=5, TYPE<=4) [RHS<=0]` | #12009 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11982 `T-OR-D <- (ERECTED<=13, ID<=1, LANES<=1.5, LENGTH<=150, TYPE<=4) [RHS<=0]` | #11721 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11767 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=10, RIVER<=13, TYPE<=4) [RHS<=0]` | #11724, #11772, #11874, #11915, #11983 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11733 `T-OR-D <- (ID<=1, LANES<=1.5, LOCATION<=15, SPAN<=3, TYPE<=4) [RHS<=0]` | #11878, #11879, #11936, #11969, #11970 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #11777 `T-OR-D <- (CLEAR-G<=15, ID<=1, LENGTH<=40, REL-L<=1, RIVER<=15) [RHS<=0]` | #11964 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11785 `T-OR-D <- (LENGTH<=10, LOCATION<=15, MATERIAL<=4, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #11840 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11790 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=7, REL-L<=1, TYPE<=5) [RHS<=0]` | #11791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11792 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=15, REL-L<=1, TYPE<=4) [RHS<=0]` | #11889 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11827 `T-OR-D <- (LANES<=1.5, LENGTH<=10, LOCATION<=4) [RHS<=0]` | #11998 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11838 `T-OR-D <- (LENGTH<=10, LOCATION<=4, SPAN<=5) [RHS<=0]` | #11846 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11904 `T-OR-D <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LOCATION<=4, REL-L<=1, SPAN<=5) [RHS<=0]` | #11945, #11946, #11968 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11937 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=4, REL-L<=1) [RHS<=0]` | #11997 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11985 `T-OR-D <- (ERECTED<=3, ID<=1, LOCATION<=15, PURPOSE<=6, REL-L<=0, RIVER<=13, TYPE<=4) [RHS<=0]` | #11956, #11957, #11987, #11992 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #12022 `MATERIAL <- (ERECTED<=6, LOCATION<=14) [RHS<=5]` | #12021 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #12024 `MATERIAL <- (T-OR-D<=15) [RHS<=5]` | #12025, #12028 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12042 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=150, PURPOSE<=6, RIVER<=11, TYPE<=5) [RHS<=3]` | #12350, #12428, #12429, #12430, #12545 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12046 `MATERIAL <- (CLEAR-G<=15, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #12498, #12581 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12047 `MATERIAL <- (LENGTH<=20, RIVER<=11, SPAN<=3, T-OR-D<=15, TYPE<=7) [RHS<=3]` | #12307, #12471 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12171 `MATERIAL <- (ERECTED<=15, LANES<=0.9, LENGTH<=150, LOCATION<=5) [RHS<=3]` | #12049, #12054, #12173, #12237, #12247, #12267, #12322, #12390, #12463, #12509, #12520, #12564, #12567 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #12184 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=3]` | #12056, #12067, #12218, #12512, #12514 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #12059 `MATERIAL <- (ERECTED<=12, ID<=1, LANES<=0.9, LENGTH<=150) [RHS<=3]` | #12060, #12063, #12064, #12113, #12461, #12561 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12136 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=40, REL-L<=0) [RHS<=3]` | #12066, #12069, #12168, #12174, #12203, #12219, #12222, #12223, #12225, #12230, #12244, #12245, #12260, #12261, #12263, #12269, #12274, #12289, #12290, #12327, #12339, #12342, #12343, #12351, #12362, #12363, #12364, #12380, #12381, #12382, #12385, #12386, #12388, #12431, #12447, #12454, #12467, #12474, #12475, #12476, #12495, #12547, #12548, #12565 | condizione ridondante × 39; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 3 | #12075 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #12569, #12570 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12076 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, REL-L<=0) [RHS<=3]` | #12204 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12190 `MATERIAL <- (ERECTED<=13, LENGTH<=110, LOCATION<=6, PURPOSE<=7) [RHS<=3]` | #12082, #12316, #12526, #12563 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #12118 `MATERIAL <- (ID<=1, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=5) [RHS<=3]` | #12084, #12464, #12499, #12500, #12582 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12091 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #12092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12099 `MATERIAL <- (CLEAR-G<=15, LENGTH<=30, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #12489 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12105 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=15, PURPOSE<=6, REL-L<=15, SPAN<=5) [RHS<=3]` | #12107 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12421 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #12106 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12238 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, PURPOSE<=6, RIVER<=11, SPAN<=3) [RHS<=3]` | #12111, #12239, #12422, #12423 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #12114 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, SPAN<=3) [RHS<=3]` | #12145, #12282, #12449, #12534, #12537 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #12115 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, RIVER<=11, SPAN<=5) [RHS<=3]` | #12252, #12417, #12501, #12502, #12503, #12504, #12505 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12119 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=6, REL-L<=15, SPAN<=3, T-OR-D<=15) [RHS<=3]` | #12273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12125 `MATERIAL <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=150, LOCATION<=1) [RHS<=3]` | #12367, #12525 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12126 `MATERIAL <- (CLEAR-G<=15, ERECTED<=13, LENGTH<=110, LOCATION<=6) [RHS<=3]` | #12172, #12226, #12248, #12395, #12397, #12510, #12516, #12517, #12554 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 3 | #12137 `MATERIAL <- (CLEAR-G<=15, LENGTH<=130, LOCATION<=15, PURPOSE<=6, RIVER<=11, TYPE<=5) [RHS<=3]` | #12253 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12200 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #12140, #12199, #12255, #12513 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #12141 `MATERIAL <- (ERECTED<=15, LANES<=1.5, LENGTH<=150, LOCATION<=5, TYPE<=5) [RHS<=3]` | #12490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12147 `MATERIAL <- (ERECTED<=15, LOCATION<=1, PURPOSE<=6, TYPE<=15) [RHS<=3]` | #12485, #12592 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12152 `MATERIAL <- (ERECTED<=13, LENGTH<=30, PURPOSE<=6) [RHS<=3]` | #12234, #12453 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12153 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=110, REL-L<=0, SPAN<=5) [RHS<=3]` | #12530 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12167 `MATERIAL <- (ID<=1, LENGTH<=150, LOCATION<=7, REL-L<=0) [RHS<=3]` | #12268, #12270, #12279, #12302, #12329 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #12394 `MATERIAL <- (ERECTED<=13, LENGTH<=150, LOCATION<=7, REL-L<=0) [RHS<=3]` | #12176, #12229, #12265, #12303, #12378, #12457, #12477, #12518, #12519 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 3 | #12178 `MATERIAL <- (CLEAR-G<=15, ID<=2, LANES<=1.5, LENGTH<=150, TYPE<=7) [RHS<=3]` | #12448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12180 `MATERIAL <- (LENGTH<=20, LOCATION<=15, REL-L<=0) [RHS<=3]` | #12201, #12209 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12585 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=14) [RHS<=3]` | #12181, #12319, #12371 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12183 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=110, LOCATION<=10) [RHS<=3]` | #12369 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12235 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=140) [RHS<=3]` | #12217, #12236, #12462, #12566, #12568 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #12521 `MATERIAL <- (ID<=1, LENGTH<=120, LOCATION<=2, REL-L<=15, TYPE<=7) [RHS<=3]` | #12221 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12587 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=8) [RHS<=3]` | #12242 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12538 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=15, REL-L<=0, SPAN<=5) [RHS<=3]` | #12298 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12313 `MATERIAL <- (ERECTED<=2, ID<=1, LOCATION<=1, REL-L<=0) [RHS<=3]` | #12451, #12583 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12323 `MATERIAL <- (LENGTH<=110, LOCATION<=7, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=3]` | #12314, #12324 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12359 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #12389 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12361 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=8, PURPOSE<=6, REL-L<=15) [RHS<=3]` | #12594 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12432 `MATERIAL <- (LANES<=1.5, LENGTH<=150, LOCATION<=9, REL-L<=0, TYPE<=7) [RHS<=3]` | #12387, #12433, #12434, #12506, #12539 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12416 `MATERIAL <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=150) [RHS<=3]` | #12496 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12460 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=120) [RHS<=3]` | #12540, #12586 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #12786 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=80, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #12619, #12652, #12667, #12669, #12677, #12690, #12759, #12761, #12763, #12828, #12859, #12925, #12963, #12971, #12983, #12984, #13017, #13024, #13031, #13243, #13245, #13334, #13366, #13409, #13446 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=MATERIAL, soglia 0 | #13160 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #12621, #12813, #12922, #13014, #13167 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #12622 `MATERIAL <- (CLEAR-G<=15, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #12623, #13471 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12861 `MATERIAL <- (ERECTED<=15, LANES<=0.9, LENGTH<=150, LOCATION<=3) [RHS<=0]` | #12633, #12642, #12701, #12959, #13272, #13441, #13442 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #12638 `MATERIAL <- (ERECTED<=11, LENGTH<=150, LOCATION<=6, PURPOSE<=7, REL-L<=1) [RHS<=0]` | #12641, #12774, #12888, #12900, #13012, #13204, #13295, #13391, #13392 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #12817 `MATERIAL <- (LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=11, T-OR-D<=15) [RHS<=0]` | #12653, #12697, #12947, #13386, #13388, #13389 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #13094 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #12660, #12678, #12717, #12718, #12741, #12743, #12744, #12745, #12750, #12751, #12842, #12843, #12845, #12891, #12924, #12996, #13027, #13102, #13103, #13104, #13105, #13106, #13107, #13151, #13153, #13321, #13354, #13387 | condizione ridondante × 28 |
| RHS=MATERIAL, soglia 0 | #12940 `MATERIAL <- (ID<=1, LENGTH<=150, LOCATION<=4, TYPE<=5) [RHS<=0]` | #12663, #12881, #12933, #12964, #13080, #13131, #13171, #13197, #13222, #13285, #13448 | condizione ridondante × 11 |
| RHS=MATERIAL, soglia 0 | #12671 `MATERIAL <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=5) [RHS<=0]` | #12673, #13432 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13149 `MATERIAL <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=0]` | #12672, #13150, #13192, #13273, #13317, #13431, #13437 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12777 `MATERIAL <- (LANES<=1.5, LENGTH<=150, REL-L<=15, SPAN<=5, TYPE<=3) [RHS<=0]` | #12679, #12740, #12827, #12829, #12831, #12846, #12993, #12994, #12995, #13050, #13052, #13055, #13065, #13066, #13141, #13142, #13227, #13246, #13248, #13249, #13271, #13372, #13373, #13374, #13410, #13422, #13429 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 13 |
| RHS=MATERIAL, soglia 0 | #12713 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #12699, #12772, #12920, #12926, #12931, #13064, #13173, #13189, #13220, #13352, #13439, #13481 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12705 `MATERIAL <- (ERECTED<=15, LENGTH<=150, LOCATION<=1, TYPE<=5) [RHS<=0]` | #12910, #13163 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12706 `MATERIAL <- (ERECTED<=13, LENGTH<=150, LOCATION<=6, TYPE<=5) [RHS<=0]` | #12814, #12815, #12816, #13002, #13003, #13085 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #12719 `MATERIAL <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #12721, #12950, #13376, #13444, #13466 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12989 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=7, RIVER<=11, SPAN<=5) [RHS<=0]` | #12765, #12965, #13228 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12833 `MATERIAL <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=0]` | #12768, #12941, #13112, #13145, #13179, #13452 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #12788 `MATERIAL <- (CLEAR-G<=15, LENGTH<=80, PURPOSE<=7, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=0]` | #12791, #13417 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12789 `MATERIAL <- (CLEAR-G<=15, LENGTH<=80, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=0]` | #12790 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12818 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=14, PURPOSE<=6, RIVER<=11, TYPE<=5) [RHS<=0]` | #13161 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12830 `MATERIAL <- (ERECTED<=15, LOCATION<=1, PURPOSE<=6, TYPE<=7) [RHS<=0]` | #13187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12943 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=150, TYPE<=5) [RHS<=0]` | #12880, #13232, #13233, #13287 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #12923 `MATERIAL <- (CLEAR-G<=15, LENGTH<=130, PURPOSE<=6, RIVER<=11, TYPE<=5) [RHS<=0]` | #12997, #13355 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12946 `MATERIAL <- (ERECTED<=15, LANES<=1.5, LENGTH<=150, TYPE<=3) [RHS<=0]` | #13046, #13226, #13247, #13482 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13011 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=7, SPAN<=5, TYPE<=7) [RHS<=0]` | #12978, #12980 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #13010 `MATERIAL <- (LENGTH<=70, LOCATION<=15, PURPOSE<=6, REL-L<=0, T-OR-D<=15) [RHS<=0]` | #12998, #13356 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13021 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=80, PURPOSE<=7, REL-L<=0, SPAN<=5) [RHS<=0]` | #13023 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13032 `MATERIAL <- (ID<=1, LENGTH<=80, LOCATION<=7, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #13076, #13101, #13114, #13156, #13157, #13191, #13311, #13339, #13377, #13445 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13058 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #13455 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13188 `MATERIAL <- (ERECTED<=15, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #13146, #13147, #13174, #13190, #13297, #13298, #13367, #13470 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13185 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #13456, #13457 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13646 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #13487, #13491, #13494, #13496, #13502, #13508, #13516, #13521, #13522, #13523, #13524, #13527, #13538, #13539, #13542, #13546, #13547, #13548, #13549, #13554, #13555, #13556, #13558, #13575, #13577, #13578, #13580, #13583, #13585, #13587, #13588, #13592, #13593, #13595, #13597, #13598, #13599, #13601, #13602, #13604, #13606, #13624, #13625, #13626, #13628, #13636, #13649, #13650, #13651, #13660, #13661, #13663, #13664, #13665, #13666, #13668, #13673, #13674, #13682, #13697, #13701, #13715, #13719 | condizione ridondante × 63 |
| RHS=SPAN, soglia 6 | #13497 `SPAN <- (ERECTED<=0, LANES<=1.5, LOCATION<=15) [RHS<=6]` | #13488, #13492, #13495, #13506, #13513, #13514, #13570, #13572, #13637, #13670, #13683, #13707 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=SPAN, soglia 6 | #13490 `SPAN <- (ERECTED<=15, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=15) [RHS<=6]` | #13541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13564 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #13493, #13515, #13613, #13614, #13717 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #13500 `SPAN <- (ID<=1, LENGTH<=50, PURPOSE<=6) [RHS<=6]` | #13644, #13712 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #13689 `SPAN <- (LANES<=1.5, LENGTH<=150) [RHS<=6]` | #13501, #13630, #13672 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #13629 `SPAN <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=15) [RHS<=6]` | #13507, #13517, #13561, #13562, #13574, #13619, #13620, #13635, #13639, #13654, #13657, #13671, #13675, #13681, #13684 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13544 `SPAN <- (ERECTED<=0, RIVER<=11) [RHS<=6]` | #13510, #13530, #13531, #13645, #13713, #13720, #13721 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #13511 `SPAN <- (ERECTED<=15, LENGTH<=90, RIVER<=1) [RHS<=6]` | #13518, #13618, #13653 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #13512 `SPAN <- (ERECTED<=15, LENGTH<=80, RIVER<=13) [RHS<=6]` | #13533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13525 `SPAN <- (ERECTED<=9, LENGTH<=90, TYPE<=5) [RHS<=6]` | #13526, #13568, #13622, #13659 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #13656 `SPAN <- (ID<=1, LENGTH<=90, TYPE<=5) [RHS<=6]` | #13528, #13543, #13557, #13607, #13608, #13609, #13704, #13706, #13708 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #13722 `SPAN <- (ERECTED<=9, LENGTH<=80) [RHS<=6]` | #13532, #13567, #13642, #13711 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #13534 `SPAN <- (ERECTED<=13, ID<=1, LENGTH<=90) [RHS<=6]` | #13536, #13537 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13724 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=3, REL-L<=15, TYPE<=5) [RHS<=6]` | #13550, #13563, #13581, #13590, #13591, #13600, #13603, #13632, #13633, #13648, #13669, #13676, #13677 | condizione ridondante × 13 |
| RHS=SPAN, soglia 6 | #13566 `SPAN <- (ERECTED<=15, ID<=3, LENGTH<=90, LOCATION<=15) [RHS<=6]` | #13551, #13621, #13658 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #13571 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=15) [RHS<=6]` | #13695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13579 `SPAN <- (ERECTED<=15, LENGTH<=90, LOCATION<=15, REL-L<=1) [RHS<=6]` | #13576, #13641, #13694 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13596 `SPAN <- (LOCATION<=0, MATERIAL<=4, PURPOSE<=7, T-OR-D<=15, TYPE<=7) [RHS<=6]` | #13640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13687 `SPAN <- (ID<=1, LENGTH<=90, LOCATION<=15, T-OR-D<=15) [RHS<=6]` | #13692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13693 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=3, REL-L<=1) [RHS<=6]` | #13703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 4 | #13733 `SPAN <- (ERECTED<=0, LENGTH<=120) [RHS<=4]` | #13726, #13728, #13732 | condizione ridondante × 3 |
| RHS=SPAN, soglia 4 | #13729 `SPAN <- (ERECTED<=1, ID<=1, LENGTH<=70) [RHS<=4]` | #13727, #13730, #13731 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #13734 `SPAN <- (ERECTED<=13, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=15) [RHS<=0]` | #13809, #13853, #13997 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #13768 `SPAN <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=0]` | #13737, #13738, #13739, #13740, #13745, #13746, #13747, #13748, #13751, #13753, #13754, #13755, #13760, #13765, #13771, #13772, #13773, #13779, #13780, #13789, #13791, #13792, #13793, #13794, #13795, #13796, #13800, #13801, #13802, #13803, #13807, #13810, #13811, #13814, #13819, #13827, #13828, #13832, #13833, #13835, #13841, #13842, #13843, #13844, #13849, #13850, #13851, #13855, #13856, #13857, #13858, #13862, #13864, #13872, #13873, #13874, #13875, #13881, #13884, #13885, #13890, #13891, #13900, #13908, #13910, #13911, #13914, #13925, #13926, #13928, #13929, #13930, #13937, #13940, #13942, #13943, #13946, #13953, #13957, #13961, #13963, #13967, #13973, #13979, #13985, #13986, #13987, #13990, #13992, #14002, #14003, #14004, #14005, #14010, #14018, #14020, #14027, #14034, #14036, #14037, #14038, #14039, #14040, #14041, #14042, #14043, #14044, #14049, #14050, #14056, #14066, #14067, #14073, #14074, #14075, #14076, #14077, #14078, #14079, #14080, #14083, #14084, #14085, #14088, #14089, #14090, #14092, #14098, #14100, #14111, #14114, #14115, #14116, #14120, #14121, #14122, #14123, #14126, #14128, #14129, #14130, #14131, #14135, #14136, #14153, #14155, #14157, #14164, #14165, #14170, #14183, #14186, #14187, #14188, #14190, #14195, #14196, #14198, #14203 | condizione ridondante × 151; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=SPAN, soglia 0 | #13761 `SPAN <- (ERECTED<=0, LENGTH<=120, RIVER<=11) [RHS<=0]` | #13756, #13757, #13781, #13798, #13805, #13836, #13871, #13877, #13878, #13887, #13899, #13917, #13962, #13998, #14006, #14008, #14057, #14069, #14070, #14094, #14095, #14147, #14160, #14173, #14179, #14189 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=SPAN, soglia 0 | #14093 `SPAN <- (ERECTED<=2, LANES<=1.5, LENGTH<=80) [RHS<=0]` | #13758, #13816, #13895, #13918, #13999, #14007, #14009, #14071, #14110, #14146, #14180 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #13964 `SPAN <- (ERECTED<=0, LANES<=0.9, LOCATION<=2) [RHS<=0]` | #13896, #13921, #13927, #13939, #13956, #13958, #13968, #13978, #14021, #14060, #14154, #14156, #14181, #14197, #14202 | condizione ridondante × 15 |
| RHS=REL-L, soglia 2 | #14205 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #14435, #14446 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14206 `REL-L <- (CLEAR-G<=15, LENGTH<=10, RIVER<=11) [RHS<=2]` | #14226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14211 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14224 `REL-L <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #14227, #14403, #14419, #14420 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14225 `REL-L <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=12) [RHS<=2]` | #14416 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14228 `REL-L <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=70, RIVER<=11) [RHS<=2]` | #14359, #14360, #14393 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #14348 `REL-L <- (LENGTH<=30, PURPOSE<=6, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14235, #14263, #14264, #14394, #14407, #14412, #14504, #14528, #14530 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14418 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=110, LOCATION<=13) [RHS<=2]` | #14262, #14347, #14516, #14551 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14307 `REL-L <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #14265, #14404, #14463, #14480, #14511, #14535, #14558 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14314 `REL-L <- (CLEAR-G<=15, LENGTH<=70, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14317 `REL-L <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #14318 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14427 `REL-L <- (CLEAR-G<=15, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #14349, #14428, #14481, #14559 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14382 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=150, RIVER<=11, SPAN<=5) [RHS<=2]` | #14448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14399 `REL-L <- (CLEAR-G<=15, LANES<=1.5, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14426 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=15) [RHS<=2]` | #14402, #14525, #14529 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14415 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=60, LOCATION<=15) [RHS<=2]` | #14417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14441 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, RIVER<=11) [RHS<=2]` | #14545, #14546 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14891 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, SPAN<=5) [RHS<=1]` | #14572, #14775, #15022 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #14653 `REL-L <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #14654, #14655, #14676, #14677, #14814, #14815, #15102 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #15241 `REL-L <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #15168, #15219, #15242, #15267, #15268, #15359, #15361, #15362, #15596, #15597, #15598, #15653, #15654, #15698, #16121, #16165, #16166, #16198 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #15374 `REL-L <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=20, LOCATION<=1) [RHS<=0]` | #15376, #16031, #16162, #16163 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #16215 `TYPE <- (T-OR-D<=15) [RHS<=8]` | #16218, #16231 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #16221 `TYPE <- (ID<=2, LOCATION<=2, REL-L<=0) [RHS<=8]` | #16225 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16307 `TYPE <- (LOCATION<=0, REL-L<=0, SPAN<=5, T-OR-D<=15) [RHS<=7]` | #16233, #16265, #16371, #16661 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16348 `TYPE <- (LANES<=1.5, LOCATION<=0, MATERIAL<=4, SPAN<=15) [RHS<=7]` | #16532, #16591, #16738 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #17103 `TYPE <- (ID<=1, LOCATION<=0, SPAN<=15) [RHS<=6]` | #16871, #16902, #16936, #17016, #17017, #17051, #17364, #17421 | condizione ridondante × 8 |
| RHS=TYPE, soglia 6 | #16924 `TYPE <- (ID<=2, LANES<=1.5, LOCATION<=0, REL-L<=0, SPAN<=15) [RHS<=6]` | #16993, #17211, #17365 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 6686 | `PURPOSE <- (SPAN<=15) [RHS<=8]` | 425 |
| 6689 | `PURPOSE <- (LOCATION<=15) [RHS<=8]` | 260 |

Copertura: Cov(A→B) = 49.76%, Cov(B→A) = 100.00%; il minimo è 49.76%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18844 a 16496 regole riduce il termine quadratico di circa **1.3 volte** ((18844/16496)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 15855 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_28_4/soglia_15/rfd_potate_bridges_28_4_soglia_15.csv`
