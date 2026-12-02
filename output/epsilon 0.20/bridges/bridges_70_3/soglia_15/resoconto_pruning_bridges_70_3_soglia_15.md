# Potatura semantica delle RFD — bridges_70_3, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_bridges.csv`
- Dataset: `bridges_70_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18844 |
| RFD dopo il pruning | 14478 |
| RFD rimosse | 4366 |
| Riduzione | 23.2% |
| Gruppi (RHS, soglia RHS) | 61 |
| Cluster totali | 14478 |
| Cluster con più di una RFD | 817 |
| Cluster da una sola RFD | 13661 |
| RFD con donor set vuoto (non fuse) | 13275 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.69x |

## Lettura del risultato

La riduzione è 23.2% (4366 regole su 18844). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 817 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=REL-L, soglia RHS=2. Cluster di 7 regole; rappresentante scelta: #14227 `REL-L <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=4) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 14224 | `REL-L <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=6) [RHS<=2]` | 3 | 23 | 0.7739 | 0.0870 | sbilanciata (somma distanze 0.7739 contro 0.6739) |
| 14227 | `REL-L <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=4) [RHS<=2]` | 3 | 21 | 0.6739 | 0.0000 | **rappresentante** |
| 14420 | `REL-L <- (CLEAR-G<=15, ID<=2, LENGTH<=70, LOCATION<=4) [RHS<=2]` | 4 | 21 | 0.6739 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #14420 ha 4 attributi LHS contro 3 di #14227, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=REL-L, soglia RHS=1. Cluster di 22 regole; rappresentante scelta: #15082 `REL-L <- (ERECTED<=5, ID<=1, LOCATION<=4, SPAN<=15, TYPE<=4) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 14658 | `REL-L <- (ERECTED<=3, ID<=1, RIVER<=11, SPAN<=15, TYPE<=5) [RHS<=1]` | 5 | 6 | 3.6667 | 0.1667 | sbilanciata (somma distanze 3.6667 contro 0.9333) |
| 14819 | `REL-L <- (ERECTED<=3, ID<=1, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=1]` | 5 | 9 | 3.9250 | 0.2000 | sbilanciata (somma distanze 3.9250 contro 0.9333) |
| 15081 | `REL-L <- (ERECTED<=15, ID<=1, LOCATION<=3, SPAN<=15, TYPE<=4) [RHS<=1]` | 5 | 6 | 2.2000 | 0.1667 | sbilanciata (somma distanze 2.2000 contro 0.9333) |
| 15082 | `REL-L <- (ERECTED<=5, ID<=1, LOCATION<=4, SPAN<=15, TYPE<=4) [RHS<=1]` | 5 | 5 | 0.9333 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #15082 ha la somma di distanze minima (0.9333). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #14819 (3.9250). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 15 | #3405 `LOCATION <- (ERECTED<=5, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=15]` | #3407, #3408 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3518 `LOCATION <- (LENGTH<=40, REL-L<=1, RIVER<=11, TYPE<=6) [RHS<=15]` | #3410, #3539 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3519 `LOCATION <- (LENGTH<=80, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=15]` | #3411 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3483 `LOCATION <- (LENGTH<=80, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=15]` | #3412, #3418 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3463 `LOCATION <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=15]` | #3414, #3415, #3498 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3420 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1) [RHS<=15]` | #3486 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3421 `LOCATION <- (ERECTED<=7, LANES<=1.5, RIVER<=1) [RHS<=15]` | #3426 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3442 `LOCATION <- (ID<=2, LENGTH<=100, REL-L<=1, RIVER<=11, TYPE<=4) [RHS<=15]` | #3429, #3430, #3444, #3451, #3522 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3440 `LOCATION <- (ID<=2, LENGTH<=80, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=15]` | #3443, #3501 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 15 | #3460 `LOCATION <- (LENGTH<=30, RIVER<=1, TYPE<=6) [RHS<=15]` | #3445, #3454, #3470, #3471, #3529 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 15 | #3449 `LOCATION <- (LENGTH<=20, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=15]` | #3479, #3532 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 15 | #3452 `LOCATION <- (CLEAR-G<=15, LENGTH<=90, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=15]` | #3453, #3508, #3523 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=LOCATION, soglia 15 | #3476 `LOCATION <- (LENGTH<=20, RIVER<=1, SPAN<=5) [RHS<=15]` | #3458, #3499, #3536 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 15 | #3461 `LOCATION <- (ERECTED<=15, ID<=1, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=15]` | #3465 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3495 `LOCATION <- (LENGTH<=20, REL-L<=0, RIVER<=11) [RHS<=15]` | #3475, #3510 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3477 `LOCATION <- (LANES<=1.5, LENGTH<=110, PURPOSE<=6, RIVER<=1) [RHS<=15]` | #3512, #3525 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3488 `LOCATION <- (ERECTED<=0, RIVER<=1) [RHS<=15]` | #3480 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3484 `LOCATION <- (CLEAR-G<=15, LENGTH<=80, RIVER<=11, SPAN<=3, T-OR-D<=15, TYPE<=6) [RHS<=15]` | #3540 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3489 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=90, REL-L<=0, RIVER<=11, SPAN<=15, TYPE<=6) [RHS<=15]` | #3541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3502 `LOCATION <- (ERECTED<=8, LANES<=1.5, MATERIAL<=2, RIVER<=1) [RHS<=15]` | #3494 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3533 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=1.5, RIVER<=1, SPAN<=15) [RHS<=15]` | #3497 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3503 `LOCATION <- (ID<=1, PURPOSE<=6, RIVER<=1, SPAN<=15, TYPE<=4) [RHS<=15]` | #3504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3509 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=80, REL-L<=0, RIVER<=11, TYPE<=6) [RHS<=15]` | #3524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3543 `LOCATION <- (CLEAR-G<=15, LENGTH<=90, REL-L<=1, RIVER<=11, SPAN<=3, T-OR-D<=15, TYPE<=6) [RHS<=15]` | #3544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3582 `LOCATION <- (ID<=2, LENGTH<=30, RIVER<=1, TYPE<=6) [RHS<=14]` | #3547, #3559, #3572 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 14 | #3548 `LOCATION <- (ID<=2, LENGTH<=70, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=14]` | #3561, #3576 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3566 `LOCATION <- (ERECTED<=7, LENGTH<=150, REL-L<=0, RIVER<=1) [RHS<=14]` | #3552, #3562, #3563, #3567 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3603 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=70, PURPOSE<=6) [RHS<=14]` | #3553 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3564 `LOCATION <- (ERECTED<=7, LENGTH<=110, RIVER<=1, SPAN<=5) [RHS<=14]` | #3579, #3583, #3601 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 14 | #3593 `LOCATION <- (ERECTED<=7, LANES<=1.5, RIVER<=1, TYPE<=7) [RHS<=14]` | #3568, #3607 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 14 | #3588 `LOCATION <- (ERECTED<=15, LANES<=1.5, LENGTH<=150, RIVER<=1) [RHS<=14]` | #3569, #3570, #3577, #3580, #3581 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 14 | #3602 `LOCATION <- (ERECTED<=15, LANES<=1.5, LENGTH<=150, RIVER<=11, TYPE<=5) [RHS<=14]` | #3596 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3635 `LOCATION <- (LENGTH<=10, RIVER<=1, TYPE<=6) [RHS<=13]` | #3608, #3609, #3617, #3620, #3625, #3626, #3627, #3629, #3630, #3645, #3647, #3653, #3655, #3665, #3669, #3670, #3675, #3682, #3690, #3694, #3696, #3698, #3703, #3717, #3725 | condizione ridondante × 25 |
| RHS=LOCATION, soglia 13 | #3611 `LOCATION <- (ID<=2, LENGTH<=30, MATERIAL<=4, RIVER<=1, TYPE<=6) [RHS<=13]` | #3660, #3683, #3684, #3708 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 13 | #3628 `LOCATION <- (LENGTH<=150, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=4) [RHS<=13]` | #3621, #3688, #3711, #3715 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 13 | #3623 `LOCATION <- (ERECTED<=12, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=13]` | #3687 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3624 `LOCATION <- (ERECTED<=7, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=13]` | #3634, #3718 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3667 `LOCATION <- (ERECTED<=5, LANES<=1.5, RIVER<=1, TYPE<=7) [RHS<=13]` | #3633 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3636 `LOCATION <- (LENGTH<=30, RIVER<=1, TYPE<=4) [RHS<=13]` | #3646, #3649, #3650, #3651, #3654, #3658, #3668, #3676, #3692, #3702, #3714, #3722 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3723 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=0.9, RIVER<=1, TYPE<=5) [RHS<=13]` | #3637, #3724 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=LOCATION, soglia 13 | #3638 `LOCATION <- (ERECTED<=7, ID<=1, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=13]` | #3639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3701 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=0.9, LENGTH<=110, MATERIAL<=2, REL-L<=0) [RHS<=13]` | #3641, #3707 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3648 `LOCATION <- (ID<=2, LENGTH<=20, RIVER<=11, TYPE<=6) [RHS<=13]` | #3659, #3662, #3689 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #3999 `LOCATION <- (LENGTH<=70, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=12]` | #3735, #3740, #3741, #3742, #3767, #3842, #3898, #3956 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 12 | #3807 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1, TYPE<=5) [RHS<=12]` | #3748, #3813 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #3749 `LOCATION <- (LENGTH<=80, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=12]` | #3841, #3896, #3940, #3974, #4057 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 12 | #3753 `LOCATION <- (LENGTH<=20, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=12]` | #3755, #3836, #3904 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #3949 `LOCATION <- (LENGTH<=10, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=12]` | #3768, #3776, #3779, #3816, #3856, #3884, #3954, #4023, #4026 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 12 | #3780 `LOCATION <- (LENGTH<=150, PURPOSE<=6, REL-L<=0, RIVER<=1, TYPE<=4) [RHS<=12]` | #3930, #3976, #4014, #4020, #4030 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 12 | #3971 `LOCATION <- (ERECTED<=7, LENGTH<=100, REL-L<=1, RIVER<=1) [RHS<=12]` | #3782, #4019 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3868 `LOCATION <- (ERECTED<=3, LENGTH<=40, REL-L<=0) [RHS<=12]` | #3783, #3784, #3818, #3819, #3820, #3825, #3921, #3958, #3959, #3960, #3979 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 12 | #3787 `LOCATION <- (LANES<=1.5, LENGTH<=110, REL-L<=1, RIVER<=1) [RHS<=12]` | #4033 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3922 `LOCATION <- (ERECTED<=6, LANES<=1.5, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #3790, #3972 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #3801 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5) [RHS<=12]` | #3797, #3840, #3905, #3964, #4048 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 12 | #4029 `LOCATION <- (ID<=2, LENGTH<=20, REL-L<=0, RIVER<=11) [RHS<=12]` | #3798, #3872, #3913, #3939, #3986 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 12 | #3802 `LOCATION <- (LENGTH<=0, RIVER<=11, SPAN<=5) [RHS<=12]` | #3817, #3883, #3951, #3977, #4049 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 12 | #3962 `LOCATION <- (ERECTED<=12, LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1) [RHS<=12]` | #3826 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3838 `LOCATION <- (LANES<=1.5, LENGTH<=110, PURPOSE<=6, RIVER<=1, T-OR-D<=15) [RHS<=12]` | #3848, #3867, #3892, #3945, #3955, #3973, #3982, #4001, #4004, #4046 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 12 | #3891 `LOCATION <- (ERECTED<=12, LANES<=1.5, LENGTH<=150, RIVER<=11, TYPE<=5) [RHS<=12]` | #3839, #3903, #3947, #3965, #3981, #3988, #4002, #4005, #4050 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #4018 `LOCATION <- (ERECTED<=15, LANES<=1.5, LENGTH<=140, RIVER<=1) [RHS<=12]` | #3855 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3863 `LOCATION <- (ERECTED<=1, LANES<=1.5, RIVER<=1, TYPE<=4) [RHS<=12]` | #3970 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3908 `LOCATION <- (LENGTH<=140, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=12]` | #3882, #3975, #3997 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #3897 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=70, RIVER<=11, SPAN<=3, TYPE<=6) [RHS<=12]` | #3941, #3998 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3991 `LOCATION <- (LENGTH<=20, PURPOSE<=6, RIVER<=11, SPAN<=5, T-OR-D<=15) [RHS<=12]` | #3909, #3950, #3952, #4024, #4028 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 12 | #3917 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1, SPAN<=5) [RHS<=12]` | #3995 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #4006 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=90, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=12]` | #4008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #4017 `LOCATION <- (ERECTED<=12, LANES<=1.5, LENGTH<=150, RIVER<=1) [RHS<=12]` | #4052 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4137 `LOCATION <- (LENGTH<=50, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=11]` | #4061, #4068, #4069, #4071, #4096, #4123, #4133, #4158, #4159, #4160, #4180, #4203, #4205, #4206 | condizione ridondante × 14 |
| RHS=LOCATION, soglia 11 | #4115 `LOCATION <- (ERECTED<=7, LENGTH<=70, REL-L<=1, RIVER<=1) [RHS<=11]` | #4075, #4086 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #4110 `LOCATION <- (ERECTED<=7, LENGTH<=90, RIVER<=1, SPAN<=5) [RHS<=11]` | #4083, #4111, #4113, #4114, #4116, #4117, #4124, #4125, #4126, #4142, #4182, #4184, #4187, #4194, #4195 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 7 |
| RHS=LOCATION, soglia 11 | #4109 `LOCATION <- (LANES<=1.5, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=11]` | #4141, #4169, #4173 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 11 | #4131 `LOCATION <- (ERECTED<=5, LANES<=1.5, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=11]` | #4132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4153 `LOCATION <- (LANES<=1.5, LENGTH<=40, MATERIAL<=4, REL-L<=0, TYPE<=6) [RHS<=11]` | #4165, #4188, #4190 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #4215 `LOCATION <- (ERECTED<=0, LANES<=1.5, RIVER<=1) [RHS<=10]` | #4238 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #4219 `LOCATION <- (ERECTED<=6, LENGTH<=150, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=10]` | #4260, #4261 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #4252 `LOCATION <- (ERECTED<=5, LANES<=1.5, MATERIAL<=4, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=10]` | #4253 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #4258 `LOCATION <- (ID<=2, LANES<=1.5, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=10]` | #4263 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 9 | #4275 `LOCATION <- (LANES<=1.5, LENGTH<=50, RIVER<=1) [RHS<=9]` | #4267 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 9 | #4279 `LOCATION <- (ERECTED<=6, LENGTH<=150, REL-L<=0, RIVER<=1) [RHS<=9]` | #4268, #4269, #4276, #4280, #4281, #4282, #4283, #4284, #4285, #4286, #4291 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4297 `LOCATION <- (LANES<=1.5, LENGTH<=50, RIVER<=1, T-OR-D<=15) [RHS<=8]` | #4387 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #4298 `LOCATION <- (LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=8]` | #4366, #4367, #4384, #4392, #4412, #4413, #4415 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 8 | #4349 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #4310, #4330, #4340, #4341, #4352, #4374, #4375, #4399 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 8 | #4346 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=8]` | #4332, #4370, #4388 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #4348 `LOCATION <- (ID<=1, LENGTH<=10, RIVER<=11) [RHS<=8]` | #4406 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #4371 `LOCATION <- (CLEAR-G<=15, LENGTH<=50, PURPOSE<=6, RIVER<=15, SPAN<=5, TYPE<=4) [RHS<=8]` | #4372, #4386, #4400 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4725 `LOCATION <- (LENGTH<=30, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #4421, #4428, #4429, #4430, #4434, #4456, #4474, #4475, #4476, #4506, #4546, #4567, #4583, #4602, #4617, #4694, #4705, #4711, #4723, #4751, #4771 | condizione ridondante × 21 |
| RHS=LOCATION, soglia 7 | #4489 `LOCATION <- (LANES<=1.5, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | #4424, #4490, #4495, #4521, #4551, #4554, #4562, #4587, #4641, #4748 | condizione ridondante × 8; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4425 `LOCATION <- (LANES<=1.5, LENGTH<=20, RIVER<=11, T-OR-D<=15) [RHS<=7]` | #4544, #4556, #4618, #4762 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #4426 `LOCATION <- (LANES<=1.5, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #4492, #4626 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4605 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=40, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #4427, #4459, #4508, #4707, #4708, #4730 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 7 | #4432 `LOCATION <- (LANES<=1.5, LENGTH<=110, REL-L<=0, RIVER<=1, T-OR-D<=15, TYPE<=7) [RHS<=7]` | #4431, #4485, #4525, #4571, #4713, #4747, #4795 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4561 `LOCATION <- (LANES<=1.5, LENGTH<=110, REL-L<=0, RIVER<=11, TYPE<=5) [RHS<=7]` | #4433, #4753, #4763 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #4441 `LOCATION <- (LENGTH<=40, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #4657, #4659, #4693, #4786, #4794 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 7 | #4447 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #4448, #4500, #4616, #4796 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #4690 `LOCATION <- (LANES<=1.5, LENGTH<=110, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=7]` | #4453 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #4471 `LOCATION <- (ID<=2, LENGTH<=80, REL-L<=0, RIVER<=11, TYPE<=5) [RHS<=7]` | #4642 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #4477 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=40, RIVER<=11) [RHS<=7]` | #4478, #4596, #4778 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4498 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=7]` | #4673 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4627 `LOCATION <- (ID<=2, LANES<=1.5, LENGTH<=110, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=7]` | #4744 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #4666 `LOCATION <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6, RIVER<=15, SPAN<=5, TYPE<=5) [RHS<=7]` | #4697, #4706, #4721, #4750, #4752, #4792 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #4726 `LOCATION <- (ID<=2, LANES<=1.5, LENGTH<=90, REL-L<=0, RIVER<=1) [RHS<=7]` | #4686, #4687, #4770 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4691 `LOCATION <- (LANES<=1.5, LENGTH<=20, PURPOSE<=6, REL-L<=1, RIVER<=11) [RHS<=7]` | #4757 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4760 `LOCATION <- (CLEAR-G<=15, ERECTED<=9, ID<=1, LANES<=1.5, LENGTH<=70, PURPOSE<=6) [RHS<=7]` | #4761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #5136 `LOCATION <- (ERECTED<=7, LENGTH<=70, REL-L<=0, RIVER<=1) [RHS<=6]` | #4812, #4837, #4838, #5047 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 6 | #5185 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #4813, #4827, #4890, #4898, #4916, #4919, #4935, #4936, #4964, #4998, #5009, #5036, #5042, #5111, #5112, #5117, #5142, #5144, #5180, #5183, #5238, #5241 | condizione ridondante × 22 |
| RHS=LOCATION, soglia 6 | #4822 `LOCATION <- (ERECTED<=15, LANES<=1.5, LENGTH<=50, MATERIAL<=2, RIVER<=1) [RHS<=6]` | #4866 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #4823 `LOCATION <- (ERECTED<=11, LANES<=1.5, LENGTH<=90, MATERIAL<=2, RIVER<=1) [RHS<=6]` | #5141 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #4982 `LOCATION <- (ERECTED<=2, LENGTH<=40, REL-L<=0) [RHS<=6]` | #4835, #4836, #4859, #4860, #4863, #4875, #4930, #4934, #4938, #5046, #5132, #5137, #5138, #5139, #5140, #5151, #5152, #5221, #5263, #5264, #5265 | condizione ridondante × 21 |
| RHS=LOCATION, soglia 6 | #5175 `LOCATION <- (CLEAR-G<=15, ID<=2, LANES<=1.5, LENGTH<=110, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=6]` | #4842, #5123, #5192, #5197, #5285 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #4854 `LOCATION <- (LANES<=1.5, LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #4855, #4909 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #5195 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=100, REL-L<=0, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=6]` | #4877 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #5131 `LOCATION <- (ERECTED<=1, LENGTH<=40, RIVER<=11, SPAN<=5) [RHS<=6]` | #4927, #4931, #4937, #4993, #5178 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 6 | #4977 `LOCATION <- (ERECTED<=15, LANES<=1.5, LENGTH<=50, REL-L<=1, RIVER<=1) [RHS<=6]` | #4978 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #5115 `LOCATION <- (ID<=2, LANES<=1.5, LENGTH<=80, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #4987, #5191 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 6 | #5040 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1) [RHS<=6]` | #5051 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #5107 `LOCATION <- (LANES<=1.5, LENGTH<=70, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #5108 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #5113 `LOCATION <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6, RIVER<=15, SPAN<=5, TYPE<=4) [RHS<=6]` | #5118, #5143, #5145, #5182, #5228, #5240, #5275 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #5255 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=1.5, LENGTH<=40, RIVER<=11) [RHS<=6]` | #5153, #5171, #5256, #5258, #5259, #5279 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #5295 `LOCATION <- (LANES<=1.5, LENGTH<=20, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=5]` | #5340 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #5382 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=5]` | #5299, #5301, #5303, #5315, #5331, #5334, #5336, #5361, #5369, #5370, #5372, #5378, #5392, #5393, #5405, #5407, #5417, #5420, #5424, #5429, #5442, #5443, #5444, #5451, #5452, #5455, #5456, #5457 | condizione ridondante × 28 |
| RHS=LOCATION, soglia 5 | #5302 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=1.5, LENGTH<=150, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=5]` | #5346, #5357 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #5345 `LOCATION <- (ID<=1, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=5]` | #5318, #5322, #5337, #5355, #5362, #5383, #5423, #5437, #5445 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 5 | #5348 `LOCATION <- (LANES<=1.5, LENGTH<=20, REL-L<=1, RIVER<=11) [RHS<=5]` | #5333 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #5409 `LOCATION <- (LANES<=1.5, LENGTH<=20, PURPOSE<=6, RIVER<=11, T-OR-D<=15) [RHS<=5]` | #5347, #5421 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 5 | #5410 `LOCATION <- (LANES<=1.5, LENGTH<=40, MATERIAL<=2, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=5]` | #5386 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #5395 `LOCATION <- (ERECTED<=0, ID<=1, LANES<=1.5, RIVER<=1) [RHS<=5]` | #5432 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #5484 `LOCATION <- (ERECTED<=15, LENGTH<=10, MATERIAL<=2, REL-L<=0) [RHS<=4]` | #5483, #5495, #5519, #5587, #5637, #5660, #5798 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 4 | #5485 `LOCATION <- (ERECTED<=15, LENGTH<=0, RIVER<=11) [RHS<=4]` | #5584, #5749 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 4 | #5598 `LOCATION <- (ERECTED<=10, LANES<=1.5, LENGTH<=90, PURPOSE<=6, RIVER<=1) [RHS<=4]` | #5488, #5613, #5723 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 4 | #5489 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=1.5, LENGTH<=70, PURPOSE<=6, RIVER<=1) [RHS<=4]` | #5490, #5497, #5582, #5585, #5611, #5612, #5722 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 4 | #5533 `LOCATION <- (ERECTED<=13, LENGTH<=10, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #5496, #5537, #5586, #5603, #5629, #5665, #5668, #5715 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #5499 `LOCATION <- (ERECTED<=15, LENGTH<=20, PURPOSE<=6, RIVER<=11) [RHS<=4]` | #5540, #5588, #5644, #5713, #5714, #5791, #5801 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 4 | #5562 `LOCATION <- (ERECTED<=13, LANES<=1.5, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=4]` | #5641, #5696, #5802, #5804, #5806 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 4 | #5604 `LOCATION <- (ERECTED<=15, LENGTH<=20, REL-L<=1, RIVER<=11) [RHS<=4]` | #5624, #5704 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 3 | #5829 `LOCATION <- (ERECTED<=15, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=3]` | #5819, #5823, #5836, #5837, #5839, #5840, #5852, #5896, #5910, #5983, #5999, #6005, #6013, #6017 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 3 | #5827 `LOCATION <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=0, RIVER<=11) [RHS<=3]` | #5967 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #5941 `LOCATION <- (LENGTH<=0, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=3]` | #5830, #5871, #5953, #5991 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #5832 `LOCATION <- (ERECTED<=11, LENGTH<=0, RIVER<=11) [RHS<=3]` | #6003 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #5841 `LOCATION <- (ERECTED<=15, LENGTH<=0, PURPOSE<=6, RIVER<=11) [RHS<=3]` | #5881, #5923, #5962, #5987, #5988, #5997, #5998 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=LOCATION, soglia 3 | #5948 `LOCATION <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=0, RIVER<=11) [RHS<=3]` | #5851, #5909, #6019 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 3 | #5877 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=0, REL-L<=0, SPAN<=5) [RHS<=3]` | #5900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #6148 `LOCATION <- (ID<=1, LENGTH<=0, REL-L<=0, RIVER<=11) [RHS<=2]` | #6043, #6055, #6056, #6070, #6073, #6105, #6120, #6130, #6133, #6137, #6150, #6151, #6160, #6165, #6174, #6177, #6178, #6183, #6201, #6206, #6246 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=ERECTED, soglia 15 | #6385 `ERECTED <- (CLEAR-G<=15, ID<=1, LENGTH<=0) [RHS<=15]` | #6442, #6528, #6601, #6651 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=ERECTED, soglia 15 | #6591 `ERECTED <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=60, LOCATION<=1, SPAN<=5) [RHS<=15]` | #6592 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 8 | #6681 `PURPOSE <- (RIVER<=15) [RHS<=8]` | #6683, #6686, #6687, #6690, #6691 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 7 | #6693 `PURPOSE <- (ERECTED<=6, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=7]` | #6746 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6778 `PURPOSE <- (ERECTED<=2, RIVER<=11, TYPE<=7) [RHS<=7]` | #6694, #6831, #6876 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6747 `PURPOSE <- (ERECTED<=14, RIVER<=11, SPAN<=15, TYPE<=5) [RHS<=7]` | #6708, #6771, #6795 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #6724 `PURPOSE <- (ERECTED<=3, LOCATION<=7, MATERIAL<=4) [RHS<=7]` | #6725, #6729, #6730, #6810, #6812, #6827, #6846, #6847, #6849, #6856, #6891 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6726 `PURPOSE <- (ERECTED<=2, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #6731, #6782, #6811, #6848, #6853, #6881 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6732 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #6736, #6738, #6741, #6763, #6792, #6808, #6809, #6814, #6829, #6860, #6880, #6912 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 7 | #6749 `PURPOSE <- (ERECTED<=3, RIVER<=11, SPAN<=15, TYPE<=7) [RHS<=7]` | #6766, #6773, #6806 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6799 `PURPOSE <- (ERECTED<=14, LOCATION<=15, MATERIAL<=2, SPAN<=15) [RHS<=7]` | #6755, #6765, #6841, #6894 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #6783 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #6762, #6767, #6768, #6770, #6805, #6807, #6909, #6914, #6919 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6870 `PURPOSE <- (ERECTED<=2, REL-L<=0, RIVER<=11) [RHS<=7]` | #6796, #6911 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6800 `PURPOSE <- (ERECTED<=15, LOCATION<=2, MATERIAL<=2, SPAN<=15) [RHS<=7]` | #6842 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6854 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #6826 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6900 `PURPOSE <- (ERECTED<=6, LOCATION<=9, SPAN<=5) [RHS<=7]` | #6838, #6840, #6902 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6845 `PURPOSE <- (ERECTED<=3, LOCATION<=15, SPAN<=15, TYPE<=7) [RHS<=7]` | #6859 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6916 `PURPOSE <- (LENGTH<=20, MATERIAL<=2, REL-L<=15) [RHS<=7]` | #6917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 130 | #7859 `LENGTH <- (CLEAR-G<=15, ERECTED<=1, ID<=2, LOCATION<=1, PURPOSE<=3, REL-L<=0) [RHS<=130]` | #7856, #7857, #7871, #7872, #7876, #7885 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 130 | #7877 `LENGTH <- (ERECTED<=0, LANES<=1.5, LOCATION<=3, PURPOSE<=6) [RHS<=130]` | #7858, #7860, #7861, #7862, #7863, #7864, #7865, #7866, #7867, #7868, #7869, #7870, #7874, #7875, #7878, #7879, #7880, #7881, #7883, #7884, #7886, #7887, #7888, #7889 | condizione ridondante × 24 |
| RHS=LENGTH, soglia 80 | #7907 `LENGTH <- (ERECTED<=0, ID<=1, LANES<=1.5, LOCATION<=4, MATERIAL<=4) [RHS<=80]` | #7903, #7905, #7906, #7909, #7911, #7912, #7915, #7929, #7930, #7932, #7933, #7934, #7935, #7938, #7940, #7941, #7942, #7943, #7944 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LENGTH, soglia 80 | #7936 `LENGTH <- (ERECTED<=0, LANES<=1.5, LOCATION<=2, PURPOSE<=6) [RHS<=80]` | #7904, #7913, #7916, #7917, #7918, #7920, #7923, #7925, #7927, #7928, #7931, #7937, #7945, #7946 | condizione ridondante × 14 |
| RHS=LENGTH, soglia 20 | #8020 `LENGTH <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=20]` | #7965, #7966, #7974, #7975, #7988, #7989, #7991, #7994, #7996, #7998, #8000, #8001, #8002, #8004, #8005, #8007, #8008, #8010, #8011, #8012, #8017, #8018, #8021, #8022, #8023, #8024, #8025, #8026, #8029, #8032, #8035, #8036, #8037, #8042, #8043, #8053 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 20 | #7972 `LENGTH <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=2, PURPOSE<=6, TYPE<=6) [RHS<=20]` | #7967, #7968, #7973, #7978, #7980, #7982, #7985, #7986, #7987, #7990, #7992, #7993, #7995, #7997, #7999, #8006, #8014, #8016, #8030, #8031, #8034, #8038, #8040, #8041, #8045, #8046, #8052 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=LENGTH, soglia 0 | #8089 `LENGTH <- (CLEAR-G<=15, ERECTED<=0, ID<=1, LOCATION<=4, PURPOSE<=6) [RHS<=0]` | #8055, #8104, #8116, #8117, #8129, #8184, #8185, #8186, #8204, #8216, #8222 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 0 | #8056 `LENGTH <- (ERECTED<=15, LOCATION<=0, MATERIAL<=2, PURPOSE<=6, T-OR-D<=15) [RHS<=0]` | #8057, #8071, #8084, #8097, #8120, #8136 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 1 | #8236 `LANES <- (ERECTED<=15, LENGTH<=20, RIVER<=11, T-OR-D<=15, TYPE<=7) [RHS<=1]` | #8523, #8649 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 1 | #8246 `LANES <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=0, RIVER<=11) [RHS<=1]` | #8247, #8319, #8321, #8322, #8375, #8376, #8419, #8524, #8659, #8732, #8733 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LANES, soglia 1 | #8730 `LANES <- (ERECTED<=13, LOCATION<=0, T-OR-D<=15) [RHS<=1]` | #8545, #8605, #8614, #8619 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #8920 `LANES <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #9031, #9370, #9474 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #9161 `LANES <- (ERECTED<=15, LENGTH<=20, MATERIAL<=2, RIVER<=11, T-OR-D<=15) [RHS<=0]` | #9017, #9162, #9197, #9865, #10091 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #9019 `LANES <- (CLEAR-G<=15, ERECTED<=1, ID<=1, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=0]` | #9051, #9433, #9662, #9663, #9779, #9914, #10012, #10080 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #10101 `LANES <- (CLEAR-G<=15, ERECTED<=13, LENGTH<=20, PURPOSE<=7, RIVER<=11) [RHS<=0]` | #9054, #9055, #9685, #9782, #9783, #10102, #10229, #10412, #10414, #10415 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LANES, soglia 0 | #10423 `LANES <- (ERECTED<=13, LOCATION<=0, PURPOSE<=7, T-OR-D<=15) [RHS<=0]` | #9227, #9334, #9473, #9746, #10424 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10462 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #10461, #10463, #10473, #10481, #10527, #10561, #10590, #10792, #10842, #10853, #10861, #10894, #10917, #10980, #11058, #11184 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=CLEAR-G, soglia 0 | #10922 `CLEAR-G <- (ERECTED<=7, LENGTH<=50, RIVER<=1) [RHS<=0]` | #10474, #10483, #10498, #10499, #10502, #10519, #10538, #10539, #10551, #10580, #10592, #10593, #10661, #10692, #10701, #10744, #10813, #10814, #10822, #10830, #10919, #10920, #10923, #10924, #10991, #11005, #11006, #11008, #11009, #11010, #11024, #11028, #11029, #11030, #11031, #11049, #11067, #11129, #11132, #11133, #11134, #11167, #11180, #11181, #11222 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10479 `CLEAR-G <- (LENGTH<=40, LOCATION<=15, MATERIAL<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #10570, #10732, #10808, #11018 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10573 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #10485, #10495, #10541, #10685, #10800, #10930, #10946, #11023, #11044, #11190, #11210 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10572 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #10486, #10803, #11043, #11191 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10489 `CLEAR-G <- (LENGTH<=40, RIVER<=11, SPAN<=3, T-OR-D<=15, TYPE<=4) [RHS<=0]` | #10529, #10751 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10628 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #10505, #10528, #10670, #10815, #10860, #11096, #11110 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #11159 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #10508, #10640, #10739, #10754, #10788, #10966, #11130, #11131, #11179 | condizione ridondante × 9 |
| RHS=CLEAR-G, soglia 0 | #10941 `CLEAR-G <- (LENGTH<=10, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #10509, #10511, #10741, #10967, #11015, #11051, #11053, #11144 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10543 `CLEAR-G <- (ERECTED<=15, LENGTH<=40, LOCATION<=7, TYPE<=5) [RHS<=0]` | #10510, #10542, #10587, #10612, #10631, #10681, #10738, #10793, #10794, #10806, #10843, #10854, #10910, #10964, #11034, #11042, #11047, #11183, #11218 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=CLEAR-G, soglia 0 | #10520 `CLEAR-G <- (LANES<=1.5, LENGTH<=50, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=0]` | #10821, #10945 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10523 `CLEAR-G <- (ID<=1, LANES<=1.5, LOCATION<=0) [RHS<=0]` | #10605, #10655, #10662, #10713, #10893, #10901, #10921, #11020, #11095, #11140, #11202, #11205 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #11084 `CLEAR-G <- (ERECTED<=13, LENGTH<=30, TYPE<=5) [RHS<=0]` | #10530, #10531, #10796, #10797, #10798, #10895, #10897, #10899, #10937, #10939, #11107 | condizione ridondante × 11 |
| RHS=CLEAR-G, soglia 0 | #10568 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=0]` | #11209 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10604 `CLEAR-G <- (LANES<=1.5, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #11122, #11123 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #10755 `CLEAR-G <- (LENGTH<=20, PURPOSE<=6, SPAN<=3, T-OR-D<=15, TYPE<=3) [RHS<=0]` | #10607 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10753 `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, RIVER<=11, T-OR-D<=15) [RHS<=0]` | #10611 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10629 `CLEAR-G <- (LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=1, T-OR-D<=15) [RHS<=0]` | #10759, #11007, #11026, #11203 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10660 `CLEAR-G <- (ID<=2, LENGTH<=20, MATERIAL<=2, RIVER<=11, SPAN<=5) [RHS<=0]` | #10765, #11064 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10742 `CLEAR-G <- (ERECTED<=15, LENGTH<=40, MATERIAL<=2, RIVER<=11) [RHS<=0]` | #10668, #10743, #10790, #10841, #10844, #10855, #10978, #11046, #11099, #11186 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10807 `CLEAR-G <- (LENGTH<=40, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=11) [RHS<=0]` | #10771, #10877, #10927 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #10816 `CLEAR-G <- (LANES<=1.5, LENGTH<=70, MATERIAL<=4, RIVER<=13, TYPE<=5) [RHS<=0]` | #10949 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10848 `CLEAR-G <- (ERECTED<=11, LENGTH<=40, REL-L<=0) [RHS<=0]` | #10896, #10898, #10909, #10938, #11079, #11085 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #11004 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, RIVER<=11, SPAN<=5, T-OR-D<=15) [RHS<=0]` | #11208 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #11025 `CLEAR-G <- (LANES<=1.5, LOCATION<=1, MATERIAL<=4, REL-L<=15, TYPE<=5) [RHS<=0]` | #11204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11231 `T-OR-D <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #11389, #11597, #11627, #11699 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11232 `T-OR-D <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=80, PURPOSE<=6, REL-L<=1, RIVER<=11) [RHS<=0]` | #11296, #11297, #11388 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11255 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=6, PURPOSE<=6, SPAN<=15, TYPE<=4) [RHS<=0]` | #11233, #11234, #11256, #11326, #11327, #11578, #11580, #11984 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11781 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=3, PURPOSE<=5, REL-L<=1) [RHS<=0]` | #11236, #11443, #11527, #11986 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11238 `T-OR-D <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=150, LOCATION<=15, REL-L<=1, SPAN<=5) [RHS<=0]` | #11240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11395 `T-OR-D <- (LENGTH<=40, RIVER<=1, TYPE<=4) [RHS<=0]` | #11241, #11493, #11599, #11634, #11643, #11707, #11770, #11794, #11852 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #11242 `T-OR-D <- (LENGTH<=0, LOCATION<=15, TYPE<=5) [RHS<=0]` | #11243, #11396, #11644 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11244 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #11290, #11349, #11350, #11526, #11657, #11658, #12010 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11271 `T-OR-D <- (ERECTED<=9, ID<=1, LANES<=1.5, LENGTH<=150) [RHS<=0]` | #11245, #11494, #11587, #11720, #11776, #11820, #11907 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11246 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=150, LOCATION<=7) [RHS<=0]` | #11308, #11344, #11355, #11379, #11380, #11409, #11564, #11734, #11765, #11809, #12016 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11616 `T-OR-D <- (ERECTED<=4, LENGTH<=80, REL-L<=1) [RHS<=0]` | #11247, #11249, #11251, #11286, #11314, #11317, #11323, #11448, #11450, #11471, #11473, #11474, #11498, #11499, #11617, #11618, #11725, #11759, #11808, #11977 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11558 `T-OR-D <- (ERECTED<=15, LENGTH<=150, RIVER<=1, TYPE<=5) [RHS<=0]` | #11250, #11412, #11462, #11560, #11670 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11511 `T-OR-D <- (CLEAR-G<=15, ERECTED<=2, LOCATION<=7, SPAN<=15, TYPE<=4) [RHS<=0]` | #11257, #11570, #11676, #11677, #11877, #11956, #11961 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11318 `T-OR-D <- (ERECTED<=13, LENGTH<=150, LOCATION<=10, TYPE<=5) [RHS<=0]` | #11261, #11262, #11273, #11324, #11346, #11404, #11417, #11518, #11540, #11584, #11724, #11806, #12011 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11482 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=15, REL-L<=0, SPAN<=3, TYPE<=4) [RHS<=0]` | #11266, #11818, #11970 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11267 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=150, RIVER<=13, TYPE<=4) [RHS<=0]` | #11458, #11831 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11453 `T-OR-D <- (LANES<=1.5, LENGTH<=150, RIVER<=1, TYPE<=4) [RHS<=0]` | #11268, #11276, #11304, #11352, #11476, #11565, #11649, #11701, #11766, #11767, #11832, #11874, #11914, #11917 | condizione ridondante × 14 |
| RHS=T-OR-D, soglia 0 | #11430 `T-OR-D <- (LANES<=1.5, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #11269, #11289, #11454, #11459, #11477, #11815, #11938 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11456 `T-OR-D <- (LANES<=1.5, LENGTH<=10, RIVER<=13, TYPE<=5) [RHS<=0]` | #11270, #11939 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11708 `T-OR-D <- (CLEAR-G<=15, LENGTH<=20, LOCATION<=15, TYPE<=5) [RHS<=0]` | #11274, #11753 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11455 `T-OR-D <- (LANES<=1.5, LENGTH<=50, RIVER<=11, TYPE<=5) [RHS<=0]` | #11277, #11563, #11566, #11702, #11764, #11768, #11918 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #11472 `T-OR-D <- (ERECTED<=3, ID<=1, LENGTH<=150, REL-L<=1) [RHS<=0]` | #11283, #11284, #11285, #11391, #11392, #11449, #11502, #11520, #11744, #11746, #11976, #11978, #11988 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11287 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #11710 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11337 `T-OR-D <- (ERECTED<=15, ID<=1, LENGTH<=100, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #11301, #11357, #11363, #11467, #11607, #11624, #11821 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11302 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, RIVER<=11) [RHS<=0]` | #11339, #11503, #11810 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11826 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=1) [RHS<=0]` | #11307, #11827, #11884, #11885, #11997, #11998 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11369 `T-OR-D <- (ERECTED<=9, LANES<=1.5, LENGTH<=150, REL-L<=1) [RHS<=0]` | #11309, #11378, #11381, #11382, #11423, #11504, #11585, #11902 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #11694 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=3, REL-L<=1, SPAN<=5) [RHS<=0]` | #11311, #11817, #11946, #11968 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11461 `T-OR-D <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=100, RIVER<=11, TYPE<=6) [RHS<=0]` | #11313 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11315 `T-OR-D <- (ERECTED<=9, LENGTH<=150, LOCATION<=15, TYPE<=5) [RHS<=0]` | #11322, #11690 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11319 `T-OR-D <- (ERECTED<=15, LENGTH<=150, LOCATION<=7, TYPE<=5) [RHS<=0]` | #11577, #11745, #11836 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11415 `T-OR-D <- (ERECTED<=15, LENGTH<=150, LOCATION<=2) [RHS<=0]` | #11321, #11572, #11576, #11689, #11748, #11749, #11837 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #11328 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=7, PURPOSE<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #11579 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11330 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=15, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=0]` | #11353, #11377, #11483, #11727, #11985 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11751 `T-OR-D <- (ERECTED<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=0]` | #11332, #11333, #11375, #11446, #11470, #11480, #11510, #11529, #11530, #11582, #11680, #11704, #11706, #11755, #11798, #11799, #11813, #11839, #11892, #11898, #11994, #11999, #12001 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11402 `T-OR-D <- (ID<=1, LANES<=1.5, LOCATION<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #11334, #11335, #11598, #11684, #11686, #11880, #11895, #11896 | condizione ridondante × 8 |
| RHS=T-OR-D, soglia 0 | #11338 `T-OR-D <- (LENGTH<=40, LOCATION<=7, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #11632, #11756 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11340 `T-OR-D <- (LENGTH<=40, LOCATION<=13, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #11422, #11432, #11596, #11698 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11342 `T-OR-D <- (LENGTH<=40, LOCATION<=0) [RHS<=0]` | #11538, #11619, #11886, #11887, #12009 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #11343 `T-OR-D <- (LENGTH<=40, LOCATION<=15, SPAN<=5, TYPE<=4) [RHS<=0]` | #11365, #11366 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11345 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=40, RIVER<=13) [RHS<=0]` | #11763, #11842, #12008 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11439 `T-OR-D <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | #11354, #11736, #11822 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11367 `T-OR-D <- (ERECTED<=15, LANES<=1.5, LENGTH<=150, REL-L<=0) [RHS<=0]` | #11356, #11440, #11586, #11601, #11711, #11721, #11982 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #11800 `T-OR-D <- (ERECTED<=15, LENGTH<=150, REL-L<=0, RIVER<=1) [RHS<=0]` | #11358 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11804 `T-OR-D <- (ERECTED<=9, LENGTH<=50, REL-L<=1, RIVER<=15) [RHS<=0]` | #11359, #11361 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11829 `T-OR-D <- (ERECTED<=15, ID<=1, LENGTH<=50, RIVER<=11) [RHS<=0]` | #11360, #11466, #11581, #11608, #11625, #11940, #11941 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11370 `T-OR-D <- (ERECTED<=2, ID<=1, LANES<=1.5, RIVER<=11, SPAN<=15, TYPE<=4) [RHS<=0]` | #11811 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11656 `T-OR-D <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #11383, #11386, #11436, #11647, #11833, #11873, #11875, #11912, #11916, #11943, #11960 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11385 `T-OR-D <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=10, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #11416, #11915 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11802 `T-OR-D <- (ERECTED<=15, LENGTH<=70, REL-L<=0, RIVER<=15) [RHS<=0]` | #11398 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11728 `T-OR-D <- (ERECTED<=7, LENGTH<=150, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #11421, #11621, #11668, #11771 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11431 `T-OR-D <- (CLEAR-G<=15, ID<=1, LENGTH<=10) [RHS<=0]` | #11683 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11457 `T-OR-D <- (LANES<=1.5, LENGTH<=130, RIVER<=1, TYPE<=5) [RHS<=0]` | #11899 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11559 `T-OR-D <- (ERECTED<=9, LENGTH<=150, RIVER<=11, TYPE<=5) [RHS<=0]` | #11460, #11561, #11666, #11671 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11463 `T-OR-D <- (CLEAR-G<=15, ID<=1, LENGTH<=40, LOCATION<=15) [RHS<=0]` | #11497, #11661, #11893, #11964 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11464 `T-OR-D <- (CLEAR-G<=15, LENGTH<=30, SPAN<=5, TYPE<=5) [RHS<=0]` | #11709, #11971 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11465 `T-OR-D <- (ERECTED<=0, ID<=1, LANES<=1.5, TYPE<=4) [RHS<=0]` | #11626, #11778 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11478 `T-OR-D <- (LANES<=1.5, LENGTH<=130, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=0]` | #11921 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11479 `T-OR-D <- (ERECTED<=15, LANES<=1.5, LENGTH<=150, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #11958 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11481 `T-OR-D <- (ERECTED<=6, ID<=1, LOCATION<=15, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #11969 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11484 `T-OR-D <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6, RIVER<=13, TYPE<=4) [RHS<=0]` | #11795 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11733 `T-OR-D <- (ID<=1, LANES<=1.5, LOCATION<=15, SPAN<=3, TYPE<=4) [RHS<=0]` | #11485, #11936 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11524 `T-OR-D <- (ERECTED<=0, ID<=1, LOCATION<=15, TYPE<=4) [RHS<=0]` | #11488, #11847, #11975 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11828 `T-OR-D <- (ERECTED<=5, ID<=1, LENGTH<=150, RIVER<=11) [RHS<=0]` | #11489, #11534, #11854 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #12012 `T-OR-D <- (CLEAR-G<=15, LENGTH<=20, TYPE<=4) [RHS<=0]` | #11491, #11635, #11645, #11788, #11966, #12013 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=T-OR-D, soglia 0 | #11492 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=13, TYPE<=5) [RHS<=0]` | #11535, #11662, #11738, #11793 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11495 `T-OR-D <- (ERECTED<=4, LENGTH<=150, REL-L<=1, SPAN<=5) [RHS<=0]` | #11506 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11496 `T-OR-D <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=0]` | #11735, #11843 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11505 `T-OR-D <- (ERECTED<=13, LANES<=1.5, LENGTH<=70, TYPE<=4) [RHS<=0]` | #11556, #11562, #11772, #11983 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11514 `T-OR-D <- (ERECTED<=7, LENGTH<=150, LOCATION<=15, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #11517, #11522, #11543, #11641, #11894 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11747 `T-OR-D <- (ERECTED<=15, LENGTH<=130, LOCATION<=15, REL-L<=0) [RHS<=0]` | #11519, #11521, #11876 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11532 `T-OR-D <- (CLEAR-G<=15, ERECTED<=12, LENGTH<=150, LOCATION<=15, REL-L<=1) [RHS<=0]` | #11935 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11533 `T-OR-D <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=130, LOCATION<=15, REL-L<=1) [RHS<=0]` | #11648, #11888, #11889 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11544 `T-OR-D <- (LANES<=1.5, LENGTH<=150, REL-L<=1, TYPE<=4) [RHS<=0]` | #11547, #11549, #11934 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11546 `T-OR-D <- (CLEAR-G<=15, ERECTED<=4, LENGTH<=150, REL-L<=1) [RHS<=0]` | #11655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11571 `T-OR-D <- (ERECTED<=15, LENGTH<=70, LOCATION<=13, RIVER<=13, TYPE<=5) [RHS<=0]` | #11573, #11761, #11891 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11574 `T-OR-D <- (ERECTED<=15, LENGTH<=150, LOCATION<=10, RIVER<=13, TYPE<=5) [RHS<=0]` | #11692, #11890 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11937 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=4, REL-L<=1) [RHS<=0]` | #11594, #11612, #11715, #11790 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11613 `T-OR-D <- (CLEAR-G<=15, ID<=1, LENGTH<=40, RIVER<=11) [RHS<=0]` | #11679, #11948, #11959 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11640 `T-OR-D <- (ERECTED<=15, LANES<=1.5, LENGTH<=70, RIVER<=13, TYPE<=4) [RHS<=0]` | #11672, #11722, #11834 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11654 `T-OR-D <- (ID<=1, LANES<=1.5, LOCATION<=2, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #11685, #11848 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11700 `T-OR-D <- (ID<=1, LANES<=1.5, PURPOSE<=6, REL-L<=1, RIVER<=11, SPAN<=15, TYPE<=4) [RHS<=0]` | #11932 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11750 `T-OR-D <- (ERECTED<=5, LENGTH<=150, LOCATION<=15, REL-L<=1) [RHS<=0]` | #11922 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11762 `T-OR-D <- (ERECTED<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #11929 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11777 `T-OR-D <- (CLEAR-G<=15, ID<=1, LENGTH<=40, REL-L<=1, RIVER<=15) [RHS<=0]` | #11835 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11784 `T-OR-D <- (ID<=1, LANES<=1.5, LOCATION<=4, REL-L<=1, RIVER<=13, SPAN<=5) [RHS<=0]` | #11904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11803 `T-OR-D <- (ERECTED<=15, LENGTH<=50, REL-L<=1, RIVER<=11) [RHS<=0]` | #11805, #11807 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11838 `T-OR-D <- (LENGTH<=10, LOCATION<=4, SPAN<=5) [RHS<=0]` | #11845, #11846, #12006 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #12014 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=7, TYPE<=4) [RHS<=0]` | #11849 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11851 `T-OR-D <- (ID<=1, LANES<=1.5, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #11908 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11864 `T-OR-D <- (ERECTED<=15, ID<=1, LANES<=1.5, LOCATION<=7, PURPOSE<=6, REL-L<=15, TYPE<=4) [RHS<=0]` | #11865 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11952 `T-OR-D <- (ERECTED<=2, LOCATION<=3, SPAN<=15, TYPE<=5) [RHS<=0]` | #11957, #11973 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 5 | #12022 `MATERIAL <- (ERECTED<=6, LOCATION<=14) [RHS<=5]` | #12021 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #12024 `MATERIAL <- (T-OR-D<=15) [RHS<=5]` | #12025, #12028 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12200 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #12041, #12513 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12136 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=40, REL-L<=0) [RHS<=3]` | #12042, #12153, #12168, #12223, #12279, #12419, #12541 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12043 `MATERIAL <- (ERECTED<=13, LENGTH<=20, SPAN<=5) [RHS<=3]` | #12057, #12059, #12060, #12064, #12069, #12086, #12095, #12158, #12192, #12210, #12372, #12377, #12387, #12403, #12426, #12429, #12466, #12487, #12595 | condizione ridondante × 19 |
| RHS=MATERIAL, soglia 3 | #12046 `MATERIAL <- (CLEAR-G<=15, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #12116, #12139, #12291, #12411, #12504, #12580 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12176 `MATERIAL <- (ERECTED<=13, ID<=1, LANES<=1.5, LENGTH<=140, REL-L<=0) [RHS<=3]` | #12048 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12152 `MATERIAL <- (ERECTED<=13, LENGTH<=30, PURPOSE<=6) [RHS<=3]` | #12049, #12050, #12052, #12053, #12054, #12080, #12081, #12103, #12122, #12126, #12127, #12128, #12129, #12130, #12172, #12191, #12194, #12233, #12248, #12317, #12490, #12517, #12527, #12554 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12297 `MATERIAL <- (ERECTED<=10, LENGTH<=40, REL-L<=0) [RHS<=3]` | #12051, #12056, #12068, #12072, #12073, #12109, #12135, #12157, #12290, #12332, #12389, #12493 | condizione ridondante × 12 |
| RHS=MATERIAL, soglia 3 | #12055 `MATERIAL <- (ERECTED<=15, LENGTH<=70, PURPOSE<=6, RIVER<=11) [RHS<=3]` | #12100, #12115, #12124, #12170, #12197, #12247, #12507, #12510, #12563 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12058 `MATERIAL <- (ERECTED<=13, ID<=1, LANES<=1.5, LENGTH<=40) [RHS<=3]` | #12063, #12065, #12071, #12083, #12089, #12149, #12162, #12198, #12212, #12216, #12320, #12344, #12353, #12373, #12392, #12438, #12552 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 3 | #12467 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=6, SPAN<=3) [RHS<=3]` | #12062, #12106, #12107, #12241, #12421 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #12075 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #12067, #12298, #12538 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12076 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, REL-L<=0) [RHS<=3]` | #12074, #12117, #12145, #12252, #12292, #12365, #12502, #12579 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 3 | #12173 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=150, LOCATION<=15) [RHS<=3]` | #12079, #12102, #12121, #12131, #12220, #12281, #12345, #12546, #12575 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12206 `MATERIAL <- (ERECTED<=10, LENGTH<=110, REL-L<=0, SPAN<=5) [RHS<=3]` | #12082, #12132 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12110 `MATERIAL <- (ERECTED<=4, LANES<=1.5, LENGTH<=150, REL-L<=0) [RHS<=3]` | #12084, #12141, #12156, #12228, #12229, #12265, #12276, #12394, #12398, #12401, #12491, #12499, #12519, #12542, #12582 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 3 | #12091 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #12594 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12092 `MATERIAL <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=8, PURPOSE<=6) [RHS<=3]` | #12469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12183 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=110, LOCATION<=10) [RHS<=3]` | #12093, #12113, #12150, #12164, #12244, #12250, #12263, #12339, #12354, #12461, #12530 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12179 `MATERIAL <- (LENGTH<=70, LOCATION<=1, REL-L<=0) [RHS<=3]` | #12094, #12125, #12154, #12232, #12269, #12271, #12284, #12308, #12355, #12399, #12459, #12479, #12503, #12590 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12207 `MATERIAL <- (ERECTED<=13, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #12096, #12097, #12133, #12312 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #12134 `MATERIAL <- (ERECTED<=15, LENGTH<=110, LOCATION<=13, REL-L<=0, SPAN<=5) [RHS<=3]` | #12098, #12305 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12099 `MATERIAL <- (CLEAR-G<=15, LENGTH<=30, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #12293, #12570 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12569 `MATERIAL <- (CLEAR-G<=15, LENGTH<=50, PURPOSE<=6, REL-L<=15, SPAN<=3) [RHS<=3]` | #12105, #12119, #12253, #12255, #12273, #12361 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #12234 `MATERIAL <- (ERECTED<=7, LANES<=1.5, LENGTH<=40) [RHS<=3]` | #12108, #12123, #12155, #12189, #12304, #12558 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #12391 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=6, RIVER<=11, SPAN<=5) [RHS<=3]` | #12111, #12422, #12423 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12114 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, SPAN<=3) [RHS<=3]` | #12282 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12347 `MATERIAL <- (ERECTED<=7, LENGTH<=20) [RHS<=3]` | #12120, #12151, #12174, #12203, #12245, #12260, #12296, #12342, #12362, #12418, #12547 | condizione ridondante × 11 |
| RHS=MATERIAL, soglia 3 | #12306 `MATERIAL <- (ERECTED<=10, LENGTH<=110, REL-L<=0, RIVER<=13, SPAN<=5) [RHS<=3]` | #12137 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12468 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=2, SPAN<=5) [RHS<=3]` | #12138 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12238 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, PURPOSE<=6, RIVER<=11, SPAN<=3) [RHS<=3]` | #12140, #12239 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12142 `MATERIAL <- (ERECTED<=4, LENGTH<=80, LOCATION<=10) [RHS<=3]` | #12143, #12171, #12190, #12193, #12195, #12226, #12227, #12237, #12316, #12318, #12395, #12396, #12397, #12402, #12453, #12511, #12526, #12553, #12584 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12439 `MATERIAL <- (CLEAR-G<=15, ERECTED<=10, LENGTH<=110, REL-L<=0, SPAN<=5) [RHS<=3]` | #12146, #12204 | sbilanciata × 2 |
| RHS=MATERIAL, soglia 3 | #12147 `MATERIAL <- (ERECTED<=15, LOCATION<=1, PURPOSE<=6, TYPE<=15) [RHS<=3]` | #12219, #12537, #12592 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12165 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=30) [RHS<=3]` | #12205, #12214, #12215, #12264, #12340, #12350, #12375, #12428, #12475, #12494, #12559 | condizione ridondante × 11 |
| RHS=MATERIAL, soglia 3 | #12167 `MATERIAL <- (ID<=1, LENGTH<=150, LOCATION<=7, REL-L<=0) [RHS<=3]` | #12303, #12364, #12378, #12384, #12424, #12431, #12495, #12565, #12598 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 3 | #12405 `MATERIAL <- (LENGTH<=100, LOCATION<=0, PURPOSE<=7, TYPE<=6) [RHS<=3]` | #12177 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12460 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=120) [RHS<=3]` | #12178, #12371, #12540 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12180 `MATERIAL <- (LENGTH<=20, LOCATION<=15, REL-L<=0) [RHS<=3]` | #12209, #12288, #12321, #12555 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12585 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=14) [RHS<=3]` | #12181, #12448, #12586, #12587 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=MATERIAL, soglia 3 | #12184 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=3]` | #12266, #12455 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12187 `MATERIAL <- (ERECTED<=6, ID<=1, LENGTH<=110, REL-L<=0) [RHS<=3]` | #12393, #12562 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12336 `MATERIAL <- (ERECTED<=13, LANES<=1.5, LENGTH<=40, SPAN<=5) [RHS<=3]` | #12196, #12256, #12319, #12322, #12337, #12573, #12574 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #12199 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=3]` | #12240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12211 `MATERIAL <- (ERECTED<=7, ID<=1, LENGTH<=150, LOCATION<=7) [RHS<=3]` | #12425, #12430, #12550 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12235 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=140) [RHS<=3]` | #12217, #12236, #12257, #12335, #12338, #12462, #12566, #12568, #12571, #12572 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12274 `MATERIAL <- (LENGTH<=130, LOCATION<=7, PURPOSE<=6, REL-L<=0, SPAN<=5) [RHS<=3]` | #12218, #12300, #12323, #12472, #12498, #12543 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12343 `MATERIAL <- (ID<=1, LENGTH<=40, LOCATION<=8, SPAN<=5) [RHS<=3]` | #12222, #12225, #12249, #12261, #12301, #12352, #12366, #12369, #12376, #12454, #12528, #12561 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12414 `MATERIAL <- (ERECTED<=12, LENGTH<=150, REL-L<=0, RIVER<=11, TYPE<=7) [RHS<=3]` | #12230, #12492, #12518, #12525 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12441 `MATERIAL <- (ERECTED<=6, LENGTH<=150, REL-L<=0, RIVER<=11) [RHS<=3]` | #12231, #12436, #12535, #12581 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12242 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=14, PURPOSE<=6) [RHS<=3]` | #12243 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12548 `MATERIAL <- (ID<=1, LENGTH<=150, LOCATION<=7, REL-L<=1, SPAN<=5) [RHS<=3]` | #12246, #12363 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12295 `MATERIAL <- (ERECTED<=6, LENGTH<=50, REL-L<=0) [RHS<=3]` | #12251, #12289, #12330, #12359, #12400, #12442, #12445, #12446, #12544 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12539 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=7, REL-L<=0, SPAN<=5) [RHS<=3]` | #12258 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12509 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=150, RIVER<=11) [RHS<=3]` | #12267, #12346, #12390, #12463, #12520, #12545, #12567, #12589 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12268 `MATERIAL <- (LANES<=1.5, LENGTH<=140, LOCATION<=11, PURPOSE<=6, REL-L<=0) [RHS<=3]` | #12270, #12299, #12314, #12417, #12432, #12433, #12457, #12465, #12480, #12481, #12482, #12488, #12500, #12532 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 3 | #12294 `MATERIAL <- (ERECTED<=4, LENGTH<=110, REL-L<=0) [RHS<=3]` | #12275, #12287, #12331, #12413, #12415, #12435, #12443, #12501, #12505, #12602 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 3 | #12600 `MATERIAL <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, TYPE<=7) [RHS<=3]` | #12283, #12285, #12531 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12310 `MATERIAL <- (LENGTH<=20, LOCATION<=2, PURPOSE<=7, T-OR-D<=15, TYPE<=6) [RHS<=3]` | #12311, #12473 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12324 `MATERIAL <- (LENGTH<=130, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=3]` | #12315, #12447, #12456, #12578 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #12508 `MATERIAL <- (ERECTED<=7, LANES<=1.5, LENGTH<=80, RIVER<=11) [RHS<=3]` | #12325, #12516, #12564 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12374 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, SPAN<=5) [RHS<=3]` | #12471, #12597 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12444 `MATERIAL <- (ERECTED<=15, LENGTH<=20, REL-L<=15, RIVER<=11) [RHS<=3]` | #12379, #12381, #12576 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12483 `MATERIAL <- (ERECTED<=13, ID<=1, LENGTH<=30) [RHS<=3]` | #12385, #12409, #12427, #12474, #12484, #12522, #12529, #12549 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 3 | #12416 `MATERIAL <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=150) [RHS<=3]` | #12386, #12437, #12551 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12485 `MATERIAL <- (ERECTED<=15, ID<=2, LOCATION<=1, PURPOSE<=6) [RHS<=3]` | #12434, #12583 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12440 `MATERIAL <- (CLEAR-G<=15, ERECTED<=13, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #12512 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12496 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=150, LOCATION<=7, REL-L<=15) [RHS<=3]` | #12556 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12671 `MATERIAL <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=5) [RHS<=0]` | #12603, #12804, #13074, #13161 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #12684 `MATERIAL <- (ERECTED<=13, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #12604, #12606, #12612, #12613, #12629, #12631, #12634, #12636, #12640, #12643, #12669, #12708, #12736, #12737, #12784, #12831, #12888, #12925, #12961, #12971, #12973, #12974, #13002, #13039, #13045, #13046, #13118, #13200, #13201, #13215, #13218, #13219, #13226, #13247, #13251, #13362 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #12609 `MATERIAL <- (ID<=1, LENGTH<=110, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #12723, #12798, #12835, #12853, #12902, #12933, #12963, #12964, #13014, #13023, #13031, #13157, #13158, #13186, #13196, #13197, #13214, #13222, #13223, #13256, #13257, #13268, #13278, #13394, #13454 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12615 `MATERIAL <- (LENGTH<=150, LOCATION<=0, TYPE<=3) [RHS<=0]` | #12618, #12728, #13162, #13208, #13209, #13301 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12616 `MATERIAL <- (LENGTH<=40, LOCATION<=1, TYPE<=4) [RHS<=0]` | #12630, #12632, #12635, #12638, #12641, #12644, #12650, #12679, #12705, #12720, #12752, #12753, #12771, #12825, #12847, #12882, #12901, #13038, #13109, #13206, #13314, #13323, #13419, #13483 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13032 `MATERIAL <- (ID<=1, LENGTH<=80, LOCATION<=7, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #12619, #12620, #12654, #12667, #12696, #12852, #12921, #12983, #13015, #13260, #13376 | condizione ridondante × 11 |
| RHS=MATERIAL, soglia 0 | #13163 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=1, TYPE<=5) [RHS<=0]` | #12622, #12623, #12661, #12749, #12765, #12777, #12828, #12894, #13026, #13279, #13374 | condizione ridondante × 11 |
| RHS=MATERIAL, soglia 0 | #12657 `MATERIAL <- (ERECTED<=15, ID<=1, LENGTH<=110, LOCATION<=10, TYPE<=5) [RHS<=0]` | #12627, #12628, #13198, #13199, #13393 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #12649 `MATERIAL <- (ERECTED<=5, LENGTH<=30, PURPOSE<=7, RIVER<=11) [RHS<=0]` | #12633, #12639, #12642, #12703, #12767, #12800, #12802, #12803, #12860, #12905, #12908, #12911, #12914, #12992, #13089, #13093, #13441 | a parità di distanza, si tiene la prima nell'ordine del file × 11; condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #12862 `MATERIAL <- (ERECTED<=6, LANES<=0.9, LENGTH<=150, LOCATION<=15) [RHS<=0]` | #12637, #12700, #12782, #12808, #12912, #13091, #13259, #13261, #13357, #13382, #13443, #13452 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #13060 `MATERIAL <- (ERECTED<=3, LENGTH<=10, REL-L<=15) [RHS<=0]` | #12645, #12647, #12663, #12664, #12665, #12687, #12714, #12716, #12776, #12813, #12841, #12867, #12897, #12904, #12928, #12952, #13090, #13300, #13401, #13464 | condizione ridondante × 20 |
| RHS=MATERIAL, soglia 0 | #12646 `MATERIAL <- (ERECTED<=6, LENGTH<=110, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #12746, #12783, #12812, #13123, #13461 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12930 `MATERIAL <- (ERECTED<=5, LENGTH<=30, REL-L<=15, SPAN<=5) [RHS<=0]` | #12648, #12756, #12768, #12793, #12805, #12839, #12941, #12944, #13127, #13254, #13462 | condizione ridondante × 5; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12673 `MATERIAL <- (ERECTED<=2, LOCATION<=4, REL-L<=0, SPAN<=3) [RHS<=0]` | #12651, #12652, #12685, #12709, #12781, #12786, #12849, #12890, #12959, #13004, #13040, #13117, #13179, #13217, #13360, #13409 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #13061 `MATERIAL <- (ERECTED<=3, LENGTH<=110, REL-L<=0) [RHS<=0]` | #12653, #12683, #12707, #12721, #12759, #12766, #12791, #12843, #12889, #12958, #12976, #13035, #13143, #13216, #13359 | condizione ridondante × 15 |
| RHS=MATERIAL, soglia 0 | #12713 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #12655, #12774, #12868 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #12682 `MATERIAL <- (ERECTED<=13, LENGTH<=30, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #12656, #12706, #12780, #12848, #12859, #12910, #12960, #13006, #13113, #13243, #13363 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12659 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=4, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #12747, #12837, #13073 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12660 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, LOCATION<=13, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #12748, #12838, #12997, #13371 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12770 `MATERIAL <- (ERECTED<=7, LANES<=0.9, LENGTH<=150, REL-L<=1) [RHS<=0]` | #12662, #12840, #12900, #12996, #12998, #13159, #13204, #13392 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 0 | #12672 `MATERIAL <- (ERECTED<=1, LOCATION<=7, REL-L<=0, SPAN<=5) [RHS<=0]` | #13189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13001 `MATERIAL <- (ERECTED<=5, LENGTH<=30, RIVER<=11, TYPE<=5) [RHS<=0]` | #12677, #12695, #12727, #12761, #12814, #12870, #12954, #12967, #13037, #13077, #13119, #13236, #13344 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12678 `MATERIAL <- (LENGTH<=20, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=0]` | #12718, #12743, #12891, #13102, #13151, #13153, #13340 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13048 `MATERIAL <- (LENGTH<=50, LOCATION<=15, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #12680, #13235, #13304, #13428 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12681 `MATERIAL <- (ERECTED<=7, LENGTH<=20, PURPOSE<=7, REL-L<=15) [RHS<=0]` | #12688, #12769, #12796, #12854, #12875, #12917, #12942, #13100, #13178, #13286, #13290, #13310, #13459 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #12686 `MATERIAL <- (ERECTED<=5, LENGTH<=30, PURPOSE<=7, REL-L<=15) [RHS<=0]` | #12778, #12806, #13042, #13184, #13381, #13463 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12694 `MATERIAL <- (ERECTED<=7, ID<=1, LENGTH<=30, PURPOSE<=7, REL-L<=1) [RHS<=0]` | #12984, #13238 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12719 `MATERIAL <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #12697, #12744, #12745, #12750, #12751, #12763, #12816, #12842, #12873, #12947, #12948, #12949, #13024, #13070, #13103, #13104, #13106, #13107, #13280, #13345, #13386 | condizione ridondante × 21 |
| RHS=MATERIAL, soglia 0 | #12698 `MATERIAL <- (ID<=1, LANES<=1.5, LENGTH<=150, REL-L<=0, TYPE<=3) [RHS<=0]` | #13402 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12699 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #12730, #12740, #12764, #12827, #12885, #12886, #13012, #13013, #13018, #13069, #13227, #13341, #13369 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12731 `MATERIAL <- (LENGTH<=40, LOCATION<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #12701, #12762, #12815, #12872, #12955, #13051, #13085, #13125, #13234, #13336 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 0 | #12820 `MATERIAL <- (ERECTED<=3, LENGTH<=10, LOCATION<=15) [RHS<=0]` | #12715, #12735, #12779, #12855, #12866, #12899, #12907, #12932, #12962, #13081, #13167, #13168, #13262, #13267, #13292, #13397, #13425, #13447, #13449 | condizione ridondante × 19 |
| RHS=MATERIAL, soglia 0 | #12724 `MATERIAL <- (ID<=1, LENGTH<=150, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=0]` | #12799, #12836, #12896, #12991, #13021, #13156, #13244 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #13003 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=14, TYPE<=5) [RHS<=0]` | #12738, #12807, #12869, #13472 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #12929 `MATERIAL <- (ERECTED<=6, LENGTH<=110, REL-L<=0, SPAN<=5) [RHS<=0]` | #12739, #12757, #12811, #12829, #12977, #12994, #13066, #13224, #13337 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 0 | #12741 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #12809, #12999, #13355 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #12742 `MATERIAL <- (CLEAR-G<=15, LENGTH<=30, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #12810, #13075 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #13229 `MATERIAL <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=3, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #12758 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13457 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=7, REL-L<=0, SPAN<=5) [RHS<=0]` | #12760, #12788 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #12830 `MATERIAL <- (ERECTED<=15, LOCATION<=1, PURPOSE<=6, TYPE<=7) [RHS<=0]` | #12789, #12790, #12950, #13339, #13466 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #12794 `MATERIAL <- (CLEAR-G<=15, ERECTED<=0, LENGTH<=150) [RHS<=0]` | #13063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12795 `MATERIAL <- (CLEAR-G<=15, ERECTED<=1, LENGTH<=110) [RHS<=0]` | #13331 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12987 `MATERIAL <- (ERECTED<=2, LANES<=1.5, LENGTH<=80) [RHS<=0]` | #12817, #12892, #13358, #13417 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #12893 `MATERIAL <- (ERECTED<=10, LENGTH<=110, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #12818, #13263 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #12819 `MATERIAL <- (ERECTED<=3, LENGTH<=80, LOCATION<=7) [RHS<=0]` | #12833, #12861, #12906, #12909, #12913, #13088, #13092, #13385 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12824 `MATERIAL <- (ERECTED<=1, LENGTH<=110, LOCATION<=15) [RHS<=0]` | #12986 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12832 `MATERIAL <- (ERECTED<=13, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #12863, #12879, #12903, #12915, #12934, #13007, #13071, #13086, #13132, #13154, #13160, #13258, #13266, #13274, #13276, #13291, #13307, #13396, #13398, #13433, #13469 | condizione ridondante × 21 |
| RHS=MATERIAL, soglia 0 | #12846 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, REL-L<=0, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=0]` | #13068, #13338 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #13041 `MATERIAL <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=20, LOCATION<=15, SPAN<=5) [RHS<=0]` | #12857, #13405 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13415 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=130, TYPE<=5) [RHS<=0]` | #12880, #13072, #13170, #13416, #13475 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=MATERIAL, soglia 0 | #12919 `MATERIAL <- (LANES<=1.5, LENGTH<=40, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=0]` | #12995, #13067, #13230, #13342 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #12920 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #13064, #13378, #13438, #13481 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #12923 `MATERIAL <- (CLEAR-G<=15, LENGTH<=130, PURPOSE<=6, RIVER<=11, TYPE<=5) [RHS<=0]` | #13432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13187 `MATERIAL <- (ERECTED<=15, LOCATION<=1, PURPOSE<=6, SPAN<=15) [RHS<=0]` | #12924 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12937 `MATERIAL <- (ERECTED<=3, ID<=1, LENGTH<=150, LOCATION<=7) [RHS<=0]` | #12939, #13008, #13087, #13098, #13194, #13195, #13253, #13255, #13306, #13350, #13353, #13383, #13399, #13440, #13468 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #12943 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=150, TYPE<=5) [RHS<=0]` | #12946, #12965, #13052, #13136, #13221, #13233, #13287, #13305, #13335 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13332 `MATERIAL <- (ERECTED<=5, LENGTH<=30, TYPE<=5) [RHS<=0]` | #12945, #12953, #13050, #13141, #13467 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #12985 `MATERIAL <- (ERECTED<=2, LANES<=0.9, LENGTH<=150) [RHS<=0]` | #12956, #12957, #13043, #13272, #13372 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #13122 `MATERIAL <- (ERECTED<=2, LANES<=1.5, LENGTH<=150, SPAN<=5) [RHS<=0]` | #12968, #12969, #12970 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #13413 `MATERIAL <- (LANES<=0.9, LENGTH<=80, LOCATION<=1, REL-L<=0) [RHS<=0]` | #12972, #12975, #12993, #13017, #13047, #13082, #13105, #13245, #13248, #13249, #13250, #13252, #13284, #13343, #13379, #13380, #13390, #13407, #13408 | condizione ridondante × 19 |
| RHS=MATERIAL, soglia 0 | #13058 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #12978, #12980, #13011, #13228, #13455 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #12979 `MATERIAL <- (LENGTH<=20, LOCATION<=2, PURPOSE<=6, SPAN<=5, T-OR-D<=15, TYPE<=7) [RHS<=0]` | #12981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13116 `MATERIAL <- (ERECTED<=13, LENGTH<=70, REL-L<=0, TYPE<=5) [RHS<=0]` | #12990, #13036, #13144, #13281, #13347 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #13296 `MATERIAL <- (CLEAR-G<=15, ERECTED<=2, LANES<=1.5, LENGTH<=150) [RHS<=0]` | #13010, #13456 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #13028 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #13458 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13182 `MATERIAL <- (ERECTED<=4, LENGTH<=110, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #13049, #13056, #13065, #13126, #13131, #13313, #13470 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #13180 `MATERIAL <- (ERECTED<=10, LENGTH<=110, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #13053, #13055, #13057, #13128, #13129, #13302, #13429 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #13062 `MATERIAL <- (ERECTED<=6, LENGTH<=0, REL-L<=15) [RHS<=0]` | #13327, #13329, #13333 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #13453 `MATERIAL <- (ERECTED<=2, LANES<=1.5, LENGTH<=150, PURPOSE<=7) [RHS<=0]` | #13083 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13232 `MATERIAL <- (ERECTED<=13, LANES<=1.5, LENGTH<=150, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #13084, #13334 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #13265 `MATERIAL <- (ERECTED<=3, LENGTH<=150, REL-L<=0, RIVER<=11) [RHS<=0]` | #13110, #13418 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #13124 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #13111, #13246, #13315, #13324, #13325, #13346, #13471 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #13275 `MATERIAL <- (CLEAR-G<=15, ERECTED<=4, LENGTH<=110, PURPOSE<=6) [RHS<=0]` | #13112, #13351, #13460 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13120 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=130, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #13121, #13473, #13474 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13181 `MATERIAL <- (ERECTED<=15, LENGTH<=70, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #13130, #13142, #13145, #13183, #13303, #13477 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #13134 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #13273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13139 `MATERIAL <- (ERECTED<=3, LENGTH<=30, RIVER<=11) [RHS<=0]` | #13328, #13384, #13442 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13149 `MATERIAL <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=0]` | #13150, #13173, #13192, #13431 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13190 `MATERIAL <- (ERECTED<=2, LOCATION<=4, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #13174 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13185 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #13391 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13188 `MATERIAL <- (ERECTED<=15, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #13389 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13203 `MATERIAL <- (ERECTED<=3, LENGTH<=150, LOCATION<=1, REL-L<=0) [RHS<=0]` | #13225, #13349, #13482 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13205 `MATERIAL <- (LENGTH<=40, LOCATION<=1, PURPOSE<=7, TYPE<=4) [RHS<=0]` | #13264, #13373 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13237 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, PURPOSE<=6, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=0]` | #13282, #13465 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13242 `MATERIAL <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=20, REL-L<=15, SPAN<=5) [RHS<=0]` | #13270 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13317 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0, TYPE<=7) [RHS<=0]` | #13271, #13361, #13437 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #13387 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, PURPOSE<=6, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=0]` | #13388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13522 `SPAN <- (ERECTED<=3, LOCATION<=2, REL-L<=0, TYPE<=4) [RHS<=6]` | #13487, #13502, #13523, #13548, #13554, #13556, #13575, #13597, #13601, #13625, #13626, #13632, #13649, #13664, #13697 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13514 `SPAN <- (LENGTH<=140, LOCATION<=3, REL-L<=0) [RHS<=6]` | #13488, #13492, #13513, #13572 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=SPAN, soglia 6 | #13489 `SPAN <- (CLEAR-G<=15, LANES<=0.9, LOCATION<=0, T-OR-D<=15, TYPE<=7) [RHS<=6]` | #13503, #13565, #13678 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13490 `SPAN <- (ERECTED<=15, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=15) [RHS<=6]` | #13541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13491 `SPAN <- (ID<=1, LANES<=1.5, LOCATION<=3, MATERIAL<=2, PURPOSE<=6, REL-L<=15, RIVER<=11) [RHS<=6]` | #13606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13515 `SPAN <- (LENGTH<=40, LOCATION<=15, REL-L<=0) [RHS<=6]` | #13493, #13569 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13521 `SPAN <- (ERECTED<=1, LOCATION<=4, REL-L<=0, TYPE<=4) [RHS<=6]` | #13494, #13495, #13496, #13506, #13549, #13618, #13619, #13620, #13621, #13622, #13641, #13654, #13663 | condizione ridondante × 13 |
| RHS=SPAN, soglia 6 | #13501 `SPAN <- (ID<=1, LENGTH<=150, PURPOSE<=6, TYPE<=7) [RHS<=6]` | #13557 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13714 `SPAN <- (LENGTH<=40, LOCATION<=15, PURPOSE<=6) [RHS<=6]` | #13505, #13559 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13546 `SPAN <- (ERECTED<=1, LOCATION<=5, PURPOSE<=3, REL-L<=0, RIVER<=13) [RHS<=6]` | #13507, #13539, #13555, #13561, #13562, #13574, #13580, #13599, #13602, #13608, #13624, #13651, #13666 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=SPAN, soglia 6 | #13587 `SPAN <- (ERECTED<=1, LANES<=1.5, LOCATION<=4, T-OR-D<=15) [RHS<=6]` | #13508, #13576, #13577, #13578, #13588, #13658, #13659, #13661, #13674, #13692, #13694 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #13509 `SPAN <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #13529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13536 `SPAN <- (ERECTED<=3, ID<=1, LANES<=1.5, PURPOSE<=6, REL-L<=1, RIVER<=11) [RHS<=6]` | #13510, #13537 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13512 `SPAN <- (ERECTED<=15, LENGTH<=80, RIVER<=13) [RHS<=6]` | #13584 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13544 `SPAN <- (ERECTED<=0, RIVER<=11) [RHS<=6]` | #13516, #13646 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13517 `SPAN <- (ERECTED<=1, LANES<=1.5, LOCATION<=5, PURPOSE<=6, T-OR-D<=15) [RHS<=6]` | #13518, #13527, #13528, #13550, #13585, #13590, #13593, #13604, #13648, #13681, #13682, #13683, #13684 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 6 |
| RHS=SPAN, soglia 6 | #13526 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=7, PURPOSE<=6, RIVER<=11, T-OR-D<=15) [RHS<=6]` | #13591, #13592 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #13530 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=11) [RHS<=6]` | #13718 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13531 `SPAN <- (ERECTED<=3, LENGTH<=150, PURPOSE<=6, RIVER<=13) [RHS<=6]` | #13645 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13547 `SPAN <- (ERECTED<=3, LOCATION<=7, PURPOSE<=3, REL-L<=0, RIVER<=11) [RHS<=6]` | #13538 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13542 `SPAN <- (ID<=1, LANES<=1.5, LOCATION<=3, MATERIAL<=4, PURPOSE<=6, RIVER<=11, T-OR-D<=15, TYPE<=7) [RHS<=6]` | #13637 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13638 `SPAN <- (LANES<=0.9, LOCATION<=0, MATERIAL<=2, T-OR-D<=15) [RHS<=6]` | #13545 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13724 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=3, REL-L<=15, TYPE<=5) [RHS<=6]` | #13551, #13563, #13603, #13669, #13675, #13676 | condizione ridondante × 6 |
| RHS=SPAN, soglia 6 | #13552 `SPAN <- (CLEAR-G<=15, LOCATION<=0, PURPOSE<=7, T-OR-D<=15, TYPE<=4) [RHS<=6]` | #13611 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13553 `SPAN <- (CLEAR-G<=15, LOCATION<=0, PURPOSE<=5, T-OR-D<=15, TYPE<=7) [RHS<=6]` | #13610 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13715 `SPAN <- (LENGTH<=150, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #13558, #13595 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13560 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #13644 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13711 `SPAN <- (ERECTED<=13, LENGTH<=80, PURPOSE<=6) [RHS<=6]` | #13567 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13650 `SPAN <- (ERECTED<=2, LOCATION<=4, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=6]` | #13570, #13581, #13583, #13598, #13600, #13633, #13653, #13665, #13668 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13571 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=15) [RHS<=6]` | #13695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13671 `SPAN <- (CLEAR-G<=15, ERECTED<=1, LOCATION<=5, PURPOSE<=3, REL-L<=0, T-OR-D<=15) [RHS<=6]` | #13607, #13639 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13628 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=6]` | #13609, #13677, #13719 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #13613 `SPAN <- (LENGTH<=140, LOCATION<=1) [RHS<=6]` | #13717 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13629 `SPAN <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=15) [RHS<=6]` | #13635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13655 `SPAN <- (ID<=1, LENGTH<=90, T-OR-D<=15, TYPE<=7) [RHS<=6]` | #13687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13693 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=3, REL-L<=1) [RHS<=6]` | #13657, #13660, #13673, #13701 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #13670 `SPAN <- (LENGTH<=140, LOCATION<=2, RIVER<=13) [RHS<=6]` | #13707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13713 `SPAN <- (ERECTED<=3, LENGTH<=150, PURPOSE<=6) [RHS<=6]` | #13672 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13680 `SPAN <- (LANES<=0.9, LOCATION<=0, MATERIAL<=4, T-OR-D<=15, TYPE<=7) [RHS<=6]` | #13696 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13702 `SPAN <- (ERECTED<=15, LENGTH<=80, REL-L<=1, TYPE<=7) [RHS<=6]` | #13703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 4 | #13728 `SPAN <- (ERECTED<=0, ID<=1, LENGTH<=150) [RHS<=4]` | #13726 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #13734 `SPAN <- (ERECTED<=13, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=15) [RHS<=0]` | #13853, #13997 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #13811 `SPAN <- (ERECTED<=0, ID<=1, LANES<=1.5, LOCATION<=8) [RHS<=0]` | #13738, #13745, #13751, #13755, #13772, #13779, #13796, #13801, #13856, #13864, #13884, #13891, #13927, #13939, #13956, #13958, #13979, #14002, #14004, #14037, #14041, #14076, #14088, #14090, #14136, #14164, #14195 | condizione ridondante × 27 |
| RHS=SPAN, soglia 0 | #13789 `SPAN <- (ERECTED<=0, LOCATION<=4, T-OR-D<=15, TYPE<=4) [RHS<=0]` | #13739, #13740, #13746, #13753, #13760, #13773, #13780, #13800, #13802, #13807, #13819, #13855, #13862, #13873, #13890, #13925, #13926, #13928, #13937, #13940, #13953, #13957, #13963, #13985, #13986, #14003, #14005, #14008, #14027, #14038, #14042, #14043, #14075, #14077, #14078, #14083, #14084, #14089, #14111, #14123, #14126, #14128, #14153, #14165, #14170, #14202 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=SPAN, soglia 0 | #13784 `SPAN <- (CLEAR-G<=15, ID<=1, LENGTH<=150, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #13742, #13749, #13785, #13786, #13787, #13788, #13893, #13897, #13905, #13906, #13909, #14029, #14105, #14139, #14140, #14151, #14171, #14172, #14178 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=SPAN, soglia 0 | #13964 `SPAN <- (ERECTED<=0, LANES<=0.9, LOCATION<=2) [RHS<=0]` | #13747, #13748, #13771, #13814, #13858, #13921, #13978, #13987, #14021, #14114, #14130, #14181, #14183 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #13750 `SPAN <- (ID<=1, LANES<=1.5, LOCATION<=1, PURPOSE<=6, REL-L<=15, TYPE<=6) [RHS<=0]` | #14063, #14086 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #13781 `SPAN <- (ERECTED<=2, ID<=1, LANES<=1.5, LENGTH<=150) [RHS<=0]` | #13757, #13805, #13887, #13917, #13998, #14179 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #13883 `SPAN <- (ID<=1, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #13764, #13919, #13920, #14017, #14109, #14133, #14174, #14177 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=SPAN, soglia 0 | #13768 `SPAN <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=0]` | #13795, #13810, #13908, #14098, #14122 | condizione ridondante × 5 |
| RHS=SPAN, soglia 0 | #13776 `SPAN <- (ERECTED<=13, LENGTH<=0, PURPOSE<=7, RIVER<=11) [RHS<=0]` | #14016 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #13952 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=0, TYPE<=7) [RHS<=0]` | #13809, #13903 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #14192 `SPAN <- (ID<=1, LOCATION<=0, PURPOSE<=7, TYPE<=4) [RHS<=0]` | #13840, #13904, #14193, #14194 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #14094 `SPAN <- (ERECTED<=1, LANES<=1.5, LENGTH<=120) [RHS<=0]` | #13851, #13962, #13968, #14056, #14057, #14067, #14069, #14070, #14095, #14120, #14160 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #13961 `SPAN <- (CLEAR-G<=15, ERECTED<=0, LANES<=1.5, LOCATION<=7, TYPE<=4) [RHS<=0]` | #13857, #13872, #13885, #13914, #13973, #14034, #14036, #14039, #14040, #14073, #14074, #14079, #14135, #14155, #14157, #14197, #14203 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #14149 `SPAN <- (ERECTED<=0, LOCATION<=1) [RHS<=0]` | #13866, #13938, #14035, #14099, #14137 | condizione ridondante × 5 |
| RHS=SPAN, soglia 0 | #13881 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=4) [RHS<=0]` | #13874, #13875, #13900, #14044, #14060, #14080, #14092, #14100, #14131, #14154, #14156, #14196, #14198 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #13924 `SPAN <- (ID<=1, LANES<=1.5, LOCATION<=1, MATERIAL<=2, PURPOSE<=6, T-OR-D<=15) [RHS<=0]` | #14091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #13989 `SPAN <- (CLEAR-G<=15, ID<=1, LENGTH<=0, LOCATION<=15) [RHS<=0]` | #13980, #14138, #14144 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #13993 `SPAN <- (ERECTED<=13, LENGTH<=0, TYPE<=5) [RHS<=0]` | #14058, #14096, #14097, #14161 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #14115 `SPAN <- (ERECTED<=0, ID<=1, LANES<=1.5, LOCATION<=15, T-OR-D<=15) [RHS<=0]` | #14129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14205 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #14435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14206 `REL-L <- (CLEAR-G<=15, LENGTH<=10, RIVER<=11) [RHS<=2]` | #14226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14436 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #14207, #14334 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14209 `REL-L <- (LENGTH<=150, LOCATION<=14, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #14208, #14210 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14211 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14212 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14244 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14214 `REL-L <- (ID<=1, LENGTH<=70, RIVER<=11, SPAN<=5) [RHS<=2]` | #14562, #14563 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14350 `REL-L <- (ID<=1, LENGTH<=150, TYPE<=4) [RHS<=2]` | #14217 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14218 `REL-L <- (ID<=1, LENGTH<=30, RIVER<=11) [RHS<=2]` | #14270, #14351 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14219 `REL-L <- (LENGTH<=0, LOCATION<=15, TYPE<=7) [RHS<=2]` | #14352 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14220 `REL-L <- (LENGTH<=30, LOCATION<=15, TYPE<=5) [RHS<=2]` | #14353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14221 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #14289, #14565 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14223 `REL-L <- (LANES<=1.5, LENGTH<=40, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #14306, #14463 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14227 `REL-L <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=4) [RHS<=2]` | #14224, #14419, #14420, #14441, #14545, #14546 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #14225 `REL-L <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=12) [RHS<=2]` | #14416, #14495 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14228 `REL-L <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=70, RIVER<=11) [RHS<=2]` | #14271, #14359 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14229 `REL-L <- (ERECTED<=7, LENGTH<=70, RIVER<=11) [RHS<=2]` | #14375, #14378, #14400 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14230 `REL-L <- (ERECTED<=15, LENGTH<=0, RIVER<=11) [RHS<=2]` | #14349, #14376, #14390, #14422, #14561 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14231 `REL-L <- (ERECTED<=5, LENGTH<=150, RIVER<=11) [RHS<=2]` | #14377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14232 `REL-L <- (ID<=2, LENGTH<=40, RIVER<=11, SPAN<=5, TYPE<=7) [RHS<=2]` | #14235, #14303, #14476 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #14239 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14236, #14266, #14321 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14340 `REL-L <- (LENGTH<=110, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #14240 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14438 `REL-L <- (LENGTH<=10, LOCATION<=15, MATERIAL<=4) [RHS<=2]` | #14241, #14288, #14452, #14478 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14243 `REL-L <- (ERECTED<=15, LENGTH<=70, PURPOSE<=7, RIVER<=11) [RHS<=2]` | #14401, #14442 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14245 `REL-L <- (LANES<=1.5, LENGTH<=70, LOCATION<=15, MATERIAL<=4, PURPOSE<=6) [RHS<=2]` | #14494 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14247 `REL-L <- (CLEAR-G<=15, ID<=2, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #14407 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14249 `REL-L <- (LENGTH<=10, MATERIAL<=4, SPAN<=5, TYPE<=7) [RHS<=2]` | #14302, #14531 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14533 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=13, SPAN<=15) [RHS<=2]` | #14251, #14517 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14253 `REL-L <- (LANES<=1.5, LENGTH<=70, MATERIAL<=4, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #14391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14483 `REL-L <- (ERECTED<=14, LOCATION<=11, MATERIAL<=4, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14256 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14258 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=13, MATERIAL<=2, SPAN<=15) [RHS<=2]` | #14406 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14261 `REL-L <- (ERECTED<=14, LOCATION<=3, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14259, #14283, #14477 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #14263 `REL-L <- (LENGTH<=20, PURPOSE<=7, RIVER<=11, T-OR-D<=15, TYPE<=7) [RHS<=2]` | #14281, #14329, #14529 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #14264 `REL-L <- (LENGTH<=30, PURPOSE<=7, RIVER<=11, T-OR-D<=15, TYPE<=6) [RHS<=2]` | #14282, #14330, #14530 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #14265 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, PURPOSE<=6, RIVER<=11) [RHS<=2]` | #14480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14268 `REL-L <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #14392 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14269 `REL-L <- (ERECTED<=15, LANES<=1.5, LENGTH<=70, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #14273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14292 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=11, SPAN<=15) [RHS<=2]` | #14272, #14297, #14356 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14274 `REL-L <- (ERECTED<=15, LENGTH<=20, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #14300 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14275 `REL-L <- (ERECTED<=4, LENGTH<=150, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14295, #14465 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14276 `REL-L <- (LENGTH<=10, MATERIAL<=2, SPAN<=5) [RHS<=2]` | #14309, #14323 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14455 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #14277 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14278 `REL-L <- (ERECTED<=2, LOCATION<=15, PURPOSE<=6, SPAN<=15) [RHS<=2]` | #14552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14279 `REL-L <- (ID<=1, LANES<=1.5, LOCATION<=10, SPAN<=15, TYPE<=4) [RHS<=2]` | #14315 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14560 `REL-L <- (LENGTH<=30, LOCATION<=12, PURPOSE<=6) [RHS<=2]` | #14280, #14290, #14348, #14449, #14453, #14496, #14504, #14525, #14528 | condizione ridondante × 9 |
| RHS=REL-L, soglia 2 | #14285 `REL-L <- (LENGTH<=70, MATERIAL<=4, RIVER<=11, TYPE<=5) [RHS<=2]` | #14286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14287 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14398 `REL-L <- (ID<=1, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #14291, #14423 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14293 `REL-L <- (CLEAR-G<=15, ERECTED<=6, ID<=1, LOCATION<=12, T-OR-D<=15) [RHS<=2]` | #14491 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14519 `REL-L <- (ERECTED<=0, LOCATION<=4) [RHS<=2]` | #14296 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14299 `REL-L <- (ERECTED<=15, LANES<=1.5, LENGTH<=70, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14466, #14474 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14304 `REL-L <- (LENGTH<=30, LOCATION<=12, SPAN<=5, TYPE<=7) [RHS<=2]` | #14374, #14412 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14305 `REL-L <- (LENGTH<=10, LOCATION<=15, SPAN<=5, TYPE<=7) [RHS<=2]` | #14402, #14408 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14501 `REL-L <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #14308, #14387, #14497 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14515 `REL-L <- (CLEAR-G<=15, ID<=2, LENGTH<=70, RIVER<=11) [RHS<=2]` | #14314, #14403 | sbilanciata × 2 |
| RHS=REL-L, soglia 2 | #14429 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14316, #14318 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14319 `REL-L <- (LANES<=1.5, LENGTH<=60, LOCATION<=15, MATERIAL<=4) [RHS<=2]` | #14320, #14508 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #14524 `REL-L <- (LENGTH<=70, LOCATION<=13, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=2]` | #14322, #14469 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14328 `REL-L <- (ERECTED<=15, LENGTH<=70, RIVER<=11, SPAN<=5) [RHS<=2]` | #14538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14437 `REL-L <- (LENGTH<=30, LOCATION<=12, MATERIAL<=4) [RHS<=2]` | #14332, #14373 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14439 `REL-L <- (LENGTH<=70, LOCATION<=4, MATERIAL<=4) [RHS<=2]` | #14335 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14336 `REL-L <- (ERECTED<=5, LENGTH<=150, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14433 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14430 `REL-L <- (LANES<=1.5, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14337 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14338 `REL-L <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, T-OR-D<=15) [RHS<=2]` | #14521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14339 `REL-L <- (LENGTH<=20, MATERIAL<=2, PURPOSE<=7, T-OR-D<=15) [RHS<=2]` | #14522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14341 `REL-L <- (ID<=1, LANES<=1.5, LOCATION<=4, MATERIAL<=4, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14347 `REL-L <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=150, LOCATION<=13) [RHS<=2]` | #14551 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14360 `REL-L <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=70, LOCATION<=6) [RHS<=2]` | #14451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14432 `REL-L <- (ERECTED<=15, RIVER<=11, SPAN<=15, TYPE<=4) [RHS<=2]` | #14362 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14363 `REL-L <- (ERECTED<=13, ID<=1, LENGTH<=110, RIVER<=11) [RHS<=2]` | #14459 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14364 `REL-L <- (ERECTED<=7, ID<=1, LENGTH<=150, RIVER<=11) [RHS<=2]` | #14512, #14523 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14555 `REL-L <- (ID<=1, LENGTH<=30, LOCATION<=15) [RHS<=2]` | #14365 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14367 `REL-L <- (LANES<=1.5, LOCATION<=11, MATERIAL<=4, PURPOSE<=6, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14500 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14368 `REL-L <- (ERECTED<=15, LENGTH<=60, LOCATION<=15, MATERIAL<=4) [RHS<=2]` | #14369, #14393 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14381 `REL-L <- (ERECTED<=4, LENGTH<=150, LOCATION<=13) [RHS<=2]` | #14370 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14379 `REL-L <- (ERECTED<=4, LENGTH<=60, LOCATION<=15) [RHS<=2]` | #14424, #14543 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14383 `REL-L <- (ERECTED<=15, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #14537 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14388 `REL-L <- (LANES<=1.5, LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14473 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14395 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=11, SPAN<=15) [RHS<=2]` | #14550 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14396 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=15, PURPOSE<=6, SPAN<=15) [RHS<=2]` | #14499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14397 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6) [RHS<=2]` | #14426 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14399 `REL-L <- (CLEAR-G<=15, LANES<=1.5, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14405 `REL-L <- (LANES<=0.9, LENGTH<=30, RIVER<=11, TYPE<=7) [RHS<=2]` | #14564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14502 `REL-L <- (LENGTH<=70, LOCATION<=13, MATERIAL<=4, SPAN<=5, T-OR-D<=15) [RHS<=2]` | #14413 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14445 `REL-L <- (LANES<=1.5, LENGTH<=40, RIVER<=11, SPAN<=5, TYPE<=7) [RHS<=2]` | #14414, #14503 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14418 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=110, LOCATION<=13) [RHS<=2]` | #14516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14421 `REL-L <- (ERECTED<=7, LENGTH<=20, TYPE<=7) [RHS<=2]` | #14456, #14460 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14427 `REL-L <- (CLEAR-G<=15, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #14514 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14431 `REL-L <- (ERECTED<=11, LENGTH<=70, MATERIAL<=4, PURPOSE<=6) [RHS<=2]` | #14532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14443 `REL-L <- (ERECTED<=15, LENGTH<=70, LOCATION<=6, PURPOSE<=7) [RHS<=2]` | #14472 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14447 `REL-L <- (LENGTH<=70, LOCATION<=12, MATERIAL<=4, SPAN<=5) [RHS<=2]` | #14553, #14554 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14457 `REL-L <- (ERECTED<=7, ID<=1, LENGTH<=150, LOCATION<=13) [RHS<=2]` | #14458 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14464 `REL-L <- (ERECTED<=5, LOCATION<=4, MATERIAL<=4, T-OR-D<=15) [RHS<=2]` | #14468 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14526 `REL-L <- (ERECTED<=8, PURPOSE<=6, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14479 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14481 `REL-L <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=20, TYPE<=7) [RHS<=2]` | #14559 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14486 `REL-L <- (LENGTH<=70, LOCATION<=12, MATERIAL<=4, RIVER<=11) [RHS<=2]` | #14509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14498 `REL-L <- (ERECTED<=15, LOCATION<=15, SPAN<=15, TYPE<=4) [RHS<=2]` | #14489 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14506 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=15) [RHS<=2]` | #14548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14507 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=15) [RHS<=2]` | #14549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14558 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14511 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14566 `REL-L <- (ERECTED<=0, LENGTH<=70) [RHS<=2]` | #14567 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #15085 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=8, SPAN<=5, TYPE<=5) [RHS<=1]` | #14568, #14605, #14606, #14788, #14869, #15009, #15056 | condizione ridondante × 7 |
| RHS=REL-L, soglia 1 | #14581 `REL-L <- (LENGTH<=10, LOCATION<=7, TYPE<=4) [RHS<=1]` | #14570, #14571, #14584, #14602, #14614, #14617, #14627, #14633, #14649, #14668, #14689, #14693, #14695, #14721, #14722, #14771, #14794, #14805, #14806, #14807, #14808, #14864, #14865, #14926, #14946, #14959, #14960, #14970, #14971, #15020, #15110, #15113, #15131, #15133, #15141 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14582 `REL-L <- (LENGTH<=0, LOCATION<=15, TYPE<=4) [RHS<=1]` | #14572, #14615, #14690, #14694, #14795, #14947, #15135 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14674 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #14573, #14616, #14666, #14667, #14993, #15077 | condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #14638 `REL-L <- (ERECTED<=10, ID<=3, LENGTH<=150, LOCATION<=10, TYPE<=4) [RHS<=1]` | #14574, #14575, #14576, #14631, #14640, #14642, #14675, #14749, #14899, #14977, #14982, #15038, #15129 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 1 | #14698 `REL-L <- (ERECTED<=13, ID<=1, LENGTH<=20, TYPE<=5) [RHS<=1]` | #14577, #14578, #14579, #14592, #14593, #14597, #14598, #14603, #14634, #14635, #14636, #14637, #14639, #14641, #14643, #14644, #14645, #14656, #14701, #14706, #14707, #14709, #14710, #14711, #14712, #14714, #14715, #14718, #14746, #14768, #14774, #14798, #14892, #14922, #14956, #14968, #14978, #14981, #14985, #15001, #15034, #15049, #15050, #15069 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=REL-L, soglia 1 | #14809 `REL-L <- (CLEAR-G<=15, ERECTED<=15, ID<=1, LOCATION<=4, SPAN<=15, TYPE<=4) [RHS<=1]` | #14580, #15139 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #14583 `REL-L <- (LENGTH<=0, LOCATION<=10, TYPE<=5) [RHS<=1]` | #15132, #15137, #15156, #15158 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #14585 `REL-L <- (LENGTH<=150, LOCATION<=0, TYPE<=4) [RHS<=1]` | #14632, #14691, #14692, #15130, #15136 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #14586 `REL-L <- (LENGTH<=10, LOCATION<=5, TYPE<=5) [RHS<=1]` | #14628, #14720, #14866, #15134, #15142, #15157, #15159 | condizione ridondante × 7 |
| RHS=REL-L, soglia 1 | #15149 `REL-L <- (ID<=1, LENGTH<=20, LOCATION<=2) [RHS<=1]` | #14587, #14657, #14951 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #14699 `REL-L <- (ERECTED<=13, ID<=1, LENGTH<=150, TYPE<=4) [RHS<=1]` | #14589, #14595, #14596, #14725, #14766, #14767, #14784, #14923, #14963, #14966, #14967, #15037 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14962 `REL-L <- (ERECTED<=3, LANES<=1.5, LENGTH<=90, TYPE<=4) [RHS<=1]` | #14591, #14594, #14601, #14684, #14777, #14785, #15036, #15123, #15150 | condizione ridondante × 9 |
| RHS=REL-L, soglia 1 | #15088 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=15, SPAN<=5, TYPE<=4) [RHS<=1]` | #14604, #14872, #15010, #15054, #15055, #15057 | condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #15086 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=7, SPAN<=5, TYPE<=5) [RHS<=1]` | #14607 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14851 `REL-L <- (ERECTED<=2, LENGTH<=150, LOCATION<=11, T-OR-D<=15) [RHS<=1]` | #14610, #14660, #14682, #15031, #15042 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #14612 `REL-L <- (ERECTED<=12, LOCATION<=1, MATERIAL<=4, TYPE<=4) [RHS<=1]` | #14623, #14647, #14686, #14687, #14753, #14969, #14976, #15007, #15060, #15090, #15147 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #15082 `REL-L <- (ERECTED<=5, ID<=1, LOCATION<=4, SPAN<=15, TYPE<=4) [RHS<=1]` | #14620, #14621, #14622, #14658, #14758, #14761, #14786, #14790, #14801, #14811, #14812, #14813, #14819, #14838, #14868, #14904, #14910, #15021, #15081, #15089, #15092 | condizione ridondante × 13; sbilanciata × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14624 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=2, T-OR-D<=15, TYPE<=5) [RHS<=1]` | #14738, #15029, #15091 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14629 `REL-L <- (CLEAR-G<=15, LENGTH<=20, LOCATION<=6, TYPE<=5) [RHS<=1]` | #15143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14708 `REL-L <- (ERECTED<=9, LENGTH<=150, LOCATION<=11, TYPE<=4) [RHS<=1]` | #14651, #14652, #14748, #14750, #14893, #14901, #15046, #15127 | condizione ridondante × 8 |
| RHS=REL-L, soglia 1 | #14653 `REL-L <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #14672, #14676, #14814, #15111 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #14654 `REL-L <- (CLEAR-G<=15, LENGTH<=100, LOCATION<=3, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #14673, #14815 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #14655 `REL-L <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=2, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #15102 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14816 `REL-L <- (ERECTED<=10, LANES<=1.5, LENGTH<=150, LOCATION<=10, TYPE<=4) [RHS<=1]` | #14661, #14757, #15118 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #15119 `REL-L <- (ERECTED<=13, LANES<=1.5, LENGTH<=40, LOCATION<=15, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #14662, #14783, #14987 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #14845 `REL-L <- (ERECTED<=3, LANES<=1.5, LOCATION<=1) [RHS<=1]` | #14664, #14665, #14681, #14921, #15028, #15072, #15073 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14677 `REL-L <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=100, LOCATION<=3, RIVER<=1, TYPE<=4) [RHS<=1]` | #14781, #14830 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #14954 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=1]` | #14679, #14680, #14874, #15095 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #14683 `REL-L <- (ERECTED<=0, LANES<=1.5, PURPOSE<=6, T-OR-D<=15, TYPE<=5) [RHS<=1]` | #15138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14991 `REL-L <- (ERECTED<=6, ID<=1, LANES<=1.5, LOCATION<=2, SPAN<=5) [RHS<=1]` | #14702, #14703, #14847, #15148 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #15027 `REL-L <- (ERECTED<=1, ID<=1, LANES<=1.5, LOCATION<=12, T-OR-D<=15) [RHS<=1]` | #14704, #14870, #15087 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14884 `REL-L <- (ERECTED<=3, LENGTH<=30, TYPE<=5) [RHS<=1]` | #14717, #14743, #14764, #14773, #14796, #14919, #14925, #14957, #14979, #15033, #15053 | condizione ridondante × 11 |
| RHS=REL-L, soglia 1 | #14793 `REL-L <- (ID<=1, LENGTH<=10, T-OR-D<=15, TYPE<=5) [RHS<=1]` | #14719, #14747, #14772, #14878, #14895, #14973, #14983, #15047, #15078 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14724 `REL-L <- (ERECTED<=13, LANES<=1.5, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #14754, #14797, #14833, #14902, #14964, #15128, #15153 | condizione ridondante × 7 |
| RHS=REL-L, soglia 1 | #14727 `REL-L <- (LENGTH<=0, LOCATION<=2, SPAN<=5, TYPE<=7) [RHS<=1]` | #14730, #14911 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #14729 `REL-L <- (LENGTH<=130, LOCATION<=0, SPAN<=5, TYPE<=5) [RHS<=1]` | #14731 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #15030 `REL-L <- (ERECTED<=7, ID<=1, LANES<=1.5, LOCATION<=1, T-OR-D<=15) [RHS<=1]` | #14737, #15068 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14760 `REL-L <- (ERECTED<=7, ID<=1, LANES<=1.5, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=1]` | #14839, #15140 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #14770 `REL-L <- (ID<=1, LENGTH<=150, PURPOSE<=6, RIVER<=13, TYPE<=4) [RHS<=1]` | #14800, #14873 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14915 `REL-L <- (LENGTH<=0, LOCATION<=2, MATERIAL<=2) [RHS<=1]` | #14775 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14780 `REL-L <- (ERECTED<=15, ID<=1, LENGTH<=150, MATERIAL<=4, SPAN<=5, TYPE<=4) [RHS<=1]` | #15062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14939 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=1]` | #14782, #14937 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=REL-L, soglia 1 | #15083 `REL-L <- (ERECTED<=15, ID<=1, LOCATION<=4, SPAN<=5, TYPE<=4) [RHS<=1]` | #14787, #14791, #14871, #14907, #15093 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #15014 `REL-L <- (ERECTED<=13, LENGTH<=150, LOCATION<=10, SPAN<=5, TYPE<=4) [RHS<=1]` | #14789, #14827, #14889, #14941, #14944, #14945, #14958 | condizione ridondante × 7 |
| RHS=REL-L, soglia 1 | #14817 `REL-L <- (ERECTED<=0, LENGTH<=150, RIVER<=11, T-OR-D<=15) [RHS<=1]` | #14803, #14840, #14850, #14852, #14914, #15004, #15079, #15080, #15112 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #14875 `REL-L <- (ERECTED<=0, ID<=1, RIVER<=11, T-OR-D<=15) [RHS<=1]` | #14818, #14948, #14972 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #15016 `REL-L <- (ERECTED<=10, LENGTH<=70, LOCATION<=15, SPAN<=15, TYPE<=4) [RHS<=1]` | #14828, #14829, #15017, #15075, #15114 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14832 `REL-L <- (ERECTED<=15, LANES<=1.5, LENGTH<=90, PURPOSE<=6, T-OR-D<=15, TYPE<=4) [RHS<=1]` | #15101 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14924 `REL-L <- (LENGTH<=0, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=1]` | #14841 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14953 `REL-L <- (ID<=1, LENGTH<=10, LOCATION<=7, TYPE<=5) [RHS<=1]` | #14844, #14849, #14900, #14965, #14980, #15045, #15070, #15100, #15152, #15154 | condizione ridondante × 10 |
| RHS=REL-L, soglia 1 | #14853 `REL-L <- (ERECTED<=2, LENGTH<=90, LOCATION<=13, T-OR-D<=15) [RHS<=1]` | #14876, #14994, #15043, #15044 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #14854 `REL-L <- (ERECTED<=5, ID<=1, LANES<=1.5, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=1]` | #14905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14855 `REL-L <- (ERECTED<=7, ID<=1, LANES<=1.5, LOCATION<=2, T-OR-D<=15, TYPE<=7) [RHS<=1]` | #14909 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14917 `REL-L <- (LANES<=1.5, LENGTH<=150, LOCATION<=0, SPAN<=5) [RHS<=1]` | #14860, #14861 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #14867 `REL-L <- (ERECTED<=0, ID<=1, RIVER<=13, TYPE<=5) [RHS<=1]` | #15008 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14984 `REL-L <- (ERECTED<=15, LENGTH<=70, LOCATION<=6, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #14896, #14897, #14898, #14974, #15011, #15012, #15048, #15051, #15052, #15126 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #14906 `REL-L <- (ERECTED<=15, ID<=1, LANES<=1.5, LOCATION<=15, SPAN<=5, TYPE<=4) [RHS<=1]` | #14908 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14927 `REL-L <- (ERECTED<=0, LENGTH<=70, T-OR-D<=15) [RHS<=1]` | #14999 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #15116 `REL-L <- (CLEAR-G<=15, LENGTH<=10, RIVER<=11, TYPE<=4) [RHS<=1]` | #14936 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14955 `REL-L <- (ID<=1, LENGTH<=150, LOCATION<=6, TYPE<=4) [RHS<=1]` | #15096 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #15151 `REL-L <- (LANES<=0.9, LENGTH<=100, LOCATION<=3, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=1]` | #14986 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14996 `REL-L <- (ERECTED<=15, ID<=1, LOCATION<=1, TYPE<=4) [RHS<=1]` | #14997, #15000, #15103 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #15023 `REL-L <- (ERECTED<=14, ID<=1, LENGTH<=150, SPAN<=5, TYPE<=4) [RHS<=1]` | #15024 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #15039 `REL-L <- (ERECTED<=5, ID<=1, PURPOSE<=5, RIVER<=11, T-OR-D<=15, TYPE<=5) [RHS<=1]` | #15041, #15125 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #15931 `REL-L <- (ID<=1, LENGTH<=150, PURPOSE<=6, RIVER<=13, TYPE<=3) [RHS<=0]` | #15162, #15277, #15278, #15773, #15959, #16022 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #15286 `REL-L <- (ERECTED<=3, LENGTH<=130, LOCATION<=9, TYPE<=5) [RHS<=0]` | #15163, #15164, #15182, #15221, #15224, #15347, #15351, #15366, #15399, #15402, #15405, #15408, #15411, #15437, #15507, #15508, #15509, #15512, #15515, #15518, #15519, #15585, #15765, #15770, #15776, #15819, #15865, #15894, #15974, #15989, #16078, #16177 | condizione ridondante × 32 |
| RHS=REL-L, soglia 0 | #15166 `REL-L <- (ID<=2, LANES<=1.5, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #15240, #15524, #15590, #15930, #16190 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #15172 `REL-L <- (LENGTH<=150, LOCATION<=0, TYPE<=3) [RHS<=0]` | #15168, #15174, #15317, #15469, #15596, #15598, #15878, #15879, #16198 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15416 `REL-L <- (ERECTED<=15, LENGTH<=0, LOCATION<=2) [RHS<=0]` | #15171, #15265, #15266, #15318, #15319, #15327, #15328, #15329, #15348, #15349, #15374, #15376, #15396, #15397, #15417, #15432, #15463, #15551, #15796, #15973, #16046, #16080, #16116, #16118, #16184, #16193, #16209, #16210 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #15173 `REL-L <- (LENGTH<=20, LOCATION<=1, TYPE<=4) [RHS<=0]` | #15175, #15345, #15346, #15378, #15390, #15391, #15525, #15526, #15704, #15706, #15754, #15805, #15806, #15807, #15876, #15877, #15997, #16054, #16129, #16133, #16203, #16207 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #15176 `REL-L <- (ERECTED<=7, ID<=1, LANES<=1.5, LOCATION<=2, MATERIAL<=2, T-OR-D<=15) [RHS<=0]` | #15180, #15238, #15239, #15462, #15485, #15486, #15613, #15747, #15830, #15831, #15971, #16051, #16052 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #15453 `REL-L <- (ERECTED<=1, LENGTH<=150, LOCATION<=4, T-OR-D<=15) [RHS<=0]` | #15178, #15205, #15305, #15306, #15309, #15310, #15311, #15443, #15444, #15446, #15447, #15459, #15460, #15527, #15617, #15721, #15724, #15829, #15996, #16144, #16145, #16146 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #15179 `REL-L <- (ERECTED<=7, ID<=1, LANES<=1.5, LOCATION<=1, MATERIAL<=4, T-OR-D<=15) [RHS<=0]` | #15212, #16043, #16164 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #15281 `REL-L <- (ERECTED<=9, LENGTH<=130, LOCATION<=3, TYPE<=4) [RHS<=0]` | #15183, #15185, #15187, #15189, #15194, #15207, #15216, #15220, #15222, #15223, #15225, #15226, #15227, #15229, #15230, #15231, #15234, #15235, #15251, #15271, #15272, #15282, #15283, #15285, #15288, #15290, #15291, #15294, #15297, #15298, #15299, #15334, #15339, #15350, #15364, #15368, #15369, #15379, #15381, #15382, #15383, #15384, #15385, #15386, #15387, #15388, #15401, #15404, #15407, #15410, #15436, #15449, #15465, #15494, #15504, #15505, #15506, #15511, #15514, #15520, #15521, #15533, #15552, #15569, #15586, #15600, #15603, #15605, #15607, #15610, #15624, #15648, #15656, #15658, #15660, #15666, #15668, #15671, #15673, #15676, #15709, #15711, #15713, #15715, #15742, #15767, #15772, #15782, #15801, #15811, #15813, #15815, #15820, #15822, #15827, #15850, #15852, #15860, #15867, #15869, #15870, #15892, #15902, #15905, #15943, #15945, #15947, #15949, #15951, #15979, #16011, #16069, #16072, #16076, #16141, #16152, #16200 | condizione ridondante × 100; a parità di distanza, si tiene la prima nell'ordine del file × 17 |
| RHS=REL-L, soglia 0 | #15186 `REL-L <- (ID<=1, LANES<=1.5, LOCATION<=1, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #15591, #15749 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #15195 `REL-L <- (ERECTED<=15, ID<=1, LOCATION<=2, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #15196, #16032 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #15718 `REL-L <- (ID<=1, LENGTH<=150, LOCATION<=4, RIVER<=13, TYPE<=4) [RHS<=0]` | #15208, #15218, #15619, #15864, #15891, #16021 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #15209 `REL-L <- (ERECTED<=3, ID<=1, LANES<=1.5, LOCATION<=1, MATERIAL<=4) [RHS<=0]` | #15623, #15791, #15793, #16044 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15654 `REL-L <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=100, LOCATION<=3, TYPE<=4) [RHS<=0]` | #15219, #15257, #15258, #15268, #15359, #15362, #16033 | condizione ridondante × 7 |
| RHS=REL-L, soglia 0 | #15880 `REL-L <- (ERECTED<=1, ID<=1, LENGTH<=150, TYPE<=4) [RHS<=0]` | #15236, #15340, #15341, #15342, #15581, #15640, #15689, #15690, #15691, #16061, #16062, #16063 | condizione ridondante × 12 |
| RHS=REL-L, soglia 0 | #15832 `REL-L <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=0, TYPE<=4) [RHS<=0]` | #15243, #15834 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15418 `REL-L <- (ERECTED<=7, LENGTH<=10, LOCATION<=2) [RHS<=0]` | #15244, #15248, #15356, #15373, #15394, #15553, #15557, #15558, #15567, #15720, #15843, #15844, #15845, #15846, #16097 | condizione ridondante × 15 |
| RHS=REL-L, soglia 0 | #15962 `REL-L <- (ERECTED<=1, ID<=1, LENGTH<=150, RIVER<=11) [RHS<=0]` | #15250, #15304, #15587, #15589, #16170 | condizione ridondante × 5 |
| RHS=REL-L, soglia 0 | #15483 `REL-L <- (ERECTED<=0, ID<=1, PURPOSE<=6, SPAN<=15, TYPE<=4) [RHS<=0]` | #15264, #16045 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #15653 `REL-L <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=60, LOCATION<=3, TYPE<=5) [RHS<=0]` | #15267, #15361, #15427, #15985 | condizione ridondante × 4 |
| RHS=REL-L, soglia 0 | #15454 `REL-L <- (ERECTED<=1, LENGTH<=130, LOCATION<=9, T-OR-D<=15) [RHS<=0]` | #15307, #15308, #15441, #15480, #15616, #15631, #15722, #15725, #15961 | condizione ridondante × 9 |
| RHS=REL-L, soglia 0 | #16056 `REL-L <- (ERECTED<=0, LENGTH<=30, T-OR-D<=15) [RHS<=0]` | #15312, #15445, #15455, #15456, #15457, #15458, #15497, #15516, #15538, #15618, #15717, #15723, #15788, #15884, #15969, #15970, #15978, #16079, #16109, #16189 | condizione ridondante × 20 |
| RHS=REL-L, soglia 0 | #15314 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=10, RIVER<=11, TYPE<=5) [RHS<=0]` | #15651, #15655 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #15344 `REL-L <- (LANES<=1.5, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #15333, #15360, #15363, #15428, #15579, #15580, #15628, #15629, #15630, #15638, #15643, #15681, #15682, #15692, #15703, #15705, #15707, #15708, #15744, #15745, #15795, #15808, #15809, #15847, #15863, #15939, #15957, #15958, #16040, #16101, #16134, #16135, #16136, #16137, #16195, #16196, #16202, #16204, #16205, #16206 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #15400 `REL-L <- (ERECTED<=10, LANES<=1.5, LENGTH<=150, LOCATION<=9, TYPE<=4) [RHS<=0]` | #15380, #15403, #15406, #15409, #15412, #15439, #15510, #15513, #15584, #15764, #15769, #15775, #15837, #15838, #15885, #15903, #15921, #15922, #15976, #16077, #16176, #16201 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 0 | #15424 `REL-L <- (ID<=1, LENGTH<=150, LOCATION<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #15426, #15998, #16006, #16123 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #15565 `REL-L <- (ID<=1, LENGTH<=40, LOCATION<=4, TYPE<=5) [RHS<=0]` | #15478, #15492, #15563, #15646, #15719, #15731, #15732, #15871, #15893, #15925, #15933, #15934, #15960, #16138 | condizione ridondante × 14 |
| RHS=REL-L, soglia 0 | #15817 `REL-L <- (ERECTED<=0, LOCATION<=7, PURPOSE<=6, SPAN<=5, T-OR-D<=15) [RHS<=0]` | #15517, #15915 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #15592 `REL-L <- (ERECTED<=13, LOCATION<=1, MATERIAL<=4, SPAN<=5, TYPE<=4) [RHS<=0]` | #15529, #15752, #16012, #16110 | condizione ridondante × 4 |
| RHS=REL-L, soglia 0 | #15554 `REL-L <- (ERECTED<=2, ID<=1, LENGTH<=150, LOCATION<=10) [RHS<=0]` | #15559, #15588, #16112 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15562 `REL-L <- (ID<=1, LENGTH<=150, LOCATION<=15, PURPOSE<=6, RIVER<=13, TYPE<=4) [RHS<=0]` | #15733, #15964, #16153 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #15564 `REL-L <- (ID<=1, LENGTH<=130, LOCATION<=3, TYPE<=4) [RHS<=0]` | #15570, #15599, #15601, #15604, #15606, #15609, #15611, #15625, #15649, #15657, #15659, #15661, #15667, #15669, #15672, #15675, #15677, #15710, #15712, #15714, #15716, #15766, #15771, #15781, #15800, #15802, #15812, #15814, #15818, #15821, #15823, #15839, #15851, #15853, #15866, #15868, #15874, #15895, #15904, #15906, #15944, #15946, #15948, #15950, #15952, #15988, #16023, #16053, #16070, #16071, #16073, #16075, #16140, #16151, #16199 | condizione ridondante × 52; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #15615 `REL-L <- (ERECTED<=7, ID<=1, LANES<=1.5, LOCATION<=2, MATERIAL<=4, T-OR-D<=15, TYPE<=7) [RHS<=0]` | #15972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15789 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #15627, #15790 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15688 `REL-L <- (ERECTED<=0, ID<=1, LOCATION<=9, PURPOSE<=6, T-OR-D<=15) [RHS<=0]` | #15636, #16036 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #15684 `REL-L <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #16000 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #15696 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=0, SPAN<=5) [RHS<=0]` | #16121, #16122 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #15697 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=10, LOCATION<=2, SPAN<=5) [RHS<=0]` | #15698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15774 `REL-L <- (ERECTED<=10, LANES<=1.5, LENGTH<=90, RIVER<=11, TYPE<=4) [RHS<=0]` | #15743, #15768, #15840, #15873, #15875, #15898, #15975, #16010, #16082, #16083, #16084, #16085, #16086, #16087, #16088, #16089, #16090, #16139, #16178 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15883 `REL-L <- (ERECTED<=2, LENGTH<=150, LOCATION<=9, SPAN<=5, T-OR-D<=15) [RHS<=0]` | #16188 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #15897 `REL-L <- (ERECTED<=9, LANES<=1.5, LENGTH<=90, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #15987, #16179 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #16020 `REL-L <- (CLEAR-G<=15, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #15916, #16031, #16091, #16098, #16100, #16162, #16163, #16183, #16185 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #15932 `REL-L <- (ID<=1, LENGTH<=150, PURPOSE<=6, RIVER<=11, TYPE<=4) [RHS<=0]` | #15967, #16015 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #16132 `REL-L <- (LANES<=1.5, LENGTH<=150, LOCATION<=2, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #15984 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #16004 `REL-L <- (ID<=1, LENGTH<=150, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #15999, #16124 | condizione ridondante × 2 |
| RHS=TYPE, soglia 8 | #16230 `TYPE <- (ERECTED<=6, RIVER<=1) [RHS<=8]` | #16212 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #16215 `TYPE <- (T-OR-D<=15) [RHS<=8]` | #16218, #16231 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #16220 `TYPE <- (ID<=1, LOCATION<=3, REL-L<=0) [RHS<=8]` | #16228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16352 `TYPE <- (LENGTH<=100, LOCATION<=11, PURPOSE<=6, REL-L<=0) [RHS<=7]` | #16232, #16245, #16256, #16257, #16259, #16267, #16271, #16276, #16286, #16287, #16289, #16341, #16365, #16393, #16429, #16471, #16575, #16590, #16672, #16689 | condizione ridondante × 19; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #16234 `TYPE <- (LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=7]` | #16261, #16308, #16412 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16673 `TYPE <- (LANES<=1.5, LENGTH<=70, MATERIAL<=4, RIVER<=11) [RHS<=7]` | #16235, #16533 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #16405 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=100, REL-L<=0, SPAN<=5) [RHS<=7]` | #16238, #16408, #16409, #16410 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16771 `TYPE <- (ERECTED<=2, LENGTH<=80) [RHS<=7]` | #16239, #16243, #16284, #16322, #16378, #16379, #16399, #16400, #16404, #16476, #16503, #16518, #16519, #16531, #16535, #16536, #16597 | condizione ridondante × 17 |
| RHS=TYPE, soglia 7 | #16249 `TYPE <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=8) [RHS<=7]` | #16241, #16434, #16437, #16438, #16508, #16621, #16663, #16664, #16690, #16692, #16748 | condizione ridondante × 11 |
| RHS=TYPE, soglia 7 | #16244 `TYPE <- (ERECTED<=15, LENGTH<=30, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #16253, #16281, #16323, #16366, #16473, #16534, #16567, #16755 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #16250 `TYPE <- (ERECTED<=6, LENGTH<=80, RIVER<=11) [RHS<=7]` | #16262, #16264, #16361, #16380, #16390, #16406, #16447, #16537, #16556, #16580, #16601, #16606, #16682, #16698, #16709 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16251 `TYPE <- (ERECTED<=11, LENGTH<=70, RIVER<=11) [RHS<=7]` | #16602 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16269 `TYPE <- (CLEAR-G<=15, ID<=1, LENGTH<=40, PURPOSE<=6) [RHS<=7]` | #16252, #16386, #16756 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16263 `TYPE <- (ERECTED<=15, LENGTH<=70, PURPOSE<=6, RIVER<=11) [RHS<=7]` | #16370, #16581 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16272 `TYPE <- (CLEAR-G<=15, ID<=3, LENGTH<=70, LOCATION<=15, MATERIAL<=4) [RHS<=7]` | #16266, #16369, #16736, #16737 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16270 `TYPE <- (ERECTED<=7, LANES<=1.5, LENGTH<=140, MATERIAL<=4, RIVER<=11) [RHS<=7]` | #16325, #16669 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16568 `TYPE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #16273, #16304, #16306, #16387, #16595 | condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #16293 `TYPE <- (CLEAR-G<=15, LENGTH<=40, LOCATION<=15, REL-L<=0) [RHS<=7]` | #16274, #16275, #16313, #16351, #16662 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16396 `TYPE <- (ID<=3, LENGTH<=70, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #16278, #16312, #16415, #16674, #16720 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16430 `TYPE <- (CLEAR-G<=15, ERECTED<=8, LENGTH<=150, LOCATION<=2) [RHS<=7]` | #16280, #16439, #16522, #16547, #16553, #16585, #16693, #16742, #16743 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #16295 `TYPE <- (CLEAR-G<=15, LENGTH<=90, LOCATION<=11, REL-L<=0) [RHS<=7]` | #16282, #16288, #16344, #16355, #16363, #16402, #16441, #16443, #16472, #16528, #16530, #16576, #16589, #16640, #16656, #16688, #16761 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16539 `TYPE <- (LENGTH<=30, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #16310, #16328, #16413, #16631, #16647 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #16311 `TYPE <- (LENGTH<=100, MATERIAL<=2, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #16383, #16416 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16608 `TYPE <- (ERECTED<=15, LANES<=1.5, LENGTH<=80, RIVER<=11) [RHS<=7]` | #16326 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16391 `TYPE <- (ERECTED<=11, LENGTH<=100, RIVER<=11, SPAN<=5) [RHS<=7]` | #16340, #16346 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16347 `TYPE <- (ERECTED<=0, PURPOSE<=6, RIVER<=11) [RHS<=7]` | #16345, #16525, #16687 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16725 `TYPE <- (ERECTED<=15, ID<=1, LENGTH<=50, PURPOSE<=6) [RHS<=7]` | #16349, #16560 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16354 `TYPE <- (CLEAR-G<=15, LENGTH<=100, LOCATION<=15, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #16470, #16571, #16635, #16705 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16474 `TYPE <- (ERECTED<=3, LENGTH<=150, PURPOSE<=6) [RHS<=7]` | #16356, #16475, #16561, #16723, #16726, #16727, #16757 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16373 `TYPE <- (LENGTH<=100, PURPOSE<=6, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=7]` | #16367, #16599 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16592 `TYPE <- (LANES<=1.5, LENGTH<=30, PURPOSE<=6, REL-L<=0) [RHS<=7]` | #16381 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16382 `TYPE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=140, REL-L<=0, SPAN<=5) [RHS<=7]` | #16489 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16388 `TYPE <- (ID<=1, LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #16392, #16428, #16526, #16557, #16638, #16683, #16708 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #16577 `TYPE <- (ERECTED<=11, LENGTH<=100, REL-L<=0, SPAN<=5) [RHS<=7]` | #16401, #16477, #16613, #16746, #16747 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16695 `TYPE <- (CLEAR-G<=15, ID<=1, LENGTH<=70, RIVER<=11) [RHS<=7]` | #16414, #16707, #16752 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16436 `TYPE <- (CLEAR-G<=15, ERECTED<=12, LENGTH<=100, LOCATION<=11) [RHS<=7]` | #16768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16719 `TYPE <- (LENGTH<=100, LOCATION<=12, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #16444, #16479, #16517, #16529, #16654, #16665, #16666 | condizione ridondante × 7 |
| RHS=TYPE, soglia 7 | #16448 `TYPE <- (ERECTED<=15, ID<=1, LENGTH<=70, RIVER<=11) [RHS<=7]` | #16593, #16675, #16676, #16701 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16449 `TYPE <- (ID<=1, LANES<=1.5, LENGTH<=100, MATERIAL<=2) [RHS<=7]` | #16502, #16702 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16452 `TYPE <- (LENGTH<=20, MATERIAL<=2, RIVER<=11, SPAN<=5) [RHS<=7]` | #16506, #16622 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16483 `TYPE <- (ID<=3, LENGTH<=70, MATERIAL<=2, RIVER<=11, SPAN<=5) [RHS<=7]` | #16588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16485 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #16591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16596 `TYPE <- (CLEAR-G<=15, LENGTH<=100, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #16513, #16711 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16626 `TYPE <- (ERECTED<=2, LANES<=0.9, LENGTH<=140) [RHS<=7]` | #16558, #16559, #16578, #16598, #16696, #16697, #16739, #16749, #16750, #16751, #16763 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 7 | #16632 `TYPE <- (LENGTH<=0, MATERIAL<=2, RIVER<=11) [RHS<=7]` | #16569, #16677 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16600 `TYPE <- (ERECTED<=15, LENGTH<=100, MATERIAL<=2, RIVER<=11) [RHS<=7]` | #16607, #16625, #16703, #16710 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #16770 `TYPE <- (ERECTED<=1, LENGTH<=140) [RHS<=7]` | #16718 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #16826 `TYPE <- (LANES<=0.9, LENGTH<=100, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=6]` | #16773, #16817, #16823, #16824, #16957, #16997, #17181, #17255, #17319, #17530 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=TYPE, soglia 6 | #17156 `TYPE <- (ERECTED<=2, LENGTH<=60, REL-L<=1) [RHS<=6]` | #16774, #16775, #16776, #16777, #16879, #16888, #16970, #16991, #16992, #17011, #17012, #17013, #17021, #17023, #17043, #17077, #17078, #17079, #17080, #17081, #17091, #17135, #17136, #17138, #17139, #17157, #17161, #17164, #17166, #17184, #17243, #17247, #17327, #17328, #17329, #17357, #17361, #17367, #17368, #17369, #17376, #17378, #17381, #17396, #17458, #17488, #17489, #17490, #17522 | condizione ridondante × 47; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #16800 `TYPE <- (LANES<=1.5, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #16785, #16811, #16972, #17042 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #16797 `TYPE <- (CLEAR-G<=15, ERECTED<=13, LENGTH<=20, RIVER<=11) [RHS<=6]` | #16919, #16921, #17055, #17060, #17217, #17426 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #16920 `TYPE <- (CLEAR-G<=15, ERECTED<=13, LENGTH<=20, LOCATION<=15) [RHS<=6]` | #16798, #17054, #17056, #17058, #17154, #17212, #17218, #17425, #17492 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=TYPE, soglia 6 | #17145 `TYPE <- (ERECTED<=1, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #16809, #16810, #16813, #16965, #17002, #17140, #17256, #17301, #17302, #17306, #17355, #17400, #17404 | condizione ridondante × 13 |
| RHS=TYPE, soglia 6 | #17237 `TYPE <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=6]` | #16812, #16839, #16962, #17190, #17239, #17265, #17281, #17312, #17348 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #16825 `TYPE <- (LANES<=1.5, LENGTH<=90, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=6]` | #16958, #17151, #17253, #17529 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17324 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=20, REL-L<=0, SPAN<=5) [RHS<=6]` | #16841, #16842, #17459 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #17051 `TYPE <- (ID<=1, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #16859, #16871, #17211, #17294 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #16877 `TYPE <- (ERECTED<=15, LANES<=1.5, LENGTH<=140, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=6]` | #17025 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16878 `TYPE <- (LANES<=1.5, LENGTH<=140, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #17008, #17063 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #16894 `TYPE <- (LANES<=1.5, LENGTH<=20, REL-L<=0, RIVER<=11) [RHS<=6]` | #16907, #17026, #17424, #17485 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #16903 `TYPE <- (ID<=1, LENGTH<=0, MATERIAL<=2) [RHS<=6]` | #17000, #17044, #17069, #17124, #17162, #17167, #17250, #17262, #17318, #17339, #17358, #17463, #17486, #17512 | condizione ridondante × 14 |
| RHS=TYPE, soglia 6 | #17200 `TYPE <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=100, RIVER<=11) [RHS<=6]` | #16908, #17221, #17476, #17487 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #17022 `TYPE <- (ERECTED<=7, ID<=1, LENGTH<=110, RIVER<=11, SPAN<=5) [RHS<=6]` | #17014, #17024, #17071, #17121, #17163, #17165, #17183, #17310, #17362, #17375, #17377, #17380, #17398, #17521 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 6 |
| RHS=TYPE, soglia 6 | #17048 `TYPE <- (ERECTED<=15, ID<=1, LENGTH<=150, LOCATION<=3) [RHS<=6]` | #17252 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17052 `TYPE <- (LANES<=1.5, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #17119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17067 `TYPE <- (ERECTED<=15, LENGTH<=0, MATERIAL<=2, RIVER<=11) [RHS<=6]` | #17293, #17397 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #17075 `TYPE <- (ERECTED<=15, LANES<=1.5, LENGTH<=80, RIVER<=1, T-OR-D<=15) [RHS<=6]` | #17371, #17475 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #17076 `TYPE <- (ERECTED<=15, LANES<=0.9, LENGTH<=100, RIVER<=1, T-OR-D<=15) [RHS<=6]` | #17246 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17356 `TYPE <- (LANES<=1.5, LENGTH<=100, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=6]` | #17083, #17269 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #17325 `TYPE <- (ERECTED<=7, LENGTH<=70, REL-L<=1, RIVER<=1) [RHS<=6]` | #17137, #17360, #17370 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17143 `TYPE <- (LANES<=1.5, LENGTH<=70, MATERIAL<=4, RIVER<=1, T-OR-D<=15) [RHS<=6]` | #17196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17158 `TYPE <- (ERECTED<=7, LENGTH<=20, REL-L<=0) [RHS<=6]` | #17330, #17474 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #17401 `TYPE <- (ERECTED<=0, ID<=1, LENGTH<=150) [RHS<=6]` | #17414 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #17747 `TYPE <- (LANES<=1.5, LENGTH<=80, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=5]` | #17549, #17559, #17612, #17713, #17725, #17766, #17817 | condizione ridondante × 7 |
| RHS=TYPE, soglia 5 | #17557 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1) [RHS<=5]` | #17556, #17563, #17564, #17565, #17641, #17642, #17646, #17659, #17694, #17726, #17730, #17733, #17734, #17735, #17786, #17787, #17788, #17807 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 5 | #17595 `TYPE <- (ERECTED<=0, REL-L<=0, RIVER<=1, T-OR-D<=15) [RHS<=5]` | #17704, #17736, #17745 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #17818 `TYPE <- (LANES<=1.5, LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1, T-OR-D<=15) [RHS<=5]` | #17603 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #17629 `TYPE <- (LANES<=1.5, LENGTH<=80, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=5]` | #17751 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #17655 `TYPE <- (ERECTED<=1, LANES<=1.5, LENGTH<=140, RIVER<=1, T-OR-D<=15) [RHS<=5]` | #17656, #17660, #17661, #17677, #17678, #17679, #17708, #17752, #17797 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 4 | #17822 `TYPE <- (ERECTED<=15, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #17823 | condizione ridondante × 1 |
| RHS=TYPE, soglia 4 | #17833 `TYPE <- (ID<=1, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #17825 | condizione ridondante × 1 |
| RHS=TYPE, soglia 4 | #17826 `TYPE <- (LANES<=1.5, LENGTH<=0, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #17827, #17835 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 4 | #17829 `TYPE <- (ID<=1, LANES<=1.5, LENGTH<=80, PURPOSE<=7, REL-L<=0, RIVER<=1) [RHS<=4]` | #17831, #17834 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #18341 `TYPE <- (ERECTED<=3, LENGTH<=40, REL-L<=0) [RHS<=0]` | #17836, #17838, #17862, #17864, #17868, #17958, #17959, #17960, #17963, #17987, #17989, #17999, #18101, #18125, #18127, #18128, #18132, #18178, #18181, #18182, #18183, #18184, #18185, #18216, #18234, #18246, #18247, #18248, #18253, #18255, #18256, #18276, #18277, #18278, #18292, #18295, #18296, #18297, #18298, #18319, #18321, #18322, #18345, #18362, #18364, #18365, #18446, #18451, #18452, #18453, #18466, #18526, #18549, #18567, #18568, #18595, #18596, #18601, #18602, #18613, #18625, #18649, #18740, #18780, #18813, #18826 | condizione ridondante × 66 |
| RHS=TYPE, soglia 0 | #18533 `TYPE <- (CLEAR-G<=15, ID<=1, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #17837, #17839, #17866, #17957, #18067, #18174, #18194, #18332, #18333, #18334, #18460, #18647 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #18109 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #17859, #17871, #17986, #18052, #18170, #18254, #18294, #18406, #18532, #18738 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #17863 `TYPE <- (ERECTED<=15, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #17872, #17941, #17961, #18051, #18088, #18245, #18293, #18318, #18331, #18419, #18591, #18592, #18622, #18742, #18778, #18818, #18819, #18820, #18821 | condizione ridondante × 19 |
| RHS=TYPE, soglia 0 | #17867 `TYPE <- (LANES<=1.5, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #17926, #17927, #17988, #18013, #18083, #18129, #18193, #18251, #18252, #18417, #18454, #18518, #18553, #18583, #18588, #18589, #18593, #18615, #18690, #18763, #18798 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #18330 `TYPE <- (ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #17921, #18091, #18218, #18219, #18384, #18418, #18430, #18540, #18658, #18721, #18722 | condizione ridondante × 11 |
| RHS=TYPE, soglia 0 | #17948 `TYPE <- (ERECTED<=13, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #18016, #18068, #18131, #18323, #18655 | condizione ridondante × 5 |
| RHS=TYPE, soglia 0 | #18022 `TYPE <- (CLEAR-G<=15, ID<=2, LANES<=0.9, LENGTH<=70, REL-L<=1, RIVER<=1, T-OR-D<=15) [RHS<=0]` | #17965, #18428, #18455, #18479 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #18029 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=0, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #18105, #18544 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #18585 `TYPE <- (ERECTED<=0, LOCATION<=2, REL-L<=0, T-OR-D<=15) [RHS<=0]` | #18291, #18528, #18550, #18551 | condizione ridondante × 4 |
| RHS=TYPE, soglia 0 | #18459 `TYPE <- (ID<=2, LANES<=1.5, LENGTH<=80, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=0]` | #18478, #18614 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #18648 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=40, REL-L<=0, RIVER<=11) [RHS<=0]` | #18590, #18776, #18781, #18814, #18830 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 12020 | `MATERIAL <- (LANES<=1.5) [RHS<=5]` | 340 |
| 12028 | `MATERIAL <- (SPAN<=15) [RHS<=5]` | 444 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 54.30%; il minimo è 54.30%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18844 a 14478 regole riduce il termine quadratico di circa **1.7 volte** ((18844/14478)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 13275 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_70_3/soglia_15/rfd_potate_bridges_70_3_soglia_15.csv`
