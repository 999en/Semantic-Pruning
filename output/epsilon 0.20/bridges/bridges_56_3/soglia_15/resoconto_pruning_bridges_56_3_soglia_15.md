# Potatura semantica delle RFD — bridges_56_3, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_bridges.csv`
- Dataset: `bridges_56_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18844 |
| RFD dopo il pruning | 14198 |
| RFD rimosse | 4646 |
| Riduzione | 24.7% |
| Gruppi (RHS, soglia RHS) | 61 |
| Cluster totali | 14198 |
| Cluster con più di una RFD | 767 |
| Cluster da una sola RFD | 13431 |
| RFD con donor set vuoto (non fuse) | 13128 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.76x |

## Lettura del risultato

La riduzione è 24.7% (4646 regole su 18844). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 767 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=TYPE, soglia RHS=7. Cluster di 4 regole; rappresentante scelta: #16365 `TYPE <- (LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 16365 | `TYPE <- (LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=7]` | 4 | 13 | 0.1667 | 0.0000 | **rappresentante** |
| 16429 | `TYPE <- (ID<=3, LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=7]` | 5 | 13 | 0.1667 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #16429 ha 5 attributi LHS contro 4 di #16365, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=CLEAR-G, soglia RHS=0. Cluster di 83 regole; rappresentante scelta: #10802 `CLEAR-G <- (LENGTH<=50, LOCATION<=15, MATERIAL<=2, REL-L<=0) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 10552 | `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | 4 | 6 | 14.0000 | 0.1667 | sbilanciata (somma distanze 14.0000 contro 7.8667) |
| 10572 | `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | 4 | 6 | 14.0000 | 0.1667 | sbilanciata (somma distanze 14.0000 contro 7.8667) |
| 10802 | `CLEAR-G <- (LENGTH<=50, LOCATION<=15, MATERIAL<=2, REL-L<=0) [RHS<=0]` | 4 | 5 | 7.8667 | 0.0000 | **rappresentante** |
| 10803 | `CLEAR-G <- (LENGTH<=70, LOCATION<=7, MATERIAL<=2, REL-L<=0) [RHS<=0]` | 4 | 6 | 14.0000 | 0.1667 | sbilanciata (somma distanze 14.0000 contro 7.8667) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #10802 ha la somma di distanze minima (7.8667). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #10552 (14.0000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 15 | #3406 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1) [RHS<=15]` | #3446, #3447, #3452, #3468, #3489, #3500, #3509, #3518, #3524, #3542 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 15 | #3407 `LOCATION <- (ERECTED<=7, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=15]` | #3408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3409 `LOCATION <- (ERECTED<=15, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=4) [RHS<=15]` | #3473, #3485, #3496 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 15 | #3476 `LOCATION <- (LENGTH<=20, RIVER<=1, SPAN<=5) [RHS<=15]` | #3411, #3443, #3458, #3483, #3484, #3499, #3540 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 15 | #3412 `LOCATION <- (LENGTH<=80, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=15]` | #3539 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3461 `LOCATION <- (ERECTED<=15, ID<=1, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=15]` | #3414, #3427, #3462, #3463 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 15 | #3415 `LOCATION <- (ERECTED<=15, ID<=1, MATERIAL<=2, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=15]` | #3493 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3420 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1) [RHS<=15]` | #3486, #3512, #3525 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3421 `LOCATION <- (ERECTED<=7, LANES<=1.5, RIVER<=1) [RHS<=15]` | #3426, #3513 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3487 `LOCATION <- (ERECTED<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=15]` | #3425 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3491 `LOCATION <- (ID<=1, LENGTH<=90, RIVER<=1, TYPE<=6) [RHS<=15]` | #3428 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3495 `LOCATION <- (LENGTH<=20, REL-L<=0, RIVER<=11) [RHS<=15]` | #3449, #3454, #3475, #3508, #3510, #3519, #3522, #3541, #3543 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 15 | #3460 `LOCATION <- (LENGTH<=30, RIVER<=1, TYPE<=6) [RHS<=15]` | #3479, #3532 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 15 | #3466 `LOCATION <- (ERECTED<=9, LANES<=1.5, REL-L<=0, RIVER<=1, SPAN<=15) [RHS<=15]` | #3494 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3467 `LOCATION <- (CLEAR-G<=15, LENGTH<=110, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=15]` | #3544 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3498 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=1.5, MATERIAL<=2, RIVER<=1) [RHS<=15]` | #3533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3503 `LOCATION <- (ID<=1, PURPOSE<=6, RIVER<=1, SPAN<=15, TYPE<=4) [RHS<=15]` | #3504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3534 `LOCATION <- (ERECTED<=15, LANES<=1.5, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=15) [RHS<=15]` | #3536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3603 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=70, PURPOSE<=6) [RHS<=14]` | #3545, #3553, #3565, #3571, #3595, #3597 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 14 | #3547 `LOCATION <- (LENGTH<=90, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=14]` | #3548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3560 `LOCATION <- (ERECTED<=14, LENGTH<=150, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=14]` | #3555, #3599 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 14 | #3558 `LOCATION <- (ERECTED<=15, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=14]` | #3556, #3557, #3568 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 14 | #3559 `LOCATION <- (ID<=2, LENGTH<=40, REL-L<=1, RIVER<=11, TYPE<=6) [RHS<=14]` | #3572 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3581 `LOCATION <- (LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1, T-OR-D<=15, TYPE<=7) [RHS<=14]` | #3589, #3596 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 14 | #3582 `LOCATION <- (ID<=2, LENGTH<=30, RIVER<=1, TYPE<=6) [RHS<=14]` | #3584 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3587 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=14]` | #3590, #3606 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 14 | #3593 `LOCATION <- (ERECTED<=7, LANES<=1.5, RIVER<=1, TYPE<=7) [RHS<=14]` | #3594, #3607 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3609 `LOCATION <- (LENGTH<=20, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=13]` | #3659, #3689, #3690 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 13 | #3611 `LOCATION <- (ID<=2, LENGTH<=30, MATERIAL<=4, RIVER<=1, TYPE<=6) [RHS<=13]` | #3716 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3612 `LOCATION <- (ERECTED<=8, LANES<=1.5, REL-L<=0, RIVER<=1, TYPE<=5) [RHS<=13]` | #3613, #3643, #3652, #3666, #3678 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3623 `LOCATION <- (ERECTED<=12, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=13]` | #3624, #3634, #3687 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=LOCATION, soglia 13 | #3723 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=0.9, RIVER<=1, TYPE<=5) [RHS<=13]` | #3633, #3637, #3699, #3705, #3724 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3635 `LOCATION <- (LENGTH<=10, RIVER<=1, TYPE<=6) [RHS<=13]` | #3645 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3638 `LOCATION <- (ERECTED<=7, ID<=1, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=13]` | #3679, #3680 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3639 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=0.9, MATERIAL<=2, RIVER<=1, TYPE<=7) [RHS<=13]` | #3727 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3648 `LOCATION <- (ID<=2, LENGTH<=20, RIVER<=11, TYPE<=6) [RHS<=13]` | #3647, #3682, #3683, #3694, #3708 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 13 | #3649 `LOCATION <- (ID<=2, LENGTH<=30, RIVER<=1, TYPE<=5) [RHS<=13]` | #3665, #3696 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3686 `LOCATION <- (CLEAR-G<=15, ERECTED<=12, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=13]` | #3657 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3662 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=40, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=13]` | #3684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3704 `LOCATION <- (ERECTED<=15, LANES<=1.5, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=5) [RHS<=13]` | #3681, #3719, #3720, #3728 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 13 | #3688 `LOCATION <- (CLEAR-G<=15, LENGTH<=140, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=13]` | #3703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3751 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=110, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=12]` | #3736, #3737, #3857, #3858, #3967, #4035, #4058 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 12 | #3738 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1, T-OR-D<=15) [RHS<=12]` | #3798, #3843, #3854, #3913, #3986, #4007 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 12 | #3740 `LOCATION <- (ID<=2, LENGTH<=70, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=12]` | #3816, #3842, #3882, #3884, #3896, #3908, #3909, #3952, #4023, #4024, #4026 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3752 `LOCATION <- (ERECTED<=7, LANES<=1.5, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #3790, #3837, #3942, #3972 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #3771 `LOCATION <- (ERECTED<=12, LENGTH<=150, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=12]` | #3761, #3762, #3772, #3860, #3861, #3875, #3876 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3905 `LOCATION <- (ID<=2, LENGTH<=20, RIVER<=11, SPAN<=5) [RHS<=12]` | #3776, #3779, #3841, #3883, #3897, #3898, #3953, #3954, #3956, #3977, #3991, #4025 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 12 | #3787 `LOCATION <- (LANES<=1.5, LENGTH<=110, REL-L<=1, RIVER<=1) [RHS<=12]` | #3803, #4033 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #3801 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5) [RHS<=12]` | #3964 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3978 `LOCATION <- (LANES<=1.5, LENGTH<=150, PURPOSE<=6, REL-L<=1, RIVER<=1) [RHS<=12]` | #3814, #3930, #3976, #4030 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 12 | #3895 `LOCATION <- (LANES<=1.5, LENGTH<=140, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=12]` | #3826, #3904 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #3836 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=140, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #3966, #4021 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3839 `LOCATION <- (LANES<=1.5, LENGTH<=140, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=15) [RHS<=12]` | #3855, #3867, #4005 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3848 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, PURPOSE<=6, T-OR-D<=15, TYPE<=5) [RHS<=12]` | #3903, #3955, #3981, #3983, #3988, #4052 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #4027 `LOCATION <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=6, SPAN<=3, T-OR-D<=15, TYPE<=6) [RHS<=12]` | #3910, #4028 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3917 `LOCATION <- (LANES<=1.5, LENGTH<=80, RIVER<=1, SPAN<=5) [RHS<=12]` | #4006 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #3940 `LOCATION <- (ID<=2, LENGTH<=80, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=12]` | #3931, #3998 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #4029 `LOCATION <- (ID<=2, LENGTH<=20, REL-L<=0, RIVER<=11) [RHS<=12]` | #3995 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4064 `LOCATION <- (ERECTED<=15, ID<=1, LENGTH<=110, RIVER<=1, TYPE<=6) [RHS<=11]` | #4067, #4082, #4084, #4178 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4069 `LOCATION <- (ID<=2, LENGTH<=50, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=11]` | #4160, #4203 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #4074 `LOCATION <- (ID<=1, LANES<=1.5, PURPOSE<=6, REL-L<=15, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=11]` | #4161 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4107 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=1.5, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=11]` | #4199 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4121 `LOCATION <- (LENGTH<=40, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=11]` | #4108 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4109 `LOCATION <- (LANES<=1.5, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=11]` | #4141, #4169, #4173 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 11 | #4182 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=1.5, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=11]` | #4119, #4183 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #4150 `LOCATION <- (ERECTED<=7, LANES<=1.5, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=11]` | #4134, #4196 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4158 `LOCATION <- (ID<=2, LENGTH<=40, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=11]` | #4154, #4159, #4202, #4205, #4206 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4164 `LOCATION <- (ERECTED<=7, LANES<=1.5, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=11]` | #4155, #4186 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4165 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, REL-L<=0, TYPE<=6) [RHS<=11]` | #4188 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4166 `LOCATION <- (CLEAR-G<=15, LENGTH<=50, PURPOSE<=6, SPAN<=3, T-OR-D<=15, TYPE<=6) [RHS<=11]` | #4167 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4168 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=30, PURPOSE<=6, T-OR-D<=15, TYPE<=6) [RHS<=11]` | #4207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4181 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=120, PURPOSE<=6, REL-L<=0, SPAN<=5, TYPE<=6) [RHS<=11]` | #4176 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #4230 `LOCATION <- (ERECTED<=7, LANES<=1.5, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=10]` | #4223, #4249 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 10 | #4225 `LOCATION <- (ID<=3, LENGTH<=150, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=10]` | #4231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 10 | #4261 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=1.5, MATERIAL<=4, RIVER<=1, SPAN<=5) [RHS<=10]` | #4227 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #4234 `LOCATION <- (ERECTED<=7, LANES<=1.5, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=10]` | #4229 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 9 | #4274 `LOCATION <- (LANES<=1.5, LENGTH<=20, RIVER<=11) [RHS<=9]` | #4267, #4270, #4275 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 9 | #4277 `LOCATION <- (ERECTED<=15, ID<=1, LENGTH<=110, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=9]` | #4272, #4278, #4288 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4297 `LOCATION <- (LANES<=1.5, LENGTH<=50, RIVER<=1, T-OR-D<=15) [RHS<=8]` | #4387 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #4306 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=50, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=8]` | #4408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4356 `LOCATION <- (LANES<=1.5, LENGTH<=50, RIVER<=1, SPAN<=5) [RHS<=8]` | #4312 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 8 | #4385 `LOCATION <- (LANES<=1.5, LENGTH<=150, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=8]` | #4328, #4333, #4376, #4403 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 8 | #4349 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #4340, #4352, #4372, #4399, #4400 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 8 | #4341 `LOCATION <- (LENGTH<=50, PURPOSE<=6, RIVER<=1, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=8]` | #4373, #4374, #4375 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 8 | #4351 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=50, PURPOSE<=6, SPAN<=3, T-OR-D<=15, TYPE<=6) [RHS<=8]` | #4398 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #4367 `LOCATION <- (ID<=2, LENGTH<=50, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #4392, #4394, #4412 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #4424 `LOCATION <- (LANES<=1.5, LENGTH<=40, RIVER<=1, T-OR-D<=15) [RHS<=7]` | #4425, #4435, #4521, #4549, #4565, #4599, #4607, #4634, #4670, #4699 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4428 `LOCATION <- (ID<=2, LENGTH<=20, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=7]` | #4546, #4583, #4602, #4697 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 7 | #4429 `LOCATION <- (ID<=2, LENGTH<=30, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=7]` | #4666, #4751 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #4690 `LOCATION <- (LANES<=1.5, LENGTH<=110, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=7]` | #4431, #4432, #4651, #4713, #4754, #4795 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 7 | #4453 `LOCATION <- (LANES<=1.5, LENGTH<=120, PURPOSE<=6, REL-L<=0, RIVER<=1, T-OR-D<=15) [RHS<=7]` | #4528 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #4485 `LOCATION <- (CLEAR-G<=15, ID<=2, LANES<=1.5, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=7]` | #4571, #4627, #4695, #4747 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #4563 `LOCATION <- (CLEAR-G<=15, ID<=1, LENGTH<=100, PURPOSE<=6, T-OR-D<=15, TYPE<=5) [RHS<=7]` | #4487, #4616, #4700, #4778 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4499 `LOCATION <- (LENGTH<=20, MATERIAL<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=7]` | #4488, #4756 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #4489 `LOCATION <- (LANES<=1.5, LENGTH<=80, REL-L<=0, RIVER<=1) [RHS<=7]` | #4530, #4556, #4641, #4728, #4762, #4770 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 7 | #4490 `LOCATION <- (LANES<=1.5, LENGTH<=50, REL-L<=1, RIVER<=1) [RHS<=7]` | #4554, #4562, #4587, #4618, #4625, #4626, #4673, #4726, #4748 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 7 | #4752 `LOCATION <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=6, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=7]` | #4617, #4750 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #4659 `LOCATION <- (ID<=2, LENGTH<=40, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=7]` | #4786 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #5185 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #4813 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #5107 `LOCATION <- (LANES<=1.5, LENGTH<=70, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #4814, #4866, #4898, #4980, #5108, #5125, #5126, #5194, #5218, #5257 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #4862 `LOCATION <- (LENGTH<=40, MATERIAL<=2, PURPOSE<=6, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=6]` | #5028, #5073, #5211, #5244 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #4877 `LOCATION <- (CLEAR-G<=15, ID<=2, LENGTH<=100, REL-L<=0, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=6]` | #5123, #5141, #5192 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 6 | #4878 `LOCATION <- (ERECTED<=15, ID<=1, LENGTH<=110, PURPOSE<=6, RIVER<=1, T-OR-D<=15, TYPE<=6) [RHS<=6]` | #4881, #4911, #5252 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 6 | #4916 `LOCATION <- (ID<=2, LENGTH<=20, PURPOSE<=6, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=6]` | #5144, #5182 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #4932 `LOCATION <- (ID<=2, LENGTH<=120, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=6]` | #4987, #5191 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #5036 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #4935, #4998, #5009, #5111, #5112, #5117, #5142 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 5 | #5348 `LOCATION <- (LANES<=1.5, LENGTH<=20, REL-L<=1, RIVER<=11) [RHS<=5]` | #5333 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #5429 `LOCATION <- (CLEAR-G<=15, LENGTH<=30, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=5]` | #5336, #5369, #5451, #5457 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 5 | #5452 `LOCATION <- (LENGTH<=20, PURPOSE<=6, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=5]` | #5417, #5456 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 4 | #5578 `LOCATION <- (CLEAR-G<=15, ERECTED<=10, LANES<=1.5, LENGTH<=70, PURPOSE<=6, T-OR-D<=15, TYPE<=6) [RHS<=4]` | #5582, #5622 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 3 | #5918 `LOCATION <- (ERECTED<=3, LENGTH<=30, PURPOSE<=6, T-OR-D<=15, TYPE<=6) [RHS<=3]` | #5874, #5919, #5939, #5940 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #6044 `LOCATION <- (CLEAR-G<=15, ERECTED<=2, LENGTH<=30, PURPOSE<=6, T-OR-D<=15) [RHS<=2]` | #6048, #6146, #6247, #6252 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #6147 `LOCATION <- (CLEAR-G<=15, ERECTED<=15, ID<=1, LENGTH<=100, PURPOSE<=6, T-OR-D<=15, TYPE<=5) [RHS<=2]` | #6198, #6211 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=ERECTED, soglia 15 | #6415 `ERECTED <- (ID<=1, LANES<=1.5, LENGTH<=20, MATERIAL<=4, PURPOSE<=6) [RHS<=15]` | #6551, #6595, #6642 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=ERECTED, soglia 15 | #6464 `ERECTED <- (ID<=1, LANES<=1.5, LOCATION<=1, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=15]` | #6436, #6465, #6466 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 8 | #6681 `PURPOSE <- (RIVER<=15) [RHS<=8]` | #6691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 8 | #6682 `PURPOSE <- (T-OR-D<=15) [RHS<=8]` | #6683, #6686, #6687, #6688, #6690 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 7 | #6696 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #6697, #6713, #6714, #6740, #6793, #6825, #6842, #6882, #6883, #6884, #6899 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 7 | #6738 `PURPOSE <- (ERECTED<=14, LENGTH<=150, TYPE<=3) [RHS<=7]` | #6699, #6700, #6814 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6701 `PURPOSE <- (ERECTED<=0, ID<=1) [RHS<=7]` | #6767 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6900 `PURPOSE <- (ERECTED<=6, LOCATION<=9, SPAN<=5) [RHS<=7]` | #6704, #6749 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6901 `PURPOSE <- (ERECTED<=4, LOCATION<=13, SPAN<=5) [RHS<=7]` | #6705, #6774, #6816, #6840, #6902 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6707 `PURPOSE <- (CLEAR-G<=15, ERECTED<=3, LOCATION<=15, SPAN<=15) [RHS<=7]` | #6760, #6845, #6864 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #6890 `PURPOSE <- (ERECTED<=14, LENGTH<=150, MATERIAL<=2) [RHS<=7]` | #6716 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6747 `PURPOSE <- (ERECTED<=14, RIVER<=11, SPAN<=15, TYPE<=5) [RHS<=7]` | #6718, #6720, #6837 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6723 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #6726, #6729, #6732, #6792, #6796, #6809, #6846, #6848, #6881, #6918 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6724 `PURPOSE <- (ERECTED<=3, LOCATION<=7, MATERIAL<=4) [RHS<=7]` | #6829 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6921 `PURPOSE <- (ERECTED<=1, LENGTH<=150) [RHS<=7]` | #6736, #6860, #6867, #6868, #6870, #6876 | condizione ridondante × 6 |
| RHS=PURPOSE, soglia 7 | #6909 `PURPOSE <- (ERECTED<=1, MATERIAL<=2) [RHS<=7]` | #6741, #6762, #6768 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6914 `PURPOSE <- (ERECTED<=4, RIVER<=11, SPAN<=5) [RHS<=7]` | #6746, #6835, #6896, #6915 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6758 `PURPOSE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #6831 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6759 `PURPOSE <- (ERECTED<=4, LOCATION<=15, T-OR-D<=15, TYPE<=5) [RHS<=7]` | #6775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6808 `PURPOSE <- (ERECTED<=15, ID<=1, LENGTH<=150, TYPE<=3) [RHS<=7]` | #6763, #6804, #6847, #6911 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6777 `PURPOSE <- (CLEAR-G<=15, ERECTED<=3, LOCATION<=9, RIVER<=11) [RHS<=7]` | #6781, #6827 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6778 `PURPOSE <- (ERECTED<=2, RIVER<=11, TYPE<=7) [RHS<=7]` | #6788, #6888 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6782 `PURPOSE <- (ERECTED<=2, LOCATION<=15, MATERIAL<=4, REL-L<=0) [RHS<=7]` | #6784, #6885 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6783 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #6797 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6785 `PURPOSE <- (ERECTED<=3, RIVER<=11, T-OR-D<=15, TYPE<=7) [RHS<=7]` | #6836 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6789 `PURPOSE <- (CLEAR-G<=15, ERECTED<=3, ID<=1, LOCATION<=9) [RHS<=7]` | #6790, #6811, #6812 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #6841 `PURPOSE <- (ERECTED<=14, LOCATION<=15, SPAN<=15, TYPE<=5) [RHS<=7]` | #6794, #6892 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6854 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #6810, #6897, #6898 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6815 `PURPOSE <- (ERECTED<=15, LENGTH<=150, LOCATION<=2, TYPE<=5) [RHS<=7]` | #6891 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6821 `PURPOSE <- (LENGTH<=20, MATERIAL<=2, RIVER<=11) [RHS<=7]` | #6916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6879 `PURPOSE <- (ERECTED<=3, MATERIAL<=4, RIVER<=11, T-OR-D<=15) [RHS<=7]` | #6828 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6917 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #6830 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6832 `PURPOSE <- (CLEAR-G<=15, ERECTED<=2, LOCATION<=15) [RHS<=7]` | #6834, #6853, #6856 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #6878 `PURPOSE <- (ERECTED<=4, MATERIAL<=2, RIVER<=11, T-OR-D<=15) [RHS<=7]` | #6839 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6852 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=4) [RHS<=7]` | #6849, #6880 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6872 `PURPOSE <- (ERECTED<=6, ID<=1, LOCATION<=9, SPAN<=5) [RHS<=7]` | #6875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6912 `PURPOSE <- (ERECTED<=7, LENGTH<=150, REL-L<=0, TYPE<=5) [RHS<=7]` | #6906 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #6925 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #6926, #6927, #6929, #6930, #6931, #6932, #6933, #6934, #6936, #6937, #6938, #6939, #6940, #6941, #6942, #6943, #6944, #6945, #6946, #6947, #6949, #6950, #6954, #6955, #6958, #6959, #6960, #6962, #6963 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=PURPOSE, soglia 4 | #6965 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #6966, #6967, #6969, #6970, #6972, #6973, #6974, #6975, #6976, #6977, #6978, #6979, #6980, #6982, #6983, #6985, #6987, #6988, #6989, #6990, #6991, #6992, #6994, #6995 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 0 | #7376 `PURPOSE <- (ERECTED<=1, LENGTH<=150, LOCATION<=5) [RHS<=0]` | #6996, #6997, #7003, #7008, #7009, #7010, #7011, #7041, #7043, #7045, #7047, #7051, #7054, #7060, #7062, #7068, #7070, #7074, #7079, #7080, #7081, #7084, #7095, #7098, #7102, #7109, #7110, #7112, #7129, #7133, #7135, #7139, #7154, #7157, #7163, #7165, #7166, #7190, #7194, #7229, #7233, #7275, #7305, #7311, #7314, #7322, #7325, #7326, #7359, #7364, #7366, #7368, #7391, #7392, #7393, #7411, #7417, #7432, #7452, #7462, #7467, #7483, #7484, #7485, #7500, #7501, #7502, #7503, #7504, #7515, #7519, #7522, #7527, #7529, #7530, #7552, #7553, #7570, #7585, #7602, #7607, #7610, #7612, #7620, #7622, #7624, #7626, #7641, #7665, #7673, #7676, #7680, #7683, #7685, #7702, #7703, #7704, #7705, #7710, #7713, #7714, #7715, #7716, #7717, #7718, #7719, #7747, #7757, #7761, #7763, #7786, #7815, #7819, #7825, #7827, #7829, #7843, #7854 | condizione ridondante × 118 |
| RHS=PURPOSE, soglia 0 | #7029 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=13, TYPE<=5) [RHS<=0]` | #7042, #7044, #7046, #7050, #7052, #7055, #7061, #7067, #7069, #7073, #7075, #7090, #7101, #7106, #7128, #7132, #7134, #7138, #7141, #7156, #7162, #7210, #7231, #7234, #7292, #7310, #7313, #7315, #7358, #7363, #7398, #7412, #7428, #7451, #7525, #7534, #7569, #7605, #7608, #7611, #7616, #7640, #7674, #7677, #7681, #7684, #7724, #7755, #7762, #7764, #7818, #7824, #7826 | condizione ridondante × 48; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 0 | #7840 `PURPOSE <- (ERECTED<=0, LENGTH<=150) [RHS<=0]` | #7031, #7034, #7053, #7058, #7097, #7304, #7319, #7335, #7406, #7476, #7494, #7647, #7735 | condizione ridondante × 13 |
| RHS=PURPOSE, soglia 0 | #7198 `PURPOSE <- (LANES<=0.9, LENGTH<=20, REL-L<=0, T-OR-D<=15, TYPE<=7) [RHS<=0]` | #7040, #7285, #7409, #7744 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #7192 `PURPOSE <- (ERECTED<=9, LENGTH<=150, LOCATION<=4, TYPE<=5) [RHS<=0]` | #7082, #7083, #7091, #7096, #7107, #7108, #7137, #7140, #7155, #7161, #7218, #7232, #7274, #7281, #7331, #7362, #7365, #7367, #7369, #7399, #7416, #7431, #7434, #7461, #7464, #7512, #7520, #7521, #7531, #7562, #7571, #7586, #7606, #7615, #7621, #7623, #7625, #7627, #7638, #7639, #7664, #7666, #7675, #7687, #7798, #7816, #7823, #7842, #7853, #7855 | condizione ridondante × 44; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 0 | #7407 `PURPOSE <- (ERECTED<=0, ID<=2, REL-L<=0, RIVER<=13, T-OR-D<=15) [RHS<=0]` | #7493, #7577, #7648, #7672 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 100 | #7892 `LENGTH <- (ID<=1, LOCATION<=0, REL-L<=0, SPAN<=15, TYPE<=4) [RHS<=100]` | #7890 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 50 | #7952 `LENGTH <- (ID<=1, LOCATION<=0, PURPOSE<=7, REL-L<=0, TYPE<=5) [RHS<=50]` | #7947, #7948, #7949, #7950, #7951, #7953, #7954, #7955, #7956, #7957, #7958, #7959, #7960, #7961, #7962 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 0 | #8197 `LENGTH <- (ID<=1, LOCATION<=0, REL-L<=0, SPAN<=5, T-OR-D<=15, TYPE<=4) [RHS<=0]` | #8068, #8131, #8136, #8149, #8156, #8157, #8217, #8234 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8236 `LANES <- (ERECTED<=15, LENGTH<=20, RIVER<=11, T-OR-D<=15, TYPE<=7) [RHS<=1]` | #8307, #8419, #8523, #8524, #8649 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 1 | #8318 `LANES <- (CLEAR-G<=15, ERECTED<=9, LENGTH<=70, LOCATION<=6) [RHS<=1]` | #8536, #8603, #8639, #8642 | condizione ridondante × 4 |
| RHS=LANES, soglia 1 | #8320 `LANES <- (CLEAR-G<=15, ERECTED<=4, LENGTH<=70, LOCATION<=10) [RHS<=1]` | #8440, #8638, #8643, #8659, #8723, #8726 | condizione ridondante × 6 |
| RHS=LANES, soglia 1 | #8323 `LANES <- (CLEAR-G<=15, ERECTED<=5, LENGTH<=30, LOCATION<=15) [RHS<=1]` | #8644, #8724 | condizione ridondante × 2 |
| RHS=LANES, soglia 1 | #8388 `LANES <- (CLEAR-G<=15, ERECTED<=13, LENGTH<=140, LOCATION<=6, SPAN<=5) [RHS<=1]` | #8389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8481 `LANES <- (ERECTED<=7, ID<=1, LENGTH<=100, MATERIAL<=4, SPAN<=5) [RHS<=1]` | #8411, #8756 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #9689 `LANES <- (CLEAR-G<=15, ERECTED<=9, LENGTH<=90, LOCATION<=6, TYPE<=5) [RHS<=0]` | #8810, #8825, #8826, #8867, #8868, #8884, #8885, #8968, #9014, #9015, #9393, #9394, #9395, #9396, #9397, #9398, #9399, #9472, #9545, #9667, #9668, #9669, #9670, #9690, #9691, #9692, #9764, #9765, #9766, #9767, #9768, #9769, #9775, #9776, #9777, #9778, #9793, #9842, #9858, #9883, #9884, #9922, #9974, #10020, #10021, #10068, #10069, #10070, #10071, #10146, #10283, #10289, #10411, #10413, #10416 | condizione ridondante × 48; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=LANES, soglia 0 | #9161 `LANES <- (ERECTED<=15, LENGTH<=20, MATERIAL<=2, RIVER<=11, T-OR-D<=15) [RHS<=0]` | #9017, #9162, #9197, #9685, #9865, #10091, #10229, #10314 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #9077 `LANES <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=30, LOCATION<=15) [RHS<=0]` | #9078, #9408, #9597 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #9493 `LANES <- (ERECTED<=7, ID<=1, LENGTH<=100, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #9281, #10120 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10462 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #10461, #10479, #10501, #10525, #10554, #10566, #10591, #10658, #10660, #10710, #10785, #10800, #11139, #11168 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #11079 `CLEAR-G <- (ERECTED<=13, LENGTH<=40, TYPE<=4) [RHS<=0]` | #10463, #10477, #10497, #10499, #10543, #10544, #10631, #10680, #10703, #10723, #10730, #10735, #10796, #10798, #10938, #10951, #10974, #11012, #11084 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10722 `CLEAR-G <- (ID<=1, LENGTH<=70, LOCATION<=3, TYPE<=5) [RHS<=0]` | #10465, #10506, #10515, #10534, #10535, #10537, #10556, #10602, #10603, #10689, #10690, #10691, #10700, #10734, #10756, #10757, #10827, #10851, #10871, #10954, #10977, #10986, #10988, #11001, #11002, #11014, #11050, #11057, #11105, #11106, #11154, #11195 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10581 `CLEAR-G <- (LANES<=1.5, LENGTH<=150, LOCATION<=1, MATERIAL<=4) [RHS<=0]` | #10467, #10476, #10598, #10664, #10805, #11071, #11162 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #10470 `CLEAR-G <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=0]` | #10618, #10836, #10838, #10868, #10869, #10970, #10972, #10973, #11225, #11226, #11227 | condizione ridondante × 11 |
| RHS=CLEAR-G, soglia 0 | #10473 `CLEAR-G <- (ERECTED<=15, LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #10491, #10492, #10498, #10530, #10555, #10616, #10632, #10702, #10708, #10742, #11133 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #10644 `CLEAR-G <- (ERECTED<=7, LENGTH<=80, LOCATION<=1) [RHS<=0]` | #10475, #10550, #10633, #10666, #10678, #10698, #10718, #10764, #10774, #10789, #10799, #10956, #11038, #11155, #11220 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #10913 `CLEAR-G <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #10478, #10512, #10623, #10625, #10731, #10737, #10776, #10885, #10888, #10916, #10997, #10998, #11033, #11054, #11060, #11076, #11124, #11175, #11192 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10802 `CLEAR-G <- (LENGTH<=50, LOCATION<=15, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #10480, #10484, #10487, #10503, #10504, #10513, #10520, #10541, #10542, #10552, #10572, #10575, #10576, #10577, #10579, #10582, #10613, #10614, #10629, #10686, #10687, #10688, #10741, #10747, #10748, #10759, #10766, #10767, #10768, #10771, #10777, #10778, #10780, #10803, #10808, #10809, #10819, #10823, #10825, #10830, #10870, #10884, #10886, #10887, #10927, #10931, #10932, #10945, #10947, #10979, #10989, #10994, #10995, #11000, #11007, #11018, #11026, #11035, #11036, #11041, #11045, #11046, #11047, #11052, #11053, #11055, #11069, #11073, #11075, #11116, #11125, #11143, #11144, #11145, #11147, #11148, #11165, #11166, #11174, #11190, #11191, #11211 | condizione ridondante × 74; sbilanciata × 8 |
| RHS=CLEAR-G, soglia 0 | #10561 `CLEAR-G <- (LENGTH<=40, LOCATION<=15, SPAN<=3, TYPE<=4) [RHS<=0]` | #10481, #10489, #10569, #10592, #10709, #10750, #11004, #11058, #11157, #11208 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10483 `CLEAR-G <- (LANES<=1.5, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #10528, #10606, #10755, #11064, #11161 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #10560 `CLEAR-G <- (LENGTH<=10, LOCATION<=5, SPAN<=3, TYPE<=7) [RHS<=0]` | #10485, #10490, #10676, #10765, #10844, #11163 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10486 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, MATERIAL<=4, REL-L<=0, TYPE<=7) [RHS<=0]` | #10495, #10570, #10877, #10930, #11043 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10547 `CLEAR-G <- (ERECTED<=15, LENGTH<=70, LOCATION<=2, TYPE<=5) [RHS<=0]` | #10493, #10548, #10638, #10671, #10707, #10743, #10896, #10897, #11016, #11193 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #10599 `CLEAR-G <- (ID<=1, LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #10494, #10600, #10619, #10620, #10621, #10665, #10891, #10918, #10919, #10987, #10990, #11024, #11067, #11103, #11182, #11222 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10496 `CLEAR-G <- (ERECTED<=15, LENGTH<=70, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #10639, #10668, #10672, #10726, #10728, #10784, #10792, #10793, #10794, #10806, #10858, #10873, #10874, #10909, #10917, #10934, #10982, #10992, #11037, #11132, #11150, #11194 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=CLEAR-G, soglia 0 | #10502 `CLEAR-G <- (ERECTED<=15, LANES<=1.5, LENGTH<=70, MATERIAL<=4, RIVER<=1) [RHS<=0]` | #10681, #10813, #10963, #10984, #11151 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #10628 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #10505, #10529, #10568, #10587, #10590, #10596, #10612, #10749, #10751, #10815, #10841, #10860, #11096, #11110, #11121, #11183, #11203, #11209, #11223 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10646 `CLEAR-G <- (ERECTED<=7, LENGTH<=10, LOCATION<=15) [RHS<=0]` | #10507, #10521, #10522, #10549, #10580, #10597, #10647, #10649, #10675, #10715, #10716, #10720, #10729, #10786, #10898, #10922, #10923, #10924, #10926, #10928, #10933, #10957, #11028, #11029, #11030, #11031, #11107, #11134, #11135, #11136, #11137, #11167, #11188, #11189 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #10595 `CLEAR-G <- (LANES<=1.5, LENGTH<=20, REL-L<=0, RIVER<=11) [RHS<=0]` | #10508, #10519, #10779, #10791, #10817, #10824, #10854, #10914, #10966, #11061, #11178 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #10696 `CLEAR-G <- (LENGTH<=10, LOCATION<=7, MATERIAL<=2) [RHS<=0]` | #10509, #10553, #10574, #10630, #10685, #10732, #10760, #10788, #10807, #10834, #10835, #10865, #10935, #10936, #10941, #11015, #11019, #11027, #11051, #11086, #11087, #11088, #11094, #11119, #11153, #11159, #11173, #11179 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10964 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | #10510, #10610, #10816, #10821, #10949, #11034, #11177 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #10910 `CLEAR-G <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #10511, #10611, #10626, #10640, #10738, #10739, #10754, #10822, #10915, #10950, #10967, #11131, #11176 | condizione ridondante × 9; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10908 `CLEAR-G <- (ERECTED<=11, LENGTH<=0) [RHS<=0]` | #10517, #10518, #10601, #10773, #11090 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #10523 `CLEAR-G <- (ID<=1, LANES<=1.5, LOCATION<=0) [RHS<=0]` | #11221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #11219 `CLEAR-G <- (LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=0]` | #10527, #10745, #10752, #10842, #10843, #11011, #11089, #11186 | condizione ridondante × 8 |
| RHS=CLEAR-G, soglia 0 | #10531 `CLEAR-G <- (ERECTED<=11, LENGTH<=30, PURPOSE<=7, REL-L<=1) [RHS<=0]` | #10670, #10859 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #10861 `CLEAR-G <- (ERECTED<=15, LENGTH<=70, SPAN<=5, TYPE<=3) [RHS<=0]` | #10538, #10608, #10659, #10725, #10790, #10863, #10980, #11128 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10714 `CLEAR-G <- (ERECTED<=11, LENGTH<=30, REL-L<=1, SPAN<=5) [RHS<=0]` | #10539, #10583, #10584, #10586, #10609, #10762, #10814, #10959, #11005, #11006, #11008, #11152, #11197, #11198, #11199, #11230 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=CLEAR-G, soglia 0 | #10641 `CLEAR-G <- (LENGTH<=70, LOCATION<=2, MATERIAL<=4, T-OR-D<=15) [RHS<=0]` | #10540, #10615, #10684, #10801, #11063, #11070 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10679 `CLEAR-G <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #10563, #10567, #11066, #11117 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #10571 `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, REL-L<=1, RIVER<=11) [RHS<=0]` | #10624, #10753, #10831, #11130, #11138 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10573 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #10627, #10694, #10770, #10845, #10946, #11023, #11156, #11210 | condizione ridondante × 8 |
| RHS=CLEAR-G, soglia 0 | #11100 `CLEAR-G <- (ERECTED<=15, LANES<=1.5, LOCATION<=1, TYPE<=5) [RHS<=0]` | #10578, #10683, #10775, #10852, #11091, #11141 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10848 `CLEAR-G <- (ERECTED<=11, LENGTH<=40, REL-L<=0) [RHS<=0]` | #10593, #10711, #10849, #11056 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #11218 `CLEAR-G <- (LENGTH<=70, REL-L<=1, SPAN<=3, TYPE<=3) [RHS<=0]` | #10607, #10652, #10746, #10853, #10855, #11102, #11118, #11120, #11184, #11216 | condizione ridondante × 10 |
| RHS=CLEAR-G, soglia 0 | #10648 `CLEAR-G <- (ERECTED<=3, LENGTH<=70, LOCATION<=7) [RHS<=0]` | #10634, #10706, #10719, #10727, #10733, #10736, #10797, #10937, #10939, #10955, #11003, #11042, #11081, #11085 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10635 `CLEAR-G <- (ERECTED<=15, LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #10958, #11098, #11149 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10636 `CLEAR-G <- (ERECTED<=11, LENGTH<=40, LOCATION<=7, MATERIAL<=4) [RHS<=0]` | #10637, #10724, #10744, #10763, #10895, #10899, #10960, #10961, #10978, #11009, #11010, #11095, #11112 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #10699 `CLEAR-G <- (LENGTH<=10, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #10642, #10787 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #10655 `CLEAR-G <- (ID<=1, LANES<=1.5, LOCATION<=1, TYPE<=4) [RHS<=0]` | #10761, #10940, #10948, #11142 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10692 `CLEAR-G <- (ERECTED<=13, ID<=1, LENGTH<=40, REL-L<=0) [RHS<=0]` | #10693, #10740, #10889, #11114 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #11083 `CLEAR-G <- (ERECTED<=7, LENGTH<=30, TYPE<=6) [RHS<=0]` | #10804, #10892, #10976 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #11097 `CLEAR-G <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #10846, #10847 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #11072 `CLEAR-G <- (LENGTH<=20, LOCATION<=15, REL-L<=0, TYPE<=7) [RHS<=0]` | #10881, #11039, #11044, #11048, #11074, #11146, #11215 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10912 `CLEAR-G <- (LENGTH<=150, LOCATION<=1, MATERIAL<=4, TYPE<=6) [RHS<=0]` | #10962, #10983, #11017, #11099, #11113 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #11022 `CLEAR-G <- (ID<=2, LENGTH<=20, MATERIAL<=2, REL-L<=1, RIVER<=11) [RHS<=0]` | #11101, #11185 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #11025 `CLEAR-G <- (LANES<=1.5, LOCATION<=1, MATERIAL<=4, REL-L<=15, TYPE<=5) [RHS<=0]` | #11204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #11122 `CLEAR-G <- (LANES<=1.5, LOCATION<=1, REL-L<=15, SPAN<=5, TYPE<=4) [RHS<=0]` | #11123 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #11180 `CLEAR-G <- (ID<=1, LENGTH<=50, MATERIAL<=4, RIVER<=1) [RHS<=0]` | #11129 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11231 `T-OR-D <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #11310, #11443, #11848, #11945 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #11326 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=6, PURPOSE<=6, REL-L<=15, TYPE<=4) [RHS<=0]` | #11233, #11234, #11235, #11236, #11327, #11328, #11329, #11334, #11684, #11686, #11864, #11865, #11866, #11895, #11984, #11986, #11987 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #11237 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #11239, #11358, #11397, #11398, #11519, #11748, #11749, #11800, #11803, #11807, #11838, #11887, #11990 | condizione ridondante × 13 |
| RHS=T-OR-D, soglia 0 | #11747 `T-OR-D <- (ERECTED<=15, LENGTH<=130, LOCATION<=15, REL-L<=0) [RHS<=0]` | #11238, #11324, #11392, #11404, #11521, #11532, #11533, #11935, #11976 | condizione ridondante × 9 |
| RHS=T-OR-D, soglia 0 | #11246 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=150, LOCATION<=7) [RHS<=0]` | #11240, #11261, #11262, #11296, #11421, #11479, #11724 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #11241 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #11317, #11673 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11430 `T-OR-D <- (LANES<=1.5, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #11247, #11284, #11289, #11587, #11759, #11760, #11897 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11558 `T-OR-D <- (ERECTED<=15, LENGTH<=150, RIVER<=1, TYPE<=5) [RHS<=0]` | #11250, #11346, #11460, #11559, #11575, #11577, #11666, #11667, #11670, #11671, #11899, #11921 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11923 `T-OR-D <- (ID<=1, LENGTH<=30, SPAN<=5) [RHS<=0]` | #11254, #11424, #11682, #11688, #11763, #11835, #11842, #12008 | condizione ridondante × 8 |
| RHS=T-OR-D, soglia 0 | #11819 `T-OR-D <- (ID<=1, LANES<=1.5, LOCATION<=1, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #11257, #11259, #11981 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11629 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=2, SPAN<=5) [RHS<=0]` | #11265, #11991 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11481 `T-OR-D <- (ERECTED<=6, ID<=1, LOCATION<=15, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #11266, #11482, #11818, #11969, #11970 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11457 `T-OR-D <- (LANES<=1.5, LENGTH<=130, RIVER<=1, TYPE<=5) [RHS<=0]` | #11268, #11304, #11347, #11648, #11769, #12015, #12017 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11454 `T-OR-D <- (LANES<=1.5, LENGTH<=50, RIVER<=13, TYPE<=4) [RHS<=0]` | #11269, #11459, #11656, #11833, #11875, #11938, #11960 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11789 `T-OR-D <- (LENGTH<=0, TYPE<=4) [RHS<=0]` | #11270, #11354, #11438, #11439, #11456, #11491, #11635, #11822, #11939, #11966, #12012 | condizione ridondante × 11 |
| RHS=T-OR-D, soglia 0 | #11271 `T-OR-D <- (ERECTED<=9, ID<=1, LANES<=1.5, LENGTH<=150) [RHS<=0]` | #11309, #11369, #11546, #11586 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11287 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #11272, #11359, #11361, #11400, #11401, #11683, #11710, #11821, #11857, #11940 | condizione ridondante × 10 |
| RHS=T-OR-D, soglia 0 | #11461 `T-OR-D <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=100, RIVER<=11, TYPE<=6) [RHS<=0]` | #11273, #11313, #11641, #11837, #11871, #11894 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11367 `T-OR-D <- (ERECTED<=15, LANES<=1.5, LENGTH<=150, REL-L<=0) [RHS<=0]` | #11275, #11440, #11585, #11844 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11565 `T-OR-D <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=10, TYPE<=5) [RHS<=0]` | #11276, #11701 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11567 `T-OR-D <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=80, LOCATION<=4, TYPE<=6) [RHS<=0]` | #11278, #11303, #11387, #11388, #11568 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11930 `T-OR-D <- (ERECTED<=0, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #11279, #11695 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11685 `T-OR-D <- (ID<=1, LANES<=1.5, LOCATION<=9, PURPOSE<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #11282, #11335, #11389, #11627, #11699, #11700, #11880, #11896, #11932, #11955 | condizione ridondante × 10 |
| RHS=T-OR-D, soglia 0 | #11350 `T-OR-D <- (CLEAR-G<=15, LENGTH<=20, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #11290, #11537, #11947, #12010 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11472 `T-OR-D <- (ERECTED<=3, ID<=1, LENGTH<=150, REL-L<=1) [RHS<=0]` | #11291, #11356, #11520, #11623 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11615 `T-OR-D <- (ERECTED<=3, LENGTH<=150, REL-L<=1) [RHS<=0]` | #11292, #11381, #11448, #11495, #11502 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #11299 `T-OR-D <- (CLEAR-G<=15, ERECTED<=0, LANES<=1.5, LOCATION<=2) [RHS<=0]` | #11293, #11433, #11582, #11583, #11723, #11942 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #11295 `T-OR-D <- (CLEAR-G<=15, ERECTED<=2, LANES<=1.5, LOCATION<=2, SPAN<=15) [RHS<=0]` | #11716, #11717 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11616 `T-OR-D <- (ERECTED<=4, LENGTH<=80, REL-L<=1) [RHS<=0]` | #11297, #11305, #11427, #11449 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11374 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=1) [RHS<=0]` | #11300, #11631, #11636, #11637 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11884 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=2, SPAN<=5) [RHS<=0]` | #11307, #11352, #11462 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11494 `T-OR-D <- (ERECTED<=7, LENGTH<=150, REL-L<=0, SPAN<=5) [RHS<=0]` | #11308, #11391, #11601, #11746, #11750, #11809 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11311 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=4, REL-L<=0, RIVER<=13, SPAN<=5) [RHS<=0]` | #11444, #11527, #11528, #11784, #11904, #11946 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=T-OR-D, soglia 0 | #11314 `T-OR-D <- (ERECTED<=11, LENGTH<=70, LOCATION<=13, TYPE<=5) [RHS<=0]` | #11316, #11320, #11622, #11707 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11315 `T-OR-D <- (ERECTED<=9, LENGTH<=150, LOCATION<=15, TYPE<=5) [RHS<=0]` | #11412, #11540, #11541, #11690, #11691 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #11318 `T-OR-D <- (ERECTED<=13, LENGTH<=150, LOCATION<=10, TYPE<=5) [RHS<=0]` | #11319, #11385, #11478, #11543, #11832 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11322 `T-OR-D <- (ERECTED<=5, LENGTH<=150, LOCATION<=15, TYPE<=6) [RHS<=0]` | #11477, #11542, #11815, #11918 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11323 `T-OR-D <- (ERECTED<=9, LENGTH<=50, LOCATION<=15, TYPE<=6) [RHS<=0]` | #11516, #11571, #11572, #11730, #11770, #11775 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11337 `T-OR-D <- (ERECTED<=15, ID<=1, LENGTH<=100, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #11363, #11399 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11344 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=150, RIVER<=11) [RHS<=0]` | #11355, #11380 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11345 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=40, RIVER<=13) [RHS<=0]` | #11360, #11368, #11804, #11909 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11372 `T-OR-D <- (ERECTED<=0, ID<=1, LOCATION<=4) [RHS<=0]` | #11628, #11638, #11694 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11447 `T-OR-D <- (CLEAR-G<=15, ERECTED<=15, ID<=1, LENGTH<=150, LOCATION<=8) [RHS<=0]` | #11393, #11607, #11928 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11781 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=3, PURPOSE<=5, REL-L<=1) [RHS<=0]` | #11394 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11413 `T-OR-D <- (ERECTED<=13, LENGTH<=20, LOCATION<=15) [RHS<=0]` | #11403, #11414, #11625, #11693, #11911, #12006 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11473 `T-OR-D <- (ERECTED<=4, ID<=1, LENGTH<=80, REL-L<=1) [RHS<=0]` | #11425, #11450, #11490, #11808 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11426 `T-OR-D <- (ERECTED<=15, ID<=1, LENGTH<=100, LOCATION<=15, SPAN<=5) [RHS<=0]` | #11591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11920 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=3, SPAN<=5, TYPE<=6) [RHS<=0]` | #11435, #11650 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11436 `T-OR-D <- (LANES<=1.5, LENGTH<=80, LOCATION<=10, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=0]` | #11647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11437 `T-OR-D <- (ERECTED<=11, LANES<=1.5, LOCATION<=0) [RHS<=0]` | #11603, #11654, #11830, #11882, #11944, #12003 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11441 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #11692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11453 `T-OR-D <- (LANES<=1.5, LENGTH<=150, RIVER<=1, TYPE<=4) [RHS<=0]` | #11766 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11464 `T-OR-D <- (CLEAR-G<=15, LENGTH<=30, SPAN<=5, TYPE<=5) [RHS<=0]` | #11599, #11634, #11708, #11753, #11788, #11852, #12009 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=T-OR-D, soglia 0 | #11507 `T-OR-D <- (LANES<=1.5, LENGTH<=40, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #11467, #11600, #11825 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11475 `T-OR-D <- (ERECTED<=15, ID<=1, LENGTH<=100, RIVER<=15, SPAN<=5) [RHS<=0]` | #11652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11484 `T-OR-D <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6, RIVER<=13, TYPE<=4) [RHS<=0]` | #11795 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11508 `T-OR-D <- (LANES<=1.5, LENGTH<=50, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #11545, #11548, #11823, #11924 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11539 `T-OR-D <- (ERECTED<=15, LENGTH<=150, LOCATION<=8, SPAN<=5, TYPE<=6) [RHS<=0]` | #11509, #11870 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11514 `T-OR-D <- (ERECTED<=7, LENGTH<=150, LOCATION<=15, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #11515, #11517, #11518, #11574, #11609, #11611, #11621, #11649 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11774 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #11536 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11544 `T-OR-D <- (LANES<=1.5, LENGTH<=150, REL-L<=1, TYPE<=4) [RHS<=0]` | #11547, #11549, #11934 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11732 `T-OR-D <- (ID<=1, LANES<=1.5, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #11597 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11664 `T-OR-D <- (ERECTED<=13, LENGTH<=10) [RHS<=0]` | #11614, #11665, #11802, #11805 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11846 `T-OR-D <- (CLEAR-G<=15, LENGTH<=20, LOCATION<=4, SPAN<=5) [RHS<=0]` | #11624 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11642 `T-OR-D <- (ERECTED<=15, ID<=1, LENGTH<=150, LOCATION<=8, PURPOSE<=6, RIVER<=13) [RHS<=0]` | #11967 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11919 `T-OR-D <- (LANES<=1.5, LENGTH<=80, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #11651, #11903 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11689 `T-OR-D <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=150, LOCATION<=8, TYPE<=6) [RHS<=0]` | #11743, #11816, #11836 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11755 `T-OR-D <- (CLEAR-G<=15, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #11994 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11820 `T-OR-D <- (ERECTED<=7, ID<=1, LENGTH<=150, SPAN<=5) [RHS<=0]` | #11876, #11907, #11908, #11922, #11978 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #11826 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=1) [RHS<=0]` | #11937, #11997 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11881 `T-OR-D <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, SPAN<=15) [RHS<=0]` | #11900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11925 `T-OR-D <- (ERECTED<=13, ID<=1, LENGTH<=150, LOCATION<=8, PURPOSE<=6) [RHS<=0]` | #11972 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11926 `T-OR-D <- (ERECTED<=7, ID<=1, LENGTH<=150, LOCATION<=15, PURPOSE<=6) [RHS<=0]` | #11927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11996 `T-OR-D <- (LANES<=1.5, LENGTH<=0) [RHS<=0]` | #12013 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #12022 `MATERIAL <- (ERECTED<=6, LOCATION<=14) [RHS<=5]` | #12021 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #12023 `MATERIAL <- (ERECTED<=15, LOCATION<=0) [RHS<=5]` | #12029 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #12024 `MATERIAL <- (T-OR-D<=15) [RHS<=5]` | #12025, #12028 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12209 `MATERIAL <- (LENGTH<=20, REL-L<=0, RIVER<=11) [RHS<=3]` | #12047, #12067, #12075, #12198, #12321, #12374, #12555, #12597 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #12076 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, REL-L<=0) [RHS<=3]` | #12145, #12146, #12204, #12252, #12291, #12417, #12432, #12433, #12436, #12501, #12502, #12503, #12504, #12505, #12534, #12537 | condizione ridondante × 16 |
| RHS=MATERIAL, soglia 3 | #12235 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=140) [RHS<=3]` | #12082, #12126, #12141, #12171, #12172, #12173, #12217, #12236, #12247, #12248, #12390, #12462, #12509, #12510, #12554 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12359 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #12094, #12147, #12389, #12485, #12542, #12592 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #12571 `MATERIAL <- (ERECTED<=15, LENGTH<=150, LOCATION<=5, SPAN<=5) [RHS<=3]` | #12102, #12131, #12189, #12300, #12543, #12573, #12574 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12112 `MATERIAL <- (ERECTED<=15, ID<=1, LOCATION<=0) [RHS<=3]` | #12259, #12360, #12368, #12408, #12452, #12458, #12478, #12557 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #12114 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, SPAN<=3) [RHS<=3]` | #12115, #12196, #12282, #12319 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #12125 `MATERIAL <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=150, LOCATION<=1) [RHS<=3]` | #12256, #12472, #12544 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12148 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=3]` | #12299 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12460 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=120) [RHS<=3]` | #12178, #12181, #12371, #12448, #12540, #12585, #12586 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 3 | #12182 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=150, LOCATION<=1) [RHS<=3]` | #12183 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12292 `MATERIAL <- (LENGTH<=90, LOCATION<=2, REL-L<=1, SPAN<=5, TYPE<=6) [RHS<=3]` | #12434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12587 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=8) [RHS<=3]` | #12322 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12467 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=6, SPAN<=3) [RHS<=3]` | #12391 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12479 `MATERIAL <- (LENGTH<=130, LOCATION<=1, REL-L<=0, TYPE<=6) [RHS<=3]` | #12411, #12435, #12535, #12590 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12616 `MATERIAL <- (LENGTH<=40, LOCATION<=1, TYPE<=4) [RHS<=0]` | #12705, #12727, #12730, #12731, #12999, #13049, #13053, #13057, #13069, #13070, #13281, #13282, #13313, #13314, #13315, #13323, #13324 | condizione ridondante × 17 |
| RHS=MATERIAL, soglia 0 | #13028 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #12699, #12830, #13317, #13437 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #12706 `MATERIAL <- (ERECTED<=13, LENGTH<=150, LOCATION<=6, TYPE<=5) [RHS<=0]` | #12814, #12815, #12816, #12943, #12945, #12946, #13085, #13287, #13416, #13482 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 0 | #12713 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #12931, #13029, #13150, #13378, #13481 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12994 `MATERIAL <- (LANES<=1.5, LENGTH<=140, REL-L<=0, RIVER<=11, TYPE<=5) [RHS<=0]` | #12740, #12827, #13056, #13227, #13249, #13252, #13271, #13410 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #12773 `MATERIAL <- (ERECTED<=6, ID<=1, LOCATION<=0) [RHS<=0]` | #12787, #12966, #13005, #13020, #13148, #13165, #13166, #13193, #13318, #13319, #13368, #13420, #13421, #13435, #13436 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #12775 `MATERIAL <- (LANES<=0.9, LENGTH<=20, REL-L<=0, RIVER<=11) [RHS<=0]` | #12776, #12831, #12917, #12993, #13242, #13243, #13270, #13372, #13409 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 0 | #13043 `MATERIAL <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=80, LOCATION<=1, SPAN<=5) [RHS<=0]` | #12811 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13170 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, T-OR-D<=15, TYPE<=5) [RHS<=0]` | #12846, #13067 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #13415 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=130, TYPE<=5) [RHS<=0]` | #12880, #13002, #13003, #13141, #13142, #13248, #13373, #13422 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 0 | #12916 `MATERIAL <- (CLEAR-G<=15, LOCATION<=0, REL-L<=0, TYPE<=4) [RHS<=0]` | #12988 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13134 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #13273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13325 `MATERIAL <- (LENGTH<=130, LOCATION<=1, REL-L<=0, TYPE<=5) [RHS<=0]` | #13250 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13530 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=11) [RHS<=6]` | #13487, #13491, #13506, #13536, #13583, #13601, #13603, #13606, #13631, #13645, #13697 | condizione ridondante × 11 |
| RHS=SPAN, soglia 6 | #13514 `SPAN <- (LENGTH<=140, LOCATION<=3, REL-L<=0) [RHS<=6]` | #13488, #13492, #13572 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #13515 `SPAN <- (LENGTH<=40, LOCATION<=15, REL-L<=0) [RHS<=6]` | #13493, #13569 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=SPAN, soglia 6 | #13497 `SPAN <- (ERECTED<=0, LANES<=1.5, LOCATION<=15) [RHS<=6]` | #13494, #13496, #13517, #13580, #13609, #13666, #13684 | condizione ridondante × 7 |
| RHS=SPAN, soglia 6 | #13621 `SPAN <- (ERECTED<=5, ID<=1, LANES<=0.9, LOCATION<=2, T-OR-D<=15) [RHS<=6]` | #13495, #13510 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13498 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=1) [RHS<=6]` | #13702 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13499 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=1) [RHS<=6]` | #13623, #13685, #13699 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #13525 `SPAN <- (ERECTED<=9, LENGTH<=90, TYPE<=5) [RHS<=6]` | #13502, #13508, #13521, #13522, #13523, #13554, #13555, #13556, #13649, #13650, #13674, #13701 | condizione ridondante × 12 |
| RHS=SPAN, soglia 6 | #13546 `SPAN <- (ERECTED<=1, LOCATION<=5, PURPOSE<=3, REL-L<=0, RIVER<=13) [RHS<=6]` | #13507, #13561, #13562, #13574, #13602, #13663, #13671 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #13511 `SPAN <- (ERECTED<=15, LENGTH<=90, RIVER<=1) [RHS<=6]` | #13566, #13579, #13704 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13722 `SPAN <- (ERECTED<=9, LENGTH<=80) [RHS<=6]` | #13512, #13532, #13533, #13584, #13642, #13643 | condizione ridondante × 6 |
| RHS=SPAN, soglia 6 | #13516 `SPAN <- (ERECTED<=0, LOCATION<=15, RIVER<=13) [RHS<=6]` | #13524, #13585, #13636, #13703 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13518 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=3, PURPOSE<=6, T-OR-D<=15) [RHS<=6]` | #13527, #13548, #13575, #13590, #13626, #13627, #13682, #13683 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13526 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=7, PURPOSE<=6, RIVER<=11, T-OR-D<=15) [RHS<=6]` | #13591, #13592 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #13544 `SPAN <- (ERECTED<=0, RIVER<=11) [RHS<=6]` | #13528, #13593, #13654, #13681 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #13534 `SPAN <- (ERECTED<=13, ID<=1, LENGTH<=90) [RHS<=6]` | #13660 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13537 `SPAN <- (ERECTED<=2, ID<=1, LANES<=1.5, PURPOSE<=6, REL-L<=15, RIVER<=11) [RHS<=6]` | #13599, #13672 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13629 `SPAN <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=15) [RHS<=6]` | #13538, #13539, #13635, #13719 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13547 `SPAN <- (ERECTED<=3, LOCATION<=7, PURPOSE<=3, REL-L<=0, RIVER<=11) [RHS<=6]` | #13570 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13618 `SPAN <- (ERECTED<=5, ID<=1, LANES<=0.9, LOCATION<=3, REL-L<=1) [RHS<=6]` | #13549, #13563, #13619, #13625 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #13604 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=3, T-OR-D<=15, TYPE<=5) [RHS<=6]` | #13550, #13673, #13676 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #13656 `SPAN <- (ID<=1, LENGTH<=90, TYPE<=5) [RHS<=6]` | #13551, #13675, #13724 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #13715 `SPAN <- (LENGTH<=150, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #13557, #13558, #13595, #13630 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #13560 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #13573, #13644, #13655 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #13571 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=15) [RHS<=6]` | #13695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13721 `SPAN <- (ERECTED<=3, LENGTH<=90) [RHS<=6]` | #13576, #13657, #13658 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #13646 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #13577, #13578, #13587, #13620, #13622, #13651, #13659, #13661, #13692 | condizione ridondante × 9 |
| RHS=SPAN, soglia 6 | #13691 `SPAN <- (ERECTED<=13, LANES<=1.5, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=6]` | #13582 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13588 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=2, T-OR-D<=15) [RHS<=6]` | #13693, #13694 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #13600 `SPAN <- (ERECTED<=15, ID<=1, LOCATION<=3, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=6]` | #13607, #13608, #13632, #13633 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #13613 `SPAN <- (LENGTH<=140, LOCATION<=1) [RHS<=6]` | #13717 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13628 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=6]` | #13641, #13668, #13677, #13718 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #13670 `SPAN <- (LENGTH<=140, LOCATION<=2, RIVER<=13) [RHS<=6]` | #13707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13723 `SPAN <- (ERECTED<=15, LENGTH<=20) [RHS<=6]` | #13705 | condizione ridondante × 1 |
| RHS=SPAN, soglia 4 | #13728 `SPAN <- (ERECTED<=0, ID<=1, LENGTH<=150) [RHS<=4]` | #13726 | condizione ridondante × 1 |
| RHS=SPAN, soglia 4 | #13733 `SPAN <- (ERECTED<=0, LENGTH<=120) [RHS<=4]` | #13732 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #13784 `SPAN <- (CLEAR-G<=15, ID<=1, LENGTH<=150, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #13742, #13785, #13786, #13787, #13788, #13893, #13897, #13905, #13906, #14029, #14105, #14139, #14140, #14151, #14171, #14172, #14178 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 8 |
| RHS=SPAN, soglia 0 | #13761 `SPAN <- (ERECTED<=0, LENGTH<=120, RIVER<=11) [RHS<=0]` | #13745, #13748, #13751, #13768, #13773, #13792, #13795, #13800, #13810, #13814, #13828, #13835, #13842, #13849, #13855, #13878, #13881, #13899, #13908, #13921, #13943, #13964, #13979, #13987, #14020, #14049, #14069, #14077, #14088, #14090, #14116, #14130, #14153, #14183 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=SPAN, soglia 0 | #13946 `SPAN <- (ERECTED<=1, LENGTH<=120, LOCATION<=3) [RHS<=0]` | #13746, #13753, #13771, #13789, #13793, #13796, #13803, #13819, #13832, #13836, #13843, #13850, #13877, #13891, #13929, #13967, #13986, #14018, #14021, #14050, #14070, #14078, #14089, #14095, #14121, #14131, #14173, #14189 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #13990 `SPAN <- (ERECTED<=0, LENGTH<=120, TYPE<=5) [RHS<=0]` | #13747, #13756, #13772, #13791, #13794, #13798, #13802, #13807, #13827, #13833, #13841, #13844, #13851, #13858, #13864, #13884, #13910, #13930, #13961, #13968, #14027, #14056, #14075, #14083, #14092, #14100, #14122, #14147, #14181 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #13781 `SPAN <- (ERECTED<=2, ID<=1, LANES<=1.5, LENGTH<=150) [RHS<=0]` | #13757, #13871, #13887, #13917, #13998, #14006, #14008, #14179 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=SPAN, soglia 0 | #13811 `SPAN <- (ERECTED<=0, ID<=1, LANES<=1.5, LOCATION<=8) [RHS<=0]` | #13760, #13779, #13780, #13874, #13939, #13957, #13958, #14129 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #13777 `SPAN <- (CLEAR-G<=15, ID<=1, LENGTH<=0, REL-L<=0, TYPE<=7) [RHS<=0]` | #13980 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #14185 `SPAN <- (ID<=1, LENGTH<=0, LOCATION<=1) [RHS<=0]` | #13782, #13888, #13919, #13955, #13989, #14045, #14052, #14133, #14144 | condizione ridondante × 9 |
| RHS=SPAN, soglia 0 | #14023 `SPAN <- (ERECTED<=2, LANES<=1.5, LOCATION<=1, TYPE<=7) [RHS<=0]` | #13797, #13859, #13892, #13916, #13982, #13995, #14024, #14025, #14101, #14102 | condizione ridondante × 10 |
| RHS=SPAN, soglia 0 | #14034 `SPAN <- (ERECTED<=2, ID<=1, LOCATION<=3, MATERIAL<=4, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #13857, #13940, #13956, #14202 | condizione ridondante × 4 |
| RHS=SPAN, soglia 0 | #13923 `SPAN <- (ERECTED<=2, LANES<=1.5, LOCATION<=1, MATERIAL<=2) [RHS<=0]` | #13860, #13861, #13863, #13870, #13915, #13994, #14001, #14099, #14113, #14124, #14182 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #13862 `SPAN <- (ERECTED<=2, LANES<=1.5, LOCATION<=2, MATERIAL<=4, PURPOSE<=6, T-OR-D<=15) [RHS<=0]` | #13914, #13973, #14036 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #13942 `SPAN <- (ERECTED<=1, LENGTH<=150, LOCATION<=2) [RHS<=0]` | #13875, #13890, #13911, #13962, #13978, #13992, #14044, #14057, #14076, #14084, #14094, #14120, #14126, #14170, #14188 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #13896 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=12, T-OR-D<=15) [RHS<=0]` | #13953, #13963, #13985, #14060 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #14187 `SPAN <- (ERECTED<=1, LENGTH<=150, REL-L<=0, TYPE<=4) [RHS<=0]` | #14111, #14115, #14123, #14157, #14203 | condizione ridondante × 5 |
| RHS=SPAN, soglia 0 | #14186 `SPAN <- (ERECTED<=1, LENGTH<=120, REL-L<=1, TYPE<=5) [RHS<=0]` | #14154, #14190 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14205 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #14435, #14446 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14226 `REL-L <- (CLEAR-G<=15, LENGTH<=10, LOCATION<=15) [RHS<=2]` | #14206, #14495 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14436 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #14207, #14439 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14208 `REL-L <- (LENGTH<=60, LOCATION<=15, MATERIAL<=4, TYPE<=5) [RHS<=2]` | #14388 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14222 `REL-L <- (LENGTH<=40, LOCATION<=15, TYPE<=4) [RHS<=2]` | #14209, #14210 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14211 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14212 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14244, #14396 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14217 `REL-L <- (ID<=1, LENGTH<=150, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14218 `REL-L <- (ID<=1, LENGTH<=30, RIVER<=11) [RHS<=2]` | #14555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14219 `REL-L <- (LENGTH<=0, LOCATION<=15, TYPE<=7) [RHS<=2]` | #14352 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14220 `REL-L <- (LENGTH<=30, LOCATION<=15, TYPE<=5) [RHS<=2]` | #14237, #14241, #14242, #14280, #14281, #14282, #14288, #14290, #14528, #14529, #14530 | condizione ridondante × 11 |
| RHS=REL-L, soglia 2 | #14221 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #14353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14224 `REL-L <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #14419 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14225 `REL-L <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=12) [RHS<=2]` | #14416 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14227 `REL-L <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=4) [RHS<=2]` | #14420 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14228 `REL-L <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=70, RIVER<=11) [RHS<=2]` | #14360 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14229 `REL-L <- (ERECTED<=7, LENGTH<=70, RIVER<=11) [RHS<=2]` | #14363, #14364, #14365, #14375, #14378, #14400, #14421, #14457, #14458, #14459 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #14230 `REL-L <- (ERECTED<=15, LENGTH<=0, RIVER<=11) [RHS<=2]` | #14376, #14422 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14231 `REL-L <- (ERECTED<=5, LENGTH<=150, RIVER<=11) [RHS<=2]` | #14300, #14532 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14232 `REL-L <- (ID<=2, LENGTH<=40, RIVER<=11, SPAN<=5, TYPE<=7) [RHS<=2]` | #14303, #14445 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14350 `REL-L <- (ID<=1, LENGTH<=150, TYPE<=4) [RHS<=2]` | #14233, #14461 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14234 `REL-L <- (ERECTED<=15, LOCATION<=0, MATERIAL<=4) [RHS<=2]` | #14505, #14547 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14239 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14236, #14321 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14340 `REL-L <- (LENGTH<=110, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #14238, #14240 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14424 `REL-L <- (ERECTED<=3, LENGTH<=60, TYPE<=7) [RHS<=2]` | #14243, #14275, #14291, #14336, #14471 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #14320 `REL-L <- (LANES<=1.5, LENGTH<=70, LOCATION<=13, MATERIAL<=4) [RHS<=2]` | #14245, #14319 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #14385 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #14247, #14397, #14407, #14426 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #14249 `REL-L <- (LENGTH<=10, MATERIAL<=4, SPAN<=5, TYPE<=7) [RHS<=2]` | #14250, #14302, #14408, #14527 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14251 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=12, T-OR-D<=15, TYPE<=7) [RHS<=2]` | #14293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14447 `REL-L <- (LENGTH<=70, LOCATION<=12, MATERIAL<=4, SPAN<=5) [RHS<=2]` | #14253, #14404, #14413, #14502 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #14333 `REL-L <- (ID<=1, LENGTH<=150, LOCATION<=13, MATERIAL<=4) [RHS<=2]` | #14257 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14292 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=11, SPAN<=15) [RHS<=2]` | #14258, #14272, #14356, #14517, #14533 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #14259 `REL-L <- (ERECTED<=15, LOCATION<=2, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14261, #14283, #14477 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #14260 `REL-L <- (ERECTED<=8, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14484 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14329 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=7, RIVER<=11, TYPE<=7) [RHS<=2]` | #14263, #14264, #14330, #14453, #14504 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14441 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, RIVER<=11) [RHS<=2]` | #14265 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14268 `REL-L <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #14312, #14392, #14405 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14270 `REL-L <- (ERECTED<=13, ID<=1, LANES<=1.5, LENGTH<=150, LOCATION<=13) [RHS<=2]` | #14271, #14512, #14523 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #14342 `REL-L <- (ID<=1, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #14274, #14299, #14423, #14465 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14276 `REL-L <- (LENGTH<=10, MATERIAL<=2, SPAN<=5) [RHS<=2]` | #14355 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14455 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #14277 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14285 `REL-L <- (LENGTH<=70, MATERIAL<=4, RIVER<=11, TYPE<=5) [RHS<=2]` | #14534 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14286 `REL-L <- (LENGTH<=110, MATERIAL<=4, RIVER<=11, TYPE<=4) [RHS<=2]` | #14289, #14473 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14296 `REL-L <- (ERECTED<=0, PURPOSE<=6, RIVER<=11) [RHS<=2]` | #14287, #14386 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14425 `REL-L <- (ERECTED<=15, LENGTH<=150, TYPE<=4) [RHS<=2]` | #14295, #14401, #14466 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14345 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=7, T-OR-D<=15) [RHS<=2]` | #14297, #14406 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14308 `REL-L <- (ID<=2, LENGTH<=40, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=2]` | #14387 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14311 `REL-L <- (LANES<=1.5, LENGTH<=150, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #14565 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14403 `REL-L <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=12, RIVER<=11) [RHS<=2]` | #14314, #14327, #14515 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14315 `REL-L <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14485 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14429 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14316, #14317, #14318 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14524 `REL-L <- (LENGTH<=70, LOCATION<=13, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=2]` | #14322, #14469 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14326 `REL-L <- (ERECTED<=0, ID<=1, LOCATION<=15) [RHS<=2]` | #14513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14438 `REL-L <- (LENGTH<=10, LOCATION<=15, MATERIAL<=4) [RHS<=2]` | #14332, #14373, #14437 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #14335 `REL-L <- (ID<=2, LENGTH<=70, LOCATION<=4, MATERIAL<=4) [RHS<=2]` | #14486 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14430 `REL-L <- (LANES<=1.5, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14337 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14361 `REL-L <- (LENGTH<=10, MATERIAL<=2, PURPOSE<=7) [RHS<=2]` | #14338, #14339, #14521, #14522 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #14341 `REL-L <- (ID<=1, LANES<=1.5, LOCATION<=4, MATERIAL<=4, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14347 `REL-L <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=150, LOCATION<=13) [RHS<=2]` | #14551 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14560 `REL-L <- (LENGTH<=30, LOCATION<=12, PURPOSE<=6) [RHS<=2]` | #14348, #14449, #14496, #14525 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #14351 `REL-L <- (ID<=1, LENGTH<=20, TYPE<=7) [RHS<=2]` | #14359, #14451 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14470 `REL-L <- (LENGTH<=70, MATERIAL<=4, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14354, #14508, #14509 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14432 `REL-L <- (ERECTED<=15, RIVER<=11, SPAN<=15, TYPE<=4) [RHS<=2]` | #14362 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14542 `REL-L <- (LANES<=1.5, LOCATION<=6, MATERIAL<=4, SPAN<=15, TYPE<=4) [RHS<=2]` | #14367, #14500 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14368 `REL-L <- (ERECTED<=15, LENGTH<=60, LOCATION<=15, MATERIAL<=4) [RHS<=2]` | #14369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14377 `REL-L <- (ERECTED<=5, LENGTH<=150, LOCATION<=6) [RHS<=2]` | #14370, #14379, #14381, #14384, #14431, #14474, #14475, #14543 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 2 | #14382 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=150, RIVER<=11, SPAN<=5) [RHS<=2]` | #14448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14383 `REL-L <- (ERECTED<=15, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #14442, #14537, #14544 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14393 `REL-L <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=20, TYPE<=7) [RHS<=2]` | #14456, #14460 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14395 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=11, SPAN<=15) [RHS<=2]` | #14550 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14399 `REL-L <- (CLEAR-G<=15, LANES<=1.5, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14427 `REL-L <- (CLEAR-G<=15, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #14402, #14428 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14409 `REL-L <- (LANES<=1.5, LOCATION<=0, MATERIAL<=4) [RHS<=2]` | #14540 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14503 `REL-L <- (LENGTH<=60, LOCATION<=15, MATERIAL<=4, SPAN<=5, T-OR-D<=15) [RHS<=2]` | #14414 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14418 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=110, LOCATION<=13) [RHS<=2]` | #14516 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14443 `REL-L <- (ERECTED<=15, LENGTH<=70, LOCATION<=6, PURPOSE<=7) [RHS<=2]` | #14472 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14478 `REL-L <- (LENGTH<=10, MATERIAL<=4, RIVER<=11) [RHS<=2]` | #14452 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14506 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=15) [RHS<=2]` | #14464, #14468, #14548 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14526 `REL-L <- (ERECTED<=8, PURPOSE<=6, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14479 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14546 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, LOCATION<=13) [RHS<=2]` | #14480, #14545 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #14481 `REL-L <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=20, TYPE<=7) [RHS<=2]` | #14559 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14498 `REL-L <- (ERECTED<=15, LOCATION<=15, SPAN<=15, TYPE<=4) [RHS<=2]` | #14489 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14492 `REL-L <- (ERECTED<=15, LENGTH<=70, RIVER<=11, TYPE<=5) [RHS<=2]` | #14493, #14499 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14501 `REL-L <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #14497 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14558 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14511 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14562 `REL-L <- (ID<=1, LENGTH<=70, LOCATION<=13, SPAN<=5) [RHS<=2]` | #14553 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14563 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=15, SPAN<=5) [RHS<=2]` | #14554 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14581 `REL-L <- (LENGTH<=10, LOCATION<=7, TYPE<=4) [RHS<=1]` | #14570, #14571, #14584, #14633, #14654, #14689, #14693, #14695, #14771, #14794, #14805, #14806, #14807, #14814, #14815, #14926, #14946, #14970, #14971, #15020, #15075, #15131, #15133 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14572 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, T-OR-D<=15, TYPE<=5) [RHS<=1]` | #14775, #14808, #15022 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #14674 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #14573, #14666, #14667, #14740, #14741 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #14715 `REL-L <- (ERECTED<=5, ID<=1, LOCATION<=6, PURPOSE<=5, T-OR-D<=15, TYPE<=5) [RHS<=1]` | #14574, #14718, #14784, #14844 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14698 `REL-L <- (ERECTED<=13, ID<=1, LENGTH<=20, TYPE<=5) [RHS<=1]` | #14575, #14576, #14577, #14578, #14579, #14589, #14591, #14592, #14593, #14594, #14595, #14596, #14597, #14598, #14602, #14603, #14634, #14635, #14636, #14637, #14638, #14639, #14640, #14641, #14642, #14643, #14644, #14645, #14656, #14668, #14673, #14684, #14699, #14701, #14706, #14707, #14708, #14709, #14710, #14711, #14712, #14714, #14717, #14719, #14724, #14747, #14757, #14772, #14773, #14774, #14783, #14796, #14798, #14828, #14864, #14895, #14973, #14974, #15011, #15012, #15033, #15036, #15038, #15039, #15041, #15046, #15048, #15050, #15052, #15069, #15118 | condizione ridondante × 60; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=REL-L, soglia 1 | #14658 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=11, SPAN<=15, TYPE<=5) [RHS<=1]` | #14580, #14786, #14801, #14819, #14868, #15082, #15091 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 1 | #14582 `REL-L <- (LENGTH<=0, LOCATION<=15, TYPE<=4) [RHS<=1]` | #14615, #14653, #14690, #14694, #14795, #14947 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14583 `REL-L <- (LENGTH<=0, LOCATION<=10, TYPE<=5) [RHS<=1]` | #14586, #14629, #15132, #15134, #15137, #15143 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14585 `REL-L <- (LENGTH<=150, LOCATION<=0, TYPE<=4) [RHS<=1]` | #14632, #14655, #14691, #14692, #15130, #15136 | condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #15149 `REL-L <- (ID<=1, LENGTH<=20, LOCATION<=2) [RHS<=1]` | #14587 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14793 `REL-L <- (ID<=1, LENGTH<=10, T-OR-D<=15, TYPE<=5) [RHS<=1]` | #14601, #14631, #14675, #14743, #14746, #14749, #14750, #14754, #14766, #14767, #14768, #14777, #14832, #14833, #14849, #14878, #14892, #14893, #14922, #14966, #14967, #14968, #15078, #15100, #15101, #15125, #15126, #15128, #15129, #15150 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14612 `REL-L <- (ERECTED<=12, LOCATION<=1, MATERIAL<=4, TYPE<=4) [RHS<=1]` | #14623, #14647, #14681, #14687, #14753, #14976, #15060, #15147 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14865 `REL-L <- (LENGTH<=10, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=1]` | #14614, #14649, #15116 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 1 | #14616 `REL-L <- (CLEAR-G<=15, ERECTED<=0, LANES<=1.5, TYPE<=4) [RHS<=1]` | #14993, #15077 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14866 `REL-L <- (LANES<=1.5, LENGTH<=10, RIVER<=11, TYPE<=5) [RHS<=1]` | #14617, #14676, #14677, #14720, #14721, #14722, #15151, #15157, #15159 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14664 `REL-L <- (CLEAR-G<=15, ERECTED<=5, LANES<=1.5, LOCATION<=1) [RHS<=1]` | #14620, #14809, #14904, #15081 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #14621 `REL-L <- (ERECTED<=4, ID<=1, LOCATION<=4, T-OR-D<=15, TYPE<=5) [RHS<=1]` | #14758, #14811, #14812, #14909, #15021 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #14622 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=6, T-OR-D<=15, TYPE<=5) [RHS<=1]` | #14761, #14838, #15089, #15092 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14624 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=2, T-OR-D<=15, TYPE<=5) [RHS<=1]` | #14738, #14790, #14813, #14910, #15029 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #15141 `REL-L <- (LENGTH<=10, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=1]` | #14627, #14628, #15113, #15114, #15142 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #14951 `REL-L <- (ERECTED<=7, ID<=1, LENGTH<=150, LOCATION<=2) [RHS<=1]` | #14657, #14672, #14781, #14959, #15016 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #14845 `REL-L <- (ERECTED<=3, LANES<=1.5, LOCATION<=1) [RHS<=1]` | #14665, #14686, #14921, #14996, #14997, #15000, #15007, #15028, #15072, #15073, #15103 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14954 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=1]` | #14679, #14680, #14770, #14955, #15095, #15096 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #15027 `REL-L <- (ERECTED<=1, ID<=1, LANES<=1.5, LOCATION<=12, T-OR-D<=15) [RHS<=1]` | #14704, #14870, #14908, #15087 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14969 `REL-L <- (ERECTED<=13, LOCATION<=1, MATERIAL<=4, SPAN<=15, TYPE<=4) [RHS<=1]` | #14737, #15030, #15090 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14884 `REL-L <- (ERECTED<=3, LENGTH<=30, TYPE<=5) [RHS<=1]` | #14748, #14785, #14797, #14816, #14829, #14896, #14897, #14898, #14899, #14900, #14901, #14902, #14923, #14925, #14936, #14953, #14956, #14957, #14960, #14962, #14963, #14964, #14965, #14977, #14978, #14979, #14980, #14981, #14982, #14983, #14984, #14985, #15001, #15017, #15034, #15037, #15045, #15047, #15049, #15051, #15053, #15070, #15119, #15123, #15152, #15153, #15154 | condizione ridondante × 47 |
| RHS=REL-L, soglia 1 | #14821 `REL-L <- (ERECTED<=15, LENGTH<=150, LOCATION<=0) [RHS<=1]` | #14762, #14778, #14932, #14998, #15005, #15115 | condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #14800 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=150, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #14873, #14874 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14825 `REL-L <- (ID<=1, LANES<=1.5, LOCATION<=1, TYPE<=4) [RHS<=1]` | #15139 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14924 `REL-L <- (LENGTH<=0, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=1]` | #14841, #15003 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #14854 `REL-L <- (ERECTED<=5, ID<=1, LANES<=1.5, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=1]` | #14905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #15068 `REL-L <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LANES<=1.5, LOCATION<=1) [RHS<=1]` | #14855 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14867 `REL-L <- (ERECTED<=0, ID<=1, RIVER<=13, TYPE<=5) [RHS<=1]` | #15008 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #15083 `REL-L <- (ERECTED<=15, ID<=1, LOCATION<=4, SPAN<=5, TYPE<=4) [RHS<=1]` | #14871 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14915 `REL-L <- (LENGTH<=0, LOCATION<=2, MATERIAL<=2) [RHS<=1]` | #15135, #15158 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #15565 `REL-L <- (ID<=1, LENGTH<=40, LOCATION<=4, TYPE<=5) [RHS<=0]` | #15162, #15208, #15218, #15492, #15562, #15563, #15718, #15719, #15773, #15864, #15871, #15893, #15925, #15931, #15932, #15933, #15934, #15967, #15999, #16015, #16021, #16022, #16138 | condizione ridondante × 23 |
| RHS=REL-L, soglia 0 | #15368 `REL-L <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #15163, #15164, #15251, #15339, #15364, #15369, #15436, #15437, #15656, #15658, #15781, #15821, #15867, #15892, #15902, #15904, #15979, #15988, #16010, #16011, #16078, #16176 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 0 | #15172 `REL-L <- (LENGTH<=150, LOCATION<=0, TYPE<=3) [RHS<=0]` | #15166, #15173, #15174, #15175, #15242, #15345, #15346, #15378, #15390, #15391, #15525, #15706, #15754, #15805, #15806, #15807, #15833, #15876, #15877, #15878, #15879, #16054, #16203, #16207 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #15417 `REL-L <- (ERECTED<=7, LENGTH<=70, LOCATION<=1) [RHS<=0]` | #15171, #15265, #15397, #15551, #16100, #16193 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15176 `REL-L <- (ERECTED<=7, ID<=1, LANES<=1.5, LOCATION<=2, MATERIAL<=2, T-OR-D<=15) [RHS<=0]` | #15180, #15238, #15239, #15462, #15485, #15486, #15613, #15830, #15971, #15972, #16051 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #15179 `REL-L <- (ERECTED<=7, ID<=1, LANES<=1.5, LOCATION<=1, MATERIAL<=4, T-OR-D<=15) [RHS<=0]` | #15212, #15749, #16043 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #15419 `REL-L <- (ERECTED<=15, LENGTH<=80, LOCATION<=0) [RHS<=0]` | #15181, #15193, #15247, #15343, #15375, #15395, #15450, #15451, #15482, #15532, #15535, #15536, #15685, #15687, #15701, #15779, #15780, #15841, #15886, #15938, #15966, #15990, #16009, #16102, #16167, #16180 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15281 `REL-L <- (ERECTED<=9, LENGTH<=130, LOCATION<=3, TYPE<=4) [RHS<=0]` | #15182, #15183, #15185, #15187, #15194, #15207, #15216, #15220, #15221, #15222, #15223, #15224, #15225, #15226, #15227, #15229, #15230, #15231, #15234, #15235, #15257, #15271, #15272, #15282, #15283, #15285, #15286, #15288, #15290, #15291, #15294, #15297, #15298, #15299, #15350, #15351, #15366, #15379, #15380, #15381, #15382, #15383, #15384, #15385, #15386, #15387, #15388, #15399, #15400, #15401, #15402, #15403, #15404, #15405, #15406, #15407, #15408, #15409, #15410, #15411, #15412, #15428, #15439, #15465, #15504, #15506, #15508, #15510, #15512, #15514, #15518, #15520, #15552, #15569, #15584, #15586, #15600, #15603, #15605, #15607, #15610, #15648, #15666, #15668, #15671, #15673, #15676, #15709, #15711, #15713, #15715, #15764, #15766, #15768, #15770, #15772, #15775, #15800, #15802, #15811, #15885, #16140, #16151, #16178, #16179, #16199 | condizione ridondante × 92; a parità di distanza, si tiene la prima nell'ordine del file × 14 |
| RHS=REL-L, soglia 0 | #15186 `REL-L <- (ID<=1, LANES<=1.5, LOCATION<=1, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #15591, #15791, #15831 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15204 `REL-L <- (LENGTH<=10, RIVER<=11, SPAN<=3, T-OR-D<=15, TYPE<=5) [RHS<=0]` | #15313, #15365, #15612 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #15209 `REL-L <- (ERECTED<=3, ID<=1, LANES<=1.5, LOCATION<=1, MATERIAL<=4) [RHS<=0]` | #15623, #15793, #16044, #16052 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #16202 `REL-L <- (LANES<=1.5, LENGTH<=20, LOCATION<=4, TYPE<=4) [RHS<=0]` | #15219, #15267, #15268, #15314, #15361, #15362, #15363, #15629, #15630, #15653, #15654, #15655, #15692, #15703, #15705, #15707, #15708, #15863, #15957, #15958, #16040, #16101, #16134, #16135, #16136, #16137, #16195, #16196, #16204, #16205 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #15832 `REL-L <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=0, TYPE<=4) [RHS<=0]` | #15241, #15243, #15834 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15418 `REL-L <- (ERECTED<=7, LENGTH<=10, LOCATION<=2) [RHS<=0]` | #15244, #15248, #15258, #15356, #15553, #15557, #15558, #15580, #15638, #15643, #15681, #15843, #15844, #15845, #15846, #16033, #16097 | condizione ridondante × 17 |
| RHS=REL-L, soglia 0 | #15416 `REL-L <- (ERECTED<=15, LENGTH<=0, LOCATION<=2) [RHS<=0]` | #15266, #15373, #15396, #15842, #15916, #16098, #16114 | condizione ridondante × 7 |
| RHS=REL-L, soglia 0 | #15478 `REL-L <- (ID<=1, LENGTH<=40, PURPOSE<=6, T-OR-D<=15, TYPE<=5) [RHS<=0]` | #15277, #15278, #15646, #15731, #15732, #15733, #15959, #15960, #15964, #16153 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #15651 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=10, LOCATION<=15, TYPE<=5) [RHS<=0]` | #15333, #15360, #15795, #15847 | condizione ridondante × 4 |
| RHS=REL-L, soglia 0 | #15344 `REL-L <- (LANES<=1.5, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #15359, #15628, #16132, #16190, #16206 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #15374 `REL-L <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=20, LOCATION<=1) [RHS<=0]` | #15567, #16031, #16163 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15376 `REL-L <- (CLEAR-G<=15, ERECTED<=13, LENGTH<=70, LOCATION<=1) [RHS<=0]` | #15720, #16162 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #15394 `REL-L <- (ERECTED<=15, LENGTH<=10, LOCATION<=2, MATERIAL<=4) [RHS<=0]` | #15427, #15579, #15682, #15808 | condizione ridondante × 4 |
| RHS=REL-L, soglia 0 | #15424 `REL-L <- (ID<=1, LENGTH<=150, LOCATION<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #15426, #15619, #15891, #15998, #16004, #16006, #16123, #16124 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=REL-L, soglia 0 | #15694 `REL-L <- (ERECTED<=0, ID<=1, MATERIAL<=4, SPAN<=15, TYPE<=4) [RHS<=0]` | #15431, #15695 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15449 `REL-L <- (ERECTED<=15, LANES<=0.9, LENGTH<=10, LOCATION<=2) [RHS<=0]` | #15494, #15505, #15507, #15509, #15511, #15513, #15515, #15519, #15521, #15533, #15564, #15570, #15585, #15599, #15601, #15604, #15606, #15609, #15611, #15649, #15667, #15669, #15672, #15675, #15677, #15710, #15712, #15714, #15716, #15765, #15767, #15769, #15771, #15774, #15776, #15801, #15809, #15812, #15813, #15814, #15815, #15837, #15838, #15839, #15840, #15850, #15851, #15852, #15853, #15870, #15873, #15874, #15875, #15894, #15895, #15897, #15898, #15946, #15947, #15948, #15949, #15950, #15951, #15952, #15974, #15975, #15976, #15987, #15989, #16053, #16069, #16070, #16071, #16072, #16073, #16075, #16076, #16082, #16083, #16084, #16085, #16086, #16087, #16088, #16089, #16090, #16139, #16141, #16152, #16177, #16200, #16201 | condizione ridondante × 85; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=REL-L, soglia 0 | #15592 `REL-L <- (ERECTED<=13, LOCATION<=1, MATERIAL<=4, SPAN<=5, TYPE<=4) [RHS<=0]` | #15529, #15752, #16012 | condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #15747 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=2, MATERIAL<=4, SPAN<=15, TYPE<=5) [RHS<=0]` | #15615, #16164 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15789 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #15627, #15790 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15930 `REL-L <- (LANES<=1.5, LOCATION<=0, MATERIAL<=2, T-OR-D<=15) [RHS<=0]` | #15652, #16129 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #15704 `REL-L <- (LANES<=1.5, LENGTH<=0, LOCATION<=15, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #15997, #16133 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #16213 `TYPE <- (ERECTED<=6, LOCATION<=14) [RHS<=8]` | #16212 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #16215 `TYPE <- (T-OR-D<=15) [RHS<=8]` | #16218, #16231 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #16226 `TYPE <- (CLEAR-G<=15, ID<=1, LOCATION<=2) [RHS<=8]` | #16223 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16282 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=100, PURPOSE<=6, RIVER<=11) [RHS<=7]` | #16232, #16286, #16471, #16575, #16639 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16236 `TYPE <- (ID<=1, LANES<=1.5, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #16233, #16261, #16269, #16279, #16371, #16524 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #16541 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=7]` | #16234, #16340, #16409, #16422, #16423, #16614, #16637, #16660 | condizione ridondante × 8 |
| RHS=TYPE, soglia 7 | #16673 `TYPE <- (LANES<=1.5, LENGTH<=70, MATERIAL<=4, RIVER<=11) [RHS<=7]` | #16235, #16288, #16688 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16237 `TYPE <- (ID<=1, LENGTH<=140, RIVER<=11, SPAN<=5) [RHS<=7]` | #16502 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16410 `TYPE <- (LANES<=0.9, LENGTH<=140, MATERIAL<=4, REL-L<=0, SPAN<=5) [RHS<=7]` | #16238, #16308, #16367, #16610 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #16241 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=70, RIVER<=11) [RHS<=7]` | #16265, #16360, #16504, #16593, #16718 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16250 `TYPE <- (ERECTED<=6, LENGTH<=80, RIVER<=11) [RHS<=7]` | #16243, #16380, #16697, #16698, #16750 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16244 `TYPE <- (ERECTED<=15, LENGTH<=30, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #16263, #16298, #16299, #16315, #16317, #16319, #16323, #16417, #16456, #16457, #16494, #16496, #16547, #16551, #16581, #16643, #16645 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=TYPE, soglia 7 | #16352 `TYPE <- (LENGTH<=100, LOCATION<=11, PURPOSE<=6, REL-L<=0) [RHS<=7]` | #16245, #16267, #16268, #16285, #16289, #16393, #16443, #16444, #16479, #16512, #16514, #16574, #16589, #16590, #16654, #16666, #16671, #16672, #16722 | condizione ridondante × 18; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #16350 `TYPE <- (LENGTH<=120, LOCATION<=1, PURPOSE<=7, REL-L<=0) [RHS<=7]` | #16246, #16252, #16255, #16292, #16493, #16516, #16752 | condizione ridondante × 7 |
| RHS=TYPE, soglia 7 | #16247 `TYPE <- (CLEAR-G<=15, LENGTH<=120, LOCATION<=0) [RHS<=7]` | #16507 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16248 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=2) [RHS<=7]` | #16294 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16249 `TYPE <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=8) [RHS<=7]` | #16651 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16251 `TYPE <- (ERECTED<=11, LENGTH<=70, RIVER<=11) [RHS<=7]` | #16445 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16253 `TYPE <- (LANES<=1.5, LENGTH<=30, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #16353, #16366, #16375, #16424, #16452 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16254 `TYPE <- (CLEAR-G<=15, LENGTH<=120, LOCATION<=1, PURPOSE<=6, REL-L<=1) [RHS<=7]` | #16760 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16256 `TYPE <- (CLEAR-G<=15, LENGTH<=100, LOCATION<=7, PURPOSE<=7, REL-L<=0) [RHS<=7]` | #16271, #16363, #16517 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16274 `TYPE <- (CLEAR-G<=15, LENGTH<=40, REL-L<=0, RIVER<=11) [RHS<=7]` | #16257, #16293 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16442 `TYPE <- (LANES<=1.5, LENGTH<=150, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #16258 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16656 `TYPE <- (LENGTH<=100, LOCATION<=12, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #16259, #16287, #16341, #16402, #16441, #16689 | condizione ridondante × 6 |
| RHS=TYPE, soglia 7 | #16264 `TYPE <- (ERECTED<=4, LENGTH<=140, PURPOSE<=7, RIVER<=11) [RHS<=7]` | #16394, #16406, #16579, #16601, #16606 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16736 `TYPE <- (LENGTH<=100, MATERIAL<=2, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=7]` | #16266 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16392 `TYPE <- (ERECTED<=4, LENGTH<=140, RIVER<=11, SPAN<=5) [RHS<=7]` | #16270, #16669 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16272 `TYPE <- (CLEAR-G<=15, ID<=3, LENGTH<=70, LOCATION<=15, MATERIAL<=4) [RHS<=7]` | #16342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16304 `TYPE <- (ERECTED<=7, LOCATION<=1, REL-L<=0, SPAN<=5) [RHS<=7]` | #16273, #16306 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16374 `TYPE <- (LANES<=1.5, LENGTH<=70, LOCATION<=15, MATERIAL<=4) [RHS<=7]` | #16275, #16343, #16621, #16662 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16719 `TYPE <- (LENGTH<=100, LOCATION<=12, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #16276, #16665 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16361 `TYPE <- (ID<=1, LENGTH<=40, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #16277, #16280, #16302, #16414, #16482, #16560, #16594, #16668, #16684, #16701 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16720 `TYPE <- (LENGTH<=70, LOCATION<=15, MATERIAL<=4, PURPOSE<=6) [RHS<=7]` | #16278, #16369, #16383, #16588 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #16346 `TYPE <- (ERECTED<=15, LANES<=1.5, LENGTH<=140, RIVER<=11, SPAN<=5) [RHS<=7]` | #16281, #16534, #16755 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16283 `TYPE <- (ERECTED<=0, LANES<=0.9, RIVER<=11) [RHS<=7]` | #16420, #16451, #16491, #16603, #16620, #16653 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16284 `TYPE <- (ERECTED<=5, LANES<=1.5, LENGTH<=140, MATERIAL<=2) [RHS<=7]` | #16378, #16379, #16400, #16763 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16448 `TYPE <- (ERECTED<=15, ID<=1, LENGTH<=70, RIVER<=11) [RHS<=7]` | #16291, #16301, #16339, #16349, #16488, #16557, #16562, #16569, #16585, #16587, #16623, #16683, #16685, #16707, #16708, #16725 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=TYPE, soglia 7 | #16295 `TYPE <- (CLEAR-G<=15, LENGTH<=90, LOCATION<=11, REL-L<=0) [RHS<=7]` | #16344, #16355, #16528, #16529, #16530, #16615 | condizione ridondante × 6 |
| RHS=TYPE, soglia 7 | #16305 `TYPE <- (CLEAR-G<=15, ERECTED<=0, LANES<=1.5, RIVER<=11) [RHS<=7]` | #16309 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16307 `TYPE <- (LOCATION<=0, REL-L<=0, SPAN<=5, T-OR-D<=15) [RHS<=7]` | #16738 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16310 `TYPE <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, RIVER<=11) [RHS<=7]` | #16413 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16311 `TYPE <- (LENGTH<=100, MATERIAL<=2, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #16312, #16415, #16416, #16596 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #16313 `TYPE <- (LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=7]` | #16351, #16667 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16314 `TYPE <- (ERECTED<=15, LOCATION<=1, PURPOSE<=6, SPAN<=15) [RHS<=7]` | #16387, #16595, #16641 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16699 `TYPE <- (ERECTED<=7, LENGTH<=30, REL-L<=0) [RHS<=7]` | #16316, #16318, #16335, #16337, #16364, #16418, #16453, #16462, #16611 | condizione ridondante × 9 |
| RHS=TYPE, soglia 7 | #16398 `TYPE <- (ID<=1, LENGTH<=100, LOCATION<=15, MATERIAL<=4) [RHS<=7]` | #16320, #16321, #16386, #16389, #16428, #16487, #16523, #16624, #16754, #16762 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16434 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=110, LOCATION<=4) [RHS<=7]` | #16326, #16521, #16690, #16692 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #16505 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=10, SPAN<=3) [RHS<=7]` | #16327 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16506 `TYPE <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=15, SPAN<=5) [RHS<=7]` | #16328, #16412, #16613, #16652 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #16646 `TYPE <- (CLEAR-G<=15, ERECTED<=5, LENGTH<=100, REL-L<=15) [RHS<=7]` | #16329 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16333 `TYPE <- (ERECTED<=15, LENGTH<=150, LOCATION<=3, REL-L<=0) [RHS<=7]` | #16425, #16427, #16567, #16728, #16772 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16334 `TYPE <- (ERECTED<=11, LENGTH<=150, LOCATION<=4, REL-L<=0) [RHS<=7]` | #16336, #16338, #16376, #16391, #16419, #16426, #16446, #16459, #16461, #16732 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #16348 `TYPE <- (LANES<=1.5, LOCATION<=0, MATERIAL<=4, SPAN<=15) [RHS<=7]` | #16358, #16480 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16635 `TYPE <- (CLEAR-G<=15, LENGTH<=100, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=7]` | #16354, #16705 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16357 `TYPE <- (CLEAR-G<=15, LENGTH<=100, LOCATION<=4, PURPOSE<=6) [RHS<=7]` | #16513, #16640, #16655 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16362 `TYPE <- (ID<=1, LENGTH<=150, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=7]` | #16526 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16365 `TYPE <- (LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=7]` | #16429, #16492, #16711 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16373 `TYPE <- (LENGTH<=100, PURPOSE<=6, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=7]` | #16368, #16385, #16680, #16706 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16538 `TYPE <- (LENGTH<=70, LOCATION<=10, MATERIAL<=2) [RHS<=7]` | #16370, #16473, #16636, #16649 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #16372 `TYPE <- (LANES<=1.5, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #16405, #16661 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16408 `TYPE <- (LANES<=1.5, LENGTH<=140, MATERIAL<=2, REL-L<=0, SPAN<=5) [RHS<=7]` | #16381, #16703 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16382 `TYPE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=140, REL-L<=0, SPAN<=5) [RHS<=7]` | #16489, #16599, #16625, #16704 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #16384 `TYPE <- (LENGTH<=150, LOCATION<=1, MATERIAL<=4, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #16481, #16634 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16407 `TYPE <- (ID<=1, LENGTH<=20, MATERIAL<=2) [RHS<=7]` | #16388, #16532 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16395 `TYPE <- (ID<=1, LENGTH<=150, LOCATION<=4, MATERIAL<=4) [RHS<=7]` | #16411, #16486, #16522, #16717 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16396 `TYPE <- (ID<=3, LENGTH<=70, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #16657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16509 `TYPE <- (LENGTH<=120, LOCATION<=0, REL-L<=0) [RHS<=7]` | #16397, #16403, #16515, #16540, #16648, #16658, #16659, #16713, #16714 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16399 `TYPE <- (ERECTED<=5, LANES<=1.5, LENGTH<=140, REL-L<=15, SPAN<=5) [RHS<=7]` | #16503 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16421 `TYPE <- (CLEAR-G<=15, ERECTED<=2, LENGTH<=140) [RHS<=7]` | #16694 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16430 `TYPE <- (CLEAR-G<=15, ERECTED<=8, LENGTH<=150, LOCATION<=2) [RHS<=7]` | #16439, #16693 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16431 `TYPE <- (CLEAR-G<=15, ERECTED<=6, LENGTH<=140, LOCATION<=14) [RHS<=7]` | #16432, #16433 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16435 `TYPE <- (CLEAR-G<=15, ERECTED<=7, LENGTH<=140, LOCATION<=11) [RHS<=7]` | #16440, #16520 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16498 `TYPE <- (ERECTED<=15, LANES<=1.5, LENGTH<=80, LOCATION<=14) [RHS<=7]` | #16437, #16438, #16499, #16616, #16618 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16447 `TYPE <- (ERECTED<=6, ID<=1, LENGTH<=140, RIVER<=11) [RHS<=7]` | #16580, #16682, #16709 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16449 `TYPE <- (ID<=1, LANES<=1.5, LENGTH<=100, MATERIAL<=2) [RHS<=7]` | #16572, #16678, #16764, #16765, #16766, #16767 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16450 `TYPE <- (ERECTED<=6, LANES<=1.5, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #16629 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16465 `TYPE <- (ERECTED<=11, LENGTH<=80, LOCATION<=5) [RHS<=7]` | #16467, #16609, #16612 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16466 `TYPE <- (ERECTED<=10, LENGTH<=80, LOCATION<=7) [RHS<=7]` | #16501, #16619 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16469 `TYPE <- (ERECTED<=15, LENGTH<=80, LOCATION<=3) [RHS<=7]` | #16633 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16470 `TYPE <- (CLEAR-G<=15, ID<=3, LENGTH<=70, RIVER<=11, SPAN<=5) [RHS<=7]` | #16571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16753 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, LOCATION<=15) [RHS<=7]` | #16472, #16533, #16576 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #16577 `TYPE <- (ERECTED<=11, LENGTH<=100, REL-L<=0, SPAN<=5) [RHS<=7]` | #16477, #16746 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16608 `TYPE <- (ERECTED<=15, LANES<=1.5, LENGTH<=80, RIVER<=11) [RHS<=7]` | #16478, #16747 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16559 `TYPE <- (ERECTED<=7, ID<=1, LENGTH<=100, MATERIAL<=2) [RHS<=7]` | #16484, #16518, #16519 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16485 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #16591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16510 `TYPE <- (LENGTH<=90, LOCATION<=1, REL-L<=0) [RHS<=7]` | #16570, #16679, #16758 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16527 `TYPE <- (ERECTED<=0, ID<=1, PURPOSE<=6) [RHS<=7]` | #16686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16536 `TYPE <- (ERECTED<=6, ID<=1, LENGTH<=100, REL-L<=15) [RHS<=7]` | #16578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16539 `TYPE <- (LENGTH<=30, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #16647 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16542 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=100, LOCATION<=15, SPAN<=5) [RHS<=7]` | #16543, #16604, #16605, #16670 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 7 | #16549 `TYPE <- (ERECTED<=12, LENGTH<=100, LOCATION<=11, PURPOSE<=6) [RHS<=7]` | #16550, #16552, #16554, #16565, #16566, #16733, #16744 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16561 `TYPE <- (ERECTED<=15, ID<=1, LENGTH<=100, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #16702, #16756 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16721 `TYPE <- (LENGTH<=120, LOCATION<=1, MATERIAL<=4, PURPOSE<=6) [RHS<=7]` | #16573 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16723 `TYPE <- (ERECTED<=5, LANES<=1.5, LENGTH<=150, PURPOSE<=6) [RHS<=7]` | #16597, #16757 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16600 `TYPE <- (ERECTED<=15, LENGTH<=100, MATERIAL<=2, RIVER<=11) [RHS<=7]` | #16607, #16710, #16716, #16741, #16743, #16748 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16602 `TYPE <- (ERECTED<=11, LENGTH<=100, MATERIAL<=4, RIVER<=11) [RHS<=7]` | #16731, #16735 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16617 `TYPE <- (ERECTED<=7, LANES<=1.5, LENGTH<=140, LOCATION<=15, REL-L<=0) [RHS<=7]` | #16663 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16630 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=15, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #16650 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16632 `TYPE <- (LENGTH<=0, MATERIAL<=2, RIVER<=11) [RHS<=7]` | #16677, #16768 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16638 `TYPE <- (ID<=1, LENGTH<=70, REL-L<=0, RIVER<=11) [RHS<=7]` | #16695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16664 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=70, LOCATION<=15, MATERIAL<=4) [RHS<=7]` | #16681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16957 `TYPE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=100, REL-L<=1, RIVER<=1) [RHS<=6]` | #16773, #16838, #16989, #16997, #16998, #17036, #17151, #17181 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17013 `TYPE <- (ERECTED<=6, ID<=1, LENGTH<=60, REL-L<=1) [RHS<=6]` | #16774, #16879, #16992, #17213, #17521 | condizione ridondante × 5 |
| RHS=TYPE, soglia 6 | #16778 `TYPE <- (ID<=2, LANES<=1.5, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #16786, #16819, #16882, #16906, #17016, #17421, #17425, #17426 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16941 `TYPE <- (ERECTED<=13, LENGTH<=20, LOCATION<=15, MATERIAL<=2) [RHS<=6]` | #16779, #16805, #16867, #16869, #16915, #16928, #16930, #16932, #16933, #16934, #16935, #17015, #17029, #17066, #17131, #17133, #17287, #17290, #17292, #17309, #17517, #17519 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #16780 `TYPE <- (CLEAR-G<=15, ERECTED<=13, LOCATION<=0, SPAN<=15) [RHS<=6]` | #16900, #16954 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #17274 `TYPE <- (ERECTED<=15, LENGTH<=110, LOCATION<=3, REL-L<=0) [RHS<=6]` | #16781, #16782, #16784, #16791, #16792, #16870, #16929, #16999, #17025, #17168, #17276, #17284, #17286, #17289, #17304, #17305, #17343, #17431, #17443 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17299 `TYPE <- (CLEAR-G<=15, LENGTH<=20, LOCATION<=11, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #16785, #16793, #16794, #16831, #16885, #17063, #17405, #17406, #17459 | condizione ridondante × 9 |
| RHS=TYPE, soglia 6 | #17452 `TYPE <- (LANES<=0.9, LENGTH<=150, LOCATION<=1, REL-L<=0) [RHS<=6]` | #16787, #16788, #16814, #17105, #17142, #17180, #17418 | condizione ridondante × 7 |
| RHS=TYPE, soglia 6 | #17199 `TYPE <- (ERECTED<=15, LOCATION<=0, SPAN<=5) [RHS<=6]` | #16789, #16790, #16820, #16853, #16908, #16910, #16914, #16964, #17005, #17104, #17126, #17148, #17209, #17224, #17363, #17399, #17413, #17419, #17420 | condizione ridondante × 19 |
| RHS=TYPE, soglia 6 | #17103 `TYPE <- (ID<=1, LOCATION<=0, SPAN<=15) [RHS<=6]` | #16795, #16896, #16968, #17201, #17252, #17407 | condizione ridondante × 6 |
| RHS=TYPE, soglia 6 | #16949 `TYPE <- (ERECTED<=11, LENGTH<=20, LOCATION<=7) [RHS<=6]` | #16797, #16920, #16986, #17086, #17231, #17271, #17272, #17273, #17277, #17279, #17342, #17344, #17478, #17479 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16798 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=0, RIVER<=11) [RHS<=6]` | #16840, #16907, #17007, #17212, #17258, #17374, #17454 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #17207 `TYPE <- (LENGTH<=0, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #16799, #16875, #16942, #16967, #17044, #17067, #17128, #17189, #17236, #17263, #17318, #17397, #17461 | condizione ridondante × 13 |
| RHS=TYPE, soglia 6 | #16800 `TYPE <- (LANES<=1.5, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #16861, #17053, #17188, #17531 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #17228 `TYPE <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=2) [RHS<=6]` | #16803, #17470 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #16898 `TYPE <- (ID<=1, LENGTH<=110, LOCATION<=3, MATERIAL<=4) [RHS<=6]` | #16807, #16938, #16969, #17152, #17186, #17205, #17206, #17317, #17411, #17412, #17498 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17006 `TYPE <- (CLEAR-G<=15, ID<=1, LENGTH<=110, LOCATION<=3) [RHS<=6]` | #16808, #16851, #16852, #17064, #17065, #17116, #17153, #17200, #17208, #17221, #17336, #17337, #17380, #17381, #17398, #17497 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16809 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #16871 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17145 `TYPE <- (ERECTED<=1, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #16810, #16813, #16965, #17301, #17302, #17306, #17404 | condizione ridondante × 7 |
| RHS=TYPE, soglia 6 | #16811 `TYPE <- (ERECTED<=15, LENGTH<=20, PURPOSE<=6, RIVER<=11) [RHS<=6]` | #16834, #16843, #16862, #16863, #16864, #16866, #16917, #16940, #16972, #16976, #16977, #16981, #17028, #17030, #17076, #17096, #17098, #17099, #17115, #17170, #17171, #17175, #17187, #17195, #17246, #17340, #17341, #17390, #17394, #17445 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 6 | #17237 `TYPE <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=6]` | #16812, #16839, #16962, #17140, #17190, #17239, #17281, #17348 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #16815 `TYPE <- (LANES<=1.5, LENGTH<=110, LOCATION<=2, MATERIAL<=4, PURPOSE<=6) [RHS<=6]` | #16877, #16961, #17324, #17507 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #16925 `TYPE <- (LANES<=1.5, LENGTH<=110, LOCATION<=4, MATERIAL<=2, REL-L<=1) [RHS<=6]` | #16817, #16818, #16823, #16824, #17241, #17303 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=TYPE, soglia 6 | #16903 `TYPE <- (ID<=1, LENGTH<=0, MATERIAL<=2) [RHS<=6]` | #16821, #16827, #16828, #16830, #16833, #16897, #16909, #16913, #16963, #17000, #17004, #17041, #17046, #17048, #17049, #17050, #17069, #17124, #17127, #17147, #17162, #17167, #17182, #17203, #17210, #17250, #17251, #17260, #17293, #17339, #17358, #17436, #17463, #17486, #17487, #17505, #17512, #17539 | condizione ridondante × 37; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17384 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=2, SPAN<=5) [RHS<=6]` | #16822, #17035, #17123, #17456 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #17481 `TYPE <- (LANES<=1.5, LENGTH<=70, LOCATION<=4, MATERIAL<=4, T-OR-D<=15) [RHS<=6]` | #16825, #16926, #16958, #17001, #17037, #17220, #17311, #17529 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #16826 `TYPE <- (LANES<=0.9, LENGTH<=100, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=6]` | #16927, #17083, #17141, #17253, #17254, #17255, #17269, #17319, #17356, #17382, #17462, #17530 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #16832 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LANES<=1.5, LOCATION<=0, SPAN<=15) [RHS<=6]` | #16953, #17366, #17496 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17158 `TYPE <- (ERECTED<=7, LENGTH<=20, REL-L<=0) [RHS<=6]` | #16835, #16844, #16847, #16944, #16984, #16987, #17087, #17110, #17137, #17177, #17278, #17325, #17330, #17360, #17370, #17373, #17393, #17429, #17433, #17440, #17444, #17480, #17503 | condizione ridondante × 23 |
| RHS=TYPE, soglia 6 | #17229 `TYPE <- (CLEAR-G<=15, LENGTH<=20, LOCATION<=3) [RHS<=6]` | #16836, #17026, #17313, #17469, #17534 | condizione ridondante × 5 |
| RHS=TYPE, soglia 6 | #16837 `TYPE <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=3, REL-L<=0) [RHS<=6]` | #16841, #16945, #17101, #17102, #17120, #17216, #17345, #17346, #17379, #17402, #17403, #17455, #17484 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #16995 `TYPE <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=6]` | #16842, #16878, #16881, #16886, #17008, #17333 | condizione ridondante × 6 |
| RHS=TYPE, soglia 6 | #16921 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=0, LOCATION<=15) [RHS<=6]` | #16846, #16887, #16943, #16978, #17176, #17217, #17372, #17432 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16872 `TYPE <- (LENGTH<=0, LOCATION<=0) [RHS<=6]` | #16856, #16857, #17014, #17031, #17090, #17338, #17538 | condizione ridondante × 7 |
| RHS=TYPE, soglia 6 | #16858 `TYPE <- (CLEAR-G<=15, LENGTH<=90, LOCATION<=1, MATERIAL<=4, REL-L<=1) [RHS<=6]` | #16924, #17032, #17365 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #16859 `TYPE <- (ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=6, T-OR-D<=15) [RHS<=6]` | #16902, #17211, #17294, #17355 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 6 | #16860 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #16959, #17062, #17125, #17197 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #16874 `TYPE <- (CLEAR-G<=15, LENGTH<=20, LOCATION<=8, PURPOSE<=6) [RHS<=6]` | #17107, #17295, #17296, #17314, #17320, #17321, #17464, #17465 | condizione ridondante × 8 |
| RHS=TYPE, soglia 6 | #17214 `TYPE <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=140, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=6]` | #16876, #17045 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #17018 `TYPE <- (LENGTH<=60, LOCATION<=2, MATERIAL<=4) [RHS<=6]` | #16880, #17297 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #17385 `TYPE <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=0, SPAN<=5) [RHS<=6]` | #16884 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17375 `TYPE <- (ERECTED<=7, ID<=1, LENGTH<=100, REL-L<=1, RIVER<=13, SPAN<=5) [RHS<=6]` | #16893 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17019 `TYPE <- (LENGTH<=20, LOCATION<=3, MATERIAL<=4) [RHS<=6]` | #16894, #17332 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #16895 `TYPE <- (ID<=1, LENGTH<=70, LOCATION<=4, MATERIAL<=4) [RHS<=6]` | #16937, #16966, #17003, #17117, #17185, #17316 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #16899 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LANES<=1.5, LENGTH<=60, LOCATION<=15, REL-L<=1) [RHS<=6]` | #16951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17122 `TYPE <- (CLEAR-G<=15, ERECTED<=6, LOCATION<=0) [RHS<=6]` | #16918, #16952, #17059, #17471, #17472, #17473, #17482, #17493 | condizione ridondante × 8 |
| RHS=TYPE, soglia 6 | #16946 `TYPE <- (ERECTED<=15, LENGTH<=80, LOCATION<=2) [RHS<=6]` | #16919, #16948, #16983, #16985, #17056, #17058, #17085, #17111, #17129, #17178, #17424, #17441, #17492 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16922 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=110, LOCATION<=2) [RHS<=6]` | #16955, #17057, #17094, #17386, #17475, #17494 | condizione ridondante × 6 |
| RHS=TYPE, soglia 6 | #16923 `TYPE <- (CLEAR-G<=15, ERECTED<=8, LENGTH<=150, LOCATION<=1) [RHS<=6]` | #17474, #17495 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #16936 `TYPE <- (ID<=1, LOCATION<=1, REL-L<=0, SPAN<=5) [RHS<=6]` | #17051 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16947 `TYPE <- (ERECTED<=11, LENGTH<=10, LOCATION<=15) [RHS<=6]` | #16980, #16988, #17042, #17088, #17132, #17267, #17288, #17502, #17504, #17518, #17520 | condizione ridondante × 11 |
| RHS=TYPE, soglia 6 | #16970 `TYPE <- (ERECTED<=7, ID<=1, LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=13, SPAN<=5) [RHS<=6]` | #17073, #17223, #17354 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #16996 `TYPE <- (LENGTH<=70, LOCATION<=1, REL-L<=0) [RHS<=6]` | #16993, #17364, #17453 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #17002 `TYPE <- (ERECTED<=0, PURPOSE<=6, REL-L<=0, T-OR-D<=15) [RHS<=6]` | #17265, #17383, #17400 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17451 `TYPE <- (LANES<=1.5, LENGTH<=20, LOCATION<=15, REL-L<=0) [RHS<=6]` | #17009, #17334, #17335, #17351 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #17248 `TYPE <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LANES<=1.5, LENGTH<=140, RIVER<=11) [RHS<=6]` | #17010, #17349, #17524 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17275 `TYPE <- (ERECTED<=15, LENGTH<=150, LOCATION<=1, REL-L<=0) [RHS<=6]` | #17017, #17408 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17020 `TYPE <- (LENGTH<=70, LOCATION<=1, MATERIAL<=4) [RHS<=6]` | #17100, #17417 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #17052 `TYPE <- (LANES<=1.5, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #17119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17054 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=40, LOCATION<=15, T-OR-D<=15) [RHS<=6]` | #17060, #17092, #17093, #17112, #17149, #17154, #17392, #17439 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #17075 `TYPE <- (ERECTED<=15, LANES<=1.5, LENGTH<=80, RIVER<=1, T-OR-D<=15) [RHS<=6]` | #17055, #17109, #17134, #17150, #17191, #17218, #17391, #17430, #17434, #17442 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=TYPE, soglia 6 | #17061 `TYPE <- (CLEAR-G<=15, ERECTED<=6, LENGTH<=60, LOCATION<=15, T-OR-D<=15) [RHS<=6]` | #17219 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17106 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=110, LOCATION<=2, PURPOSE<=6) [RHS<=6]` | #17468 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17143 `TYPE <- (LANES<=1.5, LENGTH<=70, MATERIAL<=4, RIVER<=1, T-OR-D<=15) [RHS<=6]` | #17196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17485 `TYPE <- (LANES<=1.5, LENGTH<=20, MATERIAL<=4, RIVER<=11) [RHS<=6]` | #17144 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17179 `TYPE <- (CLEAR-G<=15, ERECTED<=0, LANES<=1.5, RIVER<=11, T-OR-D<=15) [RHS<=6]` | #17523 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17202 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=140, LOCATION<=6, SPAN<=5, T-OR-D<=15) [RHS<=6]` | #17262, #17283, #17285, #17423, #17511 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #17225 `TYPE <- (CLEAR-G<=15, LENGTH<=100, LOCATION<=3, MATERIAL<=4, PURPOSE<=6, T-OR-D<=15) [RHS<=6]` | #17282, #17532 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #17226 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=4, PURPOSE<=6, T-OR-D<=15) [RHS<=6]` | #17240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17533 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, LOCATION<=2) [RHS<=6]` | #17227, #17457 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #17230 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=1) [RHS<=6]` | #17268, #17371 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #17256 `TYPE <- (ERECTED<=0, ID<=1, PURPOSE<=6, RIVER<=11) [RHS<=6]` | #17312, #17416 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17257 `TYPE <- (ID<=1, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #17476, #17540 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17300 `TYPE <- (CLEAR-G<=15, LENGTH<=100, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #17450 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17307 `TYPE <- (CLEAR-G<=15, LENGTH<=110, LOCATION<=1, MATERIAL<=4, PURPOSE<=7, REL-L<=1) [RHS<=6]` | #17308, #17352 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #17367 `TYPE <- (ERECTED<=15, ID<=1, LANES<=1.5, LENGTH<=60, REL-L<=1, SPAN<=5) [RHS<=6]` | #17310 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #17743 `TYPE <- (LANES<=1.5, LENGTH<=140, LOCATION<=4, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=5]` | #17542, #17543, #17550, #17699, #17744, #17767, #17768 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #17544 `TYPE <- (ID<=1, LANES<=1.5, LOCATION<=0, MATERIAL<=2) [RHS<=5]` | #17561, #17586, #17593, #17599, #17601, #17602, #17671, #17683, #17712, #17792 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #17545 `TYPE <- (ID<=1, LANES<=1.5, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #17584, #17675, #17710, #17758, #17759, #17760, #17771, #17778, #17779, #17793 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 5 | #17546 `TYPE <- (ERECTED<=6, ID<=1, LANES<=1.5, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #17548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #17547 `TYPE <- (CLEAR-G<=15, ERECTED<=0, LANES<=1.5, LOCATION<=7, T-OR-D<=15) [RHS<=5]` | #17686, #17714, #17753, #17814 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #17640 `TYPE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=80, LOCATION<=4, REL-L<=1) [RHS<=5]` | #17549, #17572, #17612, #17626, #17725, #17800 | condizione ridondante × 6 |
| RHS=TYPE, soglia 5 | #17551 `TYPE <- (ERECTED<=15, LENGTH<=70, LOCATION<=6, PURPOSE<=6, REL-L<=1) [RHS<=5]` | #17808 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #17553 `TYPE <- (ERECTED<=15, LENGTH<=110, LOCATION<=3, PURPOSE<=6, REL-L<=1) [RHS<=5]` | #17621, #17638, #17672, #17693, #17741, #17812 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=TYPE, soglia 5 | #17557 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1) [RHS<=5]` | #17556, #17563, #17564, #17565, #17585, #17595, #17659, #17694, #17706, #17726, #17730, #17733, #17734, #17735, #17736, #17745, #17786, #17787, #17788 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=TYPE, soglia 5 | #17658 `TYPE <- (CLEAR-G<=15, LENGTH<=120, LOCATION<=0, MATERIAL<=2) [RHS<=5]` | #17558, #17666, #17674, #17692, #17701, #17756, #17805 | condizione ridondante × 7 |
| RHS=TYPE, soglia 5 | #17818 `TYPE <- (LANES<=1.5, LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1, T-OR-D<=15) [RHS<=5]` | #17559, #17560, #17603, #17623 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=TYPE, soglia 5 | #17566 `TYPE <- (ID<=1, LENGTH<=150, LOCATION<=2, MATERIAL<=2, PURPOSE<=6) [RHS<=5]` | #17567, #17568, #17570, #17571, #17581, #17590, #17594, #17614, #17615, #17676, #17685, #17698, #17755, #17765, #17773, #17785, #17809, #17819, #17821 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 9 |
| RHS=TYPE, soglia 5 | #17728 `TYPE <- (LENGTH<=70, LOCATION<=4, PURPOSE<=6, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=5]` | #17573, #17574, #17622, #17629, #17729, #17731, #17732, #17750, #17751, #17816 | condizione ridondante × 10 |
| RHS=TYPE, soglia 5 | #17591 `TYPE <- (LANES<=1.5, LENGTH<=70, LOCATION<=1, MATERIAL<=2) [RHS<=5]` | #17576, #17605, #17616, #17631, #17633, #17669, #17682, #17696, #17697, #17715, #17784 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 5 | #17600 `TYPE <- (LANES<=0.9, LENGTH<=80, LOCATION<=4, MATERIAL<=4, REL-L<=1) [RHS<=5]` | #17577, #17578, #17579, #17580, #17608, #17609, #17649, #17657, #17680, #17713, #17739, #17747, #17754, #17766, #17774, #17794, #17801, #17817 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=TYPE, soglia 5 | #17769 `TYPE <- (CLEAR-G<=15, ID<=1, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=15) [RHS<=5]` | #17587, #17650, #17681, #17807 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #17592 `TYPE <- (ID<=1, LENGTH<=110, LOCATION<=2, MATERIAL<=2) [RHS<=5]` | #17772 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #17598 `TYPE <- (LANES<=1.5, LENGTH<=90, LOCATION<=4, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #17709 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #17645 `TYPE <- (CLEAR-G<=15, ERECTED<=2, LENGTH<=150, LOCATION<=3, T-OR-D<=15) [RHS<=5]` | #17607, #17803 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #17627 `TYPE <- (ERECTED<=11, LENGTH<=70, LOCATION<=4, PURPOSE<=7, REL-L<=1, RIVER<=9) [RHS<=5]` | #17717 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #17646 `TYPE <- (ERECTED<=0, LOCATION<=15, PURPOSE<=6, REL-L<=0, T-OR-D<=15) [RHS<=5]` | #17630, #17642, #17704 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #17757 `TYPE <- (CLEAR-G<=15, LENGTH<=140, LOCATION<=0, SPAN<=5) [RHS<=5]` | #17634 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #17641 `TYPE <- (ERECTED<=15, ID<=1, LOCATION<=1, MATERIAL<=2, PURPOSE<=5, REL-L<=1) [RHS<=5]` | #17749, #17798, #17799 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 5 | #17651 `TYPE <- (CLEAR-G<=15, LENGTH<=40, LOCATION<=11, PURPOSE<=6, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=5]` | #17652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #17775 `TYPE <- (ERECTED<=15, LANES<=0.9, LENGTH<=150, LOCATION<=1, SPAN<=5) [RHS<=5]` | #17806 | condizione ridondante × 1 |
| RHS=TYPE, soglia 4 | #17822 `TYPE <- (ERECTED<=15, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #17823 | condizione ridondante × 1 |
| RHS=TYPE, soglia 4 | #17833 `TYPE <- (ID<=1, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #17824, #17825, #17828, #17829, #17830, #17831, #17832, #17834 | condizione ridondante × 8 |
| RHS=TYPE, soglia 4 | #17826 `TYPE <- (LANES<=1.5, LENGTH<=0, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #17827, #17835 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #18081 `TYPE <- (ERECTED<=15, LENGTH<=80, LOCATION<=0) [RHS<=0]` | #17837, #17839, #17840, #17851, #17855, #17870, #17878, #17889, #17895, #17901, #17910, #17917, #17947, #17977, #17993, #18008, #18021, #18035, #18066, #18067, #18070, #18072, #18086, #18111, #18129, #18137, #18138, #18139, #18140, #18141, #18152, #18153, #18161, #18177, #18187, #18190, #18245, #18252, #18300, #18324, #18326, #18328, #18349, #18383, #18388, #18392, #18394, #18396, #18397, #18411, #18436, #18450, #18468, #18473, #18475, #18484, #18518, #18539, #18552, #18556, #18559, #18562, #18579, #18588, #18638, #18642, #18644, #18724, #18725, #18743, #18746, #18753, #18754, #18768, #18781, #18782, #18790, #18798, #18800 | condizione ridondante × 79 |
| RHS=TYPE, soglia 0 | #17846 `TYPE <- (ID<=1, LANES<=0.9, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #17852, #17857, #17877, #17879, #17894, #17896, #17908, #17911, #17919, #17928, #17930, #17937, #17939, #17954, #17974, #18036, #18044, #18207, #18210, #18226, #18251, #18279, #18307, #18325, #18327, #18334, #18338, #18340, #18369, #18381, #18382, #18390, #18393, #18395, #18410, #18417, #18449, #18454, #18470, #18474, #18493, #18527, #18545, #18553, #18557, #18560, #18574, #18583, #18589, #18639, #18643, #18665, #18671, #18672, #18708, #18710, #18720, #18737, #18752, #18769, #18771, #18789, #18807, #18836, #18838 | condizione ridondante × 53; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=TYPE, soglia 0 | #17867 `TYPE <- (LANES<=1.5, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #17848, #17861, #17926, #17927, #17976, #18013, #18028, #18048, #18050, #18302, #18305, #18347, #18398, #18530, #18593, #18611, #18733, #18763 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #17849 `TYPE <- (ERECTED<=13, ID<=1, LANES<=1.5, LOCATION<=1, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #17854, #17923, #17951, #18457, #18783 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #17969 `TYPE <- (LANES<=0.9, LENGTH<=20, LOCATION<=6, REL-L<=0, T-OR-D<=15) [RHS<=0]` | #17853, #17905, #17936, #17952, #18046, #18051, #18133, #18149, #18237, #18260, #18281, #18304, #18312, #18359, #18448, #18462, #18522, #18591, #18607, #18624, #18627, #18631, #18675, #18728, #18748, #18774, #18818, #18822 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=TYPE, soglia 0 | #17856 `TYPE <- (ID<=1, LANES<=1.5, LENGTH<=150, LOCATION<=0) [RHS<=0]` | #17897, #17925, #17940, #17988, #18068, #18093, #18259, #18275, #18335, #18404, #18571 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #17863 `TYPE <- (ERECTED<=15, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #17859, #17873, #17884, #17885, #17887, #17902, #17912, #17913, #17915, #17922, #17957, #17986, #17994, #18003, #18004, #18005, #18073, #18109, #18115, #18155, #18159, #18165, #18166, #18170, #18189, #18194, #18196, #18200, #18202, #18203, #18254, #18266, #18267, #18269, #18271, #18293, #18294, #18308, #18315, #18316, #18318, #18348, #18366, #18371, #18372, #18374, #18375, #18379, #18413, #18415, #18487, #18489, #18506, #18533, #18543, #18575, #18578, #18636, #18690, #18696, #18742, #18841, #18843 | condizione ridondante × 59; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 0 | #17975 `TYPE <- (LENGTH<=20, LOCATION<=6, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #17860, #17900, #17906, #17941, #17953, #18049, #18052, #18089, #18090, #18236, #18303, #18306, #18331, #18360, #18461, #18520, #18534, #18592, #18606, #18612, #18629, #18655, #18683, #18684, #18727, #18735, #18749, #18770, #18778, #18799, #18803, #18819, #18820, #18821 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #18014 `TYPE <- (ID<=1, LENGTH<=60, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #17866, #17982, #17983, #17984, #18018, #18332, #18504, #18652, #18667, #18669, #18681, #18744, #18745, #18747, #18776, #18802 | condizione ridondante × 16 |
| RHS=TYPE, soglia 0 | #18330 `TYPE <- (ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #17869, #17921, #18091, #18102, #18168, #18175, #18176, #18219, #18384, #18430, #18540, #18585, #18658, #18721, #18722 | condizione ridondante × 15 |
| RHS=TYPE, soglia 0 | #18083 `TYPE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=0, REL-L<=1, RIVER<=11) [RHS<=0]` | #17871, #17872, #17918, #17942, #17943, #18006, #18142, #18146, #18147, #18205, #18239, #18241, #18425, #18445, #18750, #18761 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #17948 `TYPE <- (ERECTED<=13, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #17880, #17892, #17893, #18016, #18088, #18131, #18154, #18156, #18157, #18162, #18163, #18167, #18270, #18272, #18323, #18370, #18376, #18377, #18378, #18416 | condizione ridondante × 20 |
| RHS=TYPE, soglia 0 | #18045 `TYPE <- (LANES<=1.5, LENGTH<=70, LOCATION<=3, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #17898, #17907, #18145, #18447 | condizione ridondante × 4 |
| RHS=TYPE, soglia 0 | #17945 `TYPE <- (CLEAR-G<=15, ERECTED<=6, LANES<=1.5, LOCATION<=0) [RHS<=0]` | #18055, #18057, #18232, #18764, #18772, #18784, #18835 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #17961 `TYPE <- (ERECTED<=15, LENGTH<=20, MATERIAL<=2, REL-L<=1, RIVER<=11) [RHS<=0]` | #18002, #18385, #18414, #18419, #18458, #18488, #18532, #18542, #18554, #18573, #18577, #18580, #18608, #18610, #18622, #18637, #18697, #18703, #18715, #18717, #18823, #18840 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=TYPE, soglia 0 | #18403 `TYPE <- (CLEAR-G<=15, ID<=2, LANES<=0.9, LENGTH<=70, LOCATION<=4, REL-L<=1) [RHS<=0]` | #17965, #18022, #18301 | condizione ridondante × 3 |
| RHS=TYPE, soglia 0 | #18357 `TYPE <- (ID<=2, LANES<=1.5, LENGTH<=80, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #17978, #17979, #17980, #18084, #18437, #18459, #18478, #18479, #18558, #18561, #18614, #18666, #18726 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #17992 `TYPE <- (LANES<=1.5, LENGTH<=150, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #18707, #18794 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #18834 `TYPE <- (ID<=1, LENGTH<=120, LOCATION<=0) [RHS<=0]` | #17997, #18015, #18020, #18092, #18100, #18150, #18193, #18299, #18336, #18406, #18426, #18519, #18541, #18734 | condizione ridondante × 14 |
| RHS=TYPE, soglia 0 | #18135 `TYPE <- (LENGTH<=70, LOCATION<=0, REL-L<=0) [RHS<=0]` | #18007, #18075, #18085, #18094, #18113, #18136, #18148, #18174, #18180, #18262, #18274, #18280, #18311, #18313, #18333, #18358, #18409, #18412, #18460, #18521, #18597, #18736, #18779 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #18204 `TYPE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=70, LOCATION<=3, REL-L<=1) [RHS<=0]` | #18009, #18106, #18143, #18206, #18240, #18367, #18505, #18664, #18751, #18762 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #18011 `TYPE <- (CLEAR-G<=15, ERECTED<=6, ID<=1, LENGTH<=120, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=0]` | #18480, #18524 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #18019 `TYPE <- (ID<=1, LENGTH<=110, LOCATION<=3, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #18032, #18034, #18653, #18668, #18801 | condizione ridondante × 5 |
| RHS=TYPE, soglia 0 | #18033 `TYPE <- (ID<=2, LANES<=1.5, LENGTH<=70, LOCATION<=4, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #18023, #18428, #18455 | condizione ridondante × 3 |
| RHS=TYPE, soglia 0 | #18029 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=0, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #18105, #18544 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #18603 `TYPE <- (LENGTH<=0, LOCATION<=0, SPAN<=5) [RHS<=0]` | #18039, #18047, #18546, #18615, #18618, #18619, #18620, #18621, #18626, #18630, #18632, #18645, #18646, #18647, #18648, #18660, #18661, #18670, #18674, #18688, #18695, #18700, #18718, #18723, #18729, #18773, #18777, #18839 | condizione ridondante × 28 |
| RHS=TYPE, soglia 0 | #18264 `TYPE <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=60, REL-L<=1) [RHS<=0]` | #18040 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #18056 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=150, LOCATION<=0) [RHS<=0]` | #18221, #18656, #18679 | condizione ridondante × 3 |
| RHS=TYPE, soglia 0 | #18485 `TYPE <- (ERECTED<=0, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #18218, #18291, #18418, #18434, #18441, #18442, #18443, #18444, #18528, #18538, #18550, #18551, #18605, #18759, #18760 | condizione ridondante × 15 |
| RHS=TYPE, soglia 0 | #18337 `TYPE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=10, LOCATION<=2, SPAN<=5) [RHS<=0]` | #18529, #18730, #18731 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #18633 `TYPE <- (CLEAR-G<=15, LENGTH<=130, LOCATION<=0, SPAN<=5) [RHS<=0]` | #18431, #18732 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #18481 `TYPE <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=1, RIVER<=13, SPAN<=5) [RHS<=0]` | #18525 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #18738 `TYPE <- (ERECTED<=15, LANES<=1.5, LENGTH<=100, PURPOSE<=7, REL-L<=1, RIVER<=1) [RHS<=0]` | #18628 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=TYPE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 16211 | `TYPE <- (LANES<=1.5) [RHS<=8]` | 249 |
| 16218 | `TYPE <- (SPAN<=15) [RHS<=8]` | 486 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 42.57%; il minimo è 42.57%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18844 a 14198 regole riduce il termine quadratico di circa **1.8 volte** ((18844/14198)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 13128 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_56_3/soglia_15/rfd_potate_bridges_56_3_soglia_15.csv`
