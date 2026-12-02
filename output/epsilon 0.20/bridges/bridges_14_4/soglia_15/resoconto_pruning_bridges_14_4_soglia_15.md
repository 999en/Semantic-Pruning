# Potatura semantica delle RFD — bridges_14_4, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_bridges.csv`
- Dataset: `bridges_14_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18844 |
| RFD dopo il pruning | 15968 |
| RFD rimosse | 2876 |
| Riduzione | 15.3% |
| Gruppi (RHS, soglia RHS) | 61 |
| Cluster totali | 15968 |
| Cluster con più di una RFD | 350 |
| Cluster da una sola RFD | 15618 |
| RFD con donor set vuoto (non fuse) | 15445 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.39x |

## Lettura del risultato

La riduzione è 15.3% (2876 regole su 18844). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 350 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 3 regole; rappresentante scelta: #6799 `PURPOSE <- (ERECTED<=14, LOCATION<=15, MATERIAL<=2, SPAN<=15) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6703 | `PURPOSE <- (CLEAR-G<=15, ERECTED<=14, LOCATION<=15, MATERIAL<=2, SPAN<=15) [RHS<=7]` | 5 | 17 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 6799 | `PURPOSE <- (ERECTED<=14, LOCATION<=15, MATERIAL<=2, SPAN<=15) [RHS<=7]` | 4 | 17 | 0.0000 | 0.0000 | **rappresentante** |

La regola #6703 ha 5 attributi LHS contro 4 di #6799, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 7 regole; rappresentante scelta: #6805 `PURPOSE <- (ERECTED<=4, ID<=1, RIVER<=11, SPAN<=5) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6805 | `PURPOSE <- (ERECTED<=4, ID<=1, RIVER<=11, SPAN<=5) [RHS<=7]` | 4 | 4 | 0.2000 | 0.0000 | **rappresentante** |
| 6807 | `PURPOSE <- (ERECTED<=6, ID<=1, RIVER<=11, SPAN<=3) [RHS<=7]` | 4 | 4 | 0.2000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 6847 | `PURPOSE <- (ERECTED<=4, ID<=1, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | 4 | 5 | 0.3667 | 0.0000 | sbilanciata (somma distanze 0.3667 contro 0.2000) |
| 6875 | `PURPOSE <- (ERECTED<=6, ID<=1, LOCATION<=15, SPAN<=3) [RHS<=7]` | 4 | 5 | 1.2000 | 0.2000 | sbilanciata (somma distanze 1.2000 contro 0.2000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #6805 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #6875 (1.2000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 15 | #3405 `LOCATION <- (ERECTED<=5, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=15]` | #3407, #3422, #3425, #3432, #3447, #3487, #3516, #3527 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3409 `LOCATION <- (ERECTED<=15, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=4) [RHS<=15]` | #3473, #3496 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3483 `LOCATION <- (LENGTH<=80, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=15]` | #3410, #3412, #3444, #3484, #3539, #3540 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 15 | #3411 `LOCATION <- (LENGTH<=40, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=15]` | #3443, #3522 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 15 | #3413 `LOCATION <- (ERECTED<=7, ID<=2, LENGTH<=150, REL-L<=1, RIVER<=1, TYPE<=7) [RHS<=15]` | #3482 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3481 `LOCATION <- (ERECTED<=5, ID<=1, RIVER<=1, TYPE<=6) [RHS<=15]` | #3414, #3415, #3463 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 15 | #3491 `LOCATION <- (ID<=1, LENGTH<=90, RIVER<=1, TYPE<=6) [RHS<=15]` | #3416, #3428, #3441, #3472, #3474, #3507, #3528, #3537 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 15 | #3477 `LOCATION <- (LANES<=1.5, LENGTH<=110, PURPOSE<=6, RIVER<=1) [RHS<=15]` | #3418, #3525 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3420 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1) [RHS<=15]` | #3486 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3421 `LOCATION <- (ERECTED<=7, LANES<=1.5, RIVER<=1) [RHS<=15]` | #3502 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3427 `LOCATION <- (ID<=1, LANES<=1.5, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=15) [RHS<=15]` | #3497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3451 `LOCATION <- (LENGTH<=90, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=15]` | #3429, #3430 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3436 `LOCATION <- (LENGTH<=40, MATERIAL<=4, REL-L<=0, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=15]` | #3434, #3437, #3468, #3469, #3500, #3509, #3515, #3524, #3530, #3542 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3475 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=50, REL-L<=0, T-OR-D<=15, TYPE<=6) [RHS<=15]` | #3435, #3510 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3438 `LOCATION <- (ERECTED<=15, LENGTH<=100, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=15]` | #3439, #3478, #3514 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3518 `LOCATION <- (LENGTH<=40, REL-L<=1, RIVER<=11, TYPE<=6) [RHS<=15]` | #3440, #3442, #3452, #3453, #3454, #3501, #3508, #3519, #3523 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3445 `LOCATION <- (CLEAR-G<=15, LENGTH<=80, MATERIAL<=4, REL-L<=1, RIVER<=11, T-OR-D<=15, TYPE<=6) [RHS<=15]` | #3470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3476 `LOCATION <- (LENGTH<=20, RIVER<=1, SPAN<=5) [RHS<=15]` | #3446, #3449, #3458, #3495, #3499, #3526 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3455 `LOCATION <- (ERECTED<=15, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=15]` | #3485 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3460 `LOCATION <- (LENGTH<=30, RIVER<=1, TYPE<=6) [RHS<=15]` | #3479, #3532 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3461 `LOCATION <- (ERECTED<=15, ID<=1, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=15]` | #3462, #3465 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3467 `LOCATION <- (CLEAR-G<=15, LENGTH<=110, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=15]` | #3489, #3541, #3544 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 15 | #3517 `LOCATION <- (ERECTED<=12, LENGTH<=150, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=5) [RHS<=15]` | #3471, #3529 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 14 | #3577 `LOCATION <- (LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=14]` | #3546, #3570, #3580, #3581, #3587, #3596, #3605, #3606 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=LOCATION, soglia 14 | #3552 `LOCATION <- (ERECTED<=7, LENGTH<=150, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=14]` | #3578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3554 `LOCATION <- (ERECTED<=1, ID<=1, LENGTH<=150, TYPE<=5) [RHS<=14]` | #3574, #3585, #3598, #3600, #3604 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LOCATION, soglia 14 | #3555 `LOCATION <- (ERECTED<=15, LENGTH<=150, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=14]` | #3576, #3599 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 14 | #3556 `LOCATION <- (CLEAR-G<=15, ERECTED<=15, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=14]` | #3557 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3558 `LOCATION <- (ERECTED<=15, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=14]` | #3568 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3564 `LOCATION <- (ERECTED<=7, LENGTH<=110, RIVER<=1, SPAN<=5) [RHS<=14]` | #3560, #3579 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 14 | #3561 `LOCATION <- (LENGTH<=40, PURPOSE<=6, REL-L<=1, RIVER<=11, TYPE<=6) [RHS<=14]` | #3602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3567 `LOCATION <- (ERECTED<=7, LENGTH<=110, REL-L<=1, RIVER<=1) [RHS<=14]` | #3562 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3566 `LOCATION <- (ERECTED<=7, LENGTH<=150, REL-L<=0, RIVER<=1) [RHS<=14]` | #3563 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3569 `LOCATION <- (LANES<=1.5, LENGTH<=150, MATERIAL<=4, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=14]` | #3589, #3590 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 14 | #3572 `LOCATION <- (ID<=2, LENGTH<=80, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=14]` | #3592 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3593 `LOCATION <- (ERECTED<=7, LANES<=1.5, RIVER<=1, TYPE<=7) [RHS<=14]` | #3583 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3594 `LOCATION <- (ERECTED<=9, LANES<=1.5, RIVER<=1, TYPE<=5) [RHS<=14]` | #3607 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3698 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=30, PURPOSE<=6, TYPE<=4) [RHS<=13]` | #3608, #3658, #3665, #3700 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 13 | #3609 `LOCATION <- (LENGTH<=20, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=13]` | #3659 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3610 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=13]` | #3613, #3642, #3671, #3689, #3731, #3734 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3648 `LOCATION <- (ID<=2, LENGTH<=20, RIVER<=11, TYPE<=6) [RHS<=13]` | #3611, #3624, #3647, #3667, #3682, #3694, #3696, #3710, #3716 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3612 `LOCATION <- (ERECTED<=8, LANES<=1.5, REL-L<=0, RIVER<=1, TYPE<=5) [RHS<=13]` | #3643, #3652, #3657, #3678, #3686 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 13 | #3620 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=50, PURPOSE<=6, REL-L<=1, RIVER<=15, TYPE<=5) [RHS<=13]` | #3725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3621 `LOCATION <- (LENGTH<=140, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=13]` | #3622, #3688, #3690 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 13 | #3623 `LOCATION <- (ERECTED<=12, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=13]` | #3666 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3669 `LOCATION <- (LENGTH<=100, REL-L<=1, RIVER<=11, TYPE<=4) [RHS<=13]` | #3625, #3661, #3662, #3670, #3684, #3692, #3717 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3627 `LOCATION <- (LENGTH<=40, PURPOSE<=6, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=13]` | #3653, #3660, #3714 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 13 | #3628 `LOCATION <- (LENGTH<=150, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=4) [RHS<=13]` | #3711, #3715 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3629 `LOCATION <- (LENGTH<=110, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=5) [RHS<=13]` | #3630, #3654, #3655 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3634 `LOCATION <- (ERECTED<=12, LANES<=1.5, PURPOSE<=6, RIVER<=1, SPAN<=15, TYPE<=7) [RHS<=13]` | #3687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3635 `LOCATION <- (LENGTH<=10, RIVER<=1, TYPE<=6) [RHS<=13]` | #3645, #3675 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3636 `LOCATION <- (LENGTH<=30, RIVER<=1, TYPE<=4) [RHS<=13]` | #3646, #3649, #3650, #3676, #3683, #3708 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 13 | #3723 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=0.9, RIVER<=1, TYPE<=5) [RHS<=13]` | #3637, #3724 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3638 `LOCATION <- (ERECTED<=7, ID<=1, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=13]` | #3639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3651 `LOCATION <- (LENGTH<=10, REL-L<=1, RIVER<=1) [RHS<=13]` | #3668, #3722 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3704 `LOCATION <- (ERECTED<=15, LANES<=1.5, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=5) [RHS<=13]` | #3681, #3719 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3720 `LOCATION <- (ERECTED<=15, LANES<=1.5, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=13]` | #3728 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3735 `LOCATION <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=6, REL-L<=1, SPAN<=5, TYPE<=7) [RHS<=12]` | #4028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3900 `LOCATION <- (ERECTED<=4, LENGTH<=110, REL-L<=0, TYPE<=5) [RHS<=12]` | #3736, #3737, #3739, #3757, #3758, #3759, #3761, #3762, #3763, #3764, #3765, #3775, #3778, #3788, #3805, #3806, #3810, #3822, #3828, #3837, #3901, #3902, #3918, #3928, #3929, #4013, #4036 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #3999 `LOCATION <- (LENGTH<=70, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=12]` | #3740, #3741, #3742, #3755, #3767, #3826, #3841, #3842, #3896, #3897, #3898, #3907, #3955, #3966, #4031 | condizione ridondante × 15 |
| RHS=LOCATION, soglia 12 | #3852 `LOCATION <- (LANES<=1.5, LENGTH<=110, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=12]` | #3743, #3745, #3746, #3814, #3844, #3845, #3846, #3853, #3886, #3891, #3892, #3932, #3933, #3934, #3937, #3945, #3947, #3962, #3988, #4033 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=LOCATION, soglia 12 | #3936 `LOCATION <- (ERECTED<=14, LENGTH<=110, REL-L<=1, RIVER<=1, TYPE<=5) [RHS<=12]` | #3744, #3811, #3885, #3938, #4052 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3848 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, PURPOSE<=6, T-OR-D<=15, TYPE<=5) [RHS<=12]` | #3747, #3871, #3981, #3983, #4046, #4050 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3807 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1, TYPE<=5) [RHS<=12]` | #3748, #3792, #3813, #3838, #3839, #3855, #3867, #3982, #3986, #4001, #4002, #4003, #4004, #4005 | condizione ridondante × 14 |
| RHS=LOCATION, soglia 12 | #3749 `LOCATION <- (LENGTH<=80, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=12]` | #3768, #3836, #3895, #3904, #3940, #3941, #3965, #3974, #3998, #4021, #4057 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 12 | #3750 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=12]` | #3751, #3869, #3909, #3950, #3952, #3967, #3968, #4023, #4026, #4034, #4035, #4058 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 12 | #3922 `LOCATION <- (ERECTED<=6, LANES<=1.5, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #3752 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3753 `LOCATION <- (LENGTH<=20, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=12]` | #3776, #3779, #3847, #3854, #3905, #3913, #3939, #3956, #3984, #3991, #4029 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #3766 `LOCATION <- (ID<=1, LENGTH<=70, REL-L<=0, RIVER<=15, TYPE<=3) [RHS<=12]` | #3800, #3833, #3834, #3835, #3873, #3911, #3990, #4060 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3959 `LOCATION <- (ERECTED<=6, LENGTH<=110, RIVER<=1, SPAN<=5) [RHS<=12]` | #3769, #3770, #3771, #3772, #3773, #3774, #3783, #3794, #3808, #3809, #3819, #3820, #3857, #3860, #3861, #3862, #3916, #3960, #4015 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3978 `LOCATION <- (LANES<=1.5, LENGTH<=150, PURPOSE<=6, REL-L<=1, RIVER<=1) [RHS<=12]` | #3777 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3780 `LOCATION <- (LENGTH<=150, PURPOSE<=6, REL-L<=0, RIVER<=1, TYPE<=4) [RHS<=12]` | #3930, #3975, #3976, #3997, #4014, #4020, #4030 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 12 | #3971 `LOCATION <- (ERECTED<=7, LENGTH<=100, REL-L<=1, RIVER<=1) [RHS<=12]` | #3782, #3790, #3831, #3858, #3915, #3944 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 12 | #3958 `LOCATION <- (ERECTED<=4, LENGTH<=150, RIVER<=1, SPAN<=5) [RHS<=12]` | #3784, #3821, #4019 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3785 `LOCATION <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LENGTH<=100, RIVER<=11) [RHS<=12]` | #3919 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3789 `LOCATION <- (CLEAR-G<=15, ERECTED<=5, LENGTH<=80, REL-L<=0, T-OR-D<=15, TYPE<=6) [RHS<=12]` | #3985, #4032, #4055 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 12 | #3798 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=40, REL-L<=0, T-OR-D<=15, TYPE<=6) [RHS<=12]` | #3795, #3812, #3843, #3866, #3875, #3876, #3877, #3878, #3879, #3880, #3881, #3888, #3889, #3942, #3987, #3989, #3994, #4038, #4039, #4051 | a parità di distanza, si tiene la prima nell'ordine del file × 14; condizione ridondante × 6 |
| RHS=LOCATION, soglia 12 | #3943 `LOCATION <- (ERECTED<=5, LANES<=1.5, LENGTH<=100, PURPOSE<=6, TYPE<=5) [RHS<=12]` | #3797, #3832, #3992, #3996 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 12 | #3799 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=50, REL-L<=0, T-OR-D<=15, TYPE<=5) [RHS<=12]` | #3850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3801 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5) [RHS<=12]` | #3829, #3840, #3870, #3949, #3957, #3964 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3908 `LOCATION <- (LENGTH<=140, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=12]` | #3816, #3817, #3882, #3883, #3884, #3931, #3951, #3953, #3954, #3977, #4024, #4025 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 12 | #3823 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=12]` | #3894, #3903, #3910, #3961, #3973, #4009, #4027 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 12 | #3825 `LOCATION <- (ERECTED<=6, LENGTH<=150, MATERIAL<=4, RIVER<=1, SPAN<=5) [RHS<=12]` | #3914, #3963, #4041, #4042 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 12 | #4017 `LOCATION <- (ERECTED<=12, LANES<=1.5, LENGTH<=150, RIVER<=1) [RHS<=12]` | #3859 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3864 `LOCATION <- (ERECTED<=7, LENGTH<=150, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=12]` | #3865, #3972, #3993 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #4040 `LOCATION <- (ERECTED<=15, LENGTH<=110, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=5) [RHS<=12]` | #3872, #3874, #4010 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #3917 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1, SPAN<=5) [RHS<=12]` | #3995 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3921 `LOCATION <- (ERECTED<=1, LANES<=1.5, RIVER<=1, SPAN<=15) [RHS<=12]` | #3970 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #4048 `LOCATION <- (LENGTH<=100, REL-L<=1, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=12]` | #4006, #4007, #4008, #4049 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4061 `LOCATION <- (CLEAR-G<=15, LENGTH<=30, PURPOSE<=6, REL-L<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #4168, #4174 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4090 `LOCATION <- (ERECTED<=7, LENGTH<=150, REL-L<=1, RIVER<=1, TYPE<=7) [RHS<=11]` | #4062, #4072, #4079, #4091, #4134, #4136, #4150, #4169, #4181, #4189 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4063 `LOCATION <- (ERECTED<=7, ID<=1, LENGTH<=150, RIVER<=1, TYPE<=7) [RHS<=11]` | #4064, #4067, #4082, #4184 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4137 `LOCATION <- (LENGTH<=50, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=11]` | #4068, #4069, #4071, #4096, #4159, #4160, #4202, #4203, #4205 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 11 | #4145 `LOCATION <- (ID<=1, LENGTH<=40, RIVER<=11, TYPE<=6) [RHS<=11]` | #4070, #4204 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #4089 `LOCATION <- (ERECTED<=15, LENGTH<=50, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=11]` | #4073, #4112, #4139, #4153, #4163, #4201 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4086 `LOCATION <- (ERECTED<=7, LENGTH<=100, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=11]` | #4075, #4102, #4129, #4130, #4143, #4155, #4170, #4186, #4192 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 11 | #4165 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, REL-L<=0, TYPE<=6) [RHS<=11]` | #4077 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4113 `LOCATION <- (ERECTED<=1, LANES<=1.5, REL-L<=1, RIVER<=1) [RHS<=11]` | #4083, #4182, #4194, #4195 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 11 | #4140 `LOCATION <- (ERECTED<=1, ID<=1, LANES<=1.5, PURPOSE<=6, RIVER<=1) [RHS<=11]` | #4085, #4183 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #4110 `LOCATION <- (ERECTED<=7, LENGTH<=90, RIVER<=1, SPAN<=5) [RHS<=11]` | #4088, #4092, #4094, #4097, #4098, #4099, #4100, #4101, #4115, #4117, #4135, #4148, #4149, #4162, #4173, #4177, #4187 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 11 | #4093 `LOCATION <- (ERECTED<=5, LENGTH<=150, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=11]` | #4121, #4138, #4147, #4164, #4179, #4188 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 11 | #4166 `LOCATION <- (CLEAR-G<=15, LENGTH<=50, PURPOSE<=6, SPAN<=3, T-OR-D<=15, TYPE<=6) [RHS<=11]` | #4108, #4154 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #4116 `LOCATION <- (ERECTED<=4, LENGTH<=150, REL-L<=1, RIVER<=1) [RHS<=11]` | #4128, #4141, #4157, #4190, #4207 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 11 | #4167 `LOCATION <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=11]` | #4123 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4124 `LOCATION <- (ERECTED<=6, ID<=1, LENGTH<=150, RIVER<=1) [RHS<=11]` | #4142 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4127 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=50, PURPOSE<=6, REL-L<=15, T-OR-D<=15, TYPE<=6) [RHS<=11]` | #4185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4131 `LOCATION <- (ERECTED<=5, LANES<=1.5, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=11]` | #4132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4180 `LOCATION <- (LENGTH<=50, REL-L<=1, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=11]` | #4133, #4158, #4176, #4206 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 11 | #4144 `LOCATION <- (ID<=1, LENGTH<=100, RIVER<=11, TYPE<=5) [RHS<=11]` | #4146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4196 `LOCATION <- (ERECTED<=7, LANES<=1.5, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=11]` | #4197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #4244 `LOCATION <- (ERECTED<=15, LENGTH<=20, RIVER<=11) [RHS<=10]` | #4209, #4210, #4211, #4214, #4218, #4219, #4220, #4222, #4223, #4226, #4229, #4234, #4237, #4239, #4240, #4247, #4249, #4254, #4257, #4262, #4265 | condizione ridondante × 21 |
| RHS=LOCATION, soglia 10 | #4225 `LOCATION <- (ID<=3, LENGTH<=150, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=10]` | #4231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #4260 `LOCATION <- (ERECTED<=1, LANES<=1.5, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=10]` | #4243, #4261 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 10 | #4252 `LOCATION <- (ERECTED<=5, LANES<=1.5, MATERIAL<=4, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=10]` | #4253 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #4258 `LOCATION <- (ID<=2, LANES<=1.5, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=10]` | #4263 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 9 | #4281 `LOCATION <- (ERECTED<=1, ID<=1, LENGTH<=150, RIVER<=1) [RHS<=9]` | #4268, #4283, #4290 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 9 | #4284 `LOCATION <- (ERECTED<=1, LANES<=1.5, MATERIAL<=4, REL-L<=0, RIVER<=1) [RHS<=9]` | #4269, #4280, #4285, #4286 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 9 | #4279 `LOCATION <- (ERECTED<=6, LENGTH<=150, REL-L<=0, RIVER<=1) [RHS<=9]` | #4273 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 9 | #4274 `LOCATION <- (LANES<=1.5, LENGTH<=20, RIVER<=11) [RHS<=9]` | #4287 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #4296 `LOCATION <- (ERECTED<=15, ID<=2, LENGTH<=30, PURPOSE<=6, TYPE<=3) [RHS<=8]` | #4299, #4305, #4321, #4328, #4333, #4334, #4336, #4337, #4339, #4342, #4375, #4396, #4405 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4298 `LOCATION <- (LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=8]` | #4310, #4316, #4330, #4341, #4351, #4366, #4367, #4374, #4384, #4388, #4392, #4398, #4408, #4412, #4413, #4415 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4301 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=50, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=8]` | #4352, #4371, #4372, #4380, #4381, #4399, #4400, #4407 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 8 | #4346 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=8]` | #4303, #4335, #4369, #4404 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 8 | #4323 `LOCATION <- (LANES<=1.5, LENGTH<=50, RIVER<=11, TYPE<=5) [RHS<=8]` | #4306, #4344, #4387, #4394, #4402 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 8 | #4370 `LOCATION <- (ERECTED<=15, LANES<=1.5, LENGTH<=50, PURPOSE<=6, TYPE<=3) [RHS<=8]` | #4308, #4324, #4332, #4395 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 8 | #4385 `LOCATION <- (LANES<=1.5, LENGTH<=150, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=8]` | #4311, #4338 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 8 | #4349 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #4312, #4318, #4340, #4373, #4386, #4393, #4401 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4319 `LOCATION <- (ID<=1, LENGTH<=110, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #4320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4327 `LOCATION <- (CLEAR-G<=15, ERECTED<=13, LENGTH<=50, PURPOSE<=6, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=8]` | #4364, #4376, #4403 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4421 `LOCATION <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=6, REL-L<=1, SPAN<=5, TYPE<=6) [RHS<=7]` | #4438, #4446, #4456, #4549, #4565, #4607, #4699, #4752 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #4424 `LOCATION <- (LANES<=1.5, LENGTH<=40, RIVER<=1, T-OR-D<=15) [RHS<=7]` | #4422, #4423, #4426, #4469, #4481, #4492, #4514, #4560, #4571, #4608, #4612, #4648, #4662, #4685, #4703, #4720, #4734, #4745, #4768, #4793 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4425 `LOCATION <- (LANES<=1.5, LENGTH<=20, RIVER<=11, T-OR-D<=15) [RHS<=7]` | #4428, #4432, #4435, #4440, #4467, #4468, #4475, #4479, #4486, #4495, #4505, #4510, #4512, #4522, #4526, #4532, #4535, #4538, #4543, #4547, #4558, #4568, #4573, #4583, #4585, #4592, #4594, #4609, #4618, #4620, #4625, #4639, #4649, #4652, #4653, #4670, #4686, #4690, #4696, #4704, #4706, #4713, #4721, #4731, #4735, #4739, #4743, #4747, #4753, #4765, #4777, #4792, #4797 | condizione ridondante × 51; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #4615 `LOCATION <- (ERECTED<=7, LENGTH<=30, RIVER<=1) [RHS<=7]` | #4429, #4430, #4433, #4434, #4453, #4474, #4480, #4487, #4498, #4506, #4518, #4525, #4530, #4542, #4546, #4561, #4564, #4575, #4598, #4602, #4621, #4626, #4669, #4673, #4687, #4691, #4698, #4709, #4714, #4725, #4737, #4744, #4748, #4763, #4771, #4784, #4795 | condizione ridondante × 37 |
| RHS=LOCATION, soglia 7 | #4489 `LOCATION <- (LANES<=1.5, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | #4431, #4485, #4726, #4770 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #4437 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=50, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=7]` | #4449, #4578, #4664, #4758 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #4749 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, REL-L<=0, TYPE<=5) [RHS<=7]` | #4439, #4464, #4581, #4587, #4762, #4775 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 7 | #4441 `LOCATION <- (LENGTH<=40, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #4458, #4471, #4476, #4482, #4488, #4499, #4509, #4519, #4520, #4523, #4528, #4534, #4536, #4548, #4551, #4553, #4554, #4556, #4566, #4572, #4574, #4584, #4586, #4593, #4595, #4613, #4614, #4622, #4627, #4641, #4642, #4654, #4656, #4657, #4659, #4672, #4688, #4693, #4697, #4705, #4710, #4719, #4723, #4728, #4732, #4742, #4757, #4774, #4785, #4786, #4794 | condizione ridondante × 46; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LOCATION, soglia 7 | #4442 `LOCATION <- (ID<=1, LENGTH<=100, MATERIAL<=4, RIVER<=11, TYPE<=4) [RHS<=7]` | #4443, #4444, #4445, #4470, #4472, #4473, #4552, #4655, #4658, #4660, #4675, #4724, #4798, #4799 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LOCATION, soglia 7 | #4603 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=40, PURPOSE<=6, TYPE<=4) [RHS<=7]` | #4450, #4527, #4550, #4582, #4663, #4759 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 7 | #4569 `LOCATION <- (LENGTH<=100, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=7]` | #4461, #4483, #4484, #4507, #4537, #4539, #4555, #4570, #4635, #4637, #4638, #4651, #4695, #4722, #4733, #4741, #4754, #4772, #4773, #4782, #4791 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4515 `LOCATION <- (LANES<=1.5, LENGTH<=40, RIVER<=11, TYPE<=5) [RHS<=7]` | #4501, #4502, #4513, #4517, #4521, #4533, #4541, #4544, #4562, #4591, #4599, #4611, #4619, #4624, #4634, #4640, #4650, #4665, #4676, #4702, #4712, #4727, #4738, #4740, #4756, #4766, #4787 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4666 `LOCATION <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6, RIVER<=15, SPAN<=5, TYPE<=5) [RHS<=7]` | #4540, #4617, #4667, #4683, #4694, #4750, #4751, #4764 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4567 `LOCATION <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=7]` | #4604, #4711 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #5038 `LOCATION <- (ERECTED<=5, LENGTH<=30, RIVER<=1) [RHS<=6]` | #4804, #4805, #4806, #4807, #4812, #4814, #4817, #4818, #4822, #4823, #4826, #4827, #4834, #4836, #4837, #4838, #4842, #4843, #4844, #4845, #4846, #4847, #4848, #4850, #4855, #4864, #4867, #4871, #4882, #4883, #4886, #4888, #4890, #4891, #4892, #4893, #4895, #4898, #4903, #4905, #4906, #4907, #4908, #4909, #4910, #4914, #4919, #4922, #4924, #4925, #4926, #4931, #4938, #4943, #4944, #4946, #4947, #4951, #4952, #4953, #4954, #4956, #4958, #4961, #4967, #4968, #4969, #4970, #4972, #4978, #4979, #4980, #4987, #4993, #4999, #5005, #5006, #5007, #5022, #5026, #5029, #5031, #5035, #5045, #5049, #5055, #5058, #5061, #5062, #5074, #5077, #5080, #5081, #5082, #5083, #5084, #5085, #5086, #5087, #5088, #5089, #5101, #5106, #5110, #5115, #5123, #5136, #5137, #5145, #5154, #5156, #5158, #5160, #5162, #5164, #5166, #5168, #5170, #5175, #5180, #5182, #5184, #5190, #5204, #5206, #5207, #5208, #5209, #5217, #5218, #5219, #5220, #5226, #5237, #5239, #5241, #5243, #5249, #5250, #5251, #5274, #5276, #5284, #5285 | condizione ridondante × 144 |
| RHS=LOCATION, soglia 6 | #4948 `LOCATION <- (LENGTH<=70, REL-L<=0, SPAN<=5, T-OR-D<=15, TYPE<=3) [RHS<=6]` | #4832, #4849, #4854, #4862, #4869, #4889, #4900, #4904, #4916, #4945, #4949, #4960, #4985, #4990, #4991, #4998, #5009, #5028, #5033, #5036, #5054, #5073, #5076, #5092, #5093, #5095, #5099, #5102, #5112, #5117, #5125, #5126, #5130, #5144, #5146, #5155, #5179, #5181, #5183, #5187, #5191, #5194, #5227, #5230, #5238, #5240, #5242, #5246, #5260, #5261, #5275 | condizione ridondante × 48; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 6 | #5107 `LOCATION <- (LANES<=1.5, LENGTH<=70, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #4866, #5108, #5141, #5257 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #4896 `LOCATION <- (ID<=2, LENGTH<=100, REL-L<=0, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=6]` | #4868, #4877, #4901, #4932, #4962, #5094, #5096, #5127, #5128, #5195, #5197, #5231, #5277, #5278 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #4899 `LOCATION <- (ID<=1, LENGTH<=40, REL-L<=0, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=6]` | #4902, #4942, #4950, #4992, #5052, #5053, #5090, #5097, #5098, #5129, #5193, #5229, #5232 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #5113 `LOCATION <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6, RIVER<=15, SPAN<=5, TYPE<=4) [RHS<=6]` | #4935, #4936, #4964, #4986, #5042, #5118, #5142, #5143, #5228 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #4955 `LOCATION <- (ERECTED<=3, LANES<=1.5, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #4976, #5023 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #4977 `LOCATION <- (ERECTED<=15, LANES<=1.5, LENGTH<=50, REL-L<=1, RIVER<=1) [RHS<=6]` | #4988, #5004, #5014, #5025, #5027, #5030, #5032, #5037, #5047, #5050, #5072, #5075, #5091, #5104, #5109, #5133, #5157, #5159, #5161, #5163, #5165, #5167, #5169, #5172, #5189, #5192, #5211, #5222, #5244, #5254 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 5 | #5348 `LOCATION <- (LANES<=1.5, LENGTH<=20, REL-L<=1, RIVER<=11) [RHS<=5]` | #5290, #5294, #5295, #5299, #5304, #5309, #5312, #5315, #5319, #5321, #5330, #5333, #5334, #5335, #5336, #5339, #5340, #5343, #5347, #5356, #5359, #5361, #5363, #5364, #5372, #5378, #5379, #5384, #5385, #5386, #5389, #5392, #5393, #5394, #5396, #5400, #5402, #5403, #5405, #5406, #5407, #5409, #5410, #5411, #5415, #5416, #5417, #5420, #5421, #5422, #5424, #5425, #5428, #5435, #5438, #5442, #5444, #5446, #5448, #5449, #5451, #5452, #5455, #5456, #5457, #5459, #5460, #5461, #5463, #5465, #5468 | condizione ridondante × 68; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 5 | #5429 `LOCATION <- (CLEAR-G<=15, LENGTH<=30, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=5]` | #5307, #5369, #5418, #5467 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #5436 `LOCATION <- (ERECTED<=1, ID<=1, LANES<=1.5, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=5]` | #5342, #5414, #5433, #5434 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 4 | #5486 `LOCATION <- (ERECTED<=13, LENGTH<=20, RIVER<=11) [RHS<=4]` | #5469, #5470, #5473, #5474, #5475, #5477, #5478, #5482, #5483, #5492, #5493, #5494, #5496, #5499, #5500, #5501, #5502, #5505, #5506, #5507, #5508, #5509, #5513, #5514, #5519, #5520, #5521, #5522, #5523, #5524, #5525, #5526, #5528, #5530, #5532, #5534, #5537, #5540, #5547, #5549, #5551, #5552, #5553, #5555, #5556, #5557, #5558, #5563, #5564, #5565, #5566, #5570, #5571, #5572, #5573, #5574, #5575, #5576, #5577, #5578, #5579, #5581, #5586, #5588, #5590, #5592, #5595, #5597, #5598, #5599, #5600, #5601, #5603, #5604, #5605, #5607, #5615, #5617, #5618, #5619, #5621, #5623, #5624, #5627, #5628, #5629, #5630, #5631, #5632, #5633, #5638, #5640, #5642, #5643, #5645, #5646, #5647, #5650, #5652, #5653, #5654, #5656, #5657, #5658, #5661, #5662, #5663, #5665, #5666, #5667, #5668, #5670, #5671, #5673, #5674, #5675, #5679, #5681, #5683, #5684, #5686, #5687, #5688, #5689, #5690, #5691, #5692, #5694, #5695, #5704, #5705, #5707, #5709, #5712, #5713, #5715, #5718, #5720, #5727, #5728, #5729, #5731, #5732, #5734, #5736, #5737, #5738, #5740, #5741, #5742, #5743, #5744, #5745, #5746, #5747, #5748, #5754, #5755, #5756, #5757, #5758, #5759, #5764, #5765, #5766, #5767, #5768, #5769, #5770, #5771, #5772, #5773, #5774, #5775, #5776, #5777, #5778, #5780, #5782, #5783, #5784, #5785, #5786, #5787, #5788, #5789, #5791, #5792, #5793, #5803, #5805, #5807, #5808, #5809, #5810, #5812, #5814, #5816 | condizione ridondante × 197; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #5562 `LOCATION <- (ERECTED<=13, LANES<=1.5, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=4]` | #5476, #5495, #5538, #5546, #5548, #5550, #5580, #5587, #5589, #5591, #5593, #5596, #5606, #5622, #5634, #5635, #5639, #5641, #5649, #5651, #5655, #5660, #5680, #5682, #5696, #5706, #5714, #5716, #5733, #5735, #5739, #5779, #5781, #5790, #5801, #5802, #5804, #5806 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=ERECTED, soglia 15 | #6386 `ERECTED <- (ID<=1, LENGTH<=20, LOCATION<=4, REL-L<=0) [RHS<=15]` | #6379, #6389, #6414, #6424, #6428, #6430, #6461, #6462, #6474, #6476, #6561, #6573, #6574, #6579, #6580, #6584, #6586, #6603, #6606, #6607, #6646, #6647, #6654, #6663, #6664, #6673 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=ERECTED, soglia 15 | #6660 `ERECTED <- (ID<=1, LENGTH<=20, LOCATION<=1) [RHS<=15]` | #6388, #6407, #6429, #6431, #6432, #6433, #6460, #6508, #6516, #6560, #6571, #6585, #6593, #6602, #6605, #6611, #6652, #6653 | condizione ridondante × 18 |
| RHS=ERECTED, soglia 15 | #6544 `ERECTED <- (CLEAR-G<=15, LENGTH<=40, LOCATION<=0, PURPOSE<=6, SPAN<=5) [RHS<=15]` | #6396, #6468, #6535, #6536, #6555, #6569, #6590, #6591 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=ERECTED, soglia 15 | #6400 `ERECTED <- (CLEAR-G<=15, ID<=1, LENGTH<=150, LOCATION<=0, SPAN<=5, T-OR-D<=15) [RHS<=15]` | #6403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=ERECTED, soglia 15 | #6477 `ERECTED <- (ID<=1, LENGTH<=30, LOCATION<=3, TYPE<=5) [RHS<=15]` | #6415, #6419, #6427, #6438, #6440, #6445, #6446, #6457, #6463, #6493, #6495, #6497, #6498, #6512, #6541, #6581, #6583, #6587, #6595, #6608, #6617, #6622, #6636, #6642, #6655 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 8 | #6682 `PURPOSE <- (T-OR-D<=15) [RHS<=8]` | #6681, #6683, #6686, #6687, #6688, #6690, #6691 | sbilanciata × 7 |
| RHS=PURPOSE, soglia 7 | #6693 `PURPOSE <- (ERECTED<=6, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=7]` | #6694, #6867 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6696 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #6709, #6745, #6866, #6886 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6697 `PURPOSE <- (LENGTH<=40, SPAN<=5, TYPE<=4) [RHS<=7]` | #6740 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6738 `PURPOSE <- (ERECTED<=14, LENGTH<=150, TYPE<=3) [RHS<=7]` | #6699, #6700, #6775, #6796, #6804, #6808, #6911 | condizione ridondante × 7 |
| RHS=PURPOSE, soglia 7 | #6800 `PURPOSE <- (ERECTED<=15, LOCATION<=2, MATERIAL<=2, SPAN<=15) [RHS<=7]` | #6702 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6799 `PURPOSE <- (ERECTED<=14, LOCATION<=15, MATERIAL<=2, SPAN<=15) [RHS<=7]` | #6703, #6764 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6834 `PURPOSE <- (CLEAR-G<=15, ERECTED<=3, LOCATION<=9) [RHS<=7]` | #6704, #6707, #6729, #6749, #6760, #6773, #6777, #6785, #6827, #6836, #6845, #6856, #6864, #6879, #6903 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #6902 `PURPOSE <- (ERECTED<=6, LOCATION<=15, SPAN<=3) [RHS<=7]` | #6705, #6774, #6787, #6798 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #6712 `PURPOSE <- (ERECTED<=6, LENGTH<=150, SPAN<=3) [RHS<=7]` | #6743, #6865, #6877 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6713 `PURPOSE <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=7]` | #6754, #6871 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6771 `PURPOSE <- (ERECTED<=14, MATERIAL<=2, RIVER<=11, SPAN<=15) [RHS<=7]` | #6715, #6895 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6716 `PURPOSE <- (ERECTED<=15, LENGTH<=150, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #6756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6854 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #6718, #6720, #6747, #6748, #6759, #6784, #6795, #6826, #6837, #6838, #6843, #6885 | condizione ridondante × 12 |
| RHS=PURPOSE, soglia 7 | #6723 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #6726, #6832, #6853 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #6724 `PURPOSE <- (ERECTED<=3, LOCATION<=7, MATERIAL<=4) [RHS<=7]` | #6891 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6725 `PURPOSE <- (ERECTED<=4, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #6730, #6816, #6819, #6820, #6900, #6901 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #6728 `PURPOSE <- (ERECTED<=3, ID<=1, RIVER<=11, T-OR-D<=15) [RHS<=7]` | #6789, #6806, #6812, #6846, #6849, #6874 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 7 | #6880 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=9, REL-L<=0) [RHS<=7]` | #6731, #6918 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6732 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #6781, #6792 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6922 `PURPOSE <- (ERECTED<=2, LENGTH<=80) [RHS<=7]` | #6736, #6741, #6868, #6888, #6889 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 7 | #6914 `PURPOSE <- (ERECTED<=4, RIVER<=11, SPAN<=5) [RHS<=7]` | #6746, #6770, #6835, #6839, #6878, #6896, #6915 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6758 `PURPOSE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #6767, #6870, #6908 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6762 `PURPOSE <- (ERECTED<=1, ID<=1, MATERIAL<=4) [RHS<=7]` | #6766, #6810, #6859, #6906 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #6778 `PURPOSE <- (ERECTED<=2, RIVER<=11, TYPE<=7) [RHS<=7]` | #6788, #6831 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6783 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #6813, #6909, #6919 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #6876 `PURPOSE <- (ERECTED<=2, ID<=1, RIVER<=11) [RHS<=7]` | #6790, #6811, #6848 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6842 `PURPOSE <- (ERECTED<=15, LOCATION<=2, SPAN<=15, TYPE<=5) [RHS<=7]` | #6793 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6841 `PURPOSE <- (ERECTED<=14, LOCATION<=15, SPAN<=15, TYPE<=5) [RHS<=7]` | #6794, #6892, #6894 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6805 `PURPOSE <- (ERECTED<=4, ID<=1, RIVER<=11, SPAN<=5) [RHS<=7]` | #6807, #6828, #6847, #6872, #6873, #6875 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6830 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=11) [RHS<=7]` | #6893 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6887 `PURPOSE <- (LENGTH<=40, REL-L<=1, TYPE<=4) [RHS<=7]` | #6850 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6857 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #6851 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #6946 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, TYPE<=7) [RHS<=6]` | #6938, #6941, #6950, #6955, #6960 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #6965 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #6966, #6975, #6976, #6981, #6982, #6983, #6984, #6985, #6987, #6989, #6991, #6992, #6993 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7428 `PURPOSE <- (ERECTED<=9, LENGTH<=90, LOCATION<=5, MATERIAL<=2, T-OR-D<=15) [RHS<=0]` | #7004, #7005, #7009, #7012, #7090, #7099, #7292, #7413, #7414, #7527, #7590, #7591, #7592, #7659, #7660, #7721, #7724, #7733, #7734, #7750, #7751 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7042 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #7010, #7044, #7045, #7047, #7054, #7055, #7063, #7065, #7073, #7075, #7139, #7143, #7145, #7147, #7150, #7151, #7152, #7153, #7156, #7187, #7226, #7227, #7228, #7241, #7317, #7318, #7344, #7372, #7412, #7416, #7417, #7439, #7440, #7441, #7442, #7444, #7445, #7452, #7457, #7469, #7470, #7471, #7472, #7473, #7474, #7475, #7534, #7587, #7588, #7597, #7599, #7600, #7606, #7607, #7615, #7616, #7629, #7630, #7675, #7683, #7684, #7763, #7764, #7766, #7776, #7778, #7779, #7780, #7781, #7823, #7824, #7828 | condizione ridondante × 71; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7319 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=9, T-OR-D<=15) [RHS<=0]` | #7058, #7672, #7732 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #7222 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=5, MATERIAL<=4, REL-L<=1, T-OR-D<=15) [RHS<=0]` | #7768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7506 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #7408, #7455, #7693 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #7507 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #7454, #7456, #7767 | condizione ridondante × 3 |
| RHS=LENGTH, soglia 0 | #8056 `LENGTH <- (ERECTED<=15, LOCATION<=0, MATERIAL<=2, PURPOSE<=6, T-OR-D<=15) [RHS<=0]` | #8057, #8084, #8097, #8120 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=LANES, soglia 1 | #8236 `LANES <- (ERECTED<=15, LENGTH<=20, RIVER<=11, T-OR-D<=15, TYPE<=7) [RHS<=1]` | #8307, #8419, #8523, #8524, #8649 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 1 | #8318 `LANES <- (CLEAR-G<=15, ERECTED<=9, LENGTH<=70, LOCATION<=6) [RHS<=1]` | #8536, #8603, #8638, #8639, #8642 | condizione ridondante × 5 |
| RHS=LANES, soglia 1 | #8320 `LANES <- (CLEAR-G<=15, ERECTED<=4, LENGTH<=70, LOCATION<=10) [RHS<=1]` | #8440, #8643, #8659, #8723, #8726 | condizione ridondante × 5 |
| RHS=LANES, soglia 1 | #8323 `LANES <- (CLEAR-G<=15, ERECTED<=5, LENGTH<=30, LOCATION<=15) [RHS<=1]` | #8644, #8724 | condizione ridondante × 2 |
| RHS=LANES, soglia 1 | #8388 `LANES <- (CLEAR-G<=15, ERECTED<=13, LENGTH<=140, LOCATION<=6, SPAN<=5) [RHS<=1]` | #8389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8730 `LANES <- (ERECTED<=13, LOCATION<=0, T-OR-D<=15) [RHS<=1]` | #8545, #8605, #8614 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #9886 `LANES <- (CLEAR-G<=15, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #8782, #8843, #8893, #8894, #8924, #8925, #9178, #9590, #9761, #9801, #10014, #10035, #10113, #10258 | condizione ridondante × 14 |
| RHS=LANES, soglia 0 | #9689 `LANES <- (CLEAR-G<=15, ERECTED<=9, LENGTH<=90, LOCATION<=6, TYPE<=5) [RHS<=0]` | #8810, #8825, #8826, #8867, #8868, #8884, #8885, #8968, #9014, #9015, #9393, #9394, #9395, #9396, #9397, #9398, #9399, #9472, #9545, #9667, #9668, #9669, #9670, #9690, #9691, #9692, #9764, #9765, #9766, #9767, #9768, #9769, #9775, #9776, #9777, #9778, #9793, #9842, #9858, #9883, #9884, #9922, #9974, #10020, #10021, #10068, #10069, #10070, #10071, #10146, #10283, #10289, #10411, #10413, #10416 | condizione ridondante × 48; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=LANES, soglia 0 | #8920 `LANES <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #9031, #9370, #9474 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #9161 `LANES <- (ERECTED<=15, LENGTH<=20, MATERIAL<=2, RIVER<=11, T-OR-D<=15) [RHS<=0]` | #9017, #9162, #9197, #9685, #9865, #10091, #10229, #10314 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #9019 `LANES <- (CLEAR-G<=15, ERECTED<=1, ID<=1, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=0]` | #9051, #9433, #9662, #9663, #9779, #9914, #10012, #10080 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #9077 `LANES <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=30, LOCATION<=15) [RHS<=0]` | #9078, #9408, #9597 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #10423 `LANES <- (ERECTED<=13, LOCATION<=0, PURPOSE<=7, T-OR-D<=15) [RHS<=0]` | #9227, #9473, #9746, #10424 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10908 `CLEAR-G <- (ERECTED<=11, LENGTH<=0) [RHS<=0]` | #10462, #10473, #10474, #10483, #10500, #10517, #10518, #10531, #10587, #10590, #10591, #10596, #10601, #10603, #10659, #10714, #10725, #10726, #10733, #10748, #10751, #10773, #10796, #10849, #10853, #10855, #10861, #10879, #10898, #10909, #10929, #10943, #10975, #11012, #11079, #11080, #11081, #11082, #11090, #11108 | condizione ridondante × 40 |
| RHS=CLEAR-G, soglia 0 | #10463 `CLEAR-G <- (ERECTED<=15, LENGTH<=40, T-OR-D<=15, TYPE<=3) [RHS<=0]` | #10792, #10934 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10655 `CLEAR-G <- (ID<=1, LANES<=1.5, LOCATION<=1, TYPE<=4) [RHS<=0]` | #10467, #10476, #10683, #10740, #10774, #10775, #10786, #10799, #10804, #10805, #10889, #10890, #10940, #10983, #11056, #11091, #11095, #11100, #11141 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #10472 `CLEAR-G <- (LENGTH<=20, LOCATION<=0, TYPE<=7) [RHS<=0]` | #10508, #10581, #10618, #10622, #10698, #10699, #10789, #10833, #10834, #10838, #10839, #10865, #10866, #10868, #10869, #10912, #10914, #10936, #10941, #10966, #10968, #10969, #10970, #10972, #10996, #11015, #11086, #11094, #11173, #11178, #11224, #11225, #11229 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10496 `CLEAR-G <- (ERECTED<=15, LENGTH<=70, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #10497, #10498, #10499, #10505, #10538, #10539, #10555, #10583, #10586, #10592, #10606, #10608, #10609, #10636, #10671, #10672, #10702, #10703, #10708, #10744, #10784, #10790, #10858, #10860, #10874, #10959, #10984, #11005, #11006, #11009, #11010, #11101, #11112, #11128, #11132, #11133, #11139, #11193, #11194, #11197, #11198, #11203, #11208, #11223, #11230 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 19 |
| RHS=CLEAR-G, soglia 0 | #10502 `CLEAR-G <- (ERECTED<=15, LANES<=1.5, LENGTH<=70, MATERIAL<=4, RIVER<=1) [RHS<=0]` | #10681, #10813, #10814, #10978, #11149 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10504 `CLEAR-G <- (LENGTH<=50, LOCATION<=15, REL-L<=0, T-OR-D<=15, TYPE<=7) [RHS<=0]` | #10527, #10629, #10809, #11145 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10850 `CLEAR-G <- (ERECTED<=2, LENGTH<=30, REL-L<=1) [RHS<=0]` | #10506, #10526, #10568, #10589, #10593, #10602, #10612, #10693, #10728, #10730, #10747, #10749, #10797, #10798, #10854, #10863, #10873, #10894, #10939, #10974, #10980, #10982, #10988, #10991, #10992, #11084, #11085, #11170, #11217, #11218 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10976 `CLEAR-G <- (ERECTED<=13, ID<=1, LENGTH<=30, TYPE<=6) [RHS<=0]` | #10507, #10588, #10711 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #10543 `CLEAR-G <- (ERECTED<=15, LENGTH<=40, LOCATION<=7, TYPE<=5) [RHS<=0]` | #10510, #10511, #10548, #10610, #10631, #10635, #10638, #10640, #10668, #10670, #10737, #10738, #10742, #10743, #10754, #10793, #10794, #10806, #10910, #10913, #10915, #10947, #10958, #10964, #10967, #10998, #11034, #11042, #11131, #11174, #11175, #11176, #11227 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 16 |
| RHS=CLEAR-G, soglia 0 | #10597 `CLEAR-G <- (ID<=1, LENGTH<=40, LOCATION<=7, MATERIAL<=4) [RHS<=0]` | #10521, #10522, #10533, #10584, #10585, #10619, #10620, #10621, #10657, #10661, #10663, #10691, #10701, #10715, #10716, #10724, #10736, #10781, #10811, #10812, #10882, #10903, #10904, #10905, #10918, #10919, #10920, #10926, #10928, #10933, #10944, #10955, #10986, #11003, #11014, #11028, #11029, #11049, #11103, #11105, #11113, #11114, #11129, #11155, #11180, #11181, #11182, #11199, #11200, #11213 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 13 |
| RHS=CLEAR-G, soglia 0 | #10630 `CLEAR-G <- (LENGTH<=40, PURPOSE<=6, REL-L<=0, RIVER<=11, T-OR-D<=15) [RHS<=0]` | #10528, #11146 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10649 `CLEAR-G <- (ERECTED<=7, LENGTH<=40, LOCATION<=7) [RHS<=0]` | #10549, #10675, #10922, #10923, #11031, #11134, #11135, #11136 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10551 `CLEAR-G <- (ID<=1, LENGTH<=70, RIVER<=1, SPAN<=5, T-OR-D<=15) [RHS<=0]` | #10782, #10783 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10727 `CLEAR-G <- (ERECTED<=13, LANES<=0.9, LENGTH<=40, TYPE<=6) [RHS<=0]` | #10569, #10750, #10862, #10864, #10899, #10938, #11107 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #10604 `CLEAR-G <- (LANES<=1.5, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #11025 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10732 `CLEAR-G <- (LENGTH<=40, LOCATION<=15, MATERIAL<=4, PURPOSE<=6, T-OR-D<=15) [RHS<=0]` | #10611, #10739, #10759, #10760, #10877, #10927, #11018, #11019, #11166 | condizione ridondante × 5; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10642 `CLEAR-G <- (LENGTH<=30, LOCATION<=3, MATERIAL<=4, T-OR-D<=15) [RHS<=0]` | #10787 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #11083 `CLEAR-G <- (ERECTED<=7, LENGTH<=30, TYPE<=6) [RHS<=0]` | #10729 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10816 `CLEAR-G <- (LANES<=1.5, LENGTH<=70, MATERIAL<=4, RIVER<=13, TYPE<=5) [RHS<=0]` | #10917, #10949 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10821 `CLEAR-G <- (LANES<=1.5, LENGTH<=70, MATERIAL<=4, RIVER<=1, T-OR-D<=15) [RHS<=0]` | #10822, #11177 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10987 `CLEAR-G <- (ID<=1, LENGTH<=70, LOCATION<=15, REL-L<=0, T-OR-D<=15) [RHS<=0]` | #11222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11755 `T-OR-D <- (CLEAR-G<=15, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #11994 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11777 `T-OR-D <- (CLEAR-G<=15, ID<=1, LENGTH<=40, REL-L<=1, RIVER<=15) [RHS<=0]` | #11835 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #12022 `MATERIAL <- (ERECTED<=6, LOCATION<=14) [RHS<=5]` | #12021 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #12024 `MATERIAL <- (T-OR-D<=15) [RHS<=5]` | #12025, #12028 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #12031 `MATERIAL <- (ID<=2, LOCATION<=2, REL-L<=0) [RHS<=5]` | #12035 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #12036 `MATERIAL <- (CLEAR-G<=15, ID<=1, LOCATION<=2) [RHS<=5]` | #12033 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12200 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #12041, #12513, #12514 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12347 `MATERIAL <- (ERECTED<=7, LENGTH<=20) [RHS<=3]` | #12043, #12151, #12152, #12155, #12234, #12296, #12336, #12348 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12408 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, REL-L<=0) [RHS<=3]` | #12046, #12094, #12186, #12498, #12581 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #12055 `MATERIAL <- (ERECTED<=15, LENGTH<=70, PURPOSE<=6, RIVER<=11) [RHS<=3]` | #12079, #12082, #12096, #12097, #12098, #12345, #12510, #12546 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12057 `MATERIAL <- (ERECTED<=3, ID<=1, LANES<=1.5, LENGTH<=150) [RHS<=3]` | #12059, #12100, #12110, #12116, #12175, #12305, #12335 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #12233 `MATERIAL <- (ERECTED<=3, LANES<=1.5, LENGTH<=80) [RHS<=3]` | #12060, #12326, #12450, #12487 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #12091 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #12062, #12137, #12140, #12201, #12253, #12254, #12255, #12361, #12594 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 3 | #12075 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #12449 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12460 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=120) [RHS<=3]` | #12076, #12178, #12371, #12534, #12540 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #12597 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, TYPE<=7) [RHS<=3]` | #12099 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12235 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=140) [RHS<=3]` | #12108, #12566, #12567 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12441 `MATERIAL <- (ERECTED<=6, LENGTH<=150, REL-L<=0, RIVER<=11) [RHS<=3]` | #12115, #12148, #12265, #12477, #12550, #12552 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #12374 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, SPAN<=5) [RHS<=3]` | #12119, #12273, #12293, #12569, #12570 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #12120 `MATERIAL <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=20) [RHS<=3]` | #12453 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12136 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=40, REL-L<=0) [RHS<=3]` | #12364 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12146 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, REL-L<=1, RIVER<=11) [RHS<=3]` | #12267, #12319, #12322 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #12238 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, PURPOSE<=6, RIVER<=11, SPAN<=3) [RHS<=3]` | #12158, #12159, #12160, #12161, #12162, #12163, #12208, #12239, #12422, #12423, #12556 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12355 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=1) [RHS<=3]` | #12181, #12196, #12282, #12391, #12448, #12467, #12468, #12469, #12585, #12586, #12587 | condizione ridondante × 11 |
| RHS=MATERIAL, soglia 3 | #12217 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=150, TYPE<=7) [RHS<=3]` | #12545 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12236 `MATERIAL <- (ERECTED<=12, LANES<=0.9, LENGTH<=150) [RHS<=3]` | #12568 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12325 `MATERIAL <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=70, PURPOSE<=6, REL-L<=15) [RHS<=3]` | #12463 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12509 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=150, RIVER<=11) [RHS<=3]` | #12390 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12659 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=4, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #12603, #12660, #12662, #12818, #12923, #12924, #12996, #12997, #12998, #13161, #13387, #13388 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #12943 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=150, TYPE<=5) [RHS<=0]` | #12604, #12701, #12736, #12737, #12738, #12831, #12847, #12882, #12945, #12946, #13039, #13085, #13125, #13128, #13130, #13131, #13145, #13181, #13183, #13232, #13233, #13234, #13349, #13422 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #12610 `MATERIAL <- (ERECTED<=0, LENGTH<=150, SPAN<=3) [RHS<=0]` | #12611, #12794, #12795, #12920, #12941, #12944, #12987, #13064, #13071, #13123, #13275, #13351, #13353, #13357, #13378, #13438, #13447, #13449, #13481 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 0 | #12985 `MATERIAL <- (ERECTED<=2, LANES<=0.9, LENGTH<=150) [RHS<=0]` | #12612, #12655, #12746, #12748, #12771, #12782, #12986, #13073, #13122, #13265, #13296, #13453 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12916 `MATERIAL <- (CLEAR-G<=15, LOCATION<=0, REL-L<=0, TYPE<=4) [RHS<=0]` | #12622, #12623, #12885, #12886, #12895, #12988, #13471 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #13415 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=130, TYPE<=5) [RHS<=0]` | #12651, #12652, #12741, #12786, #12880, #13120, #13121, #13170, #13355, #13356, #13409, #13410, #13416 | condizione ridondante × 11; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13235 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #12656, #13270, #13271, #13457 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13160 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #12674, #12792, #12796, #12879, #13021, #13022, #13023, #13276, #13277, #13286, #13426 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12832 `MATERIAL <- (ERECTED<=13, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #12681, #12682, #12747, #12769, #12779, #12780, #12783, #12833, #12839, #12840, #12841, #12869, #12928, #13062, #13112, #13262 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12881 `MATERIAL <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=150, TYPE<=5) [RHS<=0]` | #12690, #12983, #12984, #13076, #13158, #13238, #13278 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #13140 `MATERIAL <- (ERECTED<=1, LENGTH<=150, RIVER<=11) [RHS<=0]` | #12700, #12784, #12866, #12868, #13038, #13259, #13292, #13293, #13382, #13425, #13472 | condizione ridondante × 11 |
| RHS=MATERIAL, soglia 0 | #13480 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, TYPE<=5) [RHS<=0]` | #12742, #13185, #13354 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #12768 `MATERIAL <- (ERECTED<=6, LANES<=0.9, LENGTH<=150, REL-L<=15) [RHS<=0]` | #12749, #12770, #12778, #12781, #12808, #12870, #12901, #13013 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12776 `MATERIAL <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=20, RIVER<=11, SPAN<=5) [RHS<=0]` | #12757, #12758, #12811, #12812, #12989, #13041, #13042, #13043, #13228, #13229, #13230 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #13058 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #12859, #13011, #13242, #13243, #13455, #13456, #13458 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #13113 `MATERIAL <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=70, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #13204 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13638 `SPAN <- (LANES<=0.9, LOCATION<=0, MATERIAL<=2, T-OR-D<=15) [RHS<=6]` | #13489, #13503, #13545, #13565, #13678, #13680, #13696 | condizione ridondante × 7 |
| RHS=SPAN, soglia 6 | #13490 `SPAN <- (ERECTED<=15, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=15) [RHS<=6]` | #13541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13560 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #13493, #13511, #13512, #13515, #13525, #13533, #13569, #13643, #13644, #13656, #13688, #13703, #13720 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13498 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=1) [RHS<=6]` | #13499, #13502, #13522, #13550, #13554, #13585, #13597, #13604, #13619, #13621, #13649, #13675, #13699, #13724 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13501 `SPAN <- (ID<=1, LENGTH<=150, PURPOSE<=6, TYPE<=7) [RHS<=6]` | #13557 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13505 `SPAN <- (LENGTH<=40, PURPOSE<=6, RIVER<=11) [RHS<=6]` | #13535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13618 `SPAN <- (ERECTED<=5, ID<=1, LANES<=0.9, LOCATION<=3, REL-L<=1) [RHS<=6]` | #13506 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13629 `SPAN <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=15) [RHS<=6]` | #13507, #13561, #13562, #13574, #13635, #13671 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13588 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=2, T-OR-D<=15) [RHS<=6]` | #13508, #13576, #13658, #13693, #13694, #13701 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #13509 `SPAN <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #13529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13527 `SPAN <- (ERECTED<=6, LANES<=1.5, LOCATION<=3, PURPOSE<=6, RIVER<=13, T-OR-D<=15) [RHS<=6]` | #13570, #13590, #13648 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13721 `SPAN <- (ERECTED<=3, LENGTH<=90) [RHS<=6]` | #13532, #13534, #13566, #13579, #13584, #13642, #13702, #13704, #13722 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13711 `SPAN <- (ERECTED<=13, LENGTH<=80, PURPOSE<=6) [RHS<=6]` | #13543, #13567, #13713 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13551 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=4, RIVER<=11, T-OR-D<=15, TYPE<=5) [RHS<=6]` | #13676 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13553 `SPAN <- (CLEAR-G<=15, LOCATION<=0, PURPOSE<=5, T-OR-D<=15, TYPE<=7) [RHS<=6]` | #13610 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13715 `SPAN <- (LENGTH<=150, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #13558, #13595 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13571 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=15) [RHS<=6]` | #13695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13596 `SPAN <- (LOCATION<=0, MATERIAL<=4, PURPOSE<=7, T-OR-D<=15, TYPE<=7) [RHS<=6]` | #13640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13655 `SPAN <- (ID<=1, LENGTH<=90, T-OR-D<=15, TYPE<=7) [RHS<=6]` | #13687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13657 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=3, REL-L<=1, RIVER<=13) [RHS<=6]` | #13673 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13660 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=4, REL-L<=1, RIVER<=11) [RHS<=6]` | #13674 | condizione ridondante × 1 |
| RHS=SPAN, soglia 4 | #13729 `SPAN <- (ERECTED<=1, ID<=1, LENGTH<=70) [RHS<=4]` | #13726, #13727, #13730, #13731, #13732 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #13734 `SPAN <- (ERECTED<=13, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=15) [RHS<=0]` | #13809, #13853, #13997 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #13954 `SPAN <- (ERECTED<=3, LOCATION<=1, REL-L<=0, T-OR-D<=15, TYPE<=4) [RHS<=0]` | #13752, #13863, #13907, #13974, #13975, #13976, #13977, #13995, #14024, #14025, #14026, #14101, #14102, #14103, #14127, #14158, #14182 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=SPAN, soglia 0 | #13941 `SPAN <- (ERECTED<=2, LENGTH<=70, LOCATION<=15) [RHS<=0]` | #13756, #13757, #13758, #13791, #13793, #13794, #13816, #13832, #13833, #13835, #13836, #13849, #13851, #13871, #13887, #13895, #13918, #13999, #14007, #14009, #14018, #14020, #14051, #14056, #14068, #14069, #14070, #14071, #14094, #14110, #14120, #14121, #14146, #14180, #14186, #14187, #14188, #14189, #14190 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #14093 `SPAN <- (ERECTED<=2, LANES<=1.5, LENGTH<=80) [RHS<=0]` | #13781, #13798, #13803, #13877, #13878, #13962, #13968, #14057, #14095, #14160 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #13896 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=12, T-OR-D<=15) [RHS<=0]` | #14060, #14154 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14205 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #14344, #14435, #14446 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14206 `REL-L <- (CLEAR-G<=15, LENGTH<=10, RIVER<=11) [RHS<=2]` | #14226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14211 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14251 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=12, T-OR-D<=15, TYPE<=7) [RHS<=2]` | #14212, #14293, #14406 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14260 `REL-L <- (ERECTED<=8, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14215, #14216, #14248, #14362, #14434, #14454, #14479, #14483, #14484, #14489, #14526 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14224 `REL-L <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #14227, #14403, #14419, #14420 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14225 `REL-L <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=12) [RHS<=2]` | #14416 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14228 `REL-L <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=70, RIVER<=11) [RHS<=2]` | #14359, #14360, #14393 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #14234 `REL-L <- (ERECTED<=15, LOCATION<=0, MATERIAL<=4) [RHS<=2]` | #14505 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14426 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=15) [RHS<=2]` | #14235, #14237, #14263, #14264, #14302, #14338, #14339, #14348, #14354, #14355, #14372, #14373, #14394, #14407, #14412, #14414, #14470, #14503, #14504, #14525, #14528, #14529, #14530 | condizione ridondante × 23 |
| RHS=REL-L, soglia 2 | #14246 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=2]` | #14265, #14307, #14415, #14417, #14480 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14252 `REL-L <- (ERECTED<=8, ID<=1, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14357, #14371, #14471, #14482 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14261 `REL-L <- (ERECTED<=14, LOCATION<=3, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14283, #14433 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14418 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=110, LOCATION<=13) [RHS<=2]` | #14262, #14347, #14516, #14551 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14518 `REL-L <- (ERECTED<=5, LOCATION<=1) [RHS<=2]` | #14287, #14507, #14552 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14314 `REL-L <- (CLEAR-G<=15, LENGTH<=70, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14317 `REL-L <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #14318 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14345 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=7, T-OR-D<=15) [RHS<=2]` | #14541, #14550 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14427 `REL-L <- (CLEAR-G<=15, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #14349, #14428, #14481, #14559 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14382 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=150, RIVER<=11, SPAN<=5) [RHS<=2]` | #14448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14399 `REL-L <- (CLEAR-G<=15, LANES<=1.5, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14441 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, RIVER<=11) [RHS<=2]` | #14545, #14546 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14506 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=15) [RHS<=2]` | #14464 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14891 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, SPAN<=5) [RHS<=1]` | #14572, #14775, #15022 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #15072 `REL-L <- (ERECTED<=5, LOCATION<=1, TYPE<=5) [RHS<=1]` | #14621, #14622, #14624, #14662, #14715, #14718, #14719, #14811, #14812, #14973, #14974, #14997, #15039, #15041, #15103 | condizione ridondante × 15 |
| RHS=REL-L, soglia 1 | #15097 `REL-L <- (ERECTED<=11, LOCATION<=0) [RHS<=1]` | #14762, #14778, #15074 | condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #15190 `REL-L <- (ERECTED<=13, LOCATION<=0, MATERIAL<=4) [RHS<=0]` | #15193, #15202, #15343, #15352, #15665, #15685, #15687, #15693, #15699, #15701, #15835, #15841, #15886, #16168, #16191 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 0 | #15374 `REL-L <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=20, LOCATION<=1) [RHS<=0]` | #15376, #16031, #16162, #16163 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #16020 `REL-L <- (CLEAR-G<=15, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #15697, #15698 | condizione ridondante × 2 |
| RHS=TYPE, soglia 8 | #16215 `TYPE <- (T-OR-D<=15) [RHS<=8]` | #16218, #16231 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #16226 `TYPE <- (CLEAR-G<=15, ID<=1, LOCATION<=2) [RHS<=8]` | #16223 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16769 `TYPE <- (ERECTED<=0, LENGTH<=150) [RHS<=7]` | #16239, #16260, #16322, #16349, #16474, #16475, #16476, #16527, #16531, #16535, #16536, #16560, #16561, #16578, #16724, #16725, #16726, #16727, #16739, #16770, #16771 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16249 `TYPE <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=8) [RHS<=7]` | #16241, #16256, #16257, #16261, #16271, #16272, #16274, #16275, #16293, #16295, #16327, #16328, #16340, #16342, #16343, #16344, #16355, #16363, #16370, #16375, #16405, #16412, #16434, #16436, #16437, #16438, #16470, #16473, #16481, #16505, #16506, #16508, #16517, #16528, #16529, #16530, #16542, #16543, #16571, #16613, #16614, #16615, #16621, #16622, #16633, #16634, #16636, #16637, #16662, #16663, #16664, #16690, #16692, #16748, #16768 | condizione ridondante × 55 |
| RHS=TYPE, soglia 7 | #16430 `TYPE <- (CLEAR-G<=15, ERECTED<=8, LENGTH<=150, LOCATION<=2) [RHS<=7]` | #16280, #16439, #16522, #16547, #16553, #16585, #16693, #16742, #16743 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #16485 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #16591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16797 `TYPE <- (CLEAR-G<=15, ERECTED<=13, LENGTH<=20, RIVER<=11) [RHS<=6]` | #16786, #16787, #16798, #16907, #16919, #16920, #16921, #17054, #17055, #17056, #17058, #17060, #17092, #17093, #17154, #17202, #17203, #17212, #17217, #17218, #17324, #17423, #17425, #17426, #17492, #17511 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 6 | #16809 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #16859, #16871, #16902, #16936, #17051, #17211, #17294, #17355 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #17155 `TYPE <- (ERECTED<=0, LENGTH<=150, REL-L<=1) [RHS<=6]` | #16848, #16855, #16879, #16960, #17012, #17013, #17043, #17071, #17121, #17156, #17161, #17184, #17329, #17354, #17375, #17378, #17400, #17401, #17414, #17416, #17521, #17522 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 6 | #17048 `TYPE <- (ERECTED<=15, ID<=1, LENGTH<=150, LOCATION<=3) [RHS<=6]` | #17252 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #17769 `TYPE <- (CLEAR-G<=15, ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=15) [RHS<=5]` | #17587, #17650, #17681, #17807 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #17851 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=40, LOCATION<=15, PURPOSE<=7, REL-L<=1) [RHS<=0]` | #17852, #18066, #18245, #18532 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 6686 | `PURPOSE <- (SPAN<=15) [RHS<=8]` | 176 |
| 6689 | `PURPOSE <- (LOCATION<=15) [RHS<=8]` | 98 |

Copertura: Cov(A→B) = 47.06%, Cov(B→A) = 100.00%; il minimo è 47.06%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18844 a 15968 regole riduce il termine quadratico di circa **1.4 volte** ((18844/15968)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 15445 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_14_4/soglia_15/rfd_potate_bridges_14_4_soglia_15.csv`
