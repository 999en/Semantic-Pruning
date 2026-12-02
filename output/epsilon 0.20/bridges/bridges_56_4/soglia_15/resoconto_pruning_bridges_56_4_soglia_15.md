# Potatura semantica delle RFD — bridges_56_4, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_bridges.csv`
- Dataset: `bridges_56_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18844 |
| RFD dopo il pruning | 14282 |
| RFD rimosse | 4562 |
| Riduzione | 24.2% |
| Gruppi (RHS, soglia RHS) | 61 |
| Cluster totali | 14282 |
| Cluster con più di una RFD | 731 |
| Cluster da una sola RFD | 13551 |
| RFD con donor set vuoto (non fuse) | 13265 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.74x |

## Lettura del risultato

La riduzione è 24.2% (4562 regole su 18844). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 731 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 6 regole; rappresentante scelta: #6799 `PURPOSE <- (ERECTED<=14, LOCATION<=15, MATERIAL<=2, SPAN<=15) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6703 | `PURPOSE <- (CLEAR-G<=15, ERECTED<=14, LOCATION<=15, MATERIAL<=2, SPAN<=15) [RHS<=7]` | 5 | 34 | 0.3047 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 6799 | `PURPOSE <- (ERECTED<=14, LOCATION<=15, MATERIAL<=2, SPAN<=15) [RHS<=7]` | 4 | 36 | 0.4105 | 0.0000 | **rappresentante** |
| 6841 | `PURPOSE <- (ERECTED<=14, LOCATION<=15, SPAN<=15, TYPE<=5) [RHS<=7]` | 4 | 34 | 0.4105 | 0.1471 | a parità di distanza, si tiene la prima nell'ordine del file |

La regola #6703 ha 5 attributi LHS contro 4 di #6799, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=TYPE, soglia RHS=6. Cluster di 24 regole; rappresentante scelta: #16946 `TYPE <- (ERECTED<=15, LENGTH<=80, LOCATION<=2) [RHS<=6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 16946 | `TYPE <- (ERECTED<=15, LENGTH<=80, LOCATION<=2) [RHS<=6]` | 3 | 4 | 1.6000 | 0.0000 | **rappresentante** |
| 16948 | `TYPE <- (ERECTED<=15, LENGTH<=20, LOCATION<=3) [RHS<=6]` | 3 | 4 | 1.6000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 16995 | `TYPE <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=6]` | 3 | 5 | 2.6000 | 0.2000 | sbilanciata (somma distanze 2.6000 contro 1.6000) |
| 17228 | `TYPE <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=2) [RHS<=6]` | 3 | 5 | 4.6000 | 0.2000 | sbilanciata (somma distanze 4.6000 contro 1.6000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #16946 ha la somma di distanze minima (1.6000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #17228 (4.6000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 15 | #3405 `LOCATION <- (ERECTED<=5, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=15]` | #3481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3406 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1) [RHS<=15]` | #3408, #3485, #3517 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 15 | #3477 `LOCATION <- (LANES<=1.5, LENGTH<=110, PURPOSE<=6, RIVER<=1) [RHS<=15]` | #3409, #3420, #3445, #3470, #3473, #3486, #3525 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 15 | #3412 `LOCATION <- (LENGTH<=80, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=15]` | #3418, #3484, #3539, #3540 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 15 | #3461 `LOCATION <- (ERECTED<=15, ID<=1, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=15]` | #3414, #3462 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3415 `LOCATION <- (ERECTED<=15, ID<=1, MATERIAL<=2, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=15]` | #3465 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3421 `LOCATION <- (ERECTED<=7, LANES<=1.5, RIVER<=1) [RHS<=15]` | #3426 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3487 `LOCATION <- (ERECTED<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=15]` | #3425 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3427 `LOCATION <- (ID<=1, LANES<=1.5, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=15) [RHS<=15]` | #3497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3519 `LOCATION <- (LENGTH<=80, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=15]` | #3429, #3430, #3440, #3442, #3451, #3452, #3453, #3496, #3501, #3508, #3523 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 15 | #3433 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=0, RIVER<=15, TYPE<=6) [RHS<=15]` | #3521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3475 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=50, REL-L<=0, T-OR-D<=15, TYPE<=6) [RHS<=15]` | #3435, #3510 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3446 `LOCATION <- (CLEAR-G<=15, LENGTH<=20, REL-L<=0, SPAN<=5, TYPE<=7) [RHS<=15]` | #3447, #3468, #3469, #3500, #3542 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3518 `LOCATION <- (LENGTH<=40, REL-L<=1, RIVER<=11, TYPE<=6) [RHS<=15]` | #3454, #3512 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3476 `LOCATION <- (LENGTH<=20, RIVER<=1, SPAN<=5) [RHS<=15]` | #3458, #3499 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3460 `LOCATION <- (LENGTH<=30, RIVER<=1, TYPE<=6) [RHS<=15]` | #3479, #3532 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3502 `LOCATION <- (ERECTED<=8, LANES<=1.5, MATERIAL<=2, RIVER<=1) [RHS<=15]` | #3466, #3494 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3474 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=90, REL-L<=0, T-OR-D<=15, TYPE<=6) [RHS<=15]` | #3537 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3488 `LOCATION <- (ERECTED<=0, RIVER<=1) [RHS<=15]` | #3480 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3534 `LOCATION <- (ERECTED<=15, LANES<=1.5, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=15) [RHS<=15]` | #3536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3603 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=70, PURPOSE<=6) [RHS<=14]` | #3545, #3553, #3595, #3597 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 14 | #3550 `LOCATION <- (ERECTED<=6, LANES<=1.5, RIVER<=1, SPAN<=5) [RHS<=14]` | #3593, #3607 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3559 `LOCATION <- (ID<=2, LENGTH<=40, REL-L<=1, RIVER<=11, TYPE<=6) [RHS<=14]` | #3557, #3561 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3588 `LOCATION <- (ERECTED<=15, LANES<=1.5, LENGTH<=150, RIVER<=1) [RHS<=14]` | #3558, #3569, #3570, #3577, #3578, #3580, #3581, #3589, #3602 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 14 | #3566 `LOCATION <- (ERECTED<=7, LENGTH<=150, REL-L<=0, RIVER<=1) [RHS<=14]` | #3563, #3601 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 14 | #3582 `LOCATION <- (ID<=2, LENGTH<=30, RIVER<=1, TYPE<=6) [RHS<=14]` | #3584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3626 `LOCATION <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=6, TYPE<=5) [RHS<=13]` | #3608, #3658, #3665, #3698, #3700, #3706 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 13 | #3610 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=13]` | #3734 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3612 `LOCATION <- (ERECTED<=8, LANES<=1.5, REL-L<=0, RIVER<=1, TYPE<=5) [RHS<=13]` | #3724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3667 `LOCATION <- (ERECTED<=5, LANES<=1.5, RIVER<=1, TYPE<=7) [RHS<=13]` | #3613, #3643, #3652, #3666 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 13 | #3624 `LOCATION <- (ERECTED<=7, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=13]` | #3614 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3616 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=110, REL-L<=0, SPAN<=5) [RHS<=13]` | #3632, #3709, #3726 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 13 | #3635 `LOCATION <- (LENGTH<=10, RIVER<=1, TYPE<=6) [RHS<=13]` | #3617, #3636, #3645, #3646, #3647, #3648, #3649, #3650, #3668, #3675, #3676, #3682, #3683, #3694, #3696, #3708, #3722 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3620 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=50, PURPOSE<=6, REL-L<=1, RIVER<=15, TYPE<=5) [RHS<=13]` | #3725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3623 `LOCATION <- (ERECTED<=12, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=13]` | #3660, #3710 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3625 `LOCATION <- (ID<=2, LENGTH<=40, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=13]` | #3627, #3628, #3629, #3630, #3653, #3654, #3655, #3662, #3681, #3684, #3714 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 13 | #3723 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=0.9, RIVER<=1, TYPE<=5) [RHS<=13]` | #3633, #3637 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3634 `LOCATION <- (ERECTED<=12, LANES<=1.5, PURPOSE<=6, RIVER<=1, SPAN<=15, TYPE<=7) [RHS<=13]` | #3687, #3704, #3711 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 13 | #3639 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=0.9, MATERIAL<=2, RIVER<=1, TYPE<=7) [RHS<=13]` | #3727 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3721 `LOCATION <- (LENGTH<=0, RIVER<=11) [RHS<=13]` | #3651 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3669 `LOCATION <- (LENGTH<=100, REL-L<=1, RIVER<=11, TYPE<=4) [RHS<=13]` | #3661, #3670, #3692, #3715, #3717 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3673 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=0.9, LENGTH<=110, REL-L<=0, TYPE<=7) [RHS<=13]` | #3672 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3699 `LOCATION <- (ERECTED<=7, ID<=1, LANES<=1.5, RIVER<=1, T-OR-D<=15, TYPE<=7) [RHS<=13]` | #3705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3702 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=7) [RHS<=13]` | #3703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3732 `LOCATION <- (ERECTED<=15, LANES<=1.5, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=13]` | #3720 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3856 `LOCATION <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=7) [RHS<=12]` | #3735, #3751, #3843, #3854, #3909, #3950, #3952, #3967, #4023, #4026, #4035, #4058 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 12 | #3812 `LOCATION <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=70, PURPOSE<=6, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=12]` | #3737, #3858, #3866, #3996, #4036, #4037 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #3738 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1, T-OR-D<=15) [RHS<=12]` | #3743, #3744, #3745, #3746, #3777, #3811, #3814, #3844, #3846, #3853, #3885, #3932, #3936, #3978, #4010, #4033, #4042 | condizione ridondante × 17 |
| RHS=LOCATION, soglia 12 | #3739 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=12]` | #4055 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3747 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=12]` | #3848, #3871, #3981, #3983, #4046, #4050 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #3787 `LOCATION <- (LANES<=1.5, LENGTH<=110, REL-L<=1, RIVER<=1) [RHS<=12]` | #3748, #3807, #3813, #3838, #3839, #3845, #3852, #3855, #3867, #3891, #3903, #3934, #3938, #3947, #3962, #3973, #3986, #4001, #4003, #4005, #4018, #4041 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #3750 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=12]` | #3869, #3910, #3968, #4027, #4034 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=LOCATION, soglia 12 | #3922 `LOCATION <- (ERECTED<=6, LANES<=1.5, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #3752, #3790, #3972 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #3921 `LOCATION <- (ERECTED<=1, LANES<=1.5, RIVER<=1, SPAN<=15) [RHS<=12]` | #3784, #3958, #3979, #4019 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3799 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=50, REL-L<=0, T-OR-D<=15, TYPE<=5) [RHS<=12]` | #3798, #3850 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3800 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=90, REL-L<=0, T-OR-D<=15, TYPE<=5) [RHS<=12]` | #4043, #4044, #4047, #4060 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 12 | #3801 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5) [RHS<=12]` | #3802, #3840, #3905, #3964, #3995 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3842 `LOCATION <- (ID<=2, LENGTH<=70, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=12]` | #3896, #3897, #3998 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3957 `LOCATION <- (CLEAR-G<=15, LENGTH<=10, REL-L<=0, TYPE<=7) [RHS<=12]` | #3847, #3913, #3980 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #4017 `LOCATION <- (ERECTED<=12, LANES<=1.5, LENGTH<=150, RIVER<=1) [RHS<=12]` | #3859, #3886, #3892, #3933, #3937, #3945, #3955, #3965, #3982, #3988, #4002, #4004, #4040, #4052 | condizione ridondante × 14 |
| RHS=LOCATION, soglia 12 | #3863 `LOCATION <- (ERECTED<=1, LANES<=1.5, RIVER<=1, TYPE<=4) [RHS<=12]` | #3970 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3985 `LOCATION <- (ERECTED<=14, LENGTH<=150, MATERIAL<=4, REL-L<=1, RIVER<=1, TYPE<=5) [RHS<=12]` | #3963 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4061 `LOCATION <- (CLEAR-G<=15, LENGTH<=30, PURPOSE<=6, REL-L<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #4123, #4147, #4169, #4174, #4176, #4181 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4089 `LOCATION <- (ERECTED<=15, LENGTH<=50, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=11]` | #4073, #4139, #4163 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 11 | #4165 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, REL-L<=0, TYPE<=6) [RHS<=11]` | #4077, #4188 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #4078 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=40, PURPOSE<=6, REL-L<=1, TYPE<=6) [RHS<=11]` | #4127, #4185 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #4166 `LOCATION <- (CLEAR-G<=15, LENGTH<=50, PURPOSE<=6, SPAN<=3, T-OR-D<=15, TYPE<=6) [RHS<=11]` | #4081, #4167, #4168 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4113 `LOCATION <- (ERECTED<=1, LANES<=1.5, REL-L<=1, RIVER<=1) [RHS<=11]` | #4083, #4116, #4124, #4142, #4182, #4194 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 11 | #4121 `LOCATION <- (LENGTH<=40, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=11]` | #4108 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4112 `LOCATION <- (CLEAR-G<=15, ERECTED<=15, LANES<=1.5, LENGTH<=50, PURPOSE<=6, REL-L<=1, TYPE<=6) [RHS<=11]` | #4201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4131 `LOCATION <- (ERECTED<=5, LANES<=1.5, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=11]` | #4132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4150 `LOCATION <- (ERECTED<=7, LANES<=1.5, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=11]` | #4134 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #4215 `LOCATION <- (ERECTED<=0, LANES<=1.5, RIVER<=1) [RHS<=10]` | #4217, #4238, #4255 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #4234 `LOCATION <- (ERECTED<=7, LANES<=1.5, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=10]` | #4229 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #4252 `LOCATION <- (ERECTED<=5, LANES<=1.5, MATERIAL<=4, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=10]` | #4253 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 9 | #4270 `LOCATION <- (LANES<=1.5, LENGTH<=40, RIVER<=11, TYPE<=6) [RHS<=9]` | #4267 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 9 | #4279 `LOCATION <- (ERECTED<=6, LENGTH<=150, REL-L<=0, RIVER<=1) [RHS<=9]` | #4268, #4273, #4281, #4283, #4290 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 9 | #4284 `LOCATION <- (ERECTED<=1, LANES<=1.5, MATERIAL<=4, REL-L<=0, RIVER<=1) [RHS<=9]` | #4269 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #4301 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=50, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=8]` | #4333, #4338, #4352, #4371, #4372, #4376, #4381, #4399, #4400 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 8 | #4346 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=8]` | #4303, #4335, #4368, #4369, #4404 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 8 | #4306 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=50, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=8]` | #4408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4323 `LOCATION <- (LANES<=1.5, LENGTH<=50, RIVER<=11, TYPE<=5) [RHS<=8]` | #4332, #4344, #4370, #4387, #4388 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 8 | #4351 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=50, PURPOSE<=6, SPAN<=3, T-OR-D<=15, TYPE<=6) [RHS<=8]` | #4380, #4398, #4407 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 7 | #4796 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=40, PURPOSE<=6) [RHS<=7]` | #4417, #4418, #4459, #4462, #4463, #4563, #4579, #4580, #4588, #4589, #4616, #4700, #4767, #4769, #4776, #4778 | condizione ridondante × 16 |
| RHS=LOCATION, soglia 7 | #4567 `LOCATION <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=7]` | #4421, #4446, #4456, #4509, #4510, #4528, #4532, #4540, #4558, #4575, #4666, #4667, #4673, #4694, #4696, #4711, #4713, #4728, #4751, #4753, #4797 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4424 `LOCATION <- (LANES<=1.5, LENGTH<=40, RIVER<=1, T-OR-D<=15) [RHS<=7]` | #4422, #4481, #4490, #4501, #4517, #4541, #4562, #4608, #4702, #4712, #4720, #4793 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4425 `LOCATION <- (LANES<=1.5, LENGTH<=20, RIVER<=11, T-OR-D<=15) [RHS<=7]` | #4625, #4626 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #4603 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=40, PURPOSE<=6, TYPE<=4) [RHS<=7]` | #4437, #4449, #4450, #4527, #4550, #4578, #4582, #4663, #4664, #4758, #4759 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 7 | #4749 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, REL-L<=0, TYPE<=5) [RHS<=7]` | #4438, #4439, #4464, #4498, #4548, #4549, #4565, #4581, #4604, #4607, #4699, #4774, #4775 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=LOCATION, soglia 7 | #4692 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=30, PURPOSE<=6, TYPE<=5) [RHS<=7]` | #4451, #4486, #4505, #4511, #4522, #4568, #4573, #4592, #4621, #4661, #4668, #4755 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 7 | #4499 `LOCATION <- (LENGTH<=20, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=7]` | #4488, #4756 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #4515 `LOCATION <- (LANES<=1.5, LENGTH<=40, RIVER<=11, TYPE<=5) [RHS<=7]` | #4521, #4560, #4598, #4612, #4640, #4669, #4688, #4740 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4674 `LOCATION <- (CLEAR-G<=15, LENGTH<=10, REL-L<=0, TYPE<=6) [RHS<=7]` | #4587, #4618, #4748, #4762 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #4752 `LOCATION <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=6, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=7]` | #4617, #4750 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #4683 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=40, PURPOSE<=6, RIVER<=13, SPAN<=5, TYPE<=6) [RHS<=7]` | #4764 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #4822 `LOCATION <- (ERECTED<=15, LANES<=1.5, LENGTH<=50, MATERIAL<=2, RIVER<=1) [RHS<=6]` | #4805, #4977, #5004, #5029, #5101, #5157 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #4825 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=60, REL-L<=0, SPAN<=5) [RHS<=6]` | #4853, #4895, #4906, #4907, #4950, #4959, #4963, #4971, #5003, #5041, #5043, #5116, #5119, #5176, #5193, #5203, #5249, #5281, #5283 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 6 | #4879 `LOCATION <- (ERECTED<=1, ID<=1, LANES<=1.5, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=6]` | #4981 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #5110 `LOCATION <- (CLEAR-G<=15, LENGTH<=30, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=6]` | #4889, #4935, #4936, #4945, #4949, #4964, #4970, #4985, #4986, #5042, #5111, #5113, #5118, #5142, #5143, #5175, #5228, #5237 | condizione ridondante × 18 |
| RHS=LOCATION, soglia 6 | #5055 `LOCATION <- (CLEAR-G<=15, ERECTED<=8, LANES<=1.5, LENGTH<=150, REL-L<=0, TYPE<=5) [RHS<=6]` | #5190, #5204 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 5 | #5337 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=5]` | #5288, #5322, #5360, #5366, #5368, #5375, #5379, #5413, #5426, #5440 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 5 | #5344 `LOCATION <- (CLEAR-G<=15, LENGTH<=10, REL-L<=0, TYPE<=5) [RHS<=5]` | #5304, #5307, #5415, #5416, #5418, #5466, #5467 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 5 | #5335 `LOCATION <- (CLEAR-G<=15, LENGTH<=20, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=5]` | #5310, #5369, #5429 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #5562 `LOCATION <- (ERECTED<=13, LANES<=1.5, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=4]` | #5470, #5476, #5495, #5538, #5587, #5634, #5635, #5651, #5655, #5680, #5682, #5696, #5706, #5714, #5735, #5739, #5779, #5802, #5804, #5806 | condizione ridondante × 20 |
| RHS=LOCATION, soglia 4 | #5541 `LOCATION <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=10, REL-L<=0, TYPE<=7) [RHS<=4]` | #5498, #5519, #5540, #5577, #5579, #5582, #5603, #5607, #5609, #5662, #5698, #5722, #5724, #5725, #5757, #5761, #5762, #5785, #5787, #5798 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 4 | #5641 `LOCATION <- (CLEAR-G<=15, ERECTED<=15, LANES<=1.5, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=4]` | #5580, #5597, #5606, #5639 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 4 | #5583 `LOCATION <- (CLEAR-G<=15, LENGTH<=0, REL-L<=0, TYPE<=6) [RHS<=4]` | #5710 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 3 | #5948 `LOCATION <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=0, RIVER<=11) [RHS<=3]` | #5851, #5883 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 3 | #5864 `LOCATION <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=0, REL-L<=0, TYPE<=7) [RHS<=3]` | #5892, #5894, #5903, #5973, #6011, #6013, #6019 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=LOCATION, soglia 3 | #5873 `LOCATION <- (CLEAR-G<=15, LENGTH<=0, REL-L<=0, SPAN<=5, TYPE<=6) [RHS<=3]` | #5877, #5991 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 3 | #5880 `LOCATION <- (CLEAR-G<=15, LENGTH<=0, REL-L<=0, TYPE<=5) [RHS<=3]` | #5900, #5952, #5975, #5976, #6024 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 2 | #6151 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=0, PURPOSE<=6, REL-L<=0) [RHS<=2]` | #6027, #6029, #6073, #6075, #6120, #6125, #6133, #6137, #6147, #6157, #6170, #6171, #6209, #6224, #6226, #6228, #6235, #6236, #6249 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=ERECTED, soglia 15 | #6515 `ERECTED <- (CLEAR-G<=15, ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=6, REL-L<=1, T-OR-D<=15) [RHS<=15]` | #6393, #6472, #6503, #6504, #6505, #6506, #6529, #6530, #6531, #6542, #6543, #6550, #6554, #6557, #6558, #6559 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=ERECTED, soglia 15 | #6415 `ERECTED <- (ID<=1, LANES<=1.5, LENGTH<=20, MATERIAL<=4, PURPOSE<=6) [RHS<=15]` | #6551, #6595, #6642 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=ERECTED, soglia 15 | #6591 `ERECTED <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=60, LOCATION<=1, SPAN<=5) [RHS<=15]` | #6594 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 8 | #6683 `PURPOSE <- (TYPE<=15) [RHS<=8]` | #6681, #6682, #6686, #6687, #6688, #6690, #6691 | sbilanciata × 7 |
| RHS=PURPOSE, soglia 7 | #6693 `PURPOSE <- (ERECTED<=6, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=7]` | #6694, #6867, #6906 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6857 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #6695, #6697, #6713, #6745, #6754, #6803, #6824, #6830 | condizione ridondante × 8 |
| RHS=PURPOSE, soglia 7 | #6696 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #6709, #6721, #6740, #6851 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6699 `PURPOSE <- (CLEAR-G<=15, ERECTED<=14, LENGTH<=150, TYPE<=5) [RHS<=7]` | #6775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6700 `PURPOSE <- (ERECTED<=15, LENGTH<=150, MATERIAL<=4, REL-L<=1, TYPE<=5) [RHS<=7]` | #6804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6701 `PURPOSE <- (ERECTED<=0, ID<=1) [RHS<=7]` | #6732, #6768, #6781, #6880 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #6800 `PURPOSE <- (ERECTED<=15, LOCATION<=2, MATERIAL<=2, SPAN<=15) [RHS<=7]` | #6702 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6799 `PURPOSE <- (ERECTED<=14, LOCATION<=15, MATERIAL<=2, SPAN<=15) [RHS<=7]` | #6703, #6764, #6794, #6841, #6892 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6915 `PURPOSE <- (ERECTED<=6, RIVER<=11, SPAN<=3) [RHS<=7]` | #6704, #6746, #6749, #6785, #6835, #6836, #6896 | condizione ridondante × 7 |
| RHS=PURPOSE, soglia 7 | #6902 `PURPOSE <- (ERECTED<=6, LOCATION<=15, SPAN<=3) [RHS<=7]` | #6705, #6840 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6706 `PURPOSE <- (CLEAR-G<=15, ERECTED<=15, LOCATION<=0, SPAN<=15) [RHS<=7]` | #6780, #6802 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6760 `PURPOSE <- (ERECTED<=3, LOCATION<=15, T-OR-D<=15, TYPE<=7) [RHS<=7]` | #6707, #6787, #6845, #6864 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6710 `PURPOSE <- (ERECTED<=3, LENGTH<=150, SPAN<=5) [RHS<=7]` | #6743 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6711 `PURPOSE <- (ERECTED<=6, LENGTH<=40, SPAN<=5) [RHS<=7]` | #6737, #6884 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6712 `PURPOSE <- (ERECTED<=6, LENGTH<=150, SPAN<=3) [RHS<=7]` | #6865 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6714 `PURPOSE <- (LENGTH<=90, LOCATION<=1, TYPE<=4) [RHS<=7]` | #6722, #6735 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6747 `PURPOSE <- (ERECTED<=14, RIVER<=11, SPAN<=15, TYPE<=5) [RHS<=7]` | #6715, #6718, #6720, #6771, #6895 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6717 `PURPOSE <- (CLEAR-G<=15, LENGTH<=90, LOCATION<=0) [RHS<=7]` | #6734, #6750, #6753, #6823 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6724 `PURPOSE <- (ERECTED<=3, LOCATION<=7, MATERIAL<=4) [RHS<=7]` | #6725, #6729, #6730 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6832 `PURPOSE <- (CLEAR-G<=15, ERECTED<=2, LOCATION<=15) [RHS<=7]` | #6726, #6853 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #6728 `PURPOSE <- (ERECTED<=3, ID<=1, RIVER<=11, T-OR-D<=15) [RHS<=7]` | #6805, #6806, #6807, #6828 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6736 `PURPOSE <- (ERECTED<=3, LENGTH<=150, TYPE<=7) [RHS<=7]` | #6868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6922 `PURPOSE <- (ERECTED<=2, LENGTH<=80) [RHS<=7]` | #6741, #6817 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6744 `PURPOSE <- (ERECTED<=15, LENGTH<=150, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #6882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6751 `PURPOSE <- (LENGTH<=20, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #6916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6755 `PURPOSE <- (ERECTED<=15, LOCATION<=15, MATERIAL<=2, REL-L<=1, SPAN<=15) [RHS<=7]` | #6894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6756 `PURPOSE <- (ERECTED<=15, ID<=1, LENGTH<=150, MATERIAL<=2) [RHS<=7]` | #6796, #6912 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6757 `PURPOSE <- (ERECTED<=15, ID<=1, LOCATION<=15, MATERIAL<=2, SPAN<=15) [RHS<=7]` | #6818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6758 `PURPOSE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #6767 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6784 `PURPOSE <- (ERECTED<=4, RIVER<=11, T-OR-D<=15, TYPE<=5) [RHS<=7]` | #6759, #6885 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6914 `PURPOSE <- (ERECTED<=4, RIVER<=11, SPAN<=5) [RHS<=7]` | #6770, #6773, #6839, #6878, #6879 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 7 | #6772 `PURPOSE <- (ERECTED<=15, MATERIAL<=2, RIVER<=11, SPAN<=5) [RHS<=7]` | #6820 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6834 `PURPOSE <- (CLEAR-G<=15, ERECTED<=3, LOCATION<=9) [RHS<=7]` | #6774, #6777, #6827, #6856, #6901, #6903 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=PURPOSE, soglia 7 | #6788 `PURPOSE <- (CLEAR-G<=15, ERECTED<=2, RIVER<=11) [RHS<=7]` | #6778, #6831 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #6782 `PURPOSE <- (ERECTED<=2, LOCATION<=15, MATERIAL<=4, REL-L<=0) [RHS<=7]` | #6881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6783 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #6813, #6909 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6789 `PURPOSE <- (CLEAR-G<=15, ERECTED<=3, ID<=1, LOCATION<=9) [RHS<=7]` | #6812, #6846, #6847 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #6790 `PURPOSE <- (CLEAR-G<=15, ERECTED<=2, ID<=1, LOCATION<=15) [RHS<=7]` | #6811, #6874, #6875 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #6842 `PURPOSE <- (ERECTED<=15, LOCATION<=2, SPAN<=15, TYPE<=5) [RHS<=7]` | #6793 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6900 `PURPOSE <- (ERECTED<=6, LOCATION<=9, SPAN<=5) [RHS<=7]` | #6816 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6819 `PURPOSE <- (ERECTED<=14, LOCATION<=9, MATERIAL<=2, RIVER<=11, SPAN<=15) [RHS<=7]` | #6837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6886 `PURPOSE <- (LENGTH<=40, REL-L<=0, TYPE<=5) [RHS<=7]` | #6821, #6893 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6822 `PURPOSE <- (LENGTH<=20, LOCATION<=0) [RHS<=7]` | #6825, #6871 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6854 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #6826 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6829 `PURPOSE <- (ERECTED<=14, LENGTH<=150, RIVER<=11, TYPE<=5) [RHS<=7]` | #6898 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6848 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=15, MATERIAL<=4) [RHS<=7]` | #6872, #6873 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6852 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=4) [RHS<=7]` | #6849 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6887 `PURPOSE <- (LENGTH<=40, REL-L<=1, TYPE<=4) [RHS<=7]` | #6850 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6862 `PURPOSE <- (ID<=1, LENGTH<=40, MATERIAL<=2) [RHS<=7]` | #6904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6921 `PURPOSE <- (ERECTED<=1, LENGTH<=150) [RHS<=7]` | #6888 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6889 `PURPOSE <- (ERECTED<=15, LENGTH<=20, MATERIAL<=2) [RHS<=7]` | #6897 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #6945 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=2, MATERIAL<=4, TYPE<=7) [RHS<=6]` | #6934, #6935, #6946, #6948, #6949, #6951, #6952, #6954, #6956, #6957, #6960 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 6 | #6955 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=2, T-OR-D<=15, TYPE<=6) [RHS<=6]` | #6950 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 4 | #6965 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #6966, #6987, #6991, #6992 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #6975 `PURPOSE <- (ERECTED<=1, ID<=1, LOCATION<=4, MATERIAL<=4, TYPE<=7) [RHS<=4]` | #6989, #6993 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 4 | #6985 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, T-OR-D<=15, TYPE<=6) [RHS<=4]` | #6981, #6982, #6983 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #7114 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=0) [RHS<=0]` | #7002, #7095, #7101, #7103, #7107, #7159, #7160, #7237, #7273, #7288, #7290, #7298, #7306, #7307, #7331, #7353, #7430, #7479, #7482, #7509, #7555, #7593, #7649, #7746, #7759, #7783, #7804, #7814, #7819, #7820, #7821, #7832 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7052 `PURPOSE <- (ERECTED<=0, MATERIAL<=4, RIVER<=13, TYPE<=4) [RHS<=0]` | #7003, #7097, #7168, #7204, #7218, #7493, #7494, #7577, #7647, #7648, #7798 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7356 `PURPOSE <- (ERECTED<=13, LENGTH<=20, LOCATION<=15, MATERIAL<=2) [RHS<=0]` | #7004, #7013, #7014, #7069, #7105, #7106, #7132, #7133, #7162, #7231, #7257, #7314, #7413, #7591, #7595, #7620, #7626, #7642, #7643, #7644, #7645, #7659, #7720, #7722, #7723, #7733, #7750, #7755, #7836, #7837, #7838, #7839 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7030 `PURPOSE <- (ERECTED<=15, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #7005, #7021, #7067, #7070, #7161, #7167, #7258 | condizione ridondante × 7 |
| RHS=PURPOSE, soglia 0 | #7008 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=150, LOCATION<=4) [RHS<=0]` | #7187, #7305, #7495 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #7254 `PURPOSE <- (LANES<=1.5, LENGTH<=40, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #7022, #7040, #7059, #7068, #7104, #7131, #7163, #7181, #7182, #7185, #7200, #7230, #7234, #7309, #7310, #7311, #7312, #7313, #7315, #7360, #7414, #7420, #7427, #7429, #7480, #7560, #7660, #7667, #7727, #7742, #7744, #7787, #7793 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #7028 `PURPOSE <- (LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=0]` | #7023, #7035, #7092, #7093, #7113, #7164, #7176, #7183, #7184, #7250, #7252, #7253, #7255, #7269, #7324, #7333, #7334, #7361, #7373, #7468, #7505, #7508, #7518, #7543, #7558, #7559, #7561, #7564, #7578, #7614, #7650, #7669, #7670, #7671, #7739, #7740, #7745, #7797, #7803 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #7589 `PURPOSE <- (ERECTED<=11, LOCATION<=1, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #7025, #7049, #7148, #7240, #7242, #7446, #7459, #7460, #7511, #7632, #7805, #7806, #7810 | condizione ridondante × 13 |
| RHS=PURPOSE, soglia 0 | #7633 `PURPOSE <- (ERECTED<=3, LOCATION<=1, MATERIAL<=4, SPAN<=15, T-OR-D<=15, TYPE<=6) [RHS<=0]` | #7026, #7147, #7151, #7152, #7243, #7244, #7471, #7472, #7473, #7474, #7634, #7776, #7779, #7780 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #7635 `PURPOSE <- (ERECTED<=6, LOCATION<=1, MATERIAL<=4, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=0]` | #7027, #7245, #7247 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #7029 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=13, TYPE<=5) [RHS<=0]` | #7666, #7735 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #7034 `PURPOSE <- (ERECTED<=0, ID<=1, LANES<=1.5, MATERIAL<=4) [RHS<=0]` | #7304 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #7840 `PURPOSE <- (ERECTED<=0, LENGTH<=150) [RHS<=0]` | #7041, #7045, #7047, #7051, #7073, #7075, #7081, #7083, #7116, #7117, #7134, #7192, #7233, #7325, #7362, #7364, #7365, #7366, #7367, #7368, #7376, #7416, #7417, #7434, #7457, #7467, #7489, #7501, #7514, #7541, #7562, #7587, #7615, #7616, #7665, #7674, #7676, #7677, #7680, #7688, #7689, #7714, #7715, #7717, #7718, #7762, #7770, #7771, #7818, #7823, #7824, #7835 | condizione ridondante × 52 |
| RHS=PURPOSE, soglia 0 | #7043 `PURPOSE <- (ERECTED<=0, LOCATION<=15, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #7610, #7685 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #7458 `PURPOSE <- (CLEAR-G<=15, ERECTED<=6, LANES<=1.5, LOCATION<=1, MATERIAL<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #7048, #7808 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7528 `PURPOSE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=70, LOCATION<=4, REL-L<=1) [RHS<=0]` | #7066, #7222, #7328, #7330, #7463, #7768 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=PURPOSE, soglia 0 | #7089 `PURPOSE <- (ID<=1, LOCATION<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #7211 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #7507 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #7142, #7143, #7144, #7372, #7438, #7443, #7444, #7454, #7456, #7469, #7470, #7598, #7767, #7777, #7778 | condizione ridondante × 15 |
| RHS=PURPOSE, soglia 0 | #7781 `PURPOSE <- (ERECTED<=11, ID<=1, LOCATION<=3, MATERIAL<=2, SPAN<=5, TYPE<=7) [RHS<=0]` | #7153, #7344, #7475 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #7158 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=150, LOCATION<=5, SPAN<=5) [RHS<=0]` | #7401, #7773 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #7198 `PURPOSE <- (LANES<=0.9, LENGTH<=20, REL-L<=0, T-OR-D<=15, TYPE<=7) [RHS<=0]` | #7203, #7223, #7453, #7769 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #7287 `PURPOSE <- (ID<=1, LENGTH<=40, LOCATION<=5, MATERIAL<=2) [RHS<=0]` | #7208, #7209, #7264, #7289, #7291, #7323, #7352, #7436, #7532, #7741, #7748, #7760, #7831 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #7629 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, SPAN<=15, T-OR-D<=15, TYPE<=6) [RHS<=0]` | #7241 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #7636 `PURPOSE <- (ERECTED<=13, LOCATION<=1, MATERIAL<=2, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=0]` | #7248 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #7249 `PURPOSE <- (LANES<=1.5, LENGTH<=20, LOCATION<=4, MATERIAL<=2) [RHS<=0]` | #7426, #7465, #7481, #7726, #7794, #7847 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #7284 `PURPOSE <- (LANES<=0.9, LENGTH<=0, REL-L<=0, RIVER<=11) [RHS<=0]` | #7329, #7357, #7513, #7594, #7668, #7765, #7795 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #7293 `PURPOSE <- (ERECTED<=15, LANES<=0.9, LENGTH<=20, REL-L<=0, SPAN<=5) [RHS<=0]` | #7603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7786 `PURPOSE <- (ERECTED<=0, ID<=1, LOCATION<=15, REL-L<=0) [RHS<=0]` | #7391, #7411, #7826, #7829 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #7506 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #7408, #7455, #7693, #7828 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #7409 `PURPOSE <- (LANES<=0.9, LENGTH<=20, REL-L<=1, RIVER<=11, SPAN<=5, T-OR-D<=15) [RHS<=0]` | #7437 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7431 `PURPOSE <- (ERECTED<=15, LANES<=0.9, LENGTH<=110, LOCATION<=3) [RHS<=0]` | #7433, #7592, #7609, #7621, #7622, #7623, #7624, #7627, #7725, #7734, #7743, #7751, #7792 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #7842 `PURPOSE <- (LANES<=0.9, LENGTH<=150, LOCATION<=2, TYPE<=4) [RHS<=0]` | #7464, #7576, #7651, #7655, #7658, #7697, #7752, #7813, #7843, #7850 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #7646 `PURPOSE <- (ERECTED<=15, LOCATION<=0, SPAN<=5, T-OR-D<=15) [RHS<=0]` | #7531, #7757, #7775 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7652 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, SPAN<=5, TYPE<=7) [RHS<=0]` | #7749, #7811 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #7695 `PURPOSE <- (LANES<=0.9, LENGTH<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #7790 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #7796 `PURPOSE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=70, LOCATION<=3) [RHS<=0]` | #7845 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7851 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #7852 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 100 | #7892 `LENGTH <- (ID<=1, LOCATION<=0, REL-L<=0, SPAN<=15, TYPE<=4) [RHS<=100]` | #7890 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 90 | #7894 `LENGTH <- (ERECTED<=4, LANES<=1.5, LOCATION<=0) [RHS<=90]` | #7895, #7896, #7897, #7898, #7899, #7901 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 50 | #7952 `LENGTH <- (ID<=1, LOCATION<=0, PURPOSE<=7, REL-L<=0, TYPE<=5) [RHS<=50]` | #7947, #7948, #7949, #7950, #7957, #7958 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 50 | #7962 `LENGTH <- (CLEAR-G<=15, ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=50]` | #7951, #7953, #7960, #7961 | condizione ridondante × 4 |
| RHS=LENGTH, soglia 0 | #8056 `LENGTH <- (ERECTED<=15, LOCATION<=0, MATERIAL<=2, PURPOSE<=6, T-OR-D<=15) [RHS<=0]` | #8057, #8071, #8084, #8097, #8120, #8136 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LENGTH, soglia 0 | #8149 `LENGTH <- (CLEAR-G<=15, ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0, T-OR-D<=15, TYPE<=4) [RHS<=0]` | #8068, #8156, #8157 | condizione ridondante × 3 |
| RHS=LENGTH, soglia 0 | #8124 `LENGTH <- (CLEAR-G<=15, ERECTED<=4, LANES<=1.5, LOCATION<=0) [RHS<=0]` | #8096, #8113, #8115, #8125, #8191, #8229 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8236 `LANES <- (ERECTED<=15, LENGTH<=20, RIVER<=11, T-OR-D<=15, TYPE<=7) [RHS<=1]` | #8307, #8419, #8523, #8524, #8649 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 1 | #8262 `LANES <- (CLEAR-G<=15, ERECTED<=0, ID<=2, LOCATION<=1, T-OR-D<=15, TYPE<=7) [RHS<=1]` | #8273, #8274, #8337, #8478, #8533, #8607, #8625, #8665, #8714 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LANES, soglia 1 | #8730 `LANES <- (ERECTED<=13, LOCATION<=0, T-OR-D<=15) [RHS<=1]` | #8278, #8545, #8605, #8614, #8619 | condizione ridondante × 5 |
| RHS=LANES, soglia 1 | #8318 `LANES <- (CLEAR-G<=15, ERECTED<=9, LENGTH<=70, LOCATION<=6) [RHS<=1]` | #8536, #8603, #8638, #8639, #8642 | condizione ridondante × 5 |
| RHS=LANES, soglia 1 | #8320 `LANES <- (CLEAR-G<=15, ERECTED<=4, LENGTH<=70, LOCATION<=10) [RHS<=1]` | #8440, #8643, #8659, #8723, #8726 | condizione ridondante × 5 |
| RHS=LANES, soglia 1 | #8323 `LANES <- (CLEAR-G<=15, ERECTED<=5, LENGTH<=30, LOCATION<=15) [RHS<=1]` | #8644, #8724 | condizione ridondante × 2 |
| RHS=LANES, soglia 1 | #8388 `LANES <- (CLEAR-G<=15, ERECTED<=13, LENGTH<=140, LOCATION<=6, SPAN<=5) [RHS<=1]` | #8389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8481 `LANES <- (ERECTED<=7, ID<=1, LENGTH<=100, MATERIAL<=4, SPAN<=5) [RHS<=1]` | #8411, #8661, #8699, #8702, #8756 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8666 `LANES <- (CLEAR-G<=15, ID<=1, LOCATION<=1, REL-L<=0, SPAN<=5, T-OR-D<=15) [RHS<=1]` | #8560, #8608, #8626, #8645, #8705, #8715 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 1 | #8664 `LANES <- (CLEAR-G<=15, ERECTED<=15, LOCATION<=1, REL-L<=0, SPAN<=5, T-OR-D<=15) [RHS<=1]` | #8676, #8677 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #8994 `LANES <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #8782, #8783, #8784, #8788, #8827, #8843, #8848, #8849, #8850, #8851, #8894, #8919, #8923, #8960, #8963, #8964, #8976, #8996, #8998, #9000, #9020, #9049, #9050, #9073, #9106, #9108, #9134, #9169, #9170, #9171, #9172, #9173, #9177, #9178, #9183, #9184, #9187, #9231, #9272, #9274, #9276, #9302, #9304, #9306, #9347, #9349, #9351, #9379, #9429, #9434, #9436, #9438, #9443, #9445, #9447, #9449, #9495, #9541, #9542, #9543, #9544, #9590, #9591, #9608, #9649, #9683, #9714, #9715, #9716, #9723, #9727, #9728, #9729, #9762, #9763, #9772, #9801, #9802, #9804, #9861, #9863, #9877, #9885, #9886, #9887, #9899, #9931, #9933, #9984, #9986, #9988, #9991, #9993, #10014, #10015, #10035, #10056, #10058, #10060, #10081, #10142, #10144, #10170, #10180, #10182, #10185, #10203, #10205, #10207, #10209, #10211, #10213, #10228, #10258, #10259, #10260, #10267, #10275, #10277, #10278, #10279, #10316, #10323, #10325, #10327, #10329, #10344, #10359, #10361, #10371, #10373, #10388, #10390, #10392, #10394, #10401, #10402, #10403, #10404, #10405, #10406, #10407, #10408, #10409, #10410, #10430, #10432, #10458, #10460 | condizione ridondante × 148; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #9770 `LANES <- (ERECTED<=7, LENGTH<=30, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #8809, #9606, #9882, #10159 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #9689 `LANES <- (CLEAR-G<=15, ERECTED<=9, LENGTH<=90, LOCATION<=6, TYPE<=5) [RHS<=0]` | #8810, #8825, #8826, #8867, #8868, #8884, #8885, #8968, #9014, #9015, #9393, #9394, #9395, #9396, #9397, #9398, #9399, #9472, #9545, #9667, #9668, #9669, #9670, #9690, #9691, #9692, #9764, #9765, #9766, #9767, #9768, #9769, #9775, #9776, #9777, #9778, #9793, #9842, #9858, #9883, #9884, #9922, #9974, #10020, #10021, #10068, #10069, #10070, #10071, #10146, #10283, #10289, #10411, #10413, #10416 | condizione ridondante × 48; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=LANES, soglia 0 | #9348 `LANES <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=7, SPAN<=5, TYPE<=5) [RHS<=0]` | #8893, #8918, #8922, #8959, #8961, #8975, #8995, #8997, #9007, #9040, #9072, #9105, #9107, #9120, #9135, #9186, #9188, #9232, #9273, #9275, #9300, #9303, #9305, #9307, #9350, #9352, #9380, #9432, #9435, #9437, #9439, #9444, #9446, #9448, #9466, #9607, #9648, #9664, #9684, #9718, #9760, #9761, #9794, #9803, #9835, #9862, #9872, #9896, #9930, #9932, #9983, #9985, #9987, #9990, #9992, #10054, #10057, #10059, #10061, #10082, #10143, #10145, #10171, #10181, #10183, #10202, #10204, #10206, #10208, #10210, #10212, #10214, #10261, #10265, #10266, #10274, #10276, #10315, #10317, #10324, #10326, #10328, #10330, #10358, #10360, #10370, #10372, #10387, #10389, #10391, #10393, #10418, #10431, #10433, #10459 | condizione ridondante × 90; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 0 | #8920 `LANES <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #9031, #9370, #9474 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #8924 `LANES <- (CLEAR-G<=15, ERECTED<=0, ID<=1, LOCATION<=12, T-OR-D<=15, TYPE<=6) [RHS<=0]` | #8925, #10113 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #9017 `LANES <- (ERECTED<=15, LENGTH<=20, PURPOSE<=7, SPAN<=5, T-OR-D<=15, TYPE<=7) [RHS<=0]` | #9197, #9685, #10091, #10229, #10314 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 0 | #9019 `LANES <- (CLEAR-G<=15, ERECTED<=1, ID<=1, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=0]` | #9051, #9433, #9662, #9663, #9779, #9914, #10012, #10080 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #9077 `LANES <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=30, LOCATION<=15) [RHS<=0]` | #9078, #9408, #9597 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #10423 `LANES <- (ERECTED<=13, LOCATION<=0, PURPOSE<=7, T-OR-D<=15) [RHS<=0]` | #9227, #9334, #9473, #9746, #9898, #10424 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #9647 `LANES <- (CLEAR-G<=15, ERECTED<=15, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=5, T-OR-D<=15) [RHS<=0]` | #9233, #9989, #10013 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #9493 `LANES <- (ERECTED<=7, ID<=1, LENGTH<=100, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #9281, #9701, #9938, #10172, #10226, #10255 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #10462 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #10461, #10490, #10527, #10528, #10560, #10566, #10660, #10765, #10843, #10844, #10845, #10854, #11004, #11064, #11185, #11208 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #11079 `CLEAR-G <- (ERECTED<=13, LENGTH<=40, TYPE<=4) [RHS<=0]` | #10463, #10543, #10544, #10548, #10631, #10632, #10635, #10636, #10670, #10707, #10708, #10737, #10738, #10910, #10913, #10939, #10958, #10959, #11042, #11085 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10849 `CLEAR-G <- (ERECTED<=11, LENGTH<=10, REL-L<=1) [RHS<=0]` | #10473, #10507, #10531, #10693, #10711, #10898, #10899, #10938, #10976, #10991, #11083 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10696 `CLEAR-G <- (LENGTH<=10, LOCATION<=7, MATERIAL<=2) [RHS<=0]` | #10485, #10487, #10504, #10508, #10540, #10541, #10571, #10573, #10611, #10640, #10685, #10739, #10753, #10754, #10788, #10800, #10802, #10824, #10914, #10946, #10966, #11022, #11023, #11044, #11061, #11072, #11073, #11074, #11130, #11131, #11145, #11146, #11159, #11179, #11190, #11192, #11210 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10572 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #10486, #10495, #10686, #10803, #10930, #10945, #11043, #11191 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10628 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #10505, #10815, #10860, #11096, #11110 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10713 `CLEAR-G <- (ID<=1, LOCATION<=0, TYPE<=3) [RHS<=0]` | #10516, #10524, #10901 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #10523 `CLEAR-G <- (ID<=1, LANES<=1.5, LOCATION<=0) [RHS<=0]` | #10536, #10605, #10662, #10893, #10921, #11020, #11126, #11127, #11140, #11205 | condizione ridondante × 10 |
| RHS=CLEAR-G, soglia 0 | #10552 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #10570, #10629, #10809, #10877, #10927, #11018, #11203 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #10568 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=0]` | #10579, #10607, #10853, #10855, #11035, #11045, #11116, #11209, #11211 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #10774 `CLEAR-G <- (ERECTED<=7, LANES<=1.5, LOCATION<=1, T-OR-D<=15, TYPE<=7) [RHS<=0]` | #10578, #10852 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #11169 `CLEAR-G <- (ERECTED<=3, LANES<=1.5, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #10617, #10682, #10740, #11013 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #10678 `CLEAR-G <- (LENGTH<=70, LOCATION<=1, REL-L<=0) [RHS<=0]` | #10641, #10642, #10679, #10684, #10698, #10699, #10787, #10789, #10801, #10868, #10885, #10970, #11063, #11070 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #10655 `CLEAR-G <- (ID<=1, LANES<=1.5, LOCATION<=1, TYPE<=4) [RHS<=0]` | #10948, #11095 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #10665 `CLEAR-G <- (ID<=1, LENGTH<=70, LOCATION<=7, REL-L<=0) [RHS<=0]` | #10987, #10990, #11024, #11129, #11222 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #10667 `CLEAR-G <- (LOCATION<=0, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #10969, #11078 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #10669 `CLEAR-G <- (ERECTED<=15, LANES<=0.9, LOCATION<=0) [RHS<=0]` | #10818, #10829 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #11141 `CLEAR-G <- (ERECTED<=13, LANES<=0.9, LOCATION<=1, T-OR-D<=15) [RHS<=0]` | #10683, #10775, #11056, #11091 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #10940 `CLEAR-G <- (ERECTED<=3, ID<=1, LANES<=1.5, LOCATION<=1) [RHS<=0]` | #10761, #10786, #10799, #10983 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #10805 `CLEAR-G <- (ID<=1, LANES<=1.5, LOCATION<=1, MATERIAL<=4, T-OR-D<=15) [RHS<=0]` | #11202 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10889 `CLEAR-G <- (ERECTED<=15, LANES<=1.5, LOCATION<=1, MATERIAL<=4, T-OR-D<=15) [RHS<=0]` | #10890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10912 `CLEAR-G <- (LENGTH<=150, LOCATION<=1, MATERIAL<=4, TYPE<=6) [RHS<=0]` | #11071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #11025 `CLEAR-G <- (LANES<=1.5, LOCATION<=1, MATERIAL<=4, REL-L<=15, TYPE<=5) [RHS<=0]` | #11204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #11122 `CLEAR-G <- (LANES<=1.5, LOCATION<=1, REL-L<=15, SPAN<=5, TYPE<=4) [RHS<=0]` | #11123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11231 `T-OR-D <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #11848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11508 `T-OR-D <- (LANES<=1.5, LENGTH<=50, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #11232, #11296, #11297, #11307, #11348, #11383, #11386, #11388, #11390, #11398, #11435, #11436, #11441, #11542, #11545, #11548, #11591, #11592, #11593, #11595, #11608, #11612, #11622, #11624, #11625, #11647, #11650, #11651, #11656, #11672, #11712, #11713, #11714, #11722, #11748, #11749, #11761, #11772, #11790, #11791, #11802, #11803, #11807, #11823, #11824, #11833, #11873, #11875, #11876, #11884, #11891, #11903, #11912, #11916, #11919, #11920, #11924, #11972 | condizione ridondante × 51; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=T-OR-D, soglia 0 | #11406 `T-OR-D <- (ERECTED<=3, LANES<=1.5, LOCATION<=3, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #11233, #11255, #11326, #11797, #11865, #11956 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #11256 `T-OR-D <- (ERECTED<=13, ID<=1, LOCATION<=7, PURPOSE<=6, SPAN<=15, TYPE<=4) [RHS<=0]` | #11234, #11327, #11328, #11578, #11580, #11984 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11695 `T-OR-D <- (ERECTED<=2, LOCATION<=4, PURPOSE<=6, REL-L<=1, SPAN<=15) [RHS<=0]` | #11236, #11394, #11677, #11781, #11864, #11868, #11961, #11986 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11404 `T-OR-D <- (ERECTED<=15, LENGTH<=130, LOCATION<=15, REL-L<=1, SPAN<=5) [RHS<=0]` | #11238, #11324, #11417, #11888 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11261 `T-OR-D <- (ERECTED<=15, LENGTH<=150, LOCATION<=10, PURPOSE<=5, REL-L<=1) [RHS<=0]` | #11240, #11397, #11479, #11532, #11584, #11606, #11724, #11935 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11241 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #11395, #11493, #11564, #11643, #11673, #11753, #11765, #11794, #12016 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11242 `T-OR-D <- (LENGTH<=0, LOCATION<=15, TYPE<=5) [RHS<=0]` | #11243, #11396, #11538, #11599, #11644, #11788, #11838, #11846, #11852, #12009 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11244 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #11657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11246 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=150, LOCATION<=7) [RHS<=0]` | #11344, #11355, #11380, #11809 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #11250 `T-OR-D <- (ERECTED<=15, ID<=2, LENGTH<=150, RIVER<=11, TYPE<=5) [RHS<=0]` | #11273, #11641 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11345 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=40, RIVER<=13) [RHS<=0]` | #11254, #11275, #11308, #11379, #11409, #11424, #11535, #11661, #11662, #11763, #11842, #12008 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #11501 `T-OR-D <- (ERECTED<=15, ID<=1, LENGTH<=150, LOCATION<=4) [RHS<=0]` | #11257, #11283 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11322 `T-OR-D <- (ERECTED<=5, LENGTH<=150, LOCATION<=15, TYPE<=6) [RHS<=0]` | #11260, #11561, #11728, #11771 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11271 `T-OR-D <- (ERECTED<=9, ID<=1, LANES<=1.5, LENGTH<=150) [RHS<=0]` | #11263, #11292, #11356, #11357, #11391, #11440, #11520, #11601, #11711, #11746, #11801, #11978 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11482 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=15, REL-L<=0, SPAN<=3, TYPE<=4) [RHS<=0]` | #11266, #11970 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11923 `T-OR-D <- (ID<=1, LENGTH<=30, SPAN<=5) [RHS<=0]` | #11267, #11274, #11288, #11343, #11365, #11366, #11458, #11485, #11497, #11679, #11709, #11738 | condizione ridondante × 12 |
| RHS=T-OR-D, soglia 0 | #11268 `T-OR-D <- (ID<=2, LANES<=1.5, LENGTH<=150, RIVER<=11, TYPE<=5) [RHS<=0]` | #11276, #11304, #11565, #11701, #11899 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11454 `T-OR-D <- (LANES<=1.5, LENGTH<=50, RIVER<=13, TYPE<=4) [RHS<=0]` | #11269, #11277, #11455, #11459, #11563, #11566, #11702, #11764, #11768, #11938, #12014 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11320 `T-OR-D <- (ERECTED<=13, LENGTH<=70, LOCATION<=11, TYPE<=5) [RHS<=0]` | #11278, #11286, #11303, #11410, #11505, #11556, #11562, #11567, #11571, #11573, #11576, #11640, #11834, #11983 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11855 `T-OR-D <- (ERECTED<=2, LOCATION<=3, REL-L<=15, TYPE<=5) [RHS<=0]` | #11279, #11405, #11696, #11718, #11780, #11782, #11812, #11867, #11952 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11598 `T-OR-D <- (ID<=1, LANES<=1.5, LOCATION<=7, PURPOSE<=6, SPAN<=15, TYPE<=4) [RHS<=0]` | #11282, #11335, #11389, #11627, #11685, #11686, #11699, #11880, #11896 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11287 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #11431, #11432, #11683, #11710, #11941 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #11430 `T-OR-D <- (LANES<=1.5, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #11289, #11477, #11815, #11918 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11291 `T-OR-D <- (ERECTED<=13, ID<=1, LANES<=1.5, LENGTH<=150, LOCATION<=13) [RHS<=0]` | #11393, #11447, #11642, #11925, #11928, #11967 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11298 `T-OR-D <- (ID<=1, LANES<=1.5, LOCATION<=0) [RHS<=0]` | #11402, #11654 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11467 `T-OR-D <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6, REL-L<=0, RIVER<=15) [RHS<=0]` | #11301 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11302 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, RIVER<=11) [RHS<=0]` | #11339 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11310 `T-OR-D <- (ERECTED<=11, ID<=1, LOCATION<=4, REL-L<=1, RIVER<=13, SPAN<=5) [RHS<=0]` | #11444, #11945 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11311 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=4, REL-L<=0, RIVER<=13, SPAN<=5) [RHS<=0]` | #11946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11314 `T-OR-D <- (ERECTED<=11, LENGTH<=70, LOCATION<=13, TYPE<=5) [RHS<=0]` | #11316, #11317, #11411, #11572 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11315 `T-OR-D <- (ERECTED<=9, LENGTH<=150, LOCATION<=15, TYPE<=5) [RHS<=0]` | #11460, #11514, #11517, #11559, #11666, #11671, #11690 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11319 `T-OR-D <- (ERECTED<=15, LENGTH<=150, LOCATION<=7, TYPE<=5) [RHS<=0]` | #11318, #11518, #11574, #11577, #11689, #11692, #11836 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #11321 `T-OR-D <- (ERECTED<=15, LENGTH<=150, LOCATION<=4, TYPE<=6) [RHS<=0]` | #11849 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11524 `T-OR-D <- (ERECTED<=0, ID<=1, LOCATION<=15, TYPE<=4) [RHS<=0]` | #11330, #11985 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11719 `T-OR-D <- (CLEAR-G<=15, ERECTED<=2, LOCATION<=7, REL-L<=15, TYPE<=4) [RHS<=0]` | #11331, #11469, #11676, #11754, #11814, #11866, #11957 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11597 `T-OR-D <- (ID<=1, LANES<=1.5, LOCATION<=4, PURPOSE<=6, SPAN<=15, TYPE<=5) [RHS<=0]` | #11334, #11684, #11895 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11346 `T-OR-D <- (ERECTED<=7, LENGTH<=150, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=0]` | #11540, #11621 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11347 `T-OR-D <- (ERECTED<=9, LENGTH<=100, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=0]` | #11515, #11541, #11620, #11667, #11691 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11658 `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #11350, #11526, #12010 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11476 `T-OR-D <- (LANES<=1.5, LENGTH<=150, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=0]` | #11352, #11478 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #11367 `T-OR-D <- (ERECTED<=15, LANES<=1.5, LENGTH<=150, REL-L<=0) [RHS<=0]` | #11358, #11392, #11519, #11521, #11586, #11745, #11747, #11800, #11976 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11364 `T-OR-D <- (LANES<=1.5, LOCATION<=0, REL-L<=1, SPAN<=15) [RHS<=0]` | #11881, #11900 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11369 `T-OR-D <- (ERECTED<=9, LANES<=1.5, LENGTH<=150, REL-L<=1) [RHS<=0]` | #11585 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11626 `T-OR-D <- (ERECTED<=1, ID<=1, LANES<=1.5, SPAN<=5, TYPE<=4) [RHS<=0]` | #11371, #11992 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11372 `T-OR-D <- (ERECTED<=0, ID<=1, LOCATION<=4) [RHS<=0]` | #11374, #11637, #11638 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11950 `T-OR-D <- (ERECTED<=3, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #11375, #11480, #11481, #11489, #11534, #11732, #11751, #11752, #11799, #11878, #11898, #11951, #11999, #12000, #12001 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11377 `T-OR-D <- (ERECTED<=2, ID<=1, REL-L<=0, RIVER<=11, SPAN<=15, TYPE<=4) [RHS<=0]` | #11510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11378 `T-OR-D <- (LANES<=1.5, LENGTH<=130, REL-L<=1, SPAN<=5, TYPE<=5) [RHS<=0]` | #11381, #11423, #11902 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11544 `T-OR-D <- (LANES<=1.5, LENGTH<=150, REL-L<=1, TYPE<=4) [RHS<=0]` | #11382, #11547, #11549, #11934 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11385 `T-OR-D <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=10, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #11832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #12017 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=3, TYPE<=5) [RHS<=0]` | #11387, #11513, #11568, #11611, #11743, #11816 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #11859 `T-OR-D <- (ERECTED<=1, LENGTH<=150, TYPE<=6) [RHS<=0]` | #11412, #11522, #11668, #12011 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11415 `T-OR-D <- (ERECTED<=15, LENGTH<=150, LOCATION<=2) [RHS<=0]` | #11536 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11416 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=10, REL-L<=1, SPAN<=5, TYPE<=5) [RHS<=0]` | #11678, #11915 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11439 `T-OR-D <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | #11736 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11443 `T-OR-D <- (CLEAR-G<=15, ERECTED<=11, ID<=1, LOCATION<=4, PURPOSE<=5, REL-L<=1) [RHS<=0]` | #11527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11853 `T-OR-D <- (ERECTED<=2, LOCATION<=4, REL-L<=1, TYPE<=5) [RHS<=0]` | #11445, #11487, #11551, #11716, #12019 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #11980 `T-OR-D <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=7, TYPE<=4) [RHS<=0]` | #11452 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11453 `T-OR-D <- (LANES<=1.5, LENGTH<=150, RIVER<=1, TYPE<=4) [RHS<=0]` | #11457, #11766 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11558 `T-OR-D <- (ERECTED<=15, LENGTH<=150, RIVER<=1, TYPE<=5) [RHS<=0]` | #11462, #11575, #11670 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11463 `T-OR-D <- (CLEAR-G<=15, ID<=1, LENGTH<=40, LOCATION<=15) [RHS<=0]` | #11964 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11464 `T-OR-D <- (CLEAR-G<=15, LENGTH<=30, SPAN<=5, TYPE<=5) [RHS<=0]` | #11708, #11971 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11488 `T-OR-D <- (ERECTED<=1, ID<=1, LOCATION<=15, REL-L<=0, TYPE<=4) [RHS<=0]` | #11550 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #12012 `T-OR-D <- (CLEAR-G<=15, LENGTH<=20, TYPE<=4) [RHS<=0]` | #11491, #11635, #11966 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11492 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=13, TYPE<=5) [RHS<=0]` | #11734, #11831, #11965 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11861 `T-OR-D <- (ERECTED<=3, LENGTH<=150, TYPE<=5) [RHS<=0]` | #11506 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11539 `T-OR-D <- (ERECTED<=15, LENGTH<=150, LOCATION<=8, SPAN<=5, TYPE<=6) [RHS<=0]` | #11509, #11870, #11871 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11854 `T-OR-D <- (ERECTED<=2, LOCATION<=7, REL-L<=1, TYPE<=4) [RHS<=0]` | #11511, #11570, #12002 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11533 `T-OR-D <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=130, LOCATION<=15, REL-L<=1) [RHS<=0]` | #11922 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11615 `T-OR-D <- (ERECTED<=3, LENGTH<=150, REL-L<=1) [RHS<=0]` | #11546, #11655 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11613 `T-OR-D <- (CLEAR-G<=15, ID<=1, LENGTH<=40, RIVER<=11) [RHS<=0]` | #11553, #11948 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #12018 `T-OR-D <- (ERECTED<=2, LANES<=1.5, LOCATION<=4, REL-L<=1, TYPE<=5) [RHS<=0]` | #11579 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11594 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=5, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #11715 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11634 `T-OR-D <- (CLEAR-G<=15, LENGTH<=40, RIVER<=11, TYPE<=5) [RHS<=0]` | #11707, #11770 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11636 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=4, REL-L<=1) [RHS<=0]` | #11681, #11973 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11917 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=10, SPAN<=5, TYPE<=4) [RHS<=0]` | #11649, #11767 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #11750 `T-OR-D <- (ERECTED<=5, LENGTH<=150, LOCATION<=15, REL-L<=1) [RHS<=0]` | #11652, #11806 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11675 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=15, PURPOSE<=6, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #11987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11700 `T-OR-D <- (ID<=1, LANES<=1.5, PURPOSE<=6, REL-L<=1, RIVER<=11, SPAN<=15, TYPE<=4) [RHS<=0]` | #11811, #11932 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11959 `T-OR-D <- (ID<=1, LENGTH<=40, MATERIAL<=4, RIVER<=11) [RHS<=0]` | #11733, #11793 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11742 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=14, PURPOSE<=6, REL-L<=0, RIVER<=13, SPAN<=15, TYPE<=4) [RHS<=0]` | #11850 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #12015 `T-OR-D <- (LANES<=1.5, LENGTH<=130, LOCATION<=4, TYPE<=5) [RHS<=0]` | #11769 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11826 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=1) [RHS<=0]` | #11774 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11784 `T-OR-D <- (ID<=1, LANES<=1.5, LOCATION<=4, REL-L<=1, RIVER<=13, SPAN<=5) [RHS<=0]` | #11904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11817 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=4, REL-L<=1, RIVER<=13, SPAN<=5, TYPE<=6) [RHS<=0]` | #11968 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11893 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=7, PURPOSE<=7) [RHS<=0]` | #11835 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11889 `T-OR-D <- (ERECTED<=15, LENGTH<=150, LOCATION<=15, REL-L<=1, TYPE<=4) [RHS<=0]` | #11844, #11890, #11894, #11958 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11874 `T-OR-D <- (LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=0]` | #11914 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11937 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=4, REL-L<=1) [RHS<=0]` | #11943, #11960 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11949 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #11989 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #12022 `MATERIAL <- (ERECTED<=6, LOCATION<=14) [RHS<=5]` | #12021 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #12024 `MATERIAL <- (T-OR-D<=15) [RHS<=5]` | #12025, #12028 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #12036 `MATERIAL <- (CLEAR-G<=15, ID<=1, LOCATION<=2) [RHS<=5]` | #12033 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12200 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #12041, #12140, #12199, #12253, #12255, #12361, #12594 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=MATERIAL, soglia 3 | #12168 `MATERIAL <- (ID<=1, LENGTH<=40, LOCATION<=15, REL-L<=0) [RHS<=3]` | #12042, #12066, #12162, #12163, #12225, #12246, #12279, #12303, #12379, #12424, #12541 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12043 `MATERIAL <- (ERECTED<=13, LENGTH<=20, SPAN<=5) [RHS<=3]` | #12050, #12051, #12052, #12053, #12054, #12068, #12108, #12117, #12131, #12134, #12155, #12206, #12228, #12234, #12276, #12306, #12336, #12394, #12395, #12401, #12440, #12445, #12491, #12519, #12589 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12046 `MATERIAL <- (CLEAR-G<=15, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #12084, #12186, #12498, #12500, #12581 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12047 `MATERIAL <- (LENGTH<=20, RIVER<=11, SPAN<=3, T-OR-D<=15, TYPE<=7) [RHS<=3]` | #12471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12049 `MATERIAL <- (ERECTED<=13, LENGTH<=150, LOCATION<=6, PURPOSE<=7, REL-L<=15) [RHS<=3]` | #12072, #12079, #12156, #12237, #12520 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12055 `MATERIAL <- (ERECTED<=15, LENGTH<=70, PURPOSE<=6, RIVER<=11) [RHS<=3]` | #12073, #12154, #12197, #12558 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #12056 `MATERIAL <- (LENGTH<=130, PURPOSE<=6, REL-L<=0, RIVER<=11, SPAN<=5, T-OR-D<=15) [RHS<=3]` | #12067, #12219 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12057 `MATERIAL <- (ERECTED<=3, ID<=1, LANES<=1.5, LENGTH<=150) [RHS<=3]` | #12063, #12065, #12069, #12335 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12093 `MATERIAL <- (ID<=1, LENGTH<=40, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=3]` | #12061, #12095, #12158, #12159, #12160, #12161, #12208, #12362, #12381, #12419 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 3 | #12091 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #12062, #12184, #12218, #12314, #12315, #12323, #12512 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 3 | #12075 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #12298 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12143 `MATERIAL <- (ERECTED<=7, LENGTH<=80, LOCATION<=6) [RHS<=3]` | #12080, #12081, #12087, #12102, #12109, #12121, #12123, #12127, #12129, #12132, #12135, #12193, #12227, #12251, #12281, #12295, #12332, #12346, #12357, #12396, #12402, #12442, #12511, #12571, #12572, #12573, #12574 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12083 `MATERIAL <- (ERECTED<=15, ID<=1, LENGTH<=70, PURPOSE<=6, RIVER<=11) [RHS<=3]` | #12373, #12487 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12086 `MATERIAL <- (LENGTH<=10, LOCATION<=5, SPAN<=3, TYPE<=7) [RHS<=3]` | #12089, #12198, #12288, #12456, #12531, #12555 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #12242 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=14, PURPOSE<=6) [RHS<=3]` | #12096, #12097, #12098, #12312 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #12142 `MATERIAL <- (ERECTED<=4, LENGTH<=80, LOCATION<=10) [RHS<=3]` | #12100, #12103, #12110, #12116, #12122, #12124, #12128, #12130, #12133, #12191, #12226, #12248, #12258, #12318, #12397, #12546, #12553, #12575 | condizione ridondante × 18 |
| RHS=MATERIAL, soglia 3 | #12238 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, PURPOSE<=6, RIVER<=11, SPAN<=3) [RHS<=3]` | #12105, #12107, #12239 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12467 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=6, SPAN<=3) [RHS<=3]` | #12106, #12391 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12422 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=3]` | #12111, #12423 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12282 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=15, SPAN<=5) [RHS<=3]` | #12115, #12449 | sbilanciata × 2 |
| RHS=MATERIAL, soglia 3 | #12458 `MATERIAL <- (ID<=1, LOCATION<=0, REL-L<=0) [RHS<=3]` | #12118, #12451 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12569 `MATERIAL <- (CLEAR-G<=15, LENGTH<=50, PURPOSE<=6, REL-L<=15, SPAN<=3) [RHS<=3]` | #12119, #12273 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12120 `MATERIAL <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=20) [RHS<=3]` | #12325 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12126 `MATERIAL <- (CLEAR-G<=15, ERECTED<=13, LENGTH<=110, LOCATION<=6) [RHS<=3]` | #12141, #12157, #12171, #12190, #12247, #12267, #12493, #12509, #12526, #12554 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #12136 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=40, REL-L<=0) [RHS<=3]` | #12167, #12222, #12223, #12364, #12378, #12495, #12506, #12565 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12137 `MATERIAL <- (CLEAR-G<=15, LENGTH<=130, LOCATION<=15, PURPOSE<=6, RIVER<=11, TYPE<=5) [RHS<=3]` | #12513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12355 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=1) [RHS<=3]` | #12138, #12139, #12300, #12310, #12311, #12367, #12468, #12472, #12473, #12543, #12544, #12579, #12580 | condizione ridondante × 13 |
| RHS=MATERIAL, soglia 3 | #12144 `MATERIAL <- (ERECTED<=15, LENGTH<=0, LOCATION<=15) [RHS<=3]` | #12256, #12358 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12145 `MATERIAL <- (LANES<=1.5, LENGTH<=150, LOCATION<=15, REL-L<=1, SPAN<=5, TYPE<=7) [RHS<=3]` | #12447, #12501, #12502, #12503, #12504, #12505 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=MATERIAL, soglia 3 | #12587 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=8) [RHS<=3]` | #12146, #12196, #12319, #12322 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #12289 `MATERIAL <- (LENGTH<=50, LOCATION<=7, REL-L<=0, SPAN<=5, TYPE<=7) [RHS<=3]` | #12148, #12537, #12538, #12539 | sbilanciata × 4 |
| RHS=MATERIAL, soglia 3 | #12339 `MATERIAL <- (ID<=1, LENGTH<=40, LOCATION<=10, SPAN<=3) [RHS<=3]` | #12150, #12153, #12244, #12249, #12260, #12263, #12343, #12380, #12418, #12548 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12347 `MATERIAL <- (ERECTED<=7, LENGTH<=20) [RHS<=3]` | #12151, #12296 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12349 `MATERIAL <- (ERECTED<=5, LENGTH<=30) [RHS<=3]` | #12152 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12170 `MATERIAL <- (ERECTED<=7, LANES<=1.5, LENGTH<=80, LOCATION<=15) [RHS<=3]` | #12172, #12192, #12265, #12403 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12173 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=150, LOCATION<=15) [RHS<=3]` | #12257, #12413 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12203 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=150, LOCATION<=7, SPAN<=5) [RHS<=3]` | #12174, #12354 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12342 `MATERIAL <- (ID<=1, LENGTH<=70, LOCATION<=7, SPAN<=5) [RHS<=3]` | #12175, #12245, #12250, #12261, #12309, #12363, #12382, #12547 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 3 | #12178 `MATERIAL <- (CLEAR-G<=15, ID<=2, LANES<=1.5, LENGTH<=150, TYPE<=7) [RHS<=3]` | #12534 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12180 `MATERIAL <- (LENGTH<=20, LOCATION<=15, REL-L<=0) [RHS<=3]` | #12209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12585 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=14) [RHS<=3]` | #12181, #12448, #12586 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #12183 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=110, LOCATION<=10) [RHS<=3]` | #12369, #12384, #12431, #12598 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #12185 `MATERIAL <- (CLEAR-G<=15, LOCATION<=0, REL-L<=0, SPAN<=5, TYPE<=7) [RHS<=3]` | #12499, #12582, #12583, #12599 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12194 `MATERIAL <- (ERECTED<=7, LENGTH<=150, LOCATION<=6, PURPOSE<=7) [RHS<=3]` | #12189, #12195, #12207, #12229, #12317, #12330, #12331, #12527, #12545, #12563, #12564 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 3 | #12201 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=3]` | #12514 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12204 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=15, REL-L<=1) [RHS<=3]` | #12252, #12417, #12432, #12433, #12434 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #12235 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=140) [RHS<=3]` | #12217, #12236, #12566, #12568 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12268 `MATERIAL <- (LANES<=1.5, LENGTH<=140, LOCATION<=11, PURPOSE<=6, REL-L<=0) [RHS<=3]` | #12230, #12269, #12270, #12457 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12316 `MATERIAL <- (ERECTED<=13, LENGTH<=110, LOCATION<=6, PURPOSE<=7, RIVER<=11) [RHS<=3]` | #12232, #12414, #12415 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12233 `MATERIAL <- (ERECTED<=3, LANES<=1.5, LENGTH<=80) [RHS<=3]` | #12326, #12450 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12241 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=6, SPAN<=5, TYPE<=7) [RHS<=3]` | #12421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12294 `MATERIAL <- (ERECTED<=4, LENGTH<=110, REL-L<=0) [RHS<=3]` | #12266, #12398, #12470, #12507, #12584 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #12274 `MATERIAL <- (LENGTH<=130, LOCATION<=7, PURPOSE<=6, REL-L<=0, SPAN<=5) [RHS<=3]` | #12290, #12455 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12337 `MATERIAL <- (ERECTED<=13, LANES<=1.5, LENGTH<=140, SPAN<=3) [RHS<=3]` | #12275, #12400, #12439, #12443, #12446, #12492, #12578 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #12283 `MATERIAL <- (LANES<=1.5, LENGTH<=20, LOCATION<=15, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #12484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12600 `MATERIAL <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, TYPE<=7) [RHS<=3]` | #12285, #12324 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12293 `MATERIAL <- (CLEAR-G<=15, LENGTH<=30, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #12570 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12297 `MATERIAL <- (ERECTED<=10, LENGTH<=40, REL-L<=0) [RHS<=3]` | #12304, #12345, #12516, #12517 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #12327 `MATERIAL <- (ID<=1, LANES<=1.5, LENGTH<=100, LOCATION<=15, REL-L<=0) [RHS<=3]` | #12302, #12329, #12351, #12428, #12429, #12430, #12477, #12494 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12338 `MATERIAL <- (ERECTED<=12, LANES<=1.5, LENGTH<=150, SPAN<=3) [RHS<=3]` | #12305, #12441, #12490, #12518 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12469 `MATERIAL <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=6, SPAN<=5) [RHS<=3]` | #12307 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12530 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=110, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #12320 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12460 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=120) [RHS<=3]` | #12371, #12540 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12390 `MATERIAL <- (CLEAR-G<=15, ERECTED<=15, LANES<=1.5, LENGTH<=150, RIVER<=11) [RHS<=3]` | #12482 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12437 `MATERIAL <- (ERECTED<=15, LENGTH<=20, RIVER<=11, SPAN<=5) [RHS<=3]` | #12444, #12508, #12510, #12576 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 3 | #12550 `MATERIAL <- (ID<=1, LANES<=1.5, LENGTH<=150, REL-L<=15, RIVER<=11, SPAN<=3) [RHS<=3]` | #12552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12923 `MATERIAL <- (CLEAR-G<=15, LENGTH<=130, PURPOSE<=6, RIVER<=11, TYPE<=5) [RHS<=0]` | #12603, #12818, #13161 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #12993 `MATERIAL <- (LANES<=0.9, LENGTH<=80, REL-L<=0, RIVER<=11, TYPE<=7) [RHS<=0]` | #12604, #12669, #12736, #12739, #12969, #12971, #12973, #12975, #12994, #12995, #13003, #13017, #13045, #13227, #13245, #13246, #13248, #13249, #13284, #13349, #13422 | condizione ridondante × 10; sbilanciata × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #13329 `MATERIAL <- (ERECTED<=13, LENGTH<=20, TYPE<=5) [RHS<=0]` | #12606, #12612, #12613, #12629, #12630, #12631, #12632, #12634, #12635, #12636, #12637, #12638, #12639, #12640, #12641, #12643, #12644, #12700, #12707, #12710, #12729, #12748, #12749, #12768, #12770, #12778, #12781, #12784, #12805, #12808, #12814, #12849, #12870, #12889, #12894, #12901, #12907, #12913, #12945, #12960, #13000, #13013, #13038, #13073, #13074, #13075, #13086, #13091, #13092, #13118, #13127, #13135, #13179, #13215, #13259, #13371, #13382, #13459, #13461, #13472 | condizione ridondante × 60 |
| RHS=MATERIAL, soglia 0 | #12609 `MATERIAL <- (ID<=1, LENGTH<=110, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #12619, #12654, #12696, #12723, #12724, #12921, #12933, #12963, #12964, #12991, #13015, #13186, #13196, #13197, #13256, #13257, #13260, #13268, #13454 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12611 `MATERIAL <- (ERECTED<=1, LENGTH<=110, SPAN<=3) [RHS<=0]` | #12664, #12795, #12824, #12860, #12938, #12987 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #12620 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=80, LOCATION<=10, PURPOSE<=7, REL-L<=1) [RHS<=0]` | #12667, #12852, #13014, #13376 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12813 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=20, PURPOSE<=7, RIVER<=11) [RHS<=0]` | #12621, #12922, #13167 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12916 `MATERIAL <- (CLEAR-G<=15, LOCATION<=0, REL-L<=0, TYPE<=4) [RHS<=0]` | #12622, #12623, #12895, #13470, #13471 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #12626 `MATERIAL <- (LENGTH<=20, RIVER<=11, SPAN<=3, T-OR-D<=15, TYPE<=5) [RHS<=0]` | #12978, #13312 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12706 `MATERIAL <- (ERECTED<=13, LENGTH<=150, LOCATION<=6, TYPE<=5) [RHS<=0]` | #12633, #12642, #12695, #12709, #12712, #12793, #12812, #12848, #12871, #12892, #12904, #12908, #12941, #12958, #12976, #13006, #13042, #13081, #13089, #13093, #13119, #13128, #13143, #13181, #13217, #13308, #13357 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=MATERIAL, soglia 0 | #13332 `MATERIAL <- (ERECTED<=5, LENGTH<=30, TYPE<=5) [RHS<=0]` | #12645, #12646, #12647, #12648, #12649, #12682, #12683, #12684, #12685, #12701, #12708, #12711, #12747, #12756, #12769, #12779, #12780, #12783, #12804, #12806, #12809, #12815, #12837, #12838, #12839, #12840, #12841, #12863, #12869, #12882, #12890, #12906, #12912, #12915, #12928, #12929, #12930, #12957, #12967, #13001, #13035, #13036, #13037, #13039, #13040, #13123, #13129, #13144, #13182, #13218, #13236, #13253, #13254, #13261, #13262, #13383, #13460, #13462, #13463, #13473, #13474, #13475 | condizione ridondante × 62 |
| RHS=MATERIAL, soglia 0 | #13120 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=130, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #12651, #13121 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13409 `MATERIAL <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=80, REL-L<=1, TYPE<=7) [RHS<=0]` | #12652, #12786 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=MATERIAL, soglia 0 | #13477 `MATERIAL <- (LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=0]` | #12653, #12677, #12679, #12680, #12762, #12766, #12789, #12790, #12791, #12846, #12873, #12950, #12955, #13024, #13048, #13050, #13051, #13052, #13053, #13055, #13057, #13065, #13066, #13068, #13070, #13136, #13141, #13142, #13221, #13280, #13282, #13303, #13305, #13335, #13339, #13347, #13418, #13428, #13429 | condizione ridondante × 39 |
| RHS=MATERIAL, soglia 0 | #12985 `MATERIAL <- (ERECTED<=2, LANES<=0.9, LENGTH<=150) [RHS<=0]` | #12655, #12746, #12771, #12782, #12866, #12868, #12986, #13122, #13296, #13453 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12732 `MATERIAL <- (LENGTH<=20, LOCATION<=15, SPAN<=3, TYPE<=4) [RHS<=0]` | #12656, #12726, #12733, #12765, #12857, #13041, #13242, #13406 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12719 `MATERIAL <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #12660, #12697, #12721, #12744, #12745, #12750, #12751, #12817, #12842, #12843, #12947, #12948, #12949, #12996, #12998, #13010, #13082, #13083, #13084, #13103, #13104, #13106, #13107, #13386, #13388, #13389 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13163 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=1, TYPE<=5) [RHS<=0]` | #12661, #12757, #12977, #12979, #12981, #13069, #13079, #13230, #13314 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 0 | #12662 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, LOCATION<=6, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #12990 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13150 `MATERIAL <- (ERECTED<=0, LOCATION<=15, REL-L<=0) [RHS<=0]` | #12672, #13189 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #13426 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=30, TYPE<=5) [RHS<=0]` | #12674, #12792, #12879, #13022, #13277 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #13094 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #12678, #12718, #12743, #12775, #12891, #13016, #13027, #13044, #13102, #13151, #13153, #13283, #13321, #13348, #13395, #13412 | condizione ridondante × 16 |
| RHS=MATERIAL, soglia 0 | #12832 `MATERIAL <- (ERECTED<=13, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #12681, #12686, #12833, #13112, #13178, #13184, #13275, #13351 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13114 `MATERIAL <- (ID<=1, LANES<=0.9, LENGTH<=80, LOCATION<=15, REL-L<=0) [RHS<=0]` | #12690, #13080, #13101, #13366 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #12698 `MATERIAL <- (ID<=1, LANES<=1.5, LENGTH<=150, REL-L<=0, TYPE<=3) [RHS<=0]` | #12785 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12717 `MATERIAL <- (LENGTH<=20, LOCATION<=3, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #12845, #12974, #13002, #13046, #13105, #13225, #13226, #13247, #13251, #13482, #13484 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12731 `MATERIAL <- (LENGTH<=40, LOCATION<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #12727, #12759, #12760, #12761, #12763, #12788, #12872, #12954, #12965, #13077, #13302, #13304, #13313, #13336, #13344, #13417, #13467 | condizione ridondante × 17 |
| RHS=MATERIAL, soglia 0 | #12831 `MATERIAL <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=80, REL-L<=1, RIVER<=11) [RHS<=0]` | #12737, #12738, #12925, #12968, #12970 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12927 `MATERIAL <- (LENGTH<=20, PURPOSE<=6, SPAN<=3, TYPE<=3) [RHS<=0]` | #12740, #12777, #12827, #12828, #12829, #12875, #13137, #13340, #13372, #13373, #13374 | condizione ridondante × 11 |
| RHS=MATERIAL, soglia 0 | #12741 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #13355, #13356 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #13480 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, TYPE<=5) [RHS<=0]` | #12742, #13354 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #13229 `MATERIAL <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=3, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #12758 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12772 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #12931 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13309 `MATERIAL <- (LENGTH<=20, RIVER<=11, SPAN<=3, TYPE<=4) [RHS<=0]` | #12776, #12874, #12917, #12918, #12919, #13100, #13279, #13405, #13419, #13430, #13478 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12799 `MATERIAL <- (ID<=1, LENGTH<=110, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=0]` | #12798, #12835, #12836, #12850, #12851, #12853, #12896, #12902, #13156, #13244, #13445 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12862 `MATERIAL <- (ERECTED<=6, LANES<=0.9, LENGTH<=150, LOCATION<=15) [RHS<=0]` | #12807, #12810, #12816, #12888, #12903, #12909, #12914, #12956, #12961, #13004, #13381, #13443 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #12821 `MATERIAL <- (ERECTED<=6, LENGTH<=0, LOCATION<=15) [RHS<=0]` | #12861, #12878, #12893, #12905, #12911, #12942, #12959, #12999, #13062, #13085, #13090, #13117, #13126, #13131, #13138, #13180, #13216, #13272, #13333 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #13054 `MATERIAL <- (LENGTH<=20, LOCATION<=15, REL-L<=1, SPAN<=3, TYPE<=5) [RHS<=0]` | #12859, #13270, #13407 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13415 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=130, TYPE<=5) [RHS<=0]` | #12880, #13170, #13410, #13416 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=MATERIAL, soglia 0 | #13124 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #12897, #12992, #13071, #13328 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #12946 `MATERIAL <- (ERECTED<=15, LANES<=1.5, LENGTH<=150, TYPE<=3) [RHS<=0]` | #12900, #13232, #13234 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #12920 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #13064, #13481 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #12924 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, PURPOSE<=6, RIVER<=11, TYPE<=4) [RHS<=0]` | #13387 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12943 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=150, TYPE<=5) [RHS<=0]` | #13233 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12989 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=7, RIVER<=11, SPAN<=5) [RHS<=0]` | #12980, #13228 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13031 `MATERIAL <- (ID<=1, LENGTH<=40, LOCATION<=15, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #12983, #12984, #13032, #13158, #13214, #13222, #13223, #13278, #13393, #13394 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #13058 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #13011, #13455 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #13327 `MATERIAL <- (ERECTED<=6, LENGTH<=0, TYPE<=7) [RHS<=0]` | #13012, #13072, #13116, #13125, #13130, #13145, #13183, #13219, #13358, #13391, #13392 | condizione ridondante × 11 |
| RHS=MATERIAL, soglia 0 | #13021 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=80, PURPOSE<=7, REL-L<=0, SPAN<=5) [RHS<=0]` | #13023, #13157, #13444, #13446 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #13087 `MATERIAL <- (ERECTED<=15, LENGTH<=20, LOCATION<=15, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #13113, #13263, #13343, #13360, #13362, #13440, #13465 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #13088 `MATERIAL <- (ERECTED<=13, LENGTH<=110, LOCATION<=3, PURPOSE<=7, RIVER<=11) [RHS<=0]` | #13286, #13359, #13361, #13363, #13441, #13442 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=MATERIAL, soglia 0 | #13134 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #13273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13140 `MATERIAL <- (ERECTED<=1, LENGTH<=150, RIVER<=11) [RHS<=0]` | #13265, #13292, #13293, #13425 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #13146 `MATERIAL <- (ERECTED<=2, ID<=1, LOCATION<=7, REL-L<=0, SPAN<=3) [RHS<=0]` | #13297 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13316 `MATERIAL <- (ID<=1, LANES<=0.9, LENGTH<=80, REL-L<=0, RIVER<=11) [RHS<=0]` | #13169, #13241, #13285, #13402 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #13235 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #13281, #13334, #13338, #13345, #13466 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #13238 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=70, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #13377 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13243 `MATERIAL <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=80, REL-L<=1, SPAN<=5) [RHS<=0]` | #13271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13452 `MATERIAL <- (ERECTED<=6, LANES<=1.5, LENGTH<=150, PURPOSE<=6) [RHS<=0]` | #13258, #13350, #13469 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #13448 `MATERIAL <- (ERECTED<=13, ID<=1, LANES<=0.9, LENGTH<=150, TYPE<=5) [RHS<=0]` | #13451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13456 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=6, REL-L<=1, SPAN<=3) [RHS<=0]` | #13457 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13490 `SPAN <- (ERECTED<=15, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=15) [RHS<=6]` | #13541, #13596, #13640 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #13564 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #13493, #13515, #13569, #13688 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #13497 `SPAN <- (ERECTED<=0, LANES<=1.5, LOCATION<=15) [RHS<=6]` | #13629, #13635 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #13544 `SPAN <- (ERECTED<=0, RIVER<=11) [RHS<=6]` | #13508, #13516, #13576, #13577, #13578, #13587, #13588, #13646, #13657, #13658, #13659, #13660, #13661, #13673, #13674, #13692, #13693, #13694, #13701 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13509 `SPAN <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #13529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13722 `SPAN <- (ERECTED<=9, LENGTH<=80) [RHS<=6]` | #13512 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13571 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=15) [RHS<=6]` | #13695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13573 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=13, T-OR-D<=15) [RHS<=6]` | #13655, #13687 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #13734 `SPAN <- (ERECTED<=13, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=15) [RHS<=0]` | #13809, #13853, #13997 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #13768 `SPAN <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=0]` | #13747, #13748, #13771, #13795, #13810, #13814, #13858, #13908, #13921, #13964, #13978, #13987, #14021, #14098, #14114, #14122, #14130, #14181, #14183 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14205 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #14344, #14435, #14446 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14206 `REL-L <- (CLEAR-G<=15, LENGTH<=10, RIVER<=11) [RHS<=2]` | #14332, #14413, #14438, #14486 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14208 `REL-L <- (LENGTH<=60, LOCATION<=15, MATERIAL<=4, TYPE<=5) [RHS<=2]` | #14217, #14299, #14368, #14456, #14461, #14466, #14475, #14511, #14558 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 2 | #14211 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14212 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14244 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14214 `REL-L <- (ID<=1, LENGTH<=70, RIVER<=11, SPAN<=5) [RHS<=2]` | #14243, #14328, #14363, #14365 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 2 | #14223 `REL-L <- (LANES<=1.5, LENGTH<=40, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #14253, #14333, #14463 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14224 `REL-L <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #14419 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14225 `REL-L <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=12) [RHS<=2]` | #14416, #14495 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14227 `REL-L <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=4) [RHS<=2]` | #14403, #14420 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14519 `REL-L <- (ERECTED<=0, LOCATION<=4) [RHS<=2]` | #14231, #14370, #14377, #14380, #14381, #14506, #14548 | condizione ridondante × 7 |
| RHS=REL-L, soglia 2 | #14276 `REL-L <- (LENGTH<=10, MATERIAL<=2, SPAN<=5) [RHS<=2]` | #14232, #14237, #14241, #14249, #14309, #14361, #14437, #14478 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #14355 `REL-L <- (LENGTH<=20, MATERIAL<=2, SPAN<=5, T-OR-D<=15) [RHS<=2]` | #14235, #14308, #14394, #14503 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #14239 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14236, #14266, #14321, #14388, #14401, #14431, #14532 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #14238 `REL-L <- (LENGTH<=150, MATERIAL<=4, PURPOSE<=6, TYPE<=4) [RHS<=2]` | #14292 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14246 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=2]` | #14245, #14257, #14319 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14247 `REL-L <- (CLEAR-G<=15, ID<=2, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #14407 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14454 `REL-L <- (ERECTED<=8, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14248 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14331 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=15, MATERIAL<=4) [RHS<=2]` | #14262, #14520 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14348 `REL-L <- (LENGTH<=30, PURPOSE<=6, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14263, #14302, #14329, #14373, #14387, #14412, #14452, #14496, #14522 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 2 | #14272 `REL-L <- (ERECTED<=7, ID<=1, RIVER<=11, SPAN<=15, TYPE<=7) [RHS<=2]` | #14297, #14356 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14549 `REL-L <- (ERECTED<=2, LOCATION<=4, SPAN<=15) [RHS<=2]` | #14278, #14287, #14386, #14464 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #14288 `REL-L <- (LENGTH<=10, LOCATION<=15, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #14280, #14281, #14290, #14528 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14304 `REL-L <- (LENGTH<=30, LOCATION<=12, SPAN<=5, TYPE<=7) [RHS<=2]` | #14303, #14305, #14339, #14372, #14374, #14408, #14427, #14453 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 2 | #14306 `REL-L <- (ID<=2, LANES<=1.5, LENGTH<=40, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #14347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14314 `REL-L <- (CLEAR-G<=15, LENGTH<=70, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14383 `REL-L <- (ERECTED<=15, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #14316, #14537 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14317 `REL-L <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #14529 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14327 `REL-L <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=6, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14354, #14414 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14436 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #14334, #14444, #14534 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14338 `REL-L <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, T-OR-D<=15) [RHS<=2]` | #14521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14350 `REL-L <- (ID<=1, LENGTH<=150, TYPE<=4) [RHS<=2]` | #14357, #14364, #14371, #14473 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #14359 `REL-L <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=30, LOCATION<=15) [RHS<=2]` | #14360, #14393 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14432 `REL-L <- (ERECTED<=15, RIVER<=11, SPAN<=15, TYPE<=4) [RHS<=2]` | #14362 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14385 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #14397, #14426, #14449, #14525, #14560 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #14447 `REL-L <- (LENGTH<=70, LOCATION<=12, MATERIAL<=4, SPAN<=5) [RHS<=2]` | #14391, #14502, #14504, #14553, #14554 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #14507 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=15) [RHS<=2]` | #14395, #14468, #14552 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14399 `REL-L <- (CLEAR-G<=15, LANES<=1.5, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14404 `REL-L <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=6, SPAN<=5) [RHS<=2]` | #14497, #14501 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14425 `REL-L <- (ERECTED<=15, LENGTH<=150, TYPE<=4) [RHS<=2]` | #14411, #14493 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14440 `REL-L <- (ERECTED<=13, ID<=1, LENGTH<=150, RIVER<=11, SPAN<=5) [RHS<=2]` | #14471, #14523 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14526 `REL-L <- (ERECTED<=8, PURPOSE<=6, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14479 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14498 `REL-L <- (ERECTED<=15, LOCATION<=15, SPAN<=15, TYPE<=4) [RHS<=2]` | #14500 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14545 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=60, LOCATION<=15) [RHS<=2]` | #14546 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14562 `REL-L <- (ID<=1, LENGTH<=70, LOCATION<=13, SPAN<=5) [RHS<=2]` | #14563 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14891 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, SPAN<=5) [RHS<=1]` | #14572, #14775, #15022 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #14759 `REL-L <- (ERECTED<=15, ID<=1, LANES<=1.5, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=1]` | #14580, #15139 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #14699 `REL-L <- (ERECTED<=13, ID<=1, LENGTH<=150, TYPE<=4) [RHS<=1]` | #14589, #14591, #14594, #14595, #14596, #14601, #14661, #14662, #14684, #14766, #14767, #14770, #14780, #14782, #14800, #14873, #14937, #14939, #14966, #14967, #14986, #14987, #15023, #15024, #15062, #15150 | condizione ridondante × 26 |
| RHS=REL-L, soglia 1 | #14885 `REL-L <- (ERECTED<=0, LENGTH<=150, TYPE<=5) [RHS<=1]` | #14610, #14625, #14648, #14682, #14688, #14709, #14713, #14817, #14834, #14851, #14852, #14999, #15031, #15032, #15035, #15042, #15071, #15109 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14658 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=11, SPAN<=15, TYPE<=5) [RHS<=1]` | #14758, #14761, #14801, #14819, #14838 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14676 `REL-L <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=60, LOCATION<=3, RIVER<=1, TYPE<=5) [RHS<=1]` | #14677 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14746 `REL-L <- (ERECTED<=15, ID<=1, LENGTH<=60, LOCATION<=15, T-OR-D<=15, TYPE<=5) [RHS<=1]` | #14725, #14754, #14833, #14864, #14878, #14923 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14760 `REL-L <- (ERECTED<=7, ID<=1, LANES<=1.5, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=1]` | #14839, #15140 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #14874 `REL-L <- (ID<=1, LENGTH<=60, PURPOSE<=6, T-OR-D<=15, TYPE<=5) [RHS<=1]` | #14922, #15100 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #15931 `REL-L <- (ID<=1, LENGTH<=150, PURPOSE<=6, RIVER<=13, TYPE<=3) [RHS<=0]` | #15162, #15743, #15837, #15838, #15840, #15873, #15875, #15921, #15922, #15932, #15959, #15999, #16004, #16015, #16067, #16104, #16124 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #15203 `REL-L <- (ERECTED<=0, LOCATION<=3, MATERIAL<=4, TYPE<=6) [RHS<=0]` | #15178, #15223, #15285, #15443, #15453, #15587, #15620, #15631, #15634, #15637, #15721, #15722, #15726, #15788, #15794, #15968, #15994, #16050, #16126, #16188 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #15278 `REL-L <- (ID<=1, LANES<=1.5, LENGTH<=60, PURPOSE<=6, T-OR-D<=15, TYPE<=5) [RHS<=0]` | #15189, #15271, #15347, #15350, #15379, #15646, #15902, #15905, #15939, #15989, #16078, #16138, #16177 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #15653 `REL-L <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=60, LOCATION<=3, TYPE<=5) [RHS<=0]` | #15219, #15267, #15268, #15654, #15698, #16165, #16166 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #15979 `REL-L <- (ERECTED<=15, LENGTH<=30, PURPOSE<=6, T-OR-D<=15, TYPE<=5) [RHS<=0]` | #15251 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #15374 `REL-L <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=20, LOCATION<=1) [RHS<=0]` | #15376, #16031, #16162, #16163 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15380 `REL-L <- (ERECTED<=10, ID<=1, LENGTH<=150, PURPOSE<=6, RIVER<=13, T-OR-D<=15, TYPE<=5) [RHS<=0]` | #15903, #15925, #15964, #16077, #16176, #16178 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #16230 `TYPE <- (ERECTED<=6, RIVER<=1) [RHS<=8]` | #16212 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #16215 `TYPE <- (T-OR-D<=15) [RHS<=8]` | #16218, #16231 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #16226 `TYPE <- (CLEAR-G<=15, ID<=1, LOCATION<=2) [RHS<=8]` | #16223 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16275 `TYPE <- (CLEAR-G<=15, LENGTH<=70, REL-L<=0, RIVER<=1) [RHS<=7]` | #16232, #16256, #16472, #16517, #16662 | condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #16372 `TYPE <- (LANES<=1.5, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #16233 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16234 `TYPE <- (LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=7]` | #16261, #16308, #16340, #16346, #16401, #16422, #16543, #16605 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16359 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=8, PURPOSE<=6) [RHS<=7]` | #16235, #16268, #16282, #16416, #16590, #16673, #16761 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16236 `TYPE <- (ID<=1, LANES<=1.5, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #16292, #16302, #16485, #16595 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16237 `TYPE <- (ID<=1, LENGTH<=140, RIVER<=11, SPAN<=5) [RHS<=7]` | #16277, #16311, #16356, #16362, #16522, #16572, #16624, #16760, #16764, #16767 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 7 | #16253 `TYPE <- (LANES<=1.5, LENGTH<=30, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #16238, #16245, #16257, #16286, #16363, #16489 | condizione ridondante × 6 |
| RHS=TYPE, soglia 7 | #16770 `TYPE <- (ERECTED<=1, LENGTH<=140) [RHS<=7]` | #16239, #16290, #16421, #16432, #16531, #16582, #16583, #16584, #16626, #16730, #16771 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16250 `TYPE <- (ERECTED<=6, LENGTH<=80, RIVER<=11) [RHS<=7]` | #16240, #16329, #16377, #16380, #16390, #16400, #16497, #16606, #16694 | condizione ridondante × 9 |
| RHS=TYPE, soglia 7 | #16241 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=70, RIVER<=11) [RHS<=7]` | #16262, #16326, #16444, #16608, #16692 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16475 `TYPE <- (ERECTED<=5, LENGTH<=100, PURPOSE<=6) [RHS<=7]` | #16242, #16263, #16264, #16313, #16323, #16324, #16332, #16373, #16379, #16392, #16406, #16427, #16500, #16567, #16644, #16697, #16698 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16243 `TYPE <- (ERECTED<=5, LENGTH<=100, MATERIAL<=4, REL-L<=0) [RHS<=7]` | #16519, #16536, #16559 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16631 `TYPE <- (LENGTH<=20, MATERIAL<=2, RIVER<=1) [RHS<=7]` | #16244, #16299, #16315, #16317, #16319, #16366, #16417, #16457, #16494, #16600, #16607, #16647, #16710 | condizione ridondante × 13 |
| RHS=TYPE, soglia 7 | #16247 `TYPE <- (CLEAR-G<=15, LENGTH<=120, LOCATION<=0) [RHS<=7]` | #16507 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16248 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=2) [RHS<=7]` | #16280, #16312, #16358, #16415, #16589 | condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #16249 `TYPE <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=8) [RHS<=7]` | #16281, #16426, #16552 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16251 `TYPE <- (ERECTED<=11, LENGTH<=70, RIVER<=11) [RHS<=7]` | #16394, #16436, #16467, #16609 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16456 `TYPE <- (ERECTED<=15, LENGTH<=100, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #16252, #16279, #16298, #16725 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16274 `TYPE <- (CLEAR-G<=15, LENGTH<=40, REL-L<=0, RIVER<=11) [RHS<=7]` | #16258, #16287, #16288, #16289, #16343, #16355, #16365, #16429, #16442, #16471, #16513, #16528, #16529, #16530, #16688, #16689, #16711 | condizione ridondante × 16; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #16351 `TYPE <- (LENGTH<=70, LOCATION<=15, PURPOSE<=6, REL-L<=0) [RHS<=7]` | #16259, #16293, #16341, #16342, #16352, #16402, #16441, #16592, #16656, #16680 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16265 `TYPE <- (LANES<=1.5, LOCATION<=1, PURPOSE<=6, REL-L<=0, SPAN<=15) [RHS<=7]` | #16360, #16504 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16470 `TYPE <- (CLEAR-G<=15, ID<=3, LENGTH<=70, RIVER<=11, SPAN<=5) [RHS<=7]` | #16266, #16736 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16374 `TYPE <- (LANES<=1.5, LENGTH<=70, LOCATION<=15, MATERIAL<=4) [RHS<=7]` | #16267, #16272, #16276, #16278, #16640, #16720 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16269 `TYPE <- (CLEAR-G<=15, ID<=1, LENGTH<=40, PURPOSE<=6) [RHS<=7]` | #16291, #16623 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16699 `TYPE <- (ERECTED<=7, LENGTH<=30, REL-L<=0) [RHS<=7]` | #16270, #16316, #16318, #16325, #16335, #16337, #16364, #16418, #16439, #16462, #16611, #16617, #16619, #16669, #16693 | condizione ridondante × 15 |
| RHS=TYPE, soglia 7 | #16574 `TYPE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=150, LOCATION<=4, REL-L<=0) [RHS<=7]` | #16285, #16367, #16512, #16514, #16671 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16541 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=7]` | #16294, #16333, #16469, #16481, #16616, #16660, #16670, #16690 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #16295 `TYPE <- (CLEAR-G<=15, LENGTH<=90, LOCATION<=11, REL-L<=0) [RHS<=7]` | #16344, #16375, #16443, #16575, #16615, #16657 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #16586 `TYPE <- (ERECTED<=7, ID<=1, LENGTH<=140, LOCATION<=11) [RHS<=7]` | #16300 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16675 `TYPE <- (ID<=1, LENGTH<=100, MATERIAL<=4, RIVER<=1) [RHS<=7]` | #16301, #16321, #16386, #16695, #16717, #16754 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16306 `TYPE <- (ERECTED<=6, LOCATION<=1, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #16450, #16629 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16307 `TYPE <- (LOCATION<=0, REL-L<=0, SPAN<=5, T-OR-D<=15) [RHS<=7]` | #16361, #16388, #16389, #16482, #16487, #16493, #16532, #16593, #16678, #16738, #16739, #16762 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 6 |
| RHS=TYPE, soglia 7 | #16310 `TYPE <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, RIVER<=11) [RHS<=7]` | #16413, #16452 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16314 `TYPE <- (ERECTED<=15, LOCATION<=1, PURPOSE<=6, SPAN<=15) [RHS<=7]` | #16387, #16591, #16641, #16681 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16395 `TYPE <- (ID<=1, LENGTH<=150, LOCATION<=4, MATERIAL<=4) [RHS<=7]` | #16320, #16384, #16404, #16588, #16676 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16322 `TYPE <- (ERECTED<=5, LENGTH<=100, PURPOSE<=7, REL-L<=15) [RHS<=7]` | #16330, #16357, #16378, #16399, #16425, #16495, #16646 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16505 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=10, SPAN<=3) [RHS<=7]` | #16327, #16414, #16654 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16544 `TYPE <- (ERECTED<=6, LENGTH<=140, LOCATION<=14, PURPOSE<=7) [RHS<=7]` | #16328, #16745 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16465 `TYPE <- (ERECTED<=11, LENGTH<=80, LOCATION<=5) [RHS<=7]` | #16334, #16336, #16338, #16419, #16459, #16461, #16602, #16612, #16663 | condizione ridondante × 9 |
| RHS=TYPE, soglia 7 | #16509 `TYPE <- (LENGTH<=120, LOCATION<=0, REL-L<=0) [RHS<=7]` | #16348, #16371, #16397, #16403, #16515, #16540, #16632, #16648, #16658, #16659, #16661, #16677, #16713, #16714 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #16354 `TYPE <- (CLEAR-G<=15, LENGTH<=100, LOCATION<=15, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #16368, #16385, #16706 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16383 `TYPE <- (LENGTH<=100, LOCATION<=15, MATERIAL<=2, PURPOSE<=6, SPAN<=15) [RHS<=7]` | #16369 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16473 `TYPE <- (CLEAR-G<=15, LENGTH<=90, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=7]` | #16370, #16412, #16625, #16652 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #16391 `TYPE <- (ERECTED<=11, LENGTH<=100, RIVER<=11, SPAN<=5) [RHS<=7]` | #16376, #16546, #16732, #16735 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16381 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=7]` | #16382, #16424, #16636, #16650 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16396 `TYPE <- (ID<=3, LENGTH<=70, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #16719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16398 `TYPE <- (ID<=1, LENGTH<=100, LOCATION<=15, MATERIAL<=4) [RHS<=7]` | #16411, #16557, #16756 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16405 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=100, REL-L<=0, SPAN<=5) [RHS<=7]` | #16423, #16604 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16407 `TYPE <- (ID<=1, LENGTH<=20, MATERIAL<=2) [RHS<=7]` | #16551 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16408 `TYPE <- (LANES<=1.5, LENGTH<=140, MATERIAL<=2, REL-L<=0, SPAN<=5) [RHS<=7]` | #16409, #16410, #16614, #16637, #16703 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16420 `TYPE <- (ERECTED<=0, LANES<=1.5, PURPOSE<=6) [RHS<=7]` | #16527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16448 `TYPE <- (ERECTED<=15, ID<=1, LENGTH<=70, RIVER<=11) [RHS<=7]` | #16428, #16486, #16488, #16526, #16570, #16638, #16758 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16430 `TYPE <- (CLEAR-G<=15, ERECTED<=8, LENGTH<=150, LOCATION<=2) [RHS<=7]` | #16453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16431 `TYPE <- (CLEAR-G<=15, ERECTED<=6, LENGTH<=140, LOCATION<=14) [RHS<=7]` | #16433, #16548 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16434 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=110, LOCATION<=4) [RHS<=7]` | #16477, #16547, #16553, #16554, #16618, #16633, #16634 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #16466 `TYPE <- (ERECTED<=10, LENGTH<=80, LOCATION<=7) [RHS<=7]` | #16435, #16440, #16691, #16715 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #16707 `TYPE <- (ID<=1, LENGTH<=40, MATERIAL<=4, PURPOSE<=6) [RHS<=7]` | #16437, #16438, #16496, #16499, #16748 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16549 `TYPE <- (ERECTED<=12, LENGTH<=100, LOCATION<=11, PURPOSE<=6) [RHS<=7]` | #16445, #16446, #16478, #16577, #16733, #16741, #16742, #16743, #16744 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16449 `TYPE <- (ID<=1, LANES<=1.5, LENGTH<=100, MATERIAL<=2) [RHS<=7]` | #16560 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16501 `TYPE <- (ERECTED<=8, LANES<=1.5, LENGTH<=80, LOCATION<=15) [RHS<=7]` | #16479, #16520, #16723 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16585 `TYPE <- (ERECTED<=15, ID<=1, LENGTH<=150, LOCATION<=4) [RHS<=7]` | #16480, #16718 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16483 `TYPE <- (ID<=3, LENGTH<=70, MATERIAL<=2, RIVER<=11, SPAN<=5) [RHS<=7]` | #16635, #16705, #16737 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16556 `TYPE <- (ERECTED<=13, ID<=1, LENGTH<=60, MATERIAL<=2) [RHS<=7]` | #16484, #16561, #16569, #16724 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16498 `TYPE <- (ERECTED<=15, LANES<=1.5, LENGTH<=80, LOCATION<=14) [RHS<=7]` | #16521, #16622, #16664 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #16502 `TYPE <- (ID<=1, LANES<=1.5, LENGTH<=140, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #16639, #16655 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16506 `TYPE <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=15, SPAN<=5) [RHS<=7]` | #16672 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16508 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=8, RIVER<=11) [RHS<=7]` | #16721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16510 `TYPE <- (LENGTH<=90, LOCATION<=1, REL-L<=0) [RHS<=7]` | #16511, #16768 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16523 `TYPE <- (CLEAR-G<=15, ID<=1, LENGTH<=100, LOCATION<=11) [RHS<=7]` | #16587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16524 `TYPE <- (CLEAR-G<=15, ID<=1, LENGTH<=40, LOCATION<=15) [RHS<=7]` | #16701 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16533 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, RIVER<=11) [RHS<=7]` | #16596 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16538 `TYPE <- (LENGTH<=70, LOCATION<=10, MATERIAL<=2) [RHS<=7]` | #16716 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16542 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=100, LOCATION<=15, SPAN<=5) [RHS<=7]` | #16740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16550 `TYPE <- (ERECTED<=11, LENGTH<=100, LOCATION<=11, PURPOSE<=7) [RHS<=7]` | #16643 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16555 `TYPE <- (ERECTED<=7, LENGTH<=150, LOCATION<=11, PURPOSE<=6) [RHS<=7]` | #16645, #16755 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16578 `TYPE <- (ERECTED<=5, LENGTH<=100, REL-L<=15, SPAN<=5) [RHS<=7]` | #16642 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16594 `TYPE <- (ID<=1, LENGTH<=30, REL-L<=15, SPAN<=5) [RHS<=7]` | #16708 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16649 `TYPE <- (LENGTH<=70, LOCATION<=10, MATERIAL<=2, RIVER<=1) [RHS<=7]` | #16599, #16610, #16674 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16621 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=10, MATERIAL<=4) [RHS<=7]` | #16752 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16627 `TYPE <- (ERECTED<=13, LANES<=1.5, LOCATION<=1, SPAN<=5) [RHS<=7]` | #16759 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16772 `TYPE <- (ERECTED<=15, LENGTH<=140, LOCATION<=13, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #16651 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16766 `TYPE <- (ID<=1, LENGTH<=100, LOCATION<=15, SPAN<=5) [RHS<=7]` | #16668 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16683 `TYPE <- (ID<=1, LENGTH<=40, MATERIAL<=4, REL-L<=15, SPAN<=5) [RHS<=7]` | #16702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16722 `TYPE <- (LENGTH<=100, LOCATION<=4, MATERIAL<=4, PURPOSE<=6) [RHS<=7]` | #16765 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16728 `TYPE <- (ERECTED<=15, LENGTH<=150, LOCATION<=3, SPAN<=5) [RHS<=7]` | #16747 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16729 `TYPE <- (ERECTED<=6, LENGTH<=140, LOCATION<=14, SPAN<=5) [RHS<=7]` | #16734 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16731 `TYPE <- (ERECTED<=11, LENGTH<=100, LOCATION<=15, SPAN<=3) [RHS<=7]` | #16746 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #16957 `TYPE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=100, REL-L<=1, RIVER<=1) [RHS<=6]` | #16773 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #16850 `TYPE <- (ERECTED<=5, LENGTH<=20, PURPOSE<=6, REL-L<=1) [RHS<=6]` | #16775, #16781, #16784, #16794, #16831, #16862, #16889, #16952, #17029, #17079, #17089, #17118, #17166, #17173, #17280, #17376, #17377, #17395, #17471 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 6 | #16872 `TYPE <- (LENGTH<=0, LOCATION<=0) [RHS<=6]` | #16778, #16799, #16819, #16832, #16840, #16856, #16857, #16882, #16906, #16924, #16942, #17016, #17031, #17067, #17090, #17128, #17263, #17366, #17386, #17418, #17421, #17452, #17496, #17535 | condizione ridondante × 24 |
| RHS=TYPE, soglia 6 | #16811 `TYPE <- (ERECTED<=15, LENGTH<=20, PURPOSE<=6, RIVER<=11) [RHS<=6]` | #16779, #16782, #16785, #16849, #16861, #16878, #16917, #16928, #16930, #16934, #16935, #16959, #17015, #17042, #17131, #17132, #17287, #17290, #17520 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 6 | #16786 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=140, LOCATION<=4, REL-L<=1, SPAN<=5) [RHS<=6]` | #16787, #16791, #16792, #16841, #16870, #16999, #17149, #17191, #17402 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #16795 `TYPE <- (ID<=1, LANES<=1.5, LENGTH<=150, LOCATION<=1) [RHS<=6]` | #16788, #16789, #16793, #16814, #16820, #16852, #16896, #16898, #16938, #17005, #17006, #17104, #17126, #17186, #17210, #17252, #17337, #17411 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 6 | #16903 `TYPE <- (ID<=1, LENGTH<=0, MATERIAL<=2) [RHS<=6]` | #16790, #16807, #16808, #16909, #16913, #16961, #16966, #16967, #16968, #16969, #17014, #17045, #17100, #17205, #17257, #17316, #17318, #17367, #17398, #17419, #17463, #17538 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16949 `TYPE <- (ERECTED<=11, LENGTH<=20, LOCATION<=7) [RHS<=6]` | #16797, #16838, #16860, #16874, #16885, #16900, #16920, #16986, #17088, #17231, #17271, #17272, #17273, #17277, #17502, #17504 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16996 `TYPE <- (LENGTH<=70, LOCATION<=1, REL-L<=0) [RHS<=6]` | #16798, #16858, #16921, #17032, #17275, #17417, #17453, #17454 | condizione ridondante × 8 |
| RHS=TYPE, soglia 6 | #16800 `TYPE <- (LANES<=1.5, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #16843, #16972, #16977, #17076, #17170, #17175, #17340, #17390, #17394, #17445 | condizione ridondante × 10 |
| RHS=TYPE, soglia 6 | #16875 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #16803, #16815, #16821, #16908, #17009, #17105, #17127, #17197, #17251, #17298, #17335, #17405, #17470 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=TYPE, soglia 6 | #16805 `TYPE <- (ERECTED<=11, LENGTH<=60, LOCATION<=11, PURPOSE<=7, REL-L<=1) [RHS<=6]` | #16806, #16867, #16868, #16869, #16877, #16915, #16989, #17025, #17150, #17203, #17423 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 6 | #16809 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #16902, #16936, #17355 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16824 `TYPE <- (LANES<=1.5, LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=6]` | #16817, #16818, #16823, #16925, #17241, #17303, #17483 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17455 `TYPE <- (CLEAR-G<=15, LENGTH<=90, LOCATION<=3, REL-L<=0, SPAN<=5) [RHS<=6]` | #16822, #16842, #16887, #17101, #17216, #17295, #17320, #17456, #17465 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16958 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=90, REL-L<=1, RIVER<=1) [RHS<=6]` | #16825, #16826, #16926, #16927, #16997, #17529, #17530 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #16895 `TYPE <- (ID<=1, LENGTH<=70, LOCATION<=4, MATERIAL<=4) [RHS<=6]` | #16827, #16830, #16851, #16910, #16914, #16937, #16963, #16964, #17003, #17041, #17046, #17048, #17064, #17065, #17116, #17117, #17152, #17153, #17185, #17200, #17208, #17221, #17260, #17336, #17380, #17381, #17412, #17460, #17487, #17497, #17498 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 6 | #16897 `TYPE <- (ID<=1, LENGTH<=20, LOCATION<=15, MATERIAL<=4) [RHS<=6]` | #16828, #16833, #17000, #17004, #17049, #17050, #17188, #17250, #17262, #17436, #17476 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 6 | #16940 `TYPE <- (ERECTED<=15, LENGTH<=20, LOCATION<=9, MATERIAL<=2) [RHS<=6]` | #16834, #16863, #16976, #17030, #17171 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16923 `TYPE <- (CLEAR-G<=15, ERECTED<=8, LENGTH<=150, LOCATION<=1) [RHS<=6]` | #16835, #16844, #16847, #16944, #17110, #17370, #17495 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16946 `TYPE <- (ERECTED<=15, LENGTH<=80, LOCATION<=2) [RHS<=6]` | #16836, #16837, #16846, #16922, #16943, #16948, #16978, #16985, #16995, #17057, #17085, #17094, #17123, #17227, #17228, #17229, #17274, #17276, #17403, #17469, #17485, #17494, #17533 | condizione ridondante × 19; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17051 `TYPE <- (ID<=1, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #16859, #16871, #16993, #17017, #17182, #17211, #17294, #17365 | condizione ridondante × 8 |
| RHS=TYPE, soglia 6 | #17018 `TYPE <- (LENGTH<=60, LOCATION<=2, MATERIAL<=4) [RHS<=6]` | #16880, #16899, #16907, #16945, #16953, #16955, #17019, #17055, #17056, #17058, #17075, #17092, #17093, #17109, #17111, #17120, #17134, #17212, #17217, #17218, #17268, #17297, #17343, #17371, #17372, #17391, #17392, #17424, #17430, #17431, #17432, #17434, #17439, #17441, #17442, #17443, #17475, #17484, #17492 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16881 `TYPE <- (LANES<=1.5, LENGTH<=20, LOCATION<=15, MATERIAL<=4) [RHS<=6]` | #16919, #16951, #16983, #17112, #17176, #17534 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #16883 `TYPE <- (CLEAR-G<=15, ERECTED<=2, ID<=1, LENGTH<=70, RIVER<=13) [RHS<=6]` | #16892, #16911, #17034, #17038, #17249, #17259, #17410, #17435, #17466, #17473, #17510, #17513, #17525 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 6 | #16894 `TYPE <- (LANES<=1.5, LENGTH<=20, REL-L<=0, RIVER<=11) [RHS<=6]` | #16916, #17026, #17053, #17097, #17141, #17243, #17254, #17314, #17356, #17451 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #16929 `TYPE <- (ERECTED<=15, LENGTH<=150, LOCATION<=3, REL-L<=1, SPAN<=5) [RHS<=6]` | #17102, #17129, #17201, #17283, #17289, #17457 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #17052 `TYPE <- (LANES<=1.5, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #16931, #17061, #17080, #17136, #17163, #17165, #17172, #17183, #17291, #17389, #17446, #17508, #17515 | condizione ridondante × 13 |
| RHS=TYPE, soglia 6 | #16941 `TYPE <- (ERECTED<=13, LENGTH<=20, LOCATION<=15, MATERIAL<=2) [RHS<=6]` | #16932, #16933, #17066, #17133, #17288, #17292, #17518, #17519 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16947 `TYPE <- (ERECTED<=11, LENGTH<=10, LOCATION<=15) [RHS<=6]` | #16980, #17267, #17342 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #17158 `TYPE <- (ERECTED<=7, LENGTH<=20, REL-L<=0) [RHS<=6]` | #16954, #16984, #17226, #17330, #17373, #17433 | condizione ridondante × 6 |
| RHS=TYPE, soglia 6 | #17348 `TYPE <- (ERECTED<=0, REL-L<=0, RIVER<=9) [RHS<=6]` | #16962, #16971, #17002, #17301, #17302, #17312, #17383, #17416 | condizione ridondante × 8 |
| RHS=TYPE, soglia 6 | #16981 `TYPE <- (ERECTED<=15, LANES<=0.9, LENGTH<=110, LOCATION<=2) [RHS<=6]` | #17115, #17341 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #16987 `TYPE <- (ERECTED<=10, LENGTH<=60, LOCATION<=7, T-OR-D<=15) [RHS<=6]` | #17087, #17137, #17177, #17278, #17325, #17360, #17406, #17429, #17444, #17474, #17480 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #16988 `TYPE <- (ERECTED<=11, LENGTH<=50, LOCATION<=7, T-OR-D<=15) [RHS<=6]` | #17086, #17279, #17344, #17478, #17479 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17350 `TYPE <- (CLEAR-G<=15, ERECTED<=5, LENGTH<=20, PURPOSE<=6) [RHS<=6]` | #16998, #17036, #17037, #17095, #17096, #17098, #17125, #17144, #17242, #17245, #17253, #17255, #17299, #17305, #17332, #17527, #17528 | condizione ridondante × 17 |
| RHS=TYPE, soglia 6 | #17062 `TYPE <- (LENGTH<=70, LOCATION<=4, MATERIAL<=4, PURPOSE<=6, T-OR-D<=15) [RHS<=6]` | #17001, #17083, #17143, #17168, #17196, #17220, #17225, #17311, #17334, #17399, #17462, #17481 | condizione ridondante × 8; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #17020 `TYPE <- (LENGTH<=70, LOCATION<=1, MATERIAL<=4) [RHS<=6]` | #17063, #17151, #17181, #17192, #17269, #17351, #17507 | condizione ridondante × 7 |
| RHS=TYPE, soglia 6 | #17189 `TYPE <- (LENGTH<=70, LOCATION<=1, MATERIAL<=4, PURPOSE<=6) [RHS<=6]` | #17035, #17106, #17214, #17282, #17352, #17384, #17413, #17468 | condizione ridondante × 6; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17054 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=40, LOCATION<=15, T-OR-D<=15) [RHS<=6]` | #17060, #17099, #17107, #17154, #17178 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #17124 `TYPE <- (CLEAR-G<=15, ID<=1, LENGTH<=10, MATERIAL<=2) [RHS<=6]` | #17069, #17425, #17426 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #17347 `TYPE <- (ERECTED<=0, ID<=1, LANES<=1.5) [RHS<=6]` | #17070, #17113, #17400 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #17103 `TYPE <- (ID<=1, LOCATION<=0, SPAN<=15) [RHS<=6]` | #17162, #17199, #17206, #17209, #17224, #17310, #17317, #17358, #17364, #17397, #17407, #17420, #17486, #17539, #17540 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #17119 `TYPE <- (LANES<=1.5, LENGTH<=20, REL-L<=0, SPAN<=5) [RHS<=6]` | #17240, #17246, #17296, #17321, #17464 | condizione ridondante × 5 |
| RHS=TYPE, soglia 6 | #17324 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=20, REL-L<=0, SPAN<=5) [RHS<=6]` | #17202, #17284, #17285, #17286, #17346 | condizione ridondante × 5 |
| RHS=TYPE, soglia 6 | #17428 `TYPE <- (ERECTED<=6, LANES<=1.5, LENGTH<=140, LOCATION<=6, REL-L<=0) [RHS<=6]` | #17219, #17387, #17509, #17516 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #17230 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=1) [RHS<=6]` | #17300, #17363 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #17459 `TYPE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=140, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=6]` | #17345 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17379 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, REL-L<=1, SPAN<=5) [RHS<=6]` | #17511 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17503 `TYPE <- (ERECTED<=10, ID<=2, LENGTH<=60, LOCATION<=7, REL-L<=1) [RHS<=6]` | #17393, #17440 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #17409 `TYPE <- (LENGTH<=70, LOCATION<=2, MATERIAL<=4, SPAN<=5) [RHS<=6]` | #17450 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #17743 `TYPE <- (LANES<=1.5, LENGTH<=140, LOCATION<=4, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=5]` | #17542, #17543, #17550, #17699, #17744, #17767, #17768 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #17544 `TYPE <- (ID<=1, LANES<=1.5, LOCATION<=0, MATERIAL<=2) [RHS<=5]` | #17570, #17621, #17666, #17674, #17775, #17812 | condizione ridondante × 6 |
| RHS=TYPE, soglia 5 | #17545 `TYPE <- (ID<=1, LANES<=1.5, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #17587, #17614, #17615, #17641, #17650, #17671, #17681, #17765, #17769, #17799, #17807, #17808 | condizione ridondante × 12 |
| RHS=TYPE, soglia 5 | #17546 `TYPE <- (ERECTED<=6, ID<=1, LANES<=1.5, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #17548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #17598 `TYPE <- (LANES<=1.5, LENGTH<=90, LOCATION<=4, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #17549, #17600, #17612, #17709, #17817 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #17551 `TYPE <- (ERECTED<=15, LENGTH<=70, LOCATION<=6, PURPOSE<=6, REL-L<=1) [RHS<=5]` | #17572, #17608, #17609, #17626, #17627, #17636, #17637, #17638, #17639, #17640, #17651, #17652, #17672, #17680, #17725, #17728, #17794, #17797, #17800, #17801 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 5 | #17593 `TYPE <- (ID<=1, LENGTH<=150, LOCATION<=1, MATERIAL<=2) [RHS<=5]` | #17558, #17566, #17567, #17568, #17581, #17676, #17682, #17685, #17712, #17772, #17792, #17793 | condizione ridondante × 12 |
| RHS=TYPE, soglia 5 | #17560 `TYPE <- (LANES<=1.5, LENGTH<=110, LOCATION<=4, MATERIAL<=2, REL-L<=1, RIVER<=11) [RHS<=5]` | #17559, #17603, #17623, #17777, #17818 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #17616 `TYPE <- (ERECTED<=15, LANES<=0.9, LENGTH<=110, LOCATION<=1) [RHS<=5]` | #17561, #17576, #17584, #17599, #17601, #17602, #17658, #17692, #17710, #17778, #17779, #17805, #17806 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #17618 `TYPE <- (ERECTED<=1, LENGTH<=70, LOCATION<=15, T-OR-D<=15) [RHS<=5]` | #17569, #17597, #17610, #17643, #17644, #17688, #17700, #17702, #17705, #17711, #17718, #17727, #17761, #17770, #17804, #17810, #17815 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 5 | #17592 `TYPE <- (ID<=1, LENGTH<=110, LOCATION<=2, MATERIAL<=2) [RHS<=5]` | #17571, #17683, #17701, #17741, #17773, #17821 | condizione ridondante × 6 |
| RHS=TYPE, soglia 5 | #17675 `TYPE <- (ID<=1, LANES<=1.5, LOCATION<=1, MATERIAL<=2, T-OR-D<=15) [RHS<=5]` | #17590, #17749, #17798 | condizione ridondante × 3 |
| RHS=TYPE, soglia 5 | #17591 `TYPE <- (LANES<=1.5, LENGTH<=70, LOCATION<=1, MATERIAL<=2) [RHS<=5]` | #17605, #17669 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #17757 `TYPE <- (CLEAR-G<=15, LENGTH<=140, LOCATION<=0, SPAN<=5) [RHS<=5]` | #17634 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #17678 `TYPE <- (ERECTED<=6, LANES<=0.9, LENGTH<=140, REL-L<=1, RIVER<=1) [RHS<=5]` | #17713, #17717, #17747, #17781, #17790, #17795 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 4 | #17822 `TYPE <- (ERECTED<=15, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #17823 | condizione ridondante × 1 |
| RHS=TYPE, soglia 4 | #17830 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=20, REL-L<=1, SPAN<=5) [RHS<=4]` | #17831, #17832, #17834 | condizione ridondante × 3 |
| RHS=TYPE, soglia 0 | #18603 `TYPE <- (LENGTH<=0, LOCATION<=0, SPAN<=5) [RHS<=0]` | #17837, #17839, #17846, #17856, #17857, #17866, #17894, #17895, #17896, #17897, #17925, #17928, #17930, #17937, #17939, #17954, #17982, #17983, #17984, #17988, #18014, #18015, #18017, #18018, #18019, #18020, #18021, #18028, #18032, #18034, #18036, #18039, #18100, #18150, #18174, #18210, #18226, #18259, #18275, #18332, #18333, #18334, #18335, #18336, #18340, #18382, #18404, #18409, #18410, #18411, #18412, #18417, #18454, #18504, #18527, #18553, #18571, #18588, #18589, #18618, #18619, #18620, #18621, #18639, #18643, #18645, #18646, #18647, #18648, #18653, #18661, #18668, #18670, #18720, #18723, #18745, #18747, #18776, #18777, #18781, #18782, #18789, #18801, #18807, #18834, #18839 | condizione ridondante × 85; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #18000 `TYPE <- (ERECTED<=7, LANES<=0.9, LENGTH<=20, REL-L<=0) [RHS<=0]` | #17842, #17843, #17845, #17850, #17851, #17852, #17859, #17868, #17882, #17893, #17987, #18001, #18060, #18156, #18234, #18270, #18272, #18277, #18285, #18286, #18287, #18289, #18296, #18321, #18356, #18365, #18370, #18531, #18701, #18705, #18826 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #17849 `TYPE <- (ERECTED<=13, ID<=1, LANES<=1.5, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #17854, #17923, #17951, #18457, #18783 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #17863 `TYPE <- (ERECTED<=15, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #17871, #17872, #17898, #17905, #17906, #17907, #17912, #17913, #17915, #17936, #17961, #17994, #18045, #18143, #18149, #18204, #18419, #18447, #18488, #18489, #18573, #18575, #18577, #18578, #18580, #18608, #18610, #18774, #18818, #18819, #18820, #18821, #18841, #18843 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #18081 `TYPE <- (ERECTED<=15, LENGTH<=80, LOCATION<=0) [RHS<=0]` | #17867, #17908, #17917, #17926, #17927, #17940, #17947, #17992, #17993, #18035, #18048, #18056, #18072, #18111, #18113, #18135, #18136, #18180, #18221, #18262, #18366, #18493, #18552, #18579, #18638, #18656, #18674, #18679, #18695, #18700, #18718, #18724, #18734, #18736, #18737, #18773, #18779, #18836 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #17948 `TYPE <- (ERECTED<=13, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #17873, #17880, #17881, #17883, #17885, #17892, #17941, #17950, #17969, #17975, #18066, #18088, #18090, #18106, #18131, #18142, #18146, #18147, #18154, #18155, #18157, #18162, #18163, #18164, #18165, #18167, #18191, #18196, #18198, #18199, #18200, #18201, #18202, #18203, #18205, #18233, #18241, #18245, #18266, #18267, #18269, #18271, #18301, #18304, #18306, #18318, #18319, #18320, #18322, #18323, #18357, #18367, #18371, #18374, #18376, #18378, #18379, #18406, #18425, #18437, #18459, #18462, #18505, #18532, #18558, #18561, #18591, #18592, #18666, #18675, #18735, #18738, #18739, #18740, #18741, #18742, #18750, #18761, #18770, #18778, #18827, #18828, #18829, #18830 | condizione ridondante × 81; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #18022 `TYPE <- (CLEAR-G<=15, ID<=2, LANES<=0.9, LENGTH<=70, REL-L<=1, RIVER<=1, T-OR-D<=15) [RHS<=0]` | #17965 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #18627 `TYPE <- (LENGTH<=20, LOCATION<=3, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #17986, #18002, #18003, #18004, #18005, #18068, #18145, #18170, #18260, #18315, #18637 | condizione ridondante × 11 |
| RHS=TYPE, soglia 0 | #18013 `TYPE <- (LANES<=0.9, LENGTH<=0, REL-L<=0, RIVER<=11) [RHS<=0]` | #18047, #18050, #18070, #18075, #18083, #18148, #18206, #18274, #18397, #18506, #18574, #18597, #18733 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 0 | #18016 `TYPE <- (ERECTED<=13, LANES<=0.9, LENGTH<=20, REL-L<=0, SPAN<=5) [RHS<=0]` | #18087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #18033 `TYPE <- (ID<=2, LANES<=1.5, LENGTH<=70, LOCATION<=4, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #18023, #18403, #18428, #18455 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #18073 `TYPE <- (ERECTED<=15, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #18046, #18049, #18051, #18052, #18109, #18293, #18294, #18487, #18696, #18697, #18703, #18717 | condizione ridondante × 12 |
| RHS=TYPE, soglia 0 | #18214 `TYPE <- (ERECTED<=5, LENGTH<=20, REL-L<=1, SPAN<=5) [RHS<=0]` | #18061, #18173, #18217, #18276, #18278, #18292, #18362, #18363, #18364, #18386, #18563, #18565, #18702, #18713 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #18115 `TYPE <- (ERECTED<=15, LANES<=0.9, LENGTH<=10, LOCATION<=2) [RHS<=0]` | #18254, #18448, #18534, #18715 | condizione ridondante × 4 |
| RHS=TYPE, soglia 0 | #18337 `TYPE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=10, LOCATION<=2, SPAN<=5) [RHS<=0]` | #18316, #18636, #18840 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #18633 `TYPE <- (CLEAR-G<=15, LENGTH<=130, LOCATION<=0, SPAN<=5) [RHS<=0]` | #18431, #18732 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #18660 `TYPE <- (LENGTH<=70, LOCATION<=0, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #18544, #18626, #18642, #18644, #18652, #18667, #18669, #18681, #18744, #18746, #18800, #18802, #18838 | condizione ridondante × 13 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 6687 | `PURPOSE <- (REL-L<=15) [RHS<=8]` | 475 |
| 6689 | `PURPOSE <- (LOCATION<=15) [RHS<=8]` | 407 |

Copertura: Cov(A→B) = 60.00%, Cov(B→A) = 100.00%; il minimo è 60.00%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18844 a 14282 regole riduce il termine quadratico di circa **1.7 volte** ((18844/14282)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 13265 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_56_4/soglia_15/rfd_potate_bridges_56_4_soglia_15.csv`
