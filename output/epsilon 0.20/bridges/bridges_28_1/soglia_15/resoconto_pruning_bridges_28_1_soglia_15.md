# Potatura semantica delle RFD — bridges_28_1, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_bridges.csv`
- Dataset: `bridges_28_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18844 |
| RFD dopo il pruning | 16063 |
| RFD rimosse | 2781 |
| Riduzione | 14.8% |
| Gruppi (RHS, soglia RHS) | 61 |
| Cluster totali | 16063 |
| Cluster con più di una RFD | 423 |
| Cluster da una sola RFD | 15640 |
| RFD con donor set vuoto (non fuse) | 15426 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.38x |

## Lettura del risultato

La riduzione è 14.8% (2781 regole su 18844). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 423 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 4 regole; rappresentante scelta: #6841 `PURPOSE <- (ERECTED<=14, LOCATION<=15, SPAN<=15, TYPE<=5) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6794 | `PURPOSE <- (CLEAR-G<=15, ERECTED<=14, LOCATION<=15, SPAN<=15, TYPE<=5) [RHS<=7]` | 5 | 46 | 0.1389 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 6841 | `PURPOSE <- (ERECTED<=14, LOCATION<=15, SPAN<=15, TYPE<=5) [RHS<=7]` | 4 | 47 | 0.1622 | 0.0000 | **rappresentante** |

La regola #6794 ha 5 attributi LHS contro 4 di #6841, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=PURPOSE, soglia RHS=8. Cluster di 8 regole; rappresentante scelta: #6682 `PURPOSE <- (T-OR-D<=15) [RHS<=8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6681 | `PURPOSE <- (RIVER<=15) [RHS<=8]` | 1 | 558 | 0.6370 | 0.0816 | sbilanciata (somma distanze 0.6370 contro 0.0816) |
| 6682 | `PURPOSE <- (T-OR-D<=15) [RHS<=8]` | 1 | 576 | 0.0816 | 0.0000 | **rappresentante** |
| 6687 | `PURPOSE <- (REL-L<=15) [RHS<=8]` | 1 | 485 | 0.1052 | 0.0000 | sbilanciata (somma distanze 0.1052 contro 0.0816) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #6682 ha la somma di distanze minima (0.0816). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #6681 (0.6370). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 15 | #3406 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1) [RHS<=15]` | #3452, #3470, #3489, #3508, #3509, #3519 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 15 | #3407 `LOCATION <- (ERECTED<=7, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=15]` | #3409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3408 `LOCATION <- (ERECTED<=12, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=5) [RHS<=15]` | #3473 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3410 `LOCATION <- (ID<=2, LENGTH<=80, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=15]` | #3437, #3469 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3411 `LOCATION <- (LENGTH<=40, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=15]` | #3443 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3412 `LOCATION <- (LENGTH<=80, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=15]` | #3418, #3484 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3522 `LOCATION <- (LENGTH<=40, REL-L<=1, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=15]` | #3416, #3436, #3468 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 15 | #3504 `LOCATION <- (ID<=1, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=15]` | #3417 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3477 `LOCATION <- (LANES<=1.5, LENGTH<=110, PURPOSE<=6, RIVER<=1) [RHS<=15]` | #3420, #3422, #3429, #3430, #3434, #3440, #3442, #3451, #3453, #3471, #3486, #3529 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 15 | #3421 `LOCATION <- (ERECTED<=7, LANES<=1.5, RIVER<=1) [RHS<=15]` | #3426 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3457 `LOCATION <- (ID<=1, LENGTH<=90, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=15]` | #3427 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3491 `LOCATION <- (ID<=1, LENGTH<=90, RIVER<=1, TYPE<=6) [RHS<=15]` | #3428, #3441, #3474, #3507, #3537 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 15 | #3433 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=0, RIVER<=15, TYPE<=6) [RHS<=15]` | #3521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3475 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=50, REL-L<=0, T-OR-D<=15, TYPE<=6) [RHS<=15]` | #3435, #3510 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3501 `LOCATION <- (LENGTH<=80, REL-L<=1, RIVER<=11, T-OR-D<=15, TYPE<=5) [RHS<=15]` | #3445, #3523, #3524, #3541 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 15 | #3518 `LOCATION <- (LENGTH<=40, REL-L<=1, RIVER<=11, TYPE<=6) [RHS<=15]` | #3454 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3458 `LOCATION <- (LENGTH<=20, RIVER<=11, SPAN<=5, T-OR-D<=15) [RHS<=15]` | #3499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3461 `LOCATION <- (ERECTED<=15, ID<=1, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=15]` | #3465 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3462 `LOCATION <- (ERECTED<=12, ID<=1, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=15]` | #3463 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3483 `LOCATION <- (LENGTH<=80, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=15]` | #3467, #3500, #3542 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 15 | #3472 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=15, TYPE<=6) [RHS<=15]` | #3528 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3478 `LOCATION <- (ERECTED<=15, LENGTH<=100, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=15]` | #3482 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3479 `LOCATION <- (LENGTH<=30, RIVER<=11, T-OR-D<=15, TYPE<=6) [RHS<=15]` | #3532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3496 `LOCATION <- (ERECTED<=15, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=5) [RHS<=15]` | #3485 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3503 `LOCATION <- (ID<=1, PURPOSE<=6, RIVER<=1, SPAN<=15, TYPE<=4) [RHS<=15]` | #3497 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3512 `LOCATION <- (LANES<=1.5, LENGTH<=150, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=15]` | #3525 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3534 `LOCATION <- (ERECTED<=15, LANES<=1.5, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=15) [RHS<=15]` | #3536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3539 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=80, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=15]` | #3540 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3543 `LOCATION <- (CLEAR-G<=15, LENGTH<=90, REL-L<=1, RIVER<=11, SPAN<=3, T-OR-D<=15, TYPE<=6) [RHS<=15]` | #3544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3603 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=70, PURPOSE<=6) [RHS<=14]` | #3545, #3553, #3595, #3597 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 14 | #3546 `LOCATION <- (LENGTH<=150, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=14]` | #3575, #3587, #3605, #3606 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 14 | #3547 `LOCATION <- (LENGTH<=90, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=14]` | #3576, #3590 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 14 | #3548 `LOCATION <- (ID<=2, LENGTH<=70, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=14]` | #3572 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3550 `LOCATION <- (ERECTED<=6, LANES<=1.5, RIVER<=1, SPAN<=5) [RHS<=14]` | #3551, #3586 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 14 | #3557 `LOCATION <- (ERECTED<=15, LANES<=1.5, MATERIAL<=2, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=14]` | #3568 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3561 `LOCATION <- (LENGTH<=40, PURPOSE<=6, REL-L<=1, RIVER<=11, TYPE<=6) [RHS<=14]` | #3578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3569 `LOCATION <- (LANES<=1.5, LENGTH<=150, MATERIAL<=4, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=14]` | #3589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3577 `LOCATION <- (LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=14]` | #3570, #3580, #3581, #3596 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 14 | #3593 `LOCATION <- (ERECTED<=7, LANES<=1.5, RIVER<=1, TYPE<=7) [RHS<=14]` | #3607 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3698 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=30, PURPOSE<=6, TYPE<=4) [RHS<=13]` | #3608, #3658, #3665, #3700, #3702, #3703 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 13 | #3612 `LOCATION <- (ERECTED<=8, LANES<=1.5, REL-L<=0, RIVER<=1, TYPE<=5) [RHS<=13]` | #3613 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3624 `LOCATION <- (ERECTED<=7, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=13]` | #3614 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3620 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=50, PURPOSE<=6, REL-L<=1, RIVER<=15, TYPE<=5) [RHS<=13]` | #3725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3621 `LOCATION <- (LENGTH<=140, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=13]` | #3622, #3688, #3690 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 13 | #3625 `LOCATION <- (ID<=2, LENGTH<=40, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=13]` | #3627, #3653, #3710, #3714 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3669 `LOCATION <- (LENGTH<=100, REL-L<=1, RIVER<=11, TYPE<=4) [RHS<=13]` | #3628, #3629, #3630, #3654, #3655, #3661, #3670, #3692, #3711, #3715, #3717 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3723 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=0.9, RIVER<=1, TYPE<=5) [RHS<=13]` | #3633, #3637 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3634 `LOCATION <- (ERECTED<=12, LANES<=1.5, PURPOSE<=6, RIVER<=1, SPAN<=15, TYPE<=7) [RHS<=13]` | #3687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3639 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=0.9, MATERIAL<=2, RIVER<=1, TYPE<=7) [RHS<=13]` | #3727 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3695 `LOCATION <- (ID<=1, LENGTH<=100, PURPOSE<=6, RIVER<=11, TYPE<=5) [RHS<=13]` | #3641, #3679, #3701 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 13 | #3645 `LOCATION <- (LENGTH<=10, RIVER<=11, T-OR-D<=15, TYPE<=6) [RHS<=13]` | #3646, #3659, #3675, #3676 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3647 `LOCATION <- (CLEAR-G<=15, LENGTH<=30, PURPOSE<=6, RIVER<=11, TYPE<=6) [RHS<=13]` | #3682 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3686 `LOCATION <- (CLEAR-G<=15, ERECTED<=12, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=13]` | #3657 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3660 `LOCATION <- (ID<=2, LENGTH<=40, MATERIAL<=4, REL-L<=1, RIVER<=11, TYPE<=6) [RHS<=13]` | #3662, #3684 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 13 | #3673 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=0.9, LENGTH<=110, REL-L<=0, TYPE<=7) [RHS<=13]` | #3672 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3680 `LOCATION <- (ID<=1, LANES<=1.5, PURPOSE<=6, REL-L<=15, RIVER<=1, SPAN<=15, TYPE<=4) [RHS<=13]` | #3691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3724 `LOCATION <- (ERECTED<=9, ID<=1, LANES<=1.5, RIVER<=1, TYPE<=5) [RHS<=13]` | #3699, #3705 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3704 `LOCATION <- (ERECTED<=15, LANES<=1.5, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=5) [RHS<=13]` | #3719 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3735 `LOCATION <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=6, REL-L<=1, SPAN<=5, TYPE<=7) [RHS<=12]` | #3980 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3738 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1, T-OR-D<=15) [RHS<=12]` | #3787 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3999 `LOCATION <- (LENGTH<=70, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=12]` | #3740, #3741, #3749, #3797, #3823, #3941, #4008, #4048, #4049 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 12 | #3742 `LOCATION <- (LENGTH<=70, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=4) [RHS<=12]` | #3767, #3974, #4057 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3747 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=12]` | #3848, #3871, #3981, #3983, #4046, #4050 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #3807 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1, TYPE<=5) [RHS<=12]` | #3748, #3777, #3780, #3799, #3811, #3813, #3814, #3838, #3839, #3850, #3852, #3855, #3867, #3874, #3903, #3955, #3965, #3973, #3978, #3982, #3989, #4001, #4002, #4003, #4004, #4005, #4014, #4020 | condizione ridondante × 28 |
| RHS=LOCATION, soglia 12 | #3750 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=12]` | #3751, #3869, #3967, #3968, #4034, #4035, #4058 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3922 `LOCATION <- (ERECTED<=6, LANES<=1.5, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #3752, #3790, #3972 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #3907 `LOCATION <- (LANES<=1.5, LENGTH<=110, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #3755, #3816, #3817, #3826, #3836, #3882, #3883, #3894, #3895, #3904, #3908, #3930, #3931, #3954, #3966, #3975, #3976, #3977, #3997, #4000, #4009, #4021, #4030, #4031 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #3766 `LOCATION <- (ID<=1, LENGTH<=70, REL-L<=0, RIVER<=15, TYPE<=3) [RHS<=12]` | #3834, #3835, #3873, #3911, #3990, #4022 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3768 `LOCATION <- (LENGTH<=70, PURPOSE<=6, REL-L<=15, SPAN<=5, T-OR-D<=15, TYPE<=3) [RHS<=12]` | #3951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3991 `LOCATION <- (LENGTH<=20, PURPOSE<=6, RIVER<=11, SPAN<=5, T-OR-D<=15) [RHS<=12]` | #3779 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3800 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=90, REL-L<=0, T-OR-D<=15, TYPE<=5) [RHS<=12]` | #4045, #4060 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #3801 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5) [RHS<=12]` | #3802, #3905 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3808 `LOCATION <- (ERECTED<=14, LENGTH<=100, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=12]` | #3809, #3844, #3845, #3885, #3886, #3914 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3840 `LOCATION <- (CLEAR-G<=15, LENGTH<=10, RIVER<=11, SPAN<=5) [RHS<=12]` | #3964 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3841 `LOCATION <- (ID<=2, LENGTH<=70, RIVER<=1, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=12]` | #3843, #3898, #3940, #4006 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #3842 `LOCATION <- (ID<=2, LENGTH<=70, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=12]` | #3896, #3897, #3998 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3856 `LOCATION <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=7) [RHS<=12]` | #4028 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3863 `LOCATION <- (ERECTED<=1, LANES<=1.5, RIVER<=1, TYPE<=4) [RHS<=12]` | #3970, #4016 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #3884 `LOCATION <- (LENGTH<=100, PURPOSE<=6, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=12]` | #4024, #4025 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #4026 `LOCATION <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=6, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=12]` | #3909, #3950, #3952, #4023 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=LOCATION, soglia 12 | #3917 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1, SPAN<=5) [RHS<=12]` | #3995, #4007 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #4027 `LOCATION <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=6, SPAN<=3, T-OR-D<=15, TYPE<=6) [RHS<=12]` | #3961 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3986 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=80, RIVER<=11, T-OR-D<=15, TYPE<=6) [RHS<=12]` | #4033 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #4043 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=0.9, LENGTH<=100, REL-L<=0, RIVER<=15, TYPE<=7) [RHS<=12]` | #4044, #4047 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 11 | #4061 `LOCATION <- (CLEAR-G<=15, LENGTH<=30, PURPOSE<=6, REL-L<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #4168, #4174 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4137 `LOCATION <- (LENGTH<=50, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=11]` | #4062, #4068, #4069, #4074, #4080, #4133, #4143, #4147, #4171 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 11 | #4070 `LOCATION <- (ID<=1, LENGTH<=90, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #4169, #4204 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #4071 `LOCATION <- (LENGTH<=50, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=4) [RHS<=11]` | #4096 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4077 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=11]` | #4078, #4127, #4185 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4113 `LOCATION <- (ERECTED<=1, LANES<=1.5, REL-L<=1, RIVER<=1) [RHS<=11]` | #4083, #4140, #4175 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 11 | #4087 `LOCATION <- (CLEAR-G<=15, ID<=1, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=11]` | #4095 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4121 `LOCATION <- (LENGTH<=40, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=11]` | #4108, #4166 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=LOCATION, soglia 11 | #4109 `LOCATION <- (LANES<=1.5, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=11]` | #4165, #4173 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #4144 `LOCATION <- (ID<=1, LENGTH<=100, RIVER<=11, TYPE<=5) [RHS<=11]` | #4118, #4146 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4135 `LOCATION <- (ERECTED<=11, LENGTH<=90, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=11]` | #4136, #4162, #4189 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 11 | #4139 `LOCATION <- (LANES<=1.5, LENGTH<=40, MATERIAL<=4, PURPOSE<=6, REL-L<=1, TYPE<=6) [RHS<=11]` | #4201 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4157 `LOCATION <- (LANES<=1.5, LENGTH<=40, MATERIAL<=4, REL-L<=0, SPAN<=5, TYPE<=6) [RHS<=11]` | #4159, #4205 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 11 | #4158 `LOCATION <- (ID<=2, LENGTH<=40, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=11]` | #4202, #4206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 11 | #4160 `LOCATION <- (ID<=2, LENGTH<=50, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=11]` | #4203 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4180 `LOCATION <- (LENGTH<=50, REL-L<=1, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=11]` | #4161, #4176, #4181, #4193 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 10 | #4216 `LOCATION <- (CLEAR-G<=15, ID<=1, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=10]` | #4251 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #4250 `LOCATION <- (ID<=1, LANES<=1.5, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=10]` | #4225, #4231 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 10 | #4258 `LOCATION <- (ID<=2, LANES<=1.5, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=10]` | #4263 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4298 `LOCATION <- (LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=8]` | #4318, #4322, #4330, #4331, #4333, #4338, #4341, #4342, #4349, #4364, #4366, #4374, #4376, #4386, #4393, #4394, #4401, #4414 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 8 | #4301 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=50, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=8]` | #4380, #4381, #4407 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 8 | #4346 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=8]` | #4303, #4335, #4368, #4369, #4404 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 8 | #4310 `LOCATION <- (LENGTH<=50, PURPOSE<=6, REL-L<=15, SPAN<=5, T-OR-D<=15, TYPE<=3) [RHS<=8]` | #4384, #4415 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 8 | #4323 `LOCATION <- (LANES<=1.5, LENGTH<=50, RIVER<=11, TYPE<=5) [RHS<=8]` | #4311, #4324, #4328, #4344, #4360, #4385, #4388, #4403 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 8 | #4312 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=50, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=8]` | #4367, #4412 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #4314 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=70, PURPOSE<=6, TYPE<=3) [RHS<=8]` | #4378, #4391, #4411 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4316 `LOCATION <- (LENGTH<=50, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=8]` | #4340 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4334 `LOCATION <- (LANES<=1.5, LENGTH<=70, MATERIAL<=4, REL-L<=0, TYPE<=5) [RHS<=8]` | #4387 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #4351 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=50, PURPOSE<=6, SPAN<=3, T-OR-D<=15, TYPE<=6) [RHS<=8]` | #4398 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4400 `LOCATION <- (CLEAR-G<=15, LENGTH<=50, PURPOSE<=6, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=8]` | #4352, #4371, #4372, #4399 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=LOCATION, soglia 8 | #4379 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=40, MATERIAL<=4, PURPOSE<=6, TYPE<=6) [RHS<=8]` | #4355, #4390 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4373 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=50, PURPOSE<=6, RIVER<=11, SPAN<=3, TYPE<=6) [RHS<=8]` | #4375, #4402, #4413 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 7 | #4796 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=40, PURPOSE<=6) [RHS<=7]` | #4417, #4463 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #4418 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=100, PURPOSE<=6, RIVER<=15, TYPE<=4) [RHS<=7]` | #4459, #4462, #4563, #4579, #4580, #4588, #4589, #4616, #4700, #4767, #4769, #4776, #4778 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LOCATION, soglia 7 | #4447 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #4419, #4427, #4452, #4493, #4500, #4508, #4516, #4529, #4636, #4677, #4678, #4680, #4682, #4701, #4707, #4717, #4718, #4779, #4780, #4781 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LOCATION, soglia 7 | #4604 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=10, PURPOSE<=6, TYPE<=7) [RHS<=7]` | #4421, #4438, #4446, #4456, #4549, #4565, #4607, #4699, #4711 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 7 | #4423 `LOCATION <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=80, MATERIAL<=4, REL-L<=0, RIVER<=11, TYPE<=6) [RHS<=7]` | #4574, #4619 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #4424 `LOCATION <- (LANES<=1.5, LENGTH<=40, RIVER<=1, T-OR-D<=15) [RHS<=7]` | #4490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4425 `LOCATION <- (LANES<=1.5, LENGTH<=20, RIVER<=11, T-OR-D<=15) [RHS<=7]` | #4626 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4489 `LOCATION <- (LANES<=1.5, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | #4431, #4432, #4485, #4571, #4587, #4726, #4747, #4762, #4770, #4795 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 7 | #4569 `LOCATION <- (LENGTH<=100, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=7]` | #4433, #4469, #4471, #4543, #4553, #4555, #4561, #4570, #4591, #4642, #4685, #4749, #4763 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4434 `LOCATION <- (LENGTH<=30, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=4) [RHS<=7]` | #4474, #4499 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #4436 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=110, RIVER<=11, TYPE<=5) [RHS<=7]` | #4442, #4443, #4445, #4466, #4472, #4473, #4494, #4496, #4552, #4708, #4798, #4799 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 6 |
| RHS=LOCATION, soglia 7 | #4603 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=40, PURPOSE<=6, TYPE<=4) [RHS<=7]` | #4437, #4439, #4449, #4450, #4464, #4527, #4550, #4578, #4581, #4582, #4663, #4664, #4758, #4759, #4775 | condizione ridondante × 15 |
| RHS=LOCATION, soglia 7 | #4441 `LOCATION <- (LENGTH<=40, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #4458, #4476, #4502, #4509, #4510, #4511, #4520, #4528, #4532, #4557, #4558, #4575, #4609, #4613, #4624, #4648, #4649, #4650, #4651, #4654, #4657, #4661, #4662, #4668, #4695, #4696, #4705, #4706, #4721, #4722, #4738, #4745, #4754, #4755, #4768, #4777, #4791, #4792, #4797 | condizione ridondante × 39 |
| RHS=LOCATION, soglia 7 | #4477 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=40, RIVER<=11) [RHS<=7]` | #4444, #4470, #4497 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #4448 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=40, PURPOSE<=6, RIVER<=11) [RHS<=7]` | #4605, #4623, #4671, #4679, #4716, #4783, #4789, #4801 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #4451 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=100, REL-L<=0, SPAN<=5) [RHS<=7]` | #4660, #4713, #4724, #4728 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4483 `LOCATION <- (LENGTH<=110, PURPOSE<=6, REL-L<=0, RIVER<=1, TYPE<=5) [RHS<=7]` | #4453, #4461, #4480, #4484, #4507, #4517, #4518, #4526, #4537, #4539, #4542, #4560, #4627, #4635, #4637, #4638, #4672, #4690, #4714, #4720, #4733, #4741, #4744, #4782, #4793 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 7 | #4475 `LOCATION <- (LENGTH<=40, PURPOSE<=6, REL-L<=15, SPAN<=5, T-OR-D<=15, TYPE<=3) [RHS<=7]` | #4693, #4794 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #4478 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=110, RIVER<=1) [RHS<=7]` | #4590, #4596 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #4515 `LOCATION <- (LANES<=1.5, LENGTH<=40, RIVER<=11, TYPE<=5) [RHS<=7]` | #4481, #4482, #4501, #4538, #4598, #4669, #4687, #4688, #4712, #4734, #4742 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 7 | #4521 `LOCATION <- (LANES<=1.5, LENGTH<=40, RIVER<=11, T-OR-D<=15, TYPE<=6) [RHS<=7]` | #4495, #4551, #4554, #4556, #4562, #4641, #4686 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4772 `LOCATION <- (LENGTH<=110, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #4504, #4525, #4547, #4614, #4655, #4658, #4675, #4737, #4753, #4773 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4530 `LOCATION <- (LANES<=1.5, LENGTH<=40, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=7]` | #4622, #4656, #4659 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #4683 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=40, PURPOSE<=6, RIVER<=13, SPAN<=5, TYPE<=6) [RHS<=7]` | #4540, #4667, #4764 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4567 `LOCATION <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=7]` | #4752 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #4583 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=7]` | #4697 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #4666 `LOCATION <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6, RIVER<=15, SPAN<=5, TYPE<=5) [RHS<=7]` | #4617, #4750, #4751 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #4951 `LOCATION <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=100, REL-L<=0, RIVER<=11, TYPE<=5) [RHS<=6]` | #4806, #4807, #4903, #4943, #4952, #4999, #5050, #5106 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #5107 `LOCATION <- (LANES<=1.5, LENGTH<=70, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #4814, #4825, #4866, #4877, #4950, #4980, #4990, #4992, #5092, #5097, #5098, #5123, #5125, #5141, #5176, #5192, #5193, #5194, #5230, #5232, #5257, #5258, #5281, #5282 | condizione ridondante × 24 |
| RHS=LOCATION, soglia 6 | #5036 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #4831, #4849, #4854, #4855, #4868, #4869, #4870, #4904, #4905, #4915, #4917, #4918, #4919, #4920, #4921, #4932, #4933, #4945, #4959, #4960, #4961, #4962, #4963, #4985, #4987, #5010, #5011, #5012, #5013, #5033, #5041, #5043, #5072, #5073, #5074, #5075, #5076, #5077, #5104, #5115, #5116, #5119, #5120, #5121, #5145, #5146, #5154, #5155, #5156, #5179, #5180, #5181, #5183, #5184, #5187, #5189, #5191, #5210, #5211, #5212, #5213, #5214, #5215, #5216, #5217, #5227, #5233, #5238, #5239, #5240, #5241, #5242, #5243, #5245, #5247, #5254, #5274, #5275, #5276, #5277, #5278, #5283 | condizione ridondante × 82 |
| RHS=LOCATION, soglia 6 | #4867 `LOCATION <- (LANES<=1.5, LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=6]` | #4832, #4841, #4842, #4880, #4889, #4896, #4900, #4901, #4902, #4914, #4942, #4948, #4949, #4956, #5052, #5054, #5090, #5094, #5095, #5096, #5099, #5102, #5127, #5128, #5129, #5130, #5175, #5195, #5197, #5219, #5229, #5231, #5237, #5260, #5261, #5285, #5286 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 6 | #4871 `LOCATION <- (LENGTH<=40, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=6]` | #4862, #4998, #5014, #5112, #5133, #5244 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #5108 `LOCATION <- (LANES<=1.5, LENGTH<=50, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=6]` | #4875, #4899, #4991, #5053, #5093, #5126, #5218, #5259 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 6 | #5113 `LOCATION <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6, RIVER<=15, SPAN<=5, TYPE<=4) [RHS<=6]` | #4935, #5142, #5228 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #4936 `LOCATION <- (CLEAR-G<=15, LENGTH<=50, PURPOSE<=6, REL-L<=1, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=6]` | #4964, #5042, #5118, #5143 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #5009 `LOCATION <- (ID<=2, LENGTH<=40, PURPOSE<=6, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=6]` | #5028, #5117, #5246 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #5425 `LOCATION <- (LANES<=1.5, LENGTH<=40, PURPOSE<=6, SPAN<=5, TYPE<=3) [RHS<=5]` | #5288, #5290, #5293, #5309, #5340, #5363, #5384, #5386, #5396, #5410, #5412, #5426, #5440, #5448, #5449, #5459, #5460 | condizione ridondante × 17 |
| RHS=LOCATION, soglia 5 | #5303 `LOCATION <- (LENGTH<=10, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=5]` | #5331, #5334, #5343, #5356, #5407, #5417, #5451, #5452 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #5466 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=10, PURPOSE<=6, TYPE<=5) [RHS<=5]` | #5307, #5369, #5418, #5467 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #5535 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=70, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=4]` | #5471, #5472, #5503, #5504, #5536, #5569, #5620, #5669, #5698, #5701, #5702, #5719, #5724, #5725, #5750, #5751, #5761, #5762 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 4 | #5525 `LOCATION <- (ERECTED<=11, LENGTH<=100, PURPOSE<=6, REL-L<=1, RIVER<=11, T-OR-D<=15, TYPE<=5) [RHS<=4]` | #5526, #5576, #5654, #5656, #5657, #5758 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LOCATION, soglia 3 | #5948 `LOCATION <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=0, RIVER<=11) [RHS<=3]` | #5851, #5883 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 8 | #6682 `PURPOSE <- (T-OR-D<=15) [RHS<=8]` | #6681, #6683, #6686, #6687, #6688, #6690, #6691 | sbilanciata × 7 |
| RHS=PURPOSE, soglia 7 | #6711 `PURPOSE <- (ERECTED<=6, LENGTH<=40, SPAN<=5) [RHS<=7]` | #6693, #6912 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6694 `PURPOSE <- (ERECTED<=3, REL-L<=0, RIVER<=11, SPAN<=15) [RHS<=7]` | #6749, #6785, #6792, #6827, #6867 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #6917 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #6695, #6709, #6830, #6886 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #6696 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #6740 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6697 `PURPOSE <- (LENGTH<=40, SPAN<=5, TYPE<=4) [RHS<=7]` | #6698 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6699 `PURPOSE <- (CLEAR-G<=15, ERECTED<=14, LENGTH<=150, TYPE<=5) [RHS<=7]` | #6775, #6814 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #6739 `PURPOSE <- (ERECTED<=15, LENGTH<=20, TYPE<=5) [RHS<=7]` | #6700, #6716, #6742, #6763, #6804, #6809, #6883, #6889, #6910, #6911, #6920 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6800 `PURPOSE <- (ERECTED<=15, LOCATION<=2, MATERIAL<=2, SPAN<=15) [RHS<=7]` | #6702, #6796 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6799 `PURPOSE <- (ERECTED<=14, LOCATION<=15, MATERIAL<=2, SPAN<=15) [RHS<=7]` | #6703, #6764 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6836 `PURPOSE <- (CLEAR-G<=15, ERECTED<=3, RIVER<=11, SPAN<=15) [RHS<=7]` | #6704, #6777 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #6902 `PURPOSE <- (ERECTED<=6, LOCATION<=15, SPAN<=3) [RHS<=7]` | #6705, #6816, #6840 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6862 `PURPOSE <- (ID<=1, LENGTH<=40, MATERIAL<=2) [RHS<=7]` | #6706, #6802, #6844, #6866, #6904 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6760 `PURPOSE <- (ERECTED<=3, LOCATION<=15, T-OR-D<=15, TYPE<=7) [RHS<=7]` | #6707, #6845, #6864 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6710 `PURPOSE <- (ERECTED<=3, LENGTH<=150, SPAN<=5) [RHS<=7]` | #6868 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6712 `PURPOSE <- (ERECTED<=6, LENGTH<=150, SPAN<=3) [RHS<=7]` | #6743, #6865 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6713 `PURPOSE <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=7]` | #6752, #6824 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6714 `PURPOSE <- (LENGTH<=90, LOCATION<=1, TYPE<=4) [RHS<=7]` | #6717, #6721, #6722, #6734, #6735, #6750 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6771 `PURPOSE <- (ERECTED<=14, MATERIAL<=2, RIVER<=11, SPAN<=15) [RHS<=7]` | #6715, #6819, #6895 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6747 `PURPOSE <- (ERECTED<=14, RIVER<=11, SPAN<=15, TYPE<=5) [RHS<=7]` | #6718, #6720, #6795 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6723 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #6724, #6729, #6773, #6891 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6725 `PURPOSE <- (ERECTED<=4, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #6730, #6769 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6726 `PURPOSE <- (ERECTED<=2, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #6853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6852 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=4) [RHS<=7]` | #6728, #6805, #6806, #6807, #6849 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 7 | #6731 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=15, REL-L<=0, SPAN<=15) [RHS<=7]` | #6918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6732 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #6856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6741 `PURPOSE <- (ERECTED<=3, ID<=1, LENGTH<=150) [RHS<=7]` | #6817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6744 `PURPOSE <- (ERECTED<=15, LENGTH<=150, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #6882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6745 `PURPOSE <- (LENGTH<=40, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=7]` | #6825 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6915 `PURPOSE <- (ERECTED<=6, RIVER<=11, SPAN<=3) [RHS<=7]` | #6746, #6835, #6896 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6748 `PURPOSE <- (ERECTED<=15, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=7]` | #6837, #6838 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6916 `PURPOSE <- (LENGTH<=20, MATERIAL<=2, REL-L<=15) [RHS<=7]` | #6751, #6754, #6803, #6821, #6871 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #6753 `PURPOSE <- (LENGTH<=90, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #6823 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6756 `PURPOSE <- (ERECTED<=15, ID<=1, LENGTH<=150, MATERIAL<=2) [RHS<=7]` | #6780 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6921 `PURPOSE <- (ERECTED<=1, LENGTH<=150) [RHS<=7]` | #6762, #6922 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6808 `PURPOSE <- (ERECTED<=15, ID<=1, LENGTH<=150, TYPE<=3) [RHS<=7]` | #6766 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6772 `PURPOSE <- (ERECTED<=15, MATERIAL<=2, RIVER<=11, SPAN<=5) [RHS<=7]` | #6820 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6901 `PURPOSE <- (ERECTED<=4, LOCATION<=13, SPAN<=5) [RHS<=7]` | #6774 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6924 `PURPOSE <- (ERECTED<=6, LENGTH<=0) [RHS<=7]` | #6779 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6870 `PURPOSE <- (ERECTED<=2, REL-L<=0, RIVER<=11) [RHS<=7]` | #6781 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6783 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #6813 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6914 `PURPOSE <- (ERECTED<=4, RIVER<=11, SPAN<=5) [RHS<=7]` | #6784, #6826, #6885 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6786 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #6893 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6788 `PURPOSE <- (CLEAR-G<=15, ERECTED<=2, RIVER<=11) [RHS<=7]` | #6831, #6879 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6789 `PURPOSE <- (CLEAR-G<=15, ERECTED<=3, ID<=1, LOCATION<=9) [RHS<=7]` | #6872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6790 `PURPOSE <- (CLEAR-G<=15, ERECTED<=2, ID<=1, LOCATION<=15) [RHS<=7]` | #6848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6815 `PURPOSE <- (ERECTED<=15, LENGTH<=150, LOCATION<=2, TYPE<=5) [RHS<=7]` | #6793, #6842, #6897 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6841 `PURPOSE <- (ERECTED<=14, LOCATION<=15, SPAN<=15, TYPE<=5) [RHS<=7]` | #6794, #6892, #6894 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6797 `PURPOSE <- (ERECTED<=14, LENGTH<=150, MATERIAL<=2, RIVER<=11) [RHS<=7]` | #6829, #6858, #6898 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #6810 `PURPOSE <- (ERECTED<=4, ID<=1, LOCATION<=9, TYPE<=5) [RHS<=7]` | #6812, #6880 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #6811 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=15, TYPE<=7) [RHS<=7]` | #6881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6878 `PURPOSE <- (ERECTED<=4, MATERIAL<=2, RIVER<=11, T-OR-D<=15) [RHS<=7]` | #6839 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6863 `PURPOSE <- (ERECTED<=1, LOCATION<=1) [RHS<=7]` | #6847 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6887 `PURPOSE <- (LENGTH<=40, REL-L<=1, TYPE<=4) [RHS<=7]` | #6850 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6857 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #6851 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6923 `PURPOSE <- (ERECTED<=3, LENGTH<=10) [RHS<=7]` | #6869 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6875 `PURPOSE <- (ERECTED<=6, ID<=1, LOCATION<=15, SPAN<=3) [RHS<=7]` | #6873, #6874 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #6884 `PURPOSE <- (ERECTED<=15, LENGTH<=40, SPAN<=5, TYPE<=5) [RHS<=7]` | #6913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6909 `PURPOSE <- (ERECTED<=1, MATERIAL<=2) [RHS<=7]` | #6919 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #6937 `PURPOSE <- (ERECTED<=4, LOCATION<=4, MATERIAL<=2, REL-L<=0, T-OR-D<=15, TYPE<=6) [RHS<=6]` | #6927 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #6944 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, T-OR-D<=15, TYPE<=6) [RHS<=6]` | #6931 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #6943 `PURPOSE <- (ERECTED<=2, LOCATION<=2, REL-L<=0, T-OR-D<=15, TYPE<=7) [RHS<=6]` | #6947, #6958 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 4 | #6977 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, TYPE<=5) [RHS<=4]` | #6967, #6971, #6974 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 4 | #6978 `PURPOSE <- (ERECTED<=1, LOCATION<=4, REL-L<=0, TYPE<=5) [RHS<=4]` | #6973, #6990, #6995 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 4 | #6979 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=3, REL-L<=0, TYPE<=5) [RHS<=4]` | #6988 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #7030 `PURPOSE <- (ERECTED<=15, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #7001, #7005, #7059, #7067, #7070, #7099, #7104, #7131, #7161, #7163, #7167, #7171, #7191, #7230, #7258, #7293, #7300, #7303, #7309, #7310, #7311, #7312, #7315, #7360, #7361, #7388, #7414, #7420, #7429, #7433, #7517, #7563, #7592, #7594, #7609, #7622, #7624, #7640, #7653, #7694, #7751, #7816 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=PURPOSE, soglia 0 | #7114 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=0) [RHS<=0]` | #7002, #7008, #7036, #7057, #7068, #7080, #7084, #7092, #7093, #7095, #7101, #7103, #7107, #7113, #7119, #7142, #7158, #7159, #7160, #7164, #7172, #7180, #7187, #7193, #7199, #7205, #7206, #7207, #7226, #7237, #7259, #7269, #7287, #7288, #7289, #7295, #7302, #7305, #7306, #7307, #7323, #7324, #7331, #7342, #7352, #7353, #7357, #7372, #7373, #7394, #7395, #7396, #7408, #7423, #7430, #7438, #7443, #7444, #7454, #7456, #7469, #7475, #7482, #7486, #7487, #7488, #7500, #7503, #7505, #7507, #7509, #7531, #7532, #7536, #7540, #7543, #7555, #7578, #7593, #7602, #7613, #7614, #7646, #7649, #7650, #7658, #7663, #7731, #7741, #7746, #7757, #7759, #7760, #7765, #7766, #7767, #7775, #7777, #7783, #7788, #7814, #7828, #7831 | condizione ridondante × 102; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7032 `PURPOSE <- (ERECTED<=6, LENGTH<=0, RIVER<=11) [RHS<=0]` | #7004, #7006, #7007, #7069, #7100, #7105, #7127, #7129, #7130, #7138, #7141, #7170, #7201, #7210, #7256, #7283, #7301, #7339, #7347, #7350, #7355, #7356, #7359, #7375, #7382, #7384, #7389, #7424, #7478, #7504, #7521, #7533, #7591, #7595, #7626, #7659, #7702, #7703, #7704, #7705, #7733, #7754, #7756, #7785, #7833, #7835 | condizione ridondante × 44; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #7190 `PURPOSE <- (ERECTED<=9, LENGTH<=90, LOCATION<=5, TYPE<=5) [RHS<=0]` | #7009, #7012, #7013, #7014, #7079, #7090, #7117, #7292, #7428, #7489, #7490, #7491, #7492, #7502, #7527, #7541, #7642, #7644, #7645, #7688, #7690, #7692, #7713, #7719, #7721, #7722, #7723, #7724, #7771, #7784, #7836, #7839 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7485 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, TYPE<=4) [RHS<=0]` | #7015, #7017, #7019, #7020, #7098, #7112, #7215, #7216, #7270, #7271, #7299, #7392, #7461, #7462, #7544, #7565, #7566, #7728, #7729, #7800, #7801, #7854 | condizione ridondante × 22 |
| RHS=PURPOSE, soglia 0 | #7038 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=5, REL-L<=0, SPAN<=3) [RHS<=0]` | #7016, #7039, #7178, #7179, #7212, #7213, #7219, #7220, #7265, #7510, #7529, #7687, #7710 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #7484 `PURPOSE <- (ERECTED<=1, LOCATION<=4, REL-L<=0, TYPE<=4) [RHS<=0]` | #7018, #7091, #7272, #7393, #7585, #7730, #7761, #7799, #7853 | condizione ridondante × 9 |
| RHS=PURPOSE, soglia 0 | #7667 `PURPOSE <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, REL-L<=1) [RHS<=0]` | #7021, #7022, #7040, #7409, #7463, #7480, #7481, #7528, #7560, #7749, #7768, #7769, #7787, #7794, #7796 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #7028 `PURPOSE <- (LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=0]` | #7023, #7183, #7253, #7279, #7329, #7334, #7558, #7561, #7670, #7797, #7850 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7189 `PURPOSE <- (ERECTED<=13, LENGTH<=150, LOCATION<=1, TYPE<=5) [RHS<=0]` | #7025, #7027, #7048, #7049, #7082, #7118, #7148, #7240, #7242, #7245, #7247, #7248, #7354, #7446, #7458, #7459, #7460, #7511, #7589, #7632, #7635, #7636, #7643, #7691, #7716, #7808, #7838 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7840 `PURPOSE <- (ERECTED<=0, LENGTH<=150) [RHS<=0]` | #7034, #7304 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #7035 `PURPOSE <- (LANES<=1.5, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #7250, #7252, #7284, #7668, #7739, #7740 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 0 | #7043 `PURPOSE <- (ERECTED<=0, LOCATION<=15, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #7610, #7685 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #7249 `PURPOSE <- (LANES<=1.5, LENGTH<=20, LOCATION<=4, MATERIAL<=2) [RHS<=0]` | #7066, #7181, #7182, #7196, #7200, #7203, #7217, #7222, #7223, #7224, #7225, #7236, #7251, #7263, #7274, #7275, #7276, #7277, #7278, #7280, #7281, #7282, #7320, #7328, #7330, #7426, #7427, #7453, #7464, #7465, #7466, #7601, #7686, #7696, #7698, #7706, #7709, #7712, #7725, #7726, #7727, #7736, #7742, #7743, #7744, #7792, #7793, #7843, #7845, #7846, #7847 | condizione ridondante × 46; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 0 | #7192 `PURPOSE <- (ERECTED<=9, LENGTH<=150, LOCATION<=4, TYPE<=5) [RHS<=0]` | #7081, #7083, #7106, #7109, #7116, #7128, #7132, #7133, #7134, #7135, #7140, #7162, #7174, #7202, #7229, #7231, #7232, #7233, #7257, #7297, #7314, #7341, #7349, #7351, #7358, #7362, #7364, #7366, #7367, #7368, #7381, #7383, #7387, #7413, #7432, #7434, #7501, #7519, #7522, #7539, #7562, #7620, #7639, #7664, #7665, #7689, #7714, #7715, #7717, #7718, #7720, #7750, #7755, #7770, #7791, #7834, #7837 | condizione ridondante × 53; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #7089 `PURPOSE <- (ID<=1, LOCATION<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #7211 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #7333 `PURPOSE <- (LANES<=1.5, LENGTH<=80, LOCATION<=0) [RHS<=0]` | #7176, #7184, #7235, #7255, #7308, #7468, #7508, #7518, #7559, #7669, #7671, #7789, #7848 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7254 `PURPOSE <- (LANES<=1.5, LENGTH<=40, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #7185, #7842, #7849 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #7678 `PURPOSE <- (LANES<=1.5, LENGTH<=20, REL-L<=0, TYPE<=5) [RHS<=0]` | #7197, #7198, #7285, #7286 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #7208 `PURPOSE <- (LANES<=0.9, LENGTH<=0, LOCATION<=15, REL-L<=1, SPAN<=5) [RHS<=0]` | #7209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7273 `PURPOSE <- (ID<=1, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #7234, #7264, #7291, #7298, #7313, #7338, #7346, #7369, #7390, #7401, #7410, #7436, #7477, #7495, #7523, #7557, #7576, #7638, #7655, #7662, #7745, #7748, #7782, #7804, #7805, #7806, #7810, #7820 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7516 `PURPOSE <- (LANES<=1.5, LENGTH<=10, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=0]` | #7260, #7261, #7262, #7370, #7371, #7418, #7419, #7545, #7574, #7575, #7596, #7651, #7652, #7654, #7656, #7657, #7752, #7811, #7812, #7813, #7851, #7852 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=PURPOSE, soglia 0 | #7821 `PURPOSE <- (ID<=1, LENGTH<=90, LOCATION<=0) [RHS<=0]` | #7290, #7397, #7537, #7790, #7832 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 0 | #7431 `PURPOSE <- (ERECTED<=15, LANES<=0.9, LENGTH<=110, LOCATION<=3) [RHS<=0]` | #7365, #7405, #7425, #7437, #7535, #7590, #7603, #7621, #7623, #7627, #7641, #7660, #7734, #7815, #7822 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7803 `PURPOSE <- (ERECTED<=15, LANES<=0.9, LOCATION<=0, REL-L<=15) [RHS<=0]` | #7455, #7479, #7506, #7538, #7564, #7637, #7661, #7693, #7773, #7819 | condizione ridondante × 10 |
| RHS=PURPOSE, soglia 0 | #7513 `PURPOSE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=0, RIVER<=11) [RHS<=0]` | #7795 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7697 `PURPOSE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=90, LOCATION<=1, TYPE<=5) [RHS<=0]` | #7707, #7708 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LENGTH, soglia 0 | #8056 `LENGTH <- (ERECTED<=15, LOCATION<=0, MATERIAL<=2, PURPOSE<=6, T-OR-D<=15) [RHS<=0]` | #8057, #8071, #8084, #8097, #8120, #8136 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 1 | #8236 `LANES <- (ERECTED<=15, LENGTH<=20, RIVER<=11, T-OR-D<=15, TYPE<=7) [RHS<=1]` | #8523, #8649 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 1 | #8246 `LANES <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=0, RIVER<=11) [RHS<=1]` | #8237, #8240, #8247, #8313, #8319, #8321, #8322, #8375, #8376, #8388, #8438, #8439, #8441, #8449, #8450, #8488, #8489, #8501, #8502, #8522, #8613, #8710, #8712, #8720, #8722, #8732, #8733 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LANES, soglia 1 | #8665 `LANES <- (CLEAR-G<=15, ERECTED<=5, LOCATION<=1, REL-L<=0, SPAN<=15, T-OR-D<=15) [RHS<=1]` | #8273, #8274, #8625, #8676, #8715 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8278 `LANES <- (CLEAR-G<=15, ID<=1, LOCATION<=0, REL-L<=15, T-OR-D<=15) [RHS<=1]` | #8533, #8741 | condizione ridondante × 2 |
| RHS=LANES, soglia 1 | #8307 `LANES <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=20, SPAN<=5, T-OR-D<=15) [RHS<=1]` | #8419, #8524 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 1 | #8318 `LANES <- (CLEAR-G<=15, ERECTED<=9, LENGTH<=70, LOCATION<=6) [RHS<=1]` | #8536, #8603, #8638, #8639 | condizione ridondante × 4 |
| RHS=LANES, soglia 1 | #8320 `LANES <- (CLEAR-G<=15, ERECTED<=4, LENGTH<=70, LOCATION<=10) [RHS<=1]` | #8440, #8726 | condizione ridondante × 2 |
| RHS=LANES, soglia 1 | #8323 `LANES <- (CLEAR-G<=15, ERECTED<=5, LENGTH<=30, LOCATION<=15) [RHS<=1]` | #8724 | condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #8766 `LANES <- (ID<=1, LENGTH<=0, LOCATION<=7) [RHS<=1]` | #8378, #8395, #8413, #8482 | condizione ridondante × 4 |
| RHS=LANES, soglia 1 | #8480 `LANES <- (ERECTED<=11, LENGTH<=10, REL-L<=0) [RHS<=1]` | #8382, #8383, #8544 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8454 `LANES <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=10, REL-L<=0) [RHS<=1]` | #8742 | condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #8730 `LANES <- (ERECTED<=13, LOCATION<=0, T-OR-D<=15) [RHS<=1]` | #8605, #8614, #8619 | condizione ridondante × 3 |
| RHS=LANES, soglia 1 | #8664 `LANES <- (CLEAR-G<=15, ERECTED<=15, LOCATION<=1, REL-L<=0, SPAN<=5, T-OR-D<=15) [RHS<=1]` | #8626, #8677, #8714 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8643 `LANES <- (CLEAR-G<=15, ERECTED<=13, LENGTH<=70, LOCATION<=11, MATERIAL<=4, REL-L<=1) [RHS<=1]` | #8659, #8723 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 1 | #8666 `LANES <- (CLEAR-G<=15, ID<=1, LOCATION<=1, REL-L<=0, SPAN<=5, T-OR-D<=15) [RHS<=1]` | #8727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #9886 `LANES <- (CLEAR-G<=15, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #8782, #8843, #8893, #8894, #9178, #9590, #9761, #9801, #10014, #10035, #10258 | condizione ridondante × 11 |
| RHS=LANES, soglia 0 | #10101 `LANES <- (CLEAR-G<=15, ERECTED<=13, LENGTH<=20, PURPOSE<=7, RIVER<=11) [RHS<=0]` | #8794, #8795, #9027, #9054, #9055, #9095, #9096, #9369, #9782, #9783, #9867, #10027, #10102, #10230, #10231, #10412, #10414, #10415 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LANES, soglia 0 | #9689 `LANES <- (CLEAR-G<=15, ERECTED<=9, LENGTH<=90, LOCATION<=6, TYPE<=5) [RHS<=0]` | #8810, #8825, #8826, #8867, #8868, #8884, #8885, #8968, #9014, #9015, #9393, #9394, #9395, #9396, #9397, #9398, #9399, #9472, #9545, #9667, #9668, #9669, #9670, #9690, #9691, #9692, #9764, #9765, #9766, #9767, #9768, #9769, #9775, #9776, #9777, #9778, #9793, #9842, #9858, #9883, #9884, #9922, #9974, #10020, #10021, #10068, #10069, #10070, #10071, #10146, #10283, #10289, #10411, #10413, #10416 | condizione ridondante × 48; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=LANES, soglia 0 | #9172 `LANES <- (CLEAR-G<=15, ERECTED<=15, ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #8919, #8922, #8923, #8997, #9186, #9188, #9232, #9304, #9437, #9443, #9445, #9863, #9899, #9989, #10057, #10058, #10145, #10212, #10327, #10330, #10432 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LANES, soglia 0 | #8920 `LANES <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #9031, #9370, #9474 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #8925 `LANES <- (CLEAR-G<=15, ERECTED<=0, ID<=1, LOCATION<=9, T-OR-D<=15, TYPE<=7) [RHS<=0]` | #10113 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #8942 `LANES <- (ERECTED<=11, LENGTH<=10, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #8957, #10129 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #9161 `LANES <- (ERECTED<=15, LENGTH<=20, MATERIAL<=2, RIVER<=11, T-OR-D<=15) [RHS<=0]` | #9017, #9162, #9197, #9865, #10091 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #9019 `LANES <- (CLEAR-G<=15, ERECTED<=1, ID<=1, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=0]` | #9051, #9433, #9662, #9663, #9779, #9914, #10012, #10080 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #9056 `LANES <- (ID<=1, LENGTH<=0, TYPE<=5) [RHS<=0]` | #9099, #9719, #9784, #9921, #10149 | condizione ridondante × 5 |
| RHS=LANES, soglia 0 | #9077 `LANES <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=30, LOCATION<=15) [RHS<=0]` | #9078, #9408, #9597 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #10423 `LANES <- (ERECTED<=13, LOCATION<=0, PURPOSE<=7, T-OR-D<=15) [RHS<=0]` | #9334, #9473, #9746, #10424 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #9482 `LANES <- (ERECTED<=15, LOCATION<=0, PURPOSE<=5) [RHS<=0]` | #10115 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #9601 `LANES <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=10, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #9745 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #9685 `LANES <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=20, PURPOSE<=7, RIVER<=11, T-OR-D<=15) [RHS<=0]` | #10229, #10314 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #10180 `LANES <- (CLEAR-G<=15, ERECTED<=3, LOCATION<=1, REL-L<=0, SPAN<=15, T-OR-D<=15) [RHS<=0]` | #9984, #10202, #10274 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10462 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #10461, #10485, #10490, #10528, #10569, #10571, #10573, #10611, #10640, #10685, #10739, #10753, #10800, #10824, #10845, #10854, #10946, #10967, #11044, #11064, #11072, #11146, #11185, #11208, #11210 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=CLEAR-G, soglia 0 | #11079 `CLEAR-G <- (ERECTED<=13, LENGTH<=40, TYPE<=4) [RHS<=0]` | #10463, #10543, #10544, #10548, #10631, #10632, #10635, #10636, #10670, #10707, #10708, #10737, #10738, #10910, #10913, #10939, #10958, #10959, #11042, #11085, #11107 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10488 `CLEAR-G <- (ERECTED<=15, LOCATION<=0, MATERIAL<=4) [RHS<=0]` | #10467, #10476, #10523, #10524, #10594, #10655, #10662, #10713, #10740, #10774, #10786, #10799, #10804, #10805, #10818, #10889, #10925, #10983, #11056, #11095, #11109 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #10572 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #10487, #10504, #10505, #10527, #10568, #10686, #10802, #10825, #10842, #10853, #10855, #10860, #10887, #10945, #11043, #11045, #11075, #11145, #11148, #11186, #11191, #11209, #11211 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #11190 `CLEAR-G <- (LENGTH<=50, LOCATION<=14, MATERIAL<=2, REL-L<=1, RIVER<=13) [RHS<=0]` | #10495, #10541, #10542, #10930 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #10667 `CLEAR-G <- (LOCATION<=0, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #10604, #10605 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #11096 `CLEAR-G <- (LENGTH<=70, LOCATION<=15, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #10628, #10815, #11110 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #10754 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, RIVER<=1, T-OR-D<=15) [RHS<=0]` | #11004 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #11074 `CLEAR-G <- (LENGTH<=40, LOCATION<=13, REL-L<=0, TYPE<=7) [RHS<=0]` | #10844, #11061 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #10872 `CLEAR-G <- (LANES<=1.5, LOCATION<=1, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #11140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #11100 `CLEAR-G <- (ERECTED<=15, LANES<=1.5, LOCATION<=1, TYPE<=5) [RHS<=0]` | #11205 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11777 `T-OR-D <- (CLEAR-G<=15, ID<=1, LENGTH<=40, REL-L<=1, RIVER<=15) [RHS<=0]` | #11835 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #12024 `MATERIAL <- (T-OR-D<=15) [RHS<=5]` | #12025, #12028 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12200 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #12041, #12513, #12514 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12167 `MATERIAL <- (ID<=1, LENGTH<=150, LOCATION<=7, REL-L<=0) [RHS<=3]` | #12042, #12061, #12066, #12150, #12168, #12174, #12183, #12203, #12208, #12222, #12223, #12225, #12244, #12245, #12249, #12250, #12260, #12261, #12263, #12279, #12290, #12303, #12309, #12320, #12339, #12342, #12343, #12354, #12362, #12363, #12369, #12378, #12380, #12381, #12382, #12418, #12419, #12431, #12455, #12495, #12496, #12506, #12547, #12548, #12565 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 3 | #12451 `MATERIAL <- (ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0) [RHS<=3]` | #12046, #12084, #12118, #12498, #12581 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #12055 `MATERIAL <- (ERECTED<=15, LENGTH<=70, PURPOSE<=6, RIVER<=11) [RHS<=3]` | #12048, #12083, #12101, #12197, #12275, #12304, #12305, #12306, #12373, #12442, #12445, #12558, #12589 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12148 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=3]` | #12056, #12184, #12238, #12423 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12235 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=140) [RHS<=3]` | #12059, #12060, #12176, #12217, #12236, #12416, #12462, #12463, #12566, #12567, #12568 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12091 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #12062, #12137, #12140, #12201, #12253, #12255, #12361, #12594 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 3 | #12239 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=3]` | #12067, #12422 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12297 `MATERIAL <- (ERECTED<=10, LENGTH<=40, REL-L<=0) [RHS<=3]` | #12068, #12072, #12154, #12188, #12206, #12207, #12330, #12332 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 3 | #12075 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #12119, #12273, #12569 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12076 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, REL-L<=0) [RHS<=3]` | #12178, #12333, #12371, #12534, #12540 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12345 `MATERIAL <- (ERECTED<=13, LENGTH<=110, PURPOSE<=6, RIVER<=11, TYPE<=7) [RHS<=3]` | #12079, #12232, #12414, #12415, #12545, #12546 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12460 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=120) [RHS<=3]` | #12082, #12096, #12097, #12098, #12114, #12115, #12145, #12146, #12181, #12196, #12204, #12220, #12230, #12242, #12243, #12252, #12268, #12269, #12270, #12282, #12312, #12319, #12322, #12417, #12432, #12433, #12434, #12447, #12448, #12449, #12457, #12501, #12502, #12503, #12504, #12505, #12585, #12586, #12587 | condizione ridondante × 39 |
| RHS=MATERIAL, soglia 3 | #12356 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, LOCATION<=8) [RHS<=3]` | #12092, #12138, #12139, #12254, #12310, #12311, #12406, #12407 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 3 | #12541 `MATERIAL <- (ID<=1, LENGTH<=40, REL-L<=0, RIVER<=11) [RHS<=3]` | #12093, #12158, #12160, #12162, #12175, #12240, #12246, #12379, #12424, #12556 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 3 | #12364 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=110, REL-L<=0, TYPE<=7) [RHS<=3]` | #12095, #12598 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12597 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, TYPE<=7) [RHS<=3]` | #12099 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12467 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=6, SPAN<=3) [RHS<=3]` | #12105, #12106, #12107, #12111, #12219, #12241, #12274, #12289, #12298, #12314, #12315, #12323, #12391, #12421, #12537, #12538, #12539 | condizione ridondante × 17 |
| RHS=MATERIAL, soglia 3 | #12347 `MATERIAL <- (ERECTED<=7, LENGTH<=20) [RHS<=3]` | #12120, #12151, #12152, #12296, #12349, #12453, #12483 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12136 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=40, REL-L<=0) [RHS<=3]` | #12153, #12159, #12161, #12163, #12384 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #12147 `MATERIAL <- (ERECTED<=15, LOCATION<=1, PURPOSE<=6, TYPE<=15) [RHS<=3]` | #12485, #12500, #12592 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12155 `MATERIAL <- (ERECTED<=13, LENGTH<=70, PURPOSE<=6, REL-L<=15, SPAN<=3) [RHS<=3]` | #12393, #12439, #12440, #12487, #12577 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 3 | #12185 `MATERIAL <- (CLEAR-G<=15, LOCATION<=0, REL-L<=0, SPAN<=5, TYPE<=7) [RHS<=3]` | #12599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12187 `MATERIAL <- (ERECTED<=6, ID<=1, LENGTH<=110, REL-L<=0) [RHS<=3]` | #12251, #12331, #12413 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12218 `MATERIAL <- (LENGTH<=110, PURPOSE<=6, REL-L<=0, RIVER<=11, T-OR-D<=15, TYPE<=6) [RHS<=3]` | #12512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12366 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=3]` | #12530 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12582 `MATERIAL <- (CLEAR-G<=15, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=3, TYPE<=7) [RHS<=3]` | #12499, #12583 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12660 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, LOCATION<=13, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #12603, #12662, #12818, #12996, #12997, #12998, #13388 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12777 `MATERIAL <- (LANES<=1.5, LENGTH<=150, REL-L<=15, SPAN<=5, TYPE<=3) [RHS<=0]` | #12604, #12652, #12656, #12669, #12736, #12737, #12738, #12739, #12740, #12786, #12827, #12828, #12829, #12831, #12859, #12925, #12968, #12969, #12970, #12971, #12973, #12975, #12993, #12994, #12995, #13003, #13017, #13227, #13243, #13245, #13246, #13248, #13249, #13271, #13284, #13372, #13373, #13374, #13409, #13422 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 16 |
| RHS=MATERIAL, soglia 0 | #12609 `MATERIAL <- (ID<=1, LENGTH<=110, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #12619, #12620, #12667, #12721, #12727, #12799, #12836, #12872, #12933, #12964, #13014, #13031, #13077, #13156, #13196, #13214, #13223, #13260, #13278, #13339, #13377, #13394, #13445 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13035 `MATERIAL <- (ERECTED<=11, LENGTH<=70, PURPOSE<=7, REL-L<=0, RIVER<=11) [RHS<=0]` | #12612, #13037, #13039, #13236, #13472, #13473, #13474, #13475 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12617 `MATERIAL <- (LENGTH<=20, LOCATION<=2, TYPE<=4) [RHS<=0]` | #12659, #12661, #12752, #12753, #13079, #13108, #13109, #13110, #13111, #13152, #13206, #13207 | condizione ridondante × 12 |
| RHS=MATERIAL, soglia 0 | #12830 `MATERIAL <- (ERECTED<=15, LOCATION<=1, PURPOSE<=6, TYPE<=7) [RHS<=0]` | #12622, #13187, #13188, #13220, #13298, #13367, #13439, #13470, #13471 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #13116 `MATERIAL <- (ERECTED<=13, LENGTH<=70, REL-L<=0, TYPE<=5) [RHS<=0]` | #12624, #12892, #12894, #13119, #13145, #13180, #13181, #13183 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #13415 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=130, TYPE<=5) [RHS<=0]` | #12651, #12880, #13120, #13121, #13170, #13410, #13416 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12817 `MATERIAL <- (LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=11, T-OR-D<=15) [RHS<=0]` | #12653, #12788, #12791, #13417 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #13268 `MATERIAL <- (ID<=1, LENGTH<=40, PURPOSE<=7, REL-L<=0, RIVER<=11) [RHS<=0]` | #12654, #12696, #12790, #12798, #12850, #12902, #12921, #13186 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 0 | #12838 `MATERIAL <- (ERECTED<=10, LENGTH<=110, PURPOSE<=7, REL-L<=0, SPAN<=5) [RHS<=0]` | #12666, #12674, #12792 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #12671 `MATERIAL <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=5) [RHS<=0]` | #12673 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12719 `MATERIAL <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #12677, #12679, #12680, #12697, #12744, #12750, #12751, #12759, #12760, #12761, #12762, #12763, #12766, #12842, #12949, #12950, #12953, #12965, #13010, #13048, #13051, #13053, #13057, #13066, #13070, #13083, #13103, #13106, #13141, #13221, #13303, #13304, #13305, #13428, #13429 | condizione ridondante × 35 |
| RHS=MATERIAL, soglia 0 | #13124 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #12681, #12686, #12796, #12832, #12833, #12897, #12992, #13071, #13112, #13160, #13178, #13184, #13274, #13275, #13276, #13328, #13351 | condizione ridondante × 17 |
| RHS=MATERIAL, soglia 0 | #12684 `MATERIAL <- (ERECTED<=13, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #12693, #12837, #12840, #13113, #13143 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #12685 `MATERIAL <- (ERECTED<=6, LENGTH<=110, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #12692, #13040, #13118, #13216, #13217 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13117 `MATERIAL <- (ERECTED<=10, LENGTH<=110, REL-L<=0, TYPE<=3) [RHS<=0]` | #12695, #12893, #13198, #13199 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #12943 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=150, TYPE<=5) [RHS<=0]` | #12698, #12785, #12847, #12881, #12900, #12946, #13159, #13204, #13232, #13233, #13234, #13287, #13448, #13451 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12731 `MATERIAL <- (LENGTH<=40, LOCATION<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #12723, #12724, #12835, #12843, #12853, #12873, #12896, #12963, #12991, #13015, #13032, #13136, #13157, #13256, #13257, #13444, #13446 | condizione ridondante × 17 |
| RHS=MATERIAL, soglia 0 | #12741 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #13355 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13480 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, TYPE<=5) [RHS<=0]` | #12742, #13354 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #12745 `MATERIAL <- (LENGTH<=110, PURPOSE<=6, REL-L<=0, RIVER<=11, TYPE<=5) [RHS<=0]` | #12846, #12947, #12948, #13237, #13302, #13386 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #12983 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=80, PURPOSE<=7, REL-L<=0, TYPE<=7) [RHS<=0]` | #12851, #12852, #12984, #13021 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12920 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #13134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12923 `MATERIAL <- (CLEAR-G<=15, LENGTH<=130, PURPOSE<=6, RIVER<=11, TYPE<=5) [RHS<=0]` | #12924, #13161 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13477 `MATERIAL <- (LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=0]` | #12954, #12955, #12990, #13024, #13050, #13052, #13055, #13065, #13068, #13082, #13084, #13104, #13107, #13142, #13280, #13281, #13282, #13334, #13335, #13336, #13338, #13344, #13345, #13347, #13418, #13466, #13467 | condizione ridondante × 27 |
| RHS=MATERIAL, soglia 0 | #13238 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=70, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #13023 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13058 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #13455 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13273 `MATERIAL <- (ERECTED<=0, REL-L<=0, RIVER<=13) [RHS<=0]` | #13064 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13146 `MATERIAL <- (ERECTED<=2, ID<=1, LOCATION<=7, REL-L<=0, SPAN<=3) [RHS<=0]` | #13147, #13432 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #13454 `MATERIAL <- (ID<=1, LENGTH<=110, REL-L<=0, TYPE<=3) [RHS<=0]` | #13158, #13197, #13222, #13244, #13313, #13376, #13393 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #13185 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #13456, #13457 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13530 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=11) [RHS<=6]` | #13487, #13526, #13536, #13537, #13583, #13591, #13645, #13672 | condizione ridondante × 8 |
| RHS=SPAN, soglia 6 | #13513 `SPAN <- (LENGTH<=140, LOCATION<=2, REL-L<=1) [RHS<=6]` | #13488, #13492, #13514, #13572, #13670, #13707 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #13638 `SPAN <- (LANES<=0.9, LOCATION<=0, MATERIAL<=2, T-OR-D<=15) [RHS<=6]` | #13489, #13503, #13545, #13596, #13680 | condizione ridondante × 5 |
| RHS=SPAN, soglia 6 | #13490 `SPAN <- (ERECTED<=15, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=15) [RHS<=6]` | #13541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13515 `SPAN <- (LENGTH<=40, LOCATION<=15, REL-L<=0) [RHS<=6]` | #13493, #13524, #13569, #13688 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #13716 `SPAN <- (LENGTH<=20, PURPOSE<=6) [RHS<=6]` | #13505, #13535, #13559, #13714 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #13574 `SPAN <- (ERECTED<=1, LOCATION<=5, PURPOSE<=3, REL-L<=0, T-OR-D<=15) [RHS<=6]` | #13507, #13561, #13562, #13671 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #13509 `SPAN <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #13529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13547 `SPAN <- (ERECTED<=3, LOCATION<=7, PURPOSE<=3, REL-L<=0, RIVER<=11) [RHS<=6]` | #13510, #13601, #13631 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #13516 `SPAN <- (ERECTED<=0, LOCATION<=15, RIVER<=13) [RHS<=6]` | #13636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13720 `SPAN <- (ERECTED<=1, LENGTH<=150) [RHS<=6]` | #13531, #13713 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13533 `SPAN <- (ERECTED<=15, ID<=3, LENGTH<=50) [RHS<=6]` | #13584 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13534 `SPAN <- (ERECTED<=13, ID<=1, LENGTH<=90) [RHS<=6]` | #13644, #13656, #13704 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #13552 `SPAN <- (CLEAR-G<=15, LOCATION<=0, PURPOSE<=7, T-OR-D<=15, TYPE<=4) [RHS<=6]` | #13611, #13678, #13696 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13553 `SPAN <- (CLEAR-G<=15, LOCATION<=0, PURPOSE<=5, T-OR-D<=15, TYPE<=7) [RHS<=6]` | #13610 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13640 `SPAN <- (CLEAR-G<=15, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=15) [RHS<=6]` | #13565 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13566 `SPAN <- (ERECTED<=15, ID<=3, LENGTH<=90, LOCATION<=15) [RHS<=6]` | #13579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13711 `SPAN <- (ERECTED<=13, LENGTH<=80, PURPOSE<=6) [RHS<=6]` | #13567, #13712 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13571 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=15) [RHS<=6]` | #13695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13573 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=13, T-OR-D<=15) [RHS<=6]` | #13655, #13687 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #13592 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=7, PURPOSE<=6, REL-L<=15, RIVER<=11) [RHS<=6]` | #13641, #13697, #13718 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #13609 `SPAN <- (ERECTED<=4, ID<=1, LANES<=1.5, PURPOSE<=6, RIVER<=11, T-OR-D<=15, TYPE<=5) [RHS<=6]` | #13677 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13628 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=6]` | #13719 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13629 `SPAN <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=15) [RHS<=6]` | #13635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13643 `SPAN <- (ERECTED<=15, LENGTH<=50, REL-L<=1) [RHS<=6]` | #13702 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13721 `SPAN <- (ERECTED<=3, LENGTH<=90) [RHS<=6]` | #13722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #13734 `SPAN <- (ERECTED<=13, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=15) [RHS<=0]` | #13809, #13853, #13997 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #13896 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=12, T-OR-D<=15) [RHS<=0]` | #14060, #14154 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #13940 `SPAN <- (CLEAR-G<=15, ERECTED<=2, ID<=1, LANES<=1.5, LOCATION<=12, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=0]` | #14073, #14135, #14202 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #14211 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14399, #14487, #14490 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #14224 `REL-L <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #14515 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14225 `REL-L <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=12) [RHS<=2]` | #14441, #14546 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14227 `REL-L <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=4) [RHS<=2]` | #14228, #14359, #14360, #14393, #14403, #14416, #14419, #14420, #14545 | condizione ridondante × 9 |
| RHS=REL-L, soglia 2 | #14355 `REL-L <- (LENGTH<=20, MATERIAL<=2, SPAN<=5, T-OR-D<=15) [RHS<=2]` | #14235, #14302, #14412, #14470 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14314 `REL-L <- (CLEAR-G<=15, LENGTH<=70, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14317 `REL-L <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #14318 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14347 `REL-L <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=150, LOCATION<=13) [RHS<=2]` | #14382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14427 `REL-L <- (CLEAR-G<=15, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #14349, #14428, #14481, #14559 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14373 `REL-L <- (LENGTH<=30, LOCATION<=15, MATERIAL<=4, T-OR-D<=15) [RHS<=2]` | #14402, #14414, #14503 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14418 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=110, LOCATION<=13) [RHS<=2]` | #14448, #14516, #14551 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15374 `REL-L <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=20, LOCATION<=1) [RHS<=0]` | #15376, #16031, #16162, #16163 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #16213 `TYPE <- (ERECTED<=6, LOCATION<=14) [RHS<=8]` | #16212, #16230 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=TYPE, soglia 8 | #16215 `TYPE <- (T-OR-D<=15) [RHS<=8]` | #16218, #16231 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16374 `TYPE <- (LANES<=1.5, LENGTH<=70, LOCATION<=15, MATERIAL<=4) [RHS<=7]` | #16232, #16235, #16259, #16267, #16282, #16286, #16287, #16288, #16289, #16393, #16441, #16443, #16471, #16472, #16513, #16533, #16575, #16576, #16640, #16654, #16673, #16688, #16689, #16753 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #16236 `TYPE <- (ID<=1, LANES<=1.5, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #16233, #16372, #16485, #16591 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16275 `TYPE <- (CLEAR-G<=15, LENGTH<=70, REL-L<=0, RIVER<=1) [RHS<=7]` | #16234, #16245, #16256, #16257, #16266, #16295, #16313, #16327, #16340, #16344, #16351, #16352, #16354, #16363, #16368, #16370, #16373, #16375, #16385, #16412, #16470, #16473, #16479, #16483, #16505, #16517, #16530, #16571, #16614, #16615, #16635, #16636, #16637, #16662, #16666, #16680, #16705, #16736, #16737 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 7 | #16284 `TYPE <- (ERECTED<=5, LANES<=1.5, LENGTH<=140, MATERIAL<=2) [RHS<=7]` | #16238, #16329, #16356, #16378, #16379, #16382, #16399, #16400, #16401, #16404, #16408, #16410, #16489, #16502, #16503, #16597, #16703, #16704, #16723, #16757, #16763 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #16250 `TYPE <- (ERECTED<=6, LENGTH<=80, RIVER<=11) [RHS<=7]` | #16240, #16241, #16251, #16262, #16296, #16297, #16298, #16300, #16301, #16316, #16317, #16386, #16398, #16431, #16433, #16435, #16436, #16437, #16440, #16447, #16448, #16454, #16456, #16458, #16459, #16460, #16462, #16465, #16466, #16518, #16519, #16523, #16536, #16544, #16546, #16548, #16550, #16559, #16564, #16566, #16580, #16582, #16584, #16586, #16587, #16600, #16601, #16602, #16609, #16663, #16664, #16675, #16676, #16691, #16692, #16694, #16695, #16709, #16710, #16717, #16740, #16745, #16748 | condizione ridondante × 60; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #16568 `TYPE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #16260, #16283, #16305, #16309, #16347, #16420, #16451, #16491, #16603, #16620, #16653, #16686 | condizione ridondante × 12 |
| RHS=TYPE, soglia 7 | #16538 `TYPE <- (LENGTH<=70, LOCATION<=10, MATERIAL<=2) [RHS<=7]` | #16271, #16272, #16341, #16342, #16355, #16365, #16396, #16402, #16429, #16492, #16508, #16528, #16529, #16621, #16649, #16656, #16657, #16674, #16711 | condizione ridondante × 19 |
| RHS=TYPE, soglia 7 | #16311 `TYPE <- (LENGTH<=100, MATERIAL<=2, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #16276, #16278, #16312, #16359, #16369, #16383, #16415, #16416, #16588, #16589, #16590, #16596, #16665, #16667, #16719, #16720, #16761 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 7 | #16527 `TYPE <- (ERECTED<=0, ID<=1, PURPOSE<=6) [RHS<=7]` | #16303, #16628 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16425 `TYPE <- (ERECTED<=15, LENGTH<=150, LOCATION<=14, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #16563 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16824 `TYPE <- (LANES<=1.5, LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=6]` | #16773, #16817, #16823, #16825, #16826, #16957, #16958, #16997, #17083, #17143, #17151, #17181, #17196, #17220, #17269, #17311, #17319, #17529, #17530 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=TYPE, soglia 6 | #16891 `TYPE <- (ERECTED<=0, LANES<=1.5, REL-L<=0) [RHS<=6]` | #16810, #16812, #16973, #17002, #17070, #17082, #17113, #17179, #17261, #17265, #17301, #17302, #17315, #17322, #17323, #17348, #17415, #17523, #17536, #17537 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17051 `TYPE <- (ID<=1, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #16859, #16871, #16993, #17017, #17182, #17211, #17294, #17365 | condizione ridondante × 8 |
| RHS=TYPE, soglia 6 | #17010 `TYPE <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LANES<=1.5, LENGTH<=140, MATERIAL<=2, RIVER<=13) [RHS<=6]` | #16876, #17045, #17349 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16984 `TYPE <- (ERECTED<=10, LENGTH<=70, LOCATION<=6, T-OR-D<=15) [RHS<=6]` | #16879, #16915, #16916, #16937, #16977, #16986, #17046, #17055, #17058, #17086, #17087, #17185, #17217, #17218, #17219, #17259, #17260, #17277, #17325, #17341, #17357, #17360, #17478, #17479, #17480, #17502 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=TYPE, soglia 6 | #17347 `TYPE <- (ERECTED<=0, ID<=1, LANES<=1.5) [RHS<=6]` | #16950, #16962, #16971, #17256, #17312, #17353, #17383, #17400, #17416 | condizione ridondante × 9 |
| RHS=TYPE, soglia 6 | #17192 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=8, PURPOSE<=6, RIVER<=11, T-OR-D<=15) [RHS<=6]` | #17197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #17557 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1) [RHS<=5]` | #17547, #17556, #17625, #17630, #17670, #17684, #17703, #17706, #17720, #17726, #17746, #17776 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #17549 `TYPE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=80, REL-L<=1, RIVER<=1, T-OR-D<=15) [RHS<=5]` | #17559, #17603, #17612, #17657, #17725, #17766, #17817, #17818 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 5 | #17595 `TYPE <- (ERECTED<=0, REL-L<=0, RIVER<=1, T-OR-D<=15) [RHS<=5]` | #17563, #17564, #17582, #17604, #17611, #17624, #17642, #17646, #17647, #17648, #17686, #17704, #17714, #17719, #17730, #17736, #17738, #17753, #17813, #17814 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 5 | #17794 `TYPE <- (LENGTH<=70, LOCATION<=11, PURPOSE<=6, REL-L<=0, RIVER<=11, T-OR-D<=15) [RHS<=5]` | #17622, #17801 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #17649 `TYPE <- (LENGTH<=70, LOCATION<=11, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=11, T-OR-D<=15) [RHS<=5]` | #17800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #18091 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1, T-OR-D<=15) [RHS<=0]` | #17847, #17869, #17921, #18053, #18102, #18175, #18176, #18218, #18273, #18290, #18291, #18418, #18430, #18432, #18433, #18434, #18486, #18538, #18550 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=TYPE, soglia 0 | #17865 `TYPE <- (CLEAR-G<=15, ERECTED<=7, LENGTH<=70, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #17868, #17922, #18504, #18526, #18531, #18667, #18676, #18752 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #18022 `TYPE <- (CLEAR-G<=15, ID<=2, LANES<=0.9, LENGTH<=70, REL-L<=1, RIVER<=1, T-OR-D<=15) [RHS<=0]` | #17965, #18023, #18428, #18455, #18478, #18479 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #18666 `TYPE <- (ID<=2, LENGTH<=70, LOCATION<=11, PURPOSE<=6, REL-L<=0, RIVER<=11, T-OR-D<=15) [RHS<=0]` | #18425 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 6686 | `PURPOSE <- (SPAN<=15) [RHS<=8]` | 498 |
| 6689 | `PURPOSE <- (LOCATION<=15) [RHS<=8]` | 363 |

Copertura: Cov(A→B) = 58.86%, Cov(B→A) = 100.00%; il minimo è 58.86%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18844 a 16063 regole riduce il termine quadratico di circa **1.4 volte** ((18844/16063)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 15426 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_28_1/soglia_15/rfd_potate_bridges_28_1_soglia_15.csv`
