# Potatura semantica delle RFD — bridges_70_2, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_bridges.csv`
- Dataset: `bridges_70_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18844 |
| RFD dopo il pruning | 15010 |
| RFD rimosse | 3834 |
| Riduzione | 20.3% |
| Gruppi (RHS, soglia RHS) | 61 |
| Cluster totali | 15010 |
| Cluster con più di una RFD | 743 |
| Cluster da una sola RFD | 14267 |
| RFD con donor set vuoto (non fuse) | 13971 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.58x |

## Lettura del risultato

La riduzione è 20.3% (3834 regole su 18844). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 743 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 4 regole; rappresentante scelta: #6799 `PURPOSE <- (ERECTED<=14, LOCATION<=15, MATERIAL<=2, SPAN<=15) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6703 | `PURPOSE <- (CLEAR-G<=15, ERECTED<=14, LOCATION<=15, MATERIAL<=2, SPAN<=15) [RHS<=7]` | 5 | 33 | 0.1935 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 6799 | `PURPOSE <- (ERECTED<=14, LOCATION<=15, MATERIAL<=2, SPAN<=15) [RHS<=7]` | 4 | 38 | 0.1667 | 0.0000 | **rappresentante** |

La regola #6703 ha 5 attributi LHS contro 4 di #6799, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=LOCATION, soglia RHS=7. Cluster di 39 regole; rappresentante scelta: #4542 `LOCATION <- (LANES<=1.5, LENGTH<=50, MATERIAL<=4, REL-L<=0, TYPE<=5) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4471 | `LOCATION <- (ID<=2, LENGTH<=80, REL-L<=0, RIVER<=11, TYPE<=5) [RHS<=7]` | 5 | 5 | 4.4000 | 0.0000 | sbilanciata (somma distanze 4.4000 contro 1.6000) |
| 4542 | `LOCATION <- (LANES<=1.5, LENGTH<=50, MATERIAL<=4, REL-L<=0, TYPE<=5) [RHS<=7]` | 5 | 4 | 1.6000 | 0.0000 | **rappresentante** |
| 4543 | `LOCATION <- (LANES<=1.5, LENGTH<=70, MATERIAL<=4, REL-L<=0, TYPE<=4) [RHS<=7]` | 5 | 4 | 1.6000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 4690 | `LOCATION <- (LANES<=1.5, LENGTH<=110, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=7]` | 5 | 6 | 7.5667 | 0.2000 | sbilanciata (somma distanze 7.5667 contro 1.6000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #4542 ha la somma di distanze minima (1.6000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #4690 (7.5667). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 15 | #3531 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, ID<=1, LENGTH<=120, REL-L<=0) [RHS<=15]` | #3403, #3423, #3490, #3505, #3520 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 15 | #3405 `LOCATION <- (ERECTED<=5, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=15]` | #3432 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3408 `LOCATION <- (ERECTED<=12, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=5) [RHS<=15]` | #3409, #3473 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3483 `LOCATION <- (LENGTH<=80, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=15]` | #3410, #3412, #3444, #3484, #3539, #3540 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 15 | #3411 `LOCATION <- (LENGTH<=40, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=15]` | #3443 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3413 `LOCATION <- (ERECTED<=7, ID<=2, LENGTH<=150, REL-L<=1, RIVER<=1, TYPE<=7) [RHS<=15]` | #3543 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3462 `LOCATION <- (ERECTED<=12, ID<=1, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=15]` | #3414, #3415, #3465, #3493 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 15 | #3417 `LOCATION <- (ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=15]` | #3521 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3419 `LOCATION <- (ID<=1, LANES<=1.5, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=15) [RHS<=15]` | #3433 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3477 `LOCATION <- (LANES<=1.5, LENGTH<=110, PURPOSE<=6, RIVER<=1) [RHS<=15]` | #3420, #3486, #3512, #3525 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 15 | #3487 `LOCATION <- (ERECTED<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=15]` | #3424, #3425 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3427 `LOCATION <- (ID<=1, LANES<=1.5, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=15) [RHS<=15]` | #3497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3491 `LOCATION <- (ID<=1, LENGTH<=90, RIVER<=1, TYPE<=6) [RHS<=15]` | #3428 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3451 `LOCATION <- (LENGTH<=90, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=15]` | #3429, #3430, #3434, #3435, #3470, #3471 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 15 | #3481 `LOCATION <- (ERECTED<=5, ID<=1, RIVER<=1, TYPE<=6) [RHS<=15]` | #3431, #3448 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3438 `LOCATION <- (ERECTED<=15, LENGTH<=100, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=15]` | #3478, #3482, #3514, #3535 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3440 `LOCATION <- (ID<=2, LENGTH<=80, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=15]` | #3501 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3441 `LOCATION <- (ID<=1, LENGTH<=110, REL-L<=0, RIVER<=1, TYPE<=6) [RHS<=15]` | #3507, #3544 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3442 `LOCATION <- (ID<=2, LENGTH<=100, REL-L<=1, RIVER<=11, TYPE<=4) [RHS<=15]` | #3453, #3523 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3519 `LOCATION <- (LENGTH<=80, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=15]` | #3452, #3454, #3508, #3518 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=LOCATION, soglia 15 | #3457 `LOCATION <- (ID<=1, LENGTH<=90, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=15]` | #3472 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3458 `LOCATION <- (LENGTH<=20, RIVER<=11, SPAN<=5, T-OR-D<=15) [RHS<=15]` | #3499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3460 `LOCATION <- (LENGTH<=30, RIVER<=1, TYPE<=6) [RHS<=15]` | #3479, #3532 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3461 `LOCATION <- (ERECTED<=15, ID<=1, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=15]` | #3463 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3466 `LOCATION <- (ERECTED<=9, LANES<=1.5, REL-L<=0, RIVER<=1, SPAN<=15) [RHS<=15]` | #3494 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3475 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=50, REL-L<=0, T-OR-D<=15, TYPE<=6) [RHS<=15]` | #3489, #3509, #3510, #3524, #3541 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3496 `LOCATION <- (ERECTED<=15, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=5) [RHS<=15]` | #3485 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3502 `LOCATION <- (ERECTED<=8, LANES<=1.5, MATERIAL<=2, RIVER<=1) [RHS<=15]` | #3513 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3534 `LOCATION <- (ERECTED<=15, LANES<=1.5, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=15) [RHS<=15]` | #3536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3545 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=100, PURPOSE<=6, RIVER<=15, TYPE<=5) [RHS<=14]` | #3565, #3595, #3597 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3546 `LOCATION <- (LENGTH<=150, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=14]` | #3580, #3605 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 14 | #3551 `LOCATION <- (ERECTED<=8, LANES<=1.5, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=14]` | #3556 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3555 `LOCATION <- (ERECTED<=15, LENGTH<=150, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=14]` | #3592, #3599 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3558 `LOCATION <- (ERECTED<=15, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=14]` | #3557, #3568 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 14 | #3559 `LOCATION <- (ID<=2, LENGTH<=40, REL-L<=1, RIVER<=11, TYPE<=6) [RHS<=14]` | #3578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3560 `LOCATION <- (ERECTED<=14, LENGTH<=150, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=14]` | #3602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3567 `LOCATION <- (ERECTED<=7, LENGTH<=110, REL-L<=1, RIVER<=1) [RHS<=14]` | #3562 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3566 `LOCATION <- (ERECTED<=7, LENGTH<=150, REL-L<=0, RIVER<=1) [RHS<=14]` | #3563 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3564 `LOCATION <- (ERECTED<=7, LENGTH<=110, RIVER<=1, SPAN<=5) [RHS<=14]` | #3579 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3577 `LOCATION <- (LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=14]` | #3569, #3570 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 14 | #3573 `LOCATION <- (ID<=1, LANES<=1.5, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=14]` | #3575 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3581 `LOCATION <- (LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1, T-OR-D<=15, TYPE<=7) [RHS<=14]` | #3587, #3589, #3590, #3596, #3606 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LOCATION, soglia 14 | #3585 `LOCATION <- (ERECTED<=1, LANES<=1.5, LENGTH<=150, TYPE<=5) [RHS<=14]` | #3600 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3594 `LOCATION <- (ERECTED<=9, LANES<=1.5, RIVER<=1, TYPE<=5) [RHS<=14]` | #3586, #3607 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3626 `LOCATION <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=6, TYPE<=5) [RHS<=13]` | #3608, #3698, #3702, #3703 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 13 | #3610 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=13]` | #3734 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3612 `LOCATION <- (ERECTED<=8, LANES<=1.5, REL-L<=0, RIVER<=1, TYPE<=5) [RHS<=13]` | #3643, #3652, #3666, #3678 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 13 | #3614 `LOCATION <- (ERECTED<=8, LANES<=1.5, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=13]` | #3657, #3686 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3618 `LOCATION <- (CLEAR-G<=15, ERECTED<=1, LANES<=1.5, LENGTH<=120, REL-L<=15) [RHS<=13]` | #3671, #3677 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3627 `LOCATION <- (LENGTH<=40, PURPOSE<=6, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=13]` | #3620, #3628, #3629, #3630, #3660, #3710, #3711, #3714, #3715 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 13 | #3621 `LOCATION <- (LENGTH<=140, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=13]` | #3622, #3688 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 13 | #3623 `LOCATION <- (ERECTED<=12, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=13]` | #3634, #3687 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3667 `LOCATION <- (ERECTED<=5, LANES<=1.5, RIVER<=1, TYPE<=7) [RHS<=13]` | #3624 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3625 `LOCATION <- (ID<=2, LENGTH<=40, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=13]` | #3662, #3684 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3633 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=1.5, RIVER<=1, SPAN<=15, TYPE<=7) [RHS<=13]` | #3639, #3727 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3636 `LOCATION <- (LENGTH<=30, RIVER<=1, TYPE<=4) [RHS<=13]` | #3646, #3649, #3650, #3676 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 13 | #3723 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=0.9, RIVER<=1, TYPE<=5) [RHS<=13]` | #3637, #3724 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3638 `LOCATION <- (ERECTED<=7, ID<=1, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=13]` | #3699, #3731, #3733 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3693 `LOCATION <- (ID<=1, LENGTH<=40, PURPOSE<=6, RIVER<=11, TYPE<=6) [RHS<=13]` | #3641, #3680, #3695, #3701 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3663 `LOCATION <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=120, REL-L<=0) [RHS<=13]` | #3642, #3644, #3664, #3729, #3730 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3705 `LOCATION <- (ERECTED<=7, ID<=1, LANES<=1.5, REL-L<=1, RIVER<=1, TYPE<=7) [RHS<=13]` | #3656 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3669 `LOCATION <- (LENGTH<=100, REL-L<=1, RIVER<=11, TYPE<=4) [RHS<=13]` | #3661, #3670, #3692, #3717 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=LOCATION, soglia 13 | #3673 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=0.9, LENGTH<=110, REL-L<=0, TYPE<=7) [RHS<=13]` | #3672, #3679, #3691, #3718 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 13 | #3732 `LOCATION <- (ERECTED<=15, LANES<=1.5, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=13]` | #3681, #3719, #3720 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 13 | #3683 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=30, RIVER<=11, TYPE<=6) [RHS<=13]` | #3708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3704 `LOCATION <- (ERECTED<=15, LANES<=1.5, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=5) [RHS<=13]` | #3728 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3856 `LOCATION <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=7) [RHS<=12]` | #3735 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3959 `LOCATION <- (ERECTED<=6, LENGTH<=110, RIVER<=1, SPAN<=5) [RHS<=12]` | #3736, #3737, #3754, #3765, #3770, #3771, #3772, #3773, #3774, #3794, #3808, #3809, #3819, #3820, #3832, #3860, #3861, #3862, #3960 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3738 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1, T-OR-D<=15) [RHS<=12]` | #3917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3739 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=12]` | #3752, #3786, #3790, #3791, #3972, #4055, #4056 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 12 | #3999 `LOCATION <- (LENGTH<=70, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=12]` | #3740, #3741, #3742, #3767, #3823, #3842, #3896 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 12 | #3932 `LOCATION <- (ERECTED<=15, LENGTH<=150, REL-L<=1, RIVER<=1, TYPE<=4) [RHS<=12]` | #3743, #3744, #3745, #3746, #3844, #3845, #3846, #3885, #3886, #3933, #3934, #3936, #3937 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 12 | #3780 `LOCATION <- (LENGTH<=150, PURPOSE<=6, REL-L<=0, RIVER<=1, TYPE<=4) [RHS<=12]` | #3747, #3777, #3811, #3871, #3989, #4014, #4020 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 12 | #3807 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1, TYPE<=5) [RHS<=12]` | #3748, #3768, #3848, #3883, #3965, #3973, #4003 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 12 | #3749 `LOCATION <- (LENGTH<=80, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=12]` | #3792, #3816, #3817, #3884, #3894, #3908, #3931, #3941, #3951, #4057 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3813 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=11, T-OR-D<=15, TYPE<=5) [RHS<=12]` | #3750, #3841, #3903, #3968 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 12 | #3751 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=110, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=12]` | #3882, #3961, #3967, #4035 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3838 `LOCATION <- (LANES<=1.5, LENGTH<=110, PURPOSE<=6, RIVER<=1, T-OR-D<=15) [RHS<=12]` | #3755, #3826, #3836, #3839, #3855, #3867, #3869, #3895, #3904, #3907, #3966, #4005, #4021 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=LOCATION, soglia 12 | #3899 `LOCATION <- (ERECTED<=3, LENGTH<=150, REL-L<=0, TYPE<=5) [RHS<=12]` | #3756, #3757, #3788, #3793, #3804, #3806, #3849, #3924, #4032 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 12 | #3766 `LOCATION <- (ID<=1, LENGTH<=70, REL-L<=0, RIVER<=15, TYPE<=3) [RHS<=12]` | #3990, #4022 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #3769 `LOCATION <- (ERECTED<=15, LENGTH<=70, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=12]` | #3935, #3938, #4015 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3830 `LOCATION <- (ERECTED<=1, LANES<=1.5, LENGTH<=150, TYPE<=4) [RHS<=12]` | #3775, #3796, #3810, #3891, #3912, #3958, #3993 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3991 `LOCATION <- (LENGTH<=20, PURPOSE<=6, RIVER<=11, SPAN<=5, T-OR-D<=15) [RHS<=12]` | #3779 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3971 `LOCATION <- (ERECTED<=7, LENGTH<=100, REL-L<=1, RIVER<=1) [RHS<=12]` | #3782 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3979 `LOCATION <- (ERECTED<=7, ID<=1, LENGTH<=150, RIVER<=1) [RHS<=12]` | #3785 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3815 `LOCATION <- (ERECTED<=1, LENGTH<=150, REL-L<=15, SPAN<=5, TYPE<=5) [RHS<=12]` | #3795, #3831, #3888, #3943, #3962, #3994 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #3797 `LOCATION <- (ID<=2, LENGTH<=80, REL-L<=1, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=12]` | #4000 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3798 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=40, REL-L<=0, T-OR-D<=15, TYPE<=6) [RHS<=12]` | #3799, #3850, #3929, #4036 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3801 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5) [RHS<=12]` | #3802, #3905 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3978 `LOCATION <- (LANES<=1.5, LENGTH<=150, PURPOSE<=6, REL-L<=1, RIVER<=1) [RHS<=12]` | #3803, #3814, #4030 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #3822 `LOCATION <- (ERECTED<=7, LENGTH<=110, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #3857, #3875, #3876, #3878, #3880, #3893, #3948, #3992 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #3864 `LOCATION <- (ERECTED<=7, LENGTH<=150, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=12]` | #3824, #3865, #3919 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3890 `LOCATION <- (ERECTED<=1, LENGTH<=150, SPAN<=5, TYPE<=4) [RHS<=12]` | #3827, #3858, #3944, #3987, #4011 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 12 | #3828 `LOCATION <- (ERECTED<=5, LENGTH<=110, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=12]` | #3877, #3892, #3946, #3969 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3922 `LOCATION <- (ERECTED<=6, LANES<=1.5, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #3837, #3942, #4059 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3840 `LOCATION <- (CLEAR-G<=15, LENGTH<=10, RIVER<=11, SPAN<=5) [RHS<=12]` | #3964 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3852 `LOCATION <- (LANES<=1.5, LENGTH<=110, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=12]` | #4033 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3863 `LOCATION <- (ERECTED<=1, LANES<=1.5, RIVER<=1, TYPE<=4) [RHS<=12]` | #3921, #3970, #4016 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 12 | #3879 `LOCATION <- (ERECTED<=13, LENGTH<=70, PURPOSE<=6, RIVER<=15, SPAN<=5, TYPE<=5) [RHS<=12]` | #3866 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3897 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=70, RIVER<=11, SPAN<=3, TYPE<=6) [RHS<=12]` | #3898, #3986 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #4026 `LOCATION <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=6, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=12]` | #3909, #3910, #3950, #3952, #3955, #4025, #4034 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=LOCATION, soglia 12 | #4019 `LOCATION <- (ERECTED<=7, LANES<=1.5, LENGTH<=150, RIVER<=1) [RHS<=12]` | #3923 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3930 `LOCATION <- (LENGTH<=150, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=12]` | #3976 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3940 `LOCATION <- (ID<=2, LENGTH<=80, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=12]` | #3998, #4004, #4058 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3974 `LOCATION <- (CLEAR-G<=15, LENGTH<=80, MATERIAL<=4, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=12]` | #3953, #3954, #3977, #4009, #4023 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3997 `LOCATION <- (LENGTH<=150, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=12]` | #3975 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #4046 `LOCATION <- (CLEAR-G<=15, ID<=2, LANES<=1.5, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=12]` | #3981, #3983, #4050 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #4001 `LOCATION <- (LANES<=1.5, LENGTH<=140, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=12]` | #3982, #4002, #4024 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #4006 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=90, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=12]` | #4007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #4048 `LOCATION <- (LENGTH<=100, REL-L<=1, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=12]` | #4008, #4049 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=LOCATION, soglia 12 | #4017 `LOCATION <- (ERECTED<=12, LANES<=1.5, LENGTH<=150, RIVER<=1) [RHS<=12]` | #4018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #4031 `LOCATION <- (LANES<=1.5, LENGTH<=70, PURPOSE<=6, SPAN<=5, TYPE<=3) [RHS<=12]` | #4027 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #4043 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=0.9, LENGTH<=100, REL-L<=0, RIVER<=15, TYPE<=7) [RHS<=12]` | #4044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4061 `LOCATION <- (CLEAR-G<=15, LENGTH<=30, PURPOSE<=6, REL-L<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #4174 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4121 `LOCATION <- (LENGTH<=40, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=11]` | #4062, #4143, #4167 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4124 `LOCATION <- (ERECTED<=6, ID<=1, LENGTH<=150, RIVER<=1) [RHS<=11]` | #4063, #4064, #4065, #4066, #4067, #4076, #4084, #4093, #4103, #4104, #4105, #4125, #4142, #4178, #4200 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4137 `LOCATION <- (LENGTH<=50, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=11]` | #4068, #4069, #4071, #4096, #4127, #4159, #4160, #4202, #4203, #4205 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 11 | #4070 `LOCATION <- (ID<=1, LENGTH<=90, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #4157, #4204 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #4110 `LOCATION <- (ERECTED<=7, LENGTH<=90, RIVER<=1, SPAN<=5) [RHS<=11]` | #4072, #4088, #4090, #4091, #4092, #4094, #4097, #4098, #4099, #4100, #4101, #4115, #4135, #4136, #4148, #4149, #4162, #4177, #4187, #4189 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4089 `LOCATION <- (ERECTED<=15, LENGTH<=50, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=11]` | #4073, #4163 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #4074 `LOCATION <- (ID<=1, LANES<=1.5, PURPOSE<=6, REL-L<=15, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=11]` | #4161, #4181 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 11 | #4153 `LOCATION <- (LANES<=1.5, LENGTH<=40, MATERIAL<=4, REL-L<=0, TYPE<=6) [RHS<=11]` | #4077, #4078, #4139, #4165, #4185, #4190 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4180 `LOCATION <- (LENGTH<=50, REL-L<=1, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=11]` | #4080, #4133 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #4081 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=50, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=11]` | #4108, #4154, #4166 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4132 `LOCATION <- (ERECTED<=6, LANES<=1.5, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=11]` | #4085, #4106, #4120, #4134, #4138, #4150, #4151, #4164, #4191, #4192, #4198, #4199 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 11 | #4087 `LOCATION <- (CLEAR-G<=15, ID<=1, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=11]` | #4152 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4095 `LOCATION <- (CLEAR-G<=15, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=11]` | #4176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4107 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=1.5, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=11]` | #4182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4109 `LOCATION <- (LANES<=1.5, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=11]` | #4173 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4116 `LOCATION <- (ERECTED<=4, LENGTH<=150, REL-L<=1, RIVER<=1) [RHS<=11]` | #4122 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4119 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=1.5, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=11]` | #4183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4131 `LOCATION <- (ERECTED<=5, LANES<=1.5, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=11]` | #4194 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4144 `LOCATION <- (ID<=1, LENGTH<=100, RIVER<=11, TYPE<=5) [RHS<=11]` | #4146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4197 `LOCATION <- (ERECTED<=6, LANES<=1.5, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=11]` | #4155, #4186 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #4196 `LOCATION <- (ERECTED<=7, LANES<=1.5, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=11]` | #4156 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4158 `LOCATION <- (ID<=2, LENGTH<=40, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=11]` | #4201, #4206 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #4252 `LOCATION <- (ERECTED<=5, LANES<=1.5, MATERIAL<=4, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=10]` | #4208, #4209, #4223, #4224, #4227, #4229, #4230, #4234, #4235, #4249, #4253, #4254 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #4242 `LOCATION <- (ERECTED<=1, LENGTH<=150, REL-L<=1, TYPE<=5) [RHS<=10]` | #4214, #4218, #4221, #4237, #4241, #4246 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 10 | #4216 `LOCATION <- (CLEAR-G<=15, ID<=1, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=10]` | #4256 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #4250 `LOCATION <- (ID<=1, LANES<=1.5, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=10]` | #4225, #4231 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 10 | #4261 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=1.5, MATERIAL<=4, RIVER<=1, SPAN<=5) [RHS<=10]` | #4243 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 9 | #4275 `LOCATION <- (LANES<=1.5, LENGTH<=50, RIVER<=1) [RHS<=9]` | #4267 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 9 | #4280 `LOCATION <- (ERECTED<=3, LANES<=1.5, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=9]` | #4285 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4292 `LOCATION <- (CLEAR-G<=15, ERECTED<=3, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #4293, #4325, #4326, #4383 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #4345 `LOCATION <- (ERECTED<=2, LENGTH<=150, REL-L<=0, TYPE<=5) [RHS<=8]` | #4295, #4299, #4304, #4305, #4307, #4309, #4317, #4321, #4329, #4336, #4337, #4343, #4350, #4353, #4361, #4363, #4365, #4377, #4397, #4405, #4410 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4297 `LOCATION <- (LANES<=1.5, LENGTH<=50, RIVER<=1, T-OR-D<=15) [RHS<=8]` | #4356 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4298 `LOCATION <- (LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=8]` | #4303, #4310, #4318, #4330, #4341, #4344, #4349, #4351, #4352, #4366, #4373, #4374, #4384, #4393, #4394, #4401 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 8 | #4301 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=50, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=8]` | #4306, #4316, #4340, #4371, #4372, #4380, #4381, #4407 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=LOCATION, soglia 8 | #4334 `LOCATION <- (LANES<=1.5, LENGTH<=70, MATERIAL<=4, REL-L<=0, TYPE<=5) [RHS<=8]` | #4311, #4324, #4328, #4360, #4368, #4369, #4385 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=LOCATION, soglia 8 | #4312 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=50, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=8]` | #4335, #4367, #4392, #4398, #4399, #4400, #4402, #4404, #4408, #4412, #4413, #4415 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 8 | #4314 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=70, PURPOSE<=6, TYPE<=3) [RHS<=8]` | #4315, #4355, #4378, #4379, #4390, #4391, #4411 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4323 `LOCATION <- (LANES<=1.5, LENGTH<=50, RIVER<=11, TYPE<=5) [RHS<=8]` | #4386, #4388 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 8 | #4331 `LOCATION <- (ID<=1, LENGTH<=90, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #4338, #4364 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 8 | #4414 `LOCATION <- (ID<=1, LENGTH<=150, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #4333, #4376, #4403 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 8 | #4342 `LOCATION <- (LANES<=1.5, LENGTH<=40, PURPOSE<=6, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=8]` | #4375 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #4346 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=8]` | #4387 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #4796 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=40, PURPOSE<=6) [RHS<=7]` | #4417, #4418, #4427, #4452, #4463, #4493, #4496, #4529, #4623, #4707, #4716, #4718, #4767, #4776, #4780, #4783 | condizione ridondante × 16 |
| RHS=LOCATION, soglia 7 | #4443 `LOCATION <- (ID<=1, LENGTH<=80, MATERIAL<=4, RIVER<=11, TYPE<=5) [RHS<=7]` | #4419, #4448, #4462, #4466, #4494, #4508, #4605, #4636, #4677, #4678, #4679, #4680, #4682, #4701, #4708, #4717, #4779, #4781, #4789 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=LOCATION, soglia 7 | #4567 `LOCATION <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=7]` | #4421, #4438, #4446, #4456, #4711 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 7 | #4424 `LOCATION <- (LANES<=1.5, LENGTH<=40, RIVER<=1, T-OR-D<=15) [RHS<=7]` | #4625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4425 `LOCATION <- (LANES<=1.5, LENGTH<=20, RIVER<=11, T-OR-D<=15) [RHS<=7]` | #4626 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4615 `LOCATION <- (ERECTED<=7, LENGTH<=30, RIVER<=1) [RHS<=7]` | #4429, #4430, #4434, #4474, #4506, #4546, #4602, #4725, #4771 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 7 | #4569 `LOCATION <- (LENGTH<=100, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=7]` | #4431, #4432, #4433, #4555, #4561, #4570, #4747, #4763, #4795 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=LOCATION, soglia 7 | #4436 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=110, RIVER<=11, TYPE<=5) [RHS<=7]` | #4442, #4445, #4472, #4473, #4552, #4798, #4799 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #4542 `LOCATION <- (LANES<=1.5, LENGTH<=50, MATERIAL<=4, REL-L<=0, TYPE<=5) [RHS<=7]` | #4437, #4439, #4461, #4464, #4471, #4480, #4481, #4482, #4483, #4484, #4517, #4518, #4526, #4527, #4543, #4553, #4560, #4578, #4581, #4582, #4591, #4627, #4635, #4637, #4638, #4663, #4664, #4672, #4685, #4687, #4690, #4720, #4733, #4734, #4741, #4742, #4749, #4782 | condizione ridondante × 30; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 7 | #4441 `LOCATION <- (LENGTH<=40, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #4450, #4475, #4488, #4501, #4521, #4583, #4624, #4657, #4693, #4697, #4738, #4751, #4759, #4777 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4477 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=40, RIVER<=11) [RHS<=7]` | #4444, #4470, #4497, #4590 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #4447 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #4500, #4580, #4589, #4754 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #4451 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=100, REL-L<=0, SPAN<=5) [RHS<=7]` | #4713 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #4453 `LOCATION <- (LANES<=1.5, LENGTH<=120, PURPOSE<=6, REL-L<=0, RIVER<=1, T-OR-D<=15) [RHS<=7]` | #4528, #4557, #4651, #4695 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #4458 `LOCATION <- (LENGTH<=50, MATERIAL<=4, REL-L<=1, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=7]` | #4547, #4558, #4575, #4609, #4613, #4614, #4648, #4649, #4650, #4654, #4655, #4662, #4668, #4696, #4721, #4722, #4737, #4791, #4792 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LOCATION, soglia 7 | #4459 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=120, PURPOSE<=6, REL-L<=1) [RHS<=7]` | #4579, #4588, #4744, #4769 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4478 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=110, RIVER<=1) [RHS<=7]` | #4596 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #4485 `LOCATION <- (CLEAR-G<=15, ID<=2, LANES<=1.5, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=7]` | #4571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4489 `LOCATION <- (LANES<=1.5, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | #4490, #4495, #4551, #4562, #4686, #4762 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=LOCATION, soglia 7 | #4773 `LOCATION <- (LENGTH<=100, REL-L<=0, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=7]` | #4504, #4525, #4658, #4753 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #4515 `LOCATION <- (LANES<=1.5, LENGTH<=40, RIVER<=11, TYPE<=5) [RHS<=7]` | #4550, #4617, #4688 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #4530 `LOCATION <- (LANES<=1.5, LENGTH<=40, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=7]` | #4598, #4659, #4712, #4750, #4756, #4786 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 7 | #4534 `LOCATION <- (ERECTED<=5, LENGTH<=90, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=7]` | #4535, #4566, #4572, #4573, #4584, #4586, #4593, #4594, #4732 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4694 `LOCATION <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6, REL-L<=1, RIVER<=13, SPAN<=5, TYPE<=6) [RHS<=7]` | #4540, #4667 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #4726 `LOCATION <- (ID<=2, LANES<=1.5, LENGTH<=90, REL-L<=0, RIVER<=1) [RHS<=7]` | #4554, #4556, #4587 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #4564 `LOCATION <- (ERECTED<=15, LENGTH<=30, RIVER<=11, TYPE<=6) [RHS<=7]` | #4739, #4740 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #4603 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=40, PURPOSE<=6, TYPE<=4) [RHS<=7]` | #4669 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #4616 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=70, PURPOSE<=6, T-OR-D<=15) [RHS<=7]` | #4755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4641 `LOCATION <- (ID<=2, LENGTH<=40, REL-L<=0, RIVER<=11, T-OR-D<=15, TYPE<=6) [RHS<=7]` | #4642 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4660 `LOCATION <- (ID<=1, LENGTH<=90, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=7]` | #4656, #4724, #4728 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #4661 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=120, PURPOSE<=6, REL-L<=15, SPAN<=5) [RHS<=7]` | #4778 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4666 `LOCATION <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6, RIVER<=15, SPAN<=5, TYPE<=5) [RHS<=7]` | #4683, #4705, #4764, #4794 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #4825 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=60, REL-L<=0, SPAN<=5) [RHS<=6]` | #4814, #4875, #4899, #4980, #5092, #5093, #5097, #5194, #5230, #5257, #5259 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 6 | #5080 `LOCATION <- (ERECTED<=15, LENGTH<=100, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=6]` | #4817, #4818, #4903, #4951, #4952, #4953, #4958, #4999, #5083, #5084, #5085, #5087, #5088 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LOCATION, soglia 6 | #4831 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=6]` | #4870, #4932, #4933, #4959 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 6 | #4867 `LOCATION <- (LANES<=1.5, LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=6]` | #4832, #4841, #4854, #4855, #4868, #4869, #4889, #4914, #4917, #4920, #4945, #4960, #4962, #4985, #5072, #5075, #5077, #5099, #5116, #5120, #5145, #5156, #5180, #5183, #5187, #5210, #5213, #5215, #5217, #5237, #5261, #5274, #5275, #5276, #5277, #5278 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #4896 `LOCATION <- (ID<=2, LENGTH<=100, REL-L<=0, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=6]` | #4842, #4902, #4942, #5090, #5094, #5127, #5129, #5175, #5195, #5229, #5231, #5285, #5286 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #5036 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #4850, #4862, #4871, #4919, #4935, #4998, #5009, #5014, #5028, #5042, #5073, #5112, #5117, #5155, #5211, #5244 | condizione ridondante × 16 |
| RHS=LOCATION, soglia 6 | #5258 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=110, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=6]` | #4877, #4950, #5098, #5123, #5141, #5176, #5192, #5193, #5281, #5282 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 6 | #5260 `LOCATION <- (LENGTH<=70, REL-L<=0, RIVER<=15, SPAN<=5, TYPE<=3) [RHS<=6]` | #4880, #4900, #4915, #4918, #4921, #4956, #4961, #4963, #5033, #5074, #5076, #5095, #5104, #5115, #5119, #5121, #5146, #5179, #5181, #5184, #5189, #5212, #5214, #5216, #5219 | condizione ridondante × 25 |
| RHS=LOCATION, soglia 6 | #4901 `LOCATION <- (ID<=2, LENGTH<=110, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=6]` | #5096, #5128, #5197 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 6 | #4955 `LOCATION <- (ERECTED<=3, LANES<=1.5, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #4912, #4913, #4974, #4975, #4976, #5018, #5019, #5023, #5147, #5148, #5149, #5186, #5266, #5267 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LOCATION, soglia 6 | #4986 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=50, PURPOSE<=6, REL-L<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #4964, #5143 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #5220 `LOCATION <- (ERECTED<=10, LANES<=1.5, LENGTH<=90, RIVER<=1) [RHS<=6]` | #5005 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #5107 `LOCATION <- (LANES<=1.5, LENGTH<=70, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #5108, #5218, #5232 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #5113 `LOCATION <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6, RIVER<=15, SPAN<=5, TYPE<=4) [RHS<=6]` | #5118, #5133, #5142, #5228, #5246 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #5288 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=70, PURPOSE<=6, RIVER<=13, SPAN<=5) [RHS<=5]` | #5384 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #5425 `LOCATION <- (LANES<=1.5, LENGTH<=40, PURPOSE<=6, SPAN<=5, TYPE<=3) [RHS<=5]` | #5290, #5309, #5363, #5396, #5410, #5448, #5449, #5459, #5460 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 5 | #5340 `LOCATION <- (LANES<=1.5, LENGTH<=40, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=5]` | #5293, #5412, #5426 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #5429 `LOCATION <- (CLEAR-G<=15, LENGTH<=30, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=5]` | #5307, #5369 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 5 | #5310 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=40, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=5]` | #5386 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #5414 `LOCATION <- (ERECTED<=2, LANES<=1.5, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=5]` | #5325, #5326, #5327, #5328, #5329, #5342, #5352, #5376, #5377, #5430, #5431, #5433 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 5 | #5466 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=10, PURPOSE<=6, TYPE<=5) [RHS<=5]` | #5467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #5471 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=120, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=4]` | #5472, #5569, #5669, #5698 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #5486 `LOCATION <- (ERECTED<=13, LENGTH<=20, RIVER<=11) [RHS<=4]` | #5704, #5720 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 4 | #5535 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=70, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=4]` | #5503, #5504, #5620, #5725, #5750, #5751, #5761, #5762 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #5536 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=40, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=4]` | #5724 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 3 | #5948 `LOCATION <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=0, RIVER<=11) [RHS<=3]` | #5851, #5883 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 3 | #5939 `LOCATION <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=30, PURPOSE<=6, T-OR-D<=15) [RHS<=3]` | #5919, #5940 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 2 | #6044 `LOCATION <- (CLEAR-G<=15, ERECTED<=2, LENGTH<=30, PURPOSE<=6, T-OR-D<=15) [RHS<=2]` | #6048, #6252 | condizione ridondante × 2 |
| RHS=ERECTED, soglia 15 | #6385 `ERECTED <- (CLEAR-G<=15, ID<=1, LENGTH<=0) [RHS<=15]` | #6379, #6386, #6387, #6389, #6394, #6397, #6402, #6410, #6414, #6415, #6419, #6420, #6421, #6422, #6424, #6427, #6428, #6430, #6436, #6437, #6438, #6440, #6442, #6445, #6446, #6448, #6457, #6458, #6461, #6462, #6463, #6465, #6474, #6476, #6477, #6481, #6488, #6489, #6490, #6492, #6493, #6495, #6496, #6497, #6498, #6499, #6500, #6509, #6510, #6512, #6517, #6518, #6519, #6520, #6521, #6528, #6533, #6539, #6541, #6545, #6548, #6551, #6561, #6564, #6565, #6568, #6573, #6574, #6576, #6578, #6579, #6580, #6581, #6583, #6584, #6586, #6587, #6588, #6589, #6592, #6595, #6601, #6603, #6604, #6606, #6607, #6608, #6617, #6621, #6622, #6628, #6629, #6636, #6642, #6643, #6645, #6646, #6647, #6648, #6651, #6654, #6655, #6662, #6663, #6664, #6669, #6671, #6672, #6673, #6674, #6677, #6678 | condizione ridondante × 110; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=ERECTED, soglia 15 | #6412 `ERECTED <- (LENGTH<=40, LOCATION<=1, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=15]` | #6380, #6392, #6401, #6435, #6456, #6473, #6502, #6507, #6534, #6536, #6540, #6555, #6569, #6575, #6591, #6594, #6598, #6600, #6615, #6616, #6638, #6639, #6640, #6641, #6656, #6657, #6658, #6659, #6676 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=ERECTED, soglia 15 | #6505 `ERECTED <- (CLEAR-G<=15, ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=7, REL-L<=1, SPAN<=5, T-OR-D<=15) [RHS<=15]` | #6504 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 8 | #6682 `PURPOSE <- (T-OR-D<=15) [RHS<=8]` | #6681, #6683, #6686, #6687, #6688, #6690, #6691 | sbilanciata × 7 |
| RHS=PURPOSE, soglia 7 | #6704 `PURPOSE <- (CLEAR-G<=15, ERECTED<=3, RIVER<=11, T-OR-D<=15) [RHS<=7]` | #6694, #6728, #6749, #6785, #6806, #6836 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6886 `PURPOSE <- (LENGTH<=40, REL-L<=0, TYPE<=5) [RHS<=7]` | #6695, #6709, #6803, #6830 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #6696 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #6697, #6745, #6866 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6699 `PURPOSE <- (CLEAR-G<=15, ERECTED<=14, LENGTH<=150, TYPE<=5) [RHS<=7]` | #6766, #6775, #6829 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6701 `PURPOSE <- (ERECTED<=0, ID<=1) [RHS<=7]` | #6758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6800 `PURPOSE <- (ERECTED<=15, LOCATION<=2, MATERIAL<=2, SPAN<=15) [RHS<=7]` | #6702, #6897 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6799 `PURPOSE <- (ERECTED<=14, LOCATION<=15, MATERIAL<=2, SPAN<=15) [RHS<=7]` | #6703, #6755, #6764 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6902 `PURPOSE <- (ERECTED<=6, LOCATION<=15, SPAN<=3) [RHS<=7]` | #6705, #6798, #6816 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6707 `PURPOSE <- (CLEAR-G<=15, ERECTED<=3, LOCATION<=15, SPAN<=15) [RHS<=7]` | #6760, #6845, #6864 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #6771 `PURPOSE <- (ERECTED<=14, MATERIAL<=2, RIVER<=11, SPAN<=15) [RHS<=7]` | #6715, #6895 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6747 `PURPOSE <- (ERECTED<=14, RIVER<=11, SPAN<=15, TYPE<=5) [RHS<=7]` | #6718, #6720 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6723 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #6812, #6827, #6856, #6891 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6724 `PURPOSE <- (ERECTED<=3, LOCATION<=7, MATERIAL<=4) [RHS<=7]` | #6729, #6732, #6777, #6781, #6789, #6792, #6834, #6846, #6849, #6880 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6725 `PURPOSE <- (ERECTED<=4, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #6730, #6847 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6726 `PURPOSE <- (ERECTED<=2, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #6782, #6832, #6853 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6731 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=15, REL-L<=0, SPAN<=15) [RHS<=7]` | #6918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6751 `PURPOSE <- (LENGTH<=20, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #6821, #6916 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #6753 `PURPOSE <- (LENGTH<=90, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #6761, #6823 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6754 `PURPOSE <- (CLEAR-G<=15, LENGTH<=20, LOCATION<=15, TYPE<=5) [RHS<=7]` | #6850, #6851, #6871 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #6890 `PURPOSE <- (ERECTED<=14, LENGTH<=150, MATERIAL<=2) [RHS<=7]` | #6756 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6919 `PURPOSE <- (ERECTED<=1, SPAN<=5) [RHS<=7]` | #6762, #6768 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6813 `PURPOSE <- (CLEAR-G<=15, ERECTED<=1) [RHS<=7]` | #6767, #6783, #6909 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6915 `PURPOSE <- (ERECTED<=6, RIVER<=11, SPAN<=3) [RHS<=7]` | #6770, #6835, #6896 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6879 `PURPOSE <- (ERECTED<=3, MATERIAL<=4, RIVER<=11, T-OR-D<=15) [RHS<=7]` | #6773, #6828, #6839, #6878 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6778 `PURPOSE <- (ERECTED<=2, RIVER<=11, TYPE<=7) [RHS<=7]` | #6788, #6831, #6870, #6876 | sbilanciata × 4 |
| RHS=PURPOSE, soglia 7 | #6784 `PURPOSE <- (ERECTED<=4, RIVER<=11, T-OR-D<=15, TYPE<=5) [RHS<=7]` | #6885, #6906 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6790 `PURPOSE <- (CLEAR-G<=15, ERECTED<=2, ID<=1, LOCATION<=15) [RHS<=7]` | #6811, #6848, #6881 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #6815 `PURPOSE <- (ERECTED<=15, LENGTH<=150, LOCATION<=2, TYPE<=5) [RHS<=7]` | #6793, #6842 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6841 `PURPOSE <- (ERECTED<=14, LOCATION<=15, SPAN<=15, TYPE<=5) [RHS<=7]` | #6794, #6892 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6797 `PURPOSE <- (ERECTED<=14, LENGTH<=150, MATERIAL<=2, RIVER<=11) [RHS<=7]` | #6898 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6914 `PURPOSE <- (ERECTED<=4, RIVER<=11, SPAN<=5) [RHS<=7]` | #6805 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6854 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #6810, #6826 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6814 `PURPOSE <- (ERECTED<=14, LENGTH<=150, LOCATION<=15, TYPE<=5) [RHS<=7]` | #6837 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6857 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #6887 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6901 `PURPOSE <- (ERECTED<=4, LOCATION<=13, SPAN<=5) [RHS<=7]` | #6873, #6875 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6903 `PURPOSE <- (ERECTED<=3, LOCATION<=15, SPAN<=5) [RHS<=7]` | #6874 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #6925 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #6926, #6927, #6928, #6929, #6931, #6933, #6934, #6935, #6936, #6937, #6938, #6939, #6940, #6941, #6942, #6943, #6944, #6945, #6946, #6947, #6948, #6949, #6950, #6951, #6952, #6953, #6954, #6955, #6956, #6957, #6958, #6959, #6960, #6961, #6962, #6963, #6964 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=PURPOSE, soglia 4 | #6965 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #6966, #6967, #6968, #6969, #6970, #6972, #6973, #6974, #6975, #6976, #6977, #6978, #6979, #6980, #6982, #6983, #6984, #6985, #6986, #6987, #6988, #6989, #6990, #6991, #6992, #6994, #6995 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 0 | #7008 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=150, LOCATION<=4) [RHS<=0]` | #7081, #7083, #7084, #7101, #7108, #7116, #7365, #7366, #7367, #7501, #7503, #7540, #7542, #7602, #7689, #7714, #7715, #7717, #7757 | condizione ridondante × 19 |
| RHS=PURPOSE, soglia 0 | #7028 `PURPOSE <- (LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=0]` | #7235, #7308, #7468, #7789 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7031 `PURPOSE <- (ERECTED<=0, LANES<=1.5, REL-L<=0, T-OR-D<=15) [RHS<=0]` | #7097, #7204, #7335, #7493, #7732 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7034 `PURPOSE <- (ERECTED<=0, ID<=1, LANES<=1.5, MATERIAL<=4) [RHS<=0]` | #7053, #7058, #7168, #7304, #7319, #7406, #7407, #7476, #7494, #7577, #7647, #7648, #7672, #7735 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #7082 `PURPOSE <- (ERECTED<=13, ID<=3, LENGTH<=150, LOCATION<=2, TYPE<=5) [RHS<=0]` | #7107, #7118, #7369, #7691, #7716 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #7095 `PURPOSE <- (ERECTED<=15, ID<=1, LANES<=0.9, LENGTH<=150, LOCATION<=5) [RHS<=0]` | #7331, #7770 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #7158 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=150, LOCATION<=5, SPAN<=5) [RHS<=0]` | #7222, #7768 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #7434 `PURPOSE <- (ERECTED<=8, LANES<=0.9, LENGTH<=150, LOCATION<=5) [RHS<=0]` | #7161, #7233, #7257, #7258, #7622, #7623, #7665 | condizione ridondante × 7 |
| RHS=PURPOSE, soglia 0 | #7581 `PURPOSE <- (ERECTED<=6, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=15, T-OR-D<=15) [RHS<=0]` | #7173, #7340, #7345, #7497 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #7176 `PURPOSE <- (CLEAR-G<=15, LANES<=0.9, LOCATION<=0, REL-L<=15) [RHS<=0]` | #7508, #7518 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #7273 `PURPOSE <- (ID<=1, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #7199, #7259, #7264, #7288, #7291, #7323, #7352, #7353, #7394, #7395, #7410, #7486, #7487, #7637, #7661, #7662, #7782 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #7305 `PURPOSE <- (CLEAR-G<=15, ID<=1, LANES<=0.9, LENGTH<=150, LOCATION<=5) [RHS<=0]` | #7531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 130 | #7877 `LENGTH <- (ERECTED<=0, LANES<=1.5, LOCATION<=3, PURPOSE<=6) [RHS<=130]` | #7861, #7865 | condizione ridondante × 2 |
| RHS=LENGTH, soglia 20 | #8032 `LENGTH <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=15) [RHS<=20]` | #8018 | condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #8318 `LANES <- (CLEAR-G<=15, ERECTED<=9, LENGTH<=70, LOCATION<=6) [RHS<=1]` | #8320, #8440, #8536, #8603, #8638, #8639, #8642, #8643, #8659, #8723, #8726 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #9886 `LANES <- (CLEAR-G<=15, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #8782, #8843, #8893, #8894, #8924, #8925, #9178, #9590, #9761, #9801, #10014, #10035, #10113, #10258 | condizione ridondante × 14 |
| RHS=LANES, soglia 0 | #9689 `LANES <- (CLEAR-G<=15, ERECTED<=9, LENGTH<=90, LOCATION<=6, TYPE<=5) [RHS<=0]` | #8810, #8825, #8826, #8867, #8868, #8884, #8885, #8968, #9014, #9015, #9393, #9394, #9395, #9396, #9397, #9398, #9399, #9472, #9545, #9667, #9668, #9669, #9670, #9690, #9691, #9692, #9764, #9765, #9766, #9767, #9768, #9769, #9775, #9776, #9777, #9778, #9793, #9842, #9858, #9883, #9884, #9922, #9974, #10020, #10021, #10068, #10069, #10070, #10071, #10146, #10283, #10289, #10411, #10413, #10416 | condizione ridondante × 48; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=LANES, soglia 0 | #9408 `LANES <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #9597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10461 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=0]` | #10492, #10528, #10725, #11146 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10462 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #10802, #10854, #11191 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #10645 `CLEAR-G <- (ERECTED<=2, LENGTH<=70, LOCATION<=15) [RHS<=0]` | #10463, #10473, #10474, #10477, #10494, #10513, #10520, #10544, #10580, #10593, #10602, #10603, #10616, #10639, #10659, #10692, #10709, #10726, #10728, #10747, #10748, #10749, #10762, #10764, #10891, #10896, #10926, #10957, #10961, #10962, #10974, #10989, #10994, #11008, #11017, #11042, #11067, #11098, #11118, #11150, #11151, #11152, #11174, #11189 | condizione ridondante × 44 |
| RHS=CLEAR-G, soglia 0 | #10552 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #10479, #10480, #10553, #10554, #10768, #10770, #10819, #10931, #11011, #11055, #11125, #11163 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #10666 `CLEAR-G <- (ID<=1, LENGTH<=40, LOCATION<=15, REL-L<=0) [RHS<=0]` | #10481, #10482, #10484, #10489, #10503, #10506, #10510, #10529, #10534, #10535, #10556, #10590, #10600, #10751, #10782, #10783, #10823, #10928, #10964, #10977, #11034, #11047, #11154, #11167, #11183, #11184, #11195, #11218, #11219, #11222 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=CLEAR-G, soglia 0 | #10800 `CLEAR-G <- (LENGTH<=40, LOCATION<=15, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #10485, #10487, #10495, #10504, #10685, #10686 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #10803 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #10486, #10843 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #10824 `CLEAR-G <- (LENGTH<=20, REL-L<=0, RIVER<=11, TYPE<=7) [RHS<=0]` | #10490, #10967, #11185 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10647 `CLEAR-G <- (ERECTED<=7, LENGTH<=70, LOCATION<=3) [RHS<=0]` | #10496, #10497, #10555, #10584, #10608, #10635, #10707, #11113, #11139 | condizione ridondante × 9 |
| RHS=CLEAR-G, soglia 0 | #10648 `CLEAR-G <- (ERECTED<=3, LENGTH<=70, LOCATION<=7) [RHS<=0]` | #10498, #10499, #10502, #10538, #10539, #10549, #10583, #10585, #10586, #10592, #10631, #10632, #10634, #10636, #10649, #10668, #10670, #10671, #10672, #10675, #10681, #10727, #10729, #10742, #10743, #10744, #10784, #10790, #10813, #10814, #10858, #10862, #10922, #10923, #10924, #10959, #10984, #11005, #11006, #11009, #11010, #11031, #11112, #11114, #11128, #11132, #11133, #11134, #11135, #11137, #11149, #11197, #11198, #11200, #11230 | condizione ridondante × 51; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #10646 `CLEAR-G <- (ERECTED<=7, LENGTH<=10, LOCATION<=15) [RHS<=0]` | #10501, #10515, #10560, #10566, #10599, #10620, #10621, #10676, #10696, #10699, #10710, #10720, #10724, #10788, #10811, #10817, #10834, #10838, #10865, #10881, #10914, #10918, #10955, #10960, #11003, #11048, #11105, #11155, #11178, #11225 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10706 `CLEAR-G <- (ERECTED<=3, LENGTH<=70, LOCATION<=15, PURPOSE<=7) [RHS<=0]` | #10505, #10609, #10628, #10708 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10597 `CLEAR-G <- (ID<=1, LENGTH<=40, LOCATION<=7, MATERIAL<=4) [RHS<=0]` | #10507, #10526, #10551, #10610, #10619, #10661, #10711, #10752, #10781, #10882, #10903, #10904, #10905, #11147 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #11159 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #10508, #10637, #10941, #10966, #10976, #11015, #11179 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #10915 `CLEAR-G <- (LENGTH<=30, LOCATION<=7, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #10509, #10511, #10765 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #10543 `CLEAR-G <- (ERECTED<=15, LENGTH<=40, LOCATION<=7, TYPE<=5) [RHS<=0]` | #10519, #10638, #10730, #10763, #10779, #10792, #10794, #10797, #10861, #10873, #10895, #10917, #11012, #11038, #11119, #11170, #11188 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=CLEAR-G, soglia 0 | #10715 `CLEAR-G <- (ERECTED<=15, ID<=1, LENGTH<=40, LOCATION<=7) [RHS<=0]` | #10521, #10522, #10533, #10663, #10701, #10716, #10719, #10733, #10919, #10933, #10934, #10949, #10988, #11028, #11029, #11030, #11049, #11103 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #10568 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=0]` | #10527, #10542, #10909, #11145 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10530 `CLEAR-G <- (ERECTED<=13, LENGTH<=40, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #10531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #11074 `CLEAR-G <- (LENGTH<=40, LOCATION<=13, REL-L<=0, TYPE<=7) [RHS<=0]` | #10541, #10844, #10930, #11190 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #10561 `CLEAR-G <- (LENGTH<=40, LOCATION<=15, SPAN<=3, TYPE<=4) [RHS<=0]` | #10589, #10612, #10656, #10665, #10734, #10841, #10929, #10990, #11024 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #11096 `CLEAR-G <- (LENGTH<=70, LOCATION<=15, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #10569, #10640, #10739, #10815, #10860, #11110 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #10825 `CLEAR-G <- (LENGTH<=50, REL-L<=0, RIVER<=11, TYPE<=5) [RHS<=0]` | #10572, #10842, #10853, #10855, #10887, #10945, #11043, #11045, #11075, #11148, #11186, #11211 | condizione ridondante × 10; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10939 `CLEAR-G <- (ERECTED<=11, LENGTH<=40, PURPOSE<=7, TYPE<=5) [RHS<=0]` | #10573, #10946, #10982, #11044, #11210 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #10630 `CLEAR-G <- (LENGTH<=40, PURPOSE<=6, REL-L<=0, RIVER<=11, T-OR-D<=15) [RHS<=0]` | #10574, #10807, #11027 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10740 `CLEAR-G <- (ERECTED<=15, LANES<=1.5, LOCATION<=1, REL-L<=0, T-OR-D<=15) [RHS<=0]` | #10578, #10775, #10890, #11056 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #11069 `CLEAR-G <- (LENGTH<=70, LOCATION<=15, REL-L<=0, TYPE<=4) [RHS<=0]` | #10587, #10987, #11046 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #10920 `CLEAR-G <- (ID<=1, LENGTH<=40, RIVER<=11, SPAN<=5) [RHS<=0]` | #10588, #10657, #10738, #10812 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #10591 `CLEAR-G <- (ID<=2, LENGTH<=20, MATERIAL<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #10809, #10936, #11165 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10848 `CLEAR-G <- (ERECTED<=11, LENGTH<=40, REL-L<=0) [RHS<=0]` | #10596, #10778, #10780, #10793, #10796, #10806, #10816, #10830, #10863, #10894, #10897, #10947, #10963, #10980, #10992, #11016, #11079, #11085, #11099, #11120, #11157, #11176 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10604 `CLEAR-G <- (LANES<=1.5, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #11122, #11204 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #10732 `CLEAR-G <- (LENGTH<=40, LOCATION<=15, MATERIAL<=4, PURPOSE<=6, T-OR-D<=15) [RHS<=0]` | #10606, #10877, #11101 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #10702 `CLEAR-G <- (ERECTED<=15, LENGTH<=40, LOCATION<=7, PURPOSE<=6) [RHS<=0]` | #10611, #10874, #11193 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #10613 `CLEAR-G <- (LANES<=1.5, LENGTH<=50, LOCATION<=15, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #10614, #10652, #10932, #10979, #10995, #11000 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #10617 `CLEAR-G <- (ERECTED<=15, LANES<=1.5, LOCATION<=1, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #10682, #10889 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10641 `CLEAR-G <- (LENGTH<=70, LOCATION<=2, MATERIAL<=4, T-OR-D<=15) [RHS<=0]` | #10703, #10899, #10958, #11194, #11201, #11203 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #10642 `CLEAR-G <- (LENGTH<=30, LOCATION<=3, MATERIAL<=4, T-OR-D<=15) [RHS<=0]` | #10731, #10759, #10787 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #10906 `CLEAR-G <- (ID<=1, LENGTH<=20, LOCATION<=15, SPAN<=5) [RHS<=0]` | #10660, #10944, #10986, #11014, #11086, #11173, #11213 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #10913 `CLEAR-G <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #10737 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10750 `CLEAR-G <- (LANES<=1.5, LENGTH<=40, MATERIAL<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #10950, #11177 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10753 `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, RIVER<=11, T-OR-D<=15) [RHS<=0]` | #11130, #11131 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #10821 `CLEAR-G <- (LANES<=1.5, LENGTH<=70, MATERIAL<=4, RIVER<=1, T-OR-D<=15) [RHS<=0]` | #10978 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #11107 `CLEAR-G <- (ERECTED<=13, LENGTH<=40, MATERIAL<=4, TYPE<=6) [RHS<=0]` | #10822 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #11072 `CLEAR-G <- (LENGTH<=20, LOCATION<=15, REL-L<=0, TYPE<=7) [RHS<=0]` | #10845, #11064 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #10864 `CLEAR-G <- (ERECTED<=13, LENGTH<=30, SPAN<=5, TYPE<=6) [RHS<=0]` | #10938, #11097, #11136, #11199 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #11100 `CLEAR-G <- (ERECTED<=15, LANES<=1.5, LOCATION<=1, TYPE<=5) [RHS<=0]` | #10872, #10985, #11013, #11126, #11127, #11140 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #10910 `CLEAR-G <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #11058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #11083 `CLEAR-G <- (ERECTED<=7, LENGTH<=30, TYPE<=6) [RHS<=0]` | #10927, #11018 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #10991 `CLEAR-G <- (ID<=1, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #11023, #11129 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #11004 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, RIVER<=11, SPAN<=5, T-OR-D<=15) [RHS<=0]` | #11208 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #11025 `CLEAR-G <- (LANES<=1.5, LOCATION<=1, MATERIAL<=4, REL-L<=15, TYPE<=5) [RHS<=0]` | #11123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #11061 `CLEAR-G <- (LENGTH<=40, LOCATION<=13, REL-L<=0, RIVER<=11, TYPE<=7) [RHS<=0]` | #11209 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #11081 `CLEAR-G <- (ERECTED<=3, LENGTH<=70, TYPE<=5) [RHS<=0]` | #11121, #11182 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #11156 `CLEAR-G <- (LANES<=1.5, LENGTH<=20, LOCATION<=15, SPAN<=5, TYPE<=7) [RHS<=0]` | #11215 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #11180 `CLEAR-G <- (ID<=1, LENGTH<=50, MATERIAL<=4, RIVER<=1) [RHS<=0]` | #11181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11231 `T-OR-D <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #11443, #11444, #11527, #11848 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #11588 `T-OR-D <- (ERECTED<=0, LOCATION<=3, TYPE<=5) [RHS<=0]` | #11232, #11238, #11240, #11252, #11253, #11261, #11262, #11286, #11314, #11320, #11338, #11384, #11418, #11451, #11496, #11522, #11571, #11573, #11581, #11602, #11673, #11749, #11756, #11873, #11916, #12006 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11255 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=6, PURPOSE<=6, SPAN<=15, TYPE<=4) [RHS<=0]` | #11233, #11234, #11257, #11326, #11327, #11335, #11598, #11674, #11676, #11677, #11686, #11811, #11864, #11865, #11866, #11984 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #11256 `T-OR-D <- (ERECTED<=13, ID<=1, LOCATION<=7, PURPOSE<=6, SPAN<=15, TYPE<=4) [RHS<=0]` | #11235, #11236, #11282, #11328, #11579, #11684, #11867, #11957, #11986 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11237 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #11242, #11243, #11263, #11365, #11396, #11497, #11708, #11965 | condizione ridondante × 8 |
| RHS=T-OR-D, soglia 0 | #11239 `T-OR-D <- (ERECTED<=13, LENGTH<=20, SPAN<=5) [RHS<=0]` | #11272, #11659, #11923 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11241 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #11260, #11277, #11294, #11381, #11480, #11554, #11624, #11791, #11953 | condizione ridondante × 9 |
| RHS=T-OR-D, soglia 0 | #11244 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #11274, #11302, #11334, #11339, #11627, #11843, #11896 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #11246 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=150, LOCATION<=7) [RHS<=0]` | #11344, #11355, #11380, #11809 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11759 `T-OR-D <- (ERECTED<=7, ID<=1, LENGTH<=70, TYPE<=5) [RHS<=0]` | #11247, #11448, #11587 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11318 `T-OR-D <- (ERECTED<=13, LENGTH<=150, LOCATION<=10, TYPE<=5) [RHS<=0]` | #11250, #11296, #11319, #11405, #11558, #11574, #11609, #11715 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #12008 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=50, SPAN<=5) [RHS<=0]` | #11254, #11424, #11835, #11842 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11264 `T-OR-D <- (ERECTED<=15, LENGTH<=10, PURPOSE<=6, RIVER<=13) [RHS<=0]` | #11291, #11501, #11632, #11687, #11735, #11925 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11437 `T-OR-D <- (ERECTED<=11, LANES<=1.5, LOCATION<=0) [RHS<=0]` | #11265, #11603, #11830, #11882, #11944, #11991, #12003 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11267 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=150, RIVER<=13, TYPE<=4) [RHS<=0]` | #11389, #11458, #11653 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11268 `T-OR-D <- (ID<=2, LANES<=1.5, LENGTH<=150, RIVER<=11, TYPE<=5) [RHS<=0]` | #11304, #11596, #11839 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11741 `T-OR-D <- (ERECTED<=4, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #11269, #11293, #11404, #11454, #11459, #11523, #11552, #11656, #11704, #11833, #11875, #11917, #11938, #11950, #11952, #11960 | condizione ridondante × 12; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #12012 `T-OR-D <- (CLEAR-G<=15, LENGTH<=20, TYPE<=4) [RHS<=0]` | #11270, #11402, #11456, #11644, #11936 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #11271 `T-OR-D <- (ERECTED<=9, ID<=1, LANES<=1.5, LENGTH<=150) [RHS<=0]` | #11475, #11820, #11907, #11908 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11279 `T-OR-D <- (ERECTED<=3, LOCATION<=4, PURPOSE<=6, REL-L<=1, RIVER<=13) [RHS<=0]` | #11273, #11297, #11331, #11421, #11469, #11530, #11681, #11797 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11565 `T-OR-D <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=10, TYPE<=5) [RHS<=0]` | #11276, #11301, #11701 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11567 `T-OR-D <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=80, LOCATION<=4, TYPE<=6) [RHS<=0]` | #11278, #11388 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11430 `T-OR-D <- (LANES<=1.5, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #11280, #11289, #11378, #11417, #11477, #11592, #11815 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #11281 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=6, REL-L<=15, RIVER<=13) [RHS<=0]` | #11303, #11382, #11408, #11532, #11697, #11782 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11284 `T-OR-D <- (ERECTED<=9, ID<=1, LENGTH<=150, LOCATION<=15, TYPE<=5) [RHS<=0]` | #11288, #11449, #11897 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11472 `T-OR-D <- (ERECTED<=3, ID<=1, LENGTH<=150, REL-L<=1) [RHS<=0]` | #11285, #11357, #11391, #11489, #11978 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #11287 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #11431, #11699, #11710, #12007 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11290 `T-OR-D <- (CLEAR-G<=15, LENGTH<=40, LOCATION<=5, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #11538, #11619, #11905, #11943 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11502 `T-OR-D <- (ERECTED<=5, ID<=1, LENGTH<=150, LOCATION<=15) [RHS<=0]` | #11292, #11427 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11615 `T-OR-D <- (ERECTED<=3, LENGTH<=150, REL-L<=1) [RHS<=0]` | #11295, #11324, #11325, #11343, #11358, #11366, #11560, #11610, #11640, #11655, #11747, #11750, #11913, #11929 | condizione ridondante × 14 |
| RHS=T-OR-D, soglia 0 | #11299 `T-OR-D <- (CLEAR-G<=15, ERECTED<=0, LANES<=1.5, LOCATION<=2) [RHS<=0]` | #11392, #11433, #11464, #11569, #11612, #11709, #11822 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11300 `T-OR-D <- (CLEAR-G<=15, ERECTED<=2, LANES<=1.5, LOCATION<=1) [RHS<=0]` | #11348, #11511, #11717 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11863 `T-OR-D <- (ERECTED<=11, LENGTH<=30, TYPE<=4) [RHS<=0]` | #11305, #11306, #11317, #11332, #11333, #11340, #11386, #11422, #11470, #11504, #11505, #11555, #11607, #11669, #11714, #11722, #11728, #11731, #11758, #11772, #11803, #11808 | condizione ridondante × 22 |
| RHS=T-OR-D, soglia 0 | #11559 `T-OR-D <- (ERECTED<=9, LENGTH<=150, RIVER<=11, TYPE<=5) [RHS<=0]` | #11307, #11519, #11719, #11801 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11308 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=150, LOCATION<=15, SPAN<=5) [RHS<=0]` | #11356, #11601 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11309 `T-OR-D <- (CLEAR-G<=15, ERECTED<=15, LANES<=1.5, LENGTH<=150, REL-L<=1) [RHS<=0]` | #11346, #11347, #11398, #11582, #11906 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11310 `T-OR-D <- (ERECTED<=11, ID<=1, LOCATION<=4, REL-L<=1, RIVER<=13, SPAN<=5) [RHS<=0]` | #11311, #11784, #11904, #11945, #11946 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #11432 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=15, REL-L<=1) [RHS<=0]` | #11312, #11492, #11700, #11738, #11793, #11831 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11806 `T-OR-D <- (ERECTED<=5, LENGTH<=150, REL-L<=1, RIVER<=11) [RHS<=0]` | #11313, #11520, #11595, #11625, #11743 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #11315 `T-OR-D <- (ERECTED<=9, LENGTH<=150, LOCATION<=15, TYPE<=5) [RHS<=0]` | #11521, #11690, #11796, #12009 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11316 `T-OR-D <- (ERECTED<=11, LENGTH<=40, LOCATION<=15, TYPE<=6) [RHS<=0]` | #11323, #11383, #11410, #11411, #11434, #11512, #11516, #11562, #11572, #11576, #11723, #11979 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11321 `T-OR-D <- (ERECTED<=15, LENGTH<=150, LOCATION<=4, TYPE<=6) [RHS<=0]` | #11445, #11513, #11514, #11515, #11536, #11666, #11667, #11892 | condizione ridondante × 8 |
| RHS=T-OR-D, soglia 0 | #11322 `T-OR-D <- (ERECTED<=5, LENGTH<=150, LOCATION<=15, TYPE<=6) [RHS<=0]` | #11397, #11446, #11542, #11698 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11329 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=9, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=0]` | #11580, #11685, #11985, #11987, #11992 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11330 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=15, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=0]` | #11371, #11551 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11413 `T-OR-D <- (ERECTED<=13, LENGTH<=20, LOCATION<=15) [RHS<=0]` | #11336, #11379, #11414, #11498, #11499, #11500, #11535, #11557, #11658, #11661, #11662, #11725, #11810, #11829, #12005 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11337 `T-OR-D <- (ERECTED<=15, ID<=1, LENGTH<=100, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #11447, #11490, #11928, #11967 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11463 `T-OR-D <- (CLEAR-G<=15, ID<=1, LENGTH<=40, LOCATION<=15) [RHS<=0]` | #11341, #11613, #11880, #11941 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11345 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=40, RIVER<=13) [RHS<=0]` | #11763 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11349 `T-OR-D <- (CLEAR-G<=15, LENGTH<=40, LOCATION<=2, PURPOSE<=6) [RHS<=0]` | #11745, #11824 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11350 `T-OR-D <- (CLEAR-G<=15, LENGTH<=20, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #11442, #11537, #11787, #11885, #11947, #11998 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11746 `T-OR-D <- (ERECTED<=9, LENGTH<=150, LOCATION<=15, REL-L<=0) [RHS<=0]` | #11352, #11921 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11353 `T-OR-D <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=0]` | #11597, #11727, #11742, #11850, #11869 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11354 `T-OR-D <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #11409, #11438, #11503, #11895 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11665 `T-OR-D <- (ERECTED<=15, LENGTH<=0) [RHS<=0]` | #11359, #11360, #11361, #11440, #11841 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #11363 `T-OR-D <- (CLEAR-G<=15, ERECTED<=15, ID<=1, LENGTH<=100, RIVER<=11) [RHS<=0]` | #11393, #11399, #11425, #11450, #11642 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11364 `T-OR-D <- (LANES<=1.5, LOCATION<=0, REL-L<=1, SPAN<=15) [RHS<=0]` | #11881, #11900 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11614 `T-OR-D <- (ERECTED<=15, LENGTH<=30, REL-L<=1) [RHS<=0]` | #11367, #11368, #11369, #11375, #11416, #11494, #11543, #11585, #11586, #11751, #11802, #11804, #11805 | condizione ridondante × 13 |
| RHS=T-OR-D, soglia 0 | #11374 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=1) [RHS<=0]` | #11637 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11478 `T-OR-D <- (LANES<=1.5, LENGTH<=130, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=0]` | #11385, #11649, #11799, #12002 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11855 `T-OR-D <- (ERECTED<=2, LOCATION<=3, REL-L<=15, TYPE<=5) [RHS<=0]` | #11387, #11423, #11468, #11510, #11623, #11752 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #11508 `T-OR-D <- (LANES<=1.5, LENGTH<=50, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #11390, #11441, #11696, #11823 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11781 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=3, PURPOSE<=5, REL-L<=1) [RHS<=0]` | #11394, #11578, #11956 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11395 `T-OR-D <- (LENGTH<=40, RIVER<=1, TYPE<=4) [RHS<=0]` | #11455, #11493, #11564, #11634, #11643, #11702, #11765, #11794, #11951, #12016 | condizione ridondante × 10 |
| RHS=T-OR-D, soglia 0 | #11400 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=50, REL-L<=0) [RHS<=0]` | #11553, #11733, #11734, #11821, #11857, #11940 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11401 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=40, REL-L<=1) [RHS<=0]` | #11732, #11777 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11406 `T-OR-D <- (ERECTED<=3, LANES<=1.5, LOCATION<=3, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #11407, #11575, #11577, #11611, #11678, #11972 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11412 `T-OR-D <- (ERECTED<=9, LANES<=1.5, LENGTH<=150, LOCATION<=15, TYPE<=6) [RHS<=0]` | #11466, #11540, #11541, #11691, #11994 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11415 `T-OR-D <- (ERECTED<=15, LENGTH<=150, LOCATION<=2) [RHS<=0]` | #11462, #11517, #11593, #11670, #11783 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #11419 `T-OR-D <- (ERECTED<=4, LOCATION<=1, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #11452, #11476, #11591, #11712, #11931 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11533 `T-OR-D <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=130, LOCATION<=15, REL-L<=1) [RHS<=0]` | #11435, #11650, #11844, #11920 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11919 `T-OR-D <- (LANES<=1.5, LENGTH<=80, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #11436, #11651 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11439 `T-OR-D <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | #11526, #11838 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11453 `T-OR-D <- (LANES<=1.5, LENGTH<=150, RIVER<=1, TYPE<=4) [RHS<=0]` | #11583, #11766, #12000 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11457 `T-OR-D <- (LANES<=1.5, LENGTH<=130, RIVER<=1, TYPE<=5) [RHS<=0]` | #11695 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11616 `T-OR-D <- (ERECTED<=4, LENGTH<=80, REL-L<=1) [RHS<=0]` | #11460, #11479, #11518, #11594, #11617, #11618, #11671, #11748 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11495 `T-OR-D <- (ERECTED<=4, LENGTH<=150, REL-L<=1, SPAN<=5) [RHS<=0]` | #11461, #11529, #11606, #11713, #11837 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #11467 `T-OR-D <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6, REL-L<=0, RIVER<=15) [RHS<=0]` | #11509, #11539, #11870, #11894 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11739 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=6, SPAN<=15) [RHS<=0]` | #11484, #11507, #11570, #11795, #11825, #11845, #11961 | condizione ridondante × 5; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11657 `T-OR-D <- (LENGTH<=0, LOCATION<=15, PURPOSE<=6) [RHS<=0]` | #11485 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11486 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=50, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #11654, #11932 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11487 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=4, REL-L<=15, TYPE<=5) [RHS<=0]` | #11868 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11645 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=4) [RHS<=0]` | #11491, #11563, #11635, #11764, #11768, #11963, #11966, #11971 | condizione ridondante × 8 |
| RHS=T-OR-D, soglia 0 | #11506 `T-OR-D <- (ERECTED<=5, LANES<=1.5, LENGTH<=150, TYPE<=6) [RHS<=0]` | #11546, #11703 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11531 `T-OR-D <- (ERECTED<=5, LANES<=1.5, LENGTH<=20) [RHS<=0]` | #11660 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11760 `T-OR-D <- (ERECTED<=4, ID<=1, LENGTH<=150, TYPE<=5) [RHS<=0]` | #11534 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11544 `T-OR-D <- (LANES<=1.5, LENGTH<=150, REL-L<=1, TYPE<=4) [RHS<=0]` | #11547, #11549, #11706, #11918, #11934 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #11545 `T-OR-D <- (LANES<=1.5, LENGTH<=50, REL-L<=1, TYPE<=5) [RHS<=0]` | #11548, #11705, #11884 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11860 `T-OR-D <- (ERECTED<=5, LENGTH<=30, TYPE<=5) [RHS<=0]` | #11556, #11633, #11668, #11718, #11807, #12011 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #11561 `T-OR-D <- (ERECTED<=5, LENGTH<=150, RIVER<=11, TYPE<=6) [RHS<=0]` | #11639, #11652, #11834, #11980 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11566 `T-OR-D <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, LOCATION<=15, TYPE<=4) [RHS<=0]` | #11622, #11770 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11568 `T-OR-D <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=3, TYPE<=6) [RHS<=0]` | #11608, #11724 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11859 `T-OR-D <- (ERECTED<=1, LENGTH<=150, TYPE<=6) [RHS<=0]` | #11584, #11937, #11958, #12018 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11590 `T-OR-D <- (ERECTED<=2, LOCATION<=1, TYPE<=5) [RHS<=0]` | #11604, #11902 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11599 `T-OR-D <- (LENGTH<=40, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=0]` | #11707, #11852 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11600 `T-OR-D <- (LENGTH<=40, REL-L<=1, RIVER<=15, TYPE<=4) [RHS<=0]` | #11786, #11942 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11620 `T-OR-D <- (ERECTED<=9, LENGTH<=100, PURPOSE<=6, RIVER<=15, SPAN<=5, TYPE<=6) [RHS<=0]` | #11754 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11790 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=7, REL-L<=1, TYPE<=5) [RHS<=0]` | #11621 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11626 `T-OR-D <- (ERECTED<=1, ID<=1, LANES<=1.5, SPAN<=5, TYPE<=4) [RHS<=0]` | #11646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11638 `T-OR-D <- (ERECTED<=1, ID<=1, LOCATION<=4, REL-L<=15) [RHS<=0]` | #11883, #11981 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11641 `T-OR-D <- (ERECTED<=15, LANES<=1.5, LENGTH<=150, RIVER<=11, TYPE<=6) [RHS<=0]` | #11755, #11816 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11716 `T-OR-D <- (CLEAR-G<=15, ERECTED<=2, LANES<=1.5, LOCATION<=4, REL-L<=1) [RHS<=0]` | #11647 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11792 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=15, REL-L<=1, TYPE<=4) [RHS<=0]` | #11648, #12001 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11664 `T-OR-D <- (ERECTED<=13, LENGTH<=10) [RHS<=0]` | #11785, #11909, #11990 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11672 `T-OR-D <- (ERECTED<=15, LENGTH<=70, PURPOSE<=6, RIVER<=11, TYPE<=6) [RHS<=0]` | #11680, #11935 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11827 `T-OR-D <- (LANES<=1.5, LENGTH<=10, LOCATION<=4) [RHS<=0]` | #11679, #11726, #11911, #11926, #11927, #11959 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #11682 `T-OR-D <- (LANES<=1.5, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #11688 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11683 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=13) [RHS<=0]` | #11840 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11689 `T-OR-D <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=150, LOCATION<=8, TYPE<=6) [RHS<=0]` | #11779, #11836 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11774 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #11692, #11780 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11693 `T-OR-D <- (ERECTED<=13, LENGTH<=20, RIVER<=11) [RHS<=0]` | #11773, #11910 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #12010 `T-OR-D <- (CLEAR-G<=15, LENGTH<=20, LOCATION<=5, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #11711, #11955 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11730 `T-OR-D <- (ERECTED<=5, LENGTH<=150, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #11912 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11736 `T-OR-D <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #11949 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11737 `T-OR-D <- (CLEAR-G<=15, LENGTH<=30, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #11903 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11753 `T-OR-D <- (LENGTH<=40, MATERIAL<=4, RIVER<=1, TYPE<=5) [RHS<=0]` | #11891 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11761 `T-OR-D <- (ERECTED<=15, LENGTH<=50, REL-L<=1, RIVER<=15, TYPE<=5) [RHS<=0]` | #11771, #11914 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11762 `T-OR-D <- (ERECTED<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #11853, #11983 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #12014 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=7, TYPE<=4) [RHS<=0]` | #11767, #11898, #11999 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #12015 `T-OR-D <- (LANES<=1.5, LENGTH<=130, LOCATION<=4, TYPE<=5) [RHS<=0]` | #11769, #11813 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11775 `T-OR-D <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6, RIVER<=15, SPAN<=5, TYPE<=5) [RHS<=0]` | #11915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11788 `T-OR-D <- (CLEAR-G<=15, LENGTH<=30, REL-L<=1, TYPE<=5) [RHS<=0]` | #11871 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11997 `T-OR-D <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=2) [RHS<=0]` | #11798, #11814, #11899 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11861 `T-OR-D <- (ERECTED<=3, LENGTH<=150, TYPE<=5) [RHS<=0]` | #11800, #11876, #11888, #11889, #11890, #11976, #12019 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #11812 `T-OR-D <- (ERECTED<=3, LOCATION<=4, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=0]` | #11832, #11922 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11846 `T-OR-D <- (CLEAR-G<=15, LENGTH<=20, LOCATION<=4, SPAN<=5) [RHS<=0]` | #11887 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11849 `T-OR-D <- (ID<=2, LANES<=1.5, LENGTH<=150, LOCATION<=7, TYPE<=5) [RHS<=0]` | #11989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11854 `T-OR-D <- (ERECTED<=2, LOCATION<=7, REL-L<=1, TYPE<=4) [RHS<=0]` | #11874 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11886 `T-OR-D <- (LENGTH<=40, LOCATION<=2, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #11924, #11962 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #12004 `T-OR-D <- (ID<=1, LENGTH<=10, LOCATION<=7) [RHS<=0]` | #11893, #11948 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11930 `T-OR-D <- (ERECTED<=0, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #12017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #12013 `T-OR-D <- (CLEAR-G<=15, LENGTH<=10, TYPE<=5) [RHS<=0]` | #11939, #11964 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 5 | #12022 `MATERIAL <- (ERECTED<=6, LOCATION<=14) [RHS<=5]` | #12021 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #12024 `MATERIAL <- (T-OR-D<=15) [RHS<=5]` | #12025, #12028 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12200 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #12041, #12140 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12348 `MATERIAL <- (ERECTED<=13, LENGTH<=0) [RHS<=3]` | #12043, #12234, #12336 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12104 `MATERIAL <- (LANES<=1.5, LOCATION<=0, REL-L<=0, SPAN<=5) [RHS<=3]` | #12046, #12094, #12185, #12186, #12365, #12498, #12583 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 3 | #12469 `MATERIAL <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=6, SPAN<=5) [RHS<=3]` | #12047, #12092, #12105, #12240, #12307, #12471 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #12049 `MATERIAL <- (ERECTED<=13, LENGTH<=150, LOCATION<=6, PURPOSE<=7, REL-L<=15) [RHS<=3]` | #12054, #12080, #12117, #12157, #12231, #12237, #12265, #12436, #12490, #12507 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12172 `MATERIAL <- (ERECTED<=15, LANES<=0.9, LENGTH<=70, LOCATION<=15) [RHS<=3]` | #12052, #12325, #12563 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12055 `MATERIAL <- (ERECTED<=15, LENGTH<=70, PURPOSE<=6, RIVER<=11) [RHS<=3]` | #12053, #12067, #12072, #12075, #12116, #12126, #12132, #12134, #12141, #12171, #12190, #12193, #12195, #12226, #12229, #12247, #12248, #12258, #12289, #12292, #12299, #12316, #12317, #12330, #12395, #12398, #12440, #12442, #12481, #12482, #12491, #12510, #12518, #12526, #12538, #12554, #12564, #12584 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=MATERIAL, soglia 3 | #12059 `MATERIAL <- (ERECTED<=12, ID<=1, LANES<=0.9, LENGTH<=150) [RHS<=3]` | #12461 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12060 `MATERIAL <- (ERECTED<=13, ID<=1, LANES<=0.9, LENGTH<=140) [RHS<=3]` | #12494 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12091 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #12062, #12199, #12255, #12361, #12594 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #12065 `MATERIAL <- (ERECTED<=15, ID<=1, LANES<=1.5, LENGTH<=70, LOCATION<=15) [RHS<=3]` | #12301, #12352, #12529 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12297 `MATERIAL <- (ERECTED<=10, LENGTH<=40, REL-L<=0) [RHS<=3]` | #12068, #12445 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12339 `MATERIAL <- (ID<=1, LENGTH<=40, LOCATION<=10, SPAN<=3) [RHS<=3]` | #12069, #12149, #12150, #12198, #12203, #12244, #12245, #12249, #12250, #12260, #12264, #12309, #12320, #12340, #12342, #12343, #12344, #12353, #12381, #12418, #12466, #12474, #12475, #12531, #12547, #12550, #12551, #12552, #12595 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 3 | #12206 `MATERIAL <- (ERECTED<=10, LENGTH<=110, REL-L<=0, SPAN<=5) [RHS<=3]` | #12073, #12154, #12306, #12332, #12439 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12074 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=3) [RHS<=3]` | #12084, #12308, #12465, #12480, #12488, #12499, #12500, #12582 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12076 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, REL-L<=0) [RHS<=3]` | #12148, #12204 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12345 `MATERIAL <- (ERECTED<=13, LENGTH<=110, PURPOSE<=6, RIVER<=11, TYPE<=7) [RHS<=3]` | #12079, #12589 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12082 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, RIVER<=11, TYPE<=4) [RHS<=3]` | #12201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12146 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, REL-L<=1, RIVER<=11) [RHS<=3]` | #12096, #12098, #12145, #12220, #12312, #12501, #12502, #12503, #12514, #12534 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #12252 `MATERIAL <- (LANES<=1.5, LENGTH<=140, REL-L<=0, RIVER<=11, TYPE<=7) [RHS<=3]` | #12097, #12268, #12433 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12509 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=150, RIVER<=11) [RHS<=3]` | #12100, #12267, #12390 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12207 `MATERIAL <- (ERECTED<=13, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #12102, #12103, #12121, #12122, #12123, #12124, #12131, #12133, #12155, #12184, #12189, #12228, #12256, #12257, #12275, #12291, #12298, #12324, #12394, #12397, #12456, #12493, #12571, #12573, #12574, #12575, #12578 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=MATERIAL, soglia 3 | #12239 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=3]` | #12107 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12422 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=3]` | #12111, #12513 | sbilanciata × 2 |
| RHS=MATERIAL, soglia 3 | #12114 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, SPAN<=3) [RHS<=3]` | #12449 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12322 `MATERIAL <- (CLEAR-G<=15, ID<=2, LANES<=1.5, LENGTH<=150, RIVER<=11) [RHS<=3]` | #12115, #12282, #12319 | sbilanciata × 3 |
| RHS=MATERIAL, soglia 3 | #12569 `MATERIAL <- (CLEAR-G<=15, LENGTH<=50, PURPOSE<=6, REL-L<=15, SPAN<=3) [RHS<=3]` | #12119, #12273, #12570 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #12120 `MATERIAL <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=20) [RHS<=3]` | #12296, #12453 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12127 `MATERIAL <- (CLEAR-G<=15, ERECTED<=4, LENGTH<=150, LOCATION<=7) [RHS<=3]` | #12130, #12194, #12553 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12468 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=2, SPAN<=5) [RHS<=3]` | #12138, #12139 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12147 `MATERIAL <- (ERECTED<=15, LOCATION<=1, PURPOSE<=6, TYPE<=15) [RHS<=3]` | #12485, #12542, #12592 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #12151 `MATERIAL <- (ERECTED<=13, LENGTH<=20, PURPOSE<=7) [RHS<=3]` | #12152 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12165 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=30) [RHS<=3]` | #12496 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12173 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=150, LOCATION<=15) [RHS<=3]` | #12520 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12460 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=120) [RHS<=3]` | #12178, #12371, #12540 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12585 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=14) [RHS<=3]` | #12181, #12448 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12197 `MATERIAL <- (ERECTED<=13, LENGTH<=110, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=3]` | #12546, #12558 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12214 `MATERIAL <- (ERECTED<=13, ID<=1, LENGTH<=110, LOCATION<=10) [RHS<=3]` | #12376, #12559 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12235 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=140) [RHS<=3]` | #12217, #12236, #12463, #12566, #12567, #12568 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #12269 `MATERIAL <- (LANES<=1.5, LENGTH<=90, LOCATION<=15, PURPOSE<=6, REL-L<=0) [RHS<=3]` | #12219, #12230, #12314, #12315, #12434 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12305 `MATERIAL <- (ERECTED<=15, LENGTH<=150, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=3]` | #12232, #12414, #12415 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12233 `MATERIAL <- (ERECTED<=3, LANES<=1.5, LENGTH<=80) [RHS<=3]` | #12326, #12450, #12487 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12467 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=6, SPAN<=3) [RHS<=3]` | #12241, #12391, #12421 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12242 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=14, PURPOSE<=6) [RHS<=3]` | #12243 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12587 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=8) [RHS<=3]` | #12270, #12417, #12432, #12447, #12457, #12505, #12512 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 3 | #12274 `MATERIAL <- (LENGTH<=130, LOCATION<=7, PURPOSE<=6, REL-L<=0, SPAN<=5) [RHS<=3]` | #12539 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12374 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, SPAN<=5) [RHS<=3]` | #12293 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12367 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=1, TYPE<=6) [RHS<=3]` | #12300, #12310, #12311, #12473, #12544, #12580 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #12304 `MATERIAL <- (ERECTED<=13, LENGTH<=150, PURPOSE<=6, RIVER<=11, SPAN<=5, TYPE<=7) [RHS<=3]` | #12545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12318 `MATERIAL <- (ERECTED<=7, LENGTH<=150, LOCATION<=11, PURPOSE<=6, RIVER<=11) [RHS<=3]` | #12346 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12323 `MATERIAL <- (LENGTH<=110, LOCATION<=7, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=3]` | #12504 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12337 `MATERIAL <- (ERECTED<=13, LANES<=1.5, LENGTH<=140, SPAN<=3) [RHS<=3]` | #12338 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12349 `MATERIAL <- (ERECTED<=5, LENGTH<=30) [RHS<=3]` | #12483 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12354 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=150, LOCATION<=10, RIVER<=11, SPAN<=5) [RHS<=3]` | #12385, #12387 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12355 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=1) [RHS<=3]` | #12472, #12543, #12579 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12408 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, REL-L<=0) [RHS<=3]` | #12581, #12599 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #12603 `MATERIAL <- (CLEAR-G<=15, ID<=2, LENGTH<=150, PURPOSE<=6, RIVER<=11, TYPE<=5) [RHS<=0]` | #12818, #13161 | sbilanciata × 2 |
| RHS=MATERIAL, soglia 0 | #12744 `MATERIAL <- (LENGTH<=130, PURPOSE<=6, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=0]` | #12604, #12652, #12669, #12679, #12736, #12750, #12751, #12759, #12762, #12763, #12786, #12789, #12828, #12831, #12859, #12925, #12949, #12950, #12971, #12973, #12975, #12993, #12996, #13017, #13024, #13050, #13052, #13055, #13065, #13066, #13082, #13083, #13084, #13103, #13104, #13106, #13142, #13221, #13243, #13245, #13246, #13284, #13305, #13334, #13335, #13336, #13344, #13372, #13388, #13409, #13418, #13429, #13466, #13467 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 18 |
| RHS=MATERIAL, soglia 0 | #12719 `MATERIAL <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #12606, #12629, #12630, #12631, #12632, #12633, #12636, #12640, #12642, #12677, #12680, #12697, #12752, #12753, #12760, #12761, #12764, #12766, #12793, #12809, #12810, #12817, #12840, #12842, #12848, #12861, #12889, #12890, #12892, #12894, #12905, #12911, #12954, #12955, #12965, #12972, #12998, #12999, #13010, #13039, #13049, #13053, #13057, #13068, #13074, #13088, #13089, #13107, #13110, #13113, #13143, #13185, #13188, #13215, #13441, #13442, #13457, #13477 | condizione ridondante × 52; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=MATERIAL, soglia 0 | #12610 `MATERIAL <- (ERECTED<=0, LENGTH<=150, SPAN<=3) [RHS<=0]` | #12920, #13064 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12611 `MATERIAL <- (ERECTED<=1, LENGTH<=110, SPAN<=3) [RHS<=0]` | #12795, #13123 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13218 `MATERIAL <- (ERECTED<=12, LENGTH<=150, REL-L<=0, RIVER<=11, TYPE<=5) [RHS<=0]` | #12612, #12976, #13219, #13371, #13473, #13475 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12622 `MATERIAL <- (CLEAR-G<=15, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #12623, #12885, #12886, #13375, #13390 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #12624 `MATERIAL <- (ERECTED<=13, ID<=1, LENGTH<=110, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #13080, #13196, #13448 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12732 `MATERIAL <- (LENGTH<=20, LOCATION<=15, SPAN<=3, TYPE<=4) [RHS<=0]` | #12625, #12658, #12675, #12676, #12687, #12735, #12776, #12813, #12834, #12835, #12836, #12857, #12874, #12917, #12918, #12919, #12964, #13008, #13041, #13095, #13096, #13097, #13098, #13137, #13164, #13167, #13222, #13223, #13244, #13266, #13299, #13300, #13309, #13405, #13406, #13407 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12626 `MATERIAL <- (LENGTH<=20, RIVER<=11, SPAN<=3, T-OR-D<=15, TYPE<=5) [RHS<=0]` | #13312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12826 `MATERIAL <- (ERECTED<=1, LENGTH<=150, LOCATION<=7) [RHS<=0]` | #12638, #12639, #12703, #12707, #12802, #12906, #12909 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #13331 `MATERIAL <- (ERECTED<=1, LENGTH<=110, TYPE<=5) [RHS<=0]` | #12646, #12839 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #12823 `MATERIAL <- (ERECTED<=0, LENGTH<=150, LOCATION<=15) [RHS<=0]` | #12648, #13029, #13091, #13127 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13379 `MATERIAL <- (LANES<=1.5, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #12650, #13224, #13470 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12827 `MATERIAL <- (LANES<=1.5, LENGTH<=150, LOCATION<=15, REL-L<=1, SPAN<=5, TYPE<=5) [RHS<=0]` | #12651, #12737, #13373, #13387, #13422 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12745 `MATERIAL <- (LENGTH<=110, PURPOSE<=6, REL-L<=0, RIVER<=11, TYPE<=5) [RHS<=0]` | #12653, #12788, #12791, #12947, #12948, #13302, #13386, #13417 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 0 | #12656 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #12968 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12659 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=4, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #12662 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12660 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, LOCATION<=13, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #13345 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12664 `MATERIAL <- (ERECTED<=6, ID<=1, LANES<=0.9, LENGTH<=150, LOCATION<=15) [RHS<=0]` | #13425 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12681 `MATERIAL <- (ERECTED<=7, LENGTH<=20, PURPOSE<=7, REL-L<=15) [RHS<=0]` | #13071 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12684 `MATERIAL <- (ERECTED<=13, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #12741, #13225 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12833 `MATERIAL <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=0]` | #12686, #12897 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #13119 `MATERIAL <- (ERECTED<=10, LENGTH<=80, REL-L<=0, TYPE<=5) [RHS<=0]` | #12695, #12838, #12893, #13144, #13472, #13474 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #13028 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #12699, #12830 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #12862 `MATERIAL <- (ERECTED<=6, LANES<=0.9, LENGTH<=150, LOCATION<=15) [RHS<=0]` | #12700, #12756, #13259, #13382 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13131 `MATERIAL <- (ERECTED<=12, LENGTH<=150, PURPOSE<=6, RIVER<=11, TYPE<=5) [RHS<=0]` | #12701, #12882 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #12706 `MATERIAL <- (ERECTED<=13, LENGTH<=150, LOCATION<=6, TYPE<=5) [RHS<=0]` | #12814, #12816, #12959, #12961, #13251, #13391 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #12713 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #13006, #13330 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12924 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, PURPOSE<=6, RIVER<=11, TYPE<=4) [RHS<=0]` | #12738, #12740, #13374 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #12994 `MATERIAL <- (LANES<=1.5, LENGTH<=140, REL-L<=0, RIVER<=11, TYPE<=5) [RHS<=0]` | #12739, #13249 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13480 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, TYPE<=5) [RHS<=0]` | #12742 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12778 `MATERIAL <- (ERECTED<=6, LANES<=1.5, LENGTH<=150, REL-L<=15, SPAN<=3) [RHS<=0]` | #12746, #12782, #12808, #13357 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12780 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=140, REL-L<=1, SPAN<=5) [RHS<=0]` | #12747, #12749, #12781, #12807, #12847, #12869, #12870, #13159 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #13163 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=1, TYPE<=5) [RHS<=0]` | #12757, #12758, #12977, #12979, #12981, #13069, #13079, #13229, #13230, #13314 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 0 | #12768 `MATERIAL <- (ERECTED<=6, LANES<=0.9, LENGTH<=150, REL-L<=15) [RHS<=0]` | #12941, #12944 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12770 `MATERIAL <- (ERECTED<=7, LANES<=0.9, LENGTH<=150, REL-L<=1) [RHS<=0]` | #12901, #13013 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #12777 `MATERIAL <- (LANES<=1.5, LENGTH<=150, REL-L<=15, SPAN<=5, TYPE<=3) [RHS<=0]` | #13271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12787 `MATERIAL <- (LANES<=1.5, LOCATION<=0, REL-L<=0, TYPE<=3) [RHS<=0]` | #12895, #12916, #12988, #13380, #13471 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12794 `MATERIAL <- (CLEAR-G<=15, ERECTED<=0, LENGTH<=150) [RHS<=0]` | #13378, #13438 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #13160 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #12796, #13286 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #12815 `MATERIAL <- (ERECTED<=15, LANES<=1.5, LENGTH<=150, LOCATION<=15, TYPE<=5) [RHS<=0]` | #13234 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13003 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=14, TYPE<=5) [RHS<=0]` | #12829 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12832 `MATERIAL <- (ERECTED<=13, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #12992 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12995 `MATERIAL <- (LANES<=1.5, LENGTH<=150, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=0]` | #12846, #12970, #13227, #13248 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13426 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=30, TYPE<=5) [RHS<=0]` | #12879, #13242, #13276, #13277 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #13415 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=130, TYPE<=5) [RHS<=0]` | #12880, #13170, #13416 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12900 `MATERIAL <- (ERECTED<=13, LANES<=1.5, LENGTH<=150, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #12888, #13012, #13204 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12943 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=150, TYPE<=5) [RHS<=0]` | #13232, #13233 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #12945 `MATERIAL <- (ERECTED<=13, LANES<=1.5, LENGTH<=40, TYPE<=5) [RHS<=0]` | #13045, #13046, #13349, #13482 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12946 `MATERIAL <- (ERECTED<=15, LANES<=1.5, LENGTH<=150, TYPE<=3) [RHS<=0]` | #13358 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12953 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=7, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #13141 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13180 `MATERIAL <- (ERECTED<=10, LENGTH<=110, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #12957, #13126 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #13116 `MATERIAL <- (ERECTED<=13, LENGTH<=70, REL-L<=0, TYPE<=5) [RHS<=0]` | #12958, #12967, #12974, #13004, #13037, #13048, #13051, #13056, #13067, #13070, #13105, #13109, #13111, #13130, #13181, #13183, #13235, #13236, #13252, #13263, #13279, #13280, #13281, #13282, #13304, #13337, #13338, #13341, #13342, #13343, #13359, #13361, #13363, #13428, #13456, #13465 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12969 `MATERIAL <- (LANES<=1.5, LENGTH<=90, LOCATION<=15, PURPOSE<=6, REL-L<=15, TYPE<=4) [RHS<=0]` | #13347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12989 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=7, RIVER<=11, SPAN<=5) [RHS<=0]` | #12978, #12980, #13228, #13455 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12985 `MATERIAL <- (ERECTED<=2, LANES<=0.9, LENGTH<=150) [RHS<=0]` | #12986, #13122, #13296, #13453 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=MATERIAL, soglia 0 | #12987 `MATERIAL <- (ERECTED<=2, LANES<=1.5, LENGTH<=80) [RHS<=0]` | #13353, #13447, #13449 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #13002 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=4, TYPE<=5) [RHS<=0]` | #13226, #13247 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13058 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #13011 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13085 `MATERIAL <- (ERECTED<=15, LANES<=1.5, LENGTH<=150, RIVER<=11, TYPE<=5) [RHS<=0]` | #13125, #13272, #13392 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13140 `MATERIAL <- (ERECTED<=1, LENGTH<=150, RIVER<=11) [RHS<=0]` | #13092, #13381, #13443 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #13182 `MATERIAL <- (ERECTED<=4, LENGTH<=110, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #13112, #13129 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #13120 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=130, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #13121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13189 `MATERIAL <- (ERECTED<=1, LOCATION<=7, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #13174, #13190 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13478 `MATERIAL <- (LENGTH<=20, REL-L<=15, SPAN<=3, TYPE<=3) [RHS<=0]` | #13270 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13275 `MATERIAL <- (CLEAR-G<=15, ERECTED<=4, LENGTH<=110, PURPOSE<=6) [RHS<=0]` | #13351 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13489 `SPAN <- (CLEAR-G<=15, LANES<=0.9, LOCATION<=0, T-OR-D<=15, TYPE<=7) [RHS<=6]` | #13503, #13553, #13565, #13594, #13596, #13610, #13678, #13696 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #13563 `SPAN <- (ERECTED<=15, ID<=1, LOCATION<=3, MATERIAL<=2, PURPOSE<=3, REL-L<=0) [RHS<=6]` | #13491, #13549, #13581, #13600, #13603, #13606, #13607, #13633, #13639, #13653, #13669 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #13515 `SPAN <- (LENGTH<=40, LOCATION<=15, REL-L<=0) [RHS<=6]` | #13493, #13569 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13498 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=1) [RHS<=6]` | #13618, #13619 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13499 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=1) [RHS<=6]` | #13699 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13505 `SPAN <- (LENGTH<=40, PURPOSE<=6, RIVER<=11) [RHS<=6]` | #13558, #13559, #13595, #13714, #13715 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #13629 `SPAN <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=15) [RHS<=6]` | #13507, #13561, #13562, #13574, #13635, #13671 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13508 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=3, MATERIAL<=2, REL-L<=15) [RHS<=6]` | #13518, #13526, #13551, #13591, #13674, #13676, #13683 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #13509 `SPAN <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #13529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13512 `SPAN <- (ERECTED<=15, LENGTH<=80, RIVER<=13) [RHS<=6]` | #13532, #13533, #13642, #13643 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=SPAN, soglia 6 | #13613 `SPAN <- (LENGTH<=140, LOCATION<=1) [RHS<=6]` | #13513, #13614, #13717 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13525 `SPAN <- (ERECTED<=9, LENGTH<=90, TYPE<=5) [RHS<=6]` | #13655 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13576 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=2, RIVER<=13, T-OR-D<=15) [RHS<=6]` | #13527, #13550, #13590, #13673 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #13560 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #13534, #13573, #13644 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #13632 `SPAN <- (ID<=1, LOCATION<=3, PURPOSE<=3, REL-L<=0, RIVER<=11, TYPE<=7) [RHS<=6]` | #13542, #13608, #13637 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #13564 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #13571 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13584 `SPAN <- (ERECTED<=15, ID<=3, LENGTH<=80, TYPE<=7) [RHS<=6]` | #13702, #13703 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #13588 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=2, T-OR-D<=15) [RHS<=6]` | #13592, #13604, #13682, #13724 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #13623 `SPAN <- (ERECTED<=6, LANES<=1.5, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #13627, #13685 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13657 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=3, REL-L<=1, RIVER<=13) [RHS<=6]` | #13658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13667 `SPAN <- (ID<=1, LANES<=1.5, LOCATION<=1, PURPOSE<=6, TYPE<=7) [RHS<=6]` | #13680 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13670 `SPAN <- (LENGTH<=140, LOCATION<=2, RIVER<=13) [RHS<=6]` | #13707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13693 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=3, REL-L<=1) [RHS<=6]` | #13694, #13701 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13722 `SPAN <- (ERECTED<=9, LENGTH<=80) [RHS<=6]` | #13723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 4 | #13731 `SPAN <- (ERECTED<=2, LENGTH<=70, REL-L<=1) [RHS<=4]` | #13727, #13730, #13732 | condizione ridondante × 3 |
| RHS=SPAN, soglia 0 | #13952 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=0, TYPE<=7) [RHS<=0]` | #13749, #13750, #13809, #13815, #13904, #13909, #14063, #14086, #14176, #14193 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #14200 `SPAN <- (ERECTED<=2, LENGTH<=10) [RHS<=0]` | #13758, #13781, #13798, #13799, #13816, #13833, #13834, #13920, #13955, #13962, #13991, #13993, #14033, #14056, #14057, #14058, #14093, #14095, #14110, #14134, #14160 | condizione ridondante × 21 |
| RHS=SPAN, soglia 0 | #14201 `SPAN <- (ERECTED<=3, LENGTH<=0) [RHS<=0]` | #13782, #13878, #14096, #14145, #14188 | condizione ridondante × 5 |
| RHS=SPAN, soglia 0 | #13797 `SPAN <- (CLEAR-G<=15, ERECTED<=6, LANES<=1.5, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #13868, #13869, #13892, #13915, #13916, #13982, #13995, #14025, #14101 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=SPAN, soglia 0 | #13896 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=12, T-OR-D<=15) [RHS<=0]` | #14060, #14154 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #14138 `SPAN <- (CLEAR-G<=15, ID<=1, LENGTH<=0, TYPE<=5) [RHS<=0]` | #13980, #14009 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #13989 `SPAN <- (CLEAR-G<=15, ID<=1, LENGTH<=0, LOCATION<=15) [RHS<=0]` | #14144 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #14097 `SPAN <- (ERECTED<=7, LANES<=0.9, LENGTH<=0) [RHS<=0]` | #14161 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14205 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #14435, #14446 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14206 `REL-L <- (CLEAR-G<=15, LENGTH<=10, RIVER<=11) [RHS<=2]` | #14207, #14208, #14220, #14225, #14226, #14237, #14241, #14242, #14263, #14264, #14280, #14281, #14282, #14288, #14290, #14329, #14330, #14373, #14438, #14449, #14452, #14453, #14495, #14504, #14528, #14560 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 2 | #14211 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14292 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=11, SPAN<=15) [RHS<=2]` | #14212, #14244, #14272, #14297, #14356 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #14324 `REL-L <- (ERECTED<=2, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=2]` | #14216, #14255, #14434, #14471 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #14350 `REL-L <- (ID<=1, LENGTH<=150, TYPE<=4) [RHS<=2]` | #14217 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14221 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #14222, #14228, #14289, #14360, #14443, #14565 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14410 `REL-L <- (LANES<=1.5, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #14223, #14306, #14463 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14224 `REL-L <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #14227, #14419, #14420, #14545, #14546 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14231 `REL-L <- (ERECTED<=5, LENGTH<=150, RIVER<=11) [RHS<=2]` | #14270, #14346, #14389, #14457 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #14239 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14236, #14285, #14321, #14327, #14354, #14470, #14535 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #14340 `REL-L <- (LENGTH<=110, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #14238, #14240, #14286, #14311, #14388, #14473, #14494, #14508, #14558 | condizione ridondante × 9 |
| RHS=REL-L, soglia 2 | #14243 `REL-L <- (ERECTED<=15, LENGTH<=70, PURPOSE<=7, RIVER<=11) [RHS<=2]` | #14295, #14307, #14401, #14472, #14480, #14492, #14493 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14385 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #14247, #14266, #14332, #14339, #14361, #14397, #14426, #14478, #14521, #14522 | condizione ridondante × 10 |
| RHS=REL-L, soglia 2 | #14386 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=11, SPAN<=15) [RHS<=2]` | #14248 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14251 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=12, T-OR-D<=15, TYPE<=7) [RHS<=2]` | #14258, #14406, #14517 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #14260 `REL-L <- (ERECTED<=8, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14252, #14371 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14294 `REL-L <- (ERECTED<=15, SPAN<=5, TYPE<=4) [RHS<=2]` | #14254, #14313, #14482 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14418 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=110, LOCATION<=13) [RHS<=2]` | #14262 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14399 `REL-L <- (CLEAR-G<=15, LANES<=1.5, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14267 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14383 `REL-L <- (ERECTED<=15, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #14269, #14537 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14398 `REL-L <- (ID<=1, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #14274, #14422, #14423, #14444, #14465, #14531, #14536 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14278 `REL-L <- (ERECTED<=2, LOCATION<=15, PURPOSE<=6, SPAN<=15) [RHS<=2]` | #14552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14287 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14479 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14533 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=13, SPAN<=15) [RHS<=2]` | #14293 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14519 `REL-L <- (ERECTED<=0, LOCATION<=4) [RHS<=2]` | #14296, #14506, #14548, #14549 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #14299 `REL-L <- (ERECTED<=15, LANES<=1.5, LENGTH<=70, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14466 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14314 `REL-L <- (CLEAR-G<=15, LENGTH<=70, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14429 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14316, #14338 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14317 `REL-L <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #14318, #14481, #14559 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14436 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #14334 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14430 `REL-L <- (LANES<=1.5, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14337, #14511 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14347 `REL-L <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=150, LOCATION<=13) [RHS<=2]` | #14448, #14491, #14551 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #14348 `REL-L <- (LENGTH<=30, PURPOSE<=6, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14416, #14509, #14529 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14427 `REL-L <- (CLEAR-G<=15, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #14349, #14428 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14353 `REL-L <- (LENGTH<=40, RIVER<=11, TYPE<=5) [RHS<=2]` | #14437 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14411 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=2]` | #14357, #14484 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14432 `REL-L <- (ERECTED<=15, RIVER<=11, SPAN<=15, TYPE<=4) [RHS<=2]` | #14362 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14364 `REL-L <- (ERECTED<=7, ID<=1, LENGTH<=150, RIVER<=11) [RHS<=2]` | #14440, #14512, #14541 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14381 `REL-L <- (ERECTED<=4, LENGTH<=150, LOCATION<=13) [RHS<=2]` | #14370 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14395 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=11, SPAN<=15) [RHS<=2]` | #14550 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14396 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=15, PURPOSE<=6, SPAN<=15) [RHS<=2]` | #14499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14402 `REL-L <- (CLEAR-G<=15, LENGTH<=20, SPAN<=5, T-OR-D<=15, TYPE<=7) [RHS<=2]` | #14514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14407 `REL-L <- (CLEAR-G<=15, LENGTH<=30, PURPOSE<=6, T-OR-D<=15) [RHS<=2]` | #14486 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14498 `REL-L <- (ERECTED<=15, LOCATION<=15, SPAN<=15, TYPE<=4) [RHS<=2]` | #14489 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14496 `REL-L <- (ID<=2, LENGTH<=30, PURPOSE<=6, RIVER<=11) [RHS<=2]` | #14525, #14530 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14556 `REL-L <- (LANES<=1.5, MATERIAL<=4, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=2]` | #14500 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14507 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=15) [RHS<=2]` | #14513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14572 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, T-OR-D<=15, TYPE<=5) [RHS<=1]` | #14775, #15022 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14724 `REL-L <- (ERECTED<=13, LANES<=1.5, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #14576, #14577, #14675, #14796, #14797, #14798, #14892, #14893, #14964, #14977, #14980, #14981, #14983, #14984, #15118, #15119, #15152, #15154 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 1 | #14792 `REL-L <- (ID<=1, LENGTH<=0, TYPE<=5) [RHS<=1]` | #14595, #14596, #14598, #14609, #14630, #14631, #14656, #14723, #14742, #14743, #14751, #14766, #14767, #14768, #14777, #14873, #14922, #14925, #14934, #14952, #14967, #15023, #15024, #15025, #15036, #15061, #15078, #15106, #15117 | condizione ridondante × 29 |
| RHS=REL-L, soglia 1 | #14658 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=11, SPAN<=15, TYPE<=5) [RHS<=1]` | #14604, #14608, #14661, #14662, #14781, #14782, #14872, #14937, #15039, #15041, #15057 | condizione ridondante × 11 |
| RHS=REL-L, soglia 1 | #14802 `REL-L <- (ERECTED<=2, ID<=1, LENGTH<=150, RIVER<=11) [RHS<=1]` | #14610, #14678, #14704, #14736, #14851, #14949, #15027, #15042 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14999 `REL-L <- (ERECTED<=0, LANES<=1.5, LOCATION<=4, T-OR-D<=15) [RHS<=1]` | #14660, #14682, #14803, #14840, #14876, #14914, #15004, #15031, #15079, #15112 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14832 `REL-L <- (ERECTED<=15, LANES<=1.5, LENGTH<=90, PURPOSE<=6, T-OR-D<=15, TYPE<=4) [RHS<=1]` | #14754, #14833, #14849, #15100, #15101, #15153 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #14793 `REL-L <- (ID<=1, LENGTH<=10, T-OR-D<=15, TYPE<=5) [RHS<=1]` | #14770, #14800, #14874, #14966, #14968 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #14924 `REL-L <- (LENGTH<=0, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=1]` | #14804, #14841, #14988, #15003, #15019 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #14819 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=1]` | #14936, #14939, #14986, #14987, #15010, #15055, #15088 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15933 `REL-L <- (ID<=1, LENGTH<=40, PURPOSE<=6, RIVER<=13, TYPE<=5) [RHS<=0]` | #15162, #15251, #15278, #15336, #15379, #15646, #15902, #15959, #15960, #15967, #16153 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #15169 `REL-L <- (ID<=1, LENGTH<=0, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #15277, #15301, #15368, #15369, #15478, #15542, #15545, #15740, #15741, #15760, #15763, #15801, #15802, #15837, #15848, #15964, #15979, #15988, #15998, #15999, #16004, #16006, #16010, #16065, #16067, #16068, #16078, #16123, #16124, #16176 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15480 `REL-L <- (ERECTED<=0, LANES<=1.5, LOCATION<=9, PURPOSE<=6, T-OR-D<=15) [RHS<=0]` | #15205, #15441, #15516, #15517, #15817, #15915 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15554 `REL-L <- (ERECTED<=2, ID<=1, LENGTH<=150, LOCATION<=10) [RHS<=0]` | #15246, #15559, #15721, #15722, #15883, #15962, #16160 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #15539 `REL-L <- (LENGTH<=0, PURPOSE<=6, SPAN<=3, TYPE<=5) [RHS<=0]` | #15612, #15684, #16000, #16005, #16125, #16128 | condizione ridondante × 6 |
| RHS=REL-L, soglia 0 | #15789 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #15627, #15790 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #16213 `TYPE <- (ERECTED<=6, LOCATION<=14) [RHS<=8]` | #16212 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #16215 `TYPE <- (T-OR-D<=15) [RHS<=8]` | #16218, #16231 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #16220 `TYPE <- (ID<=1, LOCATION<=3, REL-L<=0) [RHS<=8]` | #16223 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #16222 `TYPE <- (ERECTED<=15, ID<=2, LOCATION<=14) [RHS<=8]` | #16229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16287 `TYPE <- (LANES<=1.5, LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=11) [RHS<=7]` | #16232, #16288, #16289, #16308, #16393, #16472, #16688, #16689 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #16275 `TYPE <- (CLEAR-G<=15, LENGTH<=70, REL-L<=0, RIVER<=1) [RHS<=7]` | #16234, #16313, #16340, #16355, #16370, #16373, #16412, #16473, #16528, #16667 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #16539 `TYPE <- (LENGTH<=30, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #16235, #16268, #16647, #16654, #16673, #16722 | condizione ridondante × 6 |
| RHS=TYPE, soglia 7 | #16237 `TYPE <- (ID<=1, LENGTH<=140, RIVER<=11, SPAN<=5) [RHS<=7]` | #16362, #16386, #16414, #16675, #16676, #16695 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #16381 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=7]` | #16238, #16382, #16408, #16409, #16410, #16489, #16703 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16251 `TYPE <- (ERECTED<=11, LENGTH<=70, RIVER<=11) [RHS<=7]` | #16241, #16261, #16263, #16405, #16448, #16477, #16478, #16518, #16526, #16561, #16577, #16702, #16739, #16755 | condizione ridondante × 14 |
| RHS=TYPE, soglia 7 | #16351 `TYPE <- (LENGTH<=70, LOCATION<=15, PURPOSE<=6, REL-L<=0) [RHS<=7]` | #16245, #16252, #16352, #16402, #16441, #16443, #16449, #16487, #16492, #16656, #16672, #16762 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 7 | #16253 `TYPE <- (LANES<=1.5, LENGTH<=30, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #16592 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16260 `TYPE <- (ERECTED<=0, PURPOSE<=6, T-OR-D<=15) [RHS<=7]` | #16527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16262 `TYPE <- (ERECTED<=6, LENGTH<=110, PURPOSE<=7, RIVER<=11) [RHS<=7]` | #16298, #16317, #16376, #16390, #16426, #16456, #16546, #16550, #16564, #16579, #16580, #16601 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 7 | #16454 `TYPE <- (ERECTED<=6, LENGTH<=140, LOCATION<=14, MATERIAL<=2) [RHS<=7]` | #16266, #16316, #16368, #16377, #16425, #16544, #16549, #16563, #16566, #16729, #16732, #16733, #16734, #16736, #16740, #16741, #16745, #16772 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=TYPE, soglia 7 | #16538 `TYPE <- (LENGTH<=70, LOCATION<=10, MATERIAL<=2) [RHS<=7]` | #16267, #16278, #16374, #16396, #16720 | condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #16269 `TYPE <- (CLEAR-G<=15, ID<=1, LENGTH<=40, PURPOSE<=6) [RHS<=7]` | #16361, #16428, #16683 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16365 `TYPE <- (LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=7]` | #16271, #16429, #16596, #16665, #16666 | condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #16347 `TYPE <- (ERECTED<=0, PURPOSE<=6, RIVER<=11) [RHS<=7]` | #16273, #16306, #16314, #16345, #16485, #16525, #16591, #16687 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16274 `TYPE <- (CLEAR-G<=15, LENGTH<=40, REL-L<=0, RIVER<=11) [RHS<=7]` | #16339, #16388, #16569, #16593, #16638, #16707 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16719 `TYPE <- (LENGTH<=100, LOCATION<=12, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #16276, #16369, #16383 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16533 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, RIVER<=11) [RHS<=7]` | #16282, #16599, #16610 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16627 `TYPE <- (ERECTED<=13, LANES<=1.5, LOCATION<=1, SPAN<=5) [RHS<=7]` | #16292, #16759 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16304 `TYPE <- (ERECTED<=7, LOCATION<=1, REL-L<=0, SPAN<=5) [RHS<=7]` | #16387 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16541 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=7]` | #16310, #16413, #16631, #16649 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16311 `TYPE <- (LENGTH<=100, MATERIAL<=2, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #16416, #16588, #16589, #16590 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #16312 `TYPE <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #16415, #16470, #16483, #16635, #16674, #16705, #16737 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16771 `TYPE <- (ERECTED<=2, LENGTH<=80) [RHS<=7]` | #16322, #16421, #16474, #16475, #16476, #16531, #16535, #16536, #16537, #16646, #16726, #16727 | condizione ridondante × 12 |
| RHS=TYPE, soglia 7 | #16556 `TYPE <- (ERECTED<=13, ID<=1, LENGTH<=60, MATERIAL<=2) [RHS<=7]` | #16349, #16484, #16557, #16560, #16701, #16708, #16724, #16725, #16746, #16747 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #16356 `TYPE <- (ID<=1, LANES<=1.5, LENGTH<=150, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #16404, #16502, #16752 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #16444 `TYPE <- (LANES<=1.5, LENGTH<=100, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=7]` | #16367, #16471, #16625 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16391 `TYPE <- (ERECTED<=11, LENGTH<=100, RIVER<=11, SPAN<=5) [RHS<=7]` | #16385, #16427, #16458, #16459, #16460, #16462, #16534, #16548, #16555, #16565, #16567, #16731 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #16398 `TYPE <- (ID<=1, LENGTH<=100, LOCATION<=15, MATERIAL<=4) [RHS<=7]` | #16573, #16657, #16685 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16491 `TYPE <- (ERECTED<=0, LANES<=0.9, LOCATION<=15) [RHS<=7]` | #16451, #16653 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16480 `TYPE <- (CLEAR-G<=15, ID<=1, LENGTH<=40, REL-L<=15, SPAN<=5) [RHS<=7]` | #16718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16568 `TYPE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #16595 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16600 `TYPE <- (ERECTED<=15, LENGTH<=100, MATERIAL<=2, RIVER<=11) [RHS<=7]` | #16581, #16602, #16710 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16824 `TYPE <- (LANES<=1.5, LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=6]` | #16773, #16785, #16823, #16825, #16826, #16841, #16842, #16957, #17319, #17459, #17529, #17530 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #17163 `TYPE <- (ERECTED<=7, LENGTH<=100, RIVER<=1, SPAN<=5, T-OR-D<=15) [RHS<=6]` | #16781, #16782, #16784, #16791, #16999, #17165, #17287, #17290, #17305, #17362, #17515, #17516, #17517, #17518, #17519, #17527 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #17145 `TYPE <- (ERECTED<=1, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #16809, #16810, #16812, #16839, #16859, #16902, #16962, #16965, #16971, #17051, #17140, #17190, #17237, #17239, #17256, #17281, #17301, #17302, #17306, #17312, #17348, #17355, #17404 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #16958 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=90, REL-L<=1, RIVER<=1) [RHS<=6]` | #16878, #17008, #17356 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17019 `TYPE <- (LENGTH<=20, LOCATION<=3, MATERIAL<=4) [RHS<=6]` | #16881, #16945, #17062, #17083, #17143, #17188, #17197, #17269, #17311, #17462, #17481 | condizione ridondante × 11 |
| RHS=TYPE, soglia 6 | #16905 `TYPE <- (CLEAR-G<=15, ERECTED<=2, LENGTH<=20) [RHS<=6]` | #16883, #16990, #17118, #17169, #17204, #17250, #17350 | condizione ridondante × 7 |
| RHS=TYPE, soglia 6 | #16891 `TYPE <- (ERECTED<=0, LANES<=1.5, REL-L<=0) [RHS<=6]` | #17113 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17200 `TYPE <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=100, RIVER<=11) [RHS<=6]` | #16908, #17214, #17221, #17380, #17381, #17399, #17460 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #16936 `TYPE <- (ID<=1, LOCATION<=1, REL-L<=0, SPAN<=5) [RHS<=6]` | #17365 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17419 `TYPE <- (ID<=1, LENGTH<=20, REL-L<=1, SPAN<=5) [RHS<=6]` | #16961, #17420 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17002 `TYPE <- (ERECTED<=0, PURPOSE<=6, REL-L<=0, T-OR-D<=15) [RHS<=6]` | #17211, #17265, #17383, #17400, #17416 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17196 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, RIVER<=1, T-OR-D<=15) [RHS<=6]` | #17009, #17063, #17151 | condizione ridondante × 3 |
| RHS=TYPE, soglia 5 | #17747 `TYPE <- (LANES<=1.5, LENGTH<=80, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=5]` | #17549, #17603, #17629, #17739, #17766 | condizione ridondante × 5 |
| RHS=TYPE, soglia 5 | #17557 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1) [RHS<=5]` | #17556, #17563, #17564, #17565, #17595, #17630, #17641, #17642, #17646, #17659, #17694, #17704, #17706, #17726, #17730, #17733, #17734, #17735, #17736, #17745, #17749, #17786, #17787, #17788, #17798 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=TYPE, soglia 5 | #17585 `TYPE <- (ERECTED<=6, ID<=1, LOCATION<=1, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=5]` | #17671, #17799 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 5 | #17654 `TYPE <- (ERECTED<=13, ID<=1, LANES<=0.9, LOCATION<=1, SPAN<=5) [RHS<=5]` | #17590, #17764 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #17817 `TYPE <- (LANES<=0.9, LENGTH<=80, MATERIAL<=4, REL-L<=1, RIVER<=1, T-OR-D<=15) [RHS<=5]` | #17699, #17751, #17818 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #18330 `TYPE <- (ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #17869, #17921, #18091, #18102, #18168, #18175, #18176, #18218, #18219, #18290, #18291, #18384, #18418, #18430, #18434, #18441, #18443, #18444, #18485, #18528, #18538, #18540, #18550, #18551, #18585, #18605, #18658, #18721, #18722, #18760 | condizione ridondante × 30 |
| RHS=TYPE, soglia 0 | #18242 `TYPE <- (ERECTED<=7, ID<=1, LANES<=0.9, LOCATION<=1, SPAN<=5) [RHS<=0]` | #17981, #18243, #18651 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #18402 `TYPE <- (CLEAR-G<=15, ERECTED<=2, LENGTH<=60, T-OR-D<=15) [RHS<=0]` | #18439, #18657 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #18442 `TYPE <- (ERECTED<=6, ID<=1, LOCATION<=1, REL-L<=0, SPAN<=5) [RHS<=0]` | #18759 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 12020 | `MATERIAL <- (LANES<=1.5) [RHS<=5]` | 337 |
| 12028 | `MATERIAL <- (SPAN<=15) [RHS<=5]` | 486 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 53.81%; il minimo è 53.81%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18844 a 15010 regole riduce il termine quadratico di circa **1.6 volte** ((18844/15010)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 13971 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_70_2/soglia_15/rfd_potate_bridges_70_2_soglia_15.csv`
