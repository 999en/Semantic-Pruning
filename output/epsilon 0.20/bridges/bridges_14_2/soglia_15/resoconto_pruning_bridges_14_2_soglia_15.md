# Potatura semantica delle RFD — bridges_14_2, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_bridges.csv`
- Dataset: `bridges_14_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18844 |
| RFD dopo il pruning | 17074 |
| RFD rimosse | 1770 |
| Riduzione | 9.4% |
| Gruppi (RHS, soglia RHS) | 61 |
| Cluster totali | 17074 |
| Cluster con più di una RFD | 272 |
| Cluster da una sola RFD | 16802 |
| RFD con donor set vuoto (non fuse) | 16666 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.22x |

## Lettura del risultato

La riduzione è 9.4% (1770 regole su 18844). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 272 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=MATERIAL, soglia RHS=3. Cluster di 4 regole; rappresentante scelta: #12460 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=120) [RHS<=3]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 12178 | `MATERIAL <- (CLEAR-G<=15, ID<=2, LANES<=1.5, LENGTH<=150, TYPE<=7) [RHS<=3]` | 5 | 19 | 0.0000 | 0.0000 | condizione ridondante (2 attributo/i in più del rappresentante) |
| 12460 | `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=120) [RHS<=3]` | 3 | 19 | 0.0000 | 0.0000 | **rappresentante** |

La regola #12178 ha 5 attributi LHS contro 3 di #12460, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=PURPOSE, soglia RHS=0. Cluster di 11 regole; rappresentante scelta: #7274 `PURPOSE <- (LANES<=0.9, LENGTH<=150, LOCATION<=4, REL-L<=1, TYPE<=4) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 7274 | `PURPOSE <- (LANES<=0.9, LENGTH<=150, LOCATION<=4, REL-L<=1, TYPE<=4) [RHS<=0]` | 5 | 4 | 0.6000 | 0.0000 | **rappresentante** |
| 7275 | `PURPOSE <- (LANES<=0.9, LENGTH<=150, LOCATION<=5, REL-L<=0, TYPE<=4) [RHS<=0]` | 5 | 4 | 0.6000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 7528 | `PURPOSE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=70, LOCATION<=4, REL-L<=1) [RHS<=0]` | 5 | 5 | 1.6000 | 0.2000 | sbilanciata (somma distanze 1.6000 contro 0.6000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #7274 ha la somma di distanze minima (0.6000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #7528 (1.6000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 15 | #3483 `LOCATION <- (LENGTH<=80, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=15]` | #3410, #3412, #3418, #3428, #3437, #3440, #3444, #3445, #3452, #3469, #3470, #3472, #3474, #3484, #3489, #3491, #3500, #3501, #3508, #3509, #3519, #3524, #3528, #3537, #3539, #3540, #3541, #3542, #3543 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 15 | #3461 `LOCATION <- (ERECTED<=15, ID<=1, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=15]` | #3414, #3415, #3462, #3465, #3498 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 15 | #3419 `LOCATION <- (ID<=1, LANES<=1.5, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=15) [RHS<=15]` | #3427, #3497 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 15 | #3477 `LOCATION <- (LANES<=1.5, LENGTH<=110, PURPOSE<=6, RIVER<=1) [RHS<=15]` | #3420, #3433, #3486, #3512, #3521, #3525 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 15 | #3442 `LOCATION <- (ID<=2, LENGTH<=100, REL-L<=1, RIVER<=11, TYPE<=4) [RHS<=15]` | #3523 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3460 `LOCATION <- (LENGTH<=30, RIVER<=1, TYPE<=6) [RHS<=15]` | #3479, #3532 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3507 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=100, REL-L<=0, RIVER<=11, TYPE<=6) [RHS<=15]` | #3544 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3548 `LOCATION <- (ID<=2, LENGTH<=70, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=14]` | #3572 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3550 `LOCATION <- (ERECTED<=6, LANES<=1.5, RIVER<=1, SPAN<=5) [RHS<=14]` | #3601 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3553 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=120, PURPOSE<=6, REL-L<=15) [RHS<=14]` | #3581, #3589, #3596 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 14 | #3558 `LOCATION <- (ERECTED<=15, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=14]` | #3557, #3591 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3567 `LOCATION <- (ERECTED<=7, LENGTH<=110, REL-L<=1, RIVER<=1) [RHS<=14]` | #3562 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3582 `LOCATION <- (ID<=2, LENGTH<=30, RIVER<=1, TYPE<=6) [RHS<=14]` | #3607 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3615 `LOCATION <- (ERECTED<=2, LANES<=1.5, RIVER<=1) [RHS<=13]` | #3685 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3616 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=110, REL-L<=0, SPAN<=5) [RHS<=13]` | #3640 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3623 `LOCATION <- (ERECTED<=12, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=13]` | #3637, #3639, #3687, #3723 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3648 `LOCATION <- (ID<=2, LENGTH<=20, RIVER<=11, TYPE<=6) [RHS<=13]` | #3683, #3708 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3669 `LOCATION <- (LENGTH<=100, REL-L<=1, RIVER<=11, TYPE<=4) [RHS<=13]` | #3661, #3692, #3717 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 13 | #3673 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=0.9, LENGTH<=110, REL-L<=0, TYPE<=7) [RHS<=13]` | #3672 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3679 `LOCATION <- (ID<=1, LANES<=1.5, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=15, TYPE<=7) [RHS<=13]` | #3691, #3718 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #3738 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1, T-OR-D<=15) [RHS<=12]` | #3986 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3807 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1, TYPE<=5) [RHS<=12]` | #3740, #3741, #3742, #3748, #3749, #3766, #3767, #3797, #3800, #3813, #3823, #3834, #3835, #3841, #3842, #3843, #3873, #3896, #3897, #3898, #3911, #3917, #3940, #3941, #3974, #3990, #3995, #3998, #3999, #4006, #4007, #4022, #4045, #4057, #4060 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #3971 `LOCATION <- (ERECTED<=7, LENGTH<=100, REL-L<=1, RIVER<=1) [RHS<=12]` | #3782, #3783, #3923, #4019 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3838 `LOCATION <- (LANES<=1.5, LENGTH<=110, PURPOSE<=6, RIVER<=1, T-OR-D<=15) [RHS<=12]` | #3814, #3839, #3855, #3867, #3978, #4005, #4043, #4044 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3852 `LOCATION <- (LANES<=1.5, LENGTH<=110, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=12]` | #4033 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #4017 `LOCATION <- (ERECTED<=12, LANES<=1.5, LENGTH<=150, RIVER<=1) [RHS<=12]` | #3859, #4018 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3921 `LOCATION <- (ERECTED<=1, LANES<=1.5, RIVER<=1, SPAN<=15) [RHS<=12]` | #3970 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #4048 `LOCATION <- (LENGTH<=100, REL-L<=1, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=12]` | #4008 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4070 `LOCATION <- (ID<=1, LENGTH<=90, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #4118, #4165, #4190, #4204 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4074 `LOCATION <- (ID<=1, LANES<=1.5, PURPOSE<=6, REL-L<=15, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=11]` | #4095, #4161 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4109 `LOCATION <- (LANES<=1.5, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=11]` | #4173 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4116 `LOCATION <- (ERECTED<=4, LENGTH<=150, REL-L<=1, RIVER<=1) [RHS<=11]` | #4117, #4122 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4131 `LOCATION <- (ERECTED<=5, LANES<=1.5, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=11]` | #4194 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4144 `LOCATION <- (ID<=1, LENGTH<=100, RIVER<=11, TYPE<=5) [RHS<=11]` | #4141, #4169 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 10 | #4250 `LOCATION <- (ID<=1, LANES<=1.5, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=10]` | #4251 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #4258 `LOCATION <- (ID<=2, LANES<=1.5, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=10]` | #4263 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 9 | #4274 `LOCATION <- (LANES<=1.5, LENGTH<=20, RIVER<=11) [RHS<=9]` | #4267, #4270, #4275 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4297 `LOCATION <- (LANES<=1.5, LENGTH<=50, RIVER<=1, T-OR-D<=15) [RHS<=8]` | #4387 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #4334 `LOCATION <- (LANES<=1.5, LENGTH<=70, MATERIAL<=4, REL-L<=0, TYPE<=5) [RHS<=8]` | #4315 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #4319 `LOCATION <- (ID<=1, LENGTH<=110, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #4320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4385 `LOCATION <- (LANES<=1.5, LENGTH<=150, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=8]` | #4328, #4403 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #4424 `LOCATION <- (LANES<=1.5, LENGTH<=40, RIVER<=1, T-OR-D<=15) [RHS<=7]` | #4425, #4521, #4564, #4739, #4740 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #4431 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=110, REL-L<=0, RIVER<=1, T-OR-D<=15) [RHS<=7]` | #4432, #4485, #4571, #4747, #4795 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=LOCATION, soglia 7 | #4570 `LOCATION <- (LENGTH<=110, REL-L<=0, RIVER<=1, TYPE<=4) [RHS<=7]` | #4433, #4561, #4763 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #4436 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=110, RIVER<=11, TYPE<=5) [RHS<=7]` | #4445, #4472, #4799 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #4442 `LOCATION <- (ID<=1, LENGTH<=100, MATERIAL<=4, RIVER<=11, TYPE<=4) [RHS<=7]` | #4451, #4473, #4504, #4525, #4552, #4658, #4713, #4753, #4773, #4798 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #4489 `LOCATION <- (LANES<=1.5, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | #4443, #4466, #4469, #4471, #4494, #4496, #4543, #4547, #4553, #4587, #4590, #4591, #4614, #4642, #4655, #4660, #4675, #4685, #4708, #4724, #4726, #4728, #4737, #4749, #4762, #4770 | condizione ridondante × 26 |
| RHS=LOCATION, soglia 7 | #4447 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #4453, #4459, #4500, #4579, #4580, #4588, #4589, #4627, #4690, #4744, #4769, #4778 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4478 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=110, RIVER<=1) [RHS<=7]` | #4596 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #4569 `LOCATION <- (LENGTH<=100, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=7]` | #4555 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #4867 `LOCATION <- (LANES<=1.5, LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=6]` | #4814, #4825, #4832, #4841, #4866, #4880, #4889, #4900, #4914, #4948, #4949, #4956, #4980, #4990, #4992, #5052, #5054, #5092, #5095, #5097, #5099, #5102, #5107, #5125, #5130, #5194, #5219, #5230, #5232, #5237, #5257, #5260, #5261 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 6 | #4896 `LOCATION <- (ID<=2, LENGTH<=100, REL-L<=0, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=6]` | #4842, #4877, #4902, #4942, #4950, #5090, #5094, #5098, #5123, #5127, #5129, #5175, #5176, #5193, #5195, #5229, #5231, #5258, #5281, #5282, #5285, #5286 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #4901 `LOCATION <- (ID<=2, LENGTH<=110, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=6]` | #5096, #5128, #5197 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 6 | #5220 `LOCATION <- (ERECTED<=10, LANES<=1.5, LENGTH<=90, RIVER<=1) [RHS<=6]` | #5005 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #5055 `LOCATION <- (CLEAR-G<=15, ERECTED<=8, LANES<=1.5, LENGTH<=150, REL-L<=0, TYPE<=5) [RHS<=6]` | #5190, #5204 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 6 | #5141 `LOCATION <- (CLEAR-G<=15, ID<=2, LANES<=1.5, LENGTH<=110, REL-L<=0, RIVER<=1, SPAN<=5, T-OR-D<=15) [RHS<=6]` | #5192 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #5486 `LOCATION <- (ERECTED<=13, LENGTH<=20, RIVER<=11) [RHS<=4]` | #5624, #5704, #5720 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 8 | #6682 `PURPOSE <- (T-OR-D<=15) [RHS<=8]` | #6681, #6683, #6686, #6687, #6688, #6690, #6691 | sbilanciata × 7 |
| RHS=PURPOSE, soglia 7 | #6696 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #6745, #6786, #6893 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6697 `PURPOSE <- (LENGTH<=40, SPAN<=5, TYPE<=4) [RHS<=7]` | #6740 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6917 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #6709, #6830, #6886 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #6822 `PURPOSE <- (LENGTH<=20, LOCATION<=0) [RHS<=7]` | #6717, #6750 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6783 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #6762, #6767, #6768, #6813, #6909, #6919 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #6887 `PURPOSE <- (LENGTH<=40, REL-L<=1, TYPE<=4) [RHS<=7]` | #6850 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6857 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #6851 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #7008 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=150, LOCATION<=4) [RHS<=0]` | #7305, #7531, #7819 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #7796 `PURPOSE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=70, LOCATION<=3) [RHS<=0]` | #7021 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #7333 `PURPOSE <- (LANES<=1.5, LENGTH<=80, LOCATION<=0) [RHS<=0]` | #7022, #7023, #7176, #7183, #7253, #7465, #7480, #7508, #7518, #7670, #7743, #7794, #7847 | condizione ridondante × 13 |
| RHS=PURPOSE, soglia 0 | #7274 `PURPOSE <- (LANES<=0.9, LENGTH<=150, LOCATION<=4, REL-L<=1, TYPE<=4) [RHS<=0]` | #7066, #7222, #7275, #7277, #7278, #7281, #7328, #7463, #7528, #7768 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4; sbilanciata × 1 |
| RHS=PURPOSE, soglia 0 | #7287 `PURPOSE <- (ID<=1, LENGTH<=40, LOCATION<=5, MATERIAL<=2) [RHS<=0]` | #7158, #7205, #7353, #7371, #7394, #7486, #7536, #7545, #7596, #7637, #7651, #7652, #7657, #7749, #7752, #7811, #7813, #7851, #7852 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7251 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #7181, #7845 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7334 `PURPOSE <- (LANES<=0.9, LENGTH<=150, LOCATION<=0) [RHS<=0]` | #7235, #7308, #7468, #7481, #7559, #7727, #7787, #7789, #7797, #7848 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7280 `PURPOSE <- (LANES<=1.5, LENGTH<=40, LOCATION<=4, REL-L<=1, TYPE<=4) [RHS<=0]` | #7282, #7330 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #7842 `PURPOSE <- (LANES<=0.9, LENGTH<=150, LOCATION<=2, TYPE<=4) [RHS<=0]` | #7454, #7464, #7766, #7767, #7828, #7843 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 0 | #8056 `LENGTH <- (ERECTED<=15, LOCATION<=0, MATERIAL<=2, PURPOSE<=6, T-OR-D<=15) [RHS<=0]` | #8057, #8071, #8084, #8097, #8120, #8136 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 1 | #8236 `LANES <- (ERECTED<=15, LENGTH<=20, RIVER<=11, T-OR-D<=15, TYPE<=7) [RHS<=1]` | #8307, #8419, #8523, #8524, #8649 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 1 | #8262 `LANES <- (CLEAR-G<=15, ERECTED<=0, ID<=2, LOCATION<=1, T-OR-D<=15, TYPE<=7) [RHS<=1]` | #8273, #8478, #8664, #8665, #8676, #8677 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 1 | #8318 `LANES <- (CLEAR-G<=15, ERECTED<=9, LENGTH<=70, LOCATION<=6) [RHS<=1]` | #8320, #8440, #8536, #8603, #8638, #8639, #8642, #8643, #8659, #8723, #8726 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8730 `LANES <- (ERECTED<=13, LOCATION<=0, T-OR-D<=15) [RHS<=1]` | #8545, #8605, #8614, #8619 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #9886 `LANES <- (CLEAR-G<=15, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #8782, #8843, #8894, #8924, #8925, #9178, #9590, #9801, #10014, #10035, #10113, #10258 | condizione ridondante × 12 |
| RHS=LANES, soglia 0 | #9689 `LANES <- (CLEAR-G<=15, ERECTED<=9, LENGTH<=90, LOCATION<=6, TYPE<=5) [RHS<=0]` | #8810, #8825, #8826, #8867, #8868, #8884, #8885, #8968, #9014, #9015, #9393, #9394, #9395, #9396, #9397, #9398, #9399, #9472, #9545, #9667, #9668, #9669, #9670, #9690, #9691, #9692, #9764, #9765, #9766, #9767, #9768, #9769, #9775, #9776, #9777, #9778, #9793, #9842, #9858, #9883, #9884, #9922, #9974, #10020, #10021, #10068, #10069, #10070, #10071, #10146, #10283, #10289, #10411, #10413, #10416 | condizione ridondante × 48; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=LANES, soglia 0 | #8893 `LANES <- (CLEAR-G<=15, ERECTED<=0, ID<=2, LOCATION<=12, REL-L<=0, T-OR-D<=15) [RHS<=0]` | #8960, #9020, #9272, #9649, #9761, #10182, #10185, #10205, #10208, #10267, #10430 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LANES, soglia 0 | #8920 `LANES <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #9031, #9370, #9474 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #9161 `LANES <- (ERECTED<=15, LENGTH<=20, MATERIAL<=2, RIVER<=11, T-OR-D<=15) [RHS<=0]` | #9017, #9162, #9197, #9685, #9865, #10091, #10229, #10314 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #9019 `LANES <- (CLEAR-G<=15, ERECTED<=1, ID<=1, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=0]` | #9433, #9663, #9779, #9914, #10012, #10080 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #9662 `LANES <- (CLEAR-G<=15, ERECTED<=1, REL-L<=1, RIVER<=1, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=0]` | #9051 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #9794 `LANES <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=2, REL-L<=0, T-OR-D<=15) [RHS<=0]` | #9120, #9495, #9760, #10183, #10204, #10206, #10209, #10266, #10372, #10418, #10458 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #10423 `LANES <- (ERECTED<=13, LOCATION<=0, PURPOSE<=7, T-OR-D<=15) [RHS<=0]` | #9227, #9334, #9473, #9746, #10424 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #10265 `LANES <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=1, T-OR-D<=15, TYPE<=7) [RHS<=0]` | #9233, #9449, #9647, #9648, #9988, #9989, #10013, #10180, #10181, #10202, #10203, #10207 | condizione ridondante × 12 |
| RHS=LANES, soglia 0 | #9408 `LANES <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #9597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #9715 `LANES <- (CLEAR-G<=15, ERECTED<=1, LOCATION<=14, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=0]` | #10410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11615 `T-OR-D <- (ERECTED<=3, LENGTH<=150, REL-L<=1) [RHS<=0]` | #11238, #11271, #11275, #11291, #11292, #11308, #11309, #11324, #11356, #11367, #11369, #11381, #11391, #11392, #11404, #11440, #11448, #11472, #11495, #11502, #11520, #11521, #11532, #11533, #11546, #11586, #11746, #11747, #11750, #11844, #11872, #11876, #11908, #11935, #11976, #11978 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11241 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #11246, #11247, #11248, #11249, #11251, #11254, #11266, #11268, #11272, #11276, #11283, #11284, #11285, #11286, #11289, #11314, #11315, #11316, #11317, #11318, #11319, #11320, #11322, #11323, #11341, #11343, #11345, #11347, #11348, #11359, #11360, #11361, #11363, #11370, #11375, #11377, #11379, #11382, #11395, #11398, #11399, #11401, #11409, #11411, #11423, #11424, #11425, #11426, #11427, #11432, #11447, #11449, #11450, #11455, #11459, #11461, #11463, #11471, #11473, #11474, #11475, #11480, #11481, #11482, #11483, #11488, #11489, #11492, #11493, #11497, #11498, #11499, #11500, #11505, #11510, #11511, #11512, #11519, #11534, #11535, #11539, #11540, #11541, #11542, #11543, #11545, #11549, #11551, #11556, #11558, #11561, #11562, #11564, #11571, #11572, #11573, #11574, #11575, #11599, #11600, #11613, #11616, #11617, #11618, #11624, #11625, #11634, #11641, #11643, #11649, #11655, #11661, #11662, #11673, #11679, #11689, #11690, #11691, #11692, #11702, #11707, #11719, #11725, #11726, #11734, #11738, #11744, #11745, #11748, #11751, #11752, #11753, #11759, #11760, #11761, #11764, #11768, #11770, #11792, #11793, #11794, #11800, #11802, #11803, #11804, #11805, #11806, #11807, #11808, #11818, #11821, #11828, #11829, #11836, #11849, #11854, #11859, #11861, #11871, #11879, #11889, #11891, #11897, #11906, #11936, #11940, #11941, #11948, #11959, #11967, #11970, #11975, #11988, #12002 | condizione ridondante × 168; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=T-OR-D, soglia 0 | #11728 `T-OR-D <- (ERECTED<=7, LENGTH<=150, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #11245, #11336, #11421, #11621, #11652, #11666, #11668, #11671, #11720, #11721, #11727, #11958 | condizione ridondante × 12 |
| RHS=T-OR-D, soglia 0 | #11344 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=150, RIVER<=11) [RHS<=0]` | #11250, #11263, #11267, #11269, #11273, #11277, #11288, #11312, #11346, #11355, #11357, #11358, #11362, #11368, #11376, #11380, #11397, #11400, #11410, #11412, #11430, #11454, #11458, #11460, #11462, #11477, #11485, #11504, #11506, #11522, #11544, #11548, #11550, #11553, #11559, #11560, #11563, #11566, #11584, #11587, #11626, #11640, #11646, #11653, #11701, #11733, #11763, #11765, #11791, #11801, #11831, #11842, #11857, #11877, #11894, #11918, #11938, #11982, #12008, #12011, #12016, #12019 | condizione ridondante × 48; a parità di distanza, si tiene la prima nell'ordine del file × 14 |
| RHS=T-OR-D, soglia 0 | #11884 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=2, SPAN<=5) [RHS<=0]` | #11303, #11567, #11769, #11903, #11919, #11937, #11997, #12015 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11565 `T-OR-D <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=10, TYPE<=5) [RHS<=0]` | #11304, #11352, #11899 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11457 `T-OR-D <- (LANES<=1.5, LENGTH<=130, RIVER<=1, TYPE<=5) [RHS<=0]` | #11378, #11416, #11417, #11478, #11547, #11790, #11902, #11921, #11934 | condizione ridondante × 9 |
| RHS=T-OR-D, soglia 0 | #11453 `T-OR-D <- (LANES<=1.5, LENGTH<=150, RIVER<=1, TYPE<=4) [RHS<=0]` | #11476, #11766, #11767, #11917, #12014 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11494 `T-OR-D <- (ERECTED<=7, LENGTH<=150, REL-L<=0, SPAN<=5) [RHS<=0]` | #11585, #11601, #11623, #11809, #11820, #11907, #11922 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #12017 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=3, TYPE<=5) [RHS<=0]` | #11568, #11920 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11755 `T-OR-D <- (CLEAR-G<=15, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #11994 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11852 `T-OR-D <- (LENGTH<=40, LOCATION<=15, REL-L<=1, TYPE<=5) [RHS<=0]` | #11777, #11799, #11815, #11834, #11835, #11837, #11858, #11870, #11878, #11888, #11890, #11893, #11898, #11929, #11951, #11964, #11969, #11974, #11977, #11983, #11999, #12000 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 5 | #12022 `MATERIAL <- (ERECTED<=6, LOCATION<=14) [RHS<=5]` | #12021 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #12024 `MATERIAL <- (T-OR-D<=15) [RHS<=5]` | #12025, #12028 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #12029 `MATERIAL <- (ID<=1, LOCATION<=0) [RHS<=5]` | #12035 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #12036 `MATERIAL <- (CLEAR-G<=15, ID<=1, LOCATION<=2) [RHS<=5]` | #12033 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12200 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #12041, #12140 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12374 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, SPAN<=5) [RHS<=3]` | #12047, #12099, #12202, #12240, #12293, #12307 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #12233 `MATERIAL <- (ERECTED<=3, LANES<=1.5, LENGTH<=80) [RHS<=3]` | #12057, #12059, #12060, #12326, #12450 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #12242 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=14, PURPOSE<=6) [RHS<=3]` | #12062, #12243 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12172 `MATERIAL <- (ERECTED<=15, LANES<=0.9, LENGTH<=70, LOCATION<=15) [RHS<=3]` | #12063, #12065, #12069, #12507, #12563 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #12189 `MATERIAL <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=150, LOCATION<=6, SPAN<=5) [RHS<=3]` | #12079, #12558 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12355 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=1) [RHS<=3]` | #12091, #12201, #12594 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12143 `MATERIAL <- (ERECTED<=7, LENGTH<=80, LOCATION<=6) [RHS<=3]` | #12103, #12122, #12123, #12124, #12125, #12126, #12130, #12141, #12147, #12171, #12190, #12194, #12195, #12197, #12247, #12257, #12304, #12316, #12317, #12318, #12345, #12346, #12485, #12508, #12509, #12525, #12526, #12542, #12553, #12554, #12564, #12571, #12572, #12575, #12592 | condizione ridondante × 35 |
| RHS=MATERIAL, soglia 3 | #12238 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, PURPOSE<=6, RIVER<=11, SPAN<=3) [RHS<=3]` | #12111, #12239, #12422, #12423 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12114 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, SPAN<=3) [RHS<=3]` | #12449 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12115 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, RIVER<=11, SPAN<=5) [RHS<=3]` | #12220, #12282 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #12170 `MATERIAL <- (ERECTED<=7, LANES<=1.5, LENGTH<=80, LOCATION<=15) [RHS<=3]` | #12173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12183 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=110, LOCATION<=10) [RHS<=3]` | #12174, #12369 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12460 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=120) [RHS<=3]` | #12178, #12371, #12540 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12196 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=130, RIVER<=11) [RHS<=3]` | #12181, #12319, #12322, #12448, #12585, #12586, #12587 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #12203 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=150, LOCATION<=7, SPAN<=5) [RHS<=3]` | #12354, #12556 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12235 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=140) [RHS<=3]` | #12217, #12236, #12337, #12338, #12566, #12568 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12467 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=6, SPAN<=3) [RHS<=3]` | #12241, #12391, #12421 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12390 `MATERIAL <- (CLEAR-G<=15, ERECTED<=15, LANES<=1.5, LENGTH<=150, RIVER<=11) [RHS<=3]` | #12584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12454 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=110, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #12530 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12597 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, TYPE<=7) [RHS<=3]` | #12471 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12923 `MATERIAL <- (CLEAR-G<=15, LENGTH<=130, PURPOSE<=6, RIVER<=11, TYPE<=5) [RHS<=0]` | #12603, #12818, #13161 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #12610 `MATERIAL <- (ERECTED<=0, LENGTH<=150, SPAN<=3) [RHS<=0]` | #12794, #12920, #13064, #13071, #13123, #13275, #13351, #13353, #13378, #13438, #13481 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12611 `MATERIAL <- (ERECTED<=1, LENGTH<=110, SPAN<=3) [RHS<=0]` | #12655, #12795, #12985, #12986, #12987, #13122, #13296, #13447, #13449, #13453 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #13028 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #12646, #12699, #12700, #12701, #12705, #12706, #12793, #12814, #12816, #12861, #12906, #12910, #12959, #13085, #13089, #13093, #13128, #13232, #13272, #13441, #13463 | condizione ridondante × 21 |
| RHS=MATERIAL, soglia 0 | #13120 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=130, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #12656, #12740, #13237 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #12659 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=4, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #12661, #12662 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12741 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #12660, #12924, #12953, #13121 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #12824 `MATERIAL <- (ERECTED<=1, LENGTH<=110, LOCATION<=15) [RHS<=0]` | #12664, #12676, #12860, #12938, #13095, #13212, #13331, #13448 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13163 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=1, TYPE<=5) [RHS<=0]` | #12757, #12811, #13043, #13230 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #12862 `MATERIAL <- (ERECTED<=6, LANES<=0.9, LENGTH<=150, LOCATION<=15) [RHS<=0]` | #12815, #13381, #13443 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #12830 `MATERIAL <- (ERECTED<=15, LOCATION<=1, PURPOSE<=6, TYPE<=7) [RHS<=0]` | #12905, #12908, #12911, #12999, #13072, #13088, #13091, #13127, #13131, #13187, #13188, #13259, #13382, #13442 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=MATERIAL, soglia 0 | #13415 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=130, TYPE<=5) [RHS<=0]` | #12880, #13170, #13271 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #12941 `MATERIAL <- (ERECTED<=6, LANES<=0.9, LENGTH<=150, TYPE<=7) [RHS<=0]` | #13357 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12943 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=150, TYPE<=5) [RHS<=0]` | #13233, #13287, #13358 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #13058 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #12978, #12980, #12989, #13011, #13228 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #13168 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=80, LOCATION<=3, PURPOSE<=7) [RHS<=0]` | #13267, #13433, #13468 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13298 `MATERIAL <- (ERECTED<=15, ID<=1, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #13439 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13487 `SPAN <- (ERECTED<=4, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=1, T-OR-D<=15) [RHS<=6]` | #13697 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13514 `SPAN <- (LENGTH<=140, LOCATION<=3, REL-L<=0) [RHS<=6]` | #13488, #13492, #13572 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #13490 `SPAN <- (ERECTED<=15, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=15) [RHS<=6]` | #13541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13499 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=1) [RHS<=6]` | #13491, #13495, #13506, #13508, #13518, #13542, #13549, #13570, #13576, #13582, #13583, #13586, #13592, #13606, #13621, #13623, #13627, #13653, #13667, #13673, #13682, #13685, #13691, #13699, #13701 | condizione ridondante × 25 |
| RHS=SPAN, soglia 6 | #13564 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #13493, #13515, #13569 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #13646 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #13497, #13516, #13517, #13528, #13577, #13578, #13587, #13636 | condizione ridondante × 8 |
| RHS=SPAN, soglia 6 | #13498 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=1) [RHS<=6]` | #13588, #13694 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13716 `SPAN <- (LENGTH<=20, PURPOSE<=6) [RHS<=6]` | #13500, #13531, #13567, #13711, #13712, #13713, #13720, #13721 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #13501 `SPAN <- (ID<=1, LENGTH<=150, PURPOSE<=6, TYPE<=7) [RHS<=6]` | #13630 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13629 `SPAN <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=15) [RHS<=6]` | #13507, #13561, #13562, #13574, #13635, #13671 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13509 `SPAN <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #13529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13536 `SPAN <- (ERECTED<=3, ID<=1, LANES<=1.5, PURPOSE<=6, REL-L<=1, RIVER<=11) [RHS<=6]` | #13510, #13537, #13609, #13645, #13672, #13677 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #13512 `SPAN <- (ERECTED<=15, LENGTH<=80, RIVER<=13) [RHS<=6]` | #13511, #13533, #13566, #13584 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13614 `SPAN <- (LENGTH<=20, LOCATION<=2) [RHS<=6]` | #13513 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13619 `SPAN <- (ERECTED<=5, ID<=1, LANES<=0.9, LOCATION<=2, REL-L<=15) [RHS<=6]` | #13526, #13591, #13637, #13658, #13674, #13683 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #13527 `SPAN <- (ERECTED<=6, LANES<=1.5, LOCATION<=3, PURPOSE<=6, RIVER<=13, T-OR-D<=15) [RHS<=6]` | #13590, #13648 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13530 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=11) [RHS<=6]` | #13628, #13719 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13722 `SPAN <- (ERECTED<=9, LENGTH<=80) [RHS<=6]` | #13532, #13723 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13650 `SPAN <- (ERECTED<=2, LOCATION<=4, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=6]` | #13551, #13676 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13553 `SPAN <- (CLEAR-G<=15, LOCATION<=0, PURPOSE<=5, T-OR-D<=15, TYPE<=7) [RHS<=6]` | #13610 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13560 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #13573, #13644, #13655 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #13571 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=15) [RHS<=6]` | #13695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13642 `SPAN <- (ERECTED<=13, LENGTH<=80, REL-L<=1) [RHS<=6]` | #13579, #13643, #13702, #13704, #13705, #13706 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13613 `SPAN <- (LENGTH<=140, LOCATION<=1) [RHS<=6]` | #13670, #13707, #13717 | condizione ridondante × 3 |
| RHS=SPAN, soglia 4 | #13729 `SPAN <- (ERECTED<=1, ID<=1, LENGTH<=70) [RHS<=4]` | #13727 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #13734 `SPAN <- (ERECTED<=13, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=15) [RHS<=0]` | #13809, #13853, #13997 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #13797 `SPAN <- (CLEAR-G<=15, ERECTED<=6, LANES<=1.5, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #13752, #13860, #13861, #13863, #13924, #13975, #13982, #13995, #14025, #14063, #14086, #14091, #14101, #14124, #14182 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #13777 `SPAN <- (CLEAR-G<=15, ID<=1, LENGTH<=0, REL-L<=0, TYPE<=7) [RHS<=0]` | #13980 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #14199 `SPAN <- (ERECTED<=1, LENGTH<=30) [RHS<=0]` | #13781, #13798, #13816, #13962, #14007, #14009, #14033, #14057, #14093, #14094, #14095, #14160, #14180 | condizione ridondante × 13 |
| RHS=SPAN, soglia 0 | #14185 `SPAN <- (ID<=1, LENGTH<=0, LOCATION<=1) [RHS<=0]` | #13782, #13826, #13831, #13888, #13919, #13955, #13960, #13989, #14000, #14045, #14052, #14109, #14133, #14144 | condizione ridondante × 14 |
| RHS=SPAN, soglia 0 | #13789 `SPAN <- (ERECTED<=0, LOCATION<=4, T-OR-D<=15, TYPE<=4) [RHS<=0]` | #13796, #13856, #13872, #13873, #13884, #13885, #13961, #14092, #14100, #14123, #14153 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #13896 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=12, T-OR-D<=15) [RHS<=0]` | #14060, #14154 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14205 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #14435, #14446 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14436 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #14207, #14208, #14319, #14334, #14414, #14503, #14554 | condizione ridondante × 7 |
| RHS=REL-L, soglia 2 | #14209 `REL-L <- (LENGTH<=150, LOCATION<=14, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #14311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14340 `REL-L <- (LENGTH<=110, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #14210, #14240, #14320, #14447, #14486, #14524, #14553 | condizione ridondante × 7 |
| RHS=REL-L, soglia 2 | #14211 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14212 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14244, #14297 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14357 `REL-L <- (ERECTED<=15, ID<=1, MATERIAL<=4, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14213, #14450, #14471 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14215 `REL-L <- (ERECTED<=15, LOCATION<=11, MATERIAL<=4, PURPOSE<=6, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14367 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14434 `REL-L <- (ERECTED<=8, LOCATION<=15, PURPOSE<=6, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14216 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14220 `REL-L <- (LENGTH<=30, LOCATION<=15, TYPE<=5) [RHS<=2]` | #14221, #14222, #14280, #14282, #14290, #14303, #14304, #14330, #14353, #14374, #14405, #14453, #14476, #14564, #14565 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #14229 `REL-L <- (ERECTED<=7, LENGTH<=70, RIVER<=11) [RHS<=2]` | #14223, #14306, #14308, #14384, #14532 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14224 `REL-L <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #14403, #14419 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14227 `REL-L <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=4) [RHS<=2]` | #14420 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14228 `REL-L <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=70, RIVER<=11) [RHS<=2]` | #14372, #14467 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14232 `REL-L <- (ID<=2, LENGTH<=40, RIVER<=11, SPAN<=5, TYPE<=7) [RHS<=2]` | #14445 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14396 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=15, PURPOSE<=6, SPAN<=15) [RHS<=2]` | #14233, #14411, #14499 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14239 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14236, #14245, #14480, #14511, #14558 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #14385 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #14237, #14241, #14247, #14329, #14361, #14397, #14452, #14496 | condizione ridondante × 8 |
| RHS=REL-L, soglia 2 | #14238 `REL-L <- (LENGTH<=150, MATERIAL<=4, PURPOSE<=6, TYPE<=4) [RHS<=2]` | #14473, #14493 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14243 `REL-L <- (ERECTED<=15, LENGTH<=70, PURPOSE<=7, RIVER<=11) [RHS<=2]` | #14269, #14328, #14391, #14472, #14494 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14313 `REL-L <- (ERECTED<=15, ID<=1, SPAN<=5, TYPE<=4) [RHS<=2]` | #14251, #14252, #14517 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14253 `REL-L <- (LANES<=1.5, LENGTH<=70, MATERIAL<=4, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #14265, #14273, #14463 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #14483 `REL-L <- (ERECTED<=14, LOCATION<=11, MATERIAL<=4, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14256 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14258 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=13, MATERIAL<=2, SPAN<=15) [RHS<=2]` | #14482, #14485, #14488 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #14259 `REL-L <- (ERECTED<=15, LOCATION<=2, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14401 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14261 `REL-L <- (ERECTED<=14, LOCATION<=3, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14283, #14477 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14418 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=110, LOCATION<=13) [RHS<=2]` | #14262, #14347 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14426 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=15) [RHS<=2]` | #14263, #14338, #14348, #14407, #14478, #14521 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14437 `REL-L <- (LENGTH<=30, LOCATION<=12, MATERIAL<=4) [RHS<=2]` | #14264, #14412, #14504, #14528, #14530 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #14295 `REL-L <- (ERECTED<=15, LENGTH<=150, LOCATION<=13, TYPE<=4) [RHS<=2]` | #14266, #14299, #14321, #14369, #14388, #14466, #14492 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14292 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=11, SPAN<=15) [RHS<=2]` | #14272, #14356 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14277 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=5) [RHS<=2]` | #14326, #14358 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14279 `REL-L <- (ID<=1, LANES<=1.5, LOCATION<=10, SPAN<=15, TYPE<=4) [RHS<=2]` | #14406 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14285 `REL-L <- (LENGTH<=70, MATERIAL<=4, RIVER<=11, TYPE<=5) [RHS<=2]` | #14286, #14322, #14413, #14469, #14502, #14535 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14287 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14533 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=13, SPAN<=15) [RHS<=2]` | #14293, #14491 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14294 `REL-L <- (ERECTED<=15, SPAN<=5, TYPE<=4) [RHS<=2]` | #14489, #14498 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14296 `REL-L <- (ERECTED<=0, PURPOSE<=6, RIVER<=11) [RHS<=2]` | #14298, #14324 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14439 `REL-L <- (LENGTH<=70, LOCATION<=4, MATERIAL<=4) [RHS<=2]` | #14307, #14335, #14368, #14534 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #14314 `REL-L <- (CLEAR-G<=15, LENGTH<=70, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14518 `REL-L <- (ERECTED<=5, LOCATION<=1) [RHS<=2]` | #14325, #14506, #14548 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14327 `REL-L <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=6, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14354 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14332 `REL-L <- (ID<=2, LENGTH<=30, LOCATION<=15, MATERIAL<=4) [RHS<=2]` | #14373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14339 `REL-L <- (LENGTH<=20, MATERIAL<=2, PURPOSE<=7, T-OR-D<=15) [RHS<=2]` | #14522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14427 `REL-L <- (CLEAR-G<=15, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #14349, #14428, #14481, #14559 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14360 `REL-L <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=70, LOCATION<=6) [RHS<=2]` | #14443, #14539 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14432 `REL-L <- (ERECTED<=15, RIVER<=11, SPAN<=15, TYPE<=4) [RHS<=2]` | #14362 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14364 `REL-L <- (ERECTED<=7, ID<=1, LENGTH<=150, RIVER<=11) [RHS<=2]` | #14440, #14512 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14382 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=150, RIVER<=11, SPAN<=5) [RHS<=2]` | #14523 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14431 `REL-L <- (ERECTED<=11, LENGTH<=70, MATERIAL<=4, PURPOSE<=6) [RHS<=2]` | #14394 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14395 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=11, SPAN<=15) [RHS<=2]` | #14550 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14399 `REL-L <- (CLEAR-G<=15, LANES<=1.5, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14415 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=60, LOCATION<=15) [RHS<=2]` | #14417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14416 `REL-L <- (CLEAR-G<=15, ID<=2, LENGTH<=30, LOCATION<=15) [RHS<=2]` | #14495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14441 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, RIVER<=11) [RHS<=2]` | #14546 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14464 `REL-L <- (ERECTED<=5, LOCATION<=4, MATERIAL<=4, T-OR-D<=15) [RHS<=2]` | #14468 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14470 `REL-L <- (LENGTH<=70, MATERIAL<=4, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14526 `REL-L <- (ERECTED<=8, PURPOSE<=6, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14479 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14556 `REL-L <- (LANES<=1.5, MATERIAL<=4, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=2]` | #14500 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14507 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=15) [RHS<=2]` | #14549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14513 `REL-L <- (ERECTED<=0, LOCATION<=15, PURPOSE<=6) [RHS<=2]` | #14552 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14525 `REL-L <- (LENGTH<=30, LOCATION<=15, PURPOSE<=6, T-OR-D<=15) [RHS<=2]` | #14529 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14604 `REL-L <- (ERECTED<=10, ID<=1, LOCATION<=15, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=1]` | #14568, #14574, #14606, #15009, #15010, #15054, #15055, #15056, #15057 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14891 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, SPAN<=5) [RHS<=1]` | #14572, #14775, #15022 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #14573 `REL-L <- (CLEAR-G<=15, ERECTED<=0, ID<=2, TYPE<=4) [RHS<=1]` | #14616, #14618, #14625, #14626, #14646, #14648, #14667, #14682, #14685, #14688, #14740, #14745, #14803, #14818, #14834, #14903, #14948, #14972, #14990, #15002, #15004, #15006, #15008, #15031, #15059, #15077, #15094, #15108, #15109, #15124 | a parità di distanza, si tiene la prima nell'ordine del file × 15; condizione ridondante × 15 |
| RHS=REL-L, soglia 1 | #14641 `REL-L <- (ERECTED<=13, ID<=3, LENGTH<=150, LOCATION<=3, TYPE<=4) [RHS<=1]` | #14576, #14578, #14669, #14672, #14675, #14774, #14797, #14806, #14808, #14827, #14828, #14889, #14893, #14928, #14929, #14941, #14958, #14959, #14971, #14977, #14980, #14981, #14983, #14984, #15014, #15017, #15110 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=REL-L, soglia 1 | #14724 `REL-L <- (ERECTED<=13, LANES<=1.5, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #14577, #14671, #14723, #14732, #14733, #14735, #14742, #14751, #14754, #14769, #14796, #14798, #14826, #14832, #14833, #14835, #14837, #14849, #14857, #14859, #14878, #14879, #14880, #14890, #14892, #14930, #14931, #14934, #14942, #14943, #14952, #14964, #15015, #15061, #15063, #15065, #15067, #15069, #15100, #15101, #15105, #15106, #15107, #15117, #15118, #15152, #15153, #15154 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 1 | #14580 `REL-L <- (CLEAR-G<=15, ERECTED<=15, ID<=1, LANES<=1.5, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=1]` | #15139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14660 `REL-L <- (ERECTED<=0, LANES<=1.5, PURPOSE<=6, RIVER<=11, T-OR-D<=15) [RHS<=1]` | #14590, #14599, #14600, #14683, #14716, #14755, #14810, #14862, #14863, #14876, #14912, #14913, #15040, #15104, #15138 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #14602 `REL-L <- (ERECTED<=15, ID<=1, LOCATION<=3, PURPOSE<=6, SPAN<=15, TYPE<=4) [RHS<=1]` | #14605, #14607, #14717, #14719, #14783, #14844 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #15098 `REL-L <- (ERECTED<=0, LOCATION<=1) [RHS<=1]` | #14619, #14659, #14665, #14666, #14674, #14681, #14703, #14737, #14739, #14741, #14752, #14763, #14779, #14825, #14867, #14875, #14976, #14991, #14992, #14995, #15026, #15028, #15029, #15030, #15058, #15071, #15084, #15112, #15144 | condizione ridondante × 29 |
| RHS=REL-L, soglia 1 | #14620 `REL-L <- (ERECTED<=15, ID<=1, LOCATION<=3, T-OR-D<=15, TYPE<=4) [RHS<=1]` | #14787, #14791, #14809, #14813, #14871, #14904, #15081, #15083, #15093 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #14845 `REL-L <- (ERECTED<=3, LANES<=1.5, LOCATION<=1) [RHS<=1]` | #14621, #14622, #14623, #14624, #14647, #14664, #14678, #14686, #14687, #14736, #14738, #14753, #14786, #14790, #14811, #14812, #14846, #14855, #14868, #14911, #14921, #14993, #14996, #14997, #15000, #15007, #15021, #15060, #15068, #15072, #15073, #15082, #15089, #15091, #15092, #15103 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #14661 `REL-L <- (CLEAR-G<=15, ERECTED<=15, ID<=1, PURPOSE<=5, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=1]` | #14651, #14652, #14662, #14986, #14987 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #14653 `REL-L <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #14654, #14655, #14670, #14676, #14677, #14805, #14807, #14814, #14815, #14882, #14970, #15020, #15102, #15151 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #14658 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=11, SPAN<=15, TYPE<=5) [RHS<=1]` | #14819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #15087 `REL-L <- (ERECTED<=1, ID<=1, LOCATION<=13, SPAN<=5, TYPE<=5) [RHS<=1]` | #14704, #14789, #14870 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #14758 `REL-L <- (ERECTED<=5, ID<=1, LANES<=1.5, RIVER<=11, SPAN<=15, TYPE<=4) [RHS<=1]` | #14761, #14801, #14838 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14759 `REL-L <- (ERECTED<=15, ID<=1, LANES<=1.5, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=1]` | #14760, #14839, #15140 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14937 `REL-L <- (ERECTED<=15, ID<=1, PURPOSE<=6, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=1]` | #14764, #14782, #14939 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14936 `REL-L <- (ERECTED<=5, ID<=1, PURPOSE<=6, RIVER<=11, SPAN<=15, TYPE<=5) [RHS<=1]` | #14781, #15011, #15012, #15039, #15041 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14784 `REL-L <- (ERECTED<=5, ID<=1, LANES<=1.5, LOCATION<=15, PURPOSE<=5, T-OR-D<=15, TYPE<=5) [RHS<=1]` | #14785, #14974 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #15085 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=8, SPAN<=5, TYPE<=5) [RHS<=1]` | #14788, #14869, #14910, #15086 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14854 `REL-L <- (ERECTED<=5, ID<=1, LANES<=1.5, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=1]` | #14856, #14905 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #15027 `REL-L <- (ERECTED<=1, ID<=1, LANES<=1.5, LOCATION<=12, T-OR-D<=15) [RHS<=1]` | #14872, #15088 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14906 `REL-L <- (ERECTED<=15, ID<=1, LANES<=1.5, LOCATION<=15, SPAN<=5, TYPE<=4) [RHS<=1]` | #14908, #14975 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14999 `REL-L <- (ERECTED<=0, LANES<=1.5, LOCATION<=4, T-OR-D<=15) [RHS<=1]` | #14909, #15090, #15148 | condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #15653 `REL-L <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=60, LOCATION<=3, TYPE<=5) [RHS<=0]` | #15168, #15219, #15252, #15255, #15259, #15267, #15268, #15359, #15361, #15362, #15487, #15490, #15561, #15597, #15629, #15654, #15863, #15911, #15927, #15983, #16003, #16092, #16094, #16103, #16132, #16154, #16165, #16196 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #15476 `REL-L <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=4, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #15178, #15188, #15197, #15205, #15279, #15370, #15441, #15479, #15480, #15503, #15614, #15620, #15634, #15637, #15664, #15788, #15836, #15968, #16001, #16050, #16108, #16126, #16188 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 0 | #15231 `REL-L <- (ERECTED<=13, ID<=3, LENGTH<=130, LOCATION<=3, TYPE<=4) [RHS<=0]` | #15254, #15257, #15274, #15301, #15336, #15354, #15408, #15409, #15410, #15411, #15412, #15427, #15489, #15499, #15504, #15542, #15548, #15550, #15574, #15576, #15577, #15579, #15581, #15582, #15583, #15599, #15638, #15641, #15644, #15673, #15735, #15739, #15741, #15744, #15760, #15812, #15814, #15857, #15859, #15900, #15914, #15940, #15941, #15946, #15951, #15986, #16016, #16038, #16057, #16059, #16060, #16065, #16136, #16171, #16173 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=REL-L, soglia 0 | #15241 `REL-L <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #15242, #16121 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #15526 `REL-L <- (LENGTH<=130, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #15317, #15469, #16047 | condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #15652 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=2, TYPE<=4) [RHS<=0]` | #15596, #15598, #15628, #15854, #15888, #15913, #15981, #16002, #16018, #16093, #16135, #16166, #16198 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #16020 `REL-L <- (CLEAR-G<=15, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #15697 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #16226 `TYPE <- (CLEAR-G<=15, ID<=1, LOCATION<=2) [RHS<=8]` | #16223 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 6686 | `PURPOSE <- (SPAN<=15) [RHS<=8]` | 88 |
| 6689 | `PURPOSE <- (LOCATION<=15) [RHS<=8]` | 71 |

Copertura: Cov(A→B) = 67.06%, Cov(B→A) = 100.00%; il minimo è 67.06%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18844 a 17074 regole riduce il termine quadratico di circa **1.2 volte** ((18844/17074)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 16666 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_14_2/soglia_15/rfd_potate_bridges_14_2_soglia_15.csv`
