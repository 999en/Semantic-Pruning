# Potatura semantica delle RFD — bridges_14_5, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_bridges.csv`
- Dataset: `bridges_14_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18844 |
| RFD dopo il pruning | 16902 |
| RFD rimosse | 1942 |
| Riduzione | 10.3% |
| Gruppi (RHS, soglia RHS) | 61 |
| Cluster totali | 16902 |
| Cluster con più di una RFD | 327 |
| Cluster da una sola RFD | 16575 |
| RFD con donor set vuoto (non fuse) | 16438 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.24x |

## Lettura del risultato

La riduzione è 10.3% (1942 regole su 18844). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 327 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=LOCATION, soglia RHS=12. Cluster di 4 regole; rappresentante scelta: #3738 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1, T-OR-D<=15) [RHS<=12]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3738 | `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1, T-OR-D<=15) [RHS<=12]` | 4 | 10 | 0.2222 | 0.0000 | **rappresentante** |
| 3787 | `LOCATION <- (LANES<=1.5, LENGTH<=110, REL-L<=1, RIVER<=1) [RHS<=12]` | 4 | 8 | 0.2222 | 0.1111 | a parità di distanza, si tiene la prima nell'ordine del file |
| 3986 | `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=80, RIVER<=11, T-OR-D<=15, TYPE<=6) [RHS<=12]` | 6 | 10 | 0.2222 | 0.0000 | condizione ridondante (2 attributo/i in più del rappresentante) |

La regola #3986 ha 6 attributi LHS contro 4 di #3738, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=LOCATION, soglia RHS=7. Cluster di 14 regole; rappresentante scelta: #4418 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=100, PURPOSE<=6, RIVER<=15, TYPE<=4) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4418 | `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=100, PURPOSE<=6, RIVER<=15, TYPE<=4) [RHS<=7]` | 6 | 5 | 0.2000 | 0.0000 | **rappresentante** |
| 4616 | `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=70, PURPOSE<=6, T-OR-D<=15) [RHS<=7]` | 6 | 5 | 2.6000 | 0.2000 | sbilanciata (somma distanze 2.6000 contro 0.2000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #4418 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #4616 (2.6000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 15 | #3406 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1) [RHS<=15]` | #3445, #3452, #3470, #3508, #3519 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 15 | #3410 `LOCATION <- (ID<=2, LENGTH<=80, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=15]` | #3412, #3437, #3444, #3469, #3539 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 15 | #3411 `LOCATION <- (LENGTH<=40, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=15]` | #3436, #3443, #3468, #3522 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 15 | #3421 `LOCATION <- (ERECTED<=7, LANES<=1.5, RIVER<=1) [RHS<=15]` | #3414, #3426, #3461, #3462, #3463, #3465, #3493, #3502, #3513 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 15 | #3504 `LOCATION <- (ID<=1, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=15]` | #3417 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3483 `LOCATION <- (LENGTH<=80, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=15]` | #3418, #3467, #3484, #3500, #3540, #3542, #3543, #3544 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 15 | #3419 `LOCATION <- (ID<=1, LANES<=1.5, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=15) [RHS<=15]` | #3497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3477 `LOCATION <- (LANES<=1.5, LENGTH<=110, PURPOSE<=6, RIVER<=1) [RHS<=15]` | #3420, #3429, #3451, #3486, #3512, #3525 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 15 | #3430 `LOCATION <- (ID<=2, LENGTH<=100, PURPOSE<=6, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=15]` | #3422, #3434, #3435 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 15 | #3457 `LOCATION <- (ID<=1, LENGTH<=90, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=15]` | #3427 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3491 `LOCATION <- (ID<=1, LENGTH<=90, RIVER<=1, TYPE<=6) [RHS<=15]` | #3428, #3441, #3472, #3507 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 15 | #3433 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=0, RIVER<=15, TYPE<=6) [RHS<=15]` | #3521, #3528 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=LOCATION, soglia 15 | #3440 `LOCATION <- (ID<=2, LENGTH<=80, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=15]` | #3442, #3453, #3489, #3501, #3509, #3523, #3524, #3541 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 15 | #3476 `LOCATION <- (LENGTH<=20, RIVER<=1, SPAN<=5) [RHS<=15]` | #3446, #3447, #3449, #3458, #3495, #3499, #3526, #3527 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3518 `LOCATION <- (LENGTH<=40, REL-L<=1, RIVER<=11, TYPE<=6) [RHS<=15]` | #3454 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3460 `LOCATION <- (LENGTH<=30, RIVER<=1, TYPE<=6) [RHS<=15]` | #3479, #3532 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3471 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=50, MATERIAL<=2, REL-L<=0, RIVER<=15, TYPE<=6) [RHS<=15]` | #3529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3474 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=90, REL-L<=0, T-OR-D<=15, TYPE<=6) [RHS<=15]` | #3537 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3475 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=50, REL-L<=0, T-OR-D<=15, TYPE<=6) [RHS<=15]` | #3510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3498 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=1.5, MATERIAL<=2, RIVER<=1) [RHS<=15]` | #3533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3505 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, ID<=1, LENGTH<=150, REL-L<=0, RIVER<=15, TYPE<=5) [RHS<=15]` | #3520 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3603 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=70, PURPOSE<=6) [RHS<=14]` | #3545, #3553, #3595, #3597 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 14 | #3546 `LOCATION <- (LENGTH<=150, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=14]` | #3547, #3573, #3575, #3576, #3587, #3590, #3605, #3606 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 14 | #3548 `LOCATION <- (ID<=2, LENGTH<=70, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=14]` | #3572 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3558 `LOCATION <- (ERECTED<=15, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=14]` | #3557, #3568 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 14 | #3577 `LOCATION <- (LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=14]` | #3561, #3569, #3570, #3578, #3580 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=LOCATION, soglia 14 | #3581 `LOCATION <- (LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1, T-OR-D<=15, TYPE<=7) [RHS<=14]` | #3589, #3596 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3593 `LOCATION <- (ERECTED<=7, LANES<=1.5, RIVER<=1, TYPE<=7) [RHS<=14]` | #3586, #3594 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3591 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=1.5, RIVER<=1, TYPE<=5) [RHS<=14]` | #3607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3626 `LOCATION <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=6, TYPE<=5) [RHS<=13]` | #3608, #3658, #3665, #3698, #3702, #3703 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 13 | #3635 `LOCATION <- (LENGTH<=10, RIVER<=1, TYPE<=6) [RHS<=13]` | #3611, #3645, #3648, #3675, #3683, #3708 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 13 | #3620 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=50, PURPOSE<=6, REL-L<=1, RIVER<=15, TYPE<=5) [RHS<=13]` | #3725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3621 `LOCATION <- (LENGTH<=140, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=13]` | #3622, #3688, #3689, #3690 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 13 | #3623 `LOCATION <- (ERECTED<=12, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=13]` | #3634, #3687 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3624 `LOCATION <- (ERECTED<=7, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=13]` | #3633, #3637, #3638, #3639, #3699, #3723, #3724, #3727 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 13 | #3625 `LOCATION <- (ID<=2, LENGTH<=40, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=13]` | #3660, #3662, #3684 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 13 | #3628 `LOCATION <- (LENGTH<=150, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=4) [RHS<=13]` | #3627, #3629, #3630, #3653, #3654, #3655, #3710, #3711, #3714, #3715 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=LOCATION, soglia 13 | #3674 `LOCATION <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LANES<=1.5, LENGTH<=120, REL-L<=0) [RHS<=13]` | #3632, #3707, #3709, #3726 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 13 | #3721 `LOCATION <- (LENGTH<=0, RIVER<=11) [RHS<=13]` | #3636, #3646, #3649, #3650, #3651, #3668, #3676, #3722 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 13 | #3673 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=0.9, LENGTH<=110, REL-L<=0, TYPE<=7) [RHS<=13]` | #3641, #3672, #3701 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3647 `LOCATION <- (CLEAR-G<=15, LENGTH<=30, PURPOSE<=6, RIVER<=11, TYPE<=6) [RHS<=13]` | #3682 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3669 `LOCATION <- (LENGTH<=100, REL-L<=1, RIVER<=11, TYPE<=4) [RHS<=13]` | #3661, #3670, #3692, #3717 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3695 `LOCATION <- (ID<=1, LENGTH<=100, PURPOSE<=6, RIVER<=11, TYPE<=5) [RHS<=13]` | #3679 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3680 `LOCATION <- (ID<=1, LANES<=1.5, PURPOSE<=6, REL-L<=15, RIVER<=1, SPAN<=15, TYPE<=4) [RHS<=13]` | #3691, #3718 | sbilanciata × 2 |
| RHS=LOCATION, soglia 13 | #3694 `LOCATION <- (ID<=2, LENGTH<=20, PURPOSE<=6, RIVER<=11, TYPE<=6) [RHS<=13]` | #3716 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3856 `LOCATION <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=7) [RHS<=12]` | #3735, #4028 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #3992 `LOCATION <- (CLEAR-G<=15, ERECTED<=8, LANES<=1.5, LENGTH<=150, PURPOSE<=6, TYPE<=4) [RHS<=12]` | #3736, #3737, #3794, #3857, #3858, #3996 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 12 | #3738 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1, T-OR-D<=15) [RHS<=12]` | #3787, #3986, #4033 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3999 `LOCATION <- (LENGTH<=70, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=12]` | #3740, #3741, #3742, #3749, #3767, #3797, #3842, #3896, #3941, #3974, #4008, #4048, #4049, #4057 | condizione ridondante × 14 |
| RHS=LOCATION, soglia 12 | #3747 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=12]` | #3848, #3871, #3981, #4046, #4050 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #3807 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1, TYPE<=5) [RHS<=12]` | #3748, #3777, #3780, #3811, #3813, #3852, #3903, #3955, #3965, #3973, #3982, #4001, #4002, #4003, #4004, #4014, #4020 | condizione ridondante × 17 |
| RHS=LOCATION, soglia 12 | #3750 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=12]` | #3968, #4034 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #3751 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=110, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=12]` | #3869, #3967, #4035, #4058 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 12 | #3907 `LOCATION <- (LANES<=1.5, LENGTH<=110, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #3755, #3768, #3792, #3803, #3816, #3817, #3826, #3836, #3882, #3883, #3884, #3894, #3895, #3904, #3908, #3930, #3931, #3951, #3953, #3954, #3966, #3975, #3976, #3977, #3997, #4000, #4009, #4021, #4024, #4025, #4030, #4031 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #3757 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, LENGTH<=150, REL-L<=0, TYPE<=5) [RHS<=12]` | #3788, #3795, #3806, #3888, #3993, #3994 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 12 | #3766 `LOCATION <- (ID<=1, LENGTH<=70, REL-L<=0, RIVER<=15, TYPE<=3) [RHS<=12]` | #3834, #3835, #3873, #3911, #3990, #4022 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3799 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=50, REL-L<=0, T-OR-D<=15, TYPE<=5) [RHS<=12]` | #3850, #3874, #3989 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3800 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=90, REL-L<=0, T-OR-D<=15, TYPE<=5) [RHS<=12]` | #4045, #4060 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #3801 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5) [RHS<=12]` | #3802, #3829, #3840, #3854, #3870, #3905, #3913, #3939, #3949, #3957, #3964, #4029 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #3838 `LOCATION <- (LANES<=1.5, LENGTH<=110, PURPOSE<=6, RIVER<=1, T-OR-D<=15) [RHS<=12]` | #3814, #3839, #3855, #3867, #3978, #4005 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=LOCATION, soglia 12 | #3824 `LOCATION <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LENGTH<=100, REL-L<=0, T-OR-D<=15) [RHS<=12]` | #3887, #3915, #3919, #4012, #4037 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #3841 `LOCATION <- (ID<=2, LENGTH<=70, RIVER<=1, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=12]` | #3843, #3897, #3898, #3940, #3998, #4006, #4007 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 12 | #3950 `LOCATION <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=6, RIVER<=15, SPAN<=5, TYPE<=4) [RHS<=12]` | #3909, #3952, #4023, #4026 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #4027 `LOCATION <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=6, SPAN<=3, T-OR-D<=15, TYPE<=6) [RHS<=12]` | #3910, #3961 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #3917 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1, SPAN<=5) [RHS<=12]` | #3995 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #4043 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=0.9, LENGTH<=100, REL-L<=0, RIVER<=15, TYPE<=7) [RHS<=12]` | #4044, #4047 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 11 | #4061 `LOCATION <- (CLEAR-G<=15, LENGTH<=30, PURPOSE<=6, REL-L<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #4174 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4121 `LOCATION <- (LENGTH<=40, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=11]` | #4062, #4074, #4080, #4108, #4143, #4154, #4161, #4166, #4171, #4193 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 11 | #4137 `LOCATION <- (LENGTH<=50, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=11]` | #4068, #4069, #4071, #4096, #4133, #4160, #4180, #4203 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 11 | #4070 `LOCATION <- (ID<=1, LENGTH<=90, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #4204 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4077 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=11]` | #4078 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4087 `LOCATION <- (CLEAR-G<=15, ID<=1, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=11]` | #4095 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4109 `LOCATION <- (LANES<=1.5, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=11]` | #4165, #4173 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #4144 `LOCATION <- (ID<=1, LENGTH<=100, RIVER<=11, TYPE<=5) [RHS<=11]` | #4118, #4146 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4167 `LOCATION <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=11]` | #4123 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4127 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=50, PURPOSE<=6, REL-L<=15, T-OR-D<=15, TYPE<=6) [RHS<=11]` | #4185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4153 `LOCATION <- (LANES<=1.5, LENGTH<=40, MATERIAL<=4, REL-L<=0, TYPE<=6) [RHS<=11]` | #4139, #4201 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #4158 `LOCATION <- (ID<=2, LENGTH<=40, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=11]` | #4159, #4202, #4205, #4206 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 11 | #4181 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=120, PURPOSE<=6, REL-L<=0, SPAN<=5, TYPE<=6) [RHS<=11]` | #4176 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #4214 `LOCATION <- (CLEAR-G<=15, ERECTED<=5, LENGTH<=150, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=10]` | #4218, #4237 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 10 | #4216 `LOCATION <- (CLEAR-G<=15, ID<=1, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=10]` | #4251 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #4250 `LOCATION <- (ID<=1, LANES<=1.5, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=10]` | #4225, #4231 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 10 | #4258 `LOCATION <- (ID<=2, LANES<=1.5, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=10]` | #4263 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 9 | #4275 `LOCATION <- (LANES<=1.5, LENGTH<=50, RIVER<=1) [RHS<=9]` | #4267 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #4297 `LOCATION <- (LANES<=1.5, LENGTH<=50, RIVER<=1, T-OR-D<=15) [RHS<=8]` | #4387 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #4298 `LOCATION <- (LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=8]` | #4364, #4366, #4384, #4413, #4415 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 8 | #4299 `LOCATION <- (CLEAR-G<=15, ERECTED<=5, LENGTH<=150, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=8]` | #4305, #4321, #4337, #4377, #4405, #4410 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 8 | #4301 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=50, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=8]` | #4380, #4381, #4407 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 8 | #4346 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=8]` | #4303, #4335, #4369, #4404 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 8 | #4349 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #4306, #4310, #4316, #4318, #4322, #4330, #4331, #4340, #4341, #4342, #4351, #4373, #4374, #4375, #4386, #4393, #4394, #4398, #4401, #4402, #4408, #4414 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4323 `LOCATION <- (LANES<=1.5, LENGTH<=50, RIVER<=11, TYPE<=5) [RHS<=8]` | #4311, #4324, #4328, #4334, #4344, #4360, #4385, #4388, #4403 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 8 | #4356 `LOCATION <- (LANES<=1.5, LENGTH<=50, RIVER<=1, SPAN<=5) [RHS<=8]` | #4312 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #4314 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=70, PURPOSE<=6, TYPE<=3) [RHS<=8]` | #4378, #4391, #4411 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4333 `LOCATION <- (CLEAR-G<=15, ID<=2, LANES<=1.5, LENGTH<=120, PURPOSE<=6, REL-L<=0, SPAN<=5, TYPE<=6) [RHS<=8]` | #4376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4371 `LOCATION <- (CLEAR-G<=15, LENGTH<=50, PURPOSE<=6, RIVER<=15, SPAN<=5, TYPE<=4) [RHS<=8]` | #4352, #4372, #4399, #4400 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4379 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=40, MATERIAL<=4, PURPOSE<=6, TYPE<=6) [RHS<=8]` | #4355, #4390 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4367 `LOCATION <- (ID<=2, LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #4392, #4412 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #4796 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=40, PURPOSE<=6) [RHS<=7]` | #4417, #4463 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #4418 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=100, PURPOSE<=6, RIVER<=15, TYPE<=4) [RHS<=7]` | #4459, #4462, #4563, #4579, #4580, #4588, #4589, #4616, #4700, #4767, #4769, #4776, #4778 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 1 |
| RHS=LOCATION, soglia 7 | #4516 `LOCATION <- (ID<=1, LENGTH<=70, PURPOSE<=6, T-OR-D<=15, TYPE<=3) [RHS<=7]` | #4419, #4493, #4529, #4636, #4677, #4678, #4680, #4682, #4701, #4717, #4718, #4780 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 7 | #4567 `LOCATION <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=7]` | #4421, #4438, #4446, #4456, #4711, #4752 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 7 | #4424 `LOCATION <- (LANES<=1.5, LENGTH<=40, RIVER<=1, T-OR-D<=15) [RHS<=7]` | #4490, #4495, #4521, #4551, #4554, #4556, #4562, #4641, #4686 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=LOCATION, soglia 7 | #4425 `LOCATION <- (LANES<=1.5, LENGTH<=20, RIVER<=11, T-OR-D<=15) [RHS<=7]` | #4435, #4599, #4634, #4670, #4689 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 7 | #4707 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=0.9, LENGTH<=100, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #4427, #4452, #4508 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #4674 `LOCATION <- (CLEAR-G<=15, LENGTH<=10, REL-L<=0, TYPE<=6) [RHS<=7]` | #4428, #4429, #4430, #4434, #4474, #4506, #4546, #4576, #4602, #4611, #4618, #4725, #4771 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4489 `LOCATION <- (LANES<=1.5, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | #4431, #4432, #4485, #4571, #4587, #4726, #4747, #4762, #4770, #4795 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 7 | #4569 `LOCATION <- (LENGTH<=100, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=7]` | #4433, #4469, #4471, #4543, #4553, #4555, #4561, #4570, #4591, #4642, #4685, #4749, #4763 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4436 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=110, RIVER<=11, TYPE<=5) [RHS<=7]` | #4442, #4443, #4445, #4466, #4472, #4473, #4494, #4496, #4552, #4798, #4799 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=LOCATION, soglia 7 | #4603 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=40, PURPOSE<=6, TYPE<=4) [RHS<=7]` | #4437, #4449, #4450, #4527, #4550, #4578, #4582, #4663, #4664, #4758, #4759 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 7 | #4439 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=7]` | #4464, #4581, #4774, #4775 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #4441 `LOCATION <- (LENGTH<=40, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #4458, #4520, #4613, #4654, #4657, #4693, #4794 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 7 | #4477 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=40, RIVER<=11) [RHS<=7]` | #4444, #4470, #4497 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #4447 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #4500, #4779, #4781 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #4448 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=40, PURPOSE<=6, RIVER<=11) [RHS<=7]` | #4605, #4623, #4671, #4679, #4716, #4783, #4789, #4801 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #4451 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=100, REL-L<=0, SPAN<=5) [RHS<=7]` | #4713 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #4515 `LOCATION <- (LANES<=1.5, LENGTH<=40, RIVER<=11, TYPE<=5) [RHS<=7]` | #4453, #4461, #4480, #4481, #4482, #4483, #4484, #4501, #4507, #4517, #4518, #4526, #4537, #4538, #4539, #4542, #4560, #4598, #4627, #4635, #4637, #4638, #4669, #4672, #4687, #4688, #4690, #4712, #4714, #4720, #4733, #4734, #4741, #4742, #4744, #4782, #4793 | condizione ridondante × 37 |
| RHS=LOCATION, soglia 7 | #4606 `LOCATION <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LENGTH<=100, REL-L<=0, SPAN<=5) [RHS<=7]` | #4454, #4460, #4503, #4597, #4698, #4730 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 7 | #4475 `LOCATION <- (LENGTH<=40, PURPOSE<=6, REL-L<=15, SPAN<=5, T-OR-D<=15, TYPE<=3) [RHS<=7]` | #4476, #4488, #4502, #4510, #4511, #4532, #4557, #4558, #4583, #4609, #4624, #4648, #4649, #4650, #4651, #4662, #4668, #4695, #4696, #4697, #4705, #4706, #4721, #4722, #4738, #4745, #4754, #4755, #4756, #4768, #4777, #4791, #4792, #4797 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LOCATION, soglia 7 | #4478 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=110, RIVER<=1) [RHS<=7]` | #4596, #4708 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #4753 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=110, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=7]` | #4504, #4525 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #4575 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=120, PURPOSE<=6, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=7]` | #4528, #4661 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4625 `LOCATION <- (LANES<=1.5, LENGTH<=40, RIVER<=1, SPAN<=5) [RHS<=7]` | #4530 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #4683 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=40, PURPOSE<=6, RIVER<=13, SPAN<=5, TYPE<=6) [RHS<=7]` | #4540, #4667, #4764 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4547 `LOCATION <- (LANES<=1.5, LENGTH<=70, MATERIAL<=2, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=7]` | #4655, #4658, #4675, #4737 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #4604 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=10, PURPOSE<=6, TYPE<=7) [RHS<=7]` | #4549, #4565, #4607, #4699 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #4772 `LOCATION <- (LENGTH<=110, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #4614, #4773 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4666 `LOCATION <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6, RIVER<=15, SPAN<=5, TYPE<=5) [RHS<=7]` | #4617, #4694, #4750, #4751 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4659 `LOCATION <- (ID<=2, LENGTH<=40, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=7]` | #4622, #4656, #4786 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #4660 `LOCATION <- (ID<=1, LENGTH<=90, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=7]` | #4724 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #5185 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #4813, #4827, #4833, #4834, #4890, #4898, #4910, #4970, #4988, #5035, #5037, #5091, #5110, #5284 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #5107 `LOCATION <- (LANES<=1.5, LENGTH<=70, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #4814, #4825, #4866, #4980, #4992, #5097, #5098, #5123, #5141, #5192, #5232, #5257, #5258, #5282 | condizione ridondante × 14 |
| RHS=LOCATION, soglia 6 | #4864 `LOCATION <- (CLEAR-G<=15, ERECTED<=5, LENGTH<=150, MATERIAL<=4, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=6]` | #4826, #5287 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 6 | #5036 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #4831, #4849, #4850, #4854, #4855, #4862, #4868, #4869, #4870, #4871, #4904, #4905, #4915, #4917, #4918, #4919, #4920, #4921, #4932, #4933, #4960, #4961, #4962, #4985, #4987, #4998, #5009, #5010, #5011, #5012, #5013, #5014, #5028, #5033, #5043, #5072, #5073, #5074, #5075, #5076, #5077, #5104, #5112, #5115, #5117, #5119, #5120, #5121, #5133, #5145, #5146, #5154, #5155, #5156, #5179, #5180, #5181, #5183, #5184, #5187, #5189, #5191, #5210, #5211, #5212, #5213, #5214, #5215, #5216, #5217, #5227, #5233, #5238, #5239, #5240, #5241, #5242, #5243, #5244, #5245, #5246, #5247, #5254, #5274, #5275, #5276, #5277, #5278 | condizione ridondante × 88 |
| RHS=LOCATION, soglia 6 | #4948 `LOCATION <- (LENGTH<=70, REL-L<=0, SPAN<=5, T-OR-D<=15, TYPE<=3) [RHS<=6]` | #4832, #4889, #4896, #4900, #4901, #4949, #5054, #5094, #5095, #5096, #5099, #5102, #5127, #5128, #5130, #5195, #5197, #5231, #5260, #5261 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #4867 `LOCATION <- (LANES<=1.5, LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=6]` | #4841, #4880, #4902, #4914, #4956, #5052, #5090, #5129, #5219, #5237, #5285, #5286 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 6 | #5175 `LOCATION <- (CLEAR-G<=15, ID<=2, LANES<=1.5, LENGTH<=110, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=6]` | #4842, #4942, #5229 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 6 | #5055 `LOCATION <- (CLEAR-G<=15, ERECTED<=8, LANES<=1.5, LENGTH<=150, REL-L<=0, TYPE<=5) [RHS<=6]` | #4852, #4882, #4895, #5190, #5204, #5205, #5272 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 6 | #4865 `LOCATION <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LENGTH<=100, REL-L<=0, RIVER<=13, SPAN<=5) [RHS<=6]` | #4853, #5003, #5105, #5202, #5203, #5262, #5273 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 6 | #5108 `LOCATION <- (LANES<=1.5, LENGTH<=50, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=6]` | #4875, #4899, #5053, #5218, #5259 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 6 | #5092 `LOCATION <- (ID<=2, LENGTH<=80, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #4877, #4990, #5125, #5194, #5230 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #5113 `LOCATION <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6, RIVER<=15, SPAN<=5, TYPE<=4) [RHS<=6]` | #4935, #4936, #4964, #5042, #5118, #5142, #5143, #5228 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #5041 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=100, PURPOSE<=6, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=6]` | #4945, #4959, #4963, #5116, #5283 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #4950 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=100, REL-L<=0, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=6]` | #5176, #5193, #5281 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 6 | #5093 `LOCATION <- (ID<=2, LENGTH<=40, MATERIAL<=4, REL-L<=0, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=6]` | #4991, #5126 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #5425 `LOCATION <- (LANES<=1.5, LENGTH<=40, PURPOSE<=6, SPAN<=5, TYPE<=3) [RHS<=5]` | #5288, #5290, #5293, #5309, #5340, #5363, #5384, #5386, #5396, #5410, #5412, #5426, #5448, #5449, #5459, #5460 | condizione ridondante × 16 |
| RHS=LOCATION, soglia 5 | #5344 `LOCATION <- (CLEAR-G<=15, LENGTH<=10, REL-L<=0, TYPE<=5) [RHS<=5]` | #5294, #5301, #5303, #5304, #5306, #5308, #5331, #5333, #5335, #5382, #5438, #5439, #5442, #5443, #5444, #5446, #5447, #5465 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 5 | #5296 `LOCATION <- (LANES<=1.5, LENGTH<=10, RIVER<=11) [RHS<=5]` | #5409 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #5429 `LOCATION <- (CLEAR-G<=15, LENGTH<=30, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=5]` | #5307, #5369, #5418, #5466, #5467 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 4 | #5535 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=70, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=4]` | #5471, #5472, #5503, #5504, #5536, #5569, #5620, #5669, #5701, #5702, #5719, #5724, #5750, #5751, #5761 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 4 | #5643 `LOCATION <- (CLEAR-G<=15, ERECTED<=8, LANES<=1.5, LENGTH<=90, PURPOSE<=6, TYPE<=4) [RHS<=4]` | #5474, #5509, #5527, #5529, #5554, #5599, #5601, #5615, #5621, #5653, #5718, #5731, #5752 | condizione ridondante × 13 |
| RHS=LOCATION, soglia 4 | #5583 `LOCATION <- (CLEAR-G<=15, LENGTH<=0, REL-L<=0, TYPE<=6) [RHS<=4]` | #5659, #5753 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 4 | #5725 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=150, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=4]` | #5762 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 3 | #5880 `LOCATION <- (CLEAR-G<=15, LENGTH<=0, REL-L<=0, TYPE<=5) [RHS<=3]` | #5826, #5830, #5849, #5871, #5873, #5876, #5932, #5941, #5942, #5952, #6001, #6004, #6008, #6020 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 2 | #6225 `LOCATION <- (CLEAR-G<=15, ERECTED<=9, ID<=1, LANES<=1.5, LENGTH<=150, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6029, #6124 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 2 | #6156 `LOCATION <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6098, #6125, #6136, #6137, #6147, #6224, #6228, #6234, #6236 | condizione ridondante × 9 |
| RHS=ERECTED, soglia 15 | #6429 `ERECTED <- (CLEAR-G<=15, ID<=1, LENGTH<=40, LOCATION<=1) [RHS<=15]` | #6571 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 90 | #7894 `LENGTH <- (ERECTED<=4, LANES<=1.5, LOCATION<=0) [RHS<=90]` | #7895, #7896, #7897, #7898, #7899, #7901 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 0 | #8056 `LENGTH <- (ERECTED<=15, LOCATION<=0, MATERIAL<=2, PURPOSE<=6, T-OR-D<=15) [RHS<=0]` | #8057, #8071, #8084, #8097, #8120, #8136 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LENGTH, soglia 0 | #8124 `LENGTH <- (CLEAR-G<=15, ERECTED<=4, LANES<=1.5, LOCATION<=0) [RHS<=0]` | #8096, #8113, #8115, #8125, #8191, #8229 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8236 `LANES <- (ERECTED<=15, LENGTH<=20, RIVER<=11, T-OR-D<=15, TYPE<=7) [RHS<=1]` | #8307, #8419, #8523, #8524, #8649 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 1 | #8262 `LANES <- (CLEAR-G<=15, ERECTED<=0, ID<=2, LOCATION<=1, T-OR-D<=15, TYPE<=7) [RHS<=1]` | #8273, #8478, #8664, #8665, #8676, #8677 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 1 | #8306 `LANES <- (ERECTED<=6, ID<=1, LOCATION<=0) [RHS<=1]` | #8431, #8477, #8560, #8645, #8705, #8727, #8758, #8759 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8318 `LANES <- (CLEAR-G<=15, ERECTED<=9, LENGTH<=70, LOCATION<=6) [RHS<=1]` | #8536, #8603, #8638, #8639, #8642 | condizione ridondante × 5 |
| RHS=LANES, soglia 1 | #8320 `LANES <- (CLEAR-G<=15, ERECTED<=4, LENGTH<=70, LOCATION<=10) [RHS<=1]` | #8440, #8643, #8659, #8723, #8726 | condizione ridondante × 5 |
| RHS=LANES, soglia 1 | #8323 `LANES <- (CLEAR-G<=15, ERECTED<=5, LENGTH<=30, LOCATION<=15) [RHS<=1]` | #8644, #8724 | condizione ridondante × 2 |
| RHS=LANES, soglia 1 | #8388 `LANES <- (CLEAR-G<=15, ERECTED<=13, LENGTH<=140, LOCATION<=6, SPAN<=5) [RHS<=1]` | #8389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8730 `LANES <- (ERECTED<=13, LOCATION<=0, T-OR-D<=15) [RHS<=1]` | #8545, #8605, #8614, #8619 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #9689 `LANES <- (CLEAR-G<=15, ERECTED<=9, LENGTH<=90, LOCATION<=6, TYPE<=5) [RHS<=0]` | #8810, #8825, #8826, #8867, #8868, #8884, #8885, #8968, #9014, #9015, #9393, #9394, #9395, #9396, #9397, #9398, #9399, #9472, #9545, #9667, #9668, #9669, #9670, #9690, #9691, #9692, #9764, #9765, #9766, #9767, #9768, #9769, #9775, #9776, #9777, #9778, #9793, #9842, #9858, #9883, #9884, #9922, #9974, #10020, #10021, #10068, #10069, #10070, #10071, #10146, #10283, #10289, #10411, #10413, #10416 | condizione ridondante × 48; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=LANES, soglia 0 | #9794 `LANES <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=2, REL-L<=0, T-OR-D<=15) [RHS<=0]` | #8893, #8960, #9020, #9120, #9272, #9495, #9649, #9761, #10182, #10183, #10185, #10204, #10205, #10206, #10208, #10209, #10266, #10372, #10418, #10458 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #8920 `LANES <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #9031, #9370, #9474 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #9161 `LANES <- (ERECTED<=15, LENGTH<=20, MATERIAL<=2, RIVER<=11, T-OR-D<=15) [RHS<=0]` | #9017, #9162, #9197, #9685, #9865, #10091, #10229, #10314 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #9019 `LANES <- (CLEAR-G<=15, ERECTED<=1, ID<=1, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=0]` | #9433, #9663, #9779, #9914, #10012, #10080 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #9662 `LANES <- (CLEAR-G<=15, ERECTED<=1, REL-L<=1, RIVER<=1, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=0]` | #9051 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #9077 `LANES <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=30, LOCATION<=15) [RHS<=0]` | #9078, #9408, #9597 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #10423 `LANES <- (ERECTED<=13, LOCATION<=0, PURPOSE<=7, T-OR-D<=15) [RHS<=0]` | #9227, #9334, #9473, #9746, #10424 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #10265 `LANES <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=1, T-OR-D<=15, TYPE<=7) [RHS<=0]` | #9233, #9449, #9647, #9648, #9760, #9988, #9989, #10013, #10180, #10181, #10202, #10203, #10207, #10267, #10430 | condizione ridondante × 15 |
| RHS=CLEAR-G, soglia 0 | #10655 `CLEAR-G <- (ID<=1, LANES<=1.5, LOCATION<=1, TYPE<=4) [RHS<=0]` | #10578, #10683, #10740, #10761, #10774, #10775, #10786, #10799, #10804, #10852, #10940, #10983, #11056, #11091, #11095, #11141 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #10604 `CLEAR-G <- (LANES<=1.5, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #11122, #11123 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #10667 `CLEAR-G <- (LOCATION<=0, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #10605, #10872, #11025, #11126, #11127, #11140, #11204 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #10669 `CLEAR-G <- (ERECTED<=15, LANES<=0.9, LOCATION<=0) [RHS<=0]` | #10818, #10829 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #11100 `CLEAR-G <- (ERECTED<=15, LANES<=1.5, LOCATION<=1, TYPE<=5) [RHS<=0]` | #10948 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11755 `T-OR-D <- (CLEAR-G<=15, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #11994 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11777 `T-OR-D <- (CLEAR-G<=15, ID<=1, LENGTH<=40, REL-L<=1, RIVER<=15) [RHS<=0]` | #11835 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #12024 `MATERIAL <- (T-OR-D<=15) [RHS<=5]` | #12025, #12028 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #12032 `MATERIAL <- (ERECTED<=15, ID<=2, LOCATION<=14) [RHS<=5]` | #12039 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12348 `MATERIAL <- (ERECTED<=13, LENGTH<=0) [RHS<=3]` | #12058, #12059, #12060, #12068, #12108, #12109, #12120, #12136, #12151, #12165, #12176, #12188, #12235, #12236, #12266, #12296, #12297, #12445, #12462, #12483, #12566, #12568 | condizione ridondante × 22 |
| RHS=MATERIAL, soglia 3 | #12075 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #12538, #12539 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12597 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, TYPE<=7) [RHS<=3]` | #12099, #12489 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12238 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, PURPOSE<=6, RIVER<=11, SPAN<=3) [RHS<=3]` | #12107, #12111, #12239 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12585 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=14) [RHS<=3]` | #12115, #12181, #12196, #12282, #12319, #12322, #12448 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #12569 `MATERIAL <- (CLEAR-G<=15, LENGTH<=50, PURPOSE<=6, REL-L<=15, SPAN<=3) [RHS<=3]` | #12119, #12273, #12570 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12146 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, REL-L<=1, RIVER<=11) [RHS<=3]` | #12148, #12204 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12540 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=130, TYPE<=7) [RHS<=3]` | #12178, #12364, #12371, #12534 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #12333 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=130, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #12449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12356 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, LOCATION<=8) [RHS<=3]` | #12469 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12366 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=3]` | #12530 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12467 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=6, SPAN<=3) [RHS<=3]` | #12391, #12587 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12831 `MATERIAL <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=80, REL-L<=1, RIVER<=11) [RHS<=0]` | #12604, #12669, #12759, #12760, #12761, #12763, #12788, #12925, #12965, #13457 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #13415 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=130, TYPE<=5) [RHS<=0]` | #12698, #12880, #12881, #13158, #13170, #13410, #13416, #13454 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #13094 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #12741, #12742, #13185, #13354, #13355, #13356, #13480 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12776 `MATERIAL <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=20, RIVER<=11, SPAN<=5) [RHS<=0]` | #12758, #12812, #12989, #13041, #13042, #13228, #13229 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #13058 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #12786 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12789 `MATERIAL <- (CLEAR-G<=15, LENGTH<=80, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=0]` | #12791 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13243 `MATERIAL <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=80, REL-L<=1, SPAN<=5) [RHS<=0]` | #12859 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13273 `MATERIAL <- (ERECTED<=0, REL-L<=0, RIVER<=13) [RHS<=0]` | #12931, #13378, #13481 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #13238 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=70, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #13023 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13242 `MATERIAL <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=20, REL-L<=15, SPAN<=5) [RHS<=0]` | #13455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13456 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=6, REL-L<=1, SPAN<=3) [RHS<=0]` | #13458 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13490 `SPAN <- (ERECTED<=15, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=15) [RHS<=6]` | #13541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13509 `SPAN <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #13529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13553 `SPAN <- (CLEAR-G<=15, LOCATION<=0, PURPOSE<=5, T-OR-D<=15, TYPE<=7) [RHS<=6]` | #13610 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13571 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=15) [RHS<=6]` | #13695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13573 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=13, T-OR-D<=15) [RHS<=6]` | #13655, #13687 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #13734 `SPAN <- (ERECTED<=13, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=15) [RHS<=0]` | #13809, #13853, #13997 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #14205 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #14435, #14446 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14206 `REL-L <- (CLEAR-G<=15, LENGTH<=10, RIVER<=11) [RHS<=2]` | #14226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14211 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14212 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14213, #14233, #14244, #14341, #14343, #14396, #14471, #14499 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 2 | #14215 `REL-L <- (ERECTED<=15, LOCATION<=11, MATERIAL<=4, PURPOSE<=6, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14367, #14500 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14434 `REL-L <- (ERECTED<=8, LOCATION<=15, PURPOSE<=6, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14216, #14479, #14526 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14224 `REL-L <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #14227, #14403, #14419, #14420, #14441, #14545, #14546 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14225 `REL-L <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=12) [RHS<=2]` | #14416 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14228 `REL-L <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=70, RIVER<=11) [RHS<=2]` | #14359, #14360, #14393 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #14426 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=15) [RHS<=2]` | #14235, #14237, #14263, #14264, #14302, #14338, #14339, #14348, #14354, #14355, #14372, #14373, #14394, #14407, #14412, #14414, #14470, #14503, #14504, #14525, #14528, #14529, #14530 | condizione ridondante × 23 |
| RHS=REL-L, soglia 2 | #14251 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=12, T-OR-D<=15, TYPE<=7) [RHS<=2]` | #14252, #14279, #14315, #14371, #14517 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14254 `REL-L <- (ERECTED<=15, MATERIAL<=4, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=2]` | #14556 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14483 `REL-L <- (ERECTED<=14, LOCATION<=11, MATERIAL<=4, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14256 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14258 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=13, MATERIAL<=2, SPAN<=15) [RHS<=2]` | #14406 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14260 `REL-L <- (ERECTED<=8, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14484 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14261 `REL-L <- (ERECTED<=14, LOCATION<=3, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14283, #14284, #14477 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14516 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=110, RIVER<=11) [RHS<=2]` | #14262, #14347, #14551 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14307 `REL-L <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #14265, #14480 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14292 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=11, SPAN<=15) [RHS<=2]` | #14272, #14297, #14356 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14325 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=1) [RHS<=2]` | #14287, #14346, #14507, #14552 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14533 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=13, SPAN<=15) [RHS<=2]` | #14293, #14491 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14313 `REL-L <- (ERECTED<=15, ID<=1, SPAN<=5, TYPE<=4) [RHS<=2]` | #14488 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14314 `REL-L <- (CLEAR-G<=15, LENGTH<=70, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14317 `REL-L <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #14318 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14345 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=7, T-OR-D<=15) [RHS<=2]` | #14541 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14357 `REL-L <- (ERECTED<=15, ID<=1, MATERIAL<=4, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14450, #14482, #14485 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #14432 `REL-L <- (ERECTED<=15, RIVER<=11, SPAN<=15, TYPE<=4) [RHS<=2]` | #14362, #14489, #14498 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14418 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=110, LOCATION<=13) [RHS<=2]` | #14382, #14448 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14395 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=11, SPAN<=15) [RHS<=2]` | #14550 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14399 `REL-L <- (CLEAR-G<=15, LANES<=1.5, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14535 `REL-L <- (CLEAR-G<=15, LENGTH<=70, RIVER<=11, TYPE<=5) [RHS<=2]` | #14463, #14511, #14558 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14506 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=15) [RHS<=2]` | #14464, #14468, #14548 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14518 `REL-L <- (ERECTED<=5, LOCATION<=1) [RHS<=2]` | #14540 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14620 `REL-L <- (ERECTED<=15, ID<=1, LOCATION<=3, T-OR-D<=15, TYPE<=4) [RHS<=1]` | #14568, #14574, #14602, #14604, #14605, #14606, #14607, #14651, #14652, #14661, #14662, #14717, #14719, #14764, #14782, #14783, #14813, #14844, #14904, #14937, #14939, #14986, #14987, #15009, #15010, #15054, #15055, #15056, #15057, #15081 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14891 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, SPAN<=5) [RHS<=1]` | #14572, #14775, #15022 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #14580 `REL-L <- (CLEAR-G<=15, ERECTED<=15, ID<=1, LANES<=1.5, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=1]` | #14975, #15139 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #15072 `REL-L <- (ERECTED<=5, LOCATION<=1, TYPE<=5) [RHS<=1]` | #14612, #14623, #14647, #14664, #14681, #14686, #14687, #14753, #14824, #14921, #14969, #14976, #15000, #15006, #15007, #15028, #15060, #15073, #15090, #15147 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14621 `REL-L <- (ERECTED<=4, ID<=1, LOCATION<=4, T-OR-D<=15, TYPE<=5) [RHS<=1]` | #14786, #14790, #14811, #14868, #15021, #15082, #15092 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14622 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=6, T-OR-D<=15, TYPE<=5) [RHS<=1]` | #14812, #14819, #15089 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14996 `REL-L <- (ERECTED<=15, ID<=1, LOCATION<=1, TYPE<=4) [RHS<=1]` | #14624, #14715, #14718, #14973, #14974, #14997, #15039, #15041, #15103 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14653 `REL-L <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #14654, #14655, #14676, #14677, #14814, #14815, #15102 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14758 `REL-L <- (ERECTED<=5, ID<=1, LANES<=1.5, RIVER<=11, SPAN<=15, TYPE<=4) [RHS<=1]` | #14801, #14854, #14905 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #14759 `REL-L <- (ERECTED<=15, ID<=1, LANES<=1.5, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=1]` | #14760, #14839, #14906, #14907, #14908, #15140 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #14761 `REL-L <- (ERECTED<=4, ID<=1, LANES<=1.5, RIVER<=11, SPAN<=15, TYPE<=5) [RHS<=1]` | #14838 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #15083 `REL-L <- (ERECTED<=15, ID<=1, LOCATION<=4, SPAN<=5, TYPE<=4) [RHS<=1]` | #14787, #14791, #14809, #14871, #15093 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14856 `REL-L <- (ERECTED<=4, ID<=1, LANES<=1.5, LOCATION<=12, T-OR-D<=15, TYPE<=5) [RHS<=1]` | #14910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15241 `REL-L <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #15168, #15219, #15242, #15267, #15268, #15359, #15361, #15362, #15596, #15597, #15598, #15653, #15654, #16121, #16165, #16166, #16198 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #15237 `REL-L <- (CLEAR-G<=15, ERECTED<=5, LANES<=1.5, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #15206, #15430, #15442, #15481, #15529, #15591, #15592, #15623, #15752, #15791, #15793, #15917, #15918, #15937, #16012, #16110, #16156, #16158 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=REL-L, soglia 0 | #15374 `REL-L <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=20, LOCATION<=1) [RHS<=0]` | #15376, #16031, #16162, #16163 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #16020 `REL-L <- (CLEAR-G<=15, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #15697 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #16230 `TYPE <- (ERECTED<=6, RIVER<=1) [RHS<=8]` | #16212 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #16217 `TYPE <- (ERECTED<=3) [RHS<=8]` | #16213 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #16215 `TYPE <- (T-OR-D<=15) [RHS<=8]` | #16218, #16231 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16372 `TYPE <- (LANES<=1.5, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #16233 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16234 `TYPE <- (LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=7]` | #16340, #16370, #16373, #16375, #16412, #16473, #16614, #16636, #16637, #16680 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 7 | #16249 `TYPE <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=8) [RHS<=7]` | #16235, #16268, #16282, #16310, #16413, #16541, #16631, #16647, #16673 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16237 `TYPE <- (ID<=1, LENGTH<=140, RIVER<=11, SPAN<=5) [RHS<=7]` | #16362, #16668, #16765, #16766 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16240 `TYPE <- (CLEAR-G<=15, ERECTED<=6, LENGTH<=110, RIVER<=11) [RHS<=7]` | #16261, #16262, #16316, #16317, #16376, #16377, #16390, #16391, #16425, #16426, #16427, #16431, #16433, #16435, #16436, #16440, #16454, #16458, #16459, #16460, #16462, #16534, #16542, #16543, #16544, #16546, #16548, #16549, #16550, #16555, #16563, #16564, #16565, #16566, #16567, #16579, #16580, #16581, #16600, #16601, #16602, #16663, #16691, #16692, #16694, #16710, #16729, #16731, #16732, #16733, #16734, #16740, #16741, #16745, #16772 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 27 |
| RHS=TYPE, soglia 7 | #16244 `TYPE <- (ERECTED<=15, LENGTH<=30, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #16323 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16656 `TYPE <- (LENGTH<=100, LOCATION<=12, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #16245, #16259, #16341, #16344, #16363, #16402, #16672 | condizione ridondante × 7 |
| RHS=TYPE, soglia 7 | #16247 `TYPE <- (CLEAR-G<=15, LENGTH<=120, LOCATION<=0) [RHS<=7]` | #16246, #16254, #16255, #16294, #16307, #16350, #16358, #16384, #16397, #16403, #16493, #16507, #16509, #16510, #16516, #16540, #16570, #16648, #16658, #16659, #16660, #16679, #16712, #16713, #16714, #16721, #16738, #16758, #16760 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #16252 `TYPE <- (ID<=1, LANES<=1.5, LENGTH<=100, MATERIAL<=4, PURPOSE<=6) [RHS<=7]` | #16279, #16411, #16752 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #16256 `TYPE <- (CLEAR-G<=15, LENGTH<=100, LOCATION<=7, PURPOSE<=7, REL-L<=0) [RHS<=7]` | #16479, #16517 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16295 `TYPE <- (CLEAR-G<=15, LENGTH<=90, LOCATION<=11, REL-L<=0) [RHS<=7]` | #16257, #16286, #16352, #16576 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16354 `TYPE <- (CLEAR-G<=15, LENGTH<=100, LOCATION<=15, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #16266, #16368, #16385, #16635, #16705, #16736 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #16538 `TYPE <- (LENGTH<=70, LOCATION<=10, MATERIAL<=2) [RHS<=7]` | #16267, #16272, #16278, #16374, #16396, #16621, #16640, #16720, #16753 | condizione ridondante × 9 |
| RHS=TYPE, soglia 7 | #16407 `TYPE <- (ID<=1, LENGTH<=20, MATERIAL<=2) [RHS<=7]` | #16269, #16291, #16437, #16438, #16496, #16498, #16499, #16521, #16524, #16551, #16557, #16560, #16587, #16623, #16664, #16701, #16707, #16716, #16725, #16748, #16756 | condizione ridondante × 21 |
| RHS=TYPE, soglia 7 | #16365 `TYPE <- (LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=7]` | #16271, #16355, #16429, #16528, #16529, #16530, #16665, #16666, #16711 | condizione ridondante × 9 |
| RHS=TYPE, soglia 7 | #16347 `TYPE <- (ERECTED<=0, PURPOSE<=6, RIVER<=11) [RHS<=7]` | #16273, #16304, #16306, #16314, #16345, #16387, #16485, #16525, #16591, #16595, #16641, #16687 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16275 `TYPE <- (CLEAR-G<=15, LENGTH<=70, REL-L<=0, RIVER<=1) [RHS<=7]` | #16313, #16662 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16719 `TYPE <- (LENGTH<=100, LOCATION<=12, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #16276, #16369, #16383 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16456 `TYPE <- (ERECTED<=15, LENGTH<=100, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #16298 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16420 `TYPE <- (ERECTED<=0, LANES<=1.5, PURPOSE<=6) [RHS<=7]` | #16309, #16451, #16491, #16653 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16311 `TYPE <- (LENGTH<=100, MATERIAL<=2, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #16416, #16588, #16590, #16596 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #16312 `TYPE <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #16415, #16639, #16655, #16674 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16505 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=10, SPAN<=3) [RHS<=7]` | #16327, #16470, #16483, #16571, #16737 | condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #16657 `TYPE <- (LENGTH<=70, LOCATION<=15, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #16342, #16441 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16351 `TYPE <- (LENGTH<=70, LOCATION<=15, PURPOSE<=6, REL-L<=0) [RHS<=7]` | #16575 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16357 `TYPE <- (CLEAR-G<=15, LENGTH<=100, LOCATION<=4, PURPOSE<=6) [RHS<=7]` | #16533, #16722 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16675 `TYPE <- (ID<=1, LENGTH<=100, MATERIAL<=4, RIVER<=1) [RHS<=7]` | #16386, #16414, #16428, #16676 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16398 `TYPE <- (ID<=1, LENGTH<=100, LOCATION<=15, MATERIAL<=4) [RHS<=7]` | #16449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16443 `TYPE <- (LANES<=0.9, LENGTH<=100, LOCATION<=15, MATERIAL<=4, REL-L<=1) [RHS<=7]` | #16492, #16573, #16615 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16487 `TYPE <- (ID<=1, LENGTH<=100, LOCATION<=11, REL-L<=0) [RHS<=7]` | #16762 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16508 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=8, RIVER<=11) [RHS<=7]` | #16654 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16527 `TYPE <- (ERECTED<=0, ID<=1, PURPOSE<=6) [RHS<=7]` | #16686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16539 `TYPE <- (LENGTH<=30, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #16622 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16589 `TYPE <- (LENGTH<=100, LOCATION<=10, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #16761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16599 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=7]` | #16610, #16630, #16706 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #16638 `TYPE <- (ID<=1, LENGTH<=70, REL-L<=0, RIVER<=11) [RHS<=7]` | #16695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17163 `TYPE <- (ERECTED<=7, LENGTH<=100, RIVER<=1, SPAN<=5, T-OR-D<=15) [RHS<=6]` | #16781, #16782, #16784, #16791, #16999, #17165, #17202, #17287, #17290, #17305, #17362, #17508, #17509, #17511, #17515, #17516, #17517, #17518, #17519, #17527 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #16803 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=3, RIVER<=11, T-OR-D<=15) [RHS<=6]` | #16989, #17181, #17196, #17220, #17311 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17145 `TYPE <- (ERECTED<=1, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #16809, #16810, #16813, #16859, #16871, #16902, #16936, #16965, #16971, #17002, #17051, #17140, #17211, #17239, #17256, #17281, #17294, #17301, #17302, #17306, #17355, #17383, #17400, #17404, #17416 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17237 `TYPE <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=6]` | #16812, #16839, #16962, #17190, #17265, #17312, #17348 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17090 `TYPE <- (CLEAR-G<=15, LENGTH<=120, LOCATION<=0, MATERIAL<=4) [RHS<=6]` | #16822, #16831, #16856, #16857, #16858, #16884, #16885, #16886, #17031, #17032, #17100, #17101, #17102, #17216, #17298, #17300, #17307, #17308, #17385, #17455, #17456, #17457, #17483, #17484, #17507 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16897 `TYPE <- (ID<=1, LENGTH<=20, LOCATION<=15, MATERIAL<=4) [RHS<=6]` | #16828, #16833, #16834, #16863, #16919, #16940, #16951, #16976, #16983, #17000, #17004, #17030, #17049, #17050, #17054, #17060, #17069, #17099, #17112, #17124, #17154, #17171, #17176, #17178, #17250, #17262, #17425, #17426, #17436, #17476 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=TYPE, soglia 6 | #17019 `TYPE <- (LENGTH<=20, LOCATION<=3, MATERIAL<=4) [RHS<=6]` | #16874, #16945, #17001, #17229, #17469 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16881 `TYPE <- (LANES<=1.5, LENGTH<=20, LOCATION<=15, MATERIAL<=4) [RHS<=6]` | #17107, #17188, #17534 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #16937 `TYPE <- (ID<=1, LENGTH<=70, LOCATION<=15, MATERIAL<=4, RIVER<=11) [RHS<=6]` | #17185, #17316 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #17009 `TYPE <- (LANES<=1.5, LENGTH<=140, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5, T-OR-D<=15) [RHS<=6]` | #17063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17026 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=20, RIVER<=11) [RHS<=6]` | #17083, #17192, #17197, #17269, #17481 | condizione ridondante × 5 |
| RHS=TYPE, soglia 6 | #17062 `TYPE <- (LENGTH<=70, LOCATION<=4, MATERIAL<=4, PURPOSE<=6, T-OR-D<=15) [RHS<=6]` | #17143, #17226, #17462 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17347 `TYPE <- (ERECTED<=0, ID<=1, LANES<=1.5) [RHS<=6]` | #17070 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17485 `TYPE <- (LANES<=1.5, LENGTH<=20, MATERIAL<=4, RIVER<=11) [RHS<=6]` | #17151, #17225, #17282 | condizione ridondante × 3 |
| RHS=TYPE, soglia 5 | #17658 `TYPE <- (CLEAR-G<=15, LENGTH<=120, LOCATION<=0, MATERIAL<=2) [RHS<=5]` | #17550, #17584, #17634, #17666, #17674, #17729, #17757, #17759, #17760, #17777, #17778, #17779, #17805, #17806 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #17557 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1) [RHS<=5]` | #17556, #17563, #17564, #17565, #17585, #17587, #17630, #17641, #17642, #17646, #17650, #17659, #17681, #17694, #17706, #17726, #17730, #17733, #17734, #17735, #17745, #17749, #17769, #17786, #17787, #17788, #17798, #17799, #17807 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=TYPE, soglia 5 | #17595 `TYPE <- (ERECTED<=0, REL-L<=0, RIVER<=1, T-OR-D<=15) [RHS<=5]` | #17704, #17736 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #17649 `TYPE <- (LENGTH<=70, LOCATION<=11, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=11, T-OR-D<=15) [RHS<=5]` | #17800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #17794 `TYPE <- (LENGTH<=70, LOCATION<=11, PURPOSE<=6, REL-L<=0, RIVER<=11, T-OR-D<=15) [RHS<=5]` | #17801 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #17863 `TYPE <- (ERECTED<=15, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #17948, #18109, #18406, #18622 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #18330 `TYPE <- (ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #17869, #17921, #18091, #18102, #18168, #18175, #18176, #18218, #18219, #18290, #18384, #18418, #18430, #18434, #18441, #18442, #18443, #18444, #18485, #18528, #18538, #18540, #18551, #18605, #18658, #18721, #18722, #18759, #18760 | condizione ridondante × 29 |
| RHS=TYPE, soglia 0 | #18633 `TYPE <- (CLEAR-G<=15, LENGTH<=130, LOCATION<=0, SPAN<=5) [RHS<=0]` | #17897, #17900, #17997, #18092, #18093, #18259, #18275, #18349, #18398, #18431, #18530, #18541, #18543, #18732, #18794, #18799 | condizione ridondante × 16 |
| RHS=TYPE, soglia 0 | #18585 `TYPE <- (ERECTED<=0, LOCATION<=2, REL-L<=0, T-OR-D<=15) [RHS<=0]` | #18291, #18550 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #18666 `TYPE <- (ID<=2, LENGTH<=70, LOCATION<=11, PURPOSE<=6, REL-L<=0, RIVER<=11, T-OR-D<=15) [RHS<=0]` | #18425 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 12020 | `MATERIAL <- (LANES<=1.5) [RHS<=5]` | 62 |
| 12028 | `MATERIAL <- (SPAN<=15) [RHS<=5]` | 91 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 67.09%; il minimo è 67.09%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18844 a 16902 regole riduce il termine quadratico di circa **1.2 volte** ((18844/16902)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 16438 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_14_5/soglia_15/rfd_potate_bridges_14_5_soglia_15.csv`
