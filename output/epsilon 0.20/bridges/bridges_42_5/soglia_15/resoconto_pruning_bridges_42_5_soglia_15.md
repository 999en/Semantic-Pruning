# Potatura semantica delle RFD — bridges_42_5, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_bridges.csv`
- Dataset: `bridges_42_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18844 |
| RFD dopo il pruning | 15313 |
| RFD rimosse | 3531 |
| Riduzione | 18.7% |
| Gruppi (RHS, soglia RHS) | 61 |
| Cluster totali | 15313 |
| Cluster con più di una RFD | 524 |
| Cluster da una sola RFD | 14789 |
| RFD con donor set vuoto (non fuse) | 14604 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.51x |

## Lettura del risultato

La riduzione è 18.7% (3531 regole su 18844). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 524 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=MATERIAL, soglia RHS=5. Cluster di 3 regole; rappresentante scelta: #12022 `MATERIAL <- (ERECTED<=6, LOCATION<=14) [RHS<=5]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 12021 | `MATERIAL <- (ERECTED<=6, LOCATION<=15, RIVER<=13) [RHS<=5]` | 3 | 13 | 0.0769 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 12022 | `MATERIAL <- (ERECTED<=6, LOCATION<=14) [RHS<=5]` | 2 | 13 | 0.0769 | 0.0000 | **rappresentante** |
| 12040 | `MATERIAL <- (ERECTED<=6, RIVER<=1) [RHS<=5]` | 2 | 13 | 0.1538 | 0.0769 | sbilanciata (somma distanze 0.1538 contro 0.0769) |

La regola #12021 ha 3 attributi LHS contro 2 di #12022, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=TYPE, soglia RHS=7. Cluster di 11 regole; rappresentante scelta: #16673 `TYPE <- (LANES<=1.5, LENGTH<=70, MATERIAL<=4, RIVER<=11) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 16312 | `TYPE <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=7]` | 4 | 5 | 0.1667 | 0.0000 | sbilanciata (somma distanze 0.1667 contro 0.0000) |
| 16621 | `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=10, MATERIAL<=4) [RHS<=7]` | 4 | 7 | 1.3333 | 0.0000 | sbilanciata (somma distanze 1.3333 contro 0.0000) |
| 16673 | `TYPE <- (LANES<=1.5, LENGTH<=70, MATERIAL<=4, RIVER<=11) [RHS<=7]` | 4 | 6 | 0.0000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #16673 ha la somma di distanze minima (0.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #16621 (1.3333). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 15 | #3531 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, ID<=1, LENGTH<=120, REL-L<=0) [RHS<=15]` | #3403, #3423, #3490, #3505, #3520 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 15 | #3405 `LOCATION <- (ERECTED<=5, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=15]` | #3432 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3406 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1) [RHS<=15]` | #3477 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3408 `LOCATION <- (ERECTED<=12, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=5) [RHS<=15]` | #3473 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3483 `LOCATION <- (LENGTH<=80, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=15]` | #3410, #3412, #3444, #3539 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 15 | #3532 `LOCATION <- (CLEAR-G<=15, LENGTH<=30, RIVER<=11, TYPE<=6) [RHS<=15]` | #3411, #3443, #3522 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 15 | #3413 `LOCATION <- (ERECTED<=7, ID<=2, LENGTH<=150, REL-L<=1, RIVER<=1, TYPE<=7) [RHS<=15]` | #3543 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3462 `LOCATION <- (ERECTED<=12, ID<=1, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=15]` | #3414, #3465 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3419 `LOCATION <- (ID<=1, LANES<=1.5, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=15) [RHS<=15]` | #3497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3420 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1) [RHS<=15]` | #3486 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3421 `LOCATION <- (ERECTED<=7, LANES<=1.5, RIVER<=1) [RHS<=15]` | #3426, #3502 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3474 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=90, REL-L<=0, T-OR-D<=15, TYPE<=6) [RHS<=15]` | #3422, #3433, #3434, #3435, #3445, #3470, #3471, #3472, #3507, #3521, #3528, #3529, #3537 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3424 `LOCATION <- (ERECTED<=2, ID<=2, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=15]` | #3431, #3448 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3487 `LOCATION <- (ERECTED<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=15]` | #3425 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3428 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=90, RIVER<=11, TYPE<=6) [RHS<=15]` | #3525 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3451 `LOCATION <- (LENGTH<=90, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=15]` | #3429, #3430 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3527 `LOCATION <- (LENGTH<=30, MATERIAL<=4, REL-L<=0, SPAN<=5, TYPE<=6) [RHS<=15]` | #3436 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3438 `LOCATION <- (ERECTED<=15, LENGTH<=100, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=15]` | #3439, #3478, #3482, #3484, #3514, #3540 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3519 `LOCATION <- (LENGTH<=80, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=15]` | #3440, #3442, #3501 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 15 | #3446 `LOCATION <- (CLEAR-G<=15, LENGTH<=20, REL-L<=0, SPAN<=5, TYPE<=7) [RHS<=15]` | #3526 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3476 `LOCATION <- (LENGTH<=20, RIVER<=1, SPAN<=5) [RHS<=15]` | #3449, #3458, #3499 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 15 | #3450 `LOCATION <- (ERECTED<=0, ID<=1, MATERIAL<=4, PURPOSE<=6, SPAN<=15, TYPE<=5) [RHS<=15]` | #3456, #3459, #3492 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 15 | #3452 `LOCATION <- (CLEAR-G<=15, LENGTH<=90, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=15]` | #3453, #3508, #3523 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=LOCATION, soglia 15 | #3518 `LOCATION <- (LENGTH<=40, REL-L<=1, RIVER<=11, TYPE<=6) [RHS<=15]` | #3454 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3460 `LOCATION <- (LENGTH<=30, RIVER<=1, TYPE<=6) [RHS<=15]` | #3479 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3466 `LOCATION <- (ERECTED<=9, LANES<=1.5, REL-L<=0, RIVER<=1, SPAN<=15) [RHS<=15]` | #3494, #3534, #3536 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3475 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=50, REL-L<=0, T-OR-D<=15, TYPE<=6) [RHS<=15]` | #3509, #3510, #3524 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 15 | #3496 `LOCATION <- (ERECTED<=15, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=5) [RHS<=15]` | #3485 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3489 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=90, REL-L<=0, RIVER<=11, SPAN<=15, TYPE<=6) [RHS<=15]` | #3541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3498 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=1.5, MATERIAL<=2, RIVER<=1) [RHS<=15]` | #3533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3546 `LOCATION <- (LENGTH<=150, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=14]` | #3547, #3561, #3576 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3548 `LOCATION <- (ID<=2, LENGTH<=70, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=14]` | #3572 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3550 `LOCATION <- (ERECTED<=6, LANES<=1.5, RIVER<=1, SPAN<=5) [RHS<=14]` | #3551 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3588 `LOCATION <- (ERECTED<=15, LANES<=1.5, LENGTH<=150, RIVER<=1) [RHS<=14]` | #3552 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3603 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=70, PURPOSE<=6) [RHS<=14]` | #3553 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3554 `LOCATION <- (ERECTED<=1, ID<=1, LENGTH<=150, TYPE<=5) [RHS<=14]` | #3600 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3557 `LOCATION <- (ERECTED<=15, LANES<=1.5, MATERIAL<=2, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=14]` | #3568 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3564 `LOCATION <- (ERECTED<=7, LENGTH<=110, RIVER<=1, SPAN<=5) [RHS<=14]` | #3560, #3579 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 14 | #3567 `LOCATION <- (ERECTED<=7, LENGTH<=110, REL-L<=1, RIVER<=1) [RHS<=14]` | #3562 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3566 `LOCATION <- (ERECTED<=7, LENGTH<=150, REL-L<=0, RIVER<=1) [RHS<=14]` | #3563 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3581 `LOCATION <- (LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1, T-OR-D<=15, TYPE<=7) [RHS<=14]` | #3596 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3586 `LOCATION <- (ERECTED<=9, LANES<=1.5, MATERIAL<=2, RIVER<=1, TYPE<=7) [RHS<=14]` | #3607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3626 `LOCATION <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=6, TYPE<=5) [RHS<=13]` | #3608, #3620, #3628, #3630, #3653, #3655, #3665, #3698, #3714 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 13 | #3635 `LOCATION <- (LENGTH<=10, RIVER<=1, TYPE<=6) [RHS<=13]` | #3609, #3627, #3629, #3645, #3647, #3654, #3659, #3688, #3690, #3696, #3703, #3725 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 13 | #3610 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=13]` | #3731, #3734 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3611 `LOCATION <- (ID<=2, LENGTH<=30, MATERIAL<=4, RIVER<=1, TYPE<=6) [RHS<=13]` | #3716 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3613 `LOCATION <- (ERECTED<=7, LANES<=1.5, REL-L<=0, RIVER<=1, TYPE<=7) [RHS<=13]` | #3678 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3721 `LOCATION <- (LENGTH<=0, RIVER<=11) [RHS<=13]` | #3617 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3623 `LOCATION <- (ERECTED<=12, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=13]` | #3704 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3625 `LOCATION <- (ID<=2, LENGTH<=40, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=13]` | #3662, #3684 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3633 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=1.5, RIVER<=1, SPAN<=15, TYPE<=7) [RHS<=13]` | #3639, #3718, #3727 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3634 `LOCATION <- (ERECTED<=12, LANES<=1.5, PURPOSE<=6, RIVER<=1, SPAN<=15, TYPE<=7) [RHS<=13]` | #3687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3636 `LOCATION <- (LENGTH<=30, RIVER<=1, TYPE<=4) [RHS<=13]` | #3646, #3649, #3650, #3676, #3683 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 13 | #3723 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=0.9, RIVER<=1, TYPE<=5) [RHS<=13]` | #3637, #3724 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3638 `LOCATION <- (ERECTED<=7, ID<=1, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=13]` | #3699 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3673 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=0.9, LENGTH<=110, REL-L<=0, TYPE<=7) [RHS<=13]` | #3641, #3672, #3701 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3663 `LOCATION <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=120, REL-L<=0) [RHS<=13]` | #3642, #3644, #3664, #3697, #3729, #3730 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3652 `LOCATION <- (ERECTED<=9, LANES<=1.5, REL-L<=0, RIVER<=1, SPAN<=15, TYPE<=7) [RHS<=13]` | #3643, #3666, #3681, #3719 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 13 | #3648 `LOCATION <- (ID<=2, LENGTH<=20, RIVER<=11, TYPE<=6) [RHS<=13]` | #3658, #3675, #3682, #3689, #3694, #3702, #3715 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3651 `LOCATION <- (LENGTH<=10, REL-L<=1, RIVER<=1) [RHS<=13]` | #3722 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3686 `LOCATION <- (CLEAR-G<=15, ERECTED<=12, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=13]` | #3657 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3669 `LOCATION <- (LENGTH<=100, REL-L<=1, RIVER<=11, TYPE<=4) [RHS<=13]` | #3661, #3670, #3692, #3717 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=LOCATION, soglia 13 | #3679 `LOCATION <- (ID<=1, LANES<=1.5, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=15, TYPE<=7) [RHS<=13]` | #3680 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3732 `LOCATION <- (ERECTED<=15, LANES<=1.5, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=13]` | #3720 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3802 `LOCATION <- (LENGTH<=0, RIVER<=11, SPAN<=5) [RHS<=12]` | #3735, #3768, #3776, #3779, #3816, #3817, #3856, #3882, #3883, #3884, #3908, #3950, #3951, #3954, #3956, #3991, #3997, #4024, #4028 | condizione ridondante × 19 |
| RHS=LOCATION, soglia 12 | #3738 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1, T-OR-D<=15) [RHS<=12]` | #3838 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3739 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=12]` | #4055 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3999 `LOCATION <- (LENGTH<=70, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=12]` | #3740, #3741, #3742, #3767, #3797, #3841, #3842, #3896, #3898, #4006, #4008, #4048, #4049 | condizione ridondante × 13 |
| RHS=LOCATION, soglia 12 | #3933 `LOCATION <- (ERECTED<=15, LENGTH<=90, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=12]` | #3743, #3744, #3745, #3844, #3845, #3885, #3886, #3936 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=LOCATION, soglia 12 | #3932 `LOCATION <- (ERECTED<=15, LENGTH<=150, REL-L<=1, RIVER<=1, TYPE<=4) [RHS<=12]` | #3746, #3846, #3934, #3937 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #3922 `LOCATION <- (ERECTED<=6, LANES<=1.5, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #3752, #3790, #3972 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #3899 `LOCATION <- (ERECTED<=3, LENGTH<=150, REL-L<=0, TYPE<=5) [RHS<=12]` | #3756, #3757, #3788, #3793, #3795, #3804, #3806, #3815, #3849, #3888, #4032 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 12 | #3959 `LOCATION <- (ERECTED<=6, LENGTH<=110, RIVER<=1, SPAN<=5) [RHS<=12]` | #3769, #3770, #3771, #3772, #3773, #3774, #3783, #3808, #3809, #3819, #3820, #3860, #3861, #3862, #3897, #3960, #4015 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3958 `LOCATION <- (ERECTED<=4, LENGTH<=150, RIVER<=1, SPAN<=5) [RHS<=12]` | #3775, #3810, #3912 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #3971 `LOCATION <- (ERECTED<=7, LENGTH<=100, REL-L<=1, RIVER<=1) [RHS<=12]` | #3782 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3979 `LOCATION <- (ERECTED<=7, ID<=1, LENGTH<=150, RIVER<=1) [RHS<=12]` | #3785 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3798 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=40, REL-L<=0, T-OR-D<=15, TYPE<=6) [RHS<=12]` | #3799, #3850, #3929, #4036 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3801 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5) [RHS<=12]` | #3840, #3905, #3949, #3964 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 12 | #3828 `LOCATION <- (ERECTED<=5, LENGTH<=110, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=12]` | #3812, #3866, #3877, #3879, #3910 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 12 | #3986 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=80, RIVER<=11, T-OR-D<=15, TYPE<=6) [RHS<=12]` | #3814, #3855, #3983, #4033, #4043, #4044, #4045 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3890 `LOCATION <- (ERECTED<=1, LENGTH<=150, SPAN<=5, TYPE<=4) [RHS<=12]` | #3827, #3924, #4011 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #3829 `LOCATION <- (LENGTH<=10, REL-L<=0, RIVER<=11) [RHS<=12]` | #4029 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3942 `LOCATION <- (CLEAR-G<=15, ERECTED<=7, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=12]` | #3837, #4051 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #3957 `LOCATION <- (CLEAR-G<=15, LENGTH<=10, REL-L<=0, TYPE<=7) [RHS<=12]` | #3854, #3870, #3913, #3939 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 12 | #4017 `LOCATION <- (ERECTED<=12, LANES<=1.5, LENGTH<=150, RIVER<=1) [RHS<=12]` | #3859, #3864, #3962, #3978, #4018, #4019 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #3865 `LOCATION <- (ERECTED<=7, LENGTH<=110, PURPOSE<=6, REL-L<=1, RIVER<=1) [RHS<=12]` | #3919 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3867 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=140, PURPOSE<=6, RIVER<=1, T-OR-D<=15) [RHS<=12]` | #4005 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #4026 `LOCATION <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=6, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=12]` | #3909, #3952, #3975, #3977, #4023 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 12 | #3935 `LOCATION <- (ERECTED<=7, LENGTH<=100, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=12]` | #4007 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4061 `LOCATION <- (CLEAR-G<=15, LENGTH<=30, PURPOSE<=6, REL-L<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #4123, #4167 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4144 `LOCATION <- (ID<=1, LENGTH<=100, RIVER<=11, TYPE<=5) [RHS<=11]` | #4063, #4064, #4076, #4103, #4105, #4146, #4200 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4116 `LOCATION <- (ERECTED<=4, LENGTH<=150, REL-L<=1, RIVER<=1) [RHS<=11]` | #4065, #4066, #4070, #4093, #4104, #4124, #4125, #4142, #4178, #4204 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 11 | #4067 `LOCATION <- (ERECTED<=12, ID<=1, LENGTH<=150, RIVER<=1, TYPE<=6) [RHS<=11]` | #4084, #4122 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4137 `LOCATION <- (LENGTH<=50, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=11]` | #4068, #4069, #4071, #4096, #4133, #4159, #4160, #4180, #4203, #4205 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 11 | #4072 `LOCATION <- (ERECTED<=11, ID<=2, LENGTH<=100, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=11]` | #4136, #4189 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 11 | #4089 `LOCATION <- (ERECTED<=15, LENGTH<=50, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=11]` | #4073, #4163 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #4086 `LOCATION <- (ERECTED<=7, LENGTH<=100, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=11]` | #4075, #4082, #4130, #4184 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4165 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, REL-L<=0, TYPE<=6) [RHS<=11]` | #4077, #4127, #4173, #4190 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 11 | #4087 `LOCATION <- (CLEAR-G<=15, ID<=1, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=11]` | #4095 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4110 `LOCATION <- (ERECTED<=7, LENGTH<=90, RIVER<=1, SPAN<=5) [RHS<=11]` | #4088, #4092, #4094, #4097, #4098, #4099, #4100, #4101, #4115, #4117, #4135, #4148, #4149, #4177, #4187 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 11 | #4090 `LOCATION <- (ERECTED<=7, LENGTH<=150, REL-L<=1, RIVER<=1, TYPE<=7) [RHS<=11]` | #4162 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4091 `LOCATION <- (ERECTED<=9, LENGTH<=100, REL-L<=1, RIVER<=11, TYPE<=5) [RHS<=11]` | #4202 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4131 `LOCATION <- (ERECTED<=5, LANES<=1.5, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=11]` | #4132, #4134, #4150, #4164, #4196, #4197 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4192 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #4138 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4153 `LOCATION <- (LANES<=1.5, LENGTH<=40, MATERIAL<=4, REL-L<=0, TYPE<=6) [RHS<=11]` | #4157 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4186 `LOCATION <- (CLEAR-G<=15, ERECTED<=5, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #4155 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4158 `LOCATION <- (ID<=2, LENGTH<=40, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=11]` | #4206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4191 `LOCATION <- (CLEAR-G<=15, ERECTED<=2, REL-L<=1, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=11]` | #4198, #4199 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 11 | #4207 `LOCATION <- (LANES<=1.5, LENGTH<=30, MATERIAL<=4, PURPOSE<=6, T-OR-D<=15, TYPE<=6) [RHS<=11]` | #4201 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #4236 `LOCATION <- (ERECTED<=11, LANES<=1.5, LENGTH<=150, REL-L<=1, RIVER<=1) [RHS<=10]` | #4210, #4262 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 10 | #4242 `LOCATION <- (ERECTED<=1, LENGTH<=150, REL-L<=1, TYPE<=5) [RHS<=10]` | #4214, #4218, #4221, #4237, #4241, #4246 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 10 | #4216 `LOCATION <- (CLEAR-G<=15, ID<=1, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=10]` | #4251 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #4252 `LOCATION <- (ERECTED<=5, LANES<=1.5, MATERIAL<=4, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=10]` | #4229, #4230, #4234, #4253 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 9 | #4274 `LOCATION <- (LANES<=1.5, LENGTH<=20, RIVER<=11) [RHS<=9]` | #4270, #4275 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4345 `LOCATION <- (ERECTED<=2, LENGTH<=150, REL-L<=0, TYPE<=5) [RHS<=8]` | #4295, #4299, #4304, #4305, #4307, #4309, #4317, #4321, #4329, #4336, #4337, #4343, #4350, #4353, #4361, #4363, #4365, #4377, #4397, #4405, #4410 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4387 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=50, RIVER<=11, T-OR-D<=15, TYPE<=6) [RHS<=8]` | #4303, #4328, #4403, #4404 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 8 | #4349 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #4310, #4330, #4340, #4341, #4371, #4374, #4375 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 8 | #4339 `LOCATION <- (ERECTED<=13, LENGTH<=50, PURPOSE<=6, RIVER<=15, SPAN<=5, TYPE<=5) [RHS<=8]` | #4327, #4351, #4398 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 8 | #4400 `LOCATION <- (CLEAR-G<=15, LENGTH<=50, PURPOSE<=6, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=8]` | #4352, #4372, #4386, #4399 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #4428 `LOCATION <- (ID<=2, LENGTH<=20, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=7]` | #4421, #4456, #4475, #4476, #4567, #4583, #4694, #4705, #4711, #4723, #4752 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4424 `LOCATION <- (LANES<=1.5, LENGTH<=40, RIVER<=1, T-OR-D<=15) [RHS<=7]` | #4425, #4435, #4501, #4521, #4599, #4634, #4670, #4712 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4596 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=110, RIVER<=11) [RHS<=7]` | #4427, #4449, #4452, #4459, #4500, #4508, #4579, #4580, #4581, #4587, #4588, #4589, #4590, #4616, #4707, #4708, #4758, #4762, #4769, #4778 | condizione ridondante × 20 |
| RHS=LOCATION, soglia 7 | #4725 `LOCATION <- (LENGTH<=30, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #4429, #4430, #4434, #4474, #4506, #4546, #4602, #4771 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 7 | #4534 `LOCATION <- (ERECTED<=5, LENGTH<=90, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=7]` | #4440, #4479, #4522, #4523, #4535, #4566, #4572, #4573, #4584, #4586, #4593, #4594, #4732 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4453 `LOCATION <- (LANES<=1.5, LENGTH<=120, PURPOSE<=6, REL-L<=0, RIVER<=1, T-OR-D<=15) [RHS<=7]` | #4744 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #4569 `LOCATION <- (LENGTH<=100, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=7]` | #4471, #4554, #4556, #4641, #4642 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 7 | #4615 `LOCATION <- (ERECTED<=7, LENGTH<=30, RIVER<=1) [RHS<=7]` | #4564 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #4666 `LOCATION <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6, RIVER<=15, SPAN<=5, TYPE<=5) [RHS<=7]` | #4617, #4697, #4706, #4721, #4750, #4751, #4792 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #5185 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #4813, #4827, #4890, #4898, #4916, #4919, #4935, #4936, #4964, #4998, #5009, #5036, #5042, #5111, #5112, #5113, #5117, #5118, #5142, #5143, #5144, #5145, #5180, #5182, #5183, #5228, #5238, #5240, #5241, #5275 | condizione ridondante × 30 |
| RHS=LOCATION, soglia 6 | #5080 `LOCATION <- (ERECTED<=15, LENGTH<=100, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=6]` | #4817, #4818, #4903, #4951, #4952, #4953, #4958, #4999, #5083, #5084, #5085, #5087, #5088 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LOCATION, soglia 6 | #4978 `LOCATION <- (ERECTED<=15, LANES<=1.5, LENGTH<=140, REL-L<=0, RIVER<=1) [RHS<=6]` | #4967, #5082, #5165 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #5382 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=5]` | #5299, #5301, #5303, #5315, #5331, #5334, #5336, #5361, #5369, #5370, #5372, #5378, #5392, #5393, #5405, #5407, #5417, #5420, #5424, #5429, #5442, #5443, #5444, #5451, #5452, #5455, #5456, #5457 | condizione ridondante × 28 |
| RHS=LOCATION, soglia 5 | #5421 `LOCATION <- (ERECTED<=15, LANES<=1.5, LENGTH<=150, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=5]` | #5347 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #5473 `LOCATION <- (ERECTED<=7, LENGTH<=150, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=4]` | #5645, #5712, #5741 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #5485 `LOCATION <- (ERECTED<=15, LENGTH<=0, RIVER<=11) [RHS<=4]` | #5486, #5603, #5604, #5624, #5668, #5791 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #5827 `LOCATION <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=0, RIVER<=11) [RHS<=3]` | #5894 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 3 | #5941 `LOCATION <- (LENGTH<=0, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=3]` | #5830, #5871, #5953, #5991 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=ERECTED, soglia 15 | #6474 `ERECTED <- (ID<=1, LENGTH<=20, LOCATION<=4, TYPE<=7) [RHS<=15]` | #6379, #6415, #6419, #6438, #6461, #6462, #6463, #6493, #6496, #6517, #6519, #6565, #6584, #6587, #6631, #6636, #6663, #6673 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=ERECTED, soglia 15 | #6412 `ERECTED <- (LENGTH<=40, LOCATION<=1, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=15]` | #6380, #6383, #6384, #6392, #6396, #6401, #6423, #6426, #6435, #6456, #6473, #6482, #6507, #6534, #6536, #6540, #6555, #6569, #6575, #6591, #6594, #6596, #6598, #6600, #6615, #6616, #6633, #6634, #6635, #6638, #6639, #6640, #6641, #6656, #6657, #6658, #6659, #6676 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=ERECTED, soglia 15 | #6386 `ERECTED <- (ID<=1, LENGTH<=20, LOCATION<=4, REL-L<=0) [RHS<=15]` | #6389, #6424, #6476, #6477, #6573, #6574, #6586, #6654, #6655, #6664 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=ERECTED, soglia 15 | #6528 `ERECTED <- (ID<=1, LENGTH<=0, SPAN<=3) [RHS<=15]` | #6397, #6437, #6442, #6448, #6457, #6481, #6510, #6588, #6621, #6651 | condizione ridondante × 10 |
| RHS=ERECTED, soglia 15 | #6669 `ERECTED <- (ID<=1, LENGTH<=20, LOCATION<=4, SPAN<=5) [RHS<=15]` | #6402, #6427, #6440, #6488, #6489, #6490, #6495, #6499, #6500, #6518, #6564, #6630, #6645 | condizione ridondante × 13 |
| RHS=ERECTED, soglia 15 | #6414 `ERECTED <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=10, TYPE<=7) [RHS<=15]` | #6509, #6595 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=ERECTED, soglia 15 | #6502 `ERECTED <- (CLEAR-G<=15, LENGTH<=40, LOCATION<=1, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=15]` | #6425, #6523, #6632 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=ERECTED, soglia 15 | #6428 `ERECTED <- (CLEAR-G<=15, ID<=1, LENGTH<=20, LOCATION<=4) [RHS<=15]` | #6445, #6446, #6541, #6603, #6606, #6607, #6608, #6617, #6647 | condizione ridondante × 9 |
| RHS=ERECTED, soglia 15 | #6429 `ERECTED <- (CLEAR-G<=15, ID<=1, LENGTH<=40, LOCATION<=1) [RHS<=15]` | #6571 | condizione ridondante × 1 |
| RHS=ERECTED, soglia 15 | #6430 `ERECTED <- (CLEAR-G<=15, ID<=1, LENGTH<=30, LOCATION<=2) [RHS<=15]` | #6561, #6646 | condizione ridondante × 2 |
| RHS=ERECTED, soglia 15 | #6458 `ERECTED <- (ID<=1, LANES<=1.5, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=15]` | #6551, #6589 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=ERECTED, soglia 15 | #6580 `ERECTED <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=10, REL-L<=15) [RHS<=15]` | #6497, #6642 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=ERECTED, soglia 15 | #6579 `ERECTED <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=20, REL-L<=1) [RHS<=15]` | #6498 | condizione ridondante × 1 |
| RHS=ERECTED, soglia 15 | #6622 `ERECTED <- (ID<=1, LANES<=0.9, LENGTH<=20, REL-L<=0) [RHS<=15]` | #6512 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 8 | #6682 `PURPOSE <- (T-OR-D<=15) [RHS<=8]` | #6681, #6683, #6686, #6687, #6688, #6690, #6691 | sbilanciata × 7 |
| RHS=PURPOSE, soglia 7 | #6914 `PURPOSE <- (ERECTED<=4, RIVER<=11, SPAN<=5) [RHS<=7]` | #6693, #6746, #6749, #6839, #6878 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 7 | #6694 `PURPOSE <- (ERECTED<=3, REL-L<=0, RIVER<=11, SPAN<=15) [RHS<=7]` | #6704, #6773, #6836, #6879 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 7 | #6751 `PURPOSE <- (LENGTH<=20, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #6695, #6916 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #6696 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #6697, #6740 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6737 `PURPOSE <- (ERECTED<=14, LENGTH<=40, TYPE<=5) [RHS<=7]` | #6699, #6738, #6739, #6756, #6775, #6808, #6814, #6862 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #6800 `PURPOSE <- (ERECTED<=15, LOCATION<=2, MATERIAL<=2, SPAN<=15) [RHS<=7]` | #6702, #6793, #6820, #6838, #6842 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6799 `PURPOSE <- (ERECTED<=14, LOCATION<=15, MATERIAL<=2, SPAN<=15) [RHS<=7]` | #6703, #6764 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6901 `PURPOSE <- (ERECTED<=4, LOCATION<=13, SPAN<=5) [RHS<=7]` | #6705, #6779, #6798, #6816, #6840, #6902 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6832 `PURPOSE <- (CLEAR-G<=15, ERECTED<=2, LOCATION<=15) [RHS<=7]` | #6707, #6864 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6709 `PURPOSE <- (LENGTH<=40, MATERIAL<=4, REL-L<=1, TYPE<=5) [RHS<=7]` | #6830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6713 `PURPOSE <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=7]` | #6752, #6824 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6771 `PURPOSE <- (ERECTED<=14, MATERIAL<=2, RIVER<=11, SPAN<=15) [RHS<=7]` | #6715, #6895 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6716 `PURPOSE <- (ERECTED<=15, LENGTH<=150, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #6744, #6797, #6897, #6898 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 7 | #6822 `PURPOSE <- (LENGTH<=20, LOCATION<=0) [RHS<=7]` | #6717, #6721 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6747 `PURPOSE <- (ERECTED<=14, RIVER<=11, SPAN<=15, TYPE<=5) [RHS<=7]` | #6718, #6720, #6795 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6723 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #6724, #6731, #6789, #6790, #6834, #6846, #6848, #6891 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6726 `PURPOSE <- (ERECTED<=2, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #6845 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6788 `PURPOSE <- (CLEAR-G<=15, ERECTED<=2, RIVER<=11) [RHS<=7]` | #6728, #6729, #6777, #6831, #6849, #6876 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6732 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #6781, #6782, #6806, #6880, #6881, #6918 | condizione ridondante × 6 |
| RHS=PURPOSE, soglia 7 | #6745 `PURPOSE <- (LENGTH<=40, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=7]` | #6893 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6748 `PURPOSE <- (ERECTED<=15, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=7]` | #6772 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6753 `PURPOSE <- (LENGTH<=90, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #6761, #6823 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6754 `PURPOSE <- (CLEAR-G<=15, LENGTH<=20, LOCATION<=15, TYPE<=5) [RHS<=7]` | #6871 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6755 `PURPOSE <- (ERECTED<=15, LOCATION<=15, MATERIAL<=2, REL-L<=1, SPAN<=15) [RHS<=7]` | #6819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6757 `PURPOSE <- (ERECTED<=15, ID<=1, LOCATION<=15, MATERIAL<=2, SPAN<=15) [RHS<=7]` | #6859 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6759 `PURPOSE <- (ERECTED<=4, LOCATION<=15, T-OR-D<=15, TYPE<=5) [RHS<=7]` | #6787 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6853 `PURPOSE <- (ERECTED<=2, LOCATION<=15, TYPE<=7) [RHS<=7]` | #6760 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6783 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #6762, #6767, #6768, #6813, #6909 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6766 `PURPOSE <- (ERECTED<=15, ID<=1, RIVER<=11, SPAN<=15, TYPE<=5) [RHS<=7]` | #6818, #6837 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6915 `PURPOSE <- (ERECTED<=6, RIVER<=11, SPAN<=3) [RHS<=7]` | #6770, #6784, #6835, #6885 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #6778 `PURPOSE <- (ERECTED<=2, RIVER<=11, TYPE<=7) [RHS<=7]` | #6827 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6785 `PURPOSE <- (ERECTED<=3, RIVER<=11, T-OR-D<=15, TYPE<=7) [RHS<=7]` | #6896 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6786 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #6917 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6870 `PURPOSE <- (ERECTED<=2, REL-L<=0, RIVER<=11) [RHS<=7]` | #6792 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6841 `PURPOSE <- (ERECTED<=14, LOCATION<=15, SPAN<=15, TYPE<=5) [RHS<=7]` | #6794, #6892 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6801 `PURPOSE <- (ERECTED<=15, LOCATION<=15, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #6843, #6894 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6821 `PURPOSE <- (LENGTH<=20, MATERIAL<=2, RIVER<=11) [RHS<=7]` | #6803 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6854 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #6810, #6847 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6856 `PURPOSE <- (ERECTED<=3, LOCATION<=9, TYPE<=7) [RHS<=7]` | #6811, #6812 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6828 `PURPOSE <- (ERECTED<=4, ID<=1, MATERIAL<=2, RIVER<=11, T-OR-D<=15) [RHS<=7]` | #6906 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6887 `PURPOSE <- (LENGTH<=40, REL-L<=1, TYPE<=4) [RHS<=7]` | #6850 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6857 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #6851 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6889 `PURPOSE <- (ERECTED<=15, LENGTH<=20, MATERIAL<=2) [RHS<=7]` | #6890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #6925 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #6927, #6932, #6937, #6939, #6940, #6941, #6946, #6948, #6960, #6962 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #6976 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #6969, #6980, #6984 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7273 `PURPOSE <- (ID<=1, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #7002, #7057, #7180, #7287, #7288, #7291, #7323, #7352, #7353, #7482, #7486, #7487, #7536, #7637, #7661, #7662, #7741, #7748, #7782, #7820 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 0 | #7030 `PURPOSE <- (ERECTED<=15, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #7004, #7005, #7013, #7014, #7059, #7067, #7068, #7069, #7070, #7105, #7106, #7131, #7132, #7133, #7161, #7162, #7163, #7167, #7231, #7232, #7234, #7257, #7258, #7293, #7309, #7310, #7311, #7312, #7313, #7314, #7315, #7356, #7413, #7414, #7420, #7431, #7437, #7591, #7592, #7595, #7603, #7609, #7620, #7621, #7622, #7623, #7624, #7626, #7627, #7642, #7643, #7644, #7645, #7659, #7660, #7720, #7722, #7723, #7733, #7734, #7750, #7751, #7755, #7836, #7837, #7838, #7839 | condizione ridondante × 63; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #7008 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=150, LOCATION<=4) [RHS<=0]` | #7531 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #7054 `PURPOSE <- (ERECTED<=2, ID<=1, LANES<=1.5, LOCATION<=4, MATERIAL<=2) [RHS<=0]` | #7010, #7062, #7137, #7138, #7140, #7141, #7156, #7157, #7210, #7412, #7525, #7534, #7569, #7606, #7607, #7611, #7675 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #7251 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #7021, #7181, #7796, #7845 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=PURPOSE, soglia 0 | #7667 `PURPOSE <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, REL-L<=1) [RHS<=0]` | #7022, #7560, #7794 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7333 `PURPOSE <- (LANES<=1.5, LENGTH<=80, LOCATION<=0) [RHS<=0]` | #7023, #7176, #7334, #7508, #7509, #7518, #7558, #7669, #7797 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7481 `PURPOSE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=20, LOCATION<=6, T-OR-D<=15) [RHS<=0]` | #7040, #7480, #7769, #7787 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7328 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #7066, #7277, #7463, #7528 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=PURPOSE, soglia 0 | #7191 `PURPOSE <- (ERECTED<=15, LENGTH<=20, LOCATION<=15, TYPE<=5) [RHS<=0]` | #7104, #7230, #7360, #7429, #7433 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #7119 `PURPOSE <- (CLEAR-G<=15, ID<=1, LENGTH<=10, RIVER<=11, TYPE<=5) [RHS<=0]` | #7205, #7206, #7237, #7306, #7557, #7613, #7663, #7759, #7804, #7814 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #7401 `PURPOSE <- (ERECTED<=15, ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=5) [RHS<=0]` | #7142, #7171, #7172, #7187, #7295, #7338, #7342, #7346, #7372, #7388, #7390, #7423, #7425, #7438, #7443, #7444, #7469, #7475, #7477, #7495, #7538, #7773, #7777, #7805, #7806, #7810 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #7255 `PURPOSE <- (LANES<=1.5, LENGTH<=70, LOCATION<=1, MATERIAL<=2) [RHS<=0]` | #7158, #7184, #7290, #7397, #7537, #7576, #7655, #7697, #7707, #7708, #7790 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #7249 `PURPOSE <- (LANES<=1.5, LENGTH<=20, LOCATION<=4, MATERIAL<=2) [RHS<=0]` | #7182, #7185, #7254, #7280, #7330, #7465, #7466, #7846, #7847, #7849 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #7203 `PURPOSE <- (LANES<=0.9, LENGTH<=20, LOCATION<=15, REL-L<=0, T-OR-D<=15) [RHS<=0]` | #7196, #7200, #7223, #7224, #7263, #7276, #7282, #7320, #7426, #7453, #7601, #7686, #7709, #7726, #7736, #7742, #7743, #7744, #7792, #7793 | a parità di distanza, si tiene la prima nell'ordine del file × 11; condizione ridondante × 9 |
| RHS=PURPOSE, soglia 0 | #7678 `PURPOSE <- (LANES<=1.5, LENGTH<=20, REL-L<=0, TYPE<=5) [RHS<=0]` | #7197, #7198 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #7207 `PURPOSE <- (CLEAR-G<=15, ID<=1, LENGTH<=10, LOCATION<=15, TYPE<=5) [RHS<=0]` | #7307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7217 `PURPOSE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=10, RIVER<=11, TYPE<=5) [RHS<=0]` | #7236, #7696, #7698, #7712 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7275 `PURPOSE <- (LANES<=0.9, LENGTH<=150, LOCATION<=5, REL-L<=0, TYPE<=4) [RHS<=0]` | #7222, #7278, #7281 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #7706 `PURPOSE <- (LANES<=1.5, LENGTH<=10, LOCATION<=15, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #7225, #7427, #7725, #7727 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #7516 `PURPOSE <- (LANES<=1.5, LENGTH<=10, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=0]` | #7260, #7261, #7262, #7370, #7371, #7418, #7419, #7574, #7575, #7596, #7654, #7656, #7812 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #7842 `PURPOSE <- (LANES<=0.9, LENGTH<=150, LOCATION<=2, TYPE<=4) [RHS<=0]` | #7274, #7464, #7843 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7285 `PURPOSE <- (LANES<=0.9, LENGTH<=20, REL-L<=0, SPAN<=5, T-OR-D<=15) [RHS<=0]` | #7286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7289 `PURPOSE <- (ID<=1, LENGTH<=10, LOCATION<=15, MATERIAL<=2) [RHS<=0]` | #7488, #7532, #7563 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #7506 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #7408, #7455, #7456, #7507, #7693 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7454 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=2, MATERIAL<=2, SPAN<=15, T-OR-D<=15) [RHS<=0]` | #7767 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #7513 `PURPOSE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=0, RIVER<=11) [RHS<=0]` | #7795 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7651 `PURPOSE <- (LANES<=0.9, LENGTH<=140, LOCATION<=4, SPAN<=5, TYPE<=4) [RHS<=0]` | #7545, #7657, #7752, #7813, #7852 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #7670 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=1, REL-L<=15) [RHS<=0]` | #7559 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #7851 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #7652, #7749 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 0 | #7819 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=150, LOCATION<=5, REL-L<=0) [RHS<=0]` | #7766 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 20 | #7984 `LENGTH <- (ERECTED<=4, LANES<=1.5, LOCATION<=1, MATERIAL<=4, T-OR-D<=15, TYPE<=6) [RHS<=20]` | #8027 | condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #8236 `LANES <- (ERECTED<=15, LENGTH<=20, RIVER<=11, T-OR-D<=15, TYPE<=7) [RHS<=1]` | #8307, #8419, #8523, #8524, #8649 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 1 | #8664 `LANES <- (CLEAR-G<=15, ERECTED<=15, LOCATION<=1, REL-L<=0, SPAN<=5, T-OR-D<=15) [RHS<=1]` | #8273, #8665, #8676, #8677 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8278 `LANES <- (CLEAR-G<=15, ID<=1, LOCATION<=0, REL-L<=15, T-OR-D<=15) [RHS<=1]` | #8533, #8666 | condizione ridondante × 2 |
| RHS=LANES, soglia 1 | #8603 `LANES <- (CLEAR-G<=15, ID<=1, LENGTH<=70, LOCATION<=4, T-OR-D<=15) [RHS<=1]` | #8536, #8638, #8639 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #8894 `LANES <- (CLEAR-G<=15, ERECTED<=0, ID<=1, LOCATION<=12, REL-L<=0, T-OR-D<=15) [RHS<=0]` | #8782, #8843, #8925, #9590, #9801, #10014, #10113 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #9670 `LANES <- (CLEAR-G<=15, ID<=1, LENGTH<=70, LOCATION<=4, PURPOSE<=7, T-OR-D<=15) [RHS<=0]` | #8884, #8885 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #9886 `LANES <- (CLEAR-G<=15, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #8893, #8924, #9178, #9761, #10035, #10258 | condizione ridondante × 6 |
| RHS=LANES, soglia 0 | #8920 `LANES <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #9031, #9370, #9474 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #9898 `LANES <- (CLEAR-G<=15, ID<=1, LOCATION<=0, PURPOSE<=7, REL-L<=15, T-OR-D<=15) [RHS<=0]` | #8922, #8923, #9439 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #9794 `LANES <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=2, REL-L<=0, T-OR-D<=15) [RHS<=0]` | #8960, #9120, #9272, #9495, #9649, #10182, #10183, #10185, #10204, #10205, #10206, #10208, #10209, #10418 | condizione ridondante × 14 |
| RHS=LANES, soglia 0 | #9161 `LANES <- (ERECTED<=15, LENGTH<=20, MATERIAL<=2, RIVER<=11, T-OR-D<=15) [RHS<=0]` | #9017, #9162, #9197, #9685, #9865, #10091, #10229, #10314 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #9019 `LANES <- (CLEAR-G<=15, ERECTED<=1, ID<=1, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=0]` | #9433, #9914 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #10180 `LANES <- (CLEAR-G<=15, ERECTED<=3, LOCATION<=1, REL-L<=0, SPAN<=15, T-OR-D<=15) [RHS<=0]` | #9233, #9449, #9647, #9648, #9988, #9989, #10013, #10181, #10202, #10203, #10207 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #9408 `LANES <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #9597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #9779 `LANES <- (CLEAR-G<=15, ERECTED<=1, ID<=1, MATERIAL<=4, PURPOSE<=6, REL-L<=1, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=0]` | #10080 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10628 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #10461, #10505, #10527, #10528, #10630, #11004, #11145, #11203 | condizione ridondante × 8 |
| RHS=CLEAR-G, soglia 0 | #10462 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #10854 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10908 `CLEAR-G <- (ERECTED<=11, LENGTH<=0) [RHS<=0]` | #10463, #10473, #10474, #10500, #10507, #10517, #10518, #10526, #10568, #10587, #10588, #10589, #10590, #10591, #10593, #10596, #10601, #10602, #10603, #10612, #10659, #10693, #10711, #10714, #10725, #10726, #10733, #10747, #10748, #10749, #10751, #10773, #10792, #10796, #10817, #10849, #10850, #10853, #10855, #10861, #10862, #10863, #10864, #10879, #10894, #10898, #10929, #10934, #10943, #10974, #10975, #10976, #10980, #11012, #11079, #11080, #11081, #11082, #11090, #11108, #11170, #11217, #11218 | condizione ridondante × 63 |
| RHS=CLEAR-G, soglia 0 | #10554 `CLEAR-G <- (LENGTH<=40, LOCATION<=13, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #10479, #10480, #10485, #10487, #10495, #10504, #10541, #10685, #10686, #10732, #10800, #10802, #10809, #10930, #11074, #11190, #11191 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #10552 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #10486, #10494, #10533, #10597, #10600, #10613, #10614, #10619, #10652, #10665, #10666, #10758, #10768, #10782, #10783, #10803, #10811, #10812, #10819, #10827, #10843, #10882, #10891, #10903, #10904, #10905, #10928, #10931, #10932, #10979, #10987, #10995, #11000, #11011, #11055, #11073, #11103, #11105, #11106, #11125, #11165, #11223 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=CLEAR-G, soglia 0 | #11159 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #10490, #10501, #10508, #10525, #10553, #10571, #10640, #10660, #10765, #10788, #10824, #10941, #10966, #11015, #11022, #11064, #11179, #11185 | condizione ridondante × 18 |
| RHS=CLEAR-G, soglia 0 | #10506 `CLEAR-G <- (ID<=1, LENGTH<=70, MATERIAL<=4, RIVER<=13, TYPE<=5) [RHS<=0]` | #10988 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10672 `CLEAR-G <- (ERECTED<=13, LANES<=0.9, LENGTH<=70, LOCATION<=15) [RHS<=0]` | #10522, #10639, #10681, #10741, #10784, #10806, #10858, #10874, #10984, #11050, #11194 | condizione ridondante × 11 |
| RHS=CLEAR-G, soglia 0 | #10523 `CLEAR-G <- (ID<=1, LANES<=1.5, LOCATION<=0) [RHS<=0]` | #10594, #10655, #10662, #10713, #10786, #10799, #10804, #10818, #10925, #10983, #11095, #11109, #11205 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #10531 `CLEAR-G <- (ERECTED<=11, LENGTH<=30, PURPOSE<=7, REL-L<=1) [RHS<=0]` | #10569, #10750, #10909 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #10920 `CLEAR-G <- (ID<=1, LENGTH<=40, RIVER<=11, SPAN<=5) [RHS<=0]` | #10551, #10661, #10944, #11014, #11024, #11129, #11167, #11180, #11181, #11222 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #10573 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #10570, #10771, #10807, #10808, #10946, #11023, #11044, #11210 | condizione ridondante × 8 |
| RHS=CLEAR-G, soglia 0 | #10572 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #10629, #10945, #11043, #11146, #11208 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #11141 `CLEAR-G <- (ERECTED<=13, LANES<=0.9, LOCATION<=1, T-OR-D<=15) [RHS<=0]` | #10578, #10683, #10775, #10852, #11025, #11091, #11122 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #10604 `CLEAR-G <- (LANES<=1.5, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #10872, #11013, #11204 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #10753 `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, RIVER<=11, T-OR-D<=15) [RHS<=0]` | #10611, #10658, #10739, #10754, #10770, #10845, #11061, #11072, #11130, #11131 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10617 `CLEAR-G <- (ERECTED<=15, LANES<=1.5, LOCATION<=1, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #10682, #10890, #10985, #11127, #11140 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #11166 `CLEAR-G <- (LANES<=1.5, LENGTH<=70, LOCATION<=15, MATERIAL<=4, PURPOSE<=6, T-OR-D<=15) [RHS<=0]` | #10691, #11182 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #11083 `CLEAR-G <- (ERECTED<=7, LENGTH<=30, TYPE<=6) [RHS<=0]` | #10727, #10729, #10730, #10797, #10798, #10899, #10938, #10939, #11084, #11085, #11107 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10728 `CLEAR-G <- (ERECTED<=13, LANES<=0.9, LENGTH<=70, TYPE<=5) [RHS<=0]` | #10816, #10873, #10917, #10949, #10982, #10992 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #10740 `CLEAR-G <- (ERECTED<=15, LANES<=1.5, LOCATION<=1, REL-L<=0, T-OR-D<=15) [RHS<=0]` | #10774, #10889, #11126 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10821 `CLEAR-G <- (LANES<=1.5, LENGTH<=70, MATERIAL<=4, RIVER<=1, T-OR-D<=15) [RHS<=0]` | #10759, #10760, #10822, #11094 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #11096 `CLEAR-G <- (LENGTH<=70, LOCATION<=15, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #10815, #10844, #10860, #11110 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #11018 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=15) [RHS<=0]` | #10927, #11019 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #11100 `CLEAR-G <- (ERECTED<=15, LANES<=1.5, LOCATION<=1, TYPE<=5) [RHS<=0]` | #11056, #11123 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11733 `T-OR-D <- (ID<=1, LANES<=1.5, LOCATION<=15, SPAN<=3, TYPE<=4) [RHS<=0]` | #11233, #11234, #11235, #11255, #11256, #11266, #11326, #11327, #11328, #11329, #11335, #11376, #11389, #11482, #11553, #11579, #11598, #11627, #11675, #11677, #11685, #11686, #11699, #11700, #11742, #11818, #11864, #11866, #11880, #11896, #11956, #11974, #11987 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11271 `T-OR-D <- (ERECTED<=9, ID<=1, LANES<=1.5, LENGTH<=150) [RHS<=0]` | #11245, #11267, #11275, #11288, #11309, #11356, #11367, #11369, #11378, #11381, #11382, #11421, #11423, #11440, #11458, #11479, #11494, #11495, #11504, #11506, #11544, #11546, #11547, #11549, #11585, #11586, #11587, #11601, #11623, #11652, #11655, #11678, #11711, #11720, #11721, #11728, #11730, #11760, #11771, #11776, #11820, #11831, #11902, #11907, #11908, #11934, #11982 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 13 |
| RHS=T-OR-D, soglia 0 | #11932 `T-OR-D <- (CLEAR-G<=15, ID<=1, LANES<=1.5, PURPOSE<=6, RIVER<=11, SPAN<=15, TYPE<=4) [RHS<=0]` | #11282 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11614 `T-OR-D <- (ERECTED<=15, LENGTH<=30, REL-L<=1) [RHS<=0]` | #11306, #11354, #11398, #11428, #11467, #11484, #11555, #11600, #11607, #11608, #11645, #11729, #11736, #11761, #11788, #11802, #11804, #11805, #11862, #11863 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11372 `T-OR-D <- (ERECTED<=0, ID<=1, LOCATION<=4) [RHS<=0]` | #11310, #11374, #11628, #11629, #11631, #11636, #11637, #11638, #11694, #11945 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11461 `T-OR-D <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=100, RIVER<=11, TYPE<=6) [RHS<=0]` | #11313, #11462 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11315 `T-OR-D <- (ERECTED<=9, LENGTH<=150, LOCATION<=15, TYPE<=5) [RHS<=0]` | #11318, #11319, #11346, #11347, #11460, #11509, #11513, #11514, #11515, #11517, #11518, #11539, #11540, #11541, #11543, #11558, #11559, #11574, #11575, #11577, #11620, #11666, #11667, #11670, #11671, #11689, #11690, #11691, #11692, #11743, #11816, #11836, #11837, #11870, #11871 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #11975 `T-OR-D <- (ERECTED<=1, ID<=1, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=0]` | #11353, #11377 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11370 `T-OR-D <- (ERECTED<=2, ID<=1, LANES<=1.5, RIVER<=11, SPAN<=15, TYPE<=4) [RHS<=0]` | #11858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #12013 `T-OR-D <- (CLEAR-G<=15, LENGTH<=10, TYPE<=5) [RHS<=0]` | #11464 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11485 `T-OR-D <- (ID<=1, LANES<=1.5, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=0]` | #11578, #11580, #11674, #11676, #11727, #11734, #11811, #11850, #11865, #11879, #11936, #11970, #11984 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11634 `T-OR-D <- (CLEAR-G<=15, LENGTH<=40, RIVER<=11, TYPE<=5) [RHS<=0]` | #11775 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #12012 `T-OR-D <- (CLEAR-G<=15, LENGTH<=20, TYPE<=4) [RHS<=0]` | #11635, #11669, #11731, #11737 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11778 `T-OR-D <- (ERECTED<=0, ID<=1, SPAN<=15, TYPE<=4) [RHS<=0]` | #11646 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11668 `T-OR-D <- (ERECTED<=9, LENGTH<=150, PURPOSE<=6, RIVER<=15, TYPE<=4) [RHS<=0]` | #11958 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11732 `T-OR-D <- (ID<=1, LANES<=1.5, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #11784, #11904 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11755 `T-OR-D <- (CLEAR-G<=15, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #11994 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #12022 `MATERIAL <- (ERECTED<=6, LOCATION<=14) [RHS<=5]` | #12021, #12040 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=MATERIAL, soglia 5 | #12023 `MATERIAL <- (ERECTED<=15, LOCATION<=0) [RHS<=5]` | #12029 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #12024 `MATERIAL <- (T-OR-D<=15) [RHS<=5]` | #12025, #12028 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #12032 `MATERIAL <- (ERECTED<=15, ID<=2, LOCATION<=14) [RHS<=5]` | #12039 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #12036 `MATERIAL <- (CLEAR-G<=15, ID<=1, LOCATION<=2) [RHS<=5]` | #12033 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12112 `MATERIAL <- (ERECTED<=15, ID<=1, LOCATION<=0) [RHS<=3]` | #12360, #12368, #12458, #12478 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #12773 `MATERIAL <- (ERECTED<=6, ID<=1, LOCATION<=0) [RHS<=0]` | #12966, #13020, #13148, #13165, #13166, #13193, #13318, #13319, #13368, #13435, #13436 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #13530 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=11) [RHS<=6]` | #13487, #13628, #13718, #13719 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #13514 `SPAN <- (LENGTH<=140, LOCATION<=3, REL-L<=0) [RHS<=6]` | #13488, #13492, #13513, #13572 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=SPAN, soglia 6 | #13489 `SPAN <- (CLEAR-G<=15, LANES<=0.9, LOCATION<=0, T-OR-D<=15, TYPE<=7) [RHS<=6]` | #13503, #13552, #13565, #13611, #13678 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13557 `SPAN <- (ID<=1, LENGTH<=150, LOCATION<=15, PURPOSE<=6) [RHS<=6]` | #13491, #13606 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13544 `SPAN <- (ERECTED<=0, RIVER<=11) [RHS<=6]` | #13497, #13516, #13587, #13646, #13661 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13499 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=1) [RHS<=6]` | #13502, #13550, #13551, #13576, #13604, #13618, #13619, #13620, #13621, #13622, #13636, #13657, #13658, #13675, #13676, #13699, #13724 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13500 `SPAN <- (ID<=1, LENGTH<=50, PURPOSE<=6) [RHS<=6]` | #13644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13574 `SPAN <- (ERECTED<=1, LOCATION<=5, PURPOSE<=3, REL-L<=0, T-OR-D<=15) [RHS<=6]` | #13507, #13561, #13562, #13671 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #13536 `SPAN <- (ERECTED<=3, ID<=1, LANES<=1.5, PURPOSE<=6, REL-L<=1, RIVER<=11) [RHS<=6]` | #13510, #13537, #13677 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13614 `SPAN <- (LENGTH<=20, LOCATION<=2) [RHS<=6]` | #13511, #13723 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13722 `SPAN <- (ERECTED<=9, LENGTH<=80) [RHS<=6]` | #13512, #13532, #13642 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #13708 `SPAN <- (ID<=1, LENGTH<=150, LOCATION<=4) [RHS<=6]` | #13524 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13525 `SPAN <- (ERECTED<=9, LENGTH<=90, TYPE<=5) [RHS<=6]` | #13534, #13702 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13547 `SPAN <- (ERECTED<=3, LOCATION<=7, PURPOSE<=3, REL-L<=0, RIVER<=11) [RHS<=6]` | #13526, #13538, #13591, #13592 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #13533 `SPAN <- (ERECTED<=15, ID<=3, LENGTH<=50) [RHS<=6]` | #13643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13558 `SPAN <- (ID<=3, LENGTH<=150, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #13542, #13595, #13608, #13632, #13637 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13553 `SPAN <- (CLEAR-G<=15, LOCATION<=0, PURPOSE<=5, T-OR-D<=15, TYPE<=7) [RHS<=6]` | #13610 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13566 `SPAN <- (ERECTED<=15, ID<=3, LENGTH<=90, LOCATION<=15) [RHS<=6]` | #13579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13569 `SPAN <- (LENGTH<=40, REL-L<=0, RIVER<=11) [RHS<=6]` | #13571, #13695 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #13573 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=13, T-OR-D<=15) [RHS<=6]` | #13655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13629 `SPAN <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=15) [RHS<=6]` | #13577, #13578, #13635, #13659, #13692 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13603 `SPAN <- (ID<=1, LOCATION<=3, MATERIAL<=2, PURPOSE<=3, REL-L<=0, RIVER<=11) [RHS<=6]` | #13581, #13633, #13669 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13584 `SPAN <- (ERECTED<=15, ID<=3, LENGTH<=80, TYPE<=7) [RHS<=6]` | #13703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13588 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=2, T-OR-D<=15) [RHS<=6]` | #13660, #13693, #13694 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13715 `SPAN <- (LENGTH<=150, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #13607, #13639 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13613 `SPAN <- (LENGTH<=140, LOCATION<=1) [RHS<=6]` | #13717 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13670 `SPAN <- (LENGTH<=140, LOCATION<=2, RIVER<=13) [RHS<=6]` | #13707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #13749 `SPAN <- (ID<=1, LANES<=1.5, LOCATION<=1, PURPOSE<=6, REL-L<=1, TYPE<=7) [RHS<=0]` | #13750, #14063, #14086 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #14149 `SPAN <- (ERECTED<=0, LOCATION<=1) [RHS<=0]` | #13789, #13811, #13813, #13859, #13864, #13865, #13874, #13875, #13881, #13884, #13900, #13961, #13965, #13975, #13986, #13987, #14008, #14023, #14025, #14027, #14083, #14084, #14098, #14101, #14103, #14114, #14129, #14130, #14131, #14153, #14203 | condizione ridondante × 31 |
| RHS=SPAN, soglia 0 | #13952 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=0, TYPE<=7) [RHS<=0]` | #13809, #13840, #13903, #13904, #14192, #14193, #14194 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #13814 `SPAN <- (CLEAR-G<=15, ERECTED<=0, LANES<=1.5, LOCATION<=2) [RHS<=0]` | #13908 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #13815 `SPAN <- (ID<=1, LANES<=1.5, LOCATION<=1, MATERIAL<=4, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #13909, #14176 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #13964 `SPAN <- (ERECTED<=0, LANES<=0.9, LOCATION<=2) [RHS<=0]` | #13896, #13939, #13974, #13976, #13995, #14021, #14024, #14026, #14060, #14100, #14102, #14111, #14115, #14154 | condizione ridondante × 14 |
| RHS=SPAN, soglia 0 | #14125 `SPAN <- (CLEAR-G<=15, ERECTED<=4, LOCATION<=0) [RHS<=0]` | #13910, #13911, #13912, #13913, #13962 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #14206 `REL-L <- (CLEAR-G<=15, LENGTH<=10, RIVER<=11) [RHS<=2]` | #14226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14211 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14292 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=11, SPAN<=15) [RHS<=2]` | #14212, #14244, #14272, #14297, #14356 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #14371 `REL-L <- (ERECTED<=8, ID<=1, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14213, #14357, #14411, #14450, #14471 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14260 `REL-L <- (ERECTED<=8, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14215, #14216, #14256, #14367, #14434, #14483, #14484, #14489, #14498, #14500 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14410 `REL-L <- (LANES<=1.5, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #14223, #14306 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14224 `REL-L <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #14227, #14403, #14419, #14420 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #14225 `REL-L <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=12) [RHS<=2]` | #14416, #14495 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14228 `REL-L <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=70, RIVER<=11) [RHS<=2]` | #14359, #14360 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14252 `REL-L <- (ERECTED<=8, ID<=1, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14233, #14279, #14482, #14485 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14348 `REL-L <- (LENGTH<=30, PURPOSE<=6, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14235, #14263, #14264, #14354, #14373, #14394, #14412, #14414, #14470, #14503, #14504, #14525, #14528, #14529, #14530 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #14361 `REL-L <- (LENGTH<=10, MATERIAL<=2, PURPOSE<=7) [RHS<=2]` | #14236, #14238, #14239, #14240, #14241, #14242, #14266, #14316, #14321, #14429 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14338 `REL-L <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, T-OR-D<=15) [RHS<=2]` | #14237, #14339 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14397 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6) [RHS<=2]` | #14247 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14432 `REL-L <- (ERECTED<=15, RIVER<=11, SPAN<=15, TYPE<=4) [RHS<=2]` | #14248, #14255, #14267, #14362, #14454, #14479, #14526 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14533 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=13, SPAN<=15) [RHS<=2]` | #14251, #14258, #14278, #14293, #14396, #14406, #14499, #14517, #14552 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=REL-L, soglia 2 | #14444 `REL-L <- (ID<=1, LENGTH<=70, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #14253, #14465, #14532 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14294 `REL-L <- (ERECTED<=15, SPAN<=5, TYPE<=4) [RHS<=2]` | #14254, #14556 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14259 `REL-L <- (ERECTED<=15, LOCATION<=2, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14261, #14283, #14284, #14433, #14477, #14542 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14418 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=110, LOCATION<=13) [RHS<=2]` | #14262, #14347, #14516, #14551 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14307 `REL-L <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #14265, #14480 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14567 `REL-L <- (ERECTED<=2, LENGTH<=60) [RHS<=2]` | #14268, #14269, #14273, #14274, #14291, #14309, #14312, #14323, #14342, #14351, #14383, #14384, #14391, #14392, #14398, #14421, #14424, #14431, #14451, #14520, #14536, #14537, #14543, #14544 | condizione ridondante × 24 |
| RHS=REL-L, soglia 2 | #14455 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #14277, #14298 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14287 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14386, #14541 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14296 `REL-L <- (ERECTED<=0, PURPOSE<=6, RIVER<=11) [RHS<=2]` | #14358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14355 `REL-L <- (LENGTH<=20, MATERIAL<=2, SPAN<=5, T-OR-D<=15) [RHS<=2]` | #14302, #14372 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14350 `REL-L <- (ID<=1, LENGTH<=150, TYPE<=4) [RHS<=2]` | #14311 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14313 `REL-L <- (ERECTED<=15, ID<=1, SPAN<=5, TYPE<=4) [RHS<=2]` | #14488 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14314 `REL-L <- (CLEAR-G<=15, LENGTH<=70, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14317 `REL-L <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #14318 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14481 `REL-L <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=20, TYPE<=7) [RHS<=2]` | #14349, #14559 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14382 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=150, RIVER<=11, SPAN<=5) [RHS<=2]` | #14448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14393 `REL-L <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=20, TYPE<=7) [RHS<=2]` | #14531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14395 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=11, SPAN<=15) [RHS<=2]` | #14550 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14399 `REL-L <- (CLEAR-G<=15, LANES<=1.5, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14426 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=15) [RHS<=2]` | #14407 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14415 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=60, LOCATION<=15) [RHS<=2]` | #14417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14427 `REL-L <- (CLEAR-G<=15, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #14428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14435 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, SPAN<=15) [RHS<=2]` | #14446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14441 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, RIVER<=11) [RHS<=2]` | #14545, #14546 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14506 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=15) [RHS<=2]` | #14464, #14468, #14548 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14507 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=15) [RHS<=2]` | #14549 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14535 `REL-L <- (CLEAR-G<=15, LENGTH<=70, RIVER<=11, TYPE<=5) [RHS<=2]` | #14511, #14558 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14518 `REL-L <- (ERECTED<=5, LOCATION<=1) [RHS<=2]` | #14540 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14521 `REL-L <- (ID<=2, LENGTH<=30, MATERIAL<=4, PURPOSE<=6) [RHS<=2]` | #14522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14572 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, T-OR-D<=15, TYPE<=5) [RHS<=1]` | #14775, #15022 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14674 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #14573, #14616, #14666, #14667, #14683, #14867, #14993, #15008, #15077, #15138 | condizione ridondante × 10 |
| RHS=REL-L, soglia 1 | #14854 `REL-L <- (ERECTED<=5, ID<=1, LANES<=1.5, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=1]` | #14574, #14784, #14785, #14856, #14905, #14975 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14658 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=11, SPAN<=15, TYPE<=5) [RHS<=1]` | #14580, #14651, #14652, #14661, #14662, #14758, #14759, #14760, #14761, #14781, #14782, #14801, #14819, #14838, #14839, #14936, #14937, #14939, #14986, #14987, #15011, #15012, #15039, #15041, #15139, #15140 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14588 `REL-L <- (ERECTED<=2, ID<=1, LANES<=1.5, LOCATION<=5, MATERIAL<=2, T-OR-D<=15) [RHS<=1]` | #14650, #14702, #14703, #14847, #15148 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14779 `REL-L <- (ERECTED<=0, ID<=1, LOCATION<=9, T-OR-D<=15) [RHS<=1]` | #14599, #14600, #14619, #14660, #14678, #14704, #14716, #14736, #14776, #14840, #14848, #14875, #14876, #14913, #14914, #15026, #15027, #15040, #15079, #15104 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #15085 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=8, SPAN<=5, TYPE<=5) [RHS<=1]` | #14604, #14605, #14606, #14608, #14764, #14788, #14789, #14812, #14869, #14870, #14872, #14974, #15009, #15010, #15054, #15055, #15056, #15057, #15087, #15088 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #15072 `REL-L <- (ERECTED<=5, LOCATION<=1, TYPE<=5) [RHS<=1]` | #14612, #14623, #14647, #14664, #14681, #14686, #14687, #14753, #14824, #14921, #14969, #14976, #15000, #15006, #15007, #15028, #15060, #15073, #15090, #15147 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14615 `REL-L <- (LENGTH<=0, MATERIAL<=4, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #14614, #14744 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14653 `REL-L <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #14654, #14655, #14676, #14677, #14814, #14815, #15102 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14842 `REL-L <- (CLEAR-G<=15, ERECTED<=2, LANES<=1.5, LENGTH<=20) [RHS<=1]` | #14765, #14916, #14918, #14920, #15013, #15099, #15146 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #15241 `REL-L <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #15168, #15219, #15242, #15267, #15268, #15359, #15361, #15362, #15596, #15597, #15598, #15652, #15653, #15654, #16121, #16165, #16166, #16198 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #15480 `REL-L <- (ERECTED<=0, LANES<=1.5, LOCATION<=9, PURPOSE<=6, T-OR-D<=15) [RHS<=0]` | #15177, #15205, #15280, #15389, #15440, #15441, #15516, #15517, #15635, #15636, #15688, #15810, #15817, #15915, #15956, #16036, #16037 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #15237 `REL-L <- (CLEAR-G<=15, ERECTED<=5, LANES<=1.5, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #15206, #15430, #15442, #15481, #15529, #15591, #15592, #15623, #15752, #15791, #15793, #15917, #15918, #15937, #16012, #16110, #16156, #16158 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=REL-L, soglia 0 | #15367 `REL-L <- (CLEAR-G<=15, ERECTED<=1, LENGTH<=20) [RHS<=0]` | #15355, #15358, #15466, #15728, #15783, #15786, #16008, #16048, #16113, #16143, #16161, #16197 | condizione ridondante × 12 |
| RHS=REL-L, soglia 0 | #15374 `REL-L <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=20, LOCATION<=1) [RHS<=0]` | #15376, #16031, #16162, #16163 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #16020 `REL-L <- (CLEAR-G<=15, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #15697 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #16230 `TYPE <- (ERECTED<=6, RIVER<=1) [RHS<=8]` | #16212 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #16214 `TYPE <- (ERECTED<=15, LOCATION<=0) [RHS<=8]` | #16219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #16215 `TYPE <- (T-OR-D<=15) [RHS<=8]` | #16218, #16231 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #16226 `TYPE <- (CLEAR-G<=15, ID<=1, LOCATION<=2) [RHS<=8]` | #16223 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #16225 `TYPE <- (ID<=2, LOCATION<=0, PURPOSE<=6) [RHS<=8]` | #16227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16374 `TYPE <- (LANES<=1.5, LENGTH<=70, LOCATION<=15, MATERIAL<=4) [RHS<=7]` | #16232, #16235, #16267, #16268, #16272, #16286, #16471, #16472, #16513, #16533, #16575, #16576, #16753 | condizione ridondante × 11; sbilanciata × 2 |
| RHS=TYPE, soglia 7 | #16244 `TYPE <- (ERECTED<=15, LENGTH<=30, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #16233, #16299, #16569, #16684 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16452 `TYPE <- (LENGTH<=20, MATERIAL<=2, RIVER<=11, SPAN<=5) [RHS<=7]` | #16234, #16340, #16367, #16375, #16409, #16483, #16614, #16637 | condizione ridondante × 8 |
| RHS=TYPE, soglia 7 | #16236 `TYPE <- (ID<=1, LANES<=1.5, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #16292, #16323, #16485, #16702, #16708 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16237 `TYPE <- (ID<=1, LENGTH<=140, RIVER<=11, SPAN<=5) [RHS<=7]` | #16280, #16362, #16522, #16572, #16624, #16668, #16764, #16767 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #16408 `TYPE <- (LANES<=1.5, LENGTH<=140, MATERIAL<=2, REL-L<=0, SPAN<=5) [RHS<=7]` | #16238, #16308, #16410, #16422, #16423, #16703 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16241 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=70, RIVER<=11) [RHS<=7]` | #16252, #16261, #16263, #16269, #16277, #16279, #16281, #16326, #16346, #16349, #16414, #16425, #16494, #16498, #16499, #16605, #16690, #16692, #16707 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=TYPE, soglia 7 | #16538 `TYPE <- (LENGTH<=70, LOCATION<=10, MATERIAL<=2) [RHS<=7]` | #16245, #16256, #16257, #16258, #16259, #16276, #16287, #16289, #16295, #16311, #16313, #16341, #16343, #16344, #16351, #16352, #16363, #16369, #16383, #16402, #16416, #16441, #16442, #16443, #16444, #16479, #16514, #16517, #16574, #16588, #16649, #16656, #16665, #16666, #16667, #16671, #16672, #16688, #16689, #16719 | condizione ridondante × 40 |
| RHS=TYPE, soglia 7 | #16333 `TYPE <- (ERECTED<=15, LENGTH<=150, LOCATION<=3, REL-L<=0) [RHS<=7]` | #16246, #16255, #16265, #16315, #16319, #16350, #16358, #16372, #16481, #16516, #16618, #16634, #16670, #16710, #16721, #16755 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 7 | #16247 `TYPE <- (CLEAR-G<=15, LENGTH<=120, LOCATION<=0) [RHS<=7]` | #16254, #16507, #16760 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16248 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=2) [RHS<=7]` | #16294 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16251 `TYPE <- (ERECTED<=11, LENGTH<=70, RIVER<=11) [RHS<=7]` | #16376, #16391, #16484, #16549, #16602, #16609, #16724, #16735, #16744 | condizione ridondante × 9 |
| RHS=TYPE, soglia 7 | #16541 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=7]` | #16253, #16314, #16401, #16712, #16728 | condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #16302 `TYPE <- (ERECTED<=15, LANES<=1.5, LOCATION<=1, MATERIAL<=4, SPAN<=5) [RHS<=7]` | #16266, #16680 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16275 `TYPE <- (CLEAR-G<=15, LENGTH<=70, REL-L<=0, RIVER<=1) [RHS<=7]` | #16271, #16274, #16285, #16288, #16293, #16342, #16355, #16393, #16396, #16492, #16512, #16528, #16529, #16530, #16657, #16662, #16674 | condizione ridondante × 12; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16304 `TYPE <- (ERECTED<=7, LOCATION<=1, REL-L<=0, SPAN<=5) [RHS<=7]` | #16273, #16306 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16673 `TYPE <- (LANES<=1.5, LENGTH<=70, MATERIAL<=4, RIVER<=11) [RHS<=7]` | #16278, #16312, #16415, #16589, #16590, #16596, #16621, #16654, #16720, #16722 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=TYPE, soglia 7 | #16357 `TYPE <- (CLEAR-G<=15, LENGTH<=100, LOCATION<=4, PURPOSE<=6) [RHS<=7]` | #16282, #16639, #16640, #16655 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #16310 `TYPE <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, RIVER<=11) [RHS<=7]` | #16291, #16301, #16413, #16534, #16547, #16551, #16560, #16561, #16567, #16581, #16585, #16587, #16623, #16725 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 7 | #16298 `TYPE <- (ERECTED<=15, ID<=3, LENGTH<=100, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #16772 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16407 `TYPE <- (ID<=1, LENGTH<=20, MATERIAL<=2) [RHS<=7]` | #16307, #16360, #16361, #16388, #16389, #16428, #16486, #16487, #16488, #16493, #16504, #16532, #16570, #16593, #16638, #16678, #16685, #16738, #16758 | condizione ridondante × 19 |
| RHS=TYPE, soglia 7 | #16353 `TYPE <- (LENGTH<=20, LOCATION<=3, PURPOSE<=7, REL-L<=0) [RHS<=7]` | #16317, #16417, #16600, #16633, #16641, #16660 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #16439 `TYPE <- (CLEAR-G<=15, ERECTED<=8, LENGTH<=150, LOCATION<=4) [RHS<=7]` | #16318, #16453, #16500, #16553, #16565, #16693, #16742 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #16320 `TYPE <- (ID<=1, LANES<=1.5, LENGTH<=140, LOCATION<=15, SPAN<=5) [RHS<=7]` | #16404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16395 `TYPE <- (ID<=1, LENGTH<=150, LOCATION<=4, MATERIAL<=4) [RHS<=7]` | #16321, #16386, #16398, #16480, #16523, #16524, #16594, #16675, #16676, #16683, #16695, #16717, #16718, #16739, #16741, #16743, #16754, #16766 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=TYPE, soglia 7 | #16505 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=10, SPAN<=3) [RHS<=7]` | #16327 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16506 `TYPE <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=15, SPAN<=5) [RHS<=7]` | #16328, #16613 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #16334 `TYPE <- (ERECTED<=11, LENGTH<=150, LOCATION<=4, REL-L<=0) [RHS<=7]` | #16336, #16338, #16419, #16445, #16446, #16612 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16434 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=110, LOCATION<=4) [RHS<=7]` | #16339, #16356, #16427, #16437, #16562, #16607, #16608, #16643, #16752 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 7 | #16509 `TYPE <- (LENGTH<=120, LOCATION<=0, REL-L<=0) [RHS<=7]` | #16348, #16371, #16397, #16403, #16510, #16511, #16515, #16540, #16557, #16648, #16658, #16659, #16661, #16701, #16713, #16714 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 7 | #16635 `TYPE <- (CLEAR-G<=15, LENGTH<=100, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=7]` | #16354, #16705 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16359 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=8, PURPOSE<=6) [RHS<=7]` | #16508, #16761 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16365 `TYPE <- (LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=7]` | #16429, #16615, #16711 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16539 `TYPE <- (LENGTH<=30, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #16366, #16616, #16631, #16647 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16438 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=40, LOCATION<=15) [RHS<=7]` | #16368, #16385, #16645, #16664 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #16473 `TYPE <- (CLEAR-G<=15, LENGTH<=90, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=7]` | #16370, #16412, #16636 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16457 `TYPE <- (ERECTED<=15, LENGTH<=110, LOCATION<=4, MATERIAL<=2) [RHS<=7]` | #16373, #16736 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16381 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=7]` | #16704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16382 `TYPE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=140, REL-L<=0, SPAN<=5) [RHS<=7]` | #16489 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16469 `TYPE <- (ERECTED<=15, LENGTH<=80, LOCATION<=3) [RHS<=7]` | #16384, #16591, #16679 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16449 `TYPE <- (ID<=1, LANES<=1.5, LENGTH<=100, MATERIAL<=2) [RHS<=7]` | #16387, #16595, #16762 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16405 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=100, REL-L<=0, SPAN<=5) [RHS<=7]` | #16478, #16573, #16747 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #16411 `TYPE <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=100, LOCATION<=15) [RHS<=7]` | #16748 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16625 `TYPE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=140, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=7]` | #16424, #16650, #16651, #16652 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16436 `TYPE <- (CLEAR-G<=15, ERECTED<=12, LENGTH<=100, LOCATION<=11) [RHS<=7]` | #16426, #16550, #16566, #16663, #16731, #16732 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #16448 `TYPE <- (ERECTED<=15, ID<=1, LENGTH<=70, RIVER<=11) [RHS<=7]` | #16482, #16526, #16610, #16706, #16737 | condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #16450 `TYPE <- (ERECTED<=6, LANES<=1.5, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #16629 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16465 `TYPE <- (ERECTED<=11, LENGTH<=80, LOCATION<=5) [RHS<=7]` | #16459, #16467, #16552, #16554, #16733 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16466 `TYPE <- (ERECTED<=10, LENGTH<=80, LOCATION<=7) [RHS<=7]` | #16501, #16644 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16470 `TYPE <- (CLEAR-G<=15, ID<=3, LENGTH<=70, RIVER<=11, SPAN<=5) [RHS<=7]` | #16571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16577 `TYPE <- (ERECTED<=11, LENGTH<=100, REL-L<=0, SPAN<=5) [RHS<=7]` | #16477, #16746 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16496 `TYPE <- (ERECTED<=15, LANES<=0.9, LENGTH<=100, LOCATION<=15) [RHS<=7]` | #16521, #16542, #16543, #16716 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #16599 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=7]` | #16630 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16622 `TYPE <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=15, MATERIAL<=4) [RHS<=7]` | #16756 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16632 `TYPE <- (LENGTH<=0, MATERIAL<=2, RIVER<=11) [RHS<=7]` | #16677, #16681, #16768 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #16957 `TYPE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=100, REL-L<=1, RIVER<=1) [RHS<=6]` | #16773, #16838, #16958, #16989, #16997, #16998, #17001, #17036, #17037, #17151, #17181, #17196, #17220, #17240 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 3 |
| RHS=TYPE, soglia 6 | #16872 `TYPE <- (LENGTH<=0, LOCATION<=0) [RHS<=6]` | #16778, #16788, #16798, #16811, #16814, #16815, #16819, #16856, #16857, #16858, #16875, #16882, #16906, #16924, #16942, #16996, #17014, #17016, #17020, #17031, #17032, #17069, #17090, #17105, #17142, #17262, #17310, #17352, #17358, #17367, #17417, #17418, #17421, #17453, #17512 | condizione ridondante × 35 |
| RHS=TYPE, soglia 6 | #16947 `TYPE <- (ERECTED<=11, LENGTH<=10, LOCATION<=15) [RHS<=6]` | #16779, #16797, #16900, #16920, #16928, #16930, #16932, #16933, #16934, #16935, #16941, #16949, #17015, #17042, #17066, #17086, #17088, #17131, #17132, #17133, #17231, #17267, #17271, #17272, #17273, #17277, #17279, #17342, #17344, #17502, #17504, #17520 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #16895 `TYPE <- (ID<=1, LENGTH<=70, LOCATION<=4, MATERIAL<=4) [RHS<=6]` | #16781, #16782, #16784, #16789, #16821, #16827, #16828, #16830, #16833, #16851, #16853, #16862, #16863, #16876, #16908, #16909, #16910, #16914, #16917, #16937, #16963, #16964, #17003, #17041, #17046, #17049, #17050, #17064, #17065, #17116, #17117, #17152, #17153, #17185, #17200, #17208, #17214, #17221, #17246, #17251, #17260, #17305, #17336, #17380, #17381, #17399, #17412, #17436, #17460, #17476, #17487, #17497, #17498, #17505 | condizione ridondante × 49; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 6 | #17456 `TYPE <- (CLEAR-G<=15, LENGTH<=90, LOCATION<=3, REL-L<=1, SPAN<=3) [RHS<=6]` | #16785, #16793, #16822, #16885, #17295, #17296, #17313, #17314, #17320, #17321, #17405, #17464, #17465 | condizione ridondante × 13 |
| RHS=TYPE, soglia 6 | #16946 `TYPE <- (ERECTED<=15, LENGTH<=80, LOCATION<=2) [RHS<=6]` | #16786, #16787, #16791, #16792, #16800, #16834, #16837, #16843, #16846, #16861, #16877, #16881, #16894, #16919, #16940, #16972, #16983, #16995, #17019, #17030, #17085, #17093, #17120, #17149, #17188, #17195, #17212, #17403, #17451, #17461, #17484, #17485 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #16913 `TYPE <- (ERECTED<=15, ID<=1, LENGTH<=140, LOCATION<=14, RIVER<=13, SPAN<=5) [RHS<=6]` | #16790 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #16831 `TYPE <- (CLEAR-G<=15, LENGTH<=100, LOCATION<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=15) [RHS<=6]` | #16794, #17063, #17406 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #17257 `TYPE <- (ID<=1, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #16795, #16799, #16807, #16808, #16820, #16840, #16859, #16871, #16897, #16902, #16921, #16938, #16966, #16968, #16993, #17004, #17006, #17048, #17100, #17124, #17162, #17186, #17206, #17209, #17210, #17224, #17316, #17317, #17318, #17337, #17339, #17365, #17411, #17420, #17538 | condizione ridondante × 35 |
| RHS=TYPE, soglia 6 | #17228 `TYPE <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=2) [RHS<=6]` | #16803, #17035, #17470 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #16903 `TYPE <- (ID<=1, LENGTH<=0, MATERIAL<=2) [RHS<=6]` | #16809, #16832, #16852, #16864, #16896, #16898, #16936, #16961, #16967, #16969, #17000, #17005, #17017, #17067, #17103, #17127, #17182, #17205, #17338, #17355, #17398, #17413, #17463, #17539 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #17237 `TYPE <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=6]` | #16812, #16839, #16962, #17190, #17265, #17312, #17348 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16860 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #16817, #16818, #16823, #16824, #16825, #16826, #16925, #16926, #16927, #16959, #17062, #17083, #17125, #17141, #17143, #17197, #17241, #17253, #17254, #17255, #17269, #17303, #17311, #17319, #17356, #17382, #17462, #17481, #17529, #17530 | condizione ridondante × 30 |
| RHS=TYPE, soglia 6 | #17229 `TYPE <- (CLEAR-G<=15, LENGTH<=20, LOCATION<=3) [RHS<=6]` | #16836, #17026, #17107, #17123, #17469, #17534 | condizione ridondante × 6 |
| RHS=TYPE, soglia 6 | #16841 `TYPE <- (LANES<=1.5, LENGTH<=140, MATERIAL<=2, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=6]` | #16842, #17459 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=TYPE, soglia 6 | #16866 `TYPE <- (ERECTED<=15, LENGTH<=110, LOCATION<=3, PURPOSE<=7, T-OR-D<=15) [RHS<=6]` | #16878, #16886, #16899, #16929, #16976, #16978, #17008, #17053, #17101, #17102, #17144, #17216, #17258, #17304, #17332, #17333, #17345, #17346, #17374, #17379, #17402, #17455, #17531, #17532 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=TYPE, soglia 6 | #16986 `TYPE <- (ERECTED<=11, LENGTH<=70, LOCATION<=5, T-OR-D<=15) [RHS<=6]` | #16867, #16869, #16980, #16988, #17287, #17288, #17290, #17292, #17309, #17519 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17394 `TYPE <- (ERECTED<=15, LANES<=0.9, LENGTH<=100, LOCATION<=15, RIVER<=13, T-OR-D<=15) [RHS<=6]` | #16870, #17511 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #16873 `TYPE <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=2, PURPOSE<=6) [RHS<=6]` | #17106, #17227, #17468, #17533 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16948 `TYPE <- (ERECTED<=15, LENGTH<=20, LOCATION<=3) [RHS<=6]` | #16880, #16887, #16907, #16922, #16943, #16981, #17018, #17028, #17092, #17134, #17187, #17189, #17207, #17297, #17307, #17308, #17341, #17343, #17443, #17445, #17492, #17507 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #17385 `TYPE <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=0, SPAN<=5) [RHS<=6]` | #16884, #17298 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #17177 `TYPE <- (ERECTED<=8, LANES<=1.5, LENGTH<=60, LOCATION<=15, T-OR-D<=15) [RHS<=6]` | #16915, #17393, #17480 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16945 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, T-OR-D<=15) [RHS<=6]` | #16977, #16985, #17044, #17115, #17201, #17372 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17054 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=40, LOCATION<=15, T-OR-D<=15) [RHS<=6]` | #16951, #16953, #16955, #17009, #17025, #17055, #17056, #17058, #17060, #17075, #17076, #17098, #17109, #17112, #17171, #17176, #17335, #17391, #17426 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=TYPE, soglia 6 | #16984 `TYPE <- (ERECTED<=10, LENGTH<=70, LOCATION<=6, T-OR-D<=15) [RHS<=6]` | #16987, #17291 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17007 `TYPE <- (ID<=1, LENGTH<=20, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=6]` | #17057, #17129, #17268, #17430 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #17051 `TYPE <- (ID<=1, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #17094, #17147, #17148, #17150, #17167, #17168, #17180, #17211, #17250, #17252, #17274, #17276, #17283, #17289, #17293, #17294, #17324, #17340, #17408, #17409, #17423, #17424, #17431, #17432, #17434, #17439, #17441, #17442, #17494 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=TYPE, soglia 6 | #17175 `TYPE <- (ERECTED<=15, LANES<=0.9, LENGTH<=110, LOCATION<=4, T-OR-D<=15) [RHS<=6]` | #17096, #17111, #17217, #17218, #17284, #17285, #17286, #17351, #17371, #17392 | condizione ridondante × 10 |
| RHS=TYPE, soglia 6 | #17170 `TYPE <- (ERECTED<=15, LANES<=0.9, LENGTH<=100, LOCATION<=6, T-OR-D<=15) [RHS<=6]` | #17099, #17104, #17154, #17178, #17202, #17203, #17390, #17425, #17475 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17126 `TYPE <- (ID<=1, LENGTH<=140, LOCATION<=4, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #17363 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17199 `TYPE <- (ERECTED<=15, LOCATION<=0, SPAN<=5) [RHS<=6]` | #17128, #17225, #17275, #17282, #17496 | condizione ridondante × 5 |
| RHS=TYPE, soglia 6 | #17226 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=4, PURPOSE<=6, T-OR-D<=15) [RHS<=6]` | #17192 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17236 `TYPE <- (ERECTED<=15, LOCATION<=0, PURPOSE<=7, REL-L<=1, SPAN<=15) [RHS<=6]` | #17483 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17239 `TYPE <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=6]` | #17281 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17263 `TYPE <- (ERECTED<=15, LOCATION<=0, MATERIAL<=2, REL-L<=1) [RHS<=6]` | #17334 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17300 `TYPE <- (CLEAR-G<=15, LENGTH<=100, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #17450, #17457 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17540 `TYPE <- (ID<=1, LENGTH<=150, LOCATION<=0) [RHS<=6]` | #17364, #17407, #17419, #17486 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #17452 `TYPE <- (LANES<=0.9, LENGTH<=150, LOCATION<=1, REL-L<=0) [RHS<=6]` | #17366, #17386, #17397, #17454, #17535 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #17478 `TYPE <- (ERECTED<=11, LENGTH<=70, LOCATION<=15, RIVER<=11, T-OR-D<=15) [RHS<=6]` | #17479 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17517 `TYPE <- (ERECTED<=11, LENGTH<=100, LOCATION<=15, RIVER<=13, SPAN<=3, T-OR-D<=15) [RHS<=6]` | #17518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #17594 `TYPE <- (ERECTED<=15, LENGTH<=150, LOCATION<=1, PURPOSE<=7, SPAN<=5) [RHS<=5]` | #17542, #17543, #17550, #17573, #17574, #17586, #17622, #17629, #17638, #17672, #17693, #17696, #17697, #17728, #17729, #17731, #17732, #17743, #17744, #17750, #17751, #17767, #17768, #17785, #17799 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 5 | #17544 `TYPE <- (ID<=1, LANES<=1.5, LOCATION<=0, MATERIAL<=2) [RHS<=5]` | #17551, #17566, #17567, #17568, #17570, #17571, #17576, #17581, #17587, #17592, #17593, #17605, #17615, #17621, #17633, #17650, #17666, #17671, #17674, #17676, #17682, #17685, #17712, #17769, #17773, #17793, #17809 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 5 | #17545 `TYPE <- (ID<=1, LANES<=1.5, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #17553, #17675, #17681, #17683, #17701, #17741, #17772, #17792, #17807, #17812 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 3 |
| RHS=TYPE, soglia 5 | #17546 `TYPE <- (ERECTED<=6, ID<=1, LANES<=1.5, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #17548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #17640 `TYPE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=80, LOCATION<=4, REL-L<=1) [RHS<=5]` | #17549, #17572, #17612, #17626, #17725, #17800 | condizione ridondante × 6 |
| RHS=TYPE, soglia 5 | #17591 `TYPE <- (LANES<=1.5, LENGTH<=70, LOCATION<=1, MATERIAL<=2) [RHS<=5]` | #17558, #17584, #17590, #17599, #17601, #17602, #17614, #17616, #17631, #17641, #17658, #17669, #17698, #17715, #17756, #17759, #17771, #17778, #17805, #17808, #17821 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 5 | #17598 `TYPE <- (LANES<=1.5, LENGTH<=90, LOCATION<=4, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #17559, #17560, #17577, #17578, #17579, #17580, #17600, #17603, #17608, #17609, #17623, #17649, #17657, #17680, #17709, #17713, #17739, #17747, #17754, #17766, #17774, #17794, #17801, #17817, #17818 | condizione ridondante × 20; sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #17692 `TYPE <- (CLEAR-G<=15, ID<=2, LANES<=1.5, LOCATION<=0, MATERIAL<=2) [RHS<=5]` | #17561, #17710, #17755, #17758, #17760, #17775, #17779, #17784, #17806, #17819 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #17595 `TYPE <- (ERECTED<=0, REL-L<=0, RIVER<=1, T-OR-D<=15) [RHS<=5]` | #17704, #17736 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #17757 `TYPE <- (CLEAR-G<=15, LENGTH<=140, LOCATION<=0, SPAN<=5) [RHS<=5]` | #17634 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #17651 `TYPE <- (CLEAR-G<=15, LENGTH<=40, LOCATION<=11, PURPOSE<=6, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=5]` | #17652, #17653 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 5 | #17749 `TYPE <- (ERECTED<=15, ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=15) [RHS<=5]` | #17816 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #17765 `TYPE <- (ERECTED<=15, ID<=1, LANES<=1.5, LOCATION<=1, PURPOSE<=6, SPAN<=5) [RHS<=5]` | #17777, #17798 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 4 | #17822 `TYPE <- (ERECTED<=15, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #17823, #17824, #17825, #17828, #17829, #17833 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 4 | #17827 `TYPE <- (LANES<=0.9, LENGTH<=0, REL-L<=0, SPAN<=5) [RHS<=4]` | #17835 | condizione ridondante × 1 |
| RHS=TYPE, soglia 4 | #17830 `TYPE <- (ID<=1, LANES<=0.9, LENGTH<=20, REL-L<=1, SPAN<=5) [RHS<=4]` | #17831, #17832, #17834 | condizione ridondante × 3 |
| RHS=TYPE, soglia 0 | #18603 `TYPE <- (LENGTH<=0, LOCATION<=0, SPAN<=5) [RHS<=0]` | #17837, #17839, #17840, #17846, #17851, #17855, #17856, #17857, #17866, #17873, #17879, #17887, #17894, #17895, #17896, #17897, #17910, #17911, #17919, #17922, #17925, #17930, #17947, #17954, #17957, #17982, #17983, #17984, #17988, #17997, #18007, #18008, #18014, #18015, #18017, #18018, #18019, #18020, #18021, #18032, #18034, #18036, #18039, #18100, #18150, #18251, #18252, #18259, #18267, #18269, #18271, #18275, #18279, #18299, #18300, #18308, #18311, #18313, #18318, #18324, #18325, #18326, #18327, #18328, #18332, #18333, #18334, #18335, #18336, #18338, #18358, #18369, #18371, #18372, #18374, #18375, #18379, #18381, #18385, #18388, #18390, #18392, #18393, #18394, #18395, #18397, #18404, #18409, #18410, #18411, #18412, #18414, #18417, #18426, #18449, #18458, #18470, #18475, #18504, #18519, #18527, #18539, #18546, #18553, #18556, #18559, #18562, #18571, #18583, #18588, #18589, #18615, #18621, #18626, #18638, #18639, #18642, #18645, #18646, #18647, #18648, #18652, #18653, #18660, #18661, #18667, #18668, #18669, #18670, #18672, #18681, #18708, #18723, #18724, #18729, #18743, #18744, #18745, #18746, #18747, #18753, #18768, #18771, #18776, #18781, #18782, #18798, #18800, #18801, #18802, #18834, #18839 | condizione ridondante × 151; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #17863 `TYPE <- (ERECTED<=15, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #17848, #17852, #17853, #17859, #17870, #17878, #17885, #17912, #17915, #17961, #17986, #18003, #18066, #18129, #18145, #18159, #18260, #18398, #18520, #18522, #18530, #18578, #18606, #18607, #18611, #18612, #18627 | condizione ridondante × 27 |
| RHS=TYPE, soglia 0 | #17849 `TYPE <- (ERECTED<=13, ID<=1, LANES<=1.5, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #17854, #17923, #17951, #18457, #18783 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #17867 `TYPE <- (LANES<=1.5, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #17860, #17861, #17877, #17884, #17889, #17900, #17917, #17926, #17927, #17937, #17952, #17975, #18013, #18048, #18050, #18281, #18302, #18303, #18304, #18305, #18306, #18340, #18347, #18493, #18506, #18552, #18574, #18579, #18591, #18592, #18593, #18597, #18629, #18631, #18643, #18644, #18683, #18684, #18727, #18728, #18733, #18763, #18799 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 0 | #18204 `TYPE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=70, LOCATION<=3, REL-L<=1) [RHS<=0]` | #17871, #17872, #17942, #17943, #18083, #18106, #18142, #18143, #18205, #18206, #18367, #18505, #18664, #18762 | condizione ridondante × 11; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #17976 `TYPE <- (LENGTH<=0, LOCATION<=11, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #17898, #17905, #17906, #17907, #17913, #17936, #17941, #17953, #17969, #18002, #18005, #18045, #18046, #18049, #18051, #18052, #18089, #18090, #18115, #18133, #18149, #18166, #18196, #18200, #18202, #18203, #18207, #18236, #18237, #18294, #18447, #18448, #18461, #18462, #18534, #18675, #18735, #18774, #18778, #18818, #18819, #18820, #18821 | condizione ridondante × 41; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #18135 `TYPE <- (LENGTH<=70, LOCATION<=0, REL-L<=0) [RHS<=0]` | #17901, #17902, #17908, #17928, #17939, #17940, #17974, #17977, #17992, #17993, #18035, #18047, #18075, #18136, #18148, #18180, #18274, #18366, #18700, #18707, #18734, #18737, #18777, #18794, #18838 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #18006 `TYPE <- (CLEAR-G<=15, LENGTH<=0, LOCATION<=11, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #17918, #18009, #18239, #18240, #18241, #18425, #18750, #18751 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #18445 `TYPE <- (CLEAR-G<=15, LENGTH<=0, LOCATION<=8, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #17965, #18022, #18146, #18147, #18301, #18403, #18761 | condizione ridondante × 7 |
| RHS=TYPE, soglia 0 | #18033 `TYPE <- (ID<=2, LANES<=1.5, LENGTH<=70, LOCATION<=4, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #17978, #17979, #17980, #18023, #18084, #18357, #18428, #18437, #18455, #18459, #18478, #18479, #18558, #18561, #18614, #18666, #18726 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 0 | #17994 `TYPE <- (LANES<=1.5, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #18004, #18068, #18073, #18085, #18245, #18254, #18843 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #18081 `TYPE <- (ERECTED<=15, LENGTH<=80, LOCATION<=0) [RHS<=0]` | #18028, #18056, #18070, #18072, #18111, #18113, #18174, #18210, #18221, #18226, #18262, #18266, #18312, #18331, #18359, #18360, #18382, #18619, #18620, #18624, #18655, #18679, #18695, #18718, #18738, #18748, #18749, #18770, #18779, #18803, #18822 | condizione ridondante × 31 |
| RHS=TYPE, soglia 0 | #18187 `TYPE <- (ERECTED<=15, LENGTH<=70, LOCATION<=1, PURPOSE<=7) [RHS<=0]` | #18044, #18067, #18086, #18092, #18093, #18094, #18109, #18137, #18138, #18139, #18140, #18141, #18152, #18153, #18155, #18161, #18165, #18170, #18177, #18189, #18190, #18193, #18194, #18293, #18315, #18316, #18396, #18406, #18413, #18415, #18419, #18436, #18450, #18460, #18473, #18484, #18487, #18488, #18489, #18518, #18521, #18533, #18545, #18554, #18557, #18560, #18573, #18575, #18577, #18580, #18604, #18608, #18610, #18622, #18628, #18636, #18637, #18665, #18671, #18688, #18696, #18697, #18703, #18715, #18717, #18725, #18742, #18752, #18754, #18769, #18790, #18823, #18840, #18841 | condizione ridondante × 70; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 0 | #18544 `TYPE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #18105 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #18383 `TYPE <- (LENGTH<=0, LOCATION<=2, MATERIAL<=2, PURPOSE<=6) [RHS<=0]` | #18280, #18307, #18348, #18349, #18454, #18468, #18474, #18532, #18541, #18542, #18543, #18618, #18630, #18632, #18656, #18674, #18690, #18710, #18720, #18736, #18773, #18789, #18807, #18836 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #18585 `TYPE <- (ERECTED<=0, LOCATION<=2, REL-L<=0, T-OR-D<=15) [RHS<=0]` | #18291, #18550 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #18337 `TYPE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=10, LOCATION<=2, SPAN<=5) [RHS<=0]` | #18529, #18730, #18731 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #18633 `TYPE <- (CLEAR-G<=15, LENGTH<=130, LOCATION<=0, SPAN<=5) [RHS<=0]` | #18431, #18732 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #18551 `TYPE <- (ERECTED<=1, LOCATION<=1, REL-L<=0, SPAN<=15, T-OR-D<=15) [RHS<=0]` | #18528 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 6686 | `PURPOSE <- (SPAN<=15) [RHS<=8]` | 258 |
| 6689 | `PURPOSE <- (LOCATION<=15) [RHS<=8]` | 237 |

Copertura: Cov(A→B) = 54.58%, Cov(B→A) = 100.00%; il minimo è 54.58%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18844 a 15313 regole riduce il termine quadratico di circa **1.5 volte** ((18844/15313)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 14604 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_42_5/soglia_15/rfd_potate_bridges_42_5_soglia_15.csv`
