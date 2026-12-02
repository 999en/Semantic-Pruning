# Potatura semantica delle RFD — bridges_28_5, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_bridges.csv`
- Dataset: `bridges_28_5.csv`
- Tolleranza sulle coperture: epsilon = 0.3
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18844 |
| RFD dopo il pruning | 16819 |
| RFD rimosse | 2025 |
| Riduzione | 10.7% |
| Gruppi (RHS, soglia RHS) | 61 |
| Cluster totali | 16819 |
| Cluster con più di una RFD | 294 |
| Cluster da una sola RFD | 16525 |
| RFD con donor set vuoto (non fuse) | 16379 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.26x |

## Lettura del risultato

La riduzione è 10.7% (2025 regole su 18844). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 294 cluster fusi la copertura reciproca minima è 0.7059, sopra la soglia 0.70.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 4 regole; rappresentante scelta: #6771 `PURPOSE <- (ERECTED<=14, MATERIAL<=2, RIVER<=11, SPAN<=15) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6715 | `PURPOSE <- (ERECTED<=14, MATERIAL<=2, RIVER<=11, SPAN<=15, T-OR-D<=15) [RHS<=7]` | 5 | 38 | 0.2632 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 6771 | `PURPOSE <- (ERECTED<=14, MATERIAL<=2, RIVER<=11, SPAN<=15) [RHS<=7]` | 4 | 39 | 0.2564 | 0.0000 | **rappresentante** |

La regola #6715 ha 5 attributi LHS contro 4 di #6771, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=MATERIAL, soglia RHS=3. Cluster di 55 regole; rappresentante scelta: #12341 `MATERIAL <- (ID<=1, LENGTH<=120, LOCATION<=2, SPAN<=5) [RHS<=3]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 12167 | `MATERIAL <- (ID<=1, LENGTH<=150, LOCATION<=7, REL-L<=0) [RHS<=3]` | 4 | 4 | 9.2500 | 0.2500 | sbilanciata (somma distanze 9.2500 contro 4.7500) |
| 12183 | `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=110, LOCATION<=10) [RHS<=3]` | 4 | 4 | 9.2500 | 0.2500 | sbilanciata (somma distanze 9.2500 contro 4.7500) |
| 12341 | `MATERIAL <- (ID<=1, LENGTH<=120, LOCATION<=2, SPAN<=5) [RHS<=3]` | 4 | 3 | 4.7500 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (4 attributi), #12341 ha la somma di distanze minima (4.7500). Le regole con lo stesso insieme LHS del rappresentante possono avere lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi con punteggio più alto sono: nessuno; il più sbilanciato è #12167 (9.2500). L'insieme esatto degli attributi degli estremi può essere diverso: il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 15 | #3406 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1) [RHS<=15]` | #3428, #3440, #3442, #3452, #3453, #3454, #3460, #3479, #3491, #3501, #3508, #3518, #3519, #3523, #3532 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3407 `LOCATION <- (ERECTED<=7, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=15]` | #3408, #3432 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 15 | #3409 `LOCATION <- (ERECTED<=15, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=4) [RHS<=15]` | #3473, #3485, #3496, #3534, #3536 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 15 | #3424 `LOCATION <- (ERECTED<=2, ID<=2, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=15]` | #3414, #3431, #3448, #3461, #3462, #3465 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 15 | #3463 `LOCATION <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=15]` | #3415, #3493 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3421 `LOCATION <- (ERECTED<=7, LANES<=1.5, RIVER<=1) [RHS<=15]` | #3426 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3487 `LOCATION <- (ERECTED<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=15]` | #3425, #3455 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3475 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=50, REL-L<=0, T-OR-D<=15, TYPE<=6) [RHS<=15]` | #3435, #3510 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3476 `LOCATION <- (LENGTH<=20, RIVER<=1, SPAN<=5) [RHS<=15]` | #3449, #3458, #3495, #3499 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3466 `LOCATION <- (ERECTED<=9, LANES<=1.5, REL-L<=0, RIVER<=1, SPAN<=15) [RHS<=15]` | #3494 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3502 `LOCATION <- (ERECTED<=8, LANES<=1.5, MATERIAL<=2, RIVER<=1) [RHS<=15]` | #3513 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3503 `LOCATION <- (ID<=1, PURPOSE<=6, RIVER<=1, SPAN<=15, TYPE<=4) [RHS<=15]` | #3504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3550 `LOCATION <- (ERECTED<=6, LANES<=1.5, RIVER<=1, SPAN<=5) [RHS<=14]` | #3601 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3558 `LOCATION <- (ERECTED<=15, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=14]` | #3557, #3568 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 14 | #3582 `LOCATION <- (ID<=2, LENGTH<=30, RIVER<=1, TYPE<=6) [RHS<=14]` | #3559 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3593 `LOCATION <- (ERECTED<=7, LANES<=1.5, RIVER<=1, TYPE<=7) [RHS<=14]` | #3586, #3594, #3607 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=LOCATION, soglia 13 | #3626 `LOCATION <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=6, TYPE<=5) [RHS<=13]` | #3608, #3665, #3698, #3700 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 13 | #3610 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=13]` | #3657, #3686, #3734 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 13 | #3613 `LOCATION <- (ERECTED<=7, LANES<=1.5, REL-L<=0, RIVER<=1, TYPE<=7) [RHS<=13]` | #3612, #3643, #3652, #3666, #3678 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=LOCATION, soglia 13 | #3620 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=50, PURPOSE<=6, REL-L<=1, RIVER<=15, TYPE<=5) [RHS<=13]` | #3725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3635 `LOCATION <- (LENGTH<=10, RIVER<=1, TYPE<=6) [RHS<=13]` | #3625, #3636, #3645, #3646, #3648, #3649, #3650, #3661, #3662, #3668, #3669, #3670, #3675, #3676, #3683, #3684, #3692, #3708, #3717 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3633 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=1.5, RIVER<=1, SPAN<=15, TYPE<=7) [RHS<=13]` | #3639, #3699, #3727 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3723 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=0.9, RIVER<=1, TYPE<=5) [RHS<=13]` | #3637, #3724 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3721 `LOCATION <- (LENGTH<=0, RIVER<=11) [RHS<=13]` | #3651, #3722 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3733 `LOCATION <- (CLEAR-G<=15, ERECTED<=5, ID<=1, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=13]` | #3656 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3704 `LOCATION <- (ERECTED<=15, LANES<=1.5, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=5) [RHS<=13]` | #3681, #3719 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3731 `LOCATION <- (CLEAR-G<=15, ERECTED<=5, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=13]` | #3728 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3738 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1, T-OR-D<=15) [RHS<=12]` | #3748, #3807, #3813, #3852, #3986, #4033 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3739 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=12]` | #3837, #3942, #4051, #4055 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 12 | #3747 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=12]` | #3799, #3850, #3871 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3768 `LOCATION <- (LENGTH<=70, PURPOSE<=6, REL-L<=15, SPAN<=5, T-OR-D<=15, TYPE<=3) [RHS<=12]` | #3909, #3950, #3952, #4023, #4026 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #3801 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5) [RHS<=12]` | #3802, #3829, #3840, #3905, #3949, #3964, #4029 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #3957 `LOCATION <- (CLEAR-G<=15, LENGTH<=10, REL-L<=0, TYPE<=7) [RHS<=12]` | #3847, #3913 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #3848 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, PURPOSE<=6, T-OR-D<=15, TYPE<=5) [RHS<=12]` | #3981, #3983, #4046, #4050 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4165 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, REL-L<=0, TYPE<=6) [RHS<=11]` | #4077, #4185 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #4131 `LOCATION <- (ERECTED<=5, LANES<=1.5, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=11]` | #4194 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4192 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #4138, #4155, #4186 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 11 | #4144 `LOCATION <- (ID<=1, LENGTH<=100, RIVER<=11, TYPE<=5) [RHS<=11]` | #4145, #4146 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 11 | #4191 `LOCATION <- (CLEAR-G<=15, ERECTED<=2, REL-L<=1, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=11]` | #4152, #4156, #4198, #4199 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 10 | #4208 `LOCATION <- (CLEAR-G<=15, ERECTED<=2, MATERIAL<=4, REL-L<=1, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=10]` | #4216, #4224, #4227, #4256 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=LOCATION, soglia 10 | #4209 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, MATERIAL<=4, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=10]` | #4223, #4249, #4254 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 10 | #4214 `LOCATION <- (CLEAR-G<=15, ERECTED<=5, LENGTH<=150, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=10]` | #4218 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #4258 `LOCATION <- (ID<=2, LANES<=1.5, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=10]` | #4263 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 9 | #4274 `LOCATION <- (LANES<=1.5, LENGTH<=20, RIVER<=11) [RHS<=9]` | #4267, #4270, #4275 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4348 `LOCATION <- (ID<=1, LENGTH<=10, RIVER<=11) [RHS<=8]` | #4297, #4323, #4387 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 8 | #4346 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=8]` | #4303, #4335, #4404 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 8 | #4310 `LOCATION <- (LENGTH<=50, PURPOSE<=6, REL-L<=15, SPAN<=5, T-OR-D<=15, TYPE<=3) [RHS<=8]` | #4352, #4371, #4372, #4386, #4399, #4400 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 8 | #4325 `LOCATION <- (CLEAR-G<=15, ERECTED<=3, ID<=1, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #4326, #4383 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #4378 `LOCATION <- (ID<=1, LENGTH<=70, PURPOSE<=6, RIVER<=15, TYPE<=3) [RHS<=8]` | #4357, #4358, #4391, #4411 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #4516 `LOCATION <- (ID<=1, LENGTH<=70, PURPOSE<=6, T-OR-D<=15, TYPE<=3) [RHS<=7]` | #4418, #4462, #4563, #4597, #4636, #4781 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 7 | #4424 `LOCATION <- (LANES<=1.5, LENGTH<=40, RIVER<=1, T-OR-D<=15) [RHS<=7]` | #4425, #4436, #4477, #4478, #4490, #4515, #4521, #4531, #4560, #4562, #4596 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=LOCATION, soglia 7 | #4431 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=110, REL-L<=0, RIVER<=1, T-OR-D<=15) [RHS<=7]` | #4485 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4749 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, REL-L<=0, TYPE<=5) [RHS<=7]` | #4437, #4439, #4449, #4464, #4578, #4581, #4587, #4664, #4758, #4762, #4775 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 7 | #4603 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=40, PURPOSE<=6, TYPE<=4) [RHS<=7]` | #4450, #4550, #4759 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #4476 `LOCATION <- (LENGTH<=50, PURPOSE<=6, REL-L<=1, SPAN<=5, T-OR-D<=15, TYPE<=3) [RHS<=7]` | #4706, #4721, #4792 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4527 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=40, PURPOSE<=6, REL-L<=1, RIVER<=13, TYPE<=6) [RHS<=7]` | #4582, #4663, #4774 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #4674 `LOCATION <- (CLEAR-G<=15, LENGTH<=10, REL-L<=0, TYPE<=6) [RHS<=7]` | #4548, #4618 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #4604 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=10, PURPOSE<=6, TYPE<=7) [RHS<=7]` | #4549, #4565, #4607, #4699 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 6 | #4912 `LOCATION <- (CLEAR-G<=15, ERECTED<=2, ID<=1, MATERIAL<=4, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=4) [RHS<=6]` | #4913, #5186 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #4936 `LOCATION <- (CLEAR-G<=15, LENGTH<=50, PURPOSE<=6, REL-L<=1, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=6]` | #4964, #5143 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #5296 `LOCATION <- (LANES<=1.5, LENGTH<=10, RIVER<=11) [RHS<=5]` | #5332, #5348, #5383, #5397, #5445 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 5 | #5430 `LOCATION <- (CLEAR-G<=15, ERECTED<=2, ID<=1, MATERIAL<=4, PURPOSE<=6, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=4) [RHS<=5]` | #5377, #5431 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #5466 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=10, PURPOSE<=6, TYPE<=5) [RHS<=5]` | #5418, #5467 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #5479 `LOCATION <- (ERECTED<=5, ID<=1, LENGTH<=110, PURPOSE<=6, TYPE<=5) [RHS<=4]` | #5480, #5481, #5493, #5508, #5516, #5517, #5605, #5618, #5638, #5678, #5679, #5685, #5705 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 4 | #5485 `LOCATION <- (ERECTED<=15, LENGTH<=0, RIVER<=11) [RHS<=4]` | #5486, #5603, #5604, #5624, #5668, #5791 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #5827 `LOCATION <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=0, RIVER<=11) [RHS<=3]` | #5894 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 3 | #5948 `LOCATION <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=0, RIVER<=11) [RHS<=3]` | #5872, #6005, #6017 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #6107 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=0, RIVER<=11, TYPE<=5) [RHS<=2]` | #6150, #6160, #6195 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #6156 `LOCATION <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6147, #6158, #6234, #6236 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=ERECTED, soglia 15 | #6554 `ERECTED <- (CLEAR-G<=15, ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0, T-OR-D<=15, TYPE<=5) [RHS<=15]` | #6529 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 8 | #6682 `PURPOSE <- (T-OR-D<=15) [RHS<=8]` | #6681, #6683, #6686, #6687, #6688, #6690, #6691 | sbilanciata × 7 |
| RHS=PURPOSE, soglia 7 | #6694 `PURPOSE <- (ERECTED<=3, REL-L<=0, RIVER<=11, SPAN<=15) [RHS<=7]` | #6867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6696 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #6697, #6698, #6737, #6740, #6745, #6786, #6884 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #6738 `PURPOSE <- (ERECTED<=14, LENGTH<=150, TYPE<=3) [RHS<=7]` | #6699, #6744, #6775, #6882, #6883 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 7 | #6911 `PURPOSE <- (ERECTED<=15, LENGTH<=150, REL-L<=1, TYPE<=3) [RHS<=7]` | #6700, #6804 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6701 `PURPOSE <- (ERECTED<=0, ID<=1) [RHS<=7]` | #6812, #6849, #6880 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6800 `PURPOSE <- (ERECTED<=15, LOCATION<=2, MATERIAL<=2, SPAN<=15) [RHS<=7]` | #6702 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6799 `PURPOSE <- (ERECTED<=14, LOCATION<=15, MATERIAL<=2, SPAN<=15) [RHS<=7]` | #6703, #6755, #6764, #6765 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #6704 `PURPOSE <- (CLEAR-G<=15, ERECTED<=3, RIVER<=11, T-OR-D<=15) [RHS<=7]` | #6749, #6773, #6785, #6836, #6879 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6902 `PURPOSE <- (ERECTED<=6, LOCATION<=15, SPAN<=3) [RHS<=7]` | #6705, #6774, #6816, #6840, #6900, #6901 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #6707 `PURPOSE <- (CLEAR-G<=15, ERECTED<=3, LOCATION<=15, SPAN<=15) [RHS<=7]` | #6760, #6845, #6864 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #6771 `PURPOSE <- (ERECTED<=14, MATERIAL<=2, RIVER<=11, SPAN<=15) [RHS<=7]` | #6708, #6715, #6895 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6709 `PURPOSE <- (LENGTH<=40, MATERIAL<=4, REL-L<=1, TYPE<=5) [RHS<=7]` | #6913, #6920 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6924 `PURPOSE <- (ERECTED<=6, LENGTH<=0) [RHS<=7]` | #6711, #6739, #6889 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6712 `PURPOSE <- (ERECTED<=6, LENGTH<=150, SPAN<=3) [RHS<=7]` | #6743, #6865 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6890 `PURPOSE <- (ERECTED<=14, LENGTH<=150, MATERIAL<=2) [RHS<=7]` | #6716 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6747 `PURPOSE <- (ERECTED<=14, RIVER<=11, SPAN<=15, TYPE<=5) [RHS<=7]` | #6718, #6720, #6795 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6722 `PURPOSE <- (LENGTH<=90, LOCATION<=0, REL-L<=0) [RHS<=7]` | #6734, #6750, #6753, #6761, #6823, #6905 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #6723 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #6726 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6724 `PURPOSE <- (ERECTED<=3, LOCATION<=7, MATERIAL<=4) [RHS<=7]` | #6834, #6856, #6891, #6903 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6725 `PURPOSE <- (ERECTED<=4, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #6730 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6728 `PURPOSE <- (ERECTED<=3, ID<=1, RIVER<=11, T-OR-D<=15) [RHS<=7]` | #6806 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6777 `PURPOSE <- (CLEAR-G<=15, ERECTED<=3, LOCATION<=9, RIVER<=11) [RHS<=7]` | #6729, #6827 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #6731 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=15, REL-L<=0, SPAN<=15) [RHS<=7]` | #6918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6732 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #6781 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6736 `PURPOSE <- (ERECTED<=3, LENGTH<=150, TYPE<=7) [RHS<=7]` | #6868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6741 `PURPOSE <- (ERECTED<=3, ID<=1, LENGTH<=150) [RHS<=7]` | #6860, #6912 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6915 `PURPOSE <- (ERECTED<=6, RIVER<=11, SPAN<=3) [RHS<=7]` | #6746, #6835, #6896, #6914 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #6757 `PURPOSE <- (ERECTED<=15, ID<=1, LOCATION<=15, MATERIAL<=2, SPAN<=15) [RHS<=7]` | #6859 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6814 `PURPOSE <- (ERECTED<=14, LENGTH<=150, LOCATION<=15, TYPE<=5) [RHS<=7]` | #6763 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6766 `PURPOSE <- (ERECTED<=15, ID<=1, RIVER<=11, SPAN<=15, TYPE<=5) [RHS<=7]` | #6906 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6768 `PURPOSE <- (ERECTED<=1, ID<=1, REL-L<=0) [RHS<=7]` | #6874 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6769 `PURPOSE <- (ERECTED<=6, LENGTH<=150, REL-L<=0, SPAN<=5) [RHS<=7]` | #6797, #6858 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6770 `PURPOSE <- (ERECTED<=6, MATERIAL<=4, RIVER<=11, SPAN<=5) [RHS<=7]` | #6798 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6778 `PURPOSE <- (ERECTED<=2, RIVER<=11, TYPE<=7) [RHS<=7]` | #6788, #6831 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #6783 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #6813, #6909 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #6784 `PURPOSE <- (ERECTED<=4, RIVER<=11, T-OR-D<=15, TYPE<=5) [RHS<=7]` | #6885 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6789 `PURPOSE <- (CLEAR-G<=15, ERECTED<=3, ID<=1, LOCATION<=9) [RHS<=7]` | #6846 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6876 `PURPOSE <- (ERECTED<=2, ID<=1, RIVER<=11) [RHS<=7]` | #6790, #6811, #6881 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6842 `PURPOSE <- (ERECTED<=15, LOCATION<=2, SPAN<=15, TYPE<=5) [RHS<=7]` | #6793 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6841 `PURPOSE <- (ERECTED<=14, LOCATION<=15, SPAN<=15, TYPE<=5) [RHS<=7]` | #6794, #6892, #6894 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6808 `PURPOSE <- (ERECTED<=15, ID<=1, LENGTH<=150, TYPE<=3) [RHS<=7]` | #6796 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6801 `PURPOSE <- (ERECTED<=15, LOCATION<=15, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #6843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6805 `PURPOSE <- (ERECTED<=4, ID<=1, RIVER<=11, SPAN<=5) [RHS<=7]` | #6873 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6807 `PURPOSE <- (ERECTED<=6, ID<=1, RIVER<=11, SPAN<=3) [RHS<=7]` | #6875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6810 `PURPOSE <- (ERECTED<=4, ID<=1, LOCATION<=9, TYPE<=5) [RHS<=7]` | #6847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6819 `PURPOSE <- (ERECTED<=14, LOCATION<=9, MATERIAL<=2, RIVER<=11, SPAN<=15) [RHS<=7]` | #6820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6854 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #6826 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6832 `PURPOSE <- (CLEAR-G<=15, ERECTED<=2, LOCATION<=15) [RHS<=7]` | #6853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6837 `PURPOSE <- (ERECTED<=14, LOCATION<=9, RIVER<=11, SPAN<=15, TYPE<=5) [RHS<=7]` | #6838 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6878 `PURPOSE <- (ERECTED<=4, MATERIAL<=2, RIVER<=11, T-OR-D<=15) [RHS<=7]` | #6839 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6887 `PURPOSE <- (LENGTH<=40, REL-L<=1, TYPE<=4) [RHS<=7]` | #6850 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6857 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #6851 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #6943 `PURPOSE <- (ERECTED<=2, LOCATION<=2, REL-L<=0, T-OR-D<=15, TYPE<=7) [RHS<=6]` | #6926, #6928, #6929, #6936, #6942, #6958, #6959, #6963, #6964 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 6 | #6944 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, T-OR-D<=15, TYPE<=6) [RHS<=6]` | #6927, #6931, #6937, #6938, #6939, #6955 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #6932 `PURPOSE <- (ERECTED<=3, LANES<=0.9, LOCATION<=4, MATERIAL<=4, REL-L<=0, T-OR-D<=15, TYPE<=7) [RHS<=6]` | #6962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #6965 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #6967, #6969, #6971, #6973, #6974, #6977, #6978, #6980, #6981, #6987, #6990, #6991, #6995 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 4 | #6966 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #6983, #6985, #6992 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #7043 `PURPOSE <- (ERECTED<=0, LOCATION<=15, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #6996, #7060, #7097, #7154, #7218, #7398, #7406, #7451, #7476, #7494, #7570, #7577, #7610, #7648, #7685, #7798, #7825, #7826 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7016 `PURPOSE <- (ERECTED<=2, LANES<=1.5, LOCATION<=2, REL-L<=0, SPAN<=5, T-OR-D<=15) [RHS<=0]` | #6997, #6998, #6999, #7000, #7085, #7086, #7087, #7088, #7121, #7125, #7126, #7136, #7213, #7265, #7345, #7385, #7399, #7400, #7447, #7448, #7449, #7450, #7497, #7498, #7524, #7548, #7549, #7550, #7551, #7572, #7573, #7579, #7581, #7583, #7584, #7711 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=PURPOSE, soglia 0 | #7052 `PURPOSE <- (ERECTED<=0, MATERIAL<=4, RIVER<=13, TYPE<=4) [RHS<=0]` | #7003, #7058 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #7044 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #7006, #7047, #7075, #7091, #7112, #7138, #7139, #7140, #7141, #7202, #7210, #7347, #7350, #7351, #7382, #7383, #7384, #7388, #7389, #7392, #7393, #7417, #7424, #7425, #7452, #7457, #7478, #7484, #7485, #7585, #7611, #7683, #7761, #7764, #7801, #7824, #7853, #7854 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #7201 `PURPOSE <- (ERECTED<=5, LOCATION<=5, MATERIAL<=4, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #7007, #7297, #7339, #7341, #7348, #7349, #7381, #7387, #7791 | condizione ridondante × 9 |
| RHS=PURPOSE, soglia 0 | #7270 `PURPOSE <- (ERECTED<=2, LOCATION<=5, REL-L<=0, SPAN<=3, T-OR-D<=15) [RHS<=0]` | #7015, #7019, #7212, #7215, #7565, #7728 | condizione ridondante × 6 |
| RHS=PURPOSE, soglia 0 | #7271 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=5, T-OR-D<=15) [RHS<=0]` | #7017, #7020, #7062, #7098, #7111, #7122, #7137, #7157, #7188, #7216, #7461, #7462, #7525, #7547, #7566, #7569, #7729 | condizione ridondante × 17 |
| RHS=PURPOSE, soglia 0 | #7272 `PURPOSE <- (ERECTED<=1, LOCATION<=5, REL-L<=0, SPAN<=5, T-OR-D<=15) [RHS<=0]` | #7018, #7730, #7799 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7029 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=13, TYPE<=5) [RHS<=0]` | #7319, #7672 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #7031 `PURPOSE <- (ERECTED<=0, LANES<=1.5, REL-L<=0, T-OR-D<=15) [RHS<=0]` | #7034, #7037, #7038, #7053, #7061, #7063, #7065, #7120, #7147, #7155, #7168, #7170, #7174, #7177, #7178, #7204, #7214, #7219, #7221, #7227, #7228, #7268, #7304, #7317, #7335, #7343, #7391, #7402, #7403, #7407, #7411, #7439, #7440, #7442, #7472, #7483, #7493, #7546, #7571, #7647, #7666, #7732, #7735, #7772, #7776, #7786, #7827, #7829, #7855 | condizione ridondante × 42; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=PURPOSE, soglia 0 | #7513 `PURPOSE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=0, RIVER<=11) [RHS<=0]` | #7040, #7119, #7217, #7237, #7663, #7712, #7787, #7814 | condizione ridondante × 8 |
| RHS=PURPOSE, soglia 0 | #7041 `PURPOSE <- (ERECTED<=0, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #7051, #7615, #7674, #7676, #7677, #7680, #7762, #7818 | condizione ridondante × 8 |
| RHS=PURPOSE, soglia 0 | #7042 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #7045, #7073, #7241, #7416, #7587, #7629, #7684, #7763, #7823 | condizione ridondante × 9 |
| RHS=PURPOSE, soglia 0 | #7580 `PURPOSE <- (ERECTED<=2, LOCATION<=5, MATERIAL<=2, REL-L<=0, SPAN<=5, T-OR-D<=15) [RHS<=0]` | #7064, #7123, #7124, #7294, #7337, #7380, #7386, #7582 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7176 `PURPOSE <- (CLEAR-G<=15, LANES<=0.9, LOCATION<=0, REL-L<=15) [RHS<=0]` | #7518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7828 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, REL-L<=1, SPAN<=15, T-OR-D<=15) [RHS<=0]` | #7187, #7226 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #7800 `PURPOSE <- (ERECTED<=2, LOCATION<=5, REL-L<=0, SPAN<=3, TYPE<=5) [RHS<=0]` | #7299, #7544 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #7588 `PURPOSE <- (ERECTED<=1, LOCATION<=5, MATERIAL<=4, SPAN<=15, TYPE<=4) [RHS<=0]` | #7344, #7445, #7630 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #7506 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #7408, #7454, #7455, #7693, #7767 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 0 | #7507 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #7456 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 100 | #7892 `LENGTH <- (ID<=1, LOCATION<=0, REL-L<=0, SPAN<=15, TYPE<=4) [RHS<=100]` | #7890 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 50 | #7952 `LENGTH <- (ID<=1, LOCATION<=0, PURPOSE<=7, REL-L<=0, TYPE<=5) [RHS<=50]` | #7947, #7948, #7949, #7950, #7951, #7953, #7954, #7955, #7956, #7957, #7958, #7959, #7960, #7961, #7962 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 0 | #8217 `LENGTH <- (ID<=1, LOCATION<=0, PURPOSE<=7, REL-L<=0, T-OR-D<=15, TYPE<=5) [RHS<=0]` | #8068, #8131, #8149, #8157 | condizione ridondante × 4 |
| RHS=LENGTH, soglia 0 | #8197 `LENGTH <- (ID<=1, LOCATION<=0, REL-L<=0, SPAN<=5, T-OR-D<=15, TYPE<=4) [RHS<=0]` | #8136, #8156, #8234 | condizione ridondante × 3 |
| RHS=LANES, soglia 1 | #8236 `LANES <- (ERECTED<=15, LENGTH<=20, RIVER<=11, T-OR-D<=15, TYPE<=7) [RHS<=1]` | #8307, #8419, #8523, #8524, #8649 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 1 | #8278 `LANES <- (CLEAR-G<=15, ID<=1, LOCATION<=0, REL-L<=15, T-OR-D<=15) [RHS<=1]` | #8666 | condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #8320 `LANES <- (CLEAR-G<=15, ERECTED<=4, LENGTH<=70, LOCATION<=10) [RHS<=1]` | #8323, #8440 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #8388 `LANES <- (CLEAR-G<=15, ERECTED<=13, LENGTH<=140, LOCATION<=6, SPAN<=5) [RHS<=1]` | #8389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #9886 `LANES <- (CLEAR-G<=15, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #8782, #8843, #8893, #8894, #8924, #8925, #9178, #9590, #9761, #9801, #10014, #10035, #10113, #10258 | condizione ridondante × 14 |
| RHS=LANES, soglia 0 | #8867 `LANES <- (CLEAR-G<=15, ERECTED<=7, LENGTH<=70, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=0]` | #8868, #9472, #9545, #9793, #9858, #9883, #9884 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #8920 `LANES <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #9031, #9370, #9474 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #9898 `LANES <- (CLEAR-G<=15, ID<=1, LOCATION<=0, PURPOSE<=7, REL-L<=15, T-OR-D<=15) [RHS<=0]` | #8922, #8923 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #9161 `LANES <- (ERECTED<=15, LENGTH<=20, MATERIAL<=2, RIVER<=11, T-OR-D<=15) [RHS<=0]` | #9017, #9162, #9197, #9685, #9865, #10091, #10229, #10314 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #9019 `LANES <- (CLEAR-G<=15, ERECTED<=1, ID<=1, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=0]` | #9662, #9663, #9779, #10080 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #9077 `LANES <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=30, LOCATION<=15) [RHS<=0]` | #9078, #9408, #9597 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #10560 `CLEAR-G <- (LENGTH<=10, LOCATION<=5, SPAN<=3, TYPE<=7) [RHS<=0]` | #10461, #10485, #10490, #10505, #10527, #10573, #10628, #10660, #10765, #10800, #10843, #10845, #10946, #11004, #11023, #11044, #11061, #11074, #11110, #11185 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #10462 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #10483, #10593, #10659, #10685, #10727, #10730, #10747, #10854, #10982, #10992, #11146, #11210 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #11079 `CLEAR-G <- (ERECTED<=13, LENGTH<=40, TYPE<=4) [RHS<=0]` | #10463, #10474, #10506, #10602, #10670, #10726, #10729, #10734, #10792, #10796, #10797, #10858, #10894, #10909, #10917, #10928, #10939, #10974, #10988, #11012, #11081, #11085, #11147, #11222 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10473 `CLEAR-G <- (ERECTED<=15, LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #10503, #10507, #10603, #10711, #10728, #10738, #10822, #10873, #10926, #10934, #10950, #10987, #10991, #11042, #11107, #11182 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #10476 `CLEAR-G <- (ID<=1, LANES<=1.5, LOCATION<=1, MATERIAL<=4, TYPE<=6) [RHS<=0]` | #10536, #10695, #10921, #10948 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10645 `CLEAR-G <- (ERECTED<=2, LENGTH<=70, LOCATION<=15) [RHS<=0]` | #10477, #10484, #10492, #10494, #10498, #10499, #10502, #10510, #10519, #10521, #10522, #10534, #10535, #10543, #10544, #10549, #10556, #10580, #10597, #10600, #10610, #10619, #10631, #10632, #10634, #10636, #10638, #10639, #10648, #10649, #10665, #10666, #10671, #10672, #10675, #10692, #10706, #10708, #10715, #10716, #10719, #10733, #10742, #10743, #10744, #10762, #10763, #10764, #10779, #10784, #10793, #10794, #10806, #10813, #10814, #10823, #10830, #10848, #10891, #10895, #10896, #10897, #10910, #10919, #10922, #10923, #10924, #10933, #10947, #10957, #10959, #10961, #10962, #10963, #10964, #10977, #10978, #10984, #10990, #10994, #11008, #11009, #11010, #11016, #11017, #11024, #11028, #11029, #11030, #11034, #11038, #11046, #11047, #11067, #11069, #11098, #11099, #11103, #11132, #11133, #11134, #11135, #11137, #11149, #11150, #11151, #11152, #11154, #11167, #11174, #11176, #11180, #11181, #11188, #11189, #11195 | condizione ridondante × 110; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=CLEAR-G, soglia 0 | #10552 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #10480, #10512, #10576, #10579, #10582, #10629, #10741, #10768, #10808, #10809, #10870, #10886, #10997, #11018, #11054, #11116, #11124, #11125, #11144 | condizione ridondante × 19 |
| RHS=CLEAR-G, soglia 0 | #10572 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #10486, #10487, #10504, #10513, #10520, #10541, #10614, #10686, #10780, #10802, #10803, #10932, #10945, #10989, #11000, #11043, #11073, #11145, #11190, #11191 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #10821 `CLEAR-G <- (LANES<=1.5, LENGTH<=70, MATERIAL<=4, RIVER<=1, T-OR-D<=15) [RHS<=0]` | #10495, #10930, #11177 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10908 `CLEAR-G <- (ERECTED<=11, LENGTH<=0) [RHS<=0]` | #10500, #10517, #10518, #10587, #10588, #10589, #10590, #10591, #10601, #10612, #10714, #10725, #10750, #10798, #10850, #10855, #10862, #10864, #10879, #10943, #10975, #11080, #11082, #11084, #11090, #11108, #11217, #11218 | condizione ridondante × 28 |
| RHS=CLEAR-G, soglia 0 | #10696 `CLEAR-G <- (LENGTH<=10, LOCATION<=7, MATERIAL<=2) [RHS<=0]` | #10508, #10528, #10566, #10571, #10611, #10640, #10739, #10753, #10754, #10788, #10815, #10824, #10844, #10860, #10914, #10966, #11022, #11064, #11072, #11096, #11130, #11131, #11159, #11179, #11208 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10773 `CLEAR-G <- (ERECTED<=13, LANES<=1.5, LENGTH<=0) [RHS<=0]` | #10531, #10596, #10693, #10749, #10817, #10849, #10898, #10899, #10938, #10976, #11083 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10615 `CLEAR-G <- (LANES<=1.5, LENGTH<=70, LOCATION<=4, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #10540, #10575, #10687, #10767, #10776, #10819, #10931, #11007, #11026, #11055, #11175, #11192 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #10825 `CLEAR-G <- (LENGTH<=50, REL-L<=0, RIVER<=11, TYPE<=5) [RHS<=0]` | #10542, #10613, #10778, #10887, #10979, #10995, #11045, #11075, #11148, #11211 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10570 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=1, T-OR-D<=15) [RHS<=0]` | #10759, #10877, #11041, #11165 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #10604 `CLEAR-G <- (LANES<=1.5, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #10617, #10872, #10985, #11013, #11025, #11100, #11122, #11123, #11126, #11127, #11140, #11204 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10667 `CLEAR-G <- (LOCATION<=0, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #10912, #10969, #11071, #11078 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #11031 `CLEAR-G <- (ERECTED<=7, LENGTH<=70, RIVER<=1, T-OR-D<=15) [RHS<=0]` | #10668, #10681, #11112, #11114, #11129 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #11141 `CLEAR-G <- (ERECTED<=13, LANES<=0.9, LOCATION<=1, T-OR-D<=15) [RHS<=0]` | #10682, #10683, #10774, #10775, #10799, #10889, #10890, #11056, #11091 | condizione ridondante × 9 |
| RHS=CLEAR-G, soglia 0 | #10861 `CLEAR-G <- (ERECTED<=15, LENGTH<=70, SPAN<=5, TYPE<=3) [RHS<=0]` | #10748, #10816, #10853, #10863, #10929, #10980, #11170 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10805 `CLEAR-G <- (ID<=1, LANES<=1.5, LOCATION<=1, MATERIAL<=4, T-OR-D<=15) [RHS<=0]` | #11202 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11255 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=6, PURPOSE<=6, SPAN<=15, TYPE<=4) [RHS<=0]` | #11233, #11234, #11235, #11256, #11266, #11282, #11326, #11327, #11328, #11335, #11389, #11578, #11627, #11676, #11686, #11727, #11818, #11866, #11932 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #11237 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #11239, #11247, #11248, #11249, #11251, #11254, #11267, #11269, #11270, #11271, #11272, #11287, #11288, #11289, #11312, #11341, #11345, #11359, #11360, #11365, #11366, #11368, #11369, #11378, #11381, #11382, #11401, #11423, #11424, #11430, #11454, #11456, #11471, #11472, #11473, #11475, #11477, #11491, #11492, #11495, #11504, #11505, #11506, #11531, #11545, #11548, #11555, #11557, #11585, #11600, #11614, #11615, #11616, #11618, #11639, #11640, #11645, #11655, #11664, #11665, #11683, #11710, #11757, #11758, #11759, #11760, #11761, #11789, #11793, #11804, #11805, #11808, #11821, #11831, #11860, #11861, #11862, #11863, #11907, #11909, #11982, #11983, #11996, #12009 | condizione ridondante × 79; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #11694 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=3, REL-L<=1, SPAN<=5) [RHS<=0]` | #11257, #11311, #11334, #11351, #11394, #11527, #11597, #11781, #11986 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11739 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=6, SPAN<=15) [RHS<=0]` | #11279, #11281, #11331, #11406, #11408, #11469, #11696, #11779, #11782, #11797, #11812, #11814, #11961 | condizione ridondante × 13 |
| RHS=T-OR-D, soglia 0 | #11374 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=1) [RHS<=0]` | #11280, #11419, #11468, #11487, #11590, #11604, #11636, #11637, #11638, #11780, #11853, #11854, #11855, #11883, #11931, #11981 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11732 `T-OR-D <- (ID<=1, LANES<=1.5, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #11310, #11784, #11817 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11329 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=9, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=0]` | #11376, #11482, #11579, #11674, #11677, #11699, #11742, #11864, #11880, #11987 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11485 `T-OR-D <- (ID<=1, LANES<=1.5, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=0]` | #11580, #11733, #11734, #11850, #11879, #11896, #11936, #11970, #11974 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11528 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=4, PURPOSE<=5, REL-L<=0, RIVER<=13) [RHS<=0]` | #11684, #11848 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11923 `T-OR-D <- (ID<=1, LENGTH<=30, SPAN<=5) [RHS<=0]` | #11544, #11547, #11549, #11587, #11624, #11660, #11709, #11820, #11842, #11902, #11908, #12008 | condizione ridondante × 12 |
| RHS=T-OR-D, soglia 0 | #11553 `T-OR-D <- (ID<=1, LANES<=1.5, LOCATION<=15, MATERIAL<=4, SPAN<=5, TYPE<=4) [RHS<=0]` | #11598, #11675, #11685, #11700, #11811, #11865, #11956, #11984 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11777 `T-OR-D <- (CLEAR-G<=15, ID<=1, LENGTH<=40, REL-L<=1, RIVER<=15) [RHS<=0]` | #11835 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11851 `T-OR-D <- (ID<=1, LANES<=1.5, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #11955 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #12022 `MATERIAL <- (ERECTED<=6, LOCATION<=14) [RHS<=5]` | #12021 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #12024 `MATERIAL <- (T-OR-D<=15) [RHS<=5]` | #12025, #12028 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #12030 `MATERIAL <- (ID<=1, LOCATION<=3, REL-L<=0) [RHS<=5]` | #12036 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12046 `MATERIAL <- (CLEAR-G<=15, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #12041, #12056, #12061, #12062, #12066, #12094, #12097, #12106, #12111, #12138, #12158, #12160, #12162, #12174, #12208, #12219, #12222, #12238, #12242, #12254, #12268, #12270, #12271, #12274, #12280, #12302, #12312, #12314, #12323, #12324, #12333, #12363, #12369, #12385, #12387, #12411, #12422, #12426, #12428, #12430, #12436, #12454, #12498, #12506, #12513, #12530, #12581 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 17 |
| RHS=MATERIAL, soglia 3 | #12075 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #12069, #12244, #12245, #12250, #12292, #12342, #12424, #12434, #12466, #12538, #12598 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12341 `MATERIAL <- (ID<=1, LENGTH<=120, LOCATION<=2, SPAN<=5) [RHS<=3]` | #12070, #12114, #12115, #12145, #12153, #12167, #12175, #12183, #12203, #12246, #12282, #12291, #12299, #12303, #12320, #12327, #12329, #12350, #12351, #12354, #12378, #12380, #12381, #12382, #12384, #12409, #12410, #12418, #12419, #12431, #12449, #12468, #12474, #12475, #12476, #12477, #12495, #12496, #12501, #12502, #12503, #12504, #12505, #12521, #12522, #12523, #12524, #12547, #12548, #12550, #12551, #12552, #12565, #12595 | condizione ridondante × 50; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12451 `MATERIAL <- (ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0) [RHS<=3]` | #12074, #12084, #12096, #12098, #12107, #12118, #12140, #12159, #12161, #12163, #12200, #12218, #12220, #12221, #12223, #12224, #12231, #12239, #12243, #12262, #12279, #12308, #12362, #12365, #12370, #12386, #12388, #12421, #12423, #12425, #12427, #12429, #12435, #12447, #12457, #12465, #12480, #12481, #12488, #12494, #12499, #12512, #12514, #12556, #12582, #12583, #12590 | condizione ridondante × 46; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12540 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=130, TYPE<=7) [RHS<=3]` | #12076, #12178, #12371, #12534 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #12252 `MATERIAL <- (LANES<=1.5, LENGTH<=140, REL-L<=0, RIVER<=11, TYPE<=7) [RHS<=3]` | #12082, #12417, #12432, #12433 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12120 `MATERIAL <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=20) [RHS<=3]` | #12355, #12356, #12597 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #12126 `MATERIAL <- (CLEAR-G<=15, ERECTED<=13, LENGTH<=110, LOCATION<=6) [RHS<=3]` | #12390, #12554 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12259 `MATERIAL <- (CLEAR-G<=15, ERECTED<=11, LOCATION<=0) [RHS<=3]` | #12127, #12130, #12452, #12553, #12557 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #12128 `MATERIAL <- (CLEAR-G<=15, ERECTED<=4, LENGTH<=110, LOCATION<=8) [RHS<=3]` | #12129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12349 `MATERIAL <- (ERECTED<=5, LENGTH<=30) [RHS<=3]` | #12142, #12402 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12196 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=130, RIVER<=11) [RHS<=3]` | #12146, #12181, #12204, #12319, #12322, #12448, #12585, #12586, #12587 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=MATERIAL, soglia 3 | #12467 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=6, SPAN<=3) [RHS<=3]` | #12148, #12241, #12391, #12537, #12539 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #12166 `MATERIAL <- (ID<=1, LENGTH<=150, LOCATION<=1, REL-L<=1) [RHS<=3]` | #12182, #12328, #12535 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12185 `MATERIAL <- (CLEAR-G<=15, LOCATION<=0, REL-L<=0, SPAN<=5, TYPE<=7) [RHS<=3]` | #12599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12408 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, REL-L<=0) [RHS<=3]` | #12186 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12416 `MATERIAL <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=150) [RHS<=3]` | #12364 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12367 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=1, TYPE<=6) [RHS<=3]` | #12479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12458 `MATERIAL <- (ID<=1, LOCATION<=0, REL-L<=0) [RHS<=3]` | #12601 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13005 `MATERIAL <- (CLEAR-G<=15, ERECTED<=6, LOCATION<=0) [RHS<=0]` | #12605, #12801, #12802 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #12615 `MATERIAL <- (LENGTH<=150, LOCATION<=0, TYPE<=3) [RHS<=0]` | #12607, #12787, #12856, #12887, #13162, #13315, #13323, #13368, #13411, #13485 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 0 | #12622 `MATERIAL <- (CLEAR-G<=15, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #12623, #12885, #12886, #13471 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12658 `MATERIAL <- (ID<=1, LANES<=1.5, LENGTH<=150, SPAN<=5, TYPE<=3) [RHS<=0]` | #12740, #12777, #12799, #12827, #12829, #12835, #12836, #12853, #13049, #13056, #13067, #13095, #13096, #13097, #13244, #13299, #13373, #13374 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=MATERIAL, soglia 0 | #12990 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #12679, #12846, #13050, #13052, #13053, #13055, #13065, #13066, #13141, #13142, #13280, #13282, #13429 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 0 | #13454 `MATERIAL <- (ID<=1, LENGTH<=110, REL-L<=0, TYPE<=3) [RHS<=0]` | #12698, #12881, #13158 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #12940 `MATERIAL <- (ID<=1, LENGTH<=150, LOCATION<=4, TYPE<=5) [RHS<=0]` | #12723, #12724, #12964, #12991, #13214, #13222, #13223, #13393, #13394, #13402 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 0 | #12800 `MATERIAL <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=30, LOCATION<=15) [RHS<=0]` | #12992 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12803 `MATERIAL <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=110, LOCATION<=10) [RHS<=0]` | #13296 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13415 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=130, TYPE<=5) [RHS<=0]` | #12880, #13170, #13410, #13416 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13479 `MATERIAL <- (ID<=1, LENGTH<=120, LOCATION<=0) [RHS<=0]` | #12895, #12916, #12988, #13163, #13320, #13325 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #12994 `MATERIAL <- (LANES<=1.5, LENGTH<=140, REL-L<=0, RIVER<=11, TYPE<=5) [RHS<=0]` | #12995, #13002, #13003, #13226, #13227, #13247, #13248, #13249, #13422 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3; sbilanciata × 2 |
| RHS=MATERIAL, soglia 0 | #13477 `MATERIAL <- (LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=0]` | #13051, #13057, #13070, #13235, #13246, #13281 | condizione ridondante × 6 |
| RHS=SPAN, soglia 6 | #13547 `SPAN <- (ERECTED<=3, LOCATION<=7, PURPOSE<=3, REL-L<=0, RIVER<=11) [RHS<=6]` | #13487, #13526, #13583, #13591, #13592, #13601, #13641, #13697 | condizione ridondante × 8 |
| RHS=SPAN, soglia 6 | #13513 `SPAN <- (LENGTH<=140, LOCATION<=2, REL-L<=1) [RHS<=6]` | #13488, #13492, #13514, #13524, #13558, #13572, #13595, #13670, #13707, #13715 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=SPAN, soglia 6 | #13638 `SPAN <- (LANES<=0.9, LOCATION<=0, MATERIAL<=2, T-OR-D<=15) [RHS<=6]` | #13489, #13503, #13545, #13565, #13678, #13680, #13696 | condizione ridondante × 7 |
| RHS=SPAN, soglia 6 | #13646 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #13491, #13494, #13495, #13496, #13497, #13502, #13506, #13516, #13517, #13518, #13521, #13522, #13523, #13527, #13528, #13538, #13539, #13542, #13546, #13548, #13549, #13550, #13551, #13554, #13555, #13556, #13563, #13575, #13578, #13581, #13585, #13590, #13597, #13598, #13599, #13600, #13602, #13603, #13606, #13608, #13619, #13621, #13624, #13625, #13626, #13632, #13633, #13636, #13637, #13639, #13648, #13649, #13650, #13651, #13653, #13654, #13659, #13661, #13663, #13664, #13665, #13666, #13668, #13669, #13675, #13676, #13681, #13682, #13683, #13684, #13692, #13706, #13708 | condizione ridondante × 73 |
| RHS=SPAN, soglia 6 | #13560 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #13493, #13515, #13688 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #13500 `SPAN <- (ID<=1, LENGTH<=50, PURPOSE<=6) [RHS<=6]` | #13644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13504 `SPAN <- (LENGTH<=150, LOCATION<=1, TYPE<=5) [RHS<=6]` | #13552, #13611, #13717 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13588 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=2, T-OR-D<=15) [RHS<=6]` | #13507, #13508, #13576, #13657, #13658, #13660, #13671, #13673, #13674, #13693, #13694, #13701 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #13509 `SPAN <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #13529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13530 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=11) [RHS<=6]` | #13510, #13536, #13631, #13672, #13718 | condizione ridondante × 5 |
| RHS=SPAN, soglia 6 | #13511 `SPAN <- (ERECTED<=15, LENGTH<=90, RIVER<=1) [RHS<=6]` | #13580 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13722 `SPAN <- (ERECTED<=9, LENGTH<=80) [RHS<=6]` | #13512, #13532, #13584, #13642, #13702 | condizione ridondante × 5 |
| RHS=SPAN, soglia 6 | #13525 `SPAN <- (ERECTED<=9, LENGTH<=90, TYPE<=5) [RHS<=6]` | #13568, #13703 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13544 `SPAN <- (ERECTED<=0, RIVER<=11) [RHS<=6]` | #13531 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13533 `SPAN <- (ERECTED<=15, ID<=3, LENGTH<=50) [RHS<=6]` | #13569, #13643 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #13721 `SPAN <- (ERECTED<=3, LENGTH<=90) [RHS<=6]` | #13534, #13566, #13579, #13704 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #13537 `SPAN <- (ERECTED<=2, ID<=1, LANES<=1.5, PURPOSE<=6, REL-L<=15, RIVER<=11) [RHS<=6]` | #13645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13613 `SPAN <- (LENGTH<=140, LOCATION<=1) [RHS<=6]` | #13553, #13610 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13557 `SPAN <- (ID<=1, LENGTH<=150, LOCATION<=15, PURPOSE<=6) [RHS<=6]` | #13687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13629 `SPAN <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=15) [RHS<=6]` | #13561, #13562, #13570, #13574, #13577, #13587, #13593, #13604, #13607, #13618, #13620, #13622, #13635, #13724 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13711 `SPAN <- (ERECTED<=13, LENGTH<=80, PURPOSE<=6) [RHS<=6]` | #13567 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13571 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=15) [RHS<=6]` | #13695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13573 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=13, T-OR-D<=15) [RHS<=6]` | #13630, #13655 | sbilanciata × 2 |
| RHS=SPAN, soglia 6 | #13596 `SPAN <- (LOCATION<=0, MATERIAL<=4, PURPOSE<=7, T-OR-D<=15, TYPE<=7) [RHS<=6]` | #13640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13628 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=6]` | #13609, #13677, #13719 | condizione ridondante × 3 |
| RHS=SPAN, soglia 4 | #13729 `SPAN <- (ERECTED<=1, ID<=1, LENGTH<=70) [RHS<=4]` | #13727, #13730, #13731 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #13761 `SPAN <- (ERECTED<=0, LENGTH<=120, RIVER<=11) [RHS<=0]` | #13737, #13738, #13739, #13740, #13745, #13746, #13747, #13748, #13751, #13753, #13754, #13755, #13760, #13765, #13768, #13771, #13772, #13773, #13779, #13780, #13789, #13792, #13795, #13796, #13800, #13801, #13810, #13811, #13819, #13827, #13828, #13841, #13842, #13843, #13844, #13850, #13855, #13856, #13857, #13862, #13864, #13872, #13873, #13874, #13875, #13881, #13884, #13890, #13891, #13900, #13914, #13925, #13926, #13928, #13929, #13930, #13942, #13943, #13946, #13953, #13957, #13963, #13967, #13973, #13985, #13986, #13987, #13990, #13992, #14002, #14003, #14004, #14005, #14010, #14027, #14034, #14036, #14037, #14038, #14039, #14040, #14041, #14042, #14043, #14049, #14050, #14066, #14067, #14074, #14075, #14076, #14077, #14079, #14080, #14083, #14084, #14085, #14089, #14092, #14098, #14111, #14115, #14116, #14126, #14130, #14131, #14147, #14155, #14156, #14157, #14164, #14165, #14173, #14181, #14183, #14195, #14196, #14198, #14203 | condizione ridondante × 108; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=SPAN, soglia 0 | #13899 `SPAN <- (CLEAR-G<=15, ERECTED<=0, LENGTH<=120) [RHS<=0]` | #13756, #13791, #13793, #13794, #13814, #13832, #13833, #13835, #13836, #13849, #13851, #13961, #14018, #14020, #14056, #14069, #14070, #14094, #14120, #14121, #14136, #14186, #14187, #14188, #14189, #14190 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #13908 `SPAN <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=2, REL-L<=1) [RHS<=0]` | #13757, #13781, #13802, #13807, #13858, #13871, #13887, #13937, #13962, #13979, #14122, #14123, #14153, #14170 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=SPAN, soglia 0 | #13941 `SPAN <- (ERECTED<=2, LENGTH<=70, LOCATION<=15) [RHS<=0]` | #13758, #13816, #13895, #13918, #13999, #14007, #14051, #14068, #14071, #14146 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #14095 `SPAN <- (ERECTED<=2, LANES<=0.9, LENGTH<=100) [RHS<=0]` | #13798, #13803, #13877, #13878, #13910, #13968, #14057, #14160 | condizione ridondante × 8 |
| RHS=SPAN, soglia 0 | #13911 `SPAN <- (CLEAR-G<=15, ERECTED<=2, LENGTH<=120, LOCATION<=3) [RHS<=0]` | #13805, #13885, #13917, #13978, #13998, #14006, #14008, #14129, #14179 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=SPAN, soglia 0 | #13809 `SPAN <- (ID<=1, LOCATION<=0, PURPOSE<=7, T-OR-D<=15, TYPE<=7) [RHS<=0]` | #13853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #13964 `SPAN <- (ERECTED<=0, LANES<=0.9, LOCATION<=2) [RHS<=0]` | #13896, #13921, #13927, #13939, #13956, #13958, #14021, #14044, #14060, #14078, #14088, #14090, #14100, #14114, #14128, #14154, #14197 | condizione ridondante × 17 |
| RHS=SPAN, soglia 0 | #13940 `SPAN <- (CLEAR-G<=15, ERECTED<=2, ID<=1, LANES<=1.5, LOCATION<=12, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=0]` | #14073, #14135, #14202 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #14205 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #14435, #14446 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14206 `REL-L <- (CLEAR-G<=15, LENGTH<=10, RIVER<=11) [RHS<=2]` | #14226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14211 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14399, #14487, #14490 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #14224 `REL-L <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #14227, #14314, #14403, #14419, #14420, #14515 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14225 `REL-L <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=12) [RHS<=2]` | #14416, #14495 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14228 `REL-L <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=70, RIVER<=11) [RHS<=2]` | #14359, #14360, #14393 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #14426 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=15) [RHS<=2]` | #14235, #14237, #14263, #14264, #14302, #14338, #14339, #14348, #14354, #14355, #14372, #14373, #14394, #14407, #14412, #14414, #14470, #14503, #14504, #14525, #14528, #14529, #14530 | condizione ridondante × 23 |
| RHS=REL-L, soglia 2 | #14246 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=2]` | #14415, #14417 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14418 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=110, LOCATION<=13) [RHS<=2]` | #14262, #14347, #14516, #14551 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14307 `REL-L <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #14265, #14480 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14317 `REL-L <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #14318 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14427 `REL-L <- (CLEAR-G<=15, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #14349, #14428, #14481, #14559 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14382 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=150, RIVER<=11, SPAN<=5) [RHS<=2]` | #14448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14441 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, RIVER<=11) [RHS<=2]` | #14545, #14546 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14535 `REL-L <- (CLEAR-G<=15, LENGTH<=70, RIVER<=11, TYPE<=5) [RHS<=2]` | #14463, #14511, #14558 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #14891 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, SPAN<=5) [RHS<=1]` | #14572, #14775, #15022 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #14653 `REL-L <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #14654, #14655, #14676, #14677, #14814, #14815, #15102 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #15241 `REL-L <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #15168, #15219, #15242, #15267, #15268, #15359, #15361, #15362, #15596, #15597, #15598, #15653, #15654, #16121, #16165, #16166, #16198 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #15374 `REL-L <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=20, LOCATION<=1) [RHS<=0]` | #15376, #16031, #16162, #16163 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #16020 `REL-L <- (CLEAR-G<=15, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #15697 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #16213 `TYPE <- (ERECTED<=6, LOCATION<=14) [RHS<=8]` | #16212, #16230 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=TYPE, soglia 8 | #16215 `TYPE <- (T-OR-D<=15) [RHS<=8]` | #16218, #16231 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16260 `TYPE <- (ERECTED<=0, PURPOSE<=6, T-OR-D<=15) [RHS<=7]` | #16420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16490 `TYPE <- (ERECTED<=1, LANES<=1.5, LOCATION<=1) [RHS<=7]` | #16292, #16302, #16360, #16463, #16504, #16627, #16759 | condizione ridondante × 7 |
| RHS=TYPE, soglia 7 | #16450 `TYPE <- (ERECTED<=6, LANES<=1.5, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #16629 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #16891 `TYPE <- (ERECTED<=0, LANES<=1.5, REL-L<=0) [RHS<=6]` | #17002, #17265, #17312 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #17070 `TYPE <- (ERECTED<=0, LANES<=1.5, PURPOSE<=6, T-OR-D<=15) [RHS<=6]` | #17113, #17416 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 6686 | `PURPOSE <- (SPAN<=15) [RHS<=8]` | 336 |
| 6692 | `PURPOSE <- (LANES<=1.5) [RHS<=8]` | 205 |

Copertura: Cov(A→B) = 57.53%, Cov(B→A) = 100.00%; il minimo è 57.53%, sotto la soglia 70%. Le soglie selezionano donatori troppo diversi: restano separate.


## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18844 a 16819 regole riduce il termine quadratico di circa **1.3 volte** ((18844/16819)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 16379 regole hanno donor set vuoto: nessuna coppia asimmetrica soddisfa il LHS, oppure il RHS non ha valori mancanti su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_28_5/soglia_15/rfd_potate_bridges_28_5_soglia_15.csv`
