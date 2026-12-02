# Potatura semantica delle RFD — bridges_56_5, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_bridges.csv`
- Dataset: `bridges_56_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18844 |
| RFD dopo il pruning | 13227 |
| RFD rimosse | 5617 |
| Riduzione | 29.8% |
| Gruppi (RHS, soglia RHS) | 61 |
| Cluster totali | 13227 |
| Cluster con più di una RFD | 1045 |
| Cluster da una sola RFD | 12182 |
| RFD con donor set vuoto (non fuse) | 11748 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.03x |

## Lettura del risultato

La riduzione è 29.8% (5617 regole su 18844). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 1045 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 4 regole; rappresentante scelta: #6841 `PURPOSE <- (ERECTED<=14, LOCATION<=15, SPAN<=15, TYPE<=5) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6794 | `PURPOSE <- (CLEAR-G<=15, ERECTED<=14, LOCATION<=15, SPAN<=15, TYPE<=5) [RHS<=7]` | 5 | 50 | 0.1304 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 6841 | `PURPOSE <- (ERECTED<=14, LOCATION<=15, SPAN<=15, TYPE<=5) [RHS<=7]` | 4 | 56 | 0.1224 | 0.0000 | **rappresentante** |

La regola #6794 ha 5 attributi LHS contro 4 di #6841, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=MATERIAL, soglia RHS=0. Cluster di 47 regole; rappresentante scelta: #12721 `MATERIAL <- (LENGTH<=40, LOCATION<=13, PURPOSE<=6, REL-L<=0) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 12719 | `MATERIAL <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | 4 | 7 | 5.2857 | 0.1429 | sbilanciata (somma distanze 5.2857 contro 3.2571) |
| 12721 | `MATERIAL <- (LENGTH<=40, LOCATION<=13, PURPOSE<=6, REL-L<=0) [RHS<=0]` | 4 | 6 | 3.2571 | 0.0000 | **rappresentante** |
| 13482 | `MATERIAL <- (LANES<=1.5, LENGTH<=40, LOCATION<=4, TYPE<=4) [RHS<=0]` | 4 | 9 | 5.1143 | 0.1429 | sbilanciata (somma distanze 5.1143 contro 3.2571) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #12721 ha la somma di distanze minima (3.2571). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #12719 (5.2857). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 15 | #3531 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, ID<=1, LENGTH<=120, REL-L<=0) [RHS<=15]` | #3403, #3423, #3490 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 15 | #3405 `LOCATION <- (ERECTED<=5, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=15]` | #3407, #3408, #3409, #3413, #3424, #3429, #3430, #3431, #3432, #3442, #3451, #3473, #3515, #3530 | condizione ridondante × 14 |
| RHS=LOCATION, soglia 15 | #3410 `LOCATION <- (ID<=2, LENGTH<=80, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=15]` | #3412, #3444, #3539 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3460 `LOCATION <- (LENGTH<=30, RIVER<=1, TYPE<=6) [RHS<=15]` | #3411, #3443, #3479, #3483, #3532 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 15 | #3491 `LOCATION <- (ID<=1, LENGTH<=90, RIVER<=1, TYPE<=6) [RHS<=15]` | #3414 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3441 `LOCATION <- (ID<=1, LENGTH<=110, REL-L<=0, RIVER<=1, TYPE<=6) [RHS<=15]` | #3417, #3427, #3456, #3461, #3492, #3520 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3484 `LOCATION <- (CLEAR-G<=15, LENGTH<=80, RIVER<=11, SPAN<=3, T-OR-D<=15, TYPE<=6) [RHS<=15]` | #3418, #3540 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3457 `LOCATION <- (ID<=1, LENGTH<=90, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=15]` | #3419, #3512 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3421 `LOCATION <- (ERECTED<=7, LANES<=1.5, RIVER<=1) [RHS<=15]` | #3426, #3450, #3477 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 15 | #3500 `LOCATION <- (CLEAR-G<=15, LENGTH<=70, REL-L<=0, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=15]` | #3422, #3434, #3445, #3470, #3471, #3472, #3509, #3542 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3487 `LOCATION <- (ERECTED<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=15]` | #3425, #3455 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3474 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=90, REL-L<=0, T-OR-D<=15, TYPE<=6) [RHS<=15]` | #3433, #3507, #3521, #3528, #3537 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3475 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=50, REL-L<=0, T-OR-D<=15, TYPE<=6) [RHS<=15]` | #3435, #3510 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3502 `LOCATION <- (ERECTED<=8, LANES<=1.5, MATERIAL<=2, RIVER<=1) [RHS<=15]` | #3438, #3448, #3466, #3478, #3494, #3496, #3513, #3514, #3517, #3534, #3535 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 15 | #3439 `LOCATION <- (ERECTED<=15, LENGTH<=150, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=15]` | #3485 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3518 `LOCATION <- (LENGTH<=40, REL-L<=1, RIVER<=11, TYPE<=6) [RHS<=15]` | #3440, #3454, #3522 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 15 | #3447 `LOCATION <- (CLEAR-G<=15, LENGTH<=30, REL-L<=0, SPAN<=5, TYPE<=6) [RHS<=15]` | #3468, #3469 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3452 `LOCATION <- (CLEAR-G<=15, LENGTH<=90, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=15]` | #3453, #3508, #3523, #3536 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3476 `LOCATION <- (LENGTH<=20, RIVER<=1, SPAN<=5) [RHS<=15]` | #3458, #3499 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3486 `LOCATION <- (LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=15]` | #3459 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3462 `LOCATION <- (ERECTED<=12, ID<=1, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=15]` | #3465 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3481 `LOCATION <- (ERECTED<=5, ID<=1, RIVER<=1, TYPE<=6) [RHS<=15]` | #3463, #3493 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3480 `LOCATION <- (ERECTED<=0, ID<=2, RIVER<=11, TYPE<=5) [RHS<=15]` | #3464, #3506 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3467 `LOCATION <- (CLEAR-G<=15, LENGTH<=110, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=15]` | #3544 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3482 `LOCATION <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=100, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=15]` | #3489, #3541, #3543 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 15 | #3498 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=1.5, MATERIAL<=2, RIVER<=1) [RHS<=15]` | #3516 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3519 `LOCATION <- (LENGTH<=80, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=15]` | #3501 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3503 `LOCATION <- (ID<=1, PURPOSE<=6, RIVER<=1, SPAN<=15, TYPE<=4) [RHS<=15]` | #3504, #3505 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3524 `LOCATION <- (CLEAR-G<=15, LENGTH<=80, REL-L<=0, RIVER<=11, T-OR-D<=15, TYPE<=6) [RHS<=15]` | #3529 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3545 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=100, PURPOSE<=6, RIVER<=15, TYPE<=5) [RHS<=14]` | #3549, #3569 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 14 | #3552 `LOCATION <- (ERECTED<=7, LENGTH<=150, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=14]` | #3546, #3575, #3583 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3547 `LOCATION <- (LENGTH<=90, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=14]` | #3557, #3560, #3599 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3582 `LOCATION <- (ID<=2, LENGTH<=30, RIVER<=1, TYPE<=6) [RHS<=14]` | #3548 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3550 `LOCATION <- (ERECTED<=6, LANES<=1.5, RIVER<=1, SPAN<=5) [RHS<=14]` | #3551, #3555, #3593, #3607 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3558 `LOCATION <- (ERECTED<=15, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=14]` | #3570, #3580, #3602 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3559 `LOCATION <- (ID<=2, LENGTH<=40, REL-L<=1, RIVER<=11, TYPE<=6) [RHS<=14]` | #3561, #3572, #3576 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3566 `LOCATION <- (ERECTED<=7, LENGTH<=150, REL-L<=0, RIVER<=1) [RHS<=14]` | #3562, #3563, #3567, #3577 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3564 `LOCATION <- (ERECTED<=7, LENGTH<=110, RIVER<=1, SPAN<=5) [RHS<=14]` | #3579, #3587, #3606 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 14 | #3568 `LOCATION <- (ERECTED<=15, LANES<=1.5, PURPOSE<=6, RIVER<=1, SPAN<=15, TYPE<=7) [RHS<=14]` | #3590 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3591 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=1.5, RIVER<=1, TYPE<=5) [RHS<=14]` | #3571, #3595, #3597 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 14 | #3574 `LOCATION <- (CLEAR-G<=15, ERECTED<=1, LANES<=1.5, LENGTH<=70) [RHS<=14]` | #3598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3588 `LOCATION <- (ERECTED<=15, LANES<=1.5, LENGTH<=150, RIVER<=1) [RHS<=14]` | #3581, #3586, #3589 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 14 | #3585 `LOCATION <- (ERECTED<=1, LANES<=1.5, LENGTH<=150, TYPE<=5) [RHS<=14]` | #3600 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3594 `LOCATION <- (ERECTED<=9, LANES<=1.5, RIVER<=1, TYPE<=5) [RHS<=14]` | #3592, #3605 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3625 `LOCATION <- (ID<=2, LENGTH<=40, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=13]` | #3608, #3620, #3627, #3653, #3658, #3662, #3665, #3684, #3696, #3698, #3703, #3714 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 13 | #3609 `LOCATION <- (LENGTH<=20, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=13]` | #3659, #3694 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3610 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=13]` | #3657, #3686, #3734 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 13 | #3612 `LOCATION <- (ERECTED<=8, LANES<=1.5, REL-L<=0, RIVER<=1, TYPE<=5) [RHS<=13]` | #3614, #3622, #3643, #3719 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 13 | #3613 `LOCATION <- (ERECTED<=7, LANES<=1.5, REL-L<=0, RIVER<=1, TYPE<=7) [RHS<=13]` | #3621, #3642, #3677, #3728 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3615 `LOCATION <- (ERECTED<=2, LANES<=1.5, RIVER<=1) [RHS<=13]` | #3639, #3711 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3729 `LOCATION <- (CLEAR-G<=15, ERECTED<=1, ID<=1, LENGTH<=120, REL-L<=15) [RHS<=13]` | #3616, #3640, #3672, #3673, #3730 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3721 `LOCATION <- (LENGTH<=0, RIVER<=11) [RHS<=13]` | #3617, #3626 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3664 `LOCATION <- (CLEAR-G<=15, ERECTED<=1, LENGTH<=120, REL-L<=1) [RHS<=13]` | #3618, #3641, #3697 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 13 | #3663 `LOCATION <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=120, REL-L<=0) [RHS<=13]` | #3619, #3671, #3685, #3701 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 13 | #3623 `LOCATION <- (ERECTED<=12, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=13]` | #3666 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3667 `LOCATION <- (ERECTED<=5, LANES<=1.5, RIVER<=1, TYPE<=7) [RHS<=13]` | #3624, #3634, #3687 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 13 | #3628 `LOCATION <- (LENGTH<=150, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=4) [RHS<=13]` | #3678, #3715 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3669 `LOCATION <- (LENGTH<=100, REL-L<=1, RIVER<=11, TYPE<=4) [RHS<=13]` | #3629, #3630, #3652, #3654, #3655, #3670, #3688, #3692, #3704, #3717, #3720, #3731, #3732 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3695 `LOCATION <- (ID<=1, LENGTH<=100, PURPOSE<=6, RIVER<=11, TYPE<=5) [RHS<=13]` | #3631, #3679, #3712, #3724 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3644 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, ID<=1, LENGTH<=120, REL-L<=0, TYPE<=7) [RHS<=13]` | #3632, #3674, #3707, #3709, #3726 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3633 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=1.5, RIVER<=1, SPAN<=15, TYPE<=7) [RHS<=13]` | #3681, #3718 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3635 `LOCATION <- (LENGTH<=10, RIVER<=1, TYPE<=6) [RHS<=13]` | #3645, #3675, #3702 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 13 | #3636 `LOCATION <- (LENGTH<=30, RIVER<=1, TYPE<=4) [RHS<=13]` | #3646, #3649, #3650, #3676 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 13 | #3723 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=0.9, RIVER<=1, TYPE<=5) [RHS<=13]` | #3637, #3691 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3638 `LOCATION <- (ERECTED<=7, ID<=1, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=13]` | #3699 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3647 `LOCATION <- (CLEAR-G<=15, LENGTH<=30, PURPOSE<=6, RIVER<=11, TYPE<=6) [RHS<=13]` | #3682, #3689 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3651 `LOCATION <- (LENGTH<=10, REL-L<=1, RIVER<=1) [RHS<=13]` | #3668, #3722 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3733 `LOCATION <- (CLEAR-G<=15, ERECTED<=5, ID<=1, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=13]` | #3656 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3705 `LOCATION <- (ERECTED<=7, ID<=1, LANES<=1.5, REL-L<=1, RIVER<=1, TYPE<=7) [RHS<=13]` | #3680 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3683 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=30, RIVER<=11, TYPE<=6) [RHS<=13]` | #3708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3690 `LOCATION <- (CLEAR-G<=15, LENGTH<=90, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=13]` | #3727 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3693 `LOCATION <- (ID<=1, LENGTH<=40, PURPOSE<=6, RIVER<=11, TYPE<=6) [RHS<=13]` | #3700 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3713 `LOCATION <- (ERECTED<=2, LANES<=1.5, LENGTH<=40, RIVER<=11) [RHS<=13]` | #3725 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3802 `LOCATION <- (LENGTH<=0, RIVER<=11, SPAN<=5) [RHS<=12]` | #3735, #3949 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #3899 `LOCATION <- (ERECTED<=3, LENGTH<=150, REL-L<=0, TYPE<=5) [RHS<=12]` | #3736, #3737, #3739, #3743, #3744, #3745, #3746, #3751, #3752, #3757, #3764, #3774, #3775, #3782, #3784, #3788, #3794, #3795, #3810, #3827, #3832, #3853, #3864, #3878, #3971, #4058 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3738 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1, T-OR-D<=15) [RHS<=12]` | #3749, #3917, #3995 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3999 `LOCATION <- (LENGTH<=70, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=12]` | #3740, #3741, #3742, #3767, #3842, #3896 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 12 | #3901 `LOCATION <- (ERECTED<=7, LENGTH<=70, REL-L<=0, TYPE<=5) [RHS<=12]` | #3747, #3769, #3798, #3848, #3871, #3928, #3945, #3981, #4003, #4046 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 12 | #3807 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1, TYPE<=5) [RHS<=12]` | #3748, #3813, #3823, #3940, #3941, #3974, #4057 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 12 | #3750 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=12]` | #3812, #3866, #3910, #3961, #3968, #3983, #4027, #4034 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=LOCATION, soglia 12 | #3754 `LOCATION <- (CLEAR-G<=15, ERECTED<=1, LANES<=1.5, LENGTH<=100, REL-L<=15) [RHS<=12]` | #3914, #3969 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3958 `LOCATION <- (ERECTED<=4, LENGTH<=150, RIVER<=1, SPAN<=5) [RHS<=12]` | #3755, #3761, #3770, #3790, #3819, #3820, #3822, #3838, #3839, #3895, #3907, #3920, #3922, #3959, #3960, #3972, #4019 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=LOCATION, soglia 12 | #3851 `LOCATION <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=100, REL-L<=0) [RHS<=12]` | #3756, #3793, #3803, #3814, #3915, #3916, #4007, #4032 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 12 | #3758 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, LENGTH<=80, REL-L<=0, TYPE<=6) [RHS<=12]` | #3759, #3789, #3805, #3843, #3845, #3963, #4036 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3773 `LOCATION <- (ERECTED<=14, LENGTH<=100, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=12]` | #3762, #3763, #3765, #3777, #3783, #3786, #3791, #3806, #3808, #3831, #3846, #3859, #3862, #3885, #3893, #3894, #3933, #3937, #3938, #3943, #3944, #3946, #3967, #3978, #3987, #3992, #3993, #3994, #3996, #4000, #4013, #4035, #4039, #4041, #4051 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=LOCATION, soglia 12 | #3868 `LOCATION <- (ERECTED<=3, LENGTH<=40, REL-L<=0) [RHS<=12]` | #3768, #3778, #3797, #3881, #3909, #3934, #3950, #3952, #4023, #4026, #4052 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 12 | #3771 `LOCATION <- (ERECTED<=12, LENGTH<=150, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=12]` | #3821, #3860, #3875, #3876, #3883, #3954, #3977 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 12 | #3772 `LOCATION <- (ERECTED<=14, LENGTH<=140, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=12]` | #3826, #3861, #3973 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #3776 `LOCATION <- (ID<=2, LENGTH<=20, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=12]` | #3779, #3956, #3991, #4028 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #3780 `LOCATION <- (LENGTH<=150, PURPOSE<=6, REL-L<=0, RIVER<=1, TYPE<=4) [RHS<=12]` | #3825, #3930, #3976, #4020, #4030 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #4053 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, ID<=1, LENGTH<=100, REL-L<=0) [RHS<=12]` | #3781, #3804, #3824, #3887, #3919, #4037, #4043, #4044, #4045 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 12 | #3787 `LOCATION <- (LANES<=1.5, LENGTH<=110, REL-L<=1, RIVER<=1) [RHS<=12]` | #3852, #3985 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #3830 `LOCATION <- (ERECTED<=1, LANES<=1.5, LENGTH<=150, TYPE<=4) [RHS<=12]` | #3796, #3815, #3863, #3890, #3948 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #3902 `LOCATION <- (ERECTED<=7, LENGTH<=40, REL-L<=0, TYPE<=6) [RHS<=12]` | #3799, #3850, #3879, #3929, #3947, #3988, #4031 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 12 | #3924 `LOCATION <- (ERECTED<=3, ID<=1, LENGTH<=150, REL-L<=0, TYPE<=5) [RHS<=12]` | #3800, #3873, #3925, #3927, #4047, #4060 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3801 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5) [RHS<=12]` | #3840, #3856, #3889, #3964 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 12 | #3912 `LOCATION <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=120, RIVER<=11, SPAN<=5) [RHS<=12]` | #3809, #3869, #3923, #3953, #3966, #4025 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3865 `LOCATION <- (ERECTED<=7, LENGTH<=110, PURPOSE<=6, REL-L<=1, RIVER<=1) [RHS<=12]` | #3816, #3837, #3857, #3882, #3908, #3918, #4024, #4055 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #3900 `LOCATION <- (ERECTED<=4, LENGTH<=110, REL-L<=0, TYPE<=5) [RHS<=12]` | #3817, #3828, #3844, #3858, #3877, #3880, #3884, #3886, #3888, #3932, #3935, #3936, #3942, #3951, #4011, #4048, #4049, #4056, #4059 | condizione ridondante × 19 |
| RHS=LOCATION, soglia 12 | #3836 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=140, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #3904 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3841 `LOCATION <- (ID<=2, LENGTH<=70, RIVER<=1, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=12]` | #3898 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3957 `LOCATION <- (CLEAR-G<=15, LENGTH<=10, REL-L<=0, TYPE<=7) [RHS<=12]` | #3847, #3913 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #3849 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, ID<=1, LENGTH<=120, REL-L<=0, RIVER<=13, TYPE<=7) [RHS<=12]` | #4012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #4002 `LOCATION <- (LANES<=1.5, LENGTH<=130, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=12]` | #3891, #3892, #3982, #4004, #4021 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=LOCATION, soglia 12 | #3897 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=70, RIVER<=11, SPAN<=3, TYPE<=6) [RHS<=12]` | #3986, #3998 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3921 `LOCATION <- (ERECTED<=1, LANES<=1.5, RIVER<=1, SPAN<=15) [RHS<=12]` | #3970, #4016 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #4017 `LOCATION <- (ERECTED<=12, LANES<=1.5, LENGTH<=150, RIVER<=1) [RHS<=12]` | #3931, #3962, #4005, #4014, #4018 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3997 `LOCATION <- (LENGTH<=150, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=12]` | #3975, #4006, #4008 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #4001 `LOCATION <- (LANES<=1.5, LENGTH<=140, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=12]` | #4015, #4038, #4040, #4042 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 12 | #4010 `LOCATION <- (ERECTED<=13, ID<=2, LENGTH<=70, PURPOSE<=6, REL-L<=1, RIVER<=15, TYPE<=5) [RHS<=12]` | #4050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4115 `LOCATION <- (ERECTED<=7, LENGTH<=70, REL-L<=1, RIVER<=1) [RHS<=11]` | #4061, #4073, #4089, #4100, #4123, #4133, #4180 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 11 | #4124 `LOCATION <- (ERECTED<=6, ID<=1, LENGTH<=150, RIVER<=1) [RHS<=11]` | #4063, #4064, #4070, #4086, #4142, #4178 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 11 | #4065 `LOCATION <- (ERECTED<=5, ID<=1, LENGTH<=150, RIVER<=11, TYPE<=5) [RHS<=11]` | #4066, #4075, #4083, #4095, #4106, #4120, #4140, #4156, #4183 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 11 | #4067 `LOCATION <- (ERECTED<=12, ID<=1, LENGTH<=150, RIVER<=1, TYPE<=6) [RHS<=11]` | #4082, #4084, #4129 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 11 | #4137 `LOCATION <- (LENGTH<=50, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=11]` | #4068, #4069, #4071, #4096, #4160, #4203 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 11 | #4116 `LOCATION <- (ERECTED<=4, LENGTH<=150, REL-L<=1, RIVER<=1) [RHS<=11]` | #4072, #4088, #4090, #4091, #4092, #4093, #4094, #4098, #4101, #4117, #4131, #4132, #4134, #4135, #4138, #4148, #4149, #4150, #4151, #4155, #4162, #4164, #4170, #4177, #4179, #4186, #4187, #4189, #4191, #4192, #4196, #4197 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4107 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=1.5, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=11]` | #4074, #4119, #4161 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 11 | #4122 `LOCATION <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=120, REL-L<=1, RIVER<=11) [RHS<=11]` | #4076, #4079, #4136, #4141, #4176, #4181 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=LOCATION, soglia 11 | #4165 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, REL-L<=0, TYPE<=6) [RHS<=11]` | #4077, #4108, #4112, #4147, #4163 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 11 | #4114 `LOCATION <- (ERECTED<=3, LENGTH<=40, REL-L<=1, RIVER<=11) [RHS<=11]` | #4078, #4099, #4185 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 11 | #4081 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=50, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=11]` | #4127, #4154, #4166 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4194 `LOCATION <- (ERECTED<=6, ID<=1, LANES<=1.5, RIVER<=1, SPAN<=5) [RHS<=11]` | #4085, #4130 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #4087 `LOCATION <- (CLEAR-G<=15, ID<=1, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=11]` | #4152, #4182 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4097 `LOCATION <- (ERECTED<=11, LENGTH<=90, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #4184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4168 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=30, PURPOSE<=6, T-OR-D<=15, TYPE<=6) [RHS<=11]` | #4102 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4103 `LOCATION <- (CLEAR-G<=15, ERECTED<=6, ID<=1, LENGTH<=100, RIVER<=11) [RHS<=11]` | #4200, #4204 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #4104 `LOCATION <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LENGTH<=70, RIVER<=11) [RHS<=11]` | #4190 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4109 `LOCATION <- (LANES<=1.5, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=11]` | #4169, #4173 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #4110 `LOCATION <- (ERECTED<=7, LENGTH<=90, RIVER<=1, SPAN<=5) [RHS<=11]` | #4111 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4125 `LOCATION <- (ERECTED<=7, ID<=1, LENGTH<=70, RIVER<=1) [RHS<=11]` | #4126, #4145 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 11 | #4144 `LOCATION <- (ID<=1, LENGTH<=100, RIVER<=11, TYPE<=5) [RHS<=11]` | #4146, #4175, #4195, #4198, #4199 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4158 `LOCATION <- (ID<=2, LENGTH<=40, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=11]` | #4159, #4202, #4205, #4206 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=LOCATION, soglia 10 | #4236 `LOCATION <- (ERECTED<=11, LANES<=1.5, LENGTH<=150, REL-L<=1, RIVER<=1) [RHS<=10]` | #4208, #4209, #4210, #4211, #4212, #4216, #4221, #4222, #4226, #4227, #4234, #4237, #4239, #4240, #4246, #4253, #4257, #4265 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 10 | #4213 `LOCATION <- (CLEAR-G<=15, ERECTED<=0, LENGTH<=120, RIVER<=11) [RHS<=10]` | #4228, #4232 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #4247 `LOCATION <- (ERECTED<=5, LENGTH<=110, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=10]` | #4214, #4218, #4229, #4235, #4260 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #4215 `LOCATION <- (ERECTED<=0, LANES<=1.5, RIVER<=1) [RHS<=10]` | #4219, #4224, #4225, #4245, #4254, #4255 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 10 | #4259 `LOCATION <- (ERECTED<=0, LENGTH<=150, TYPE<=5) [RHS<=10]` | #4217, #4223, #4230, #4233, #4238, #4242, #4248, #4256 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 10 | #4261 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=1.5, MATERIAL<=4, RIVER<=1, SPAN<=5) [RHS<=10]` | #4231, #4243, #4249 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 10 | #4241 `LOCATION <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=120, PURPOSE<=6, REL-L<=1) [RHS<=10]` | #4264 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #4258 `LOCATION <- (ID<=2, LANES<=1.5, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=10]` | #4250, #4252, #4263 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #4262 `LOCATION <- (ERECTED<=7, LENGTH<=150, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=7) [RHS<=10]` | #4251 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 9 | #4281 `LOCATION <- (ERECTED<=1, ID<=1, LENGTH<=150, RIVER<=1) [RHS<=9]` | #4266, #4268, #4269, #4271, #4276, #4283, #4288 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 9 | #4275 `LOCATION <- (LANES<=1.5, LENGTH<=50, RIVER<=1) [RHS<=9]` | #4267, #4270 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 9 | #4291 `LOCATION <- (ERECTED<=6, ID<=1, LENGTH<=150, MATERIAL<=4, RIVER<=1) [RHS<=9]` | #4272, #4277, #4280, #4286 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 9 | #4279 `LOCATION <- (ERECTED<=6, LENGTH<=150, REL-L<=0, RIVER<=1) [RHS<=9]` | #4273, #4284, #4289 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 9 | #4290 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=1.5, LENGTH<=150, RIVER<=1) [RHS<=9]` | #4278, #4285 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 9 | #4287 `LOCATION <- (ERECTED<=7, LANES<=1.5, LENGTH<=90, RIVER<=1) [RHS<=9]` | #4282 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #4363 `LOCATION <- (ERECTED<=1, ID<=1, LENGTH<=150, TYPE<=4) [RHS<=8]` | #4292, #4293, #4295, #4319, #4320, #4326, #4353, #4354, #4361, #4409, #4410, #4414 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 8 | #4296 `LOCATION <- (ERECTED<=15, ID<=2, LENGTH<=30, PURPOSE<=6, TYPE<=3) [RHS<=8]` | #4301, #4318, #4332, #4335, #4346, #4368, #4369, #4381, #4401 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 8 | #4297 `LOCATION <- (LANES<=1.5, LENGTH<=50, RIVER<=1, T-OR-D<=15) [RHS<=8]` | #4298, #4356, #4367, #4412, #4415 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4345 `LOCATION <- (ERECTED<=2, LENGTH<=150, REL-L<=0, TYPE<=5) [RHS<=8]` | #4299, #4305, #4309, #4311, #4321, #4329, #4337, #4338, #4350, #4385, #4396, #4397, #4405 | condizione ridondante × 13 |
| RHS=LOCATION, soglia 8 | #4382 `LOCATION <- (ERECTED<=0, LANES<=1.5, REL-L<=0, RIVER<=1) [RHS<=8]` | #4300, #4325, #4347 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 8 | #4327 `LOCATION <- (CLEAR-G<=15, ERECTED<=13, LENGTH<=50, PURPOSE<=6, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=8]` | #4303, #4306, #4351, #4373, #4380, #4398, #4404, #4407 | condizione ridondante × 3; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 8 | #4304 `LOCATION <- (CLEAR-G<=15, ERECTED<=5, ID<=1, LENGTH<=120, PURPOSE<=6, REL-L<=0, TYPE<=7) [RHS<=8]` | #4365 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #4307 `LOCATION <- (CLEAR-G<=15, ERECTED<=2, LENGTH<=120, REL-L<=0, TYPE<=6) [RHS<=8]` | #4317, #4328, #4333, #4336, #4343, #4376, #4403 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 8 | #4349 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #4310, #4330, #4339, #4340, #4352, #4370, #4371, #4372, #4386, #4399, #4400 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4312 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=50, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=8]` | #4387, #4392 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #4322 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=70, PURPOSE<=6, RIVER<=15, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=8]` | #4408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4323 `LOCATION <- (LANES<=1.5, LENGTH<=50, RIVER<=11, TYPE<=5) [RHS<=8]` | #4366, #4384, #4413 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 8 | #4331 `LOCATION <- (ID<=1, LENGTH<=90, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #4383 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #4341 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=8]` | #4374, #4375 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 8 | #4348 `LOCATION <- (ID<=1, LENGTH<=10, RIVER<=11) [RHS<=8]` | #4406 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #4378 `LOCATION <- (ID<=1, LENGTH<=70, PURPOSE<=6, RIVER<=15, TYPE<=3) [RHS<=8]` | #4357, #4391, #4411 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 8 | #4358 `LOCATION <- (ERECTED<=5, ID<=1, LENGTH<=110, PURPOSE<=6, RIVER<=15, TYPE<=5) [RHS<=8]` | #4362, #4377 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4360 `LOCATION <- (ID<=3, LENGTH<=150, PURPOSE<=6, REL-L<=0, RIVER<=1, TYPE<=4) [RHS<=8]` | #4416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4418 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=100, PURPOSE<=6, RIVER<=15, TYPE<=4) [RHS<=7]` | #4462, #4563, #4597, #4767 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #4419 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=150, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=7]` | #4468, #4571, #4700, #4701, #4795 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #4421 `LOCATION <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=6, REL-L<=1, SPAN<=5, TYPE<=6) [RHS<=7]` | #4723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4587 `LOCATION <- (CLEAR-G<=15, ID<=2, LANES<=1.5, LENGTH<=70, REL-L<=0, TYPE<=6) [RHS<=7]` | #4422, #4423, #4449, #4502, #4509, #4510, #4540, #4558, #4581, #4620, #4621, #4667, #4728, #4758, #4762, #4797 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #4424 `LOCATION <- (LANES<=1.5, LENGTH<=40, RIVER<=1, T-OR-D<=15) [RHS<=7]` | #4441, #4521, #4530, #4625, #4659, #4693, #4786, #4794 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4425 `LOCATION <- (LANES<=1.5, LENGTH<=20, RIVER<=11, T-OR-D<=15) [RHS<=7]` | #4443, #4444, #4477, #4531, #4610, #4626 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #4788 `LOCATION <- (CLEAR-G<=15, ERECTED<=2, ID<=1, LENGTH<=100, REL-L<=0) [RHS<=7]` | #4427, #4451, #4452, #4454, #4455, #4460, #4508, #4577, #4579, #4580, #4588, #4589, #4590, #4606, #4619, #4631, #4632, #4707, #4708, #4730, #4769 | condizione ridondante × 21 |
| RHS=LOCATION, soglia 7 | #4725 `LOCATION <- (LENGTH<=30, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #4429, #4430, #4434, #4474 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #4561 `LOCATION <- (LANES<=1.5, LENGTH<=110, REL-L<=0, RIVER<=11, TYPE<=5) [RHS<=7]` | #4431, #4432, #4433, #4485, #4525, #4555, #4651, #4718, #4726, #4733, #4747, #4753, #4763, #4770 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #4436 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=110, RIVER<=11, TYPE<=5) [RHS<=7]` | #4442, #4445, #4503, #4628, #4660 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #4489 `LOCATION <- (LANES<=1.5, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | #4437, #4439, #4440, #4464, #4471, #4479, #4481, #4482, #4490, #4527, #4532, #4538, #4550, #4554, #4556, #4562, #4582, #4603, #4641, #4642, #4664, #4696, #4737, #4742, #4749, #4775 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4446 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=20, PURPOSE<=6, SPAN<=5, TYPE<=7) [RHS<=7]` | #4549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4447 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #4552, #4703 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #4448 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=40, PURPOSE<=6, RIVER<=11) [RHS<=7]` | #4604, #4679, #4681, #4761, #4796 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #4564 `LOCATION <- (ERECTED<=15, LENGTH<=30, RIVER<=11, TYPE<=6) [RHS<=7]` | #4450, #4486, #4505, #4536, #4565, #4592, #4595, #4607, #4612, #4639, #4709, #4785 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 7 | #4569 `LOCATION <- (LENGTH<=100, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=7]` | #4453, #4461, #4480, #4483, #4484, #4507, #4526, #4534, #4537, #4539, #4570, #4575, #4593, #4627, #4635, #4637, #4638, #4653, #4672, #4690, #4695, #4698, #4714, #4722, #4741, #4744, #4754, #4772, #4773, #4791 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4535 `LOCATION <- (ERECTED<=7, LENGTH<=70, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=7]` | #4456, #4475, #4476, #4506, #4566, #4584, #4640, #4666, #4694, #4705, #4706, #4721, #4735, #4751, #4771, #4792 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4559 `LOCATION <- (CLEAR-G<=15, ERECTED<=2, LENGTH<=100, REL-L<=0) [RHS<=7]` | #4457, #4504, #4528, #4600, #4601, #4646, #4684 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 7 | #4467 `LOCATION <- (ERECTED<=15, LENGTH<=50, MATERIAL<=4, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=7]` | #4665, #4743 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #4472 `LOCATION <- (ID<=1, LENGTH<=110, REL-L<=0, RIVER<=1, TYPE<=5) [RHS<=7]` | #4473, #4557, #4630, #4678, #4680, #4682, #4776 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #4478 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=110, RIVER<=1) [RHS<=7]` | #4645, #4798 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #4715 `LOCATION <- (CLEAR-G<=15, ERECTED<=3, LANES<=1.5, LENGTH<=70, PURPOSE<=6) [RHS<=7]` | #4487, #4522, #4523, #4568, #4572, #4573, #4594, #4745, #4746 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4491 `LOCATION <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LENGTH<=70, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #4511, #4616, #4662, #4668, #4755, #4760 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 7 | #4500 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=120, PURPOSE<=6, RIVER<=11) [RHS<=7]` | #4661, #4778 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #4515 `LOCATION <- (LANES<=1.5, LENGTH<=40, RIVER<=11, TYPE<=5) [RHS<=7]` | #4657 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #4516 `LOCATION <- (ID<=1, LENGTH<=70, PURPOSE<=6, T-OR-D<=15, TYPE<=3) [RHS<=7]` | #4636, #4781 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #4545 `LOCATION <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=90, PURPOSE<=6, REL-L<=15, SPAN<=5) [RHS<=7]` | #4574, #4647, #4724 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4546 `LOCATION <- (ID<=2, LENGTH<=30, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=7]` | #4602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4560 `LOCATION <- (LANES<=1.5, LENGTH<=50, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=7]` | #4548, #4578, #4586, #4609, #4618, #4663, #4732, #4774 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4567 `LOCATION <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=7]` | #4711 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #4583 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=7]` | #4617, #4697, #4750 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #4585 `LOCATION <- (ERECTED<=11, LENGTH<=90, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=7]` | #4658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4615 `LOCATION <- (ERECTED<=7, LENGTH<=30, RIVER<=1) [RHS<=7]` | #4740, #4759 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #4652 `LOCATION <- (ERECTED<=6, LENGTH<=150, REL-L<=0, RIVER<=1, TYPE<=7) [RHS<=7]` | #4799 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #4710 `LOCATION <- (ERECTED<=13, LANES<=1.5, LENGTH<=30, PURPOSE<=6, T-OR-D<=15, TYPE<=6) [RHS<=7]` | #4683, #4699, #4764, #4784 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #4739 `LOCATION <- (ERECTED<=11, LANES<=1.5, LENGTH<=90, RIVER<=1) [RHS<=7]` | #4782 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #5078 `LOCATION <- (ERECTED<=1, ID<=1, LENGTH<=110, TYPE<=4) [RHS<=6]` | #4802, #4803, #4804, #4806, #4808, #4809, #4812, #4815, #4816, #4819, #4820, #4821, #4826, #4838, #4846, #4852, #4859, #4879, #4891, #4902, #4917, #4920, #4933, #4955, #4974, #4975, #4976, #4994, #5011, #5013, #5041, #5044, #5059, #5060, #5071, #5114, #5116, #5120, #5129, #5151, #5169, #5178, #5198, #5201, #5205, #5252, #5258, #5271, #5286 | condizione ridondante × 48; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #4966 `LOCATION <- (CLEAR-G<=15, ERECTED<=2, LENGTH<=60, REL-L<=0) [RHS<=6]` | #4805, #4807, #4814, #4829, #4904, #4905, #4952, #4958, #4960, #4961, #4980, #5134, #5194, #5251 | condizione ridondante × 14 |
| RHS=LOCATION, soglia 6 | #5150 `LOCATION <- (ERECTED<=7, ID<=1, LENGTH<=30, RIVER<=11) [RHS<=6]` | #4810, #4813, #5185, #5255 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #4839 `LOCATION <- (CLEAR-G<=15, ERECTED<=2, LENGTH<=110, REL-L<=0, TYPE<=6) [RHS<=6]` | #4811, #4824, #4873, #4874, #4903, #5057, #5229, #5250, #5253 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=LOCATION, soglia 6 | #5020 `LOCATION <- (ERECTED<=2, LENGTH<=110, REL-L<=0, TYPE<=5) [RHS<=6]` | #4817, #4818, #4823, #4836, #4845, #4868, #4884, #4886, #4887, #4895, #4896, #4901, #4922, #4932, #4945, #4951, #4953, #4954, #4962, #4967, #4968, #4969, #4978, #4979, #4987, #4993, #4999, #5006, #5007, #5008, #5032, #5050, #5055, #5069, #5080, #5081, #5082, #5085, #5086, #5087, #5088, #5089, #5098, #5127, #5128, #5137, #5160, #5173, #5190, #5191, #5192, #5204, #5206, #5207, #5209, #5212, #5213, #5231, #5274, #5277, #5278 | condizione ridondante × 60; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #5015 `LOCATION <- (CLEAR-G<=15, ERECTED<=1, ID<=1, LENGTH<=60) [RHS<=6]` | #4825, #4880, #5016, #5024, #5270 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #4827 `LOCATION <- (LENGTH<=20, REL-L<=1, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=4) [RHS<=6]` | #4890, #4898 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #4965 `LOCATION <- (CLEAR-G<=15, ERECTED<=1, LENGTH<=100, REL-L<=1) [RHS<=6]` | #4828, #4830, #4942, #5048, #5135 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 6 | #4831 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=6]` | #4842, #4864, #4878, #4881, #4892, #4912, #4931, #5010, #5023, #5047, #5056, #5070, #5106, #5148, #5166, #5224, #5267 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LOCATION, soglia 6 | #4939 `LOCATION <- (ERECTED<=1, LANES<=1.5, LENGTH<=90, TYPE<=4) [RHS<=6]` | #4840, #4847, #4851, #4870, #4885, #4911, #4923, #4928, #4973, #4992, #5000, #5021, #5046, #5067, #5094, #5096, #5097, #5124, #5138, #5161, #5174, #5216, #5263 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 6 | #4863 `LOCATION <- (ERECTED<=3, LANES<=1.5, LENGTH<=40, REL-L<=0) [RHS<=6]` | #4849, #4850, #4854, #4855, #4867, #4883, #4888, #4889, #4900, #4948, #4949, #4970, #4985, #4986, #5033, #5107, #5108, #5110, #5115, #5125, #5126, #5130, #5136, #5140, #5146, #5154, #5155, #5156, #5179, #5181, #5184, #5187, #5208, #5217, #5218, #5219, #5237, #5239, #5242, #5243, #5249, #5257, #5260, #5261, #5276, #5284 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 6 | #4856 `LOCATION <- (CLEAR-G<=15, ERECTED<=5, ID<=1, LENGTH<=120, REL-L<=0, RIVER<=11) [RHS<=6]` | #4853, #5202 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 6 | #4861 `LOCATION <- (CLEAR-G<=15, ERECTED<=1, ID<=1, LENGTH<=120, RIVER<=11) [RHS<=6]` | #4857, #4858, #4865, #4950, #4957, #4959, #5100, #5176, #5193, #5203, #5234, #5262, #5269, #5281, #5282 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #5122 `LOCATION <- (ERECTED<=1, ID<=1, LENGTH<=150, MATERIAL<=4, TYPE<=4) [RHS<=6]` | #4866, #4882, #4894, #4913, #4981, #4996, #4997, #5017, #5018, #5019, #5090, #5123, #5141, #5149, #5163, #5167, #5175, #5186, #5195, #5197, #5226, #5235, #5272, #5285 | condizione ridondante × 24 |
| RHS=LOCATION, soglia 6 | #4872 `LOCATION <- (CLEAR-G<=15, ERECTED<=1, LENGTH<=30) [RHS<=6]` | #4984, #5131 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #4995 `LOCATION <- (CLEAR-G<=15, ERECTED<=15, ID<=1, LENGTH<=100, MATERIAL<=4, RIVER<=11, TYPE<=6) [RHS<=6]` | #4877 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #4982 `LOCATION <- (ERECTED<=2, LENGTH<=40, REL-L<=0) [RHS<=6]` | #4907, #4919, #4924, #4925, #4926, #4934, #4935, #4936, #4964, #4977, #4983, #4998, #5004, #5009, #5022, #5036, #5042, #5045, #5058, #5062, #5083, #5084, #5111, #5112, #5113, #5117, #5118, #5142, #5143, #5145, #5180, #5183, #5228, #5238, #5240, #5241, #5275 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #4916 `LOCATION <- (ID<=2, LENGTH<=20, PURPOSE<=6, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=6]` | #5144, #5182 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #5220 `LOCATION <- (ERECTED<=10, LANES<=1.5, LENGTH<=90, RIVER<=1) [RHS<=6]` | #4938, #5266 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 6 | #5188 `LOCATION <- (ERECTED<=1, LENGTH<=30, TYPE<=6) [RHS<=6]` | #4940, #4941, #5001, #5002, #5139 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 6 | #5256 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=1.5, LENGTH<=140, RIVER<=1) [RHS<=6]` | #4944, #5040, #5065, #5103, #5147, #5165, #5223 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 6 | #5121 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=90, PURPOSE<=6, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=6]` | #4963, #5003, #5105, #5232, #5273, #5283 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 6 | #4972 `LOCATION <- (ERECTED<=5, LENGTH<=30, RIVER<=11, TYPE<=6) [RHS<=6]` | #5005 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #4989 `LOCATION <- (CLEAR-G<=15, ERECTED<=1, LENGTH<=60, SPAN<=5) [RHS<=6]` | #5177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #5038 `LOCATION <- (ERECTED<=5, LENGTH<=30, RIVER<=1) [RHS<=6]` | #5039, #5221 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #5043 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=70, PURPOSE<=6, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=6]` | #5104, #5119, #5227, #5230 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #5051 `LOCATION <- (CLEAR-G<=15, ERECTED<=15, ID<=1, LANES<=1.5, LENGTH<=120, RIVER<=11) [RHS<=6]` | #5236 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #5132 `LOCATION <- (ERECTED<=1, LENGTH<=90, RIVER<=1, SPAN<=5) [RHS<=6]` | #5153, #5170, #5225, #5268 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 6 | #5248 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=1.5, LENGTH<=150, RIVER<=11, TYPE<=5) [RHS<=6]` | #5287 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #5426 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=60, PURPOSE<=6, SPAN<=5) [RHS<=5]` | #5288 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #5367 `LOCATION <- (ERECTED<=0, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=5]` | #5291, #5297, #5302, #5314, #5317, #5323, #5326, #5329, #5352, #5388, #5404, #5430, #5436 | condizione ridondante × 13 |
| RHS=LOCATION, soglia 5 | #5296 `LOCATION <- (LANES<=1.5, LENGTH<=10, RIVER<=11) [RHS<=5]` | #5292, #5295, #5338, #5362, #5368, #5390, #5397, #5409, #5413, #5445 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 5 | #5320 `LOCATION <- (ERECTED<=0, ID<=1, RIVER<=1, SPAN<=5) [RHS<=5]` | #5298, #5311, #5324, #5327, #5342, #5350, #5354, #5365, #5374, #5381, #5395, #5408, #5431, #5432, #5450 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #5299 `LOCATION <- (LENGTH<=30, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=5]` | #5315, #5334, #5336, #5361, #5369, #5378, #5392, #5405, #5424, #5429, #5451, #5455, #5457 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #5300 `LOCATION <- (ERECTED<=13, ID<=1, LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1) [RHS<=5]` | #5313, #5321, #5325, #5328, #5346, #5353, #5377, #5398, #5412, #5433, #5453 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #5382 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=5]` | #5301, #5370, #5372, #5393, #5407, #5420, #5442, #5443, #5444 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 5 | #5303 `LOCATION <- (LENGTH<=10, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=5]` | #5331, #5351, #5375 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #5425 `LOCATION <- (LANES<=1.5, LENGTH<=40, PURPOSE<=6, SPAN<=5, TYPE<=3) [RHS<=5]` | #5310, #5340, #5363, #5384, #5400, #5459, #5460 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 5 | #5399 `LOCATION <- (ERECTED<=0, ID<=1, LANES<=1.5, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=5]` | #5347, #5376, #5379, #5414, #5421, #5434 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #5357 `LOCATION <- (CLEAR-G<=15, ERECTED<=15, ID<=1, LANES<=1.5, LENGTH<=120, PURPOSE<=6, RIVER<=11) [RHS<=5]` | #5440 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #5452 `LOCATION <- (LENGTH<=20, PURPOSE<=6, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=5]` | #5417, #5456 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 4 | #5544 `LOCATION <- (CLEAR-G<=15, ERECTED<=5, ID<=1, LENGTH<=120, PURPOSE<=6, RIVER<=11) [RHS<=4]` | #5471, #5554, #5610 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 4 | #5559 `LOCATION <- (ERECTED<=6, ID<=1, LENGTH<=150, PURPOSE<=6, RIVER<=1) [RHS<=4]` | #5472, #5473, #5487, #5488, #5497, #5510, #5515, #5547, #5549, #5569, #5585, #5593, #5612, #5614, #5676, #5699, #5711, #5782 | condizione ridondante × 18 |
| RHS=LOCATION, soglia 4 | #5492 `LOCATION <- (ERECTED<=5, LENGTH<=110, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=4]` | #5474, #5475, #5478, #5483, #5506, #5509, #5521, #5522, #5524, #5525, #5526, #5548, #5550, #5553, #5563, #5566, #5576, #5586, #5588, #5600, #5615, #5621, #5643, #5645, #5646, #5647, #5654, #5656, #5658, #5675, #5683, #5684, #5687, #5692, #5694, #5712, #5713, #5715, #5718, #5729, #5731, #5736, #5737, #5738, #5740, #5741, #5742, #5743, #5744, #5747, #5748, #5754, #5758, #5770, #5773, #5775, #5784, #5788, #5792, #5793, #5805, #5807 | condizione ridondante × 57; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LOCATION, soglia 4 | #5530 `LOCATION <- (ERECTED<=7, LENGTH<=30, PURPOSE<=6, TYPE<=4) [RHS<=4]` | #5476, #5477, #5482, #5494, #5501, #5502, #5514, #5520, #5523, #5532, #5551, #5552, #5556, #5564, #5570, #5571, #5572, #5575, #5577, #5581, #5606, #5617, #5619, #5627, #5635, #5661, #5662, #5670, #5671, #5680, #5681, #5682, #5686, #5688, #5689, #5696, #5706, #5707, #5727, #5728, #5735, #5739, #5745, #5746, #5755, #5756, #5757, #5765, #5766, #5767, #5769, #5771, #5772, #5774, #5776, #5785, #5789, #5804, #5808, #5810, #5812, #5814, #5816 | condizione ridondante × 62; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #5479 `LOCATION <- (ERECTED<=5, ID<=1, LENGTH<=110, PURPOSE<=6, TYPE<=5) [RHS<=4]` | #5480, #5496, #5669, #5725, #5762 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #5481 `LOCATION <- (ERECTED<=7, ID<=1, LENGTH<=70, PURPOSE<=6, TYPE<=5) [RHS<=4]` | #5516, #5517, #5638, #5678, #5685 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 4 | #5486 `LOCATION <- (ERECTED<=13, LENGTH<=20, RIVER<=11) [RHS<=4]` | #5489, #5490, #5499, #5511, #5512, #5535, #5536, #5558, #5560, #5561, #5574, #5579, #5624, #5633, #5640, #5672, #5674, #5691, #5697, #5704, #5709, #5720, #5722, #5778, #5787, #5813 | condizione ridondante × 26 |
| RHS=LOCATION, soglia 4 | #5493 `LOCATION <- (ERECTED<=7, LENGTH<=70, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=4]` | #5508, #5555, #5562, #5580, #5587, #5605, #5618, #5634, #5641, #5679, #5695, #5705, #5714, #5779, #5802, #5806 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #5543 `LOCATION <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LENGTH<=70, PURPOSE<=6, RIVER<=11) [RHS<=4]` | #5498, #5582, #5602, #5613, #5723, #5724, #5761 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 4 | #5505 `LOCATION <- (CLEAR-G<=15, ERECTED<=7, LENGTH<=70, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=4]` | #5507, #5528, #5607, #5655, #5657, #5764 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #5565 `LOCATION <- (ERECTED<=5, LANES<=1.5, LENGTH<=40, PURPOSE<=6, TYPE<=6) [RHS<=4]` | #5513, #5557, #5573, #5632, #5673, #5690, #5777, #5786, #5803, #5809 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 4 | #5518 `LOCATION <- (CLEAR-G<=15, ERECTED<=1, ID<=1, LENGTH<=110, PURPOSE<=6, REL-L<=15) [RHS<=4]` | #5527, #5616, #5693, #5721, #5760 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #5542 `LOCATION <- (CLEAR-G<=15, ERECTED<=6, ID<=1, LENGTH<=100, PURPOSE<=6, RIVER<=11) [RHS<=4]` | #5529, #5611, #5698, #5703, #5717, #5794 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 4 | #5598 `LOCATION <- (ERECTED<=10, LANES<=1.5, LENGTH<=90, PURPOSE<=6, RIVER<=1) [RHS<=4]` | #5539, #5545, #5546, #5648, #5667, #5730, #5768 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #5567 `LOCATION <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=110, PURPOSE<=6, REL-L<=0, RIVER<=13) [RHS<=4]` | #5568, #5599, #5601, #5653, #5732, #5752, #5763 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #5642 `LOCATION <- (CLEAR-G<=15, ERECTED<=5, LANES<=1.5, LENGTH<=70, PURPOSE<=6, TYPE<=6) [RHS<=4]` | #5578, #5622, #5783 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #5796 `LOCATION <- (CLEAR-G<=15, ERECTED<=1, LENGTH<=110, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #5608, #5708, #5797 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #5625 `LOCATION <- (ERECTED<=13, ID<=1, LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=4]` | #5716 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #5677 `LOCATION <- (ERECTED<=15, ID<=1, LENGTH<=110, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=4]` | #5750, #5795 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 3 | #5865 `LOCATION <- (CLEAR-G<=15, ERECTED<=6, ID<=1, LENGTH<=70, PURPOSE<=6, RIVER<=11) [RHS<=3]` | #5817, #5823, #5843, #5874, #5879, #5893, #5897, #5911, #5912, #5919, #5940, #5990 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 3 | #5824 `LOCATION <- (ERECTED<=3, LANES<=1.5, LENGTH<=150, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=3]` | #5818, #5838, #5886, #5934, #5978, #5980, #5995, #5996, #6016 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=LOCATION, soglia 3 | #6026 `LOCATION <- (ERECTED<=0, LENGTH<=30) [RHS<=3]` | #5820, #5834, #5906, #5974 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 3 | #5831 `LOCATION <- (ERECTED<=3, LENGTH<=20, RIVER<=11) [RHS<=3]` | #5825, #5846, #5847, #5852, #5856, #5866, #5867, #5892, #5907, #5910, #5933, #5956, #5957, #5960, #5961, #6013, #6017 | condizione ridondante × 17 |
| RHS=LOCATION, soglia 3 | #5828 `LOCATION <- (CLEAR-G<=15, ERECTED<=0, LENGTH<=100, RIVER<=11) [RHS<=3]` | #5859, #5860, #5862, #5863, #5905, #5968, #5969, #5985 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #5941 `LOCATION <- (LENGTH<=0, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=3]` | #5830, #5871, #5953, #5991 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #5833 `LOCATION <- (ERECTED<=0, LENGTH<=100, RIVER<=1) [RHS<=3]` | #5840, #5887, #5895, #5936, #5979, #6022 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 3 | #5835 `LOCATION <- (ERECTED<=6, ID<=1, LANES<=1.5, LENGTH<=140, PURPOSE<=6, RIVER<=1) [RHS<=3]` | #5845, #5853, #5908, #5946, #5977 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=LOCATION, soglia 3 | #5842 `LOCATION <- (ERECTED<=3, LENGTH<=30, PURPOSE<=6, RIVER<=11) [RHS<=3]` | #5889, #5913, #5929, #5939, #5951, #5971, #6006 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 3 | #5854 `LOCATION <- (ERECTED<=12, ID<=1, LENGTH<=150, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=3]` | #5915, #5916, #5955, #6018 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 3 | #5966 `LOCATION <- (CLEAR-G<=15, ERECTED<=6, ID<=1, LENGTH<=100, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=3]` | #5861, #5901, #6015 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 3 | #5869 `LOCATION <- (ERECTED<=3, LANES<=1.5, LENGTH<=40, PURPOSE<=6, TYPE<=6) [RHS<=3]` | #5918, #5958 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 3 | #5888 `LOCATION <- (ERECTED<=3, LANES<=1.5, LENGTH<=90, PURPOSE<=6, RIVER<=1) [RHS<=3]` | #5935, #5950 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #5902 `LOCATION <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LENGTH<=60, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=3]` | #5984 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 3 | #5904 `LOCATION <- (CLEAR-G<=15, ERECTED<=0, LENGTH<=70) [RHS<=3]` | #5930, #5972 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 3 | #5914 `LOCATION <- (CLEAR-G<=15, ERECTED<=3, LANES<=1.5, LENGTH<=90, PURPOSE<=6, RIVER<=11) [RHS<=3]` | #5983, #6007 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #5931 `LOCATION <- (CLEAR-G<=15, ERECTED<=3, LANES<=1.5, LENGTH<=70, PURPOSE<=6, TYPE<=6) [RHS<=3]` | #5989, #6010 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #5965 `LOCATION <- (CLEAR-G<=15, ERECTED<=5, ID<=1, LENGTH<=120, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=3]` | #5982 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 2 | #6129 `LOCATION <- (ERECTED<=0, ID<=1, LENGTH<=150, TYPE<=5) [RHS<=2]` | #6028, #6029, #6036, #6038, #6050, #6051, #6066, #6076, #6078, #6081, #6082, #6083, #6084, #6087, #6088, #6093, #6094, #6095, #6109, #6110, #6124, #6125, #6139, #6140, #6161, #6166, #6178, #6210, #6215, #6218, #6219, #6225, #6237, #6240 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #6053 `LOCATION <- (ERECTED<=3, LENGTH<=110, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=2]` | #6032, #6047, #6054, #6057, #6089, #6116, #6141, #6168, #6212 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #6069 `LOCATION <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=110, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=2]` | #6034, #6035, #6191, #6208 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 2 | #6113 `LOCATION <- (ERECTED<=3, LENGTH<=30, PURPOSE<=6, REL-L<=1) [RHS<=2]` | #6044, #6058, #6061, #6182, #6213 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 2 | #6059 `LOCATION <- (ERECTED<=0, LENGTH<=100, TYPE<=5) [RHS<=2]` | #6046, #6062, #6115, #6131, #6153, #6186, #6189, #6196, #6231, #6243 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 2 | #6048 `LOCATION <- (CLEAR-G<=15, ERECTED<=2, ID<=1, LENGTH<=60, PURPOSE<=6, T-OR-D<=15) [RHS<=2]` | #6074, #6128, #6133, #6146, #6159, #6184, #6202, #6252 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 2 | #6077 `LOCATION <- (ERECTED<=12, ID<=1, LENGTH<=130, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=2]` | #6233, #6238 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 2 | #6097 `LOCATION <- (CLEAR-G<=15, ERECTED<=5, ID<=1, LENGTH<=120, PURPOSE<=6, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=2]` | #6136, #6228 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 2 | #6098 `LOCATION <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=1, RIVER<=13, SPAN<=5) [RHS<=2]` | #6126, #6137 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #6099 `LOCATION <- (ERECTED<=3, LENGTH<=90, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=2]` | #6135, #6144, #6154, #6169, #6194, #6200, #6230, #6248 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #6103 `LOCATION <- (ERECTED<=3, LENGTH<=30, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6100, #6101, #6114, #6145, #6247, #6250 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #6241 `LOCATION <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=60, PURPOSE<=6, REL-L<=1) [RHS<=2]` | #6127, #6149, #6175, #6190, #6207, #6244 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 2 | #6156 `LOCATION <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6147, #6158, #6176, #6193, #6224, #6234, #6236, #6239, #6251 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #6229 `LOCATION <- (ERECTED<=0, LENGTH<=100, RIVER<=1, T-OR-D<=15) [RHS<=2]` | #6242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 1 | #6253 `LOCATION <- (CLEAR-G<=15, ERECTED<=0, LENGTH<=100, TYPE<=5) [RHS<=1]` | #6256, #6261, #6271, #6272, #6273, #6284, #6286, #6288, #6290, #6292, #6305, #6306, #6308, #6309, #6328 | condizione ridondante × 15 |
| RHS=LOCATION, soglia 1 | #6254 `LOCATION <- (CLEAR-G<=15, ERECTED<=0, LENGTH<=70, TYPE<=6) [RHS<=1]` | #6322 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 1 | #6259 `LOCATION <- (CLEAR-G<=15, ERECTED<=0, LENGTH<=120, REL-L<=0) [RHS<=1]` | #6255, #6260, #6262, #6263, #6269, #6270, #6274, #6276, #6291, #6299, #6321, #6329 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 1 | #6280 `LOCATION <- (ERECTED<=0, LENGTH<=70, TYPE<=5) [RHS<=1]` | #6257, #6258, #6264, #6265, #6275, #6281, #6289, #6294, #6297, #6302, #6310, #6311, #6312, #6313, #6314, #6319, #6332 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 1 | #6293 `LOCATION <- (ERECTED<=0, LENGTH<=30, REL-L<=1) [RHS<=1]` | #6266, #6277, #6278, #6279, #6283, #6287, #6296, #6298, #6304, #6317, #6318, #6320, #6325, #6326 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 1 | #6327 `LOCATION <- (CLEAR-G<=15, ERECTED<=0, LENGTH<=70, T-OR-D<=15) [RHS<=1]` | #6285, #6301, #6323, #6331 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 1 | #6334 `LOCATION <- (CLEAR-G<=15, ERECTED<=0, LENGTH<=100, RIVER<=11, T-OR-D<=15) [RHS<=1]` | #6300, #6315, #6324, #6330 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 0 | #6362 `LOCATION <- (CLEAR-G<=15, ERECTED<=0, ID<=1, LENGTH<=70) [RHS<=0]` | #6338 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 0 | #6344 `LOCATION <- (CLEAR-G<=15, ERECTED<=0, ID<=1, LENGTH<=120, REL-L<=15) [RHS<=0]` | #6339, #6340, #6345, #6346, #6354, #6359, #6361, #6367 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 0 | #6355 `LOCATION <- (CLEAR-G<=15, ERECTED<=0, ID<=1, LENGTH<=150, RIVER<=1) [RHS<=0]` | #6341, #6348, #6356, #6360, #6368 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=ERECTED, soglia 15 | #6551 `ERECTED <- (ID<=1, LANES<=1.5, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=15]` | #6595, #6642 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 8 | #6682 `PURPOSE <- (T-OR-D<=15) [RHS<=8]` | #6681, #6683, #6686, #6687, #6688, #6690, #6691 | sbilanciata × 7 |
| RHS=PURPOSE, soglia 7 | #6693 `PURPOSE <- (ERECTED<=6, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=7]` | #6743 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6694 `PURPOSE <- (ERECTED<=3, REL-L<=0, RIVER<=11, SPAN<=15) [RHS<=7]` | #6867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6696 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #6740 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6711 `PURPOSE <- (ERECTED<=6, LENGTH<=40, SPAN<=5) [RHS<=7]` | #6698, #6746, #6884 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6738 `PURPOSE <- (ERECTED<=14, LENGTH<=150, TYPE<=3) [RHS<=7]` | #6699 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6700 `PURPOSE <- (ERECTED<=15, LENGTH<=150, MATERIAL<=4, REL-L<=1, TYPE<=5) [RHS<=7]` | #6920 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6800 `PURPOSE <- (ERECTED<=15, LOCATION<=2, MATERIAL<=2, SPAN<=15) [RHS<=7]` | #6702, #6793, #6842 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6799 `PURPOSE <- (ERECTED<=14, LOCATION<=15, MATERIAL<=2, SPAN<=15) [RHS<=7]` | #6703, #6755, #6764, #6765 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #6749 `PURPOSE <- (ERECTED<=3, RIVER<=11, SPAN<=15, TYPE<=7) [RHS<=7]` | #6704, #6785, #6836 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6902 `PURPOSE <- (ERECTED<=6, LOCATION<=15, SPAN<=3) [RHS<=7]` | #6705, #6840 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6760 `PURPOSE <- (ERECTED<=3, LOCATION<=15, T-OR-D<=15, TYPE<=7) [RHS<=7]` | #6707, #6759, #6845, #6864 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6771 `PURPOSE <- (ERECTED<=14, MATERIAL<=2, RIVER<=11, SPAN<=15) [RHS<=7]` | #6708, #6715, #6895 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6710 `PURPOSE <- (ERECTED<=3, LENGTH<=150, SPAN<=5) [RHS<=7]` | #6792 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6712 `PURPOSE <- (ERECTED<=6, LENGTH<=150, SPAN<=3) [RHS<=7]` | #6865, #6877 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6713 `PURPOSE <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=7]` | #6815 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6747 `PURPOSE <- (ERECTED<=14, RIVER<=11, SPAN<=15, TYPE<=5) [RHS<=7]` | #6718, #6720, #6795 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6723 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #6724, #6891 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6876 `PURPOSE <- (ERECTED<=2, ID<=1, RIVER<=11) [RHS<=7]` | #6728, #6806 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6730 `PURPOSE <- (ERECTED<=4, LOCATION<=9, MATERIAL<=2, RIVER<=11) [RHS<=7]` | #6742, #6826 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6731 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=15, REL-L<=0, SPAN<=15) [RHS<=7]` | #6918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6739 `PURPOSE <- (ERECTED<=15, LENGTH<=20, TYPE<=5) [RHS<=7]` | #6889 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6741 `PURPOSE <- (ERECTED<=3, ID<=1, LENGTH<=150) [RHS<=7]` | #6860 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6751 `PURPOSE <- (LENGTH<=20, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #6821, #6916 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6753 `PURPOSE <- (LENGTH<=90, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #6761, #6823 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6754 `PURPOSE <- (CLEAR-G<=15, LENGTH<=20, LOCATION<=15, TYPE<=5) [RHS<=7]` | #6851, #6871 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6911 `PURPOSE <- (ERECTED<=15, LENGTH<=150, REL-L<=1, TYPE<=3) [RHS<=7]` | #6763, #6804 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6769 `PURPOSE <- (ERECTED<=6, LENGTH<=150, REL-L<=0, SPAN<=5) [RHS<=7]` | #6774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6914 `PURPOSE <- (ERECTED<=4, RIVER<=11, SPAN<=5) [RHS<=7]` | #6770 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6773 `PURPOSE <- (ERECTED<=3, MATERIAL<=4, RIVER<=11, SPAN<=15) [RHS<=7]` | #6839, #6878, #6879 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6778 `PURPOSE <- (ERECTED<=2, RIVER<=11, TYPE<=7) [RHS<=7]` | #6788 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6813 `PURPOSE <- (CLEAR-G<=15, ERECTED<=1) [RHS<=7]` | #6783, #6909 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #6784 `PURPOSE <- (ERECTED<=4, RIVER<=11, T-OR-D<=15, TYPE<=5) [RHS<=7]` | #6885 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6786 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #6893 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6810 `PURPOSE <- (ERECTED<=4, ID<=1, LOCATION<=9, TYPE<=5) [RHS<=7]` | #6789, #6812 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6790 `PURPOSE <- (CLEAR-G<=15, ERECTED<=2, ID<=1, LOCATION<=15) [RHS<=7]` | #6811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6841 `PURPOSE <- (ERECTED<=14, LOCATION<=15, SPAN<=15, TYPE<=5) [RHS<=7]` | #6794, #6892, #6894 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6805 `PURPOSE <- (ERECTED<=4, ID<=1, RIVER<=11, SPAN<=5) [RHS<=7]` | #6849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6829 `PURPOSE <- (ERECTED<=14, LENGTH<=150, RIVER<=11, TYPE<=5) [RHS<=7]` | #6809 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6922 `PURPOSE <- (ERECTED<=2, LENGTH<=80) [RHS<=7]` | #6817, #6888 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6831 `PURPOSE <- (ERECTED<=2, MATERIAL<=4, RIVER<=11) [RHS<=7]` | #6828 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6832 `PURPOSE <- (CLEAR-G<=15, ERECTED<=2, LOCATION<=15) [RHS<=7]` | #6853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6854 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #6834, #6856 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6835 `PURPOSE <- (CLEAR-G<=15, ERECTED<=6, RIVER<=11, SPAN<=5) [RHS<=7]` | #6896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6846 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #6847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6887 `PURPOSE <- (LENGTH<=40, REL-L<=1, TYPE<=4) [RHS<=7]` | #6850 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6900 `PURPOSE <- (ERECTED<=6, LOCATION<=9, SPAN<=5) [RHS<=7]` | #6858 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6862 `PURPOSE <- (ID<=1, LENGTH<=40, MATERIAL<=2) [RHS<=7]` | #6866 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6872 `PURPOSE <- (ERECTED<=6, ID<=1, LOCATION<=9, SPAN<=5) [RHS<=7]` | #6873, #6874 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6882 `PURPOSE <- (ERECTED<=15, LENGTH<=150, SPAN<=3, TYPE<=5) [RHS<=7]` | #6883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6901 `PURPOSE <- (ERECTED<=4, LOCATION<=13, SPAN<=5) [RHS<=7]` | #6903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #6944 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, T-OR-D<=15, TYPE<=6) [RHS<=6]` | #6927, #6931, #6932, #6937, #6938, #6939, #6955, #6962 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #6945 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=2, MATERIAL<=4, TYPE<=7) [RHS<=6]` | #6930, #6946, #6948, #6949, #6950, #6954, #6960 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 4 | #6965 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #6967, #6971, #6974, #6978, #6981, #6987, #6991, #6995 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #6966 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #6969, #6973, #6977, #6980, #6983, #6985, #6990, #6992 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #6975 `PURPOSE <- (ERECTED<=1, ID<=1, LOCATION<=4, MATERIAL<=4, TYPE<=7) [RHS<=4]` | #6989 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 4 | #6976 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #6984, #6993 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #7030 `PURPOSE <- (ERECTED<=15, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #7001, #7004, #7005, #7007, #7022, #7059, #7067, #7069, #7070, #7079, #7090, #7099, #7100, #7105, #7109, #7117, #7127, #7128, #7129, #7130, #7131, #7134, #7135, #7161, #7162, #7163, #7167, #7182, #7190, #7192, #7201, #7229, #7233, #7236, #7249, #7256, #7257, #7258, #7263, #7276, #7280, #7281, #7282, #7286, #7300, #7303, #7310, #7312, #7315, #7320, #7330, #7356, #7359, #7364, #7370, #7381, #7432, #7437, #7465, #7466, #7490, #7492, #7504, #7521, #7527, #7535, #7545, #7560, #7574, #7575, #7601, #7609, #7621, #7623, #7626, #7639, #7641, #7644, #7651, #7656, #7657, #7660, #7665, #7667, #7678, #7686, #7690, #7694, #7698, #7703, #7705, #7709, #7712, #7718, #7721, #7723, #7750, #7752, #7771, #7785, #7794, #7816, #7833, #7835, #7839, #7846, #7847, #7852 | condizione ridondante × 93; a parità di distanza, si tiene la prima nell'ordine del file × 15 |
| RHS=PURPOSE, soglia 0 | #7043 `PURPOSE <- (ERECTED<=0, LOCATION<=15, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #7003, #7610, #7685, #7827 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #7042 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #7006, #7015, #7017, #7018, #7019, #7020, #7045, #7062, #7073, #7091, #7111, #7122, #7124, #7138, #7140, #7157, #7202, #7215, #7241, #7271, #7272, #7299, #7337, #7339, #7341, #7344, #7347, #7348, #7349, #7350, #7351, #7380, #7382, #7383, #7384, #7386, #7387, #7389, #7392, #7393, #7416, #7424, #7445, #7457, #7462, #7484, #7569, #7582, #7587, #7588, #7629, #7630, #7684, #7729, #7761, #7763, #7799, #7801, #7823, #7853 | condizione ridondante × 59; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7008 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=150, LOCATION<=4) [RHS<=0]` | #7021, #7158, #7181, #7184, #7251, #7255, #7290, #7305, #7397, #7531, #7537, #7559, #7576, #7655, #7670, #7697, #7707, #7708, #7790, #7796, #7844, #7845 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=PURPOSE, soglia 0 | #7010 `PURPOSE <- (ERECTED<=4, ID<=1, LANES<=1.5, LOCATION<=4, MATERIAL<=2, T-OR-D<=15) [RHS<=0]` | #7011, #7050, #7074, #7145, #7147, #7149, #7150, #7151, #7152, #7226, #7227, #7228, #7316, #7317, #7318, #7439, #7440, #7441, #7471, #7472, #7473, #7474, #7597, #7599, #7600, #7605, #7606, #7607, #7608, #7616, #7675, #7766, #7776, #7779, #7780 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=PURPOSE, soglia 0 | #7778 `PURPOSE <- (ERECTED<=11, ID<=1, LOCATION<=3, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #7025, #7049, #7143, #7153, #7459, #7470, #7781 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7028 `PURPOSE <- (LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=0]` | #7468 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7029 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=13, TYPE<=5) [RHS<=0]` | #7053, #7304, #7391, #7407, #7483 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #7031 `PURPOSE <- (ERECTED<=0, LANES<=1.5, REL-L<=0, T-OR-D<=15) [RHS<=0]` | #7034, #7335, #7406, #7476, #7735 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #7198 `PURPOSE <- (LANES<=0.9, LENGTH<=20, REL-L<=0, T-OR-D<=15, TYPE<=7) [RHS<=0]` | #7040, #7203, #7222, #7223, #7285, #7409, #7426, #7453, #7481, #7726, #7744, #7768, #7769, #7792, #7793 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 0 | #7044 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #7047, #7064, #7075, #7098, #7112, #7123, #7137, #7139, #7141, #7188, #7210, #7216, #7270, #7294, #7297, #7417, #7452, #7461, #7478, #7485, #7525, #7544, #7547, #7565, #7566, #7580, #7585, #7611, #7683, #7728, #7730, #7764, #7800, #7824, #7854 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7054 `PURPOSE <- (ERECTED<=2, ID<=1, LANES<=1.5, LOCATION<=4, MATERIAL<=2) [RHS<=0]` | #7046, #7412 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7052 `PURPOSE <- (ERECTED<=0, MATERIAL<=4, RIVER<=13, TYPE<=4) [RHS<=0]` | #7218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7319 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=9, T-OR-D<=15) [RHS<=0]` | #7058, #7672 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #7277 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, REL-L<=1, TYPE<=7) [RHS<=0]` | #7066, #7278, #7328, #7463, #7528 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #7191 `PURPOSE <- (ERECTED<=15, LENGTH<=20, LOCATION<=15, TYPE<=5) [RHS<=0]` | #7104, #7225, #7230, #7360, #7429, #7433, #7563, #7725 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #7401 `PURPOSE <- (ERECTED<=15, ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=5) [RHS<=0]` | #7142, #7172, #7187, #7295, #7338, #7342, #7346, #7372, #7390, #7423, #7444, #7469, #7475, #7495, #7773, #7777, #7828 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #7589 `PURPOSE <- (ERECTED<=11, LOCATION<=1, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #7144, #7148, #7240, #7242, #7248, #7446, #7460, #7511, #7598, #7632, #7636 | condizione ridondante × 11 |
| RHS=PURPOSE, soglia 0 | #7176 `PURPOSE <- (CLEAR-G<=15, LANES<=0.9, LOCATION<=0, REL-L<=15) [RHS<=0]` | #7508, #7518 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #7289 `PURPOSE <- (ID<=1, LENGTH<=10, LOCATION<=15, MATERIAL<=2) [RHS<=0]` | #7207, #7307, #7427, #7480, #7488, #7532, #7696, #7706, #7727 | condizione ridondante × 9 |
| RHS=PURPOSE, soglia 0 | #7235 `PURPOSE <- (LANES<=0.9, LOCATION<=0, T-OR-D<=15, TYPE<=7) [RHS<=0]` | #7308, #7789 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #7283 `PURPOSE <- (ERECTED<=6, LENGTH<=20, RIVER<=11, SPAN<=5) [RHS<=0]` | #7274, #7275, #7293, #7301, #7309, #7311, #7314, #7355, #7358, #7362, #7368, #7371, #7405, #7434, #7489, #7491, #7502, #7519, #7522, #7533, #7541, #7562, #7595, #7603, #7620, #7622, #7624, #7627, #7640, #7642, #7645, #7659, #7664, #7688, #7692, #7702, #7704, #7713, #7719, #7722, #7724, #7751, #7756, #7784, #7791, #7815, #7822, #7834, #7836 | condizione ridondante × 41; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=PURPOSE, soglia 0 | #7388 `PURPOSE <- (ERECTED<=15, LANES<=1.5, LOCATION<=3, MATERIAL<=4, REL-L<=0, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=0]` | #7425 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #7506 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #7408, #7454, #7455, #7456, #7507, #7693, #7767 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=PURPOSE, soglia 0 | #7786 `PURPOSE <- (ERECTED<=0, ID<=1, LOCATION<=15, REL-L<=0) [RHS<=0]` | #7411, #7829 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #7438 `PURPOSE <- (ERECTED<=15, ID<=1, LANES<=1.5, LOCATION<=1, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #7443, #7477, #7538, #7805, #7806, #7810 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7813 `PURPOSE <- (ID<=2, LANES<=0.9, LENGTH<=150, LOCATION<=4, SPAN<=5, TYPE<=4) [RHS<=0]` | #7596 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #7652 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, SPAN<=5, TYPE<=7) [RHS<=0]` | #7749, #7851 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 1 | #8236 `LANES <- (ERECTED<=15, LENGTH<=20, RIVER<=11, T-OR-D<=15, TYPE<=7) [RHS<=1]` | #8307, #8419, #8523, #8524, #8649 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 1 | #8320 `LANES <- (CLEAR-G<=15, ERECTED<=4, LENGTH<=70, LOCATION<=10) [RHS<=1]` | #8323, #8659, #8723, #8724, #8726 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8388 `LANES <- (CLEAR-G<=15, ERECTED<=13, LENGTH<=140, LOCATION<=6, SPAN<=5) [RHS<=1]` | #8389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #9886 `LANES <- (CLEAR-G<=15, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #8782, #8843, #8893, #8894, #8924, #8925, #9178, #9590, #9761, #9801, #10014, #10035, #10113, #10258 | condizione ridondante × 14 |
| RHS=LANES, soglia 0 | #8867 `LANES <- (CLEAR-G<=15, ERECTED<=7, LENGTH<=70, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=0]` | #8868, #9472, #9545, #9793, #9858, #9883, #9884 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #8920 `LANES <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #9031, #9370, #9474 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #9017 `LANES <- (ERECTED<=15, LENGTH<=20, PURPOSE<=7, SPAN<=5, T-OR-D<=15, TYPE<=7) [RHS<=0]` | #9197, #9685, #10091, #10229, #10314 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 0 | #9077 `LANES <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=30, LOCATION<=15) [RHS<=0]` | #9078, #9597 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10698 `CLEAR-G <- (LENGTH<=70, LOCATION<=1, MATERIAL<=4) [RHS<=0]` | #10463, #10481, #10543, #10548, #10568, #10590, #10635, #10668, #10743, #10790, #10792, #10793, #10794, #10806, #10916, #10980, #11065, #11201 | condizione ridondante × 18 |
| RHS=CLEAR-G, soglia 0 | #10597 `CLEAR-G <- (ID<=1, LENGTH<=40, LOCATION<=7, MATERIAL<=4) [RHS<=0]` | #10464, #10465, #10494, #10506, #10507, #10534, #10535, #10537, #10556, #10600, #10602, #10603, #10619, #10665, #10666, #10680, #10689, #10690, #10691, #10700, #10711, #10734, #10735, #10756, #10757, #10758, #10827, #10871, #10891, #10919, #10928, #10944, #10951, #10977, #10986, #10987, #10988, #10990, #10991, #11001, #11002, #11014, #11024, #11050, #11067, #11103, #11105, #11106, #11129, #11154, #11167, #11180, #11181, #11182, #11195, #11222 | condizione ridondante × 49; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=CLEAR-G, soglia 0 | #10655 `CLEAR-G <- (ID<=1, LANES<=1.5, LOCATION<=1, TYPE<=4) [RHS<=0]` | #10467, #10476, #10786, #10799, #10805, #10940, #10983 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10470 `CLEAR-G <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=0]` | #10489, #10547, #10561, #10587, #10631, #10641, #10670, #10742, #10789, #10861, #10917, #11033, #11058, #11097, #11209 | condizione ridondante × 15 |
| RHS=CLEAR-G, soglia 0 | #10552 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #10479, #10480, #10484, #10495, #10503, #10510, #10513, #10542, #10554, #10570, #10572, #10573, #10574, #10575, #10576, #10577, #10579, #10582, #10610, #10629, #10658, #10686, #10738, #10748, #10768, #10800, #10808, #10825, #10910, #10931, #10964, #11023, #11026, #11034, #11055, #11125, #11147, #11165 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=CLEAR-G, soglia 0 | #10483 `CLEAR-G <- (LANES<=1.5, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #10485, #10486, #10487, #10504, #10519, #10520, #10541, #10613, #10614, #10778, #10779, #10830, #10930, #10932, #10979, #10995, #11000, #11043, #11044, #11061, #11073, #11074, #11145, #11146 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10490 `CLEAR-G <- (LENGTH<=20, RIVER<=11, SPAN<=3, T-OR-D<=15, TYPE<=7) [RHS<=0]` | #10591, #10660, #10765, #11064 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10646 `CLEAR-G <- (ERECTED<=7, LENGTH<=10, LOCATION<=15) [RHS<=0]` | #10491, #10492, #10493, #10530, #10531, #10544, #10545, #10549, #10593, #10638, #10639, #10647, #10649, #10651, #10659, #10673, #10675, #10704, #10726, #10728, #10729, #10730, #10763, #10795, #10796, #10797, #10798, #10849, #10859, #10873, #10895, #10897, #10909, #10922, #10923, #10924, #10934, #10937, #10939, #10960, #10962, #10982, #11031, #11037, #11079, #11080, #11082, #11083, #11084, #11085, #11113, #11134, #11135, #11136, #11137, #11152 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 13 |
| RHS=CLEAR-G, soglia 0 | #10496 `CLEAR-G <- (ERECTED<=15, LENGTH<=70, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #10497, #10498, #10499, #10502, #10555, #10636, #10671, #10672, #10681, #10702, #10703, #10708, #10727, #10744, #10784, #10813, #10814, #10858, #10874, #10899, #10938, #10959, #10978, #10984, #11009, #11010, #11107, #11112, #11132, #11133, #11149, #11193, #11194 | a parità di distanza, si tiene la prima nell'ordine del file × 19; condizione ridondante × 14 |
| RHS=CLEAR-G, soglia 0 | #10628 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #10505, #10815, #10860, #11096, #11110 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10595 `CLEAR-G <- (LANES<=1.5, LENGTH<=20, REL-L<=0, RIVER<=11) [RHS<=0]` | #10508, #10824, #10914, #10966, #11163 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10696 `CLEAR-G <- (LENGTH<=10, LOCATION<=7, MATERIAL<=2) [RHS<=0]` | #10509, #10511, #10525, #10553, #10571, #10626, #10788, #10915, #10941, #10967, #11015, #11022, #11051, #11159, #11179 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10908 `CLEAR-G <- (ERECTED<=11, LENGTH<=0) [RHS<=0]` | #10517, #10773 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #10518 `CLEAR-G <- (LANES<=1.5, LENGTH<=0, MATERIAL<=4) [RHS<=0]` | #10540, #10615 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #10546 `CLEAR-G <- (ERECTED<=15, LENGTH<=150, LOCATION<=1, TYPE<=5) [RHS<=0]` | #10633, #10705, #11196 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #10644 `CLEAR-G <- (ERECTED<=7, LENGTH<=80, LOCATION<=1) [RHS<=0]` | #10550, #10581, #10674, #10872, #10985, #11013 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #10707 `CLEAR-G <- (ERECTED<=15, LENGTH<=70, LOCATION<=3, PURPOSE<=7) [RHS<=0]` | #10569, #10625, #11004, #11208 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #10852 `CLEAR-G <- (ERECTED<=13, LANES<=1.5, LOCATION<=1, SPAN<=5, T-OR-D<=15) [RHS<=0]` | #10578, #11122, #11123 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10604 `CLEAR-G <- (LANES<=1.5, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #10740, #10775, #10889, #10890, #11025, #11056, #11091, #11100 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10611 `CLEAR-G <- (LENGTH<=30, MATERIAL<=4, RIVER<=11, T-OR-D<=15, TYPE<=7) [RHS<=0]` | #10739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10617 `CLEAR-G <- (ERECTED<=15, LANES<=1.5, LOCATION<=1, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #10682, #11140 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10679 `CLEAR-G <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #10618, #10997, #10998, #11063, #11225, #11226, #11227 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #10697 `CLEAR-G <- (LENGTH<=0, LOCATION<=15, MATERIAL<=2) [RHS<=0]` | #10623, #10642, #10699, #10731, #10787, #10867, #10942, #11160 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10802 `CLEAR-G <- (LENGTH<=50, LOCATION<=15, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #10624, #10630, #10685, #10687, #10688, #10741, #10747, #10766, #10767, #10771, #10780, #10807, #10809, #10823, #10870, #10887, #10946, #11007, #11035, #11036, #11045, #11052, #11053, #11116, #11143, #11144, #11190, #11191, #11211 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10640 `CLEAR-G <- (LENGTH<=30, LOCATION<=15, MATERIAL<=2, T-OR-D<=15) [RHS<=0]` | #10753, #10754, #10785, #10865, #11130, #11131 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #10654 `CLEAR-G <- (ERECTED<=13, LENGTH<=0, PURPOSE<=6) [RHS<=0]` | #10762, #10764, #10848, #10894, #10896, #10898, #10957, #10961, #11008, #11098, #11114, #11151 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #11141 `CLEAR-G <- (ERECTED<=13, LANES<=0.9, LOCATION<=1, T-OR-D<=15) [RHS<=0]` | #10683, #11204 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #10732 `CLEAR-G <- (LENGTH<=40, LOCATION<=15, MATERIAL<=4, PURPOSE<=6, T-OR-D<=15) [RHS<=0]` | #10877 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10913 `CLEAR-G <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #10737 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10759 `CLEAR-G <- (LANES<=1.5, LENGTH<=70, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=15) [RHS<=0]` | #10760, #11166 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10804 `CLEAR-G <- (ID<=1, LANES<=1.5, LOCATION<=1, REL-L<=0) [RHS<=0]` | #10774, #11095 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #10832 `CLEAR-G <- (LANES<=1.5, LENGTH<=0, LOCATION<=15, PURPOSE<=6, TYPE<=7) [RHS<=0]` | #10776, #10836, #10838, #11175 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10803 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #10777, #10816, #10819, #10831, #10884, #10886, #10935, #10945, #10947, #10949, #10989, #10994, #11027, #11041, #11046, #11047, #11069, #11075, #11088, #11138, #11148, #11174, #11176, #11210 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #11072 `CLEAR-G <- (LENGTH<=20, LOCATION<=15, REL-L<=0, TYPE<=7) [RHS<=0]` | #10817, #11178 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10821 `CLEAR-G <- (LANES<=1.5, LENGTH<=70, MATERIAL<=4, RIVER<=1, T-OR-D<=15) [RHS<=0]` | #10822, #10950, #11177 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #10834 `CLEAR-G <- (LANES<=1.5, LENGTH<=10, LOCATION<=7, PURPOSE<=6, TYPE<=7) [RHS<=0]` | #10835, #10936, #11086, #11087, #11094, #11153, #11173 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #10911 `CLEAR-G <- (LENGTH<=0, LOCATION<=15, MATERIAL<=4, TYPE<=7) [RHS<=0]` | #10965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #11019 `CLEAR-G <- (LENGTH<=40, MATERIAL<=4, PURPOSE<=6, RIVER<=11, T-OR-D<=15) [RHS<=0]` | #10927, #11018 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #10958 `CLEAR-G <- (ERECTED<=15, LENGTH<=70, LOCATION<=3, REL-L<=15) [RHS<=0]` | #11042, #11099, #11150 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11402 `T-OR-D <- (ID<=1, LANES<=1.5, LOCATION<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #11231, #11334, #11597, #11598, #11654, #11684, #11686, #11848, #11895 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11329 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=9, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=0]` | #11235, #11674, #11677, #11865, #11866 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #11616 `T-OR-D <- (ERECTED<=4, LENGTH<=80, REL-L<=1) [RHS<=0]` | #11238, #11324, #11367, #11404, #11495, #11546, #11586, #11750, #11808, #11844 | condizione ridondante × 10 |
| RHS=T-OR-D, soglia 0 | #11239 `T-OR-D <- (ERECTED<=13, LENGTH<=20, SPAN<=5) [RHS<=0]` | #11660 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11261 `T-OR-D <- (ERECTED<=15, LENGTH<=150, LOCATION<=10, PURPOSE<=5, REL-L<=1) [RHS<=0]` | #11240, #11262, #11393, #11479, #11490, #11724, #11928 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11241 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #11519, #11673, #12016 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11242 `T-OR-D <- (LENGTH<=0, LOCATION<=15, TYPE<=5) [RHS<=0]` | #11396, #11740, #11933, #11954 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11243 `T-OR-D <- (LENGTH<=10, LOCATION<=5, TYPE<=5) [RHS<=0]` | #11503, #11644, #11995 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11244 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #11657, #11773 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11246 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=150, LOCATION<=7) [RHS<=0]` | #11308, #11425, #11447, #11809 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11401 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=40, REL-L<=1) [RHS<=0]` | #11247, #11249, #11285, #11759, #11760, #11828, #11877, #11988 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11474 `T-OR-D <- (ERECTED<=7, ID<=1, LENGTH<=70, REL-L<=0) [RHS<=0]` | #11248, #11263, #11360, #11377, #11752, #11975 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #11558 `T-OR-D <- (ERECTED<=15, LENGTH<=150, RIVER<=1, TYPE<=5) [RHS<=0]` | #11250, #11462 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11251 `T-OR-D <- (ERECTED<=15, ID<=1, LENGTH<=70, RIVER<=13, TYPE<=4) [RHS<=0]` | #11312, #11550, #11587, #11744, #11897 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11739 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=6, SPAN<=15) [RHS<=0]` | #11252, #11293, #11408, #11468, #11569, #11570, #11717, #11718, #11723, #11754, #11796, #11855, #11950, #11961, #11963 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11338 `T-OR-D <- (LENGTH<=40, LOCATION<=7, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #11253, #11301, #11340, #11467, #11554, #11596, #11698, #11737, #11989 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11463 `T-OR-D <- (CLEAR-G<=15, ID<=1, LENGTH<=40, LOCATION<=15) [RHS<=0]` | #11254, #11341, #11355, #11361, #11399, #11534, #11613, #11662, #11679, #11893, #11940, #11941, #11948, #11959, #11967 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #11298 `T-OR-D <- (ID<=1, LANES<=1.5, LOCATION<=0) [RHS<=0]` | #11255, #11257, #11259, #11265, #11525, #11578, #11579, #11629, #11630, #11676, #11819, #11882, #11965, #11981, #11991, #12004 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11264 `T-OR-D <- (ERECTED<=15, LENGTH<=10, PURPOSE<=6, RIVER<=13) [RHS<=0]` | #11577, #11887 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11376 `T-OR-D <- (ERECTED<=15, ID<=1, REL-L<=0, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=0]` | #11266, #11481, #11482, #11818, #11969, #11970 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11432 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=15, REL-L<=1) [RHS<=0]` | #11267, #11458, #11497, #11831 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11453 `T-OR-D <- (LANES<=1.5, LENGTH<=150, RIVER<=1, TYPE<=4) [RHS<=0]` | #11268, #11766 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11454 `T-OR-D <- (LANES<=1.5, LENGTH<=50, RIVER<=13, TYPE<=4) [RHS<=0]` | #11269, #11459, #11938 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #12013 `T-OR-D <- (CLEAR-G<=15, LENGTH<=10, TYPE<=5) [RHS<=0]` | #11270, #11354, #11438, #11439, #11456, #11491, #11635, #11822, #11939, #11966, #12012 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=T-OR-D, soglia 0 | #11271 `T-OR-D <- (ERECTED<=9, ID<=1, LANES<=1.5, LENGTH<=150) [RHS<=0]` | #11291, #11292, #11391, #11440, #11978 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #11272 `T-OR-D <- (ERECTED<=13, ID<=1, LANES<=1.5, LENGTH<=40) [RHS<=0]` | #11357, #11551, #12019 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11358 `T-OR-D <- (ERECTED<=15, ID<=2, LENGTH<=150, REL-L<=0, RIVER<=11) [RHS<=0]` | #11273 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11632 `T-OR-D <- (LENGTH<=10, LOCATION<=7, MATERIAL<=4, PURPOSE<=6) [RHS<=0]` | #11274, #11659, #11785, #11787, #11810, #11840, #11843, #12007 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11275 `T-OR-D <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=150, SPAN<=5) [RHS<=0]` | #11356, #11601 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11767 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=10, RIVER<=13, TYPE<=4) [RHS<=0]` | #11276, #11701 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11455 `T-OR-D <- (LANES<=1.5, LENGTH<=50, RIVER<=11, TYPE<=5) [RHS<=0]` | #11277, #11566, #11702, #11764, #11768, #11794 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #11567 `T-OR-D <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=80, LOCATION<=4, TYPE<=6) [RHS<=0]` | #11278, #11303 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11952 `T-OR-D <- (ERECTED<=2, LOCATION<=3, SPAN<=15, TYPE<=5) [RHS<=0]` | #11281, #11295, #11703, #11779, #11942, #11962 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #11400 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=50, REL-L<=0) [RHS<=0]` | #11283, #11284, #11857 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11314 `T-OR-D <- (ERECTED<=11, LENGTH<=70, LOCATION<=13, TYPE<=5) [RHS<=0]` | #11286, #11317, #11320, #11625 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11287 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #11431, #11683 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11854 `T-OR-D <- (ERECTED<=2, LOCATION<=7, REL-L<=1, TYPE<=4) [RHS<=0]` | #11288, #11483 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11430 `T-OR-D <- (LANES<=1.5, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #11289, #11477, #11815 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11290 `T-OR-D <- (CLEAR-G<=15, LENGTH<=40, LOCATION<=5, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #11905 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11390 `T-OR-D <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=80, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #11296, #11297, #11591, #11972 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11565 `T-OR-D <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=10, TYPE<=5) [RHS<=0]` | #11304, #11899 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11305 `T-OR-D <- (ERECTED<=7, LENGTH<=80, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #11421, #11607, #11776 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11838 `T-OR-D <- (LENGTH<=10, LOCATION<=4, SPAN<=5) [RHS<=0]` | #11307, #11884 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11309 `T-OR-D <- (CLEAR-G<=15, ERECTED<=15, LANES<=1.5, LENGTH<=150, REL-L<=1) [RHS<=0]` | #11381 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11694 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=3, REL-L<=1, SPAN<=5) [RHS<=0]` | #11310, #11351, #11817, #11945, #11968 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #11672 `T-OR-D <- (ERECTED<=15, LENGTH<=70, PURPOSE<=6, RIVER<=11, TYPE<=6) [RHS<=0]` | #11313, #11743, #11816 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11315 `T-OR-D <- (ERECTED<=9, LENGTH<=150, LOCATION<=15, TYPE<=5) [RHS<=0]` | #11792, #11888 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11316 `T-OR-D <- (ERECTED<=11, LENGTH<=40, LOCATION<=15, TYPE<=6) [RHS<=0]` | #11410, #11411, #11748 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11617 `T-OR-D <- (ERECTED<=7, LENGTH<=70, REL-L<=0) [RHS<=0]` | #11318 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11319 `T-OR-D <- (ERECTED<=15, LENGTH<=150, LOCATION<=7, TYPE<=5) [RHS<=0]` | #11343, #11539, #11543, #11574, #11692, #11870, #11871, #11890, #11894, #11999 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #11614 `T-OR-D <- (ERECTED<=15, LENGTH<=30, REL-L<=1) [RHS<=0]` | #11321, #11403, #11414, #11576, #11910, #11911, #12001, #12009 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #11322 `T-OR-D <- (ERECTED<=5, LENGTH<=150, LOCATION<=15, TYPE<=6) [RHS<=0]` | #11346, #11540, #11803 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11323 `T-OR-D <- (ERECTED<=9, LENGTH<=50, LOCATION<=15, TYPE<=6) [RHS<=0]` | #11412, #11691, #11889 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11335 `T-OR-D <- (ID<=1, LANES<=1.5, LOCATION<=10, PURPOSE<=6, REL-L<=15, RIVER<=13, TYPE<=4) [RHS<=0]` | #11627, #11699 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #12005 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=4) [RHS<=0]` | #11337, #11501, #11642 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11339 `T-OR-D <- (LENGTH<=20, LOCATION<=15, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #11442, #11507, #11508, #11592, #11823, #11949 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11342 `T-OR-D <- (LENGTH<=40, LOCATION<=0) [RHS<=0]` | #11420, #11603, #11774, #11944 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11344 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=150, RIVER<=11) [RHS<=0]` | #11379, #11409, #11488, #11535, #11661, #11726, #11964 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11345 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=40, RIVER<=13) [RHS<=0]` | #11359, #11471, #11763, #11842 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11806 `T-OR-D <- (ERECTED<=5, LENGTH<=150, REL-L<=1, RIVER<=11) [RHS<=0]` | #11347, #11541 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11655 `T-OR-D <- (ERECTED<=4, LENGTH<=150, REL-L<=1, TYPE<=5) [RHS<=0]` | #11348, #11542, #11571, #11573, #11807, #11891 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11349 `T-OR-D <- (CLEAR-G<=15, LENGTH<=40, LOCATION<=2, PURPOSE<=6) [RHS<=0]` | #11786, #11886 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11658 `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #11350, #11526, #12010 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11476 `T-OR-D <- (LANES<=1.5, LENGTH<=150, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=0]` | #11352 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11362 `T-OR-D <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LENGTH<=150, RIVER<=11) [RHS<=0]` | #11646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11829 `T-OR-D <- (ERECTED<=15, ID<=1, LENGTH<=50, RIVER<=11) [RHS<=0]` | #11363, #11653, #11725 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11428 `T-OR-D <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=20, TYPE<=4) [RHS<=0]` | #11365, #11366, #11555 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11368 `T-OR-D <- (ERECTED<=15, LANES<=1.5, LENGTH<=40, REL-L<=1) [RHS<=0]` | #11423, #11600 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11369 `T-OR-D <- (ERECTED<=9, LANES<=1.5, LENGTH<=150, REL-L<=1) [RHS<=0]` | #11532, #11533, #11585, #11922, #11935 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #11370 `T-OR-D <- (ERECTED<=2, ID<=1, LANES<=1.5, RIVER<=11, SPAN<=15, TYPE<=4) [RHS<=0]` | #11858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11751 `T-OR-D <- (ERECTED<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=0]` | #11375, #11480, #11510, #11799, #11898, #11906 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #11545 `T-OR-D <- (LANES<=1.5, LENGTH<=50, REL-L<=1, TYPE<=5) [RHS<=0]` | #11378, #11548, #11902 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11801 `T-OR-D <- (ERECTED<=9, LENGTH<=150, REL-L<=0, RIVER<=11) [RHS<=0]` | #11380 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11544 `T-OR-D <- (LANES<=1.5, LENGTH<=150, REL-L<=1, TYPE<=4) [RHS<=0]` | #11382, #11549 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11563 `T-OR-D <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, LOCATION<=13, TYPE<=5) [RHS<=0]` | #11383 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11496 `T-OR-D <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=0]` | #11384, #11386, #11610, #11707, #11756, #11873, #11912, #11913, #11916 | condizione ridondante × 7; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11568 `T-OR-D <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=3, TYPE<=6) [RHS<=0]` | #11387 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11685 `T-OR-D <- (ID<=1, LANES<=1.5, LOCATION<=9, PURPOSE<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #11389, #11880, #11896 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11494 `T-OR-D <- (ERECTED<=7, LENGTH<=150, REL-L<=0, SPAN<=5) [RHS<=0]` | #11392, #11520, #11521, #11623, #11745, #11746, #11747, #11876, #11976 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11395 `T-OR-D <- (LENGTH<=40, RIVER<=1, TYPE<=4) [RHS<=0]` | #11493, #11564, #11599, #11643, #11753, #11765, #11770, #11852 | condizione ridondante × 8 |
| RHS=T-OR-D, soglia 0 | #11397 `T-OR-D <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=150, REL-L<=1, RIVER<=11) [RHS<=0]` | #11584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11398 `T-OR-D <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=50, REL-L<=1, RIVER<=15) [RHS<=0]` | #11624, #11761 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11413 `T-OR-D <- (ERECTED<=13, LENGTH<=20, LOCATION<=15) [RHS<=0]` | #11693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11415 `T-OR-D <- (ERECTED<=15, LENGTH<=150, LOCATION<=2) [RHS<=0]` | #11826 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11791 `T-OR-D <- (LANES<=1.5, LENGTH<=50, LOCATION<=15, REL-L<=1, TYPE<=5) [RHS<=0]` | #11417, #11793 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #12008 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=50, SPAN<=5) [RHS<=0]` | #11424, #11489, #11821 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11426 `T-OR-D <- (ERECTED<=15, ID<=1, LENGTH<=100, LOCATION<=15, SPAN<=5) [RHS<=0]` | #11427, #11449, #11450 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11665 `T-OR-D <- (ERECTED<=15, LENGTH<=0) [RHS<=0]` | #11429, #11557, #11841, #11909 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11920 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=3, SPAN<=5, TYPE<=6) [RHS<=0]` | #11435, #11650 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11943 `T-OR-D <- (LANES<=1.5, LENGTH<=70, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=0]` | #11436 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11441 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #11687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11615 `T-OR-D <- (ERECTED<=3, LENGTH<=150, REL-L<=1) [RHS<=0]` | #11448, #11472, #11473, #11820 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11562 `T-OR-D <- (ERECTED<=15, LENGTH<=50, RIVER<=11, TYPE<=6) [RHS<=0]` | #11461, #11641 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11464 `T-OR-D <- (CLEAR-G<=15, LENGTH<=30, SPAN<=5, TYPE<=5) [RHS<=0]` | #11709, #11971 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11465 `T-OR-D <- (ERECTED<=0, ID<=1, LANES<=1.5, TYPE<=4) [RHS<=0]` | #11778 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11475 `T-OR-D <- (ERECTED<=15, ID<=1, LENGTH<=100, RIVER<=15, SPAN<=5) [RHS<=0]` | #11907, #11908 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11478 `T-OR-D <- (LANES<=1.5, LENGTH<=130, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=0]` | #11921 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11484 `T-OR-D <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6, RIVER<=13, TYPE<=4) [RHS<=0]` | #11656, #11795, #11833, #11875, #11960 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11485 `T-OR-D <- (ID<=1, LANES<=1.5, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=0]` | #11733, #11879, #11936 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11492 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=13, TYPE<=5) [RHS<=0]` | #11738, #11974 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11498 `T-OR-D <- (ERECTED<=13, ID<=1, LENGTH<=50, LOCATION<=13) [RHS<=0]` | #11499, #11977 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11500 `T-OR-D <- (ERECTED<=13, ID<=1, LENGTH<=40, LOCATION<=15) [RHS<=0]` | #11777, #12002 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11505 `T-OR-D <- (ERECTED<=13, LANES<=1.5, LENGTH<=70, TYPE<=4) [RHS<=0]` | #11983 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11951 `T-OR-D <- (ERECTED<=3, LOCATION<=7, SPAN<=5, TYPE<=4) [RHS<=0]` | #11511, #11512, #11522, #11719, #12011 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #11513 `T-OR-D <- (ERECTED<=13, LENGTH<=150, LOCATION<=8, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #11516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11729 `T-OR-D <- (ERECTED<=13, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #11518, #11669, #11722, #11731, #11772 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11781 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=3, PURPOSE<=5, REL-L<=1) [RHS<=0]` | #11527, #11986 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11531 `T-OR-D <- (ERECTED<=5, LANES<=1.5, LENGTH<=20) [RHS<=0]` | #11860 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11536 `T-OR-D <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=2, PURPOSE<=6) [RHS<=0]` | #11593 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11736 `T-OR-D <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #11537, #11595, #11825, #11947 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11538 `T-OR-D <- (CLEAR-G<=15, LENGTH<=40, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #11619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11547 `T-OR-D <- (LANES<=1.5, LENGTH<=150, REL-L<=1, RIVER<=13, TYPE<=5) [RHS<=0]` | #11934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11560 `T-OR-D <- (ERECTED<=15, LENGTH<=150, RIVER<=11, TYPE<=4) [RHS<=0]` | #11575 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11572 `T-OR-D <- (ERECTED<=15, LENGTH<=40, LOCATION<=15, RIVER<=13, TYPE<=6) [RHS<=0]` | #11836, #11837 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11608 `T-OR-D <- (ERECTED<=15, LENGTH<=70, PURPOSE<=6, REL-L<=1, RIVER<=15) [RHS<=0]` | #11622 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11609 `T-OR-D <- (LANES<=1.5, LENGTH<=130, LOCATION<=4, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #11612, #11915 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #12017 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=3, TYPE<=5) [RHS<=0]` | #11611 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11618 `T-OR-D <- (ERECTED<=7, LENGTH<=50, REL-L<=1) [RHS<=0]` | #11849 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11640 `T-OR-D <- (ERECTED<=15, LANES<=1.5, LENGTH<=70, RIVER<=13, TYPE<=4) [RHS<=0]` | #11834 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11645 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=4) [RHS<=0]` | #11708, #11788 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11919 `T-OR-D <- (LANES<=1.5, LENGTH<=80, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #11647, #11651, #11903 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11917 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=10, SPAN<=5, TYPE<=4) [RHS<=0]` | #11649 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11675 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=15, PURPOSE<=6, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #11727, #11742, #11956, #11987 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11682 `T-OR-D <- (LANES<=1.5, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #11688 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11800 `T-OR-D <- (ERECTED<=15, LENGTH<=150, REL-L<=0, RIVER<=1) [RHS<=0]` | #11689 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11804 `T-OR-D <- (ERECTED<=9, LENGTH<=50, REL-L<=1, RIVER<=15) [RHS<=0]` | #11690 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11700 `T-OR-D <- (ID<=1, LANES<=1.5, PURPOSE<=6, REL-L<=1, RIVER<=11, SPAN<=15, TYPE<=4) [RHS<=0]` | #11932 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11732 `T-OR-D <- (ID<=1, LANES<=1.5, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #11784, #11904 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11735 `T-OR-D <- (LENGTH<=10, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #11990 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11862 `T-OR-D <- (ERECTED<=13, LENGTH<=20, TYPE<=4) [RHS<=0]` | #11758, #11863 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #12015 `T-OR-D <- (LANES<=1.5, LENGTH<=130, LOCATION<=4, TYPE<=5) [RHS<=0]` | #11769, #12014 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #11827 `T-OR-D <- (LANES<=1.5, LENGTH<=10, LOCATION<=4) [RHS<=0]` | #11998 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11874 `T-OR-D <- (LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=0]` | #11832, #11914 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11835 `T-OR-D <- (CLEAR-G<=15, ID<=1, LENGTH<=40, RIVER<=15, SPAN<=5) [RHS<=0]` | #12000 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11846 `T-OR-D <- (CLEAR-G<=15, LENGTH<=20, LOCATION<=4, SPAN<=5) [RHS<=0]` | #11885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11955 `T-OR-D <- (CLEAR-G<=15, ID<=1, LANES<=1.5, PURPOSE<=6, REL-L<=0, RIVER<=13, SPAN<=15, TYPE<=4) [RHS<=0]` | #11850 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11859 `T-OR-D <- (ERECTED<=1, LENGTH<=150, TYPE<=6) [RHS<=0]` | #11982 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11881 `T-OR-D <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, SPAN<=15) [RHS<=0]` | #11900, #11993 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11925 `T-OR-D <- (ERECTED<=13, ID<=1, LENGTH<=150, LOCATION<=8, PURPOSE<=6) [RHS<=0]` | #11927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #12022 `MATERIAL <- (ERECTED<=6, LOCATION<=14) [RHS<=5]` | #12021 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #12024 `MATERIAL <- (T-OR-D<=15) [RHS<=5]` | #12025, #12028 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #12032 `MATERIAL <- (ERECTED<=15, ID<=2, LOCATION<=14) [RHS<=5]` | #12039 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12200 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #12041, #12140, #12199, #12253, #12255 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #12042 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=150, PURPOSE<=6, RIVER<=11, TYPE<=5) [RHS<=3]` | #12066, #12223 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12043 `MATERIAL <- (ERECTED<=13, LENGTH<=20, SPAN<=5) [RHS<=3]` | #12132, #12166, #12328 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12085 `MATERIAL <- (LENGTH<=0, LOCATION<=0) [RHS<=3]` | #12044, #12185, #12404, #12405, #12580 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #12596 `MATERIAL <- (ID<=1, LENGTH<=20, LOCATION<=1) [RHS<=3]` | #12045, #12133, #12206, #12213, #12344, #12420, #12439 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 3 | #12046 `MATERIAL <- (CLEAR-G<=15, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #12498, #12581 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12047 `MATERIAL <- (LENGTH<=20, RIVER<=11, SPAN<=3, T-OR-D<=15, TYPE<=7) [RHS<=3]` | #12471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12393 `MATERIAL <- (ERECTED<=13, ID<=1, LENGTH<=110, REL-L<=0, TYPE<=7) [RHS<=3]` | #12048, #12562 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12171 `MATERIAL <- (ERECTED<=15, LANES<=0.9, LENGTH<=150, LOCATION<=5) [RHS<=3]` | #12049, #12248, #12510, #12563 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12193 `MATERIAL <- (ERECTED<=15, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #12050, #12052, #12053, #12054, #12055, #12079, #12172, #12195, #12267, #12325, #12545, #12546, #12564, #12584 | condizione ridondante × 11; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12142 `MATERIAL <- (ERECTED<=4, LENGTH<=80, LOCATION<=10) [RHS<=3]` | #12051, #12068, #12275, #12276, #12295, #12446, #12511 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12274 `MATERIAL <- (LENGTH<=130, LOCATION<=7, PURPOSE<=6, REL-L<=0, SPAN<=5) [RHS<=3]` | #12056, #12219 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12057 `MATERIAL <- (ERECTED<=3, ID<=1, LANES<=1.5, LENGTH<=150) [RHS<=3]` | #12221 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12483 `MATERIAL <- (ERECTED<=13, ID<=1, LENGTH<=30) [RHS<=3]` | #12058 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12059 `MATERIAL <- (ERECTED<=12, ID<=1, LANES<=0.9, LENGTH<=150) [RHS<=3]` | #12060 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12309 `MATERIAL <- (ID<=1, LENGTH<=110, LOCATION<=10, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=3]` | #12061, #12159, #12160, #12161, #12208, #12363, #12388 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12242 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=14, PURPOSE<=6) [RHS<=3]` | #12062, #12243 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12063 `MATERIAL <- (ERECTED<=13, ID<=1, LANES<=1.5, LENGTH<=150, LOCATION<=15) [RHS<=3]` | #12375, #12461 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12215 `MATERIAL <- (ERECTED<=15, ID<=1, LENGTH<=110, LOCATION<=5) [RHS<=3]` | #12064, #12065, #12559, #12561 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #12289 `MATERIAL <- (LENGTH<=50, LOCATION<=7, REL-L<=0, SPAN<=5, TYPE<=7) [RHS<=3]` | #12067, #12290, #12298, #12455, #12456 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12339 `MATERIAL <- (ID<=1, LENGTH<=40, LOCATION<=10, SPAN<=3) [RHS<=3]` | #12069, #12150, #12244, #12245, #12249, #12250, #12342, #12343, #12418, #12466, #12595 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12207 `MATERIAL <- (ERECTED<=13, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #12070, #12134, #12341, #12399, #12440 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12093 `MATERIAL <- (ID<=1, LENGTH<=40, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=3]` | #12071, #12095, #12158, #12260, #12261, #12263, #12385, #12386, #12387, #12426, #12427 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #12297 `MATERIAL <- (ERECTED<=10, LENGTH<=40, REL-L<=0) [RHS<=3]` | #12072, #12109, #12266, #12330, #12332, #12442, #12445, #12493 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 3 | #12331 `MATERIAL <- (ERECTED<=7, LENGTH<=110, REL-L<=0, TYPE<=7) [RHS<=3]` | #12073, #12157, #12228, #12229, #12232, #12258, #12394, #12398, #12413, #12414, #12415, #12491, #12492 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12074 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=3) [RHS<=3]` | #12465, #12488 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12169 `MATERIAL <- (ERECTED<=11, LANES<=0.9, LOCATION<=0) [RHS<=3]` | #12077, #12278, #12486, #12515, #12592, #12593 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12277 `MATERIAL <- (ERECTED<=15, LOCATION<=0, PURPOSE<=6) [RHS<=3]` | #12078, #12147, #12284, #12286, #12287, #12334, #12383, #12485, #12525, #12542, #12601, #12602 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12340 `MATERIAL <- (ID<=1, LENGTH<=30, LOCATION<=15, SPAN<=3) [RHS<=3]` | #12080, #12102, #12149, #12164, #12189, #12256, #12507, #12573 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12294 `MATERIAL <- (ERECTED<=4, LENGTH<=110, REL-L<=0) [RHS<=3]` | #12081, #12127, #12128, #12129, #12251, #12401, #12443 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 3 | #12082 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, RIVER<=11, TYPE<=4) [RHS<=3]` | #12096, #12097, #12098, #12230, #12312 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #12083 `MATERIAL <- (ERECTED<=15, ID<=1, LENGTH<=70, PURPOSE<=6, RIVER<=11) [RHS<=3]` | #12392, #12438, #12529 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #12582 `MATERIAL <- (CLEAR-G<=15, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=3, TYPE<=7) [RHS<=3]` | #12084, #12499 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12086 `MATERIAL <- (LENGTH<=10, LOCATION<=5, SPAN<=3, TYPE<=7) [RHS<=3]` | #12088, #12089, #12090, #12288, #12291, #12292, #12299, #12473, #12555 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12087 `MATERIAL <- (LENGTH<=0, LOCATION<=15, SPAN<=3, TYPE<=7) [RHS<=3]` | #12300, #12411, #12412, #12470, #12472, #12543, #12590, #12591 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #12091 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #12361, #12594 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12293 `MATERIAL <- (CLEAR-G<=15, LENGTH<=30, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #12099, #12569 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12100 `MATERIAL <- (ERECTED<=15, LANES<=1.5, LENGTH<=150, REL-L<=15, RIVER<=11, SPAN<=5) [RHS<=3]` | #12281 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12188 `MATERIAL <- (ERECTED<=13, ID<=1, LENGTH<=40, REL-L<=0) [RHS<=3]` | #12101, #12521, #12524, #12560 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #12572 `MATERIAL <- (ERECTED<=10, LENGTH<=150, LOCATION<=6, SPAN<=5) [RHS<=3]` | #12103, #12257, #12575 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12105 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=15, PURPOSE<=6, REL-L<=15, SPAN<=5) [RHS<=3]` | #12107 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12421 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #12106, #12111, #12422, #12423 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #12143 `MATERIAL <- (ERECTED<=7, LENGTH<=80, LOCATION<=6) [RHS<=3]` | #12108, #12170, #12226, #12227, #12395, #12396, #12397, #12508 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 3 | #12110 `MATERIAL <- (ERECTED<=4, LANES<=1.5, LENGTH<=150, REL-L<=0) [RHS<=3]` | #12156 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12112 `MATERIAL <- (ERECTED<=15, ID<=1, LOCATION<=0) [RHS<=3]` | #12262, #12357, #12370 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12352 `MATERIAL <- (ERECTED<=13, ID<=1, LENGTH<=110, LOCATION<=15, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #12113 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12114 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, SPAN<=3) [RHS<=3]` | #12449 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12115 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, RIVER<=11, SPAN<=5) [RHS<=3]` | #12282 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12116 `MATERIAL <- (ERECTED<=12, LANES<=1.5, LENGTH<=150, REL-L<=0, SPAN<=5) [RHS<=3]` | #12117 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12118 `MATERIAL <- (ID<=1, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=5) [RHS<=3]` | #12464 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12119 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=6, REL-L<=15, SPAN<=3, T-OR-D<=15) [RHS<=3]` | #12273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12120 `MATERIAL <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=20) [RHS<=3]` | #12403, #12444 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12121 `MATERIAL <- (ERECTED<=15, LENGTH<=70, LOCATION<=6, PURPOSE<=7, SPAN<=5) [RHS<=3]` | #12123, #12155, #12264, #12558, #12589 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12122 `MATERIAL <- (ERECTED<=13, LENGTH<=150, LOCATION<=6, PURPOSE<=7, SPAN<=5) [RHS<=3]` | #12124, #12197, #12205, #12304 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12144 `MATERIAL <- (ERECTED<=15, LENGTH<=0, LOCATION<=15) [RHS<=3]` | #12125, #12135, #12306 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12126 `MATERIAL <- (CLEAR-G<=15, ERECTED<=13, LENGTH<=110, LOCATION<=6) [RHS<=3]` | #12237, #12490, #12516, #12517, #12554 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #12130 `MATERIAL <- (CLEAR-G<=15, ERECTED<=7, LENGTH<=150, LOCATION<=6) [RHS<=3]` | #12211, #12214, #12376, #12553 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12336 `MATERIAL <- (ERECTED<=13, LANES<=1.5, LENGTH<=40, SPAN<=5) [RHS<=3]` | #12131 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12201 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=3]` | #12137 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12407 `MATERIAL <- (LENGTH<=10, LOCATION<=2, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #12138, #12231, #12311, #12436 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #12192 `MATERIAL <- (ERECTED<=15, LENGTH<=20, LOCATION<=15, PURPOSE<=7) [RHS<=3]` | #12141 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12145 `MATERIAL <- (LANES<=1.5, LENGTH<=150, LOCATION<=15, REL-L<=1, SPAN<=5, TYPE<=7) [RHS<=3]` | #12501, #12502, #12503, #12504, #12505 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 3 | #12146 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, REL-L<=1, RIVER<=11) [RHS<=3]` | #12204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12537 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, LOCATION<=13, REL-L<=0, SPAN<=5) [RHS<=3]` | #12148, #12538, #12539 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #12151 `MATERIAL <- (ERECTED<=13, LENGTH<=20, PURPOSE<=7) [RHS<=3]` | #12402 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12152 `MATERIAL <- (ERECTED<=13, LENGTH<=30, PURPOSE<=6) [RHS<=3]` | #12234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12369 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=110, LOCATION<=11, PURPOSE<=6) [RHS<=3]` | #12162, #12222, #12225, #12379, #12428, #12429, #12430, #12494 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 3 | #12279 `MATERIAL <- (ID<=1, LENGTH<=150, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=3]` | #12163, #12224, #12302, #12506 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #12167 `MATERIAL <- (ID<=1, LENGTH<=150, LOCATION<=7, REL-L<=0) [RHS<=3]` | #12246, #12351, #12384, #12431, #12495, #12565 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #12168 `MATERIAL <- (ID<=1, LENGTH<=40, LOCATION<=15, REL-L<=0) [RHS<=3]` | #12327, #12410, #12424, #12523, #12541, #12598 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12509 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=150, RIVER<=11) [RHS<=3]` | #12173, #12317, #12345, #12520 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #12174 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=150, LOCATION<=7, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #12362, #12425 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12175 `MATERIAL <- (ID<=1, LENGTH<=150, REL-L<=0, RIVER<=11, SPAN<=5, T-OR-D<=15) [RHS<=3]` | #12476 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12177 `MATERIAL <- (LENGTH<=100, LOCATION<=0, PURPOSE<=7, SPAN<=5, TYPE<=7) [RHS<=3]` | #12186, #12544 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12460 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=120) [RHS<=3]` | #12178, #12371, #12540 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12179 `MATERIAL <- (LENGTH<=70, LOCATION<=1, REL-L<=0) [RHS<=3]` | #12459, #12479 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12180 `MATERIAL <- (LENGTH<=20, LOCATION<=15, REL-L<=0) [RHS<=3]` | #12209 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12585 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=14) [RHS<=3]` | #12181, #12196, #12319, #12322, #12448, #12586, #12587 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=MATERIAL, soglia 3 | #12183 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=110, LOCATION<=10) [RHS<=3]` | #12496 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12323 `MATERIAL <- (LENGTH<=110, LOCATION<=7, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=3]` | #12184, #12218, #12314, #12315, #12512 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #12190 `MATERIAL <- (ERECTED<=13, LENGTH<=110, LOCATION<=6, PURPOSE<=7) [RHS<=3]` | #12247, #12316, #12526 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12191 `MATERIAL <- (ERECTED<=15, LENGTH<=30, LOCATION<=15, PURPOSE<=6) [RHS<=3]` | #12453, #12527 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12198 `MATERIAL <- (LANES<=1.5, LENGTH<=20, RIVER<=11, SPAN<=5, TYPE<=7) [RHS<=3]` | #12531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12203 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=150, LOCATION<=7, SPAN<=5) [RHS<=3]` | #12320, #12381, #12474, #12547, #12551 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12210 `MATERIAL <- (ID<=1, LENGTH<=30, LOCATION<=4, TYPE<=7) [RHS<=3]` | #12212, #12216, #12377, #12549 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12235 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=140) [RHS<=3]` | #12217, #12236, #12566, #12567, #12568 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #12240 `MATERIAL <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=3]` | #12220 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12233 `MATERIAL <- (ERECTED<=3, LANES<=1.5, LENGTH<=80) [RHS<=3]` | #12335 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12238 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, PURPOSE<=6, RIVER<=11, SPAN<=3) [RHS<=3]` | #12239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12467 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=6, SPAN<=3) [RHS<=3]` | #12241, #12391 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12252 `MATERIAL <- (LANES<=1.5, LENGTH<=140, REL-L<=0, RIVER<=11, TYPE<=7) [RHS<=3]` | #12417, #12432, #12433, #12434 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12259 `MATERIAL <- (CLEAR-G<=15, ERECTED<=11, LOCATION<=0) [RHS<=3]` | #12458 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12265 `MATERIAL <- (ERECTED<=15, LANES<=1.5, LENGTH<=150, REL-L<=0, RIVER<=11) [RHS<=3]` | #12518, #12519 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12268 `MATERIAL <- (LANES<=1.5, LENGTH<=140, LOCATION<=11, PURPOSE<=6, REL-L<=0) [RHS<=3]` | #12269, #12270, #12324, #12457 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 3 | #12600 `MATERIAL <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, TYPE<=7) [RHS<=3]` | #12283, #12285, #12484 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12347 `MATERIAL <- (ERECTED<=7, LENGTH<=20) [RHS<=3]` | #12296, #12400 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12301 `MATERIAL <- (CLEAR-G<=15, ERECTED<=13, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=3]` | #12372, #12373, #12528 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12329 `MATERIAL <- (ID<=1, LANES<=1.5, LENGTH<=150, LOCATION<=12, REL-L<=0) [RHS<=3]` | #12303, #12378, #12477 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12500 `MATERIAL <- (CLEAR-G<=15, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=3]` | #12308, #12480 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12406 `MATERIAL <- (LENGTH<=10, LOCATION<=2, PURPOSE<=7, TYPE<=6) [RHS<=3]` | #12310 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12318 `MATERIAL <- (ERECTED<=7, LENGTH<=150, LOCATION<=11, PURPOSE<=6, RIVER<=11) [RHS<=3]` | #12346 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12326 `MATERIAL <- (CLEAR-G<=15, ERECTED<=1, ID<=1, LENGTH<=110) [RHS<=3]` | #12450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12333 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=130, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #12489 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12337 `MATERIAL <- (ERECTED<=13, LANES<=1.5, LENGTH<=140, SPAN<=3) [RHS<=3]` | #12338 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12522 `MATERIAL <- (ID<=1, LENGTH<=100, LOCATION<=4, REL-L<=15, TYPE<=7) [RHS<=3]` | #12350, #12409 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12353 `MATERIAL <- (ID<=1, LENGTH<=30, RIVER<=11, SPAN<=5) [RHS<=3]` | #12571, #12574 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12354 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=150, LOCATION<=10, RIVER<=11, SPAN<=5) [RHS<=3]` | #12475, #12550, #12552 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #12358 `MATERIAL <- (ERECTED<=15, LENGTH<=0, RIVER<=11) [RHS<=3]` | #12577 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12360 `MATERIAL <- (ERECTED<=15, LOCATION<=0, REL-L<=0) [RHS<=3]` | #12368, #12452, #12478 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12548 `MATERIAL <- (ID<=1, LENGTH<=150, LOCATION<=7, REL-L<=1, SPAN<=5) [RHS<=3]` | #12380, #12382, #12419 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12390 `MATERIAL <- (CLEAR-G<=15, ERECTED<=15, LANES<=1.5, LENGTH<=150, RIVER<=11) [RHS<=3]` | #12463 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12437 `MATERIAL <- (ERECTED<=15, LENGTH<=20, RIVER<=11, SPAN<=5) [RHS<=3]` | #12532, #12576 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12447 `MATERIAL <- (LANES<=1.5, LENGTH<=150, LOCATION<=15, PURPOSE<=6, REL-L<=0, SPAN<=5) [RHS<=3]` | #12482, #12578 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12923 `MATERIAL <- (CLEAR-G<=15, LENGTH<=130, PURPOSE<=6, RIVER<=11, TYPE<=5) [RHS<=0]` | #12603, #12818, #13161 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #12831 `MATERIAL <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=80, REL-L<=1, RIVER<=11) [RHS<=0]` | #12604, #12660, #12662, #12669, #12736, #12738, #12925, #12971, #13389 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=MATERIAL, soglia 0 | #12822 `MATERIAL <- (ERECTED<=15, LENGTH<=80, LOCATION<=0) [RHS<=0]` | #12605, #12702, #12705, #12801, #12830, #12864, #12910, #13047, #13187, #13403, #13423, #13483, #13485 | condizione ridondante × 13 |
| RHS=MATERIAL, soglia 0 | #12780 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=140, REL-L<=1, SPAN<=5) [RHS<=0]` | #12606, #12747, #12870, #13358 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13099 `MATERIAL <- (ERECTED<=15, LOCATION<=0, SPAN<=5) [RHS<=0]` | #12607, #12608, #12625, #12687, #12688, #12689, #12793, #12878, #12935, #12952, #12999, #13008, #13059, #13164, #13364, #13404, #13439 | condizione ridondante × 17 |
| RHS=MATERIAL, soglia 0 | #12609 `MATERIAL <- (ID<=1, LENGTH<=110, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #12619, #12620, #12654, #12667, #12852, #12921, #12933, #12963, #13015, #13032, #13114, #13169, #13186, #13196, #13197, #13241, #13256, #13257, #13268 | condizione ridondante × 19 |
| RHS=MATERIAL, soglia 0 | #12610 `MATERIAL <- (ERECTED<=0, LENGTH<=150, SPAN<=3) [RHS<=0]` | #12611, #12794, #12795, #13063, #13438 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12985 `MATERIAL <- (ERECTED<=2, LANES<=0.9, LENGTH<=150) [RHS<=0]` | #12612, #12837, #12838, #12840, #13073, #13122, #13296, #13453, #13474 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 0 | #12624 `MATERIAL <- (ERECTED<=13, ID<=1, LENGTH<=110, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #12613, #12621, #12664, #13295 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12614 `MATERIAL <- (LENGTH<=20, LOCATION<=0, TYPE<=5) [RHS<=0]` | #12615, #12616, #12618, #12668, #12720, #12883, #12895, #12916, #13205, #13208, #13209, #13314, #13320, #13323, #13325, #13476 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #12617 `MATERIAL <- (LENGTH<=20, LOCATION<=2, TYPE<=4) [RHS<=0]` | #12891, #13079, #13108, #13151, #13153, #13207 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #12622 `MATERIAL <- (CLEAR-G<=15, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #12623, #12885, #12886, #13471 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12626 `MATERIAL <- (LENGTH<=20, RIVER<=11, SPAN<=3, T-OR-D<=15, TYPE<=5) [RHS<=0]` | #12755, #13312 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12657 `MATERIAL <- (ERECTED<=15, ID<=1, LENGTH<=110, LOCATION<=10, TYPE<=5) [RHS<=0]` | #12627, #12628, #12663, #12665, #12692, #12774, #13132, #13307 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #12629 `MATERIAL <- (ERECTED<=15, LENGTH<=150, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #12630, #12631, #12636, #12640, #12701, #12814, #12815, #12816, #12956, #13085 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12645 `MATERIAL <- (ERECTED<=11, LENGTH<=20, PURPOSE<=7, RIVER<=11) [RHS<=0]` | #12632, #12633, #12634, #12637, #12642, #12644, #12681, #12800, #12908, #12911, #12942, #12957, #13086, #13088, #13091, #13093, #13178 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=MATERIAL, soglia 0 | #12862 `MATERIAL <- (ERECTED<=6, LANES<=0.9, LENGTH<=150, LOCATION<=15) [RHS<=0]` | #12635, #12638, #12639, #12641, #12643, #12674, #12909, #12913, #13092, #13443 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12646 `MATERIAL <- (ERECTED<=6, LENGTH<=110, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #12648, #12649, #12686, #12903, #12912, #12914, #13127, #13184, #13259, #13382 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #12647 `MATERIAL <- (ERECTED<=15, LENGTH<=20, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #12710, #12712, #12861, #12905, #12915, #13087, #13258, #13274, #13286, #13383 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #13379 `MATERIAL <- (LANES<=1.5, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #12650, #13224, #13470 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13416 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, TYPE<=4) [RHS<=0]` | #12651, #13120, #13121, #13410 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #13409 `MATERIAL <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=80, REL-L<=1, TYPE<=7) [RHS<=0]` | #12652, #12786, #13356 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13024 `MATERIAL <- (LENGTH<=80, LOCATION<=7, PURPOSE<=6, REL-L<=0, SPAN<=5) [RHS<=0]` | #12653, #12791, #12950, #13221, #13334, #13417, #13466 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #13243 `MATERIAL <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=80, REL-L<=1, SPAN<=5) [RHS<=0]` | #12656, #12859 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #12671 `MATERIAL <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=5) [RHS<=0]` | #12673, #13147, #13174, #13190, #13432 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12672 `MATERIAL <- (ERECTED<=1, LOCATION<=7, REL-L<=0, SPAN<=5) [RHS<=0]` | #13189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12896 `MATERIAL <- (ID<=1, LENGTH<=150, PURPOSE<=6, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=0]` | #12675, #12676, #12902, #13156, #13445 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12759 `MATERIAL <- (CLEAR-G<=15, LENGTH<=80, LOCATION<=13, PURPOSE<=7, REL-L<=0, SPAN<=5) [RHS<=0]` | #12677, #12760, #12761, #12763, #12788, #12965 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #13094 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #12678, #12717, #12718, #12743, #12775, #12845, #13016, #13027, #13044, #13102, #13283, #13321, #13348, #13395, #13412, #13484 | condizione ridondante × 16 |
| RHS=MATERIAL, soglia 0 | #12731 `MATERIAL <- (LENGTH<=40, LOCATION<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #12679, #12680, #12727, #12872, #13050, #13052, #13055, #13065, #13068, #13141, #13279, #13281, #13304, #13313, #13338, #13428, #13429, #13477 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12682 `MATERIAL <- (ERECTED<=13, LENGTH<=30, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #12683, #12684, #12711, #12848, #12904, #12907, #12960, #13090, #13143 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #12685 `MATERIAL <- (ERECTED<=6, LENGTH<=110, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #12695, #12707, #12708, #12709, #12803, #12906, #13006, #13040, #13117, #13118, #13144, #13215, #13216, #13217, #13218, #13219 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=MATERIAL, soglia 0 | #13238 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=70, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #12690, #12984, #13278 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12704 `MATERIAL <- (ERECTED<=15, LENGTH<=20, LOCATION<=2, TYPE<=5) [RHS<=0]` | #12691, #12693, #12694, #12865, #12962 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #12940 `MATERIAL <- (ID<=1, LENGTH<=150, LOCATION<=4, TYPE<=5) [RHS<=0]` | #12696, #13014, #13031, #13101, #13260, #13402 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #12721 `MATERIAL <- (LENGTH<=40, LOCATION<=13, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #12697, #12719, #12737, #12739, #12744, #12745, #12750, #12751, #12817, #12842, #12843, #12947, #12948, #12949, #12968, #12969, #12970, #12975, #12993, #12994, #12995, #13010, #13017, #13045, #13046, #13082, #13083, #13084, #13103, #13104, #13105, #13106, #13107, #13225, #13226, #13227, #13245, #13246, #13247, #13248, #13249, #13251, #13284, #13349, #13386, #13482 | condizione ridondante × 44; sbilanciata × 2 |
| RHS=MATERIAL, soglia 0 | #12698 `MATERIAL <- (ID<=1, LANES<=1.5, LENGTH<=150, REL-L<=0, TYPE<=3) [RHS<=0]` | #12785 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12700 `MATERIAL <- (ERECTED<=6, LANES<=1.5, LENGTH<=150, RIVER<=11, SPAN<=5) [RHS<=0]` | #12746, #12756, #12782, #13381 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12703 `MATERIAL <- (ERECTED<=3, LENGTH<=150, LOCATION<=7, TYPE<=7) [RHS<=0]` | #12802, #12860, #12937, #12939, #13198, #13199, #13200, #13201, #13450 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #12706 `MATERIAL <- (ERECTED<=13, LENGTH<=150, LOCATION<=6, TYPE<=5) [RHS<=0]` | #12945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12713 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #13140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12897 `MATERIAL <- (ERECTED<=3, ID<=1, LENGTH<=30, REL-L<=15) [RHS<=0]` | #12714, #12813, #12932, #13098, #13177, #13194, #13255, #13396 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 0 | #12715 `MATERIAL <- (ERECTED<=6, ID<=1, LENGTH<=150, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #13398, #13425 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12819 `MATERIAL <- (ERECTED<=3, LENGTH<=80, LOCATION<=7) [RHS<=0]` | #12716, #12820, #12934, #13385, #13399, #13401 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13454 `MATERIAL <- (ID<=1, LENGTH<=110, REL-L<=0, TYPE<=3) [RHS<=0]` | #12723, #12724, #12964, #13222, #13223, #13393 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #12730 `MATERIAL <- (LENGTH<=40, LOCATION<=2, SPAN<=5, TYPE<=4) [RHS<=0]` | #12725, #12726, #12732, #12733, #12734, #12764, #12874, #12877, #12981, #13054, #13067, #13137, #13309, #13340, #13430 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #12884 `MATERIAL <- (LENGTH<=0, LOCATION<=0, REL-L<=1) [RHS<=0]` | #12728, #12729, #12871, #13025, #13026, #13069, #13135, #13288, #13308, #13315, #13322, #13324, #13326 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12887 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=150, LOCATION<=0) [RHS<=0]` | #12735, #12834, #12951, #12966, #13007, #13009, #13078, #13290, #13300, #13400, #13424 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #12740 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=0]` | #12827, #13373, #13465 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12741 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #13355 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12781 `MATERIAL <- (ERECTED<=12, LANES<=0.9, LENGTH<=150, REL-L<=1, SPAN<=5) [RHS<=0]` | #12748, #12749, #12784, #12807, #12869 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13206 `MATERIAL <- (LENGTH<=40, LOCATION<=2, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #12752, #12753, #12972, #13109, #13110, #13111, #13252 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #12875 `MATERIAL <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6, SPAN<=3, TYPE<=7) [RHS<=0]` | #12754, #12857, #12876, #12917, #12978, #13100, #13405 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #13230 `MATERIAL <- (CLEAR-G<=15, LENGTH<=80, LOCATION<=1, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #12757 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13478 `MATERIAL <- (LENGTH<=20, REL-L<=15, SPAN<=3, TYPE<=3) [RHS<=0]` | #12758, #13049, #13056, #13229, #13337, #13342 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #12762 `MATERIAL <- (CLEAR-G<=15, LENGTH<=80, LOCATION<=7, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #12766, #12789 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13139 `MATERIAL <- (ERECTED<=3, LENGTH<=30, RIVER<=11) [RHS<=0]` | #12767, #12944, #13275, #13328, #13384 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12768 `MATERIAL <- (ERECTED<=6, LANES<=0.9, LENGTH<=150, REL-L<=15) [RHS<=0]` | #13452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12769 `MATERIAL <- (ERECTED<=7, LANES<=0.9, LENGTH<=20, REL-L<=15) [RHS<=0]` | #13071 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12946 `MATERIAL <- (ERECTED<=15, LANES<=1.5, LENGTH<=150, TYPE<=3) [RHS<=0]` | #12770, #12847, #12849, #12900, #12901, #13013, #13159, #13204, #13234 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=MATERIAL, soglia 0 | #12771 `MATERIAL <- (ERECTED<=3, LANES<=1.5, LENGTH<=150, REL-L<=0) [RHS<=0]` | #13469 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13330 `MATERIAL <- (ERECTED<=0, LENGTH<=150, TYPE<=5) [RHS<=0]` | #12772, #12931, #13331 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12773 `MATERIAL <- (ERECTED<=6, ID<=1, LOCATION<=0) [RHS<=0]` | #12787, #13005, #13020, #13148, #13165, #13166, #13193, #13318, #13319, #13368, #13420, #13421, #13435, #13436 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #12776 `MATERIAL <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=20, RIVER<=11, SPAN<=5) [RHS<=0]` | #12812, #13041, #13042 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12777 `MATERIAL <- (LANES<=1.5, LENGTH<=150, REL-L<=15, SPAN<=5, TYPE<=3) [RHS<=0]` | #12790 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12941 `MATERIAL <- (ERECTED<=6, LANES<=0.9, LENGTH<=150, TYPE<=7) [RHS<=0]` | #12778, #12808, #13357 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #12779 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=20, REL-L<=15, SPAN<=5) [RHS<=0]` | #13353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12930 `MATERIAL <- (ERECTED<=5, LENGTH<=30, REL-L<=15, SPAN<=5) [RHS<=0]` | #12783, #12839, #13123, #13254, #13261 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=MATERIAL, soglia 0 | #12863 `MATERIAL <- (ERECTED<=15, LANES<=0.9, LENGTH<=20, LOCATION<=15) [RHS<=0]` | #12796, #13350, #13440 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #12799 `MATERIAL <- (ID<=1, LENGTH<=110, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=0]` | #12798, #12835, #12836, #12850, #12851, #12853, #13023, #13095, #13096, #13097, #13157, #13191, #13239, #13240, #13244, #13299, #13311, #13427, #13444, #13446 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #13043 `MATERIAL <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=80, LOCATION<=1, SPAN<=5) [RHS<=0]` | #12811 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12821 `MATERIAL <- (ERECTED<=6, LENGTH<=0, LOCATION<=15) [RHS<=0]` | #13062, #13138, #13327 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #12873 `MATERIAL <- (LENGTH<=40, LOCATION<=15, PURPOSE<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #12828, #12829, #12919, #12954, #12955, #13077, #13136, #13302, #13303, #13305, #13335, #13336, #13343, #13344, #13345, #13347, #13372, #13374, #13407, #13418, #13419, #13467 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=MATERIAL, soglia 0 | #12832 `MATERIAL <- (ERECTED<=13, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #13361 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12833 `MATERIAL <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=0]` | #12890, #13112, #13351 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #12928 `MATERIAL <- (ERECTED<=6, LENGTH<=20, REL-L<=15, SPAN<=5) [RHS<=0]` | #12841, #12899, #13081, #13253, #13262, #13291, #13464 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #13048 `MATERIAL <- (LENGTH<=50, LOCATION<=15, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #12846, #13051, #13053, #13057, #13066, #13070, #13142, #13280, #13282, #13339 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #12867 `MATERIAL <- (ERECTED<=7, ID<=1, LANES<=0.9, LENGTH<=20, REL-L<=15) [RHS<=0]` | #13449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12879 `MATERIAL <- (CLEAR-G<=15, ID<=1, LANES<=0.9, LENGTH<=20, TYPE<=7) [RHS<=0]` | #13004, #13359, #13360, #13362, #13363 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13415 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=130, TYPE<=5) [RHS<=0]` | #12880, #13170 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #13181 `MATERIAL <- (ERECTED<=15, LENGTH<=70, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #12882, #12888, #12889, #12958, #12959, #12961, #12967, #13125, #13128, #13145, #13272, #13392 | condizione ridondante × 12 |
| RHS=MATERIAL, soglia 0 | #12987 `MATERIAL <- (ERECTED<=2, LANES<=1.5, LENGTH<=80) [RHS<=0]` | #12892, #12893, #12894, #12929, #13371, #13473 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #12927 `MATERIAL <- (LENGTH<=20, PURPOSE<=6, SPAN<=3, TYPE<=3) [RHS<=0]` | #12918, #12979, #13341, #13406 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #12920 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #13064, #13150 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13333 `MATERIAL <- (ERECTED<=15, LENGTH<=20, TYPE<=3) [RHS<=0]` | #12922, #13000, #13089 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #12924 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, PURPOSE<=6, RIVER<=11, TYPE<=4) [RHS<=0]` | #13387 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12943 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=150, TYPE<=5) [RHS<=0]` | #13232, #13233 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #12953 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=7, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #13237 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13002 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=4, TYPE<=5) [RHS<=0]` | #12973, #12974, #13003, #13422 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13441 `MATERIAL <- (ERECTED<=15, LANES<=1.5, LENGTH<=150, LOCATION<=3, PURPOSE<=6) [RHS<=0]` | #12976 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12983 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=80, PURPOSE<=7, REL-L<=0, TYPE<=7) [RHS<=0]` | #13076 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12986 `MATERIAL <- (ERECTED<=1, LANES<=1.5, LENGTH<=150) [RHS<=0]` | #13378 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12989 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=7, RIVER<=11, SPAN<=5) [RHS<=0]` | #13228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13316 `MATERIAL <- (ID<=1, LANES<=0.9, LENGTH<=80, REL-L<=0, RIVER<=11) [RHS<=0]` | #12991, #13080, #13133, #13214, #13394 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12992 `MATERIAL <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=30, REL-L<=15) [RHS<=0]` | #13442 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12996 `MATERIAL <- (CLEAR-G<=15, LENGTH<=80, LOCATION<=13, PURPOSE<=6, REL-L<=1, TYPE<=6) [RHS<=0]` | #12998, #13388 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #13332 `MATERIAL <- (ERECTED<=5, LENGTH<=30, TYPE<=5) [RHS<=0]` | #13001, #13116, #13119, #13126, #13129, #13179, #13180, #13182, #13236 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 0 | #13011 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=7, SPAN<=5, TYPE<=7) [RHS<=0]` | #13455 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13183 `MATERIAL <- (ERECTED<=13, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #13012, #13039, #13113, #13130 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #13029 `MATERIAL <- (ERECTED<=0, LOCATION<=15, PURPOSE<=6) [RHS<=0]` | #13134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13035 `MATERIAL <- (ERECTED<=11, LENGTH<=70, PURPOSE<=7, REL-L<=0, RIVER<=11) [RHS<=0]` | #13036, #13167, #13266 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #13267 `MATERIAL <- (CLEAR-G<=15, ID<=1, LANES<=0.9, LENGTH<=80, LOCATION<=3) [RHS<=0]` | #13037, #13038, #13433 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13060 `MATERIAL <- (ERECTED<=3, LENGTH<=10, REL-L<=15) [RHS<=0]` | #13160, #13276 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #13061 `MATERIAL <- (ERECTED<=3, LENGTH<=110, REL-L<=0) [RHS<=0]` | #13264, #13306 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #13479 `MATERIAL <- (ID<=1, LENGTH<=120, LOCATION<=0) [RHS<=0]` | #13072, #13289, #13365, #13408 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #13124 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #13472, #13475 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #13131 `MATERIAL <- (ERECTED<=12, LENGTH<=150, PURPOSE<=6, RIVER<=11, TYPE<=5) [RHS<=0]` | #13391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13146 `MATERIAL <- (ERECTED<=2, ID<=1, LOCATION<=7, REL-L<=0, SPAN<=3) [RHS<=0]` | #13297 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13162 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=0, TYPE<=5) [RHS<=0]` | #13163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13168 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=80, LOCATION<=3, PURPOSE<=7) [RHS<=0]` | #13468 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13213 `MATERIAL <- (ERECTED<=15, ID<=1, LENGTH<=30, TYPE<=3) [RHS<=0]` | #13172, #13175, #13176, #13195, #13277, #13397, #13426 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13173 `MATERIAL <- (ERECTED<=1, LOCATION<=10, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=0]` | #13431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13188 `MATERIAL <- (ERECTED<=15, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #13298 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13235 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #13456 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13242 `MATERIAL <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=20, REL-L<=15, SPAN<=5) [RHS<=0]` | #13270 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13273 `MATERIAL <- (ERECTED<=0, REL-L<=0, RIVER<=13) [RHS<=0]` | #13481 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13285 `MATERIAL <- (ID<=1, LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=11, TYPE<=5) [RHS<=0]` | #13366, #13376, #13377 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #13480 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, TYPE<=5) [RHS<=0]` | #13354 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13390 `MATERIAL <- (LANES<=1.5, LOCATION<=1, PURPOSE<=6, REL-L<=0, TYPE<=3) [RHS<=0]` | #13380 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13720 `SPAN <- (ERECTED<=1, LENGTH<=150) [RHS<=6]` | #13487, #13530, #13531, #13534, #13546, #13547, #13601, #13602, #13624, #13697, #13708, #13713, #13721 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13514 `SPAN <- (LENGTH<=140, LOCATION<=3, REL-L<=0) [RHS<=6]` | #13488, #13492, #13524, #13572 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #13564 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #13493, #13515, #13569 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #13560 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #13500, #13644 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13613 `SPAN <- (LENGTH<=140, LOCATION<=1) [RHS<=6]` | #13504, #13614, #13670, #13707, #13717 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13714 `SPAN <- (LENGTH<=40, LOCATION<=15, PURPOSE<=6) [RHS<=6]` | #13505, #13559 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13574 `SPAN <- (ERECTED<=1, LOCATION<=5, PURPOSE<=3, REL-L<=0, T-OR-D<=15) [RHS<=6]` | #13507, #13561, #13562, #13671 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #13587 `SPAN <- (ERECTED<=1, LANES<=1.5, LOCATION<=4, T-OR-D<=15) [RHS<=6]` | #13508, #13576, #13577, #13578, #13588, #13658, #13659, #13661, #13674, #13692, #13694 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #13509 `SPAN <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #13529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13511 `SPAN <- (ERECTED<=15, LENGTH<=90, RIVER<=1) [RHS<=6]` | #13543, #13566 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13646 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #13516 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13525 `SPAN <- (ERECTED<=9, LENGTH<=90, TYPE<=5) [RHS<=6]` | #13518, #13526, #13527, #13550, #13551, #13590, #13592, #13642, #13675, #13682, #13724 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13557 `SPAN <- (ID<=1, LENGTH<=150, LOCATION<=15, PURPOSE<=6) [RHS<=6]` | #13687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13715 `SPAN <- (LENGTH<=150, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #13558, #13595 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13567 `SPAN <- (ERECTED<=15, LENGTH<=80, PURPOSE<=6, TYPE<=7) [RHS<=6]` | #13584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13571 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=15) [RHS<=6]` | #13695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13704 `SPAN <- (ERECTED<=9, LENGTH<=90, LOCATION<=15) [RHS<=6]` | #13579, #13591, #13604, #13648, #13676, #13683, #13706 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13596 `SPAN <- (LOCATION<=0, MATERIAL<=4, PURPOSE<=7, T-OR-D<=15, TYPE<=7) [RHS<=6]` | #13640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13610 `SPAN <- (LOCATION<=0, PURPOSE<=5, REL-L<=15, T-OR-D<=15, TYPE<=7) [RHS<=6]` | #13611 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13629 `SPAN <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=15) [RHS<=6]` | #13635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13723 `SPAN <- (ERECTED<=15, LENGTH<=20) [RHS<=6]` | #13643, #13702, #13703 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #13693 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=3, REL-L<=1) [RHS<=6]` | #13657, #13660, #13673, #13701 | condizione ridondante × 4 |
| RHS=SPAN, soglia 0 | #13741 `SPAN <- (ID<=1, LENGTH<=0, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #13735, #13826, #13834, #13837, #13894, #14017, #14159, #14177 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #13964 `SPAN <- (ERECTED<=0, LANES<=0.9, LOCATION<=2) [RHS<=0]` | #13747, #13748, #13771, #13795, #13814, #13858, #13921, #13978, #14021, #14114, #14122, #14181, #14183 | condizione ridondante × 13 |
| RHS=SPAN, soglia 0 | #13763 `SPAN <- (ERECTED<=6, LENGTH<=0, RIVER<=11) [RHS<=0]` | #13766, #13776, #13820, #13821, #13944, #13972, #13993, #14016, #14058, #14072, #14096, #14117, #14162 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #13768 `SPAN <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=0]` | #13810, #13908, #13987, #14098, #14130 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #13896 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=12, T-OR-D<=15) [RHS<=0]` | #14060, #14154 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #14097 `SPAN <- (ERECTED<=7, LANES<=0.9, LENGTH<=0) [RHS<=0]` | #14148, #14161 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14206 `REL-L <- (CLEAR-G<=15, LENGTH<=10, RIVER<=11) [RHS<=2]` | #14226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14439 `REL-L <- (LENGTH<=70, LOCATION<=4, MATERIAL<=4) [RHS<=2]` | #14207, #14335, #14486, #14509 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #14222 `REL-L <- (LENGTH<=40, LOCATION<=15, TYPE<=4) [RHS<=2]` | #14208, #14240, #14285 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14340 `REL-L <- (LENGTH<=110, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #14209, #14210, #14286 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14211 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14212 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14244 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14214 `REL-L <- (ID<=1, LENGTH<=70, RIVER<=11, SPAN<=5) [RHS<=2]` | #14331, #14562, #14563 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #14217 `REL-L <- (ID<=1, LENGTH<=150, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14434 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14218 `REL-L <- (ID<=1, LENGTH<=30, RIVER<=11) [RHS<=2]` | #14555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14219 `REL-L <- (LENGTH<=0, LOCATION<=15, TYPE<=7) [RHS<=2]` | #14352 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14220 `REL-L <- (LENGTH<=30, LOCATION<=15, TYPE<=5) [RHS<=2]` | #14280, #14282, #14290, #14330, #14453 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #14221 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #14353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14223 `REL-L <- (LANES<=1.5, LENGTH<=40, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #14306, #14463 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14224 `REL-L <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #14227, #14403, #14419, #14420, #14515 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #14225 `REL-L <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=12) [RHS<=2]` | #14416, #14495 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14467 `REL-L <- (ERECTED<=15, LENGTH<=70, MATERIAL<=4, RIVER<=11) [RHS<=2]` | #14228, #14368, #14369 | sbilanciata × 3 |
| RHS=REL-L, soglia 2 | #14229 `REL-L <- (ERECTED<=7, LENGTH<=70, RIVER<=11) [RHS<=2]` | #14378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14230 `REL-L <- (ERECTED<=15, LENGTH<=0, RIVER<=11) [RHS<=2]` | #14376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14566 `REL-L <- (ERECTED<=0, LENGTH<=70) [RHS<=2]` | #14231, #14296, #14384, #14424, #14567 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14304 `REL-L <- (LENGTH<=30, LOCATION<=12, SPAN<=5, TYPE<=7) [RHS<=2]` | #14232, #14303, #14374 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14238 `REL-L <- (LENGTH<=150, MATERIAL<=4, PURPOSE<=6, TYPE<=4) [RHS<=2]` | #14236, #14239, #14266, #14473 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14339 `REL-L <- (LENGTH<=20, MATERIAL<=2, PURPOSE<=7, T-OR-D<=15) [RHS<=2]` | #14237 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14361 `REL-L <- (LENGTH<=10, MATERIAL<=2, PURPOSE<=7) [RHS<=2]` | #14241, #14349 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14242 `REL-L <- (LENGTH<=20, MATERIAL<=4, PURPOSE<=7, TYPE<=5) [RHS<=2]` | #14427, #14522 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14243 `REL-L <- (ERECTED<=15, LENGTH<=70, PURPOSE<=7, RIVER<=11) [RHS<=2]` | #14328, #14443, #14539 | sbilanciata × 3 |
| RHS=REL-L, soglia 2 | #14534 `REL-L <- (LENGTH<=70, LOCATION<=6, MATERIAL<=4, PURPOSE<=6) [RHS<=2]` | #14245, #14494 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14410 `REL-L <- (LANES<=1.5, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #14247 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14276 `REL-L <- (LENGTH<=10, MATERIAL<=2, SPAN<=5) [RHS<=2]` | #14249, #14250, #14274, #14299, #14423, #14465, #14466, #14544 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14251 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=12, T-OR-D<=15, TYPE<=7) [RHS<=2]` | #14517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14383 `REL-L <- (ERECTED<=15, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #14253, #14269, #14391, #14537 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #14483 `REL-L <- (ERECTED<=14, LOCATION<=11, MATERIAL<=4, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14256 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14258 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=13, MATERIAL<=2, SPAN<=15) [RHS<=2]` | #14406 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14492 `REL-L <- (ERECTED<=15, LENGTH<=70, RIVER<=11, TYPE<=5) [RHS<=2]` | #14259, #14261, #14283, #14469, #14493 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14263 `REL-L <- (LENGTH<=20, PURPOSE<=7, RIVER<=11, T-OR-D<=15, TYPE<=7) [RHS<=2]` | #14529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14264 `REL-L <- (LENGTH<=30, PURPOSE<=7, RIVER<=11, T-OR-D<=15, TYPE<=6) [RHS<=2]` | #14504, #14528, #14530 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14307 `REL-L <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #14265, #14480 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14268 `REL-L <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #14305, #14312, #14323, #14408, #14531 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #14270 `REL-L <- (ERECTED<=13, ID<=1, LANES<=1.5, LENGTH<=150, LOCATION<=13) [RHS<=2]` | #14389, #14512 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14365 `REL-L <- (ERECTED<=15, ID<=1, LENGTH<=70, RIVER<=11) [RHS<=2]` | #14271, #14390, #14444, #14456, #14459, #14460, #14523, #14536 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14272 `REL-L <- (ERECTED<=7, ID<=1, RIVER<=11, SPAN<=15, TYPE<=7) [RHS<=2]` | #14356 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14401 `REL-L <- (ERECTED<=15, LANES<=0.9, LENGTH<=60, LOCATION<=15) [RHS<=2]` | #14273, #14472 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14275 `REL-L <- (ERECTED<=4, LENGTH<=150, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14396, #14499 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14278 `REL-L <- (ERECTED<=2, LOCATION<=15, PURPOSE<=6, SPAN<=15) [RHS<=2]` | #14324, #14552 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14288 `REL-L <- (LENGTH<=10, LOCATION<=15, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #14281, #14329, #14452 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #14287 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14289 `REL-L <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14366 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14292 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=11, SPAN<=15) [RHS<=2]` | #14345, #14541 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14533 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=13, SPAN<=15) [RHS<=2]` | #14293 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14295 `REL-L <- (ERECTED<=15, LENGTH<=150, LOCATION<=13, TYPE<=4) [RHS<=2]` | #14527 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14298 `REL-L <- (ERECTED<=0, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14355 `REL-L <- (LENGTH<=20, MATERIAL<=2, SPAN<=5, T-OR-D<=15) [RHS<=2]` | #14302 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14501 `REL-L <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #14308, #14387, #14497 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14429 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14316 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14481 `REL-L <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=20, TYPE<=7) [RHS<=2]` | #14317, #14318, #14559 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14320 `REL-L <- (LANES<=1.5, LENGTH<=70, LOCATION<=13, MATERIAL<=4) [RHS<=2]` | #14319, #14508 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14321 `REL-L <- (CLEAR-G<=15, LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14500 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14524 `REL-L <- (LENGTH<=70, LOCATION<=13, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=2]` | #14322 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14326 `REL-L <- (ERECTED<=0, ID<=1, LOCATION<=15) [RHS<=2]` | #14358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14437 `REL-L <- (LENGTH<=30, LOCATION<=12, MATERIAL<=4) [RHS<=2]` | #14332, #14359 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14333 `REL-L <- (ID<=1, LENGTH<=150, LOCATION<=13, MATERIAL<=4) [RHS<=2]` | #14510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14436 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #14334, #14413 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14430 `REL-L <- (LANES<=1.5, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14337, #14511, #14558 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14338 `REL-L <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, T-OR-D<=15) [RHS<=2]` | #14402 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14418 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=110, LOCATION<=13) [RHS<=2]` | #14347, #14516, #14551 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14560 `REL-L <- (LENGTH<=30, LOCATION<=12, PURPOSE<=6) [RHS<=2]` | #14348, #14449, #14496, #14525 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #14360 `REL-L <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=70, LOCATION<=6) [RHS<=2]` | #14442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14432 `REL-L <- (ERECTED<=15, RIVER<=11, SPAN<=15, TYPE<=4) [RHS<=2]` | #14362 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14363 `REL-L <- (ERECTED<=13, ID<=1, LENGTH<=110, RIVER<=11) [RHS<=2]` | #14440, #14458, #14475 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14379 `REL-L <- (ERECTED<=4, LENGTH<=60, LOCATION<=15) [RHS<=2]` | #14370 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14375 `REL-L <- (ERECTED<=7, LENGTH<=30, LOCATION<=15) [RHS<=2]` | #14400 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14382 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=150, RIVER<=11, SPAN<=5) [RHS<=2]` | #14448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14385 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #14397, #14426 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14392 `REL-L <- (LANES<=1.5, LENGTH<=20, MATERIAL<=2, PURPOSE<=7) [RHS<=2]` | #14428, #14514 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14393 `REL-L <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=20, TYPE<=7) [RHS<=2]` | #14451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14395 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=11, SPAN<=15) [RHS<=2]` | #14550 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14398 `REL-L <- (ID<=1, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #14520 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14399 `REL-L <- (CLEAR-G<=15, LANES<=1.5, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14405 `REL-L <- (LANES<=0.9, LENGTH<=30, RIVER<=11, TYPE<=7) [RHS<=2]` | #14564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14407 `REL-L <- (CLEAR-G<=15, LENGTH<=30, PURPOSE<=6, T-OR-D<=15) [RHS<=2]` | #14412 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14503 `REL-L <- (LENGTH<=60, LOCATION<=15, MATERIAL<=4, SPAN<=5, T-OR-D<=15) [RHS<=2]` | #14414 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14431 `REL-L <- (ERECTED<=11, LENGTH<=70, MATERIAL<=4, PURPOSE<=6) [RHS<=2]` | #14532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14435 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, SPAN<=15) [RHS<=2]` | #14446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14438 `REL-L <- (LENGTH<=10, LOCATION<=15, MATERIAL<=4) [RHS<=2]` | #14478 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14441 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, RIVER<=11) [RHS<=2]` | #14545, #14546 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14445 `REL-L <- (LANES<=1.5, LENGTH<=40, RIVER<=11, SPAN<=5, TYPE<=7) [RHS<=2]` | #14476 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14447 `REL-L <- (LENGTH<=70, LOCATION<=12, MATERIAL<=4, SPAN<=5) [RHS<=2]` | #14502, #14553, #14554 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14457 `REL-L <- (ERECTED<=7, ID<=1, LENGTH<=150, LOCATION<=13) [RHS<=2]` | #14474 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14464 `REL-L <- (ERECTED<=5, LOCATION<=4, MATERIAL<=4, T-OR-D<=15) [RHS<=2]` | #14468 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14498 `REL-L <- (ERECTED<=15, LOCATION<=15, SPAN<=15, TYPE<=4) [RHS<=2]` | #14489 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14506 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=15) [RHS<=2]` | #14548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14507 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=15) [RHS<=2]` | #14549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14604 `REL-L <- (ERECTED<=10, ID<=1, LOCATION<=15, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=1]` | #14568, #15009, #15010, #15055 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #14570 `REL-L <- (LENGTH<=10, LOCATION<=7, MATERIAL<=4, TYPE<=5) [RHS<=1]` | #14571, #14614, #14633, #14689, #14693, #14695, #14771, #14805, #14806, #14807, #14946, #14970, #14971, #15075, #15114 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 1 | #14572 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, T-OR-D<=15, TYPE<=5) [RHS<=1]` | #15022 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14674 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #14573, #14616, #14666, #14667, #14993, #15077 | condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #14575 `REL-L <- (ERECTED<=9, ID<=1, LENGTH<=150, LOCATION<=15, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #15057 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14724 `REL-L <- (ERECTED<=13, LANES<=1.5, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #14576, #14835, #14889, #14941, #14964, #14977, #15014, #15110, #15119 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14641 `REL-L <- (ERECTED<=13, ID<=3, LENGTH<=150, LOCATION<=3, TYPE<=4) [RHS<=1]` | #14577, #14578, #14671, #14732, #14733, #14735, #14772, #14882, #14890, #14942, #14943, #14959, #14978, #14981, #15015, #15017, #15018, #15063, #15065, #15118 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=REL-L, soglia 1 | #14580 `REL-L <- (CLEAR-G<=15, ERECTED<=15, ID<=1, LANES<=1.5, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=1]` | #15139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14581 `REL-L <- (LENGTH<=10, LOCATION<=7, TYPE<=4) [RHS<=1]` | #14584, #14627, #14794, #14865, #14926, #15131, #15133 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14582 `REL-L <- (LENGTH<=0, LOCATION<=15, TYPE<=4) [RHS<=1]` | #14795, #15141 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14583 `REL-L <- (LENGTH<=0, LOCATION<=10, TYPE<=5) [RHS<=1]` | #15132, #15137, #15143 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #14585 `REL-L <- (LENGTH<=150, LOCATION<=0, TYPE<=4) [RHS<=1]` | #15130, #15136 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #14586 `REL-L <- (LENGTH<=10, LOCATION<=5, TYPE<=5) [RHS<=1]` | #14628, #15116, #15134, #15142 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #15149 `REL-L <- (ID<=1, LENGTH<=20, LOCATION<=2) [RHS<=1]` | #14587, #14768, #14919 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #14588 `REL-L <- (ERECTED<=2, ID<=1, LANES<=1.5, LOCATION<=5, MATERIAL<=2, T-OR-D<=15) [RHS<=1]` | #14650, #15148 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #14589 `REL-L <- (ERECTED<=9, ID<=1, LENGTH<=150, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #14605, #14638, #14642, #14748, #14827, #14873, #14899, #14944, #14982 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 1 | #14630 `REL-L <- (ID<=1, LENGTH<=10, SPAN<=5, TYPE<=5) [RHS<=1]` | #14592, #14594, #14598, #14602, #14639, #14656, #14679, #14680, #14727, #14728, #14730, #14800, #14895, #14937, #14940, #15025, #15062 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14593 `REL-L <- (ERECTED<=15, ID<=2, LENGTH<=20, RIVER<=11, TYPE<=5) [RHS<=1]` | #14669, #14672, #14743, #14773, #14774, #14796, #14798, #14837, #14980, #14983, #14984, #15069, #15152, #15153, #15154 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #14699 `REL-L <- (ERECTED<=13, ID<=1, LENGTH<=150, TYPE<=4) [RHS<=1]` | #14595, #14766, #14777, #14967, #15023 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #14596 `REL-L <- (ERECTED<=15, ID<=1, LENGTH<=140, RIVER<=13, TYPE<=4) [RHS<=1]` | #14609, #14631, #14767, #14966, #15024, #15036 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #14603 `REL-L <- (ERECTED<=5, ID<=1, LOCATION<=6, PURPOSE<=6, SPAN<=15, TYPE<=5) [RHS<=1]` | #14607, #14715, #14717, #14718, #14719, #14781, #14782, #14783, #14936, #14939, #14973, #14974, #15011, #15012, #15039, #15041 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 7 |
| RHS=REL-L, soglia 1 | #14610 `REL-L <- (ERECTED<=2, ID<=2, LENGTH<=150, LOCATION<=11, T-OR-D<=15) [RHS<=1]` | #14606, #15056 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #14708 `REL-L <- (ERECTED<=9, LENGTH<=150, LOCATION<=11, TYPE<=4) [RHS<=1]` | #14608, #14640, #14749, #14851, #14893, #14901, #14949, #15046 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14615 `REL-L <- (LENGTH<=0, MATERIAL<=4, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #14649, #14690, #14694, #14947, #15020, #15113 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #14721 `REL-L <- (LANES<=0.9, LENGTH<=40, LOCATION<=3, RIVER<=1, TYPE<=4) [RHS<=1]` | #14617, #14670, #14675, #14722, #14769, #14849, #15151 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14620 `REL-L <- (ERECTED<=15, ID<=1, LOCATION<=3, T-OR-D<=15, TYPE<=4) [RHS<=1]` | #14621, #14622, #14658, #14758, #14760, #14761, #14786, #14790, #14791, #14812, #14813, #14819, #14838, #14868, #14907, #14910, #15082, #15086, #15089, #15092, #15093 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=REL-L, soglia 1 | #15072 `REL-L <- (ERECTED<=5, LOCATION<=1, TYPE<=5) [RHS<=1]` | #14623, #14647, #14686, #14687, #14753, #14921, #14992, #15006, #15090 | condizione ridondante × 9 |
| RHS=REL-L, soglia 1 | #14624 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=2, T-OR-D<=15, TYPE<=5) [RHS<=1]` | #14809, #14855 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #14629 `REL-L <- (CLEAR-G<=15, LENGTH<=20, LOCATION<=6, TYPE<=5) [RHS<=1]` | #14793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14691 `REL-L <- (LENGTH<=130, LOCATION<=0, PURPOSE<=7, TYPE<=5) [RHS<=1]` | #14632, #14692 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14653 `REL-L <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #14654, #14655, #14676, #14677, #14814, #14815, #15102 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=REL-L, soglia 1 | #14927 `REL-L <- (ERECTED<=0, LENGTH<=70, T-OR-D<=15) [RHS<=1]` | #14660, #14765, #14817, #14840, #14920, #14994, #15079, #15080, #15146 | condizione ridondante × 9 |
| RHS=REL-L, soglia 1 | #14845 `REL-L <- (ERECTED<=3, LANES<=1.5, LOCATION<=1) [RHS<=1]` | #14664, #14665, #14681, #15000, #15028 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #14846 `REL-L <- (ERECTED<=0, LANES<=1.5, LOCATION<=2) [RHS<=1]` | #14682, #14999, #15031 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #15027 `REL-L <- (ERECTED<=1, ID<=1, LANES<=1.5, LOCATION<=12, T-OR-D<=15) [RHS<=1]` | #14704 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14866 `REL-L <- (LANES<=1.5, LENGTH<=10, RIVER<=11, TYPE<=5) [RHS<=1]` | #14720, #15156, #15157, #15159 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=REL-L, soglia 1 | #14726 `REL-L <- (LENGTH<=10, LOCATION<=15, SPAN<=5, TYPE<=4) [RHS<=1]` | #14723, #14751, #14843, #14879, #14880, #14928, #14929, #14930, #14931, #14934, #14952, #15061, #15070, #15105, #15106, #15107 | condizione ridondante × 16 |
| RHS=REL-L, soglia 1 | #14729 `REL-L <- (LENGTH<=130, LOCATION<=0, SPAN<=5, TYPE<=5) [RHS<=1]` | #14731 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #15030 `REL-L <- (ERECTED<=7, ID<=1, LANES<=1.5, LOCATION<=1, T-OR-D<=15) [RHS<=1]` | #14737, #15068 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #15029 `REL-L <- (ERECTED<=6, ID<=1, LANES<=1.5, LOCATION<=2, T-OR-D<=15) [RHS<=1]` | #14738 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #15042 `REL-L <- (ERECTED<=2, LENGTH<=150, LOCATION<=11, RIVER<=13, T-OR-D<=15) [RHS<=1]` | #14750, #14797, #14869, #14923 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #14770 `REL-L <- (ID<=1, LENGTH<=150, PURPOSE<=6, RIVER<=13, TYPE<=4) [RHS<=1]` | #14759, #14902, #14945 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #15097 `REL-L <- (ERECTED<=11, LOCATION<=0) [RHS<=1]` | #14762, #14778, #14998, #15074 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #15098 `REL-L <- (ERECTED<=0, LOCATION<=1) [RHS<=1]` | #14763, #14779, #14803, #14875, #15004, #15112, #15144 | condizione ridondante × 7 |
| RHS=REL-L, soglia 1 | #14784 `REL-L <- (ERECTED<=5, ID<=1, LANES<=1.5, LOCATION<=15, PURPOSE<=5, T-OR-D<=15, TYPE<=5) [RHS<=1]` | #14785 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #15081 `REL-L <- (ERECTED<=15, ID<=1, LOCATION<=3, SPAN<=15, TYPE<=4) [RHS<=1]` | #14787, #14811, #14839, #14871, #14904, #15021, #15083 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #15085 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=8, SPAN<=5, TYPE<=5) [RHS<=1]` | #14788, #14801 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #15087 `REL-L <- (ERECTED<=1, ID<=1, LOCATION<=13, SPAN<=5, TYPE<=5) [RHS<=1]` | #14789, #14870 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #14792 `REL-L <- (ID<=1, LENGTH<=0, TYPE<=5) [RHS<=1]` | #14925, #14953, #15078 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #14808 `REL-L <- (LENGTH<=150, LOCATION<=2, MATERIAL<=4, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #14804, #14841, #15019 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14821 `REL-L <- (ERECTED<=15, LENGTH<=150, LOCATION<=0) [RHS<=1]` | #14824, #14932, #15005, #15115, #15135 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #14854 `REL-L <- (ERECTED<=5, ID<=1, LANES<=1.5, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=1]` | #14856, #14905 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14860 `REL-L <- (LANES<=1.5, LENGTH<=10, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=1]` | #15117 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14917 `REL-L <- (LANES<=1.5, LENGTH<=150, LOCATION<=0, SPAN<=5) [RHS<=1]` | #14861, #14986, #15126, #15127, #15129 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #14867 `REL-L <- (ERECTED<=0, ID<=1, RIVER<=13, TYPE<=5) [RHS<=1]` | #15008 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #15088 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=15, SPAN<=5, TYPE<=4) [RHS<=1]` | #14872, #15140 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #14877 `REL-L <- (LENGTH<=0, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=1]` | #14996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14897 `REL-L <- (ERECTED<=15, ID<=1, LENGTH<=40, LOCATION<=15, RIVER<=13, TYPE<=5) [RHS<=1]` | #15054 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14906 `REL-L <- (ERECTED<=15, ID<=1, LANES<=1.5, LOCATION<=15, SPAN<=5, TYPE<=4) [RHS<=1]` | #15125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14991 `REL-L <- (ERECTED<=6, ID<=1, LANES<=1.5, LOCATION<=2, SPAN<=5) [RHS<=1]` | #14909, #14911, #15091 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14954 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=1]` | #15095 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14955 `REL-L <- (ID<=1, LENGTH<=150, LOCATION<=6, TYPE<=4) [RHS<=1]` | #15096 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14976 `REL-L <- (ERECTED<=15, LANES<=1.5, LOCATION<=1, SPAN<=15, TYPE<=4) [RHS<=1]` | #15007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #15073 `REL-L <- (ERECTED<=11, LOCATION<=1, TYPE<=4) [RHS<=1]` | #14997, #15060, #15103 | condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #15785 `REL-L <- (ERECTED<=15, LOCATION<=0, SPAN<=5) [RHS<=0]` | #15162, #15169, #15171, #15187, #15191, #15195, #15200, #15220, #15227, #15228, #15229, #15317, #15318, #15319, #15322, #15327, #15328, #15329, #15340, #15342, #15349, #15425, #15432, #15434, #15436, #15437, #15469, #15470, #15471, #15506, #15551, #15557, #15563, #15565, #15567, #15681, #15696, #15720, #15731, #15732, #15733, #15773, #15781, #15808, #15825, #15839, #15845, #15855, #15856, #15870, #15871, #15872, #15899, #15901, #15932, #15933, #15934, #15959, #15960, #15967, #15974, #15976, #15977, #15998, #15999, #16006, #16026, #16049, #16091, #16118, #16139, #16141, #16148, #16153, #16184, #16193 | condizione ridondante × 74; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #15165 `REL-L <- (ID<=1, LANES<=1.5, LOCATION<=0, MATERIAL<=4) [RHS<=0]` | #15166, #15378, #15930, #16190 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #15597 `REL-L <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=3, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #15168, #15598 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #16194 `REL-L <- (ID<=1, LENGTH<=120, LOCATION<=0) [RHS<=0]` | #15170, #15186, #15357, #15495, #15566, #15568, #15807 | condizione ridondante × 7 |
| RHS=REL-L, soglia 0 | #15172 `REL-L <- (LENGTH<=150, LOCATION<=0, TYPE<=3) [RHS<=0]` | #15345, #15526, #15805, #16203 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15173 `REL-L <- (LENGTH<=20, LOCATION<=1, TYPE<=4) [RHS<=0]` | #15174, #15175, #15247, #15289, #15293, #15375, #15419, #15450, #15451, #15532, #15535, #15536, #15602, #15701, #15706, #15779, #15780, #15842, #15848, #15876, #15877, #15878, #15879, #15990, #16147, #16180 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #15176 `REL-L <- (ERECTED<=7, ID<=1, LANES<=1.5, LOCATION<=2, MATERIAL<=2, T-OR-D<=15) [RHS<=0]` | #15180, #15238, #15239, #15461, #15462, #15464, #15485, #15486, #15613, #15615, #15747, #15748, #15750, #15971, #15972, #15973 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=REL-L, soglia 0 | #15352 `REL-L <- (ERECTED<=15, ID<=1, LOCATION<=0) [RHS<=0]` | #15181, #15343, #15439, #15687, #15841, #15886, #16168, #16191 | condizione ridondante × 8 |
| RHS=REL-L, soglia 0 | #15286 `REL-L <- (ERECTED<=3, LENGTH<=130, LOCATION<=9, TYPE<=5) [RHS<=0]` | #15182, #15221, #15224, #15236, #15307, #15308, #15380, #15454, #15508, #15518, #15519, #15554, #15559, #15640, #15690, #15691, #15838, #15880, #16062, #16112 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #15291 `REL-L <- (ERECTED<=13, LENGTH<=20, LOCATION<=15, TYPE<=5) [RHS<=0]` | #15185, #15215, #15231, #15253, #15255, #15259, #15262, #15274, #15302, #15338, #15412, #15498, #15500, #15504, #15520, #15521, #15541, #15575, #15579, #15586, #15601, #15604, #15607, #15610, #15624, #15625, #15638, #15641, #15644, #15673, #15683, #15686, #15734, #15736, #15738, #15744, #15759, #15764, #15765, #15767, #15768, #15770, #15772, #15813, #15814, #15851, #15852, #15853, #15858, #15865, #15866, #15868, #15894, #15895, #15947, #15948, #15950, #15951, #16038, #16058, #16066, #16090, #16172, #16199, #16200, #16201 | condizione ridondante × 63; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #15315 `REL-L <- (LENGTH<=10, LOCATION<=15, SPAN<=3, TYPE<=4) [RHS<=0]` | #15192, #15252, #15254, #15257, #15260, #15273, #15276, #15301, #15313, #15316, #15320, #15321, #15323, #15326, #15330, #15392, #15435, #15467, #15468, #15472, #15473, #15474, #15475, #15489, #15499, #15502, #15537, #15542, #15545, #15574, #15576, #15577, #15582, #15583, #15630, #15642, #15730, #15739, #15741, #15824, #15859, #15900, #15940, #15941, #16027, #16057, #16059, #16060, #16065, #16068, #16080, #16081, #16115, #16116, #16117, #16119, #16120, #16122, #16127, #16171, #16173, #16183 | condizione ridondante × 56; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=REL-L, soglia 0 | #15564 `REL-L <- (ID<=1, LENGTH<=130, LOCATION<=3, TYPE<=4) [RHS<=0]` | #15208, #15718, #15864, #16021 | condizione ridondante × 4 |
| RHS=REL-L, soglia 0 | #15891 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=130, LOCATION<=6, TYPE<=4) [RHS<=0]` | #15218, #15619 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #15653 `REL-L <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=60, LOCATION<=3, TYPE<=5) [RHS<=0]` | #15219, #15267, #15268, #15359, #15361, #15362, #15654 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15240 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #15524, #15590 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #15416 `REL-L <- (ERECTED<=15, LENGTH<=0, LOCATION<=2) [RHS<=0]` | #15265, #15266, #15374, #15396, #15916, #16031, #16098, #16163 | condizione ridondante × 8 |
| RHS=REL-L, soglia 0 | #15294 `REL-L <- (ERECTED<=15, LENGTH<=20, LOCATION<=7, TYPE<=5) [RHS<=0]` | #15303, #15344, #15360, #15368, #15369, #15408, #15409, #15411, #15449, #15488, #15491, #15533, #15599, #15606, #15648, #15672, #15801, #15802, #15812, #15867, #15926, #15946, #15983, #15986, #16007, #16025, #16092, #16095, #16105, #16151, #16206 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 0 | #15314 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=10, RIVER<=11, TYPE<=5) [RHS<=0]` | #15363, #15651, #15655 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #16056 `REL-L <- (ERECTED<=0, LENGTH<=30, T-OR-D<=15) [RHS<=0]` | #15355, #15466, #15497, #15527, #15538, #15616, #15617, #15618, #15717, #15783, #15784, #15829, #15961, #15969, #15970, #16048, #16142, #16161, #16189, #16197 | condizione ridondante × 20 |
| RHS=REL-L, soglia 0 | #15356 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=2, MATERIAL<=4) [RHS<=0]` | #15424 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #15373 `REL-L <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=10, LOCATION<=2) [RHS<=0]` | #15394 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15417 `REL-L <- (ERECTED<=7, LENGTH<=70, LOCATION<=1) [RHS<=0]` | #15376, #15397, #15418, #16097, #16100, #16162 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15410 `REL-L <- (ERECTED<=14, LANES<=1.5, LENGTH<=150, LOCATION<=3, TYPE<=4) [RHS<=0]` | #15487, #15490, #15628, #15729, #15981 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15569 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=3, TYPE<=5) [RHS<=0]` | #15426, #15719, #15796, #16022 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15438 `REL-L <- (ERECTED<=11, LANES<=0.9, LOCATION<=0) [RHS<=0]` | #15482, #15665, #15699, #15885, #16102, #16187 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #15883 `REL-L <- (ERECTED<=2, LENGTH<=150, LOCATION<=9, SPAN<=5, T-OR-D<=15) [RHS<=0]` | #15507, #15509, #15562, #15689, #15837, #15931, #16004, #16061, #16063, #16067, #16124 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #15632 `REL-L <- (CLEAR-G<=15, LENGTH<=10, LOCATION<=15, SPAN<=5, TYPE<=5) [RHS<=0]` | #15581, #15629, #15692, #15760, #15857 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15596 `REL-L <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=2, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #16198 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #15633 `REL-L <- (CLEAR-G<=15, LENGTH<=20, LOCATION<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #15735, #15740, #15763, #15907 | condizione ridondante × 4 |
| RHS=REL-L, soglia 0 | #15684 `REL-L <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #15927, #15958, #15982, #16000, #16005, #16023, #16055, #16094, #16103, #16128, #16135, #16137, #16192, #16196, #16210 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 0 | #15697 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=10, LOCATION<=2, SPAN<=5) [RHS<=0]` | #15957 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #16202 `REL-L <- (LANES<=1.5, LENGTH<=20, LOCATION<=4, TYPE<=4) [RHS<=0]` | #15703, #15705, #15707, #15708, #15821, #15854, #15863, #15911, #15912, #15913, #15914, #16010, #16040, #16093, #16101, #16106, #16134, #16136, #16154, #16195, #16204, #16205 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #15833 `REL-L <- (CLEAR-G<=15, LENGTH<=20, LOCATION<=1, TYPE<=5) [RHS<=0]` | #15704, #15938, #16114, #16167 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15789 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #15790 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15832 `REL-L <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=0, TYPE<=4) [RHS<=0]` | #15834 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15860 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=10, RIVER<=11, TYPE<=5) [RHS<=0]` | #15892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #16207 `REL-L <- (LANES<=0.9, LENGTH<=40, LOCATION<=1, TYPE<=5) [RHS<=0]` | #15917, #16009, #16156 | condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #15997 `REL-L <- (LANES<=1.5, LENGTH<=0, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #16133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #16165 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=60, LOCATION<=3, SPAN<=5, TYPE<=5) [RHS<=0]` | #16166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #16230 `TYPE <- (ERECTED<=6, RIVER<=1) [RHS<=8]` | #16212 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #16215 `TYPE <- (T-OR-D<=15) [RHS<=8]` | #16218, #16231 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #16226 `TYPE <- (CLEAR-G<=15, ID<=1, LOCATION<=2) [RHS<=8]` | #16223 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16515 `TYPE <- (LANES<=1.5, LOCATION<=0, MATERIAL<=2) [RHS<=7]` | #16233, #16348, #16372, #16532 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #16568 `TYPE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #16283, #16305, #16620 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16687 `TYPE <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=7]` | #16345, #16485, #16525, #16641 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #16436 `TYPE <- (CLEAR-G<=15, ERECTED<=12, LENGTH<=100, LOCATION<=11) [RHS<=7]` | #16426, #16496, #16521, #16542, #16543, #16550, #16604, #16716, #16731, #16732, #16734 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 6 | #16778 `TYPE <- (ID<=2, LANES<=1.5, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #17016, #17364 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #16891 `TYPE <- (ERECTED<=0, LANES<=1.5, REL-L<=0) [RHS<=6]` | #16812, #16973, #17179, #17265, #17315, #17322, #17323, #17347, #17348, #17415, #17523 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #17145 `TYPE <- (ERECTED<=1, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #16813, #16859, #16965, #17140, #17294, #17404 | condizione ridondante × 6 |
| RHS=TYPE, soglia 6 | #17394 `TYPE <- (ERECTED<=15, LANES<=0.9, LENGTH<=100, LOCATION<=15, RIVER<=13, T-OR-D<=15) [RHS<=6]` | #16870, #17511, #17517, #17518 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 5 | #17692 `TYPE <- (CLEAR-G<=15, ID<=2, LANES<=1.5, LOCATION<=0, MATERIAL<=2) [RHS<=5]` | #17784 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #18366 `TYPE <- (CLEAR-G<=15, ID<=2, LANES<=0.9, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #18707 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 12020 | `MATERIAL <- (LANES<=1.5) [RHS<=5]` | 508 |
| 12028 | `MATERIAL <- (SPAN<=15) [RHS<=5]` | 711 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 53.33%; il minimo è 53.33%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18844 a 13227 regole riduce il termine quadratico di circa **2.0 volte** ((18844/13227)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 11748 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_56_5/soglia_15/rfd_potate_bridges_56_5_soglia_15.csv`
