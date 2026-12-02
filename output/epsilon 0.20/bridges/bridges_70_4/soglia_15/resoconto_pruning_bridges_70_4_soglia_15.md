# Potatura semantica delle RFD — bridges_70_4, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_bridges.csv`
- Dataset: `bridges_70_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18844 |
| RFD dopo il pruning | 14490 |
| RFD rimosse | 4354 |
| Riduzione | 23.1% |
| Gruppi (RHS, soglia RHS) | 61 |
| Cluster totali | 14490 |
| Cluster con più di una RFD | 750 |
| Cluster da una sola RFD | 13740 |
| RFD con donor set vuoto (non fuse) | 13448 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.69x |

## Lettura del risultato

La riduzione è 23.1% (4354 regole su 18844). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 750 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 4 regole; rappresentante scelta: #6799 `PURPOSE <- (ERECTED<=14, LOCATION<=15, MATERIAL<=2, SPAN<=15) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6703 | `PURPOSE <- (CLEAR-G<=15, ERECTED<=14, LOCATION<=15, MATERIAL<=2, SPAN<=15) [RHS<=7]` | 5 | 25 | 0.1739 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 6799 | `PURPOSE <- (ERECTED<=14, LOCATION<=15, MATERIAL<=2, SPAN<=15) [RHS<=7]` | 4 | 26 | 0.1667 | 0.0000 | **rappresentante** |

La regola #6703 ha 5 attributi LHS contro 4 di #6799, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=CLEAR-G, soglia RHS=0. Cluster di 23 regole; rappresentante scelta: #10552 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 10552 | `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | 4 | 8 | 0.7222 | 0.0000 | **rappresentante** |
| 10802 | `CLEAR-G <- (LENGTH<=50, LOCATION<=15, MATERIAL<=2, REL-L<=0) [RHS<=0]` | 4 | 6 | 2.1667 | 0.1667 | sbilanciata (somma distanze 2.1667 contro 0.7222) |
| 11069 | `CLEAR-G <- (LENGTH<=70, LOCATION<=15, REL-L<=0, TYPE<=4) [RHS<=0]` | 4 | 9 | 1.8889 | 0.1111 | sbilanciata (somma distanze 1.8889 contro 0.7222) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #10552 ha la somma di distanze minima (0.7222). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #10802 (2.1667). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 15 | #3405 `LOCATION <- (ERECTED<=5, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=15]` | #3432 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3407 `LOCATION <- (ERECTED<=7, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=6) [RHS<=15]` | #3408, #3409, #3455, #3473 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3502 `LOCATION <- (ERECTED<=8, LANES<=1.5, MATERIAL<=2, RIVER<=1) [RHS<=15]` | #3414, #3415, #3498 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 15 | #3504 `LOCATION <- (ID<=1, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=15]` | #3417 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3477 `LOCATION <- (LANES<=1.5, LENGTH<=110, PURPOSE<=6, RIVER<=1) [RHS<=15]` | #3419, #3420, #3512 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 15 | #3421 `LOCATION <- (ERECTED<=7, LANES<=1.5, RIVER<=1) [RHS<=15]` | #3513 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3424 `LOCATION <- (ERECTED<=2, ID<=2, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=15]` | #3431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3487 `LOCATION <- (ERECTED<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=15]` | #3425 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 15 | #3427 `LOCATION <- (ID<=1, LANES<=1.5, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=15) [RHS<=15]` | #3497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 15 | #3461 `LOCATION <- (ERECTED<=15, ID<=1, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=15]` | #3448, #3462, #3463, #3465, #3493, #3503 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 15 | #3496 `LOCATION <- (ERECTED<=15, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=1, TYPE<=5) [RHS<=15]` | #3485 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3551 `LOCATION <- (ERECTED<=8, LANES<=1.5, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=14]` | #3556 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3573 `LOCATION <- (ID<=1, LANES<=1.5, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=14]` | #3553, #3587, #3589, #3590, #3596 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 14 | #3586 `LOCATION <- (ERECTED<=9, LANES<=1.5, MATERIAL<=2, RIVER<=1, TYPE<=7) [RHS<=14]` | #3557 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3558 `LOCATION <- (ERECTED<=15, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=14]` | #3568 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3567 `LOCATION <- (ERECTED<=7, LENGTH<=110, REL-L<=1, RIVER<=1) [RHS<=14]` | #3562 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 14 | #3591 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=1.5, RIVER<=1, TYPE<=5) [RHS<=14]` | #3601 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 14 | #3594 `LOCATION <- (ERECTED<=9, LANES<=1.5, RIVER<=1, TYPE<=5) [RHS<=14]` | #3593, #3607 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3667 `LOCATION <- (ERECTED<=5, LANES<=1.5, RIVER<=1, TYPE<=7) [RHS<=13]` | #3610, #3731, #3734 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 13 | #3612 `LOCATION <- (ERECTED<=8, LANES<=1.5, REL-L<=0, RIVER<=1, TYPE<=5) [RHS<=13]` | #3613, #3643, #3652 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3615 `LOCATION <- (ERECTED<=2, LANES<=1.5, RIVER<=1) [RHS<=13]` | #3685 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 13 | #3623 `LOCATION <- (ERECTED<=12, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=13]` | #3624, #3634, #3704, #3718, #3719 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3723 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=0.9, RIVER<=1, TYPE<=5) [RHS<=13]` | #3633, #3637, #3724 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3638 `LOCATION <- (ERECTED<=7, ID<=1, LANES<=1.5, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=13]` | #3679, #3680 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3639 `LOCATION <- (ERECTED<=15, ID<=1, LANES<=0.9, MATERIAL<=2, RIVER<=1, TYPE<=7) [RHS<=13]` | #3687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 13 | #3732 `LOCATION <- (ERECTED<=15, LANES<=1.5, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=13]` | #3656, #3712 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3686 `LOCATION <- (CLEAR-G<=15, ERECTED<=12, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=13]` | #3657, #3720 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 13 | #3699 `LOCATION <- (ERECTED<=7, ID<=1, LANES<=1.5, RIVER<=1, T-OR-D<=15, TYPE<=7) [RHS<=13]` | #3705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3920 `LOCATION <- (ERECTED<=5, LANES<=1.5, RIVER<=1, SPAN<=5) [RHS<=12]` | #3739, #4055 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #3838 `LOCATION <- (LANES<=1.5, LENGTH<=110, PURPOSE<=6, RIVER<=1, T-OR-D<=15) [RHS<=12]` | #3755, #3826, #3836, #3839, #3867, #3904, #3907, #3978, #4021 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #3971 `LOCATION <- (ERECTED<=7, LENGTH<=100, REL-L<=1, RIVER<=1) [RHS<=12]` | #3782, #3783, #3923, #4019 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #4059 `LOCATION <- (ERECTED<=2, LANES<=1.5, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=12]` | #3786, #4056 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #3922 `LOCATION <- (ERECTED<=6, LANES<=1.5, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #3790, #3837, #3972 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #3791 `LOCATION <- (ERECTED<=2, LANES<=1.5, PURPOSE<=6, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=12]` | #3942, #4051 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #4017 `LOCATION <- (ERECTED<=12, LANES<=1.5, LENGTH<=150, RIVER<=1) [RHS<=12]` | #3859, #4018 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #3863 `LOCATION <- (ERECTED<=1, LANES<=1.5, RIVER<=1, TYPE<=4) [RHS<=12]` | #3921, #3970 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 11 | #4085 `LOCATION <- (ERECTED<=6, ID<=1, LANES<=1.5, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=11]` | #4074, #4087, #4119, #4120, #4156, #4183 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4083 `LOCATION <- (ERECTED<=1, ID<=1, LANES<=1.5, REL-L<=15, RIVER<=1) [RHS<=11]` | #4095, #4140, #4195 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4106 `LOCATION <- (ERECTED<=2, ID<=1, LANES<=1.5, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=11]` | #4151, #4191, #4198 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 11 | #4113 `LOCATION <- (ERECTED<=1, LANES<=1.5, REL-L<=1, RIVER<=1) [RHS<=11]` | #4175 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4116 `LOCATION <- (ERECTED<=4, LENGTH<=150, REL-L<=1, RIVER<=1) [RHS<=11]` | #4117, #4122 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #4131 `LOCATION <- (ERECTED<=5, LANES<=1.5, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=11]` | #4138, #4192 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #4132 `LOCATION <- (ERECTED<=6, LANES<=1.5, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=11]` | #4134, #4150, #4152 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 11 | #4196 `LOCATION <- (ERECTED<=7, LANES<=1.5, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=11]` | #4155, #4161, #4164, #4186, #4197 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #4194 `LOCATION <- (ERECTED<=6, ID<=1, LANES<=1.5, RIVER<=1, SPAN<=5) [RHS<=11]` | #4199 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #4209 `LOCATION <- (CLEAR-G<=15, ERECTED<=4, MATERIAL<=4, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=10]` | #4254 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #4249 `LOCATION <- (CLEAR-G<=15, ERECTED<=5, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=10]` | #4223 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #4258 `LOCATION <- (ID<=2, LANES<=1.5, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=10]` | #4263 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4431 `LOCATION <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=110, REL-L<=0, RIVER<=1, T-OR-D<=15) [RHS<=7]` | #4485, #4571, #4795 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 7 | #4447 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #4453, #4459, #4500, #4627, #4661, #4690, #4778 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #4478 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=110, RIVER<=1) [RHS<=7]` | #4451, #4596, #4744 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 6 | #4831 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=6]` | #4987 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #5141 `LOCATION <- (CLEAR-G<=15, ID<=2, LANES<=1.5, LENGTH<=110, REL-L<=0, RIVER<=1, SPAN<=5, T-OR-D<=15) [RHS<=6]` | #5192 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #5258 `LOCATION <- (ID<=1, LANES<=1.5, LENGTH<=110, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=6]` | #5281, #5282 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 4 | #5471 `LOCATION <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=120, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=4]` | #5472, #5569, #5669 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=ERECTED, soglia 15 | #6465 `ERECTED <- (ID<=1, LANES<=0.9, LOCATION<=3, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=15]` | #6466, #6492, #6520, #6604, #6667, #6678, #6679 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 8 | #6686 `PURPOSE <- (SPAN<=15) [RHS<=8]` | #6681, #6682, #6683, #6687, #6688, #6690, #6691 | sbilanciata × 7 |
| RHS=PURPOSE, soglia 7 | #6693 `PURPOSE <- (ERECTED<=6, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=7]` | #6867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6719 `PURPOSE <- (ERECTED<=3, LENGTH<=80, RIVER<=11) [RHS<=7]` | #6694, #6792 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6751 `PURPOSE <- (LENGTH<=20, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #6695, #6709, #6803, #6821, #6830, #6886 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6696 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #6740 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6738 `PURPOSE <- (ERECTED<=14, LENGTH<=150, TYPE<=3) [RHS<=7]` | #6699, #6814, #6882, #6883 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #6713 `PURPOSE <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=7]` | #6702, #6714, #6737, #6745, #6752, #6753, #6793, #6800, #6815, #6823, #6824, #6829, #6884, #6893, #6897, #6898 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 7 | #6799 `PURPOSE <- (ERECTED<=14, LOCATION<=15, MATERIAL<=2, SPAN<=15) [RHS<=7]` | #6703, #6764, #6765 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6704 `PURPOSE <- (CLEAR-G<=15, ERECTED<=3, RIVER<=11, T-OR-D<=15) [RHS<=7]` | #6749, #6836 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6902 `PURPOSE <- (ERECTED<=6, LOCATION<=15, SPAN<=3) [RHS<=7]` | #6705, #6816, #6840, #6900 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #6901 `PURPOSE <- (ERECTED<=4, LOCATION<=13, SPAN<=5) [RHS<=7]` | #6707, #6760, #6774, #6845, #6864, #6903 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6708 `PURPOSE <- (ERECTED<=15, MATERIAL<=2, REL-L<=1, RIVER<=11, SPAN<=15) [RHS<=7]` | #6795 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6710 `PURPOSE <- (ERECTED<=3, LENGTH<=150, SPAN<=5) [RHS<=7]` | #6736, #6768, #6769, #6877 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6924 `PURPOSE <- (ERECTED<=6, LENGTH<=0) [RHS<=7]` | #6711, #6743, #6889 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6712 `PURPOSE <- (ERECTED<=6, LENGTH<=150, SPAN<=3) [RHS<=7]` | #6742, #6808, #6865, #6912 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #6771 `PURPOSE <- (ERECTED<=14, MATERIAL<=2, RIVER<=11, SPAN<=15) [RHS<=7]` | #6715, #6895 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6747 `PURPOSE <- (ERECTED<=14, RIVER<=11, SPAN<=15, TYPE<=5) [RHS<=7]` | #6718, #6720 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6725 `PURPOSE <- (ERECTED<=4, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #6724, #6891 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6832 `PURPOSE <- (CLEAR-G<=15, ERECTED<=2, LOCATION<=15) [RHS<=7]` | #6726, #6853 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #6728 `PURPOSE <- (ERECTED<=3, ID<=1, RIVER<=11, T-OR-D<=15) [RHS<=7]` | #6805 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6914 `PURPOSE <- (ERECTED<=4, RIVER<=11, SPAN<=5) [RHS<=7]` | #6729, #6730, #6773, #6785, #6827, #6839, #6878, #6879 | condizione ridondante × 8 |
| RHS=PURPOSE, soglia 7 | #6731 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=15, REL-L<=0, SPAN<=15) [RHS<=7]` | #6918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6732 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #6741, #6796, #6860 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6744 `PURPOSE <- (ERECTED<=15, LENGTH<=150, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #6775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6915 `PURPOSE <- (ERECTED<=6, RIVER<=11, SPAN<=3) [RHS<=7]` | #6746, #6770, #6835, #6896 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #6748 `PURPOSE <- (ERECTED<=15, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=7]` | #6837, #6838 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6754 `PURPOSE <- (CLEAR-G<=15, LENGTH<=20, LOCATION<=15, TYPE<=5) [RHS<=7]` | #6850, #6851, #6871 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #6755 `PURPOSE <- (ERECTED<=15, LOCATION<=15, MATERIAL<=2, REL-L<=1, SPAN<=15) [RHS<=7]` | #6894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6854 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #6759 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6911 `PURPOSE <- (ERECTED<=15, LENGTH<=150, REL-L<=1, TYPE<=3) [RHS<=7]` | #6763, #6804 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6772 `PURPOSE <- (ERECTED<=15, MATERIAL<=2, RIVER<=11, SPAN<=5) [RHS<=7]` | #6819, #6820 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6907 `PURPOSE <- (ERECTED<=3, LENGTH<=80, LOCATION<=7) [RHS<=7]` | #6777 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6788 `PURPOSE <- (CLEAR-G<=15, ERECTED<=2, RIVER<=11) [RHS<=7]` | #6778, #6831 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #6921 `PURPOSE <- (ERECTED<=1, LENGTH<=150) [RHS<=7]` | #6779 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6783 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #6813 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6870 `PURPOSE <- (ERECTED<=2, REL-L<=0, RIVER<=11) [RHS<=7]` | #6784, #6826, #6885 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6786 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #6842 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6873 `PURPOSE <- (ERECTED<=4, ID<=1, LOCATION<=13, SPAN<=5) [RHS<=7]` | #6789, #6812, #6874 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6790 `PURPOSE <- (CLEAR-G<=15, ERECTED<=2, ID<=1, LOCATION<=15) [RHS<=7]` | #6811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6841 `PURPOSE <- (ERECTED<=14, LOCATION<=15, SPAN<=15, TYPE<=5) [RHS<=7]` | #6794, #6892 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6899 `PURPOSE <- (LOCATION<=1, SPAN<=5, TYPE<=4) [RHS<=7]` | #6797 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6923 `PURPOSE <- (ERECTED<=3, LENGTH<=10) [RHS<=7]` | #6806, #6849, #6852 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6834 `PURPOSE <- (CLEAR-G<=15, ERECTED<=3, LOCATION<=9) [RHS<=7]` | #6856 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6846 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #6847 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6857 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #6887 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6868 `PURPOSE <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=150) [RHS<=7]` | #6880 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6872 `PURPOSE <- (ERECTED<=6, ID<=1, LOCATION<=9, SPAN<=5) [RHS<=7]` | #6875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #6925 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #6940, #6941, #6945, #6946, #6947, #6960, #6961 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 6 | #6943 `PURPOSE <- (ERECTED<=2, LOCATION<=2, REL-L<=0, T-OR-D<=15, TYPE<=7) [RHS<=6]` | #6926, #6927, #6928, #6929, #6930, #6931, #6932, #6934, #6935, #6936, #6937, #6938, #6939, #6942, #6944, #6950, #6951, #6952, #6954, #6955, #6956, #6957, #6958, #6959, #6962, #6963, #6964 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=PURPOSE, soglia 4 | #6965 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #6967, #6968, #6969, #6971, #6974, #6977, #6980, #6981, #6986, #6987, #6988, #6991 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #6966 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #6970, #6972, #6973, #6978, #6982, #6983, #6985, #6990, #6992, #6995 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #7029 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=13, TYPE<=5) [RHS<=0]` | #6996, #7003, #7018, #7041, #7043, #7051, #7052, #7058, #7061, #7091, #7097, #7154, #7168, #7204, #7218, #7267, #7272, #7319, #7343, #7393, #7398, #7406, #7407, #7416, #7445, #7451, #7476, #7483, #7484, #7493, #7494, #7512, #7546, #7570, #7571, #7577, #7585, #7586, #7587, #7588, #7610, #7615, #7628, #7629, #7630, #7647, #7648, #7672, #7676, #7680, #7684, #7730, #7732, #7761, #7763, #7798, #7818, #7825, #7827, #7829, #7855 | condizione ridondante × 54; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=PURPOSE, soglia 0 | #7044 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #6997, #6998, #6999, #7000, #7006, #7015, #7016, #7017, #7019, #7020, #7024, #7025, #7026, #7027, #7046, #7047, #7048, #7049, #7062, #7072, #7074, #7075, #7076, #7077, #7078, #7085, #7086, #7087, #7088, #7098, #7111, #7112, #7121, #7122, #7123, #7124, #7125, #7126, #7136, #7137, #7138, #7139, #7140, #7141, #7146, #7148, #7157, #7169, #7170, #7171, #7172, #7173, #7174, #7175, #7186, #7188, #7202, #7210, #7212, #7213, #7215, #7216, #7239, #7240, #7242, #7243, #7244, #7245, #7246, #7247, #7248, #7265, #7270, #7271, #7295, #7296, #7299, #7338, #7340, #7342, #7345, #7346, #7347, #7350, #7351, #7382, #7383, #7384, #7385, #7388, #7389, #7390, #7392, #7399, #7400, #7417, #7423, #7424, #7425, #7446, #7447, #7448, #7449, #7450, #7452, #7457, #7458, #7459, #7460, #7461, #7462, #7477, #7478, #7485, #7497, #7498, #7511, #7524, #7525, #7538, #7539, #7544, #7547, #7548, #7549, #7550, #7551, #7565, #7566, #7569, #7572, #7573, #7579, #7580, #7581, #7582, #7583, #7584, #7589, #7611, #7616, #7617, #7618, #7619, #7631, #7632, #7633, #7634, #7635, #7636, #7682, #7683, #7699, #7700, #7701, #7710, #7711, #7728, #7729, #7764, #7800, #7801, #7805, #7806, #7807, #7808, #7809, #7810, #7824, #7854 | condizione ridondante × 169; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7201 `PURPOSE <- (ERECTED<=5, LOCATION<=5, MATERIAL<=4, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #7007, #7064, #7294, #7297, #7337, #7339, #7341, #7348, #7349, #7380, #7381, #7386, #7387, #7791 | condizione ridondante × 14 |
| RHS=PURPOSE, soglia 0 | #7008 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=150, LOCATION<=4) [RHS<=0]` | #7237, #7305, #7306, #7307, #7759, #7804, #7814 | condizione ridondante × 7 |
| RHS=PURPOSE, soglia 0 | #7506 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #7010, #7147, #7151, #7152, #7153, #7227, #7317, #7318, #7408, #7439, #7441, #7444, #7455, #7471, #7472, #7473, #7474, #7475, #7693, #7776, #7779, #7780, #7781 | condizione ridondante × 23 |
| RHS=PURPOSE, soglia 0 | #7796 `PURPOSE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=70, LOCATION<=3) [RHS<=0]` | #7021 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #7513 `PURPOSE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=0, RIVER<=11) [RHS<=0]` | #7022, #7040, #7409, #7463, #7481, #7528, #7769, #7794 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7028 `PURPOSE <- (LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=0]` | #7235, #7308, #7468, #7789 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7031 `PURPOSE <- (ERECTED<=0, LANES<=1.5, REL-L<=0, T-OR-D<=15) [RHS<=0]` | #7042, #7045, #7060, #7073, #7120, #7155, #7214, #7241, #7268, #7322, #7344, #7391, #7666, #7674, #7677, #7681, #7685, #7735, #7762, #7799, #7823, #7826, #7853 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #7033 `PURPOSE <- (ERECTED<=3, LENGTH<=20, RIVER<=11) [RHS<=0]` | #7110, #7165, #7166, #7325, #7326, #7327, #7332, #7374, #7377, #7379, #7415, #7514, #7552, #7553, #7554, #7604, #7612, #7747, #7753 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #7038 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=5, REL-L<=0, SPAN<=3) [RHS<=0]` | #7039, #7178, #7179, #7219, #7220, #7510, #7529, #7687 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #7208 `PURPOSE <- (LANES<=0.9, LENGTH<=0, LOCATION<=15, REL-L<=1, SPAN<=5) [RHS<=0]` | #7209, #7480, #7768 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #7217 `PURPOSE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=10, RIVER<=11, TYPE<=5) [RHS<=0]` | #7236, #7696, #7697, #7698, #7712 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #7454 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=2, MATERIAL<=2, SPAN<=15, T-OR-D<=15) [RHS<=0]` | #7767 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #7507 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #7456, #7828 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #7667 `PURPOSE <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, REL-L<=1) [RHS<=0]` | #7560, #7787, #7795 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7845 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=3, TYPE<=7) [RHS<=0]` | #7652, #7657, #7811 | condizione ridondante × 3 |
| RHS=LENGTH, soglia 130 | #7877 `LENGTH <- (ERECTED<=0, LANES<=1.5, LOCATION<=3, PURPOSE<=6) [RHS<=130]` | #7858, #7860, #7861, #7862, #7863, #7864, #7865, #7866, #7867, #7868, #7869, #7870, #7874, #7875, #7878, #7879, #7880, #7881, #7883, #7884, #7886, #7887, #7888, #7889 | condizione ridondante × 24 |
| RHS=LENGTH, soglia 130 | #7871 `LENGTH <- (CLEAR-G<=15, ERECTED<=1, LOCATION<=1, REL-L<=0, RIVER<=9, SPAN<=15, T-OR-D<=15) [RHS<=130]` | #7872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 130 | #7876 `LENGTH <- (CLEAR-G<=15, ERECTED<=2, LOCATION<=1, REL-L<=0, RIVER<=9, T-OR-D<=15, TYPE<=4) [RHS<=130]` | #7873, #7882 | condizione ridondante × 2 |
| RHS=LENGTH, soglia 80 | #7936 `LENGTH <- (ERECTED<=0, LANES<=1.5, LOCATION<=2, PURPOSE<=6) [RHS<=80]` | #7902, #7903, #7904, #7905, #7906, #7909, #7911, #7912, #7914, #7916, #7917, #7918, #7920, #7923, #7924, #7925, #7926, #7927, #7931, #7933, #7934, #7938, #7941, #7942, #7943, #7945, #7946 | condizione ridondante × 27 |
| RHS=LENGTH, soglia 80 | #7907 `LENGTH <- (ERECTED<=0, ID<=1, LANES<=1.5, LOCATION<=4, MATERIAL<=4) [RHS<=80]` | #7913, #7915, #7919, #7922, #7928, #7929, #7930, #7932, #7935, #7937, #7940, #7944 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LENGTH, soglia 30 | #7963 `LENGTH <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=4, PURPOSE<=6, SPAN<=5) [RHS<=30]` | #7964 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 20 | #7972 `LENGTH <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=2, PURPOSE<=6, TYPE<=6) [RHS<=20]` | #7965, #7967, #7968, #7970, #7973, #7976, #7978, #7980, #7982, #7985, #7986, #7987, #7988, #7990, #7992, #7993, #7995, #7997, #7999, #8000, #8001, #8003, #8006, #8009, #8010, #8012, #8014, #8016, #8017, #8018, #8019, #8021, #8025, #8028, #8029, #8030, #8031, #8032, #8033, #8034, #8036, #8037, #8038, #8040, #8041, #8042, #8044, #8045, #8046, #8049, #8052 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=LENGTH, soglia 20 | #7994 `LENGTH <- (CLEAR-G<=15, ERECTED<=2, LOCATION<=1, REL-L<=0, TYPE<=4) [RHS<=20]` | #7969, #7971, #7975, #7977, #7979, #7981, #7984, #7996, #7998, #8011, #8013, #8022, #8027, #8039, #8043, #8048, #8050, #8051, #8053 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LENGTH, soglia 20 | #7991 `LENGTH <- (CLEAR-G<=15, ERECTED<=1, LANES<=1.5, LOCATION<=1, REL-L<=0) [RHS<=20]` | #8002, #8004, #8005, #8015, #8047 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LENGTH, soglia 0 | #8089 `LENGTH <- (CLEAR-G<=15, ERECTED<=0, ID<=1, LOCATION<=4, PURPOSE<=6) [RHS<=0]` | #8055, #8060, #8080, #8104, #8110, #8116, #8117, #8129, #8160, #8161, #8162, #8164, #8165, #8168, #8182, #8184, #8185, #8186, #8187, #8196, #8204, #8216, #8222, #8230 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8241 `LANES <- (ERECTED<=11, LENGTH<=20, SPAN<=5) [RHS<=1]` | #8237, #8240, #8288, #8292, #8297, #8298, #8299, #8300, #8301, #8302, #8307, #8325, #8326, #8328, #8329, #8330, #8331, #8332, #8359, #8360, #8361, #8365, #8367, #8471, #8473, #8474, #8476, #8489, #8613, #8747, #8748, #8750, #8751, #8752, #8754 | condizione ridondante × 35 |
| RHS=LANES, soglia 1 | #8340 `LANES <- (ERECTED<=11, LENGTH<=20, LOCATION<=7) [RHS<=1]` | #8247, #8313, #8319, #8321, #8341, #8347, #8375, #8376, #8397, #8406, #8408, #8409, #8419, #8427, #8428, #8429, #8430, #8438, #8439, #8441, #8524, #8537, #8565, #8567, #8568, #8570, #8571, #8572, #8573, #8679, #8682, #8684, #8687, #8688, #8692, #8694, #8718, #8719, #8732, #8733, #8737, #8746, #8749 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 1 | #8278 `LANES <- (CLEAR-G<=15, ID<=1, LOCATION<=0, REL-L<=15, T-OR-D<=15) [RHS<=1]` | #8261, #8372, #8421, #8442, #8445, #8446, #8447, #8457, #8507, #8530, #8540, #8541, #8657, #8763 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 1 | #8262 `LANES <- (CLEAR-G<=15, ERECTED<=0, ID<=2, LOCATION<=1, T-OR-D<=15, TYPE<=7) [RHS<=1]` | #8478 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8339 `LANES <- (ERECTED<=9, LENGTH<=40, LOCATION<=6) [RHS<=1]` | #8273, #8274, #8296, #8318, #8320, #8323, #8342, #8343, #8346, #8349, #8379, #8385, #8398, #8399, #8401, #8402, #8407, #8426, #8440, #8479, #8538, #8557, #8558, #8559, #8569, #8574, #8612, #8621, #8622, #8665, #8676, #8680, #8681, #8683, #8689, #8690, #8691, #8693, #8734, #8735, #8736, #8765 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=LANES, soglia 1 | #8306 `LANES <- (ERECTED<=6, ID<=1, LOCATION<=0) [RHS<=1]` | #8431, #8477 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8309 `LANES <- (ID<=1, LENGTH<=40, LOCATION<=4, MATERIAL<=4) [RHS<=1]` | #8368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8453 `LANES <- (ID<=1, LENGTH<=100, LOCATION<=4, SPAN<=5, T-OR-D<=15) [RHS<=1]` | #8312, #8373, #8415, #8443, #8456, #8533, #8536, #8547, #8561, #8650, #8745 | condizione ridondante × 11 |
| RHS=LANES, soglia 1 | #8338 `LANES <- (ERECTED<=13, LENGTH<=110, LOCATION<=1) [RHS<=1]` | #8317, #8344, #8400, #8405, #8566, #8625, #8686, #8695, #8715, #8717 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8480 `LANES <- (ERECTED<=11, LENGTH<=10, REL-L<=0) [RHS<=1]` | #8382, #8454, #8742 | condizione ridondante × 3 |
| RHS=LANES, soglia 1 | #8388 `LANES <- (CLEAR-G<=15, ERECTED<=13, LENGTH<=140, LOCATION<=6, SPAN<=5) [RHS<=1]` | #8389, #8412, #8501, #8502, #8542, #8543, #8640, #8641, #8710, #8711, #8712, #8713, #8720, #8721, #8722, #8725, #8738, #8764 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8553 `LANES <- (ID<=1, LENGTH<=100, LOCATION<=3, T-OR-D<=15, TYPE<=7) [RHS<=1]` | #8390, #8416, #8444, #8455, #8497, #8498, #8535, #8596, #8597, #8602, #8743, #8755 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 1 | #8539 `LANES <- (ID<=1, LENGTH<=110, LOCATION<=3, MATERIAL<=4, T-OR-D<=15) [RHS<=1]` | #8391, #8448, #8529, #8624 | condizione ridondante × 4 |
| RHS=LANES, soglia 1 | #8414 `LANES <- (ID<=1, LENGTH<=40, LOCATION<=4, TYPE<=7) [RHS<=1]` | #8518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8620 `LANES <- (ID<=1, LENGTH<=120, LOCATION<=0, T-OR-D<=15) [RHS<=1]` | #8451, #8452, #8506, #8546, #8548, #8549, #8550, #8551, #8552, #8562, #8598, #8606, #8623, #8638, #8666, #8744 | condizione ridondante × 16 |
| RHS=LANES, soglia 1 | #8599 `LANES <- (ID<=1, LENGTH<=140, LOCATION<=1, REL-L<=1, T-OR-D<=15) [RHS<=1]` | #8499, #8603, #8727 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8604 `LANES <- (CLEAR-G<=15, ID<=1, LENGTH<=150, LOCATION<=0, T-OR-D<=15) [RHS<=1]` | #8508, #8639, #8741, #8758 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8601 `LANES <- (CLEAR-G<=15, ID<=1, LENGTH<=140, LOCATION<=1, T-OR-D<=15) [RHS<=1]` | #8512, #8658, #8759 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8705 `LANES <- (CLEAR-G<=15, ERECTED<=9, ID<=1, LOCATION<=1, REL-L<=0, TYPE<=4) [RHS<=1]` | #8560, #8645 | condizione ridondante × 2 |
| RHS=LANES, soglia 1 | #8730 `LANES <- (ERECTED<=13, LOCATION<=0, T-OR-D<=15) [RHS<=1]` | #8605, #8614, #8619 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #8784 `LANES <- (CLEAR-G<=15, ERECTED<=9, ID<=1, LOCATION<=1, PURPOSE<=7, REL-L<=0, TYPE<=4) [RHS<=0]` | #8963, #9183 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #9251 `LANES <- (CLEAR-G<=15, ERECTED<=6, LENGTH<=150, LOCATION<=6, SPAN<=5) [RHS<=0]` | #8785, #8786, #8787, #8825, #8826, #9021, #9022, #9023, #9024, #9025, #9026, #9027, #9092, #9093, #9094, #9150, #9163, #9168, #9282, #9283, #9484, #9485, #9486, #9511, #9515, #9516, #9527, #9528, #9529, #9689, #9706, #9707, #9708, #9709, #9764, #9765, #9766, #9768, #9831, #9897, #9922, #9950, #10016, #10017, #10018, #10019, #10025, #10026, #10027, #10068, #10069, #10070, #10071, #10093, #10094, #10095, #10096, #10130, #10268, #10269, #10270, #10271, #10272, #10273, #10280, #10281, #10282, #10285, #10286, #10287, #10337, #10338, #10339, #10340, #10342, #10343, #10426 | condizione ridondante × 76; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #9011 `LANES <- (ERECTED<=15, LENGTH<=30, LOCATION<=15, PURPOSE<=6, T-OR-D<=15) [RHS<=0]` | #8801, #9048 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #9100 `LANES <- (ID<=1, LENGTH<=120, LOCATION<=0, PURPOSE<=7, T-OR-D<=15) [RHS<=0]` | #8816, #8817, #8884, #8885, #8887, #8888, #8896, #8910, #8911, #8912, #8913, #8914, #8915, #8916, #8922, #8966, #9012, #9016, #9102, #9164, #9327, #9329, #9333, #9465, #9549, #9557, #9584, #9586, #9650, #9664, #9672, #9705, #9722, #9837, #9839, #9841, #9856, #9899, #9909, #9912, #10064, #10153, #10199, #10200, #10264, #10291, #10319, #10320, #10322, #10333, #10336, #10362, #10364 | condizione ridondante × 49; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LANES, soglia 0 | #10361 `LANES <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=4, TYPE<=5) [RHS<=0]` | #8827, #8848, #8849, #8850, #8924, #8925, #8975, #8976, #9019, #9020, #9105, #9106, #9107, #9108, #9274, #9275, #9276, #9347, #9348, #9349, #9350, #9379, #9433, #9662, #9663, #9760, #9885, #9886, #9887, #10035, #10210, #10214, #10258, #10265, #10266, #10267, #10278, #10279, #10324, #10328, #10329, #10371, #10372, #10392, #10393, #10394, #10430, #10458, #10459, #10460 | condizione ridondante × 50 |
| RHS=LANES, soglia 0 | #9046 `LANES <- (ID<=1, LENGTH<=40, LOCATION<=4, MATERIAL<=2) [RHS<=0]` | #8869, #9174, #9278, #9470, #9481, #9785, #9836, #10092, #10151 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #8920 `LANES <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #9031, #9370, #9474 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #9101 `LANES <- (ID<=1, LENGTH<=100, LOCATION<=3, PURPOSE<=6, T-OR-D<=15) [RHS<=0]` | #8923, #8967, #8998, #9013, #9079, #9103, #9328, #9330, #9331, #9381, #9382, #9406, #9419, #9420, #9421, #9422, #9548, #9556, #9558, #9585, #9587, #9592, #9651, #9670, #9673, #9721, #9725, #9773, #9838, #9840, #9855, #9904, #9910, #9913, #10147, #10154, #10201, #10292, #10321, #10334, #10354, #10363, #10395 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #8942 `LANES <- (ERECTED<=11, LENGTH<=10, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #8957, #9601, #9745, #10129 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #9637 `LANES <- (ERECTED<=3, LENGTH<=10) [RHS<=0]` | #9075, #9077, #9078, #9122, #9129, #9218, #9292, #9297, #9298, #9496, #9687, #9787, #9790, #9792, #9934, #10216, #10218 | condizione ridondante × 17 |
| RHS=LANES, soglia 0 | #9482 `LANES <- (ERECTED<=15, LOCATION<=0, PURPOSE<=5) [RHS<=0]` | #9172, #9334, #9473, #9746, #10115, #10423, #10424 | condizione ridondante × 7 |
| RHS=LANES, soglia 0 | #9982 `LANES <- (ID<=1, LENGTH<=90, LOCATION<=0, T-OR-D<=15) [RHS<=0]` | #9332, #9898, #9906, #9911, #10152, #10155, #10318, #10335 | condizione ridondante × 8 |
| RHS=LANES, soglia 0 | #9408 `LANES <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #9597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #9537 `LANES <- (LENGTH<=70, LOCATION<=0, PURPOSE<=6, T-OR-D<=15) [RHS<=0]` | #9429, #9439, #9550, #9661, #9671, #9674, #9771, #9854, #9857, #9905, #10055, #10261 | condizione ridondante × 12 |
| RHS=LANES, soglia 0 | #9728 `LANES <- (CLEAR-G<=15, ERECTED<=1, LOCATION<=7, REL-L<=0, TYPE<=4) [RHS<=0]` | #9715, #9763, #10259, #10410 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #10461 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=0]` | #10464, #10465, #10482, #10526, #10556, #10656, #10690, #10756, #10758, #10812, #10944, #11001, #11002, #11014 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #11079 `CLEAR-G <- (ERECTED<=13, LENGTH<=40, TYPE<=4) [RHS<=0]` | #10463, #10473, #10483, #10725, #10726, #10728, #10730, #10861, #10863, #10980 | condizione ridondante × 10 |
| RHS=CLEAR-G, soglia 0 | #10472 `CLEAR-G <- (LENGTH<=20, LOCATION<=0, TYPE<=7) [RHS<=0]` | #10508, #10611, #10622, #10641, #10642, #10699, #10731, #10787, #10865, #10868, #10869, #10941, #10966, #10970, #11015 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10696 `CLEAR-G <- (LENGTH<=10, LOCATION<=7, MATERIAL<=2) [RHS<=0]` | #10478, #10571, #10640, #10697, #10753, #10754, #10788, #10867, #10942, #11022, #11130, #11131, #11159, #11160, #11179 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #10573 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #10479, #10685, #10738, #10800, #10807, #10946, #11023 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10552 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #10480, #10503, #10510, #10572, #10579, #10582, #10686, #10802, #10803, #10823, #10886, #10945, #11034, #11036, #11046, #11047, #11069, #11075, #11116, #11144, #11147, #11191 | condizione ridondante × 16; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10561 `CLEAR-G <- (LENGTH<=40, LOCATION<=15, SPAN<=3, TYPE<=4) [RHS<=0]` | #10481, #10489, #10689, #11004, #11050, #11058 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10825 `CLEAR-G <- (LENGTH<=50, REL-L<=0, RIVER<=11, TYPE<=5) [RHS<=0]` | #10484, #10495, #10542, #10570, #10610, #10629, #10741, #10771, #10808, #10809, #10884, #10887, #10964, #11035, #11045, #11052, #11053, #11125, #11143, #11148, #11190, #11211 | condizione ridondante × 21; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #11074 `CLEAR-G <- (LENGTH<=40, LOCATION<=13, REL-L<=0, TYPE<=7) [RHS<=0]` | #10485, #11044, #11061, #11146 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #11073 `CLEAR-G <- (LENGTH<=50, LOCATION<=7, REL-L<=0, TYPE<=7) [RHS<=0]` | #10486, #10487, #10504, #10541, #10930, #11043, #11145 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #10560 `CLEAR-G <- (LENGTH<=10, LOCATION<=5, SPAN<=3, TYPE<=7) [RHS<=0]` | #10490, #10566, #10627, #10709, #10765, #10845, #10881, #11048, #11185 | condizione ridondante × 9 |
| RHS=CLEAR-G, soglia 0 | #10646 `CLEAR-G <- (ERECTED<=7, LENGTH<=10, LOCATION<=15) [RHS<=0]` | #10491, #10493, #10530, #10543, #10544, #10545, #10548, #10549, #10639, #10647, #10649, #10651, #10654, #10675, #10704, #10707, #10762, #10793, #10794, #10795, #10848, #10859, #10895, #10922, #10923, #10924, #11031, #11099, #11136, #11151 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=CLEAR-G, soglia 0 | #10634 `CLEAR-G <- (ERECTED<=3, LENGTH<=70, LOCATION<=15, MATERIAL<=2) [RHS<=0]` | #10492, #10763, #10764, #10806, #10896, #10897, #10957, #10962, #11017, #11098 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #10496 `CLEAR-G <- (ERECTED<=15, LENGTH<=70, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #10497, #10498, #10499, #10538, #10539, #10555, #10583, #10586, #10608, #10609, #10671, #10672, #10681, #10702, #10703, #10708, #10784, #10790, #10813, #10814, #10858, #10874, #10959, #10978, #11005, #11006, #11009, #11010, #11112, #11128, #11132, #11133, #11149, #11193, #11194, #11197, #11198 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 17 |
| RHS=CLEAR-G, soglia 0 | #10505 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=0]` | #10527, #10843, #10860 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #11195 `CLEAR-G <- (ID<=1, LENGTH<=70, REL-L<=0, TYPE<=3) [RHS<=0]` | #10506, #10534, #10535, #10606, #10734, #10977, #11154 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #10597 `CLEAR-G <- (ID<=1, LENGTH<=40, LOCATION<=7, MATERIAL<=4) [RHS<=0]` | #10507, #10528, #10661, #10844, #11024, #11129 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #10520 `CLEAR-G <- (LANES<=1.5, LENGTH<=50, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=0]` | #10513, #10575, #10576, #10577, #10613, #10614, #10687, #10759, #10766, #10767, #10768, #10780, #10819, #10870, #10931, #10989, #10994, #11026, #11041, #11165, #11177 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=CLEAR-G, soglia 0 | #10679 `CLEAR-G <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #10525, #10553, #10574, #10755, #10785, #10831, #10832, #10834, #10835, #10836, #10838, #10935, #10997, #10998, #11027, #11086, #11088, #11153, #11161, #11226 | condizione ridondante × 20 |
| RHS=CLEAR-G, soglia 0 | #10628 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #10529, #10607, #10745, #10746, #10752, #10815, #10841, #10842, #11089, #11096, #11110, #11183, #11184, #11186 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10849 `CLEAR-G <- (ERECTED<=11, LENGTH<=10, REL-L<=1) [RHS<=0]` | #10531, #10638, #10673, #10898, #11037, #11134, #11150 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #10666 `CLEAR-G <- (ID<=1, LENGTH<=40, LOCATION<=15, REL-L<=0) [RHS<=0]` | #10551, #10588, #10657, #10781, #10783, #10903, #10904, #10905 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #10554 `CLEAR-G <- (LENGTH<=40, LOCATION<=13, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #10624, #10630, #10658, #10910, #11210 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10562 `CLEAR-G <- (LENGTH<=0, LOCATION<=15, SPAN<=3, TYPE<=7) [RHS<=0]` | #10618, #10676, #10677, #10694, #10710, #10712, #10770, #10847, #10936, #11039, #11059, #11094, #11119, #11156, #11157, #11168 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #11218 `CLEAR-G <- (LENGTH<=70, REL-L<=1, SPAN<=3, TYPE<=3) [RHS<=0]` | #10568, #10587, #10590, #10612, #10751, #10853, #10855 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #10569 `CLEAR-G <- (LENGTH<=40, MATERIAL<=4, SPAN<=5, T-OR-D<=15, TYPE<=6) [RHS<=0]` | #10854 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10617 `CLEAR-G <- (ERECTED<=15, LANES<=1.5, LOCATION<=1, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #10578, #10852, #11013 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10929 `CLEAR-G <- (ID<=1, LENGTH<=70, SPAN<=5, TYPE<=3) [RHS<=0]` | #10589, #10680, #10735, #10757, #10811, #10827, #10951, #11040, #11213, #11214 | condizione ridondante × 10 |
| RHS=CLEAR-G, soglia 0 | #10593 `CLEAR-G <- (ERECTED<=13, LANES<=1.5, LENGTH<=40, REL-L<=1) [RHS<=0]` | #10659, #10750, #10894, #11107 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10595 `CLEAR-G <- (LANES<=1.5, LENGTH<=20, REL-L<=0, RIVER<=11) [RHS<=0]` | #10779, #10824, #11072, #11163 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10596 `CLEAR-G <- (LANES<=1.5, LENGTH<=70, REL-L<=15, SPAN<=5, TYPE<=3) [RHS<=0]` | #10747, #10748, #10749, #10816, #10949 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #10599 `CLEAR-G <- (ID<=1, LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #11063, #11097 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10600 `CLEAR-G <- (ID<=1, LENGTH<=50, LOCATION<=15, MATERIAL<=4, REL-L<=0) [RHS<=0]` | #10619, #10711, #10782, #10928 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #10604 `CLEAR-G <- (LANES<=1.5, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #10985, #11100, #11140 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10620 `CLEAR-G <- (ID<=1, LENGTH<=70, LOCATION<=4, MATERIAL<=4, RIVER<=1) [RHS<=0]` | #10621, #11155 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10821 `CLEAR-G <- (LANES<=1.5, LENGTH<=70, MATERIAL<=4, RIVER<=1, T-OR-D<=15) [RHS<=0]` | #10652, #10688, #10777, #10947, #11007, #11011, #11055, #11102, #11118, #11120, #11121, #11174 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10665 `CLEAR-G <- (ID<=1, LENGTH<=70, LOCATION<=7, REL-L<=0) [RHS<=0]` | #10882, #10987, #10990, #11222 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #10667 `CLEAR-G <- (LOCATION<=0, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #11071, #11078 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #10682 `CLEAR-G <- (ERECTED<=15, LANES<=1.5, LOCATION<=1, PURPOSE<=6, T-OR-D<=15) [RHS<=0]` | #10775, #11056, #11091 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #11141 `CLEAR-G <- (ERECTED<=13, LANES<=0.9, LOCATION<=1, T-OR-D<=15) [RHS<=0]` | #10683, #10774 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #10801 `CLEAR-G <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #10684 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10693 `CLEAR-G <- (ERECTED<=13, ID<=1, LENGTH<=30, REL-L<=1) [RHS<=0]` | #10976 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10698 `CLEAR-G <- (LENGTH<=70, LOCATION<=1, MATERIAL<=4) [RHS<=0]` | #10739, #10789, #10866, #10914, #10968, #10972 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #11081 `CLEAR-G <- (ERECTED<=3, LENGTH<=70, TYPE<=5) [RHS<=0]` | #10706, #10719, #10933, #11016, #11189 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #10723 `CLEAR-G <- (ID<=1, LENGTH<=40, LOCATION<=4, TYPE<=5) [RHS<=0]` | #10851 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10727 `CLEAR-G <- (ERECTED<=13, LANES<=0.9, LENGTH<=40, TYPE<=6) [RHS<=0]` | #10862, #10950 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #11080 `CLEAR-G <- (ERECTED<=15, LENGTH<=0, TYPE<=3) [RHS<=0]` | #10729, #10797, #10798, #11082, #11084 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #11018 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=15) [RHS<=0]` | #10732, #10877, #10927, #11019 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #10740 `CLEAR-G <- (ERECTED<=15, LANES<=1.5, LOCATION<=1, REL-L<=0, T-OR-D<=15) [RHS<=0]` | #10889, #10890 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #10908 `CLEAR-G <- (ERECTED<=11, LENGTH<=0) [RHS<=0]` | #10773 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10778 `CLEAR-G <- (LANES<=1.5, LENGTH<=70, REL-L<=0, RIVER<=1, TYPE<=7) [RHS<=0]` | #10830, #10932, #10979, #10995, #11000, #11166, #11223 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #10792 `CLEAR-G <- (ERECTED<=15, LENGTH<=70, RIVER<=13, TYPE<=3) [RHS<=0]` | #10873, #10909, #10917 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #10796 `CLEAR-G <- (ERECTED<=13, LENGTH<=40, RIVER<=13, TYPE<=4) [RHS<=0]` | #10934, #10982, #10992 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #10799 `CLEAR-G <- (ERECTED<=13, ID<=1, LANES<=1.5, LOCATION<=1, T-OR-D<=15) [RHS<=0]` | #11202 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10899 `CLEAR-G <- (ERECTED<=13, LENGTH<=30, REL-L<=15, TYPE<=6) [RHS<=0]` | #10938 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10912 `CLEAR-G <- (LENGTH<=150, LOCATION<=1, MATERIAL<=4, TYPE<=6) [RHS<=0]` | #10969 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #10920 `CLEAR-G <- (ID<=1, LENGTH<=40, RIVER<=11, SPAN<=5) [RHS<=0]` | #10991, #11167, #11180, #11181, #11208 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10937 `CLEAR-G <- (ERECTED<=13, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #10958, #10960, #10961, #11008, #11042, #11113, #11114, #11135, #11137, #11152 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #11085 `CLEAR-G <- (ERECTED<=11, LENGTH<=40, TYPE<=5) [RHS<=0]` | #10939 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10943 `CLEAR-G <- (LENGTH<=0, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #11032 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #10974 `CLEAR-G <- (ERECTED<=13, ID<=1, LENGTH<=40, TYPE<=5) [RHS<=0]` | #11170 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #11225 `CLEAR-G <- (LANES<=0.9, LENGTH<=10, LOCATION<=4, TYPE<=7) [RHS<=0]` | #11064, #11087, #11138, #11227 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #11192 `CLEAR-G <- (LENGTH<=70, LOCATION<=4, MATERIAL<=2, REL-L<=1, RIVER<=13) [RHS<=0]` | #11124 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #11203 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=0]` | #11209 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #11219 `CLEAR-G <- (LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=0]` | #11216 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11628 `T-OR-D <- (ERECTED<=1, ID<=1, LOCATION<=4, SPAN<=15) [RHS<=0]` | #11231, #11279, #11281, #11293, #11295, #11394, #11405, #11406, #11407, #11408, #11443, #11444, #11445, #11446, #11527, #11528, #11529, #11530, #11582, #11583, #11631, #11636, #11637, #11638, #11654, #11680, #11681, #11695, #11696, #11697, #11716, #11717, #11739, #11779, #11780, #11781, #11782, #11783, #11892 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #11241 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #11232, #11277, #11383, #11455, #11537, #11594, #11790 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #11256 `T-OR-D <- (ERECTED<=13, ID<=1, LOCATION<=7, PURPOSE<=6, SPAN<=15, TYPE<=4) [RHS<=0]` | #11234, #11327, #11578, #11580, #11984 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11271 `T-OR-D <- (ERECTED<=9, ID<=1, LANES<=1.5, LENGTH<=150) [RHS<=0]` | #11238, #11324, #11381, #11404, #11494, #11623, #11857 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11239 `T-OR-D <- (ERECTED<=13, LENGTH<=20, SPAN<=5) [RHS<=0]` | #11369, #11440, #11624, #11660 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11261 `T-OR-D <- (ERECTED<=15, LENGTH<=150, LOCATION<=10, PURPOSE<=5, REL-L<=1) [RHS<=0]` | #11240, #11479, #11606, #11724, #11743, #11816, #11958 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11242 `T-OR-D <- (LENGTH<=0, LOCATION<=15, TYPE<=5) [RHS<=0]` | #11243, #11296, #11349, #11396, #11536, #11593, #11611, #11632, #11633, #11644, #11715, #11824 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11244 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #11338, #11350, #11526, #11657, #11658, #12010 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #12004 `T-OR-D <- (ID<=1, LENGTH<=10, LOCATION<=7) [RHS<=0]` | #11246, #11263, #11344, #11355, #11653, #11809 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #11759 `T-OR-D <- (ERECTED<=7, ID<=1, LENGTH<=70, TYPE<=5) [RHS<=0]` | #11247, #11288, #11738 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11860 `T-OR-D <- (ERECTED<=5, LENGTH<=30, TYPE<=5) [RHS<=0]` | #11248, #11506, #11587, #11757 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11616 `T-OR-D <- (ERECTED<=4, LENGTH<=80, REL-L<=1) [RHS<=0]` | #11249, #11251, #11286, #11314, #11317, #11471, #11473, #11808 | condizione ridondante × 8 |
| RHS=T-OR-D, soglia 0 | #11319 `T-OR-D <- (ERECTED<=15, LENGTH<=150, LOCATION<=7, TYPE<=5) [RHS<=0]` | #11250, #11423, #11462, #11558, #11560, #11574, #11575, #11577, #11692, #11889, #11890 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=T-OR-D, soglia 0 | #11340 `T-OR-D <- (LENGTH<=40, LOCATION<=13, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #11253, #11270, #11297, #11422, #11456, #11581, #11712, #11939 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11254 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=15, SPAN<=5, TYPE<=7) [RHS<=0]` | #11988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11603 `T-OR-D <- (ERECTED<=15, LOCATION<=0, PURPOSE<=5) [RHS<=0]` | #11258, #11264, #11306, #11420, #11428, #11555, #11608, #11856, #11995, #12003 | condizione ridondante × 10 |
| RHS=T-OR-D, soglia 0 | #11980 `T-OR-D <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=7, TYPE<=4) [RHS<=0]` | #11262, #11331, #11452, #11469, #11513, #11514, #11517, #11518, #11652, #11814 | condizione ridondante × 10 |
| RHS=T-OR-D, soglia 0 | #11482 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=15, REL-L<=0, SPAN<=3, TYPE<=4) [RHS<=0]` | #11266, #11818, #11970 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11453 `T-OR-D <- (LANES<=1.5, LENGTH<=150, RIVER<=1, TYPE<=4) [RHS<=0]` | #11268, #11276, #11304, #11385, #11565, #11701, #11766, #11767, #11832, #11874, #11914, #11915 | condizione ridondante × 12 |
| RHS=T-OR-D, soglia 0 | #11938 `T-OR-D <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=50, TYPE<=4) [RHS<=0]` | #11269, #11454, #11459, #11507, #11548, #11600, #11656, #11833, #11875, #11924, #11960 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=T-OR-D, soglia 0 | #11272 `T-OR-D <- (ERECTED<=13, ID<=1, LANES<=1.5, LENGTH<=40) [RHS<=0]` | #11817, #11968 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11415 `T-OR-D <- (ERECTED<=15, LENGTH<=150, LOCATION<=2) [RHS<=0]` | #11273, #11309, #11321, #11367, #11398, #11572, #11576, #11748, #11749, #11803, #11805, #11807 | condizione ridondante × 12 |
| RHS=T-OR-D, soglia 0 | #11354 `T-OR-D <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #11274, #11438, #11508, #11609, #11708, #11788, #11912 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11567 `T-OR-D <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=80, LOCATION<=4, TYPE<=6) [RHS<=0]` | #11278, #11303 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11330 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=15, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=0]` | #11282, #11353, #11627, #11850, #11985 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11472 `T-OR-D <- (ERECTED<=3, ID<=1, LENGTH<=150, REL-L<=1) [RHS<=0]` | #11283, #11284, #11285, #11502 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11287 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #11401 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11430 `T-OR-D <- (LANES<=1.5, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #11289, #11378, #11382, #11477, #11678, #11815, #11972 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #11290 `T-OR-D <- (CLEAR-G<=15, LENGTH<=40, LOCATION<=5, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #11388 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11617 `T-OR-D <- (ERECTED<=7, LENGTH<=70, REL-L<=0) [RHS<=0]` | #11291, #11292, #11308, #11323, #11359, #11361, #11410, #11450, #11474, #11498, #11499, #11618, #11691, #11725, #11804, #11977 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11343 `T-OR-D <- (LENGTH<=40, LOCATION<=15, SPAN<=5, TYPE<=4) [RHS<=0]` | #11301, #11497, #11905 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11439 `T-OR-D <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | #11302, #11339, #11736 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11316 `T-OR-D <- (ERECTED<=11, LENGTH<=40, LOCATION<=15, TYPE<=6) [RHS<=0]` | #11307, #11346, #11347, #11348, #11360, #11400, #11538, #11919 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11629 `T-OR-D <- (ERECTED<=15, ID<=1, LOCATION<=2, SPAN<=5) [RHS<=0]` | #11310, #11351, #11784, #11904, #11945 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #11402 `T-OR-D <- (ID<=1, LANES<=1.5, LOCATION<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #11311, #11694, #11946 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11640 `T-OR-D <- (ERECTED<=15, LANES<=1.5, LENGTH<=70, RIVER<=13, TYPE<=4) [RHS<=0]` | #11313, #11672 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11615 `T-OR-D <- (ERECTED<=3, LENGTH<=150, REL-L<=1) [RHS<=0]` | #11315, #11322, #11655, #11750 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11318 `T-OR-D <- (ERECTED<=13, LENGTH<=150, LOCATION<=10, TYPE<=5) [RHS<=0]` | #11546, #11806, #11854, #12002 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11379 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=7, MATERIAL<=4) [RHS<=0]` | #11341, #11363, #11409, #11449, #11619, #11940 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11342 `T-OR-D <- (LENGTH<=40, LOCATION<=0) [RHS<=0]` | #11387, #11466, #11563, #11698, #11740, #11954 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #11345 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=40, RIVER<=13) [RHS<=0]` | #11432, #11763, #11941 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11476 `T-OR-D <- (LANES<=1.5, LENGTH<=150, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=0]` | #11352, #11649, #11917 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11601 `T-OR-D <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=150, REL-L<=1) [RHS<=0]` | #11356 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11357 `T-OR-D <- (ERECTED<=15, ID<=1, LENGTH<=150, REL-L<=0, RIVER<=11) [RHS<=0]` | #11362, #11411, #11447, #11540, #11967 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11368 `T-OR-D <- (ERECTED<=15, LANES<=1.5, LENGTH<=40, REL-L<=1) [RHS<=0]` | #11358, #11533, #11745, #11800, #11909 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11364 `T-OR-D <- (LANES<=1.5, LOCATION<=0, REL-L<=1, SPAN<=15) [RHS<=0]` | #11881, #11900, #11993 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11371 `T-OR-D <- (ERECTED<=2, ID<=1, LANES<=1.5, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=0]` | #11742, #11992 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11999 `T-OR-D <- (ERECTED<=4, LOCATION<=9, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #11375, #11480, #11704, #11705, #11898, #11906, #12000 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11485 `T-OR-D <- (ID<=1, LANES<=1.5, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=0]` | #11376 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11377 `T-OR-D <- (ERECTED<=2, ID<=1, REL-L<=0, RIVER<=11, SPAN<=15, TYPE<=4) [RHS<=0]` | #11868, #11956, #11957 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11496 `T-OR-D <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=0]` | #11384, #11503, #11591, #11592, #11713, #11714, #11753, #11822, #11913, #11916 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11645 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=4) [RHS<=0]` | #11386 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #12012 `T-OR-D <- (CLEAR-G<=15, LENGTH<=20, TYPE<=4) [RHS<=0]` | #11390, #11491, #11635, #11966, #12013 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #11412 `T-OR-D <- (ERECTED<=9, LANES<=1.5, LENGTH<=150, LOCATION<=15, TYPE<=6) [RHS<=0]` | #11391, #11448, #11650, #11978 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11884 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=2, SPAN<=5) [RHS<=0]` | #11392, #11520, #11532, #11746, #11801, #11885, #11894, #11935, #11976 | condizione ridondante × 6; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11395 `T-OR-D <- (LENGTH<=40, RIVER<=1, TYPE<=4) [RHS<=0]` | #11493, #11566, #11595, #11599, #11612, #11634, #11643, #11707, #11770, #11773, #11791, #11794, #11852, #11873, #11947 | condizione ridondante × 15 |
| RHS=T-OR-D, soglia 0 | #11747 `T-OR-D <- (ERECTED<=15, LENGTH<=130, LOCATION<=15, REL-L<=0) [RHS<=0]` | #11397, #11519, #11521, #11584, #11641, #11689, #11836, #11844 | condizione ridondante × 8 |
| RHS=T-OR-D, soglia 0 | #11990 `T-OR-D <- (ERECTED<=15, LENGTH<=20, LOCATION<=9, SPAN<=5) [RHS<=0]` | #11399, #11425, #11426, #11427, #11539, #11920 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #11414 `T-OR-D <- (ERECTED<=15, LENGTH<=20, LOCATION<=7) [RHS<=0]` | #11403, #11429, #11557, #11586, #11614, #11911 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11413 `T-OR-D <- (ERECTED<=13, LENGTH<=20, LOCATION<=15) [RHS<=0]` | #11500, #11501, #11541, #11542, #11693, #11726, #11829, #11870, #11871, #11886, #11887 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11424 `T-OR-D <- (ID<=1, LENGTH<=40, MATERIAL<=4, RIVER<=15, SPAN<=5) [RHS<=0]` | #11585, #11821 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11431 `T-OR-D <- (CLEAR-G<=15, ID<=1, LENGTH<=10) [RHS<=0]` | #11683, #11710, #11777 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11457 `T-OR-D <- (LANES<=1.5, LENGTH<=130, RIVER<=1, TYPE<=5) [RHS<=0]` | #11792, #11899 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11460 `T-OR-D <- (CLEAR-G<=15, ERECTED<=7, LENGTH<=150, RIVER<=11, TYPE<=6) [RHS<=0]` | #11651 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11562 `T-OR-D <- (ERECTED<=15, LENGTH<=50, RIVER<=11, TYPE<=6) [RHS<=0]` | #11461 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #12005 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=4) [RHS<=0]` | #11463, #11613 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11464 `T-OR-D <- (CLEAR-G<=15, LENGTH<=30, SPAN<=5, TYPE<=5) [RHS<=0]` | #11793, #11971 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11673 `T-OR-D <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #11467, #11564, #11610, #11702, #11737, #11756, #11764, #11765, #11768, #11769, #11823, #11849, #12014, #12015, #12016, #12017 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=T-OR-D, soglia 0 | #12008 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=50, SPAN<=5) [RHS<=0]` | #11475, #11625, #11842, #11907, #11908 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #11481 `T-OR-D <- (ERECTED<=6, ID<=1, LOCATION<=15, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #11969 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11483 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=15, REL-L<=0, SPAN<=15, TYPE<=4) [RHS<=0]` | #11877 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11545 `T-OR-D <- (LANES<=1.5, LENGTH<=50, REL-L<=1, TYPE<=5) [RHS<=0]` | #11484, #11795, #11825 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11488 `T-OR-D <- (ERECTED<=1, ID<=1, LOCATION<=15, REL-L<=0, TYPE<=4) [RHS<=0]` | #11550, #11646 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11828 `T-OR-D <- (ERECTED<=5, ID<=1, LENGTH<=150, RIVER<=11) [RHS<=0]` | #11489, #11534 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11492 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=13, TYPE<=5) [RHS<=0]` | #11965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11751 `T-OR-D <- (ERECTED<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=0]` | #11510, #11752, #12011 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11511 `T-OR-D <- (CLEAR-G<=15, ERECTED<=2, LOCATION<=7, SPAN<=15, TYPE<=4) [RHS<=0]` | #11570, #11719 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11524 `T-OR-D <- (ERECTED<=0, ID<=1, LOCATION<=15, TYPE<=4) [RHS<=0]` | #11778, #11847 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11661 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=7, SPAN<=5) [RHS<=0]` | #11535, #11662, #11679, #11903, #11959 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11544 `T-OR-D <- (LANES<=1.5, LENGTH<=150, REL-L<=1, TYPE<=4) [RHS<=0]` | #11547, #11549, #11934 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11556 `T-OR-D <- (ERECTED<=15, LENGTH<=70, RIVER<=11, TYPE<=5) [RHS<=0]` | #11830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11559 `T-OR-D <- (ERECTED<=9, LENGTH<=150, RIVER<=11, TYPE<=5) [RHS<=0]` | #11561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11826 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=1) [RHS<=0]` | #11568 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11571 `T-OR-D <- (ERECTED<=15, LENGTH<=70, LOCATION<=13, RIVER<=13, TYPE<=5) [RHS<=0]` | #11573, #11761, #11891 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11639 `T-OR-D <- (ERECTED<=15, LENGTH<=30, SPAN<=5, TYPE<=6) [RHS<=0]` | #11820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11665 `T-OR-D <- (ERECTED<=15, LENGTH<=0) [RHS<=0]` | #11841, #11922 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11859 `T-OR-D <- (ERECTED<=1, LENGTH<=150, TYPE<=6) [RHS<=0]` | #11666, #11668, #11671, #11728, #11730 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #11667 `T-OR-D <- (ERECTED<=9, LENGTH<=100, PURPOSE<=6, RIVER<=11, TYPE<=6) [RHS<=0]` | #11669, #11722 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11944 `T-OR-D <- (ERECTED<=15, LANES<=1.5, LOCATION<=0, PURPOSE<=6) [RHS<=0]` | #11670 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11700 `T-OR-D <- (ID<=1, LANES<=1.5, PURPOSE<=6, REL-L<=1, RIVER<=11, SPAN<=15, TYPE<=4) [RHS<=0]` | #11811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11709 `T-OR-D <- (ID<=2, LENGTH<=30, SPAN<=5, TYPE<=4) [RHS<=0]` | #12009 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11733 `T-OR-D <- (ID<=1, LANES<=1.5, LOCATION<=15, SPAN<=3, TYPE<=4) [RHS<=0]` | #11936 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11735 `T-OR-D <- (LENGTH<=10, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #11774, #11810, #11843, #11933 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11775 `T-OR-D <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6, RIVER<=15, SPAN<=5, TYPE<=5) [RHS<=0]` | #11902 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11802 `T-OR-D <- (ERECTED<=15, LENGTH<=70, REL-L<=0, RIVER<=15) [RHS<=0]` | #11837 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11827 `T-OR-D <- (LANES<=1.5, LENGTH<=10, LOCATION<=4) [RHS<=0]` | #11937, #11997, #11998 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11834 `T-OR-D <- (CLEAR-G<=15, ERECTED<=15, LANES<=1.5, LENGTH<=70, TYPE<=4) [RHS<=0]` | #11888 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #12006 `T-OR-D <- (LENGTH<=40, LOCATION<=4, REL-L<=1, SPAN<=5) [RHS<=0]` | #11835 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11838 `T-OR-D <- (LENGTH<=10, LOCATION<=4, SPAN<=5) [RHS<=0]` | #11845, #11846 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11839 `T-OR-D <- (ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, RIVER<=13, SPAN<=15) [RHS<=0]` | #11994 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11910 `T-OR-D <- (ERECTED<=15, LANES<=1.5, LENGTH<=20, RIVER<=11) [RHS<=0]` | #11876 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11893 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=7, PURPOSE<=7) [RHS<=0]` | #11948, #11964 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11949 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #11989 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #12022 `MATERIAL <- (ERECTED<=6, LOCATION<=14) [RHS<=5]` | #12021 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #12024 `MATERIAL <- (T-OR-D<=15) [RHS<=5]` | #12025, #12028 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12200 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #12041, #12243, #12513 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12043 `MATERIAL <- (ERECTED<=13, LENGTH<=20, SPAN<=5) [RHS<=3]` | #12189, #12440, #12538 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12046 `MATERIAL <- (CLEAR-G<=15, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #12498, #12581 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12086 `MATERIAL <- (LENGTH<=10, LOCATION<=5, SPAN<=3, TYPE<=7) [RHS<=3]` | #12047, #12067, #12089, #12288, #12289, #12290, #12298, #12447, #12455, #12456, #12471, #12531, #12555 | condizione ridondante × 13 |
| RHS=MATERIAL, soglia 3 | #12126 `MATERIAL <- (CLEAR-G<=15, ERECTED<=13, LENGTH<=110, LOCATION<=6) [RHS<=3]` | #12048, #12232, #12364, #12554 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #12109 `MATERIAL <- (ERECTED<=8, LANES<=1.5, LENGTH<=50, REL-L<=0) [RHS<=3]` | #12049, #12141, #12156, #12171, #12247, #12508 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12050 `MATERIAL <- (ERECTED<=15, LENGTH<=110, LOCATION<=11, PURPOSE<=6, REL-L<=15) [RHS<=3]` | #12080, #12317, #12516 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #12142 `MATERIAL <- (ERECTED<=4, LENGTH<=80, LOCATION<=10) [RHS<=3]` | #12051, #12068, #12110, #12143, #12157, #12192, #12227, #12248, #12295, #12297, #12396, #12402, #12445, #12446, #12511 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #12191 `MATERIAL <- (ERECTED<=15, LENGTH<=30, LOCATION<=15, PURPOSE<=6) [RHS<=3]` | #12052, #12053, #12155, #12510, #12527, #12563 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12127 `MATERIAL <- (CLEAR-G<=15, ERECTED<=4, LENGTH<=150, LOCATION<=7) [RHS<=3]` | #12054, #12130 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12055 `MATERIAL <- (ERECTED<=15, LENGTH<=70, PURPOSE<=6, RIVER<=11) [RHS<=3]` | #12172, #12507, #12517 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12087 `MATERIAL <- (LENGTH<=0, LOCATION<=15, SPAN<=3, TYPE<=7) [RHS<=3]` | #12056, #12198, #12307, #12470, #12504 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12120 `MATERIAL <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=20) [RHS<=3]` | #12057, #12058, #12233, #12453 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12059 `MATERIAL <- (ERECTED<=12, ID<=1, LANES<=0.9, LENGTH<=150) [RHS<=3]` | #12060, #12388, #12476 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12091 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #12062, #12106, #12202, #12240, #12421, #12570 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #12063 `MATERIAL <- (ERECTED<=13, ID<=1, LANES<=1.5, LENGTH<=150, LOCATION<=15) [RHS<=3]` | #12461 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12128 `MATERIAL <- (CLEAR-G<=15, ERECTED<=4, LENGTH<=110, LOCATION<=8) [RHS<=3]` | #12066, #12162, #12163, #12167, #12222, #12279, #12303, #12369, #12384, #12431, #12495, #12506, #12565 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12251 `MATERIAL <- (CLEAR-G<=15, ERECTED<=6, LENGTH<=110, REL-L<=0) [RHS<=3]` | #12073, #12331, #12413 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12104 `MATERIAL <- (LANES<=1.5, LOCATION<=0, REL-L<=0, SPAN<=5) [RHS<=3]` | #12074, #12084, #12094, #12308, #12408, #12480, #12499, #12500, #12582 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12335 `MATERIAL <- (ERECTED<=3, LANES<=1.5, LENGTH<=150, SPAN<=5) [RHS<=3]` | #12079, #12346 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12294 `MATERIAL <- (ERECTED<=4, LENGTH<=110, REL-L<=0) [RHS<=3]` | #12081, #12129, #12183, #12190, #12195, #12258, #12318, #12378, #12401, #12443, #12526 | condizione ridondante × 11 |
| RHS=MATERIAL, soglia 3 | #12196 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=130, RIVER<=11) [RHS<=3]` | #12082, #12115, #12319, #12322 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #12600 `MATERIAL <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, TYPE<=7) [RHS<=3]` | #12096, #12097, #12098, #12218, #12230, #12269, #12283, #12312, #12314, #12315, #12323, #12457 | condizione ridondante × 12 |
| RHS=MATERIAL, soglia 3 | #12509 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=150, RIVER<=11) [RHS<=3]` | #12100, #12267, #12304, #12390 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #12136 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=40, REL-L<=0) [RHS<=3]` | #12101, #12188, #12212, #12216, #12377, #12424, #12560 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #12207 `MATERIAL <- (ERECTED<=13, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #12102, #12103, #12131, #12132, #12133, #12134, #12437, #12537, #12571, #12573, #12574, #12575, #12576 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=MATERIAL, soglia 3 | #12361 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=8, PURPOSE<=6, REL-L<=15) [RHS<=3]` | #12105, #12119, #12253, #12255, #12273, #12569, #12594 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12238 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, PURPOSE<=6, RIVER<=11, SPAN<=3) [RHS<=3]` | #12107, #12137, #12140, #12239 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12165 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=30) [RHS<=3]` | #12108, #12366 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12242 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=14, PURPOSE<=6) [RHS<=3]` | #12111, #12201, #12220, #12422, #12423 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #12114 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, SPAN<=3) [RHS<=3]` | #12178, #12371, #12449, #12540 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #12179 `MATERIAL <- (LENGTH<=70, LOCATION<=1, REL-L<=0) [RHS<=3]` | #12125, #12166, #12213, #12399, #12459, #12596 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12144 `MATERIAL <- (ERECTED<=15, LENGTH<=0, LOCATION<=15) [RHS<=3]` | #12170, #12193, #12265, #12275, #12332, #12358, #12493, #12564 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12204 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=15, REL-L<=1) [RHS<=3]` | #12145 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12146 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, REL-L<=1, RIVER<=11) [RHS<=3]` | #12148, #12252 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12147 `MATERIAL <- (ERECTED<=15, LOCATION<=1, PURPOSE<=6, TYPE<=15) [RHS<=3]` | #12485, #12542, #12592 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #12347 `MATERIAL <- (ERECTED<=7, LENGTH<=20) [RHS<=3]` | #12151, #12234, #12296 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12152 `MATERIAL <- (ERECTED<=13, LENGTH<=30, PURPOSE<=6) [RHS<=3]` | #12301 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12206 `MATERIAL <- (ERECTED<=10, LENGTH<=110, REL-L<=0, SPAN<=5) [RHS<=3]` | #12154, #12306, #12439 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12556 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=150, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=3]` | #12159, #12161 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12168 `MATERIAL <- (ID<=1, LENGTH<=40, LOCATION<=15, REL-L<=0) [RHS<=3]` | #12225, #12379, #12541 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12173 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=150, LOCATION<=15) [RHS<=3]` | #12281, #12520 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12477 `MATERIAL <- (ID<=1, LANES<=1.5, LENGTH<=150, REL-L<=0, RIVER<=11) [RHS<=3]` | #12175, #12551, #12552, #12595 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #12180 `MATERIAL <- (LENGTH<=20, LOCATION<=15, REL-L<=0) [RHS<=3]` | #12209, #12434 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12585 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=14) [RHS<=3]` | #12181, #12282, #12448, #12586 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #12185 `MATERIAL <- (CLEAR-G<=15, LOCATION<=0, REL-L<=0, SPAN<=5, TYPE<=7) [RHS<=3]` | #12186, #12365, #12465, #12488, #12583, #12599 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12187 `MATERIAL <- (ERECTED<=6, ID<=1, LENGTH<=110, REL-L<=0) [RHS<=3]` | #12214, #12215, #12352, #12372, #12373, #12375, #12376, #12393, #12409, #12410, #12522, #12523, #12528, #12553, #12559, #12562 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12194 `MATERIAL <- (ERECTED<=7, LENGTH<=150, LOCATION<=6, PURPOSE<=7) [RHS<=3]` | #12237, #12490 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12197 `MATERIAL <- (ERECTED<=13, LENGTH<=110, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=3]` | #12558, #12589 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12203 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=150, LOCATION<=7, SPAN<=5) [RHS<=3]` | #12354 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12211 `MATERIAL <- (ERECTED<=7, ID<=1, LENGTH<=150, LOCATION<=7) [RHS<=3]` | #12224, #12561 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12217 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=150, TYPE<=7) [RHS<=3]` | #12462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12268 `MATERIAL <- (LANES<=1.5, LENGTH<=140, LOCATION<=11, PURPOSE<=6, REL-L<=0) [RHS<=3]` | #12219, #12270, #12285, #12324, #12484 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12496 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=150, LOCATION<=7, REL-L<=15) [RHS<=3]` | #12223 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12330 `MATERIAL <- (ERECTED<=13, LENGTH<=70, REL-L<=0, TYPE<=7) [RHS<=3]` | #12226, #12266, #12395, #12397, #12400, #12403, #12442, #12444, #12519 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12394 `MATERIAL <- (ERECTED<=13, LENGTH<=150, LOCATION<=7, REL-L<=0) [RHS<=3]` | #12228, #12229, #12316, #12398, #12415, #12491, #12584 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12235 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=140) [RHS<=3]` | #12236, #12337, #12338, #12566, #12568 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12246 `MATERIAL <- (CLEAR-G<=15, ID<=1, LENGTH<=150, REL-L<=0, RIVER<=11, TYPE<=7) [RHS<=3]` | #12550 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12274 `MATERIAL <- (LENGTH<=130, LOCATION<=7, PURPOSE<=6, REL-L<=0, SPAN<=5) [RHS<=3]` | #12357, #12482, #12578 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12441 `MATERIAL <- (ERECTED<=6, LENGTH<=150, REL-L<=0, RIVER<=11) [RHS<=3]` | #12276, #12414, #12492, #12518 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #12359 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #12313, #12389 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12326 `MATERIAL <- (CLEAR-G<=15, ERECTED<=1, ID<=1, LENGTH<=110) [RHS<=3]` | #12454 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12345 `MATERIAL <- (ERECTED<=13, LENGTH<=110, PURPOSE<=6, RIVER<=11, TYPE<=7) [RHS<=3]` | #12545, #12546 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #12467 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=6, SPAN<=3) [RHS<=3]` | #12391 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12432 `MATERIAL <- (LANES<=1.5, LENGTH<=150, LOCATION<=9, REL-L<=0, TYPE<=7) [RHS<=3]` | #12417, #12433, #12539 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12567 `MATERIAL <- (ERECTED<=13, LANES<=1.5, LENGTH<=150, PURPOSE<=6) [RHS<=3]` | #12463 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12501 `MATERIAL <- (LANES<=1.5, LENGTH<=150, REL-L<=1, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=3]` | #12502, #12503, #12505 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #12924 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, PURPOSE<=6, RIVER<=11, TYPE<=4) [RHS<=0]` | #12603, #12738, #12818, #13161, #13237 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #12609 `MATERIAL <- (ID<=1, LENGTH<=110, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #12654, #12667, #12723, #12852, #12933, #12963, #13031, #13032, #13186, #13196, #13214, #13256, #13257, #13260, #13268, #13376, #13377, #13393, #13394, #13454 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12611 `MATERIAL <- (ERECTED<=1, LENGTH<=110, SPAN<=3) [RHS<=0]` | #12700, #12808, #12944, #12986, #13453 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13472 `MATERIAL <- (ERECTED<=11, LENGTH<=150, PURPOSE<=7, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=0]` | #12612 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12622 `MATERIAL <- (CLEAR-G<=15, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #12623, #13471 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13094 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #12626, #12653, #12678, #12680, #12717, #12718, #12845, #12950, #12978, #12993, #13017, #13027, #13066, #13068, #13105, #13225, #13245, #13251, #13283, #13312, #13321, #13417, #13465, #13466, #13467 | condizione ridondante × 25 |
| RHS=MATERIAL, soglia 0 | #12770 `MATERIAL <- (ERECTED<=7, LANES<=0.9, LENGTH<=150, REL-L<=1) [RHS<=0]` | #12629, #12638, #12639, #12906, #12909, #13391 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12802 `MATERIAL <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=150, LOCATION<=7) [RHS<=0]` | #12630, #12632, #12635, #12641, #12643, #12674, #12888, #12913 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12821 `MATERIAL <- (ERECTED<=6, LENGTH<=0, LOCATION<=15) [RHS<=0]` | #12631, #12634, #12636, #12640, #12644, #12645, #12647, #12649, #12683, #12684, #12708, #12709, #12710, #12711, #12712, #12848, #12863, #12900, #12901, #12903, #12904, #12905, #12907, #12911, #12914, #12915, #12958, #12960, #13000, #13001, #13004, #13006, #13013, #13035, #13036, #13037, #13039, #13086, #13087, #13088, #13089, #13090, #13093, #13116, #13119, #13138, #13143, #13179, #13215, #13218, #13219, #13359, #13360, #13361, #13362, #13363 | condizione ridondante × 55; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12706 `MATERIAL <- (ERECTED<=13, LENGTH<=150, LOCATION<=6, TYPE<=5) [RHS<=0]` | #12633, #12642, #12661, #12707, #12908, #12959, #12961 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12862 `MATERIAL <- (ERECTED<=6, LANES<=0.9, LENGTH<=150, LOCATION<=15) [RHS<=0]` | #12637, #12746, #12912, #13091, #13259 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12646 `MATERIAL <- (ERECTED<=6, LENGTH<=110, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #12648, #12782, #13122, #13127, #13443 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12787 `MATERIAL <- (LANES<=1.5, LOCATION<=0, REL-L<=0, TYPE<=3) [RHS<=0]` | #12650, #12885, #12886, #12895, #12916, #12988, #13224, #13375, #13379, #13380 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12987 `MATERIAL <- (ERECTED<=2, LANES<=1.5, LENGTH<=80) [RHS<=0]` | #12655, #12767, #12796, #12866, #12867, #12897, #13160, #13328 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13121 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #12656, #13120 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=MATERIAL, soglia 0 | #12658 `MATERIAL <- (ID<=1, LANES<=1.5, LENGTH<=150, SPAN<=5, TYPE<=3) [RHS<=0]` | #12881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13482 `MATERIAL <- (LANES<=1.5, LENGTH<=40, LOCATION<=4, TYPE<=4) [RHS<=0]` | #12659, #13045 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #12660 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, LOCATION<=13, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #12997, #13303, #13347 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #12662 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, LOCATION<=6, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #12953, #12990, #13002, #13046, #13070, #13226, #13247, #13313, #13349 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #12671 `MATERIAL <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=5) [RHS<=0]` | #12673 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13011 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=7, SPAN<=5, TYPE<=7) [RHS<=0]` | #12677, #12757, #12764, #12765, #12965, #13152, #13230 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12994 `MATERIAL <- (LANES<=1.5, LENGTH<=140, REL-L<=0, RIVER<=11, TYPE<=5) [RHS<=0]` | #12679, #12739, #12846, #12995, #13422 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12681 `MATERIAL <- (ERECTED<=7, LENGTH<=20, PURPOSE<=7, REL-L<=15) [RHS<=0]` | #12686, #12769, #12779, #12783, #12942, #13178, #13184 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #12682 `MATERIAL <- (ERECTED<=13, LENGTH<=30, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #12814, #13383 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12685 `MATERIAL <- (ERECTED<=6, LENGTH<=110, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #12816, #13040, #13144, #13442 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #13061 `MATERIAL <- (ERECTED<=3, LENGTH<=110, REL-L<=0) [RHS<=0]` | #12692, #12703, #12803, #12937, #12939, #13200, #13201, #13264, #13265 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 0 | #12929 `MATERIAL <- (ERECTED<=6, LENGTH<=110, REL-L<=0, SPAN<=5) [RHS<=0]` | #12695, #12838, #12893, #13117, #13118, #13216, #13217, #13474 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12698 `MATERIAL <- (ID<=1, LANES<=1.5, LENGTH<=150, REL-L<=0, TYPE<=3) [RHS<=0]` | #12724, #12991, #13402 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13028 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #12699, #13352, #13439 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #13085 `MATERIAL <- (ERECTED<=15, LANES<=1.5, LENGTH<=150, RIVER<=11, TYPE<=5) [RHS<=0]` | #12701, #13125, #13234 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12715 `MATERIAL <- (ERECTED<=6, ID<=1, LENGTH<=150, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #12882 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12719 `MATERIAL <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #12721, #12736, #12737, #12744, #12745, #12750, #12751, #12817, #12842, #12843, #12947, #12948, #12949, #13010, #13016, #13044, #13082, #13083, #13084, #13103, #13104, #13106, #13107, #13246, #13284, #13348, #13395, #13484 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #12729 `MATERIAL <- (LENGTH<=0, LOCATION<=15, SPAN<=3, TYPE<=5) [RHS<=0]` | #12726, #12732, #12733, #12828, #12857, #12871, #12874, #12875, #12878, #12917, #12918, #12927, #12954, #13024, #13048, #13050, #13051, #13054, #13100, #13135, #13137, #13221, #13279, #13280, #13302, #13304, #13308, #13309, #13334, #13335, #13336, #13338, #13343, #13344, #13405, #13428, #13430, #13477 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=MATERIAL, soglia 0 | #12731 `MATERIAL <- (LENGTH<=40, LOCATION<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #12727, #12872, #12873, #12919, #13053, #13057, #13077, #13136, #13281, #13282, #13407, #13419 | condizione ridondante × 12 |
| RHS=MATERIAL, soglia 0 | #13003 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=14, TYPE<=5) [RHS<=0]` | #12740, #12829, #13374 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #12741 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #13355 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13480 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, TYPE<=5) [RHS<=0]` | #12742 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12775 `MATERIAL <- (LANES<=0.9, LENGTH<=20, REL-L<=0, RIVER<=11) [RHS<=0]` | #12743, #12971, #12973, #12974, #12975, #12980, #13102, #13412 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12780 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=140, REL-L<=1, SPAN<=5) [RHS<=0]` | #12747, #12749, #12781, #12807, #12847, #12869, #12870, #13097, #13159, #13293, #13294, #13392 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #12989 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=7, RIVER<=11, SPAN<=5) [RHS<=0]` | #12758, #13228, #13229, #13455 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12795 `MATERIAL <- (CLEAR-G<=15, ERECTED<=1, LENGTH<=110) [RHS<=0]` | #12768, #12778, #12941, #13112, #13275, #13351, #13357 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #12920 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #12772, #13064, #13134 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13416 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, TYPE<=4) [RHS<=0]` | #12777, #12880, #13170, #13271, #13415 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=MATERIAL, soglia 0 | #12819 `MATERIAL <- (ERECTED<=3, LENGTH<=80, LOCATION<=7) [RHS<=0]` | #12800, #12820, #12934, #13060, #13139, #13385 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #12815 `MATERIAL <- (ERECTED<=15, LANES<=1.5, LENGTH<=150, LOCATION<=15, TYPE<=5) [RHS<=0]` | #13287 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12824 `MATERIAL <- (ERECTED<=1, LENGTH<=110, LOCATION<=15) [RHS<=0]` | #13381 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12826 `MATERIAL <- (ERECTED<=1, LENGTH<=150, LOCATION<=7) [RHS<=0]` | #12938, #13175, #13398 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #12830 `MATERIAL <- (ERECTED<=15, LOCATION<=1, PURPOSE<=6, TYPE<=7) [RHS<=0]` | #13187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12832 `MATERIAL <- (ERECTED<=13, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #12833, #12879, #12992, #13274 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12985 `MATERIAL <- (ERECTED<=2, LANES<=0.9, LENGTH<=150) [RHS<=0]` | #12839, #13296 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #13062 `MATERIAL <- (ERECTED<=6, LENGTH<=0, REL-L<=15) [RHS<=0]` | #12841, #12928, #12930, #12945, #13081, #13327, #13329, #13332, #13333 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #12861 `MATERIAL <- (ERECTED<=15, LANES<=0.9, LENGTH<=150, LOCATION<=3) [RHS<=0]` | #12849, #12889, #12890, #12967, #13092, #13441 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #12853 `MATERIAL <- (ID<=1, LENGTH<=150, REL-L<=0, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=0]` | #13299 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13149 `MATERIAL <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=0]` | #12926, #13192, #13317, #13437 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #12940 `MATERIAL <- (ID<=1, LENGTH<=150, LOCATION<=4, TYPE<=5) [RHS<=0]` | #13222, #13401 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #12943 `MATERIAL <- (ERECTED<=13, LANES<=0.9, LENGTH<=150, TYPE<=5) [RHS<=0]` | #12946, #13233, #13358 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12955 `MATERIAL <- (LENGTH<=70, PURPOSE<=6, REL-L<=15, SPAN<=3, TYPE<=3) [RHS<=0]` | #13305, #13345 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #13123 `MATERIAL <- (ERECTED<=4, LENGTH<=110, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #12956, #12957, #13382 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12968 `MATERIAL <- (LANES<=1.5, LENGTH<=140, LOCATION<=11, PURPOSE<=6, REL-L<=15, TYPE<=4) [RHS<=0]` | #12969, #12970, #13418 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13012 `MATERIAL <- (ERECTED<=15, LANES<=0.9, LENGTH<=150, REL-L<=1, RIVER<=11) [RHS<=0]` | #13038, #13440 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #13029 `MATERIAL <- (ERECTED<=0, LOCATION<=15, PURPOSE<=6) [RHS<=0]` | #13378 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13052 `MATERIAL <- (LENGTH<=130, LOCATION<=7, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #13055, #13065, #13141 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13071 `MATERIAL <- (CLEAR-G<=15, ERECTED<=6, ID<=1, LENGTH<=110, PURPOSE<=6) [RHS<=0]` | #13286, #13447, #13449 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #13232 `MATERIAL <- (ERECTED<=13, LANES<=1.5, LENGTH<=150, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #13072, #13272 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #13073 `MATERIAL <- (ERECTED<=6, LENGTH<=150, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=0]` | #13473 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13124 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #13276 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13180 `MATERIAL <- (ERECTED<=10, LENGTH<=110, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #13126 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13182 `MATERIAL <- (ERECTED<=4, LENGTH<=110, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #13128, #13129, #13131 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #13181 `MATERIAL <- (ERECTED<=15, LENGTH<=70, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #13130, #13145, #13183, #13258 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13146 `MATERIAL <- (ERECTED<=2, ID<=1, LOCATION<=7, REL-L<=0, SPAN<=3) [RHS<=0]` | #13147, #13432 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #13173 `MATERIAL <- (ERECTED<=1, LOCATION<=10, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=0]` | #13174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13185 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #13356 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13189 `MATERIAL <- (ERECTED<=1, LOCATION<=7, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #13190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13248 `MATERIAL <- (LANES<=1.5, LENGTH<=150, LOCATION<=9, REL-L<=0, TYPE<=5) [RHS<=0]` | #13227, #13249 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13448 `MATERIAL <- (ERECTED<=13, ID<=1, LANES<=0.9, LENGTH<=150, TYPE<=5) [RHS<=0]` | #13295, #13451 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13406 `MATERIAL <- (LANES<=1.5, LENGTH<=20, LOCATION<=15, SPAN<=5, TYPE<=5) [RHS<=0]` | #13339, #13340, #13372 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #13429 `MATERIAL <- (LENGTH<=130, REL-L<=0, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=0]` | #13373 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13390 `MATERIAL <- (LANES<=1.5, LOCATION<=1, PURPOSE<=6, REL-L<=0, TYPE<=3) [RHS<=0]` | #13470 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13564 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #13488, #13492, #13493, #13514, #13515, #13569, #13572 | condizione ridondante × 7 |
| RHS=SPAN, soglia 6 | #13656 `SPAN <- (ID<=1, LENGTH<=90, TYPE<=5) [RHS<=6]` | #13489, #13490, #13503, #13519, #13540, #13541, #13581, #13594, #13600, #13603, #13607, #13615, #13616, #13632, #13633, #13638, #13662, #13678, #13690, #13705, #13709, #13710 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13491 `SPAN <- (ID<=1, LANES<=1.5, LOCATION<=3, MATERIAL<=2, PURPOSE<=6, REL-L<=15, RIVER<=11) [RHS<=6]` | #13542, #13549, #13606, #13637, #13653 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13495 `SPAN <- (ERECTED<=6, ID<=1, LANES<=1.5, LOCATION<=3, PURPOSE<=6, T-OR-D<=15) [RHS<=6]` | #13506 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13544 `SPAN <- (ERECTED<=0, RIVER<=11) [RHS<=6]` | #13496, #13497, #13517, #13528, #13593, #13654, #13681, #13684 | condizione ridondante × 8 |
| RHS=SPAN, soglia 6 | #13498 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=1) [RHS<=6]` | #13618, #13619, #13621 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #13499 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=1) [RHS<=6]` | #13699 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13500 `SPAN <- (ID<=1, LENGTH<=50, PURPOSE<=6) [RHS<=6]` | #13501, #13567, #13584, #13630, #13712 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13504 `SPAN <- (LENGTH<=150, LOCATION<=1, TYPE<=5) [RHS<=6]` | #13552, #13553, #13610, #13611 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #13505 `SPAN <- (LENGTH<=40, PURPOSE<=6, RIVER<=11) [RHS<=6]` | #13559, #13714 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13508 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=3, MATERIAL<=2, REL-L<=15) [RHS<=6]` | #13518, #13682, #13701 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #13509 `SPAN <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #13529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13537 `SPAN <- (ERECTED<=2, ID<=1, LANES<=1.5, PURPOSE<=6, REL-L<=15, RIVER<=11) [RHS<=6]` | #13510, #13583, #13631, #13645 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13512 `SPAN <- (ERECTED<=15, LENGTH<=80, RIVER<=13) [RHS<=6]` | #13532, #13533 | sbilanciata × 2 |
| RHS=SPAN, soglia 6 | #13614 `SPAN <- (LENGTH<=20, LOCATION<=2) [RHS<=6]` | #13513 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13524 `SPAN <- (LENGTH<=150, LOCATION<=3, REL-L<=0, TYPE<=5) [RHS<=6]` | #13545, #13680 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13525 `SPAN <- (ERECTED<=9, LENGTH<=90, TYPE<=5) [RHS<=6]` | #13551, #13604, #13642, #13676, #13724 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13526 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=7, PURPOSE<=6, RIVER<=11, T-OR-D<=15) [RHS<=6]` | #13591, #13592 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #13527 `SPAN <- (ERECTED<=6, LANES<=1.5, LOCATION<=3, PURPOSE<=6, RIVER<=13, T-OR-D<=15) [RHS<=6]` | #13570, #13590, #13648, #13673 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #13720 `SPAN <- (ERECTED<=1, LENGTH<=150) [RHS<=6]` | #13531, #13713 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13722 `SPAN <- (ERECTED<=9, LENGTH<=80) [RHS<=6]` | #13534 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13550 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=3, RIVER<=13, T-OR-D<=15, TYPE<=5) [RHS<=6]` | #13675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13708 `SPAN <- (ID<=1, LENGTH<=150, LOCATION<=4) [RHS<=6]` | #13557 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13715 `SPAN <- (LENGTH<=150, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #13558, #13595 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13723 `SPAN <- (ERECTED<=15, LENGTH<=20) [RHS<=6]` | #13563 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13596 `SPAN <- (LOCATION<=0, MATERIAL<=4, PURPOSE<=7, T-OR-D<=15, TYPE<=7) [RHS<=6]` | #13565, #13605, #13608, #13639, #13667, #13700 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #13643 `SPAN <- (ERECTED<=15, LENGTH<=50, REL-L<=1) [RHS<=6]` | #13568, #13579, #13612, #13634, #13669, #13679, #13702, #13703 | condizione ridondante × 8 |
| RHS=SPAN, soglia 6 | #13571 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=15) [RHS<=6]` | #13695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13644 `SPAN <- (ID<=1, LENGTH<=50, T-OR-D<=15) [RHS<=6]` | #13573, #13655 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13576 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=2, RIVER<=13, T-OR-D<=15) [RHS<=6]` | #13658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13623 `SPAN <- (ERECTED<=6, LANES<=1.5, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #13582, #13627, #13685, #13691 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #13686 `SPAN <- (ERECTED<=15, LANES<=0.9, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #13586, #13640, #13725 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #13588 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=2, T-OR-D<=15) [RHS<=6]` | #13694 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13613 `SPAN <- (LENGTH<=140, LOCATION<=1) [RHS<=6]` | #13717 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13629 `SPAN <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=15) [RHS<=6]` | #13635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13693 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=3, REL-L<=1) [RHS<=6]` | #13660 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13670 `SPAN <- (LENGTH<=140, LOCATION<=2, RIVER<=13) [RHS<=6]` | #13707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13683 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=3, PURPOSE<=6, REL-L<=15) [RHS<=6]` | #13674 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13688 `SPAN <- (LENGTH<=40, REL-L<=0, TYPE<=5) [RHS<=6]` | #13696 | condizione ridondante × 1 |
| RHS=SPAN, soglia 4 | #13733 `SPAN <- (ERECTED<=0, LENGTH<=120) [RHS<=4]` | #13726, #13728 | condizione ridondante × 2 |
| RHS=SPAN, soglia 4 | #13729 `SPAN <- (ERECTED<=1, ID<=1, LENGTH<=70) [RHS<=4]` | #13727 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #14184 `SPAN <- (ID<=1, LENGTH<=90, LOCATION<=0) [RHS<=0]` | #13735, #13736, #13741, #13742, #13743, #13744, #13749, #13750, #13764, #13770, #13777, #13783, #13784, #13785, #13786, #13787, #13788, #13790, #13804, #13806, #13809, #13815, #13822, #13823, #13824, #13825, #13826, #13831, #13834, #13837, #13838, #13839, #13840, #13853, #13854, #13880, #13883, #13886, #13888, #13889, #13893, #13894, #13897, #13903, #13904, #13905, #13906, #13909, #13919, #13920, #13924, #13938, #13952, #13955, #13959, #13960, #13980, #13981, #13983, #13984, #13989, #14017, #14029, #14030, #14031, #14032, #14035, #14045, #14046, #14047, #14048, #14052, #14053, #14061, #14063, #14081, #14082, #14086, #14091, #14105, #14109, #14112, #14133, #14134, #14137, #14138, #14139, #14140, #14141, #14143, #14144, #14151, #14152, #14159, #14163, #14171, #14172, #14174, #14176, #14177, #14178, #14185, #14192, #14193, #14194 | condizione ridondante × 104; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #13811 `SPAN <- (ERECTED<=0, ID<=1, LANES<=1.5, LOCATION<=8) [RHS<=0]` | #13760, #13779, #13780, #13801, #13874, #13875, #13896, #13927, #13928, #13939, #13957, #13958, #14008, #14060, #14115, #14128, #14129 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=SPAN, soglia 0 | #13763 `SPAN <- (ERECTED<=6, LENGTH<=0, RIVER<=11) [RHS<=0]` | #13766, #13820, #13944, #13972, #13993, #14058, #14072, #14117, #14162 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #14148 `SPAN <- (ERECTED<=6, LENGTH<=0, REL-L<=0) [RHS<=0]` | #13776, #13821, #14016 | condizione ridondante × 3 |
| RHS=SPAN, soglia 0 | #14199 `SPAN <- (ERECTED<=1, LENGTH<=30) [RHS<=0]` | #13781, #13962, #14009, #14033, #14057, #14093, #14094, #14095, #14160, #14180 | condizione ridondante × 10 |
| RHS=SPAN, soglia 0 | #14201 `SPAN <- (ERECTED<=3, LENGTH<=0) [RHS<=0]` | #13782 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #13797 `SPAN <- (CLEAR-G<=15, ERECTED<=6, LANES<=1.5, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #13860, #13861, #13863, #13868, #13869, #13870, #13892, #13915, #13916, #13982, #13994, #13995, #14001, #14025, #14101, #14124, #14182 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=SPAN, soglia 0 | #14149 `SPAN <- (ERECTED<=0, LOCATION<=1) [RHS<=0]` | #13810, #13881, #13908, #14154 | condizione ridondante × 4 |
| RHS=SPAN, soglia 0 | #14096 `SPAN <- (ERECTED<=6, LANES<=1.5, LENGTH<=0) [RHS<=0]` | #14097, #14161 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14205 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #14435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14206 `REL-L <- (CLEAR-G<=15, LENGTH<=10, RIVER<=11) [RHS<=2]` | #14225, #14226, #14314, #14416, #14495 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14211 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14399 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14454 `REL-L <- (ERECTED<=8, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14212, #14213, #14357, #14471, #14526 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #14248 `REL-L <- (ERECTED<=10, MATERIAL<=4, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14215, #14362, #14479, #14483, #14489 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14217 `REL-L <- (ID<=1, LENGTH<=150, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14273, #14391, #14431, #14520 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14224 `REL-L <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #14227, #14373, #14403, #14419, #14420, #14470, #14515 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14230 `REL-L <- (ERECTED<=15, LENGTH<=0, RIVER<=11) [RHS<=2]` | #14228, #14243, #14332, #14334, #14335, #14359, #14360, #14368, #14369, #14376, #14436, #14437, #14438, #14439, #14442, #14443, #14467, #14478, #14486, #14509 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=REL-L, soglia 2 | #14238 `REL-L <- (LENGTH<=150, MATERIAL<=4, PURPOSE<=6, TYPE<=4) [RHS<=2]` | #14236, #14237, #14338 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14239 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14247, #14266, #14321 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14340 `REL-L <- (LENGTH<=110, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #14240, #14339 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14361 `REL-L <- (LENGTH<=10, MATERIAL<=2, PURPOSE<=7) [RHS<=2]` | #14241, #14242, #14316, #14429, #14521, #14522 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14244 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=11, SPAN<=15) [RHS<=2]` | #14395 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14246 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=2]` | #14444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14260 `REL-L <- (ERECTED<=8, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14251, #14252, #14371, #14434, #14499, #14541 | condizione ridondante × 6 |
| RHS=REL-L, soglia 2 | #14324 `REL-L <- (ERECTED<=2, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=2]` | #14255, #14411 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14566 `REL-L <- (ERECTED<=0, LENGTH<=70) [RHS<=2]` | #14291, #14384, #14424, #14567 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14292 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=11, SPAN<=15) [RHS<=2]` | #14297 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14426 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=15) [RHS<=2]` | #14317, #14318 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14560 `REL-L <- (LENGTH<=30, LOCATION<=12, PURPOSE<=6) [RHS<=2]` | #14348, #14449, #14496, #14525 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #14427 `REL-L <- (CLEAR-G<=15, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #14349, #14428, #14481, #14514 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14385 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #14397 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14557 `REL-L <- (CLEAR-G<=15, LENGTH<=150, TYPE<=4) [RHS<=2]` | #14407 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14415 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=60, LOCATION<=15) [RHS<=2]` | #14418, #14456, #14457, #14458, #14460 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 2 | #14441 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, RIVER<=11) [RHS<=2]` | #14545, #14546 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14580 `REL-L <- (CLEAR-G<=15, ERECTED<=15, ID<=1, LANES<=1.5, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=1]` | #14651, #14652, #14661, #14662 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14589 `REL-L <- (ERECTED<=9, ID<=1, LENGTH<=150, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #14769, #14780, #14837, #14933, #14934, #14952, #15023, #15024 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #14595 `REL-L <- (ERECTED<=14, ID<=1, LENGTH<=150, RIVER<=13, TYPE<=4) [RHS<=1]` | #14596, #14601, #14684, #14766 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #14615 `REL-L <- (LENGTH<=0, MATERIAL<=4, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #14614, #14744 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14886 `REL-L <- (ERECTED<=0, LENGTH<=70, TYPE<=6) [RHS<=1]` | #14696, #14894, #14927 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14699 `REL-L <- (ERECTED<=13, ID<=1, LENGTH<=150, TYPE<=4) [RHS<=1]` | #14767 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14891 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, SPAN<=5) [RHS<=1]` | #14775, #15022 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #15183 `REL-L <- (ERECTED<=13, ID<=1, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #15541, #15542, #15544, #15926, #15927, #15928, #16004, #16006, #16007, #16065, #16066, #16067 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 0 | #16020 `REL-L <- (CLEAR-G<=15, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #15697, #15698 | condizione ridondante × 2 |
| RHS=TYPE, soglia 8 | #16230 `TYPE <- (ERECTED<=6, RIVER<=1) [RHS<=8]` | #16212 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #16215 `TYPE <- (T-OR-D<=15) [RHS<=8]` | #16218, #16231 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16289 `TYPE <- (LANES<=0.9, LENGTH<=100, MATERIAL<=4, REL-L<=1, RIVER<=11) [RHS<=7]` | #16232, #16393, #16471 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16395 `TYPE <- (ID<=1, LENGTH<=150, LOCATION<=4, MATERIAL<=4) [RHS<=7]` | #16233, #16277 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16234 `TYPE <- (LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=7]` | #16412 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16673 `TYPE <- (LANES<=1.5, LENGTH<=70, MATERIAL<=4, RIVER<=11) [RHS<=7]` | #16235, #16268, #16639 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16236 `TYPE <- (ID<=1, LANES<=1.5, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #16280, #16485 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16237 `TYPE <- (ID<=1, LENGTH<=140, RIVER<=11, SPAN<=5) [RHS<=7]` | #16386, #16675 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16410 `TYPE <- (LANES<=0.9, LENGTH<=140, MATERIAL<=4, REL-L<=0, SPAN<=5) [RHS<=7]` | #16238, #16382, #16489, #16650 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #16239 `TYPE <- (ERECTED<=2, LENGTH<=140, SPAN<=5) [RHS<=7]` | #16284, #16290, #16296, #16297, #16364, #16379, #16455, #16476, #16531, #16545, #16558, #16597, #16604, #16617, #16729, #16730, #16751, #16763, #16772 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #16240 `TYPE <- (CLEAR-G<=15, ERECTED<=6, LENGTH<=110, RIVER<=11) [RHS<=7]` | #16242, #16300, #16430, #16585 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16241 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=70, RIVER<=11) [RHS<=7]` | #16263, #16299, #16315, #16317, #16319, #16434, #16437, #16457, #16494, #16547, #16581, #16600, #16607, #16608, #16645, #16690, #16692, #16710, #16741, #16743, #16748 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=TYPE, soglia 7 | #16243 `TYPE <- (ERECTED<=5, LENGTH<=100, MATERIAL<=4, REL-L<=0) [RHS<=7]` | #16291, #16322, #16336, #16338, #16559, #16634, #16726, #16757 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16295 `TYPE <- (CLEAR-G<=15, LENGTH<=90, LOCATION<=11, REL-L<=0) [RHS<=7]` | #16245, #16257, #16344, #16352, #16363, #16615 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #16247 `TYPE <- (CLEAR-G<=15, LENGTH<=120, LOCATION<=0) [RHS<=7]` | #16507 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16539 `TYPE <- (LENGTH<=30, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #16249, #16622 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16250 `TYPE <- (ERECTED<=6, LENGTH<=80, RIVER<=11) [RHS<=7]` | #16301, #16439, #16448, #16537, #16611, #16698, #16699, #16700 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #16251 `TYPE <- (ERECTED<=11, LENGTH<=70, RIVER<=11) [RHS<=7]` | #16333, #16334, #16465, #16467, #16469, #16609, #16612, #16633 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #16252 `TYPE <- (ID<=1, LANES<=1.5, LENGTH<=100, MATERIAL<=4, PURPOSE<=6) [RHS<=7]` | #16411, #16752 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16256 `TYPE <- (CLEAR-G<=15, LENGTH<=100, LOCATION<=7, PURPOSE<=7, REL-L<=0) [RHS<=7]` | #16375, #16530, #16614, #16636 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16442 `TYPE <- (LANES<=1.5, LENGTH<=150, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #16258, #16285, #16308, #16512, #16514, #16574 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16441 `TYPE <- (LANES<=1.5, LENGTH<=100, LOCATION<=15, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #16259, #16286, #16443, #16575, #16576 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16391 `TYPE <- (ERECTED<=11, LENGTH<=100, RIVER<=11, SPAN<=5) [RHS<=7]` | #16261, #16376, #16728, #16733, #16735 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16371 `TYPE <- (LANES<=1.5, LOCATION<=0, REL-L<=0, SPAN<=15) [RHS<=7]` | #16265, #16661 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16635 `TYPE <- (CLEAR-G<=15, LENGTH<=100, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=7]` | #16266, #16705, #16736 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16267 `TYPE <- (LANES<=1.5, LENGTH<=100, LOCATION<=15, MATERIAL<=4, PURPOSE<=6) [RHS<=7]` | #16640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16407 `TYPE <- (ID<=1, LENGTH<=20, MATERIAL<=2) [RHS<=7]` | #16269, #16274, #16339, #16361, #16366, #16388, #16562 | condizione ridondante × 7 |
| RHS=TYPE, soglia 7 | #16538 `TYPE <- (LENGTH<=70, LOCATION<=10, MATERIAL<=2) [RHS<=7]` | #16272, #16278, #16359, #16396, #16621, #16720 | condizione ridondante × 6 |
| RHS=TYPE, soglia 7 | #16275 `TYPE <- (CLEAR-G<=15, LENGTH<=70, REL-L<=0, RIVER<=1) [RHS<=7]` | #16313, #16479, #16662 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16719 `TYPE <- (LENGTH<=100, LOCATION<=12, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #16276, #16369, #16383 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16282 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=100, PURPOSE<=6, RIVER<=11) [RHS<=7]` | #16654, #16655 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16283 `TYPE <- (ERECTED<=0, LANES<=0.9, RIVER<=11) [RHS<=7]` | #16303, #16309, #16491, #16603, #16620, #16653 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16287 `TYPE <- (LANES<=1.5, LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=11) [RHS<=7]` | #16513, #16689 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16288 `TYPE <- (LANES<=1.5, LENGTH<=90, MATERIAL<=4, REL-L<=1, RIVER<=11) [RHS<=7]` | #16472, #16688 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16292 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LANES<=1.5, LOCATION<=1, SPAN<=5) [RHS<=7]` | #16302 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16294 `TYPE <- (CLEAR-G<=15, LENGTH<=90, LOCATION<=2, REL-L<=1) [RHS<=7]` | #16660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16456 `TYPE <- (ERECTED<=15, LENGTH<=100, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #16298, #16498, #16565, #16663 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16305 `TYPE <- (CLEAR-G<=15, ERECTED<=0, LANES<=1.5, RIVER<=11) [RHS<=7]` | #16451, #16628 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16631 `TYPE <- (LENGTH<=20, MATERIAL<=2, RIVER<=1) [RHS<=7]` | #16310, #16413, #16647 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16649 `TYPE <- (LENGTH<=70, LOCATION<=10, MATERIAL<=2, RIVER<=1) [RHS<=7]` | #16311, #16312, #16415, #16416, #16588, #16589, #16590, #16674, #16761 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=TYPE, soglia 7 | #16320 `TYPE <- (ID<=1, LANES<=1.5, LENGTH<=140, LOCATION<=15, SPAN<=5) [RHS<=7]` | #16502 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16323 `TYPE <- (ERECTED<=15, LENGTH<=30, PURPOSE<=6, REL-L<=0) [RHS<=7]` | #16349, #16560, #16725 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16438 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=40, LOCATION<=15) [RHS<=7]` | #16326, #16499, #16551, #16643, #16664 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16327 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=10, RIVER<=11, SPAN<=5) [RHS<=7]` | #16737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16506 `TYPE <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=15, SPAN<=5) [RHS<=7]` | #16328 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16330 `TYPE <- (ERECTED<=6, LENGTH<=140, LOCATION<=14, REL-L<=0) [RHS<=7]` | #16329, #16454 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16626 `TYPE <- (ERECTED<=2, LANES<=0.9, LENGTH<=140) [RHS<=7]` | #16331, #16378, #16400, #16432, #16535, #16544, #16583, #16696 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16332 `TYPE <- (ERECTED<=6, LENGTH<=100, LOCATION<=15, REL-L<=0) [RHS<=7]` | #16646, #16715 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16466 `TYPE <- (ERECTED<=10, LENGTH<=80, LOCATION<=7) [RHS<=7]` | #16335, #16337, #16433, #16435, #16440, #16459, #16518, #16519, #16548, #16550, #16598, #16618, #16619, #16697, #16727, #16747 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16473 `TYPE <- (CLEAR-G<=15, LENGTH<=90, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=7]` | #16340, #16370 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16656 `TYPE <- (LENGTH<=100, LOCATION<=12, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #16341, #16402, #16492 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16657 `TYPE <- (LENGTH<=70, LOCATION<=15, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #16342 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16355 `TYPE <- (CLEAR-G<=15, LENGTH<=90, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=7]` | #16343, #16528, #16529 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #16505 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=10, SPAN<=3) [RHS<=7]` | #16354, #16368, #16385, #16571 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #16357 `TYPE <- (CLEAR-G<=15, LENGTH<=100, LOCATION<=4, PURPOSE<=6) [RHS<=7]` | #16722 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16358 `TYPE <- (CLEAR-G<=15, LENGTH<=110, LOCATION<=1, PURPOSE<=6) [RHS<=7]` | #16384, #16721, #16760 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16360 `TYPE <- (LANES<=1.5, LOCATION<=1, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=7]` | #16387, #16595, #16681 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16362 `TYPE <- (ID<=1, LENGTH<=150, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=7]` | #16414 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16365 `TYPE <- (LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=7]` | #16429, #16711 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16444 `TYPE <- (LANES<=1.5, LENGTH<=100, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=7]` | #16367, #16671 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16372 `TYPE <- (LANES<=1.5, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #16591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16373 `TYPE <- (LENGTH<=100, PURPOSE<=6, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=7]` | #16666 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16374 `TYPE <- (LANES<=1.5, LENGTH<=70, LOCATION<=15, MATERIAL<=4) [RHS<=7]` | #16753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16524 `TYPE <- (CLEAR-G<=15, ID<=1, LENGTH<=40, LOCATION<=15) [RHS<=7]` | #16389, #16428 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16398 `TYPE <- (ID<=1, LENGTH<=100, LOCATION<=15, MATERIAL<=4) [RHS<=7]` | #16523 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16495 `TYPE <- (ERECTED<=7, LANES<=0.9, LENGTH<=140, LOCATION<=15) [RHS<=7]` | #16399, #16426, #16503, #16520, #16582 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16431 `TYPE <- (CLEAR-G<=15, ERECTED<=6, LENGTH<=140, LOCATION<=14) [RHS<=7]` | #16401, #16564 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16577 `TYPE <- (ERECTED<=11, LENGTH<=100, REL-L<=0, SPAN<=5) [RHS<=7]` | #16405, #16419, #16445, #16702, #16731 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16406 `TYPE <- (ERECTED<=6, LENGTH<=140, REL-L<=0, RIVER<=11) [RHS<=7]` | #16447, #16755 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16408 `TYPE <- (LANES<=1.5, LENGTH<=140, MATERIAL<=2, REL-L<=0, SPAN<=5) [RHS<=7]` | #16424, #16703 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16409 `TYPE <- (LANES<=1.5, LENGTH<=90, MATERIAL<=4, REL-L<=0, SPAN<=5) [RHS<=7]` | #16422, #16423, #16651, #16652 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #16421 `TYPE <- (CLEAR-G<=15, ERECTED<=2, LENGTH<=140) [RHS<=7]` | #16418, #16458 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16420 `TYPE <- (ERECTED<=0, LANES<=1.5, PURPOSE<=6) [RHS<=7]` | #16527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16536 `TYPE <- (ERECTED<=6, ID<=1, LENGTH<=100, REL-L<=15) [RHS<=7]` | #16425, #16555, #16584, #16586, #16587 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16578 `TYPE <- (ERECTED<=5, LENGTH<=100, REL-L<=15, SPAN<=5) [RHS<=7]` | #16427, #16734 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16436 `TYPE <- (CLEAR-G<=15, ERECTED<=12, LENGTH<=100, LOCATION<=11) [RHS<=7]` | #16496, #16521, #16549, #16716 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16749 `TYPE <- (ERECTED<=3, LENGTH<=140, MATERIAL<=2) [RHS<=7]` | #16446, #16543, #16732 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16450 `TYPE <- (ERECTED<=6, LANES<=1.5, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #16627, #16629, #16759 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16460 `TYPE <- (ERECTED<=6, LENGTH<=100, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #16739 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16462 `TYPE <- (ERECTED<=7, LENGTH<=150, LOCATION<=7, MATERIAL<=4) [RHS<=7]` | #16478, #16484, #16542, #16561, #16563, #16566, #16746, #16756 | condizione ridondante × 8 |
| RHS=TYPE, soglia 7 | #16470 `TYPE <- (CLEAR-G<=15, ID<=3, LENGTH<=70, RIVER<=11, SPAN<=5) [RHS<=7]` | #16483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16771 `TYPE <- (ERECTED<=2, LENGTH<=80) [RHS<=7]` | #16474, #16475, #16477, #16481, #16482, #16497, #16501, #16546, #16605, #16723, #16750 | condizione ridondante × 11 |
| RHS=TYPE, soglia 7 | #16569 `TYPE <- (ID<=1, LENGTH<=40, PURPOSE<=6, REL-L<=0) [RHS<=7]` | #16480 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16486 `TYPE <- (ID<=1, LENGTH<=150, LOCATION<=4, REL-L<=0) [RHS<=7]` | #16691, #16693, #16694 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16488 `TYPE <- (ID<=1, LENGTH<=40, LOCATION<=15, REL-L<=0) [RHS<=7]` | #16683 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16508 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=8, RIVER<=11) [RHS<=7]` | #16596 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16764 `TYPE <- (ID<=1, LENGTH<=150, LOCATION<=8, SPAN<=3) [RHS<=7]` | #16572, #16668, #16754, #16767 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16593 `TYPE <- (ID<=1, LENGTH<=40, REL-L<=0, SPAN<=5) [RHS<=7]` | #16594, #16707, #16718 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16599 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=7]` | #16610 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16630 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=15, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #16706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16632 `TYPE <- (LENGTH<=0, MATERIAL<=2, RIVER<=11) [RHS<=7]` | #16677 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16637 `TYPE <- (CLEAR-G<=15, LENGTH<=90, LOCATION<=15, REL-L<=0, SPAN<=5) [RHS<=7]` | #16680 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16676 `TYPE <- (ID<=1, LENGTH<=90, MATERIAL<=4, RIVER<=11) [RHS<=7]` | #16695, #16717 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #16826 `TYPE <- (LANES<=0.9, LENGTH<=100, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=6]` | #16773, #16817, #16818, #16926, #16957, #16998, #17241, #17319, #17530 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #17013 `TYPE <- (ERECTED<=6, ID<=1, LENGTH<=60, REL-L<=1) [RHS<=6]` | #16774, #16879, #16992 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #17042 `TYPE <- (ERECTED<=11, LENGTH<=20, REL-L<=0, SPAN<=5) [RHS<=6]` | #16779, #16786, #16787, #16928, #16929, #16930, #16932, #16933, #16934, #16935, #17015, #17129, #17131, #17132, #17133, #17201, #17202, #17203, #17287, #17288, #17289, #17290, #17292, #17324, #17423, #17511, #17517, #17518, #17519, #17520 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17141 `TYPE <- (LANES<=1.5, LENGTH<=110, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #16785, #16878, #17008, #17053, #17253, #17254, #17255, #17314, #17332, #17356, #17532 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16795 `TYPE <- (ID<=1, LANES<=1.5, LENGTH<=150, LOCATION<=1) [RHS<=6]` | #16788, #16789, #16793, #16814, #16815, #16820, #16821, #16851, #16852, #16859, #16871, #16880, #16895, #16896, #16898, #16908, #16938, #16993, #17003, #17006, #17051, #17065, #17105, #17365, #17413, #17498 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=TYPE, soglia 6 | #17009 `TYPE <- (LANES<=1.5, LENGTH<=140, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5, T-OR-D<=15) [RHS<=6]` | #16794, #17063, #17335, #17351, #17406 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #16946 `TYPE <- (ERECTED<=15, LENGTH<=80, LOCATION<=2) [RHS<=6]` | #16797, #16907, #16919, #16920, #16922, #16947, #16948, #16949, #16985, #16986, #16988, #17057, #17085, #17086, #17088, #17094, #17212, #17231, #17271, #17272, #17273, #17274, #17276, #17277, #17279, #17478, #17479, #17492, #17494, #17502, #17504 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 6 | #16803 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=3, RIVER<=11, T-OR-D<=15) [RHS<=6]` | #17282 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #16822 `TYPE <- (CLEAR-G<=15, LENGTH<=90, LOCATION<=3, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=6]` | #17295, #17320, #17345, #17465 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16824 `TYPE <- (LANES<=1.5, LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=6]` | #16823, #16838, #16927, #16997, #17037, #17382 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #16825 `TYPE <- (LANES<=1.5, LENGTH<=90, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=6]` | #16925, #16958, #17036, #17303, #17529 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #16945 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, T-OR-D<=15) [RHS<=6]` | #16831, #17035, #17225 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #16836 `TYPE <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=3, REL-L<=1) [RHS<=6]` | #17120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16837 `TYPE <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=3, REL-L<=0) [RHS<=6]` | #17379, #17403 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #16841 `TYPE <- (LANES<=1.5, LENGTH<=140, MATERIAL<=2, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=6]` | #17296, #17346, #17464 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16842 `TYPE <- (LANES<=0.9, LENGTH<=140, MATERIAL<=4, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=6]` | #17321, #17402, #17459 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16860 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #16885, #17125, #17144 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #16861 `TYPE <- (LENGTH<=20, LOCATION<=11, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #16897, #16961, #17209, #17224 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #16862 `TYPE <- (ERECTED<=15, LENGTH<=70, LOCATION<=6, PURPOSE<=6, T-OR-D<=15) [RHS<=6]` | #16899, #16917, #16953, #16977, #17055, #17056, #17058, #17060, #17076, #17092, #17093, #17098, #17109, #17112, #17170, #17171, #17217, #17218, #17268, #17340, #17341, #17372, #17391, #17394, #17425, #17434 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 13 |
| RHS=TYPE, soglia 6 | #16863 `TYPE <- (ERECTED<=15, LENGTH<=60, LOCATION<=15, PURPOSE<=6, T-OR-D<=15) [RHS<=6]` | #16951, #16955, #16976, #17054, #17075, #17096, #17099, #17111, #17154, #17175, #17176, #17178, #17246, #17371, #17390, #17392, #17426, #17445 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=TYPE, soglia 6 | #17018 `TYPE <- (LENGTH<=60, LOCATION<=2, MATERIAL<=4) [RHS<=6]` | #16873, #17187 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #16874 `TYPE <- (CLEAR-G<=15, LENGTH<=20, LOCATION<=8, PURPOSE<=6) [RHS<=6]` | #17188, #17299 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17020 `TYPE <- (LENGTH<=70, LOCATION<=1, MATERIAL<=4) [RHS<=6]` | #16875, #17189, #17298, #17507 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #17455 `TYPE <- (CLEAR-G<=15, LENGTH<=90, LOCATION<=3, REL-L<=0, SPAN<=5) [RHS<=6]` | #16886, #17101, #17102, #17216 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #17213 `TYPE <- (CLEAR-G<=15, ERECTED<=7, ID<=1, LENGTH<=60, REL-L<=15, SPAN<=5) [RHS<=6]` | #16893, #17310, #17367 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16918 `TYPE <- (CLEAR-G<=15, ERECTED<=6, LENGTH<=150, LOCATION<=2) [RHS<=6]` | #16966, #16969, #17059, #17118, #17162, #17317, #17493 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #16996 `TYPE <- (LENGTH<=70, LOCATION<=1, REL-L<=0) [RHS<=6]` | #16923, #16968, #16984, #16987, #17061, #17219, #17275, #17495, #17539 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16924 `TYPE <- (ID<=2, LANES<=1.5, LOCATION<=0, REL-L<=0, SPAN<=15) [RHS<=6]` | #17421 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #16937 `TYPE <- (ID<=1, LENGTH<=70, LOCATION<=15, MATERIAL<=4, RIVER<=11) [RHS<=6]` | #17116, #17117, #17363 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #16967 `TYPE <- (ID<=1, LENGTH<=20, LOCATION<=15, REL-L<=0) [RHS<=6]` | #17004, #17250, #17463 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #16973 `TYPE <- (ERECTED<=0, LANES<=0.9, RIVER<=11, T-OR-D<=15) [RHS<=6]` | #17261, #17353 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #17001 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, LOCATION<=4, T-OR-D<=15) [RHS<=6]` | #16989, #17083, #17151, #17220, #17269, #17311, #17462, #17481 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17348 `TYPE <- (ERECTED<=0, REL-L<=0, RIVER<=9) [RHS<=6]` | #17002, #17301, #17302 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #17005 `TYPE <- (CLEAR-G<=15, ID<=1, LENGTH<=150, LOCATION<=1) [RHS<=6]` | #17017, #17064, #17104, #17211, #17214, #17251, #17294, #17336, #17352, #17399, #17450 | condizione ridondante × 11 |
| RHS=TYPE, soglia 6 | #17419 `TYPE <- (ID<=1, LENGTH<=20, REL-L<=1, SPAN<=5) [RHS<=6]` | #17007, #17293 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #17158 `TYPE <- (ERECTED<=7, LENGTH<=20, REL-L<=0) [RHS<=6]` | #17011, #17046, #17047, #17048, #17049, #17050, #17084, #17087, #17089, #17160, #17259, #17260, #17270, #17278, #17280, #17325, #17330, #17331, #17357, #17358, #17360, #17480, #17501, #17503 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17026 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=20, RIVER<=11) [RHS<=6]` | #17534 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17408 `TYPE <- (ID<=1, LENGTH<=0, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #17044, #17420, #17512 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17062 `TYPE <- (LENGTH<=70, LOCATION<=4, MATERIAL<=4, PURPOSE<=6, T-OR-D<=15) [RHS<=6]` | #17192, #17197, #17226 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=TYPE, soglia 6 | #17347 `TYPE <- (ERECTED<=0, ID<=1, LANES<=1.5) [RHS<=6]` | #17070, #17113, #17400 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #17103 `TYPE <- (ID<=1, LOCATION<=0, SPAN<=15) [RHS<=6]` | #17257 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17106 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=110, LOCATION<=2, PURPOSE<=6) [RHS<=6]` | #17126, #17127, #17152, #17153, #17168, #17182, #17186, #17200, #17221, #17252, #17297, #17337, #17380, #17460 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #17143 `TYPE <- (LANES<=1.5, LENGTH<=70, MATERIAL<=4, RIVER<=1, T-OR-D<=15) [RHS<=6]` | #17181, #17196 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17157 `TYPE <- (ERECTED<=3, LENGTH<=60, REL-L<=0) [RHS<=6]` | #17327, #17328 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #17179 `TYPE <- (CLEAR-G<=15, ERECTED<=0, LANES<=1.5, RIVER<=11, T-OR-D<=15) [RHS<=6]` | #17315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17208 `TYPE <- (ID<=1, LENGTH<=110, LOCATION<=4, SPAN<=5) [RHS<=6]` | #17381, #17412, #17497 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #17210 `TYPE <- (ID<=1, LENGTH<=150, LOCATION<=1, SPAN<=5) [RHS<=6]` | #17411, #17468 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #17533 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, LOCATION<=2) [RHS<=6]` | #17227, #17334, #17405 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #17409 `TYPE <- (LENGTH<=70, LOCATION<=2, MATERIAL<=4, SPAN<=5) [RHS<=6]` | #17300, #17470 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17316 `TYPE <- (ID<=1, LENGTH<=70, LOCATION<=15, REL-L<=0, RIVER<=11) [RHS<=6]` | #17339, #17407 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #17521 `TYPE <- (ERECTED<=7, ID<=1, LENGTH<=60, REL-L<=1, SPAN<=5) [RHS<=6]` | #17375 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17432 `TYPE <- (ERECTED<=15, LANES<=1.5, LENGTH<=60, LOCATION<=14, REL-L<=1) [RHS<=6]` | #17475 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17456 `TYPE <- (CLEAR-G<=15, LENGTH<=90, LOCATION<=3, REL-L<=1, SPAN<=3) [RHS<=6]` | #17457, #17483, #17484 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17471 `TYPE <- (CLEAR-G<=15, ERECTED<=6, LANES<=1.5, LENGTH<=140, RIVER<=1, T-OR-D<=15) [RHS<=6]` | #17472, #17473, #17474, #17482 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 5 | #17744 `TYPE <- (LANES<=1.5, LENGTH<=150, LOCATION<=3, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=5]` | #17542, #17550, #17653, #17767, #17777 | condizione ridondante × 5 |
| RHS=TYPE, soglia 5 | #17743 `TYPE <- (LANES<=1.5, LENGTH<=140, LOCATION<=4, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=5]` | #17543, #17699, #17768 | condizione ridondante × 3 |
| RHS=TYPE, soglia 5 | #17611 `TYPE <- (ERECTED<=0, LANES<=0.9, RIVER<=1, T-OR-D<=15) [RHS<=5]` | #17547, #17582, #17625, #17684, #17703, #17719, #17746, #17776 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #17598 `TYPE <- (LANES<=1.5, LENGTH<=90, LOCATION<=4, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #17549, #17559, #17560, #17572, #17600, #17612, #17640, #17817 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 5 | #17551 `TYPE <- (ERECTED<=15, LENGTH<=70, LOCATION<=6, PURPOSE<=6, REL-L<=1) [RHS<=5]` | #17638 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #17591 `TYPE <- (LANES<=1.5, LENGTH<=70, LOCATION<=1, MATERIAL<=2) [RHS<=5]` | #17558, #17566, #17567, #17568, #17581, #17592, #17593, #17675, #17676, #17682, #17685, #17712, #17741, #17772, #17773, #17792 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 5 | #17609 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=5]` | #17573, #17574, #17578, #17629, #17652, #17680, #17713, #17728, #17729, #17731, #17732, #17747, #17751, #17816 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 5 | #17739 `TYPE <- (LANES<=1.5, LENGTH<=50, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=1) [RHS<=5]` | #17577, #17579, #17580, #17657, #17725, #17754, #17766 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #17709 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=90, LOCATION<=4, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #17603, #17623, #17818 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #17608 `TYPE <- (LENGTH<=40, LOCATION<=11, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=5]` | #17651, #17750 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #17621 `TYPE <- (CLEAR-G<=15, ID<=1, LOCATION<=0, MATERIAL<=2, T-OR-D<=15) [RHS<=5]` | #17812 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #17794 `TYPE <- (LENGTH<=70, LOCATION<=11, PURPOSE<=6, REL-L<=0, RIVER<=11, T-OR-D<=15) [RHS<=5]` | #17622, #17801 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #17626 `TYPE <- (CLEAR-G<=15, LENGTH<=40, LOCATION<=7, PURPOSE<=6, REL-L<=1, RIVER<=11) [RHS<=5]` | #17774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #17757 `TYPE <- (CLEAR-G<=15, LENGTH<=140, LOCATION<=0, SPAN<=5) [RHS<=5]` | #17634 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #17649 `TYPE <- (LENGTH<=70, LOCATION<=11, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=11, T-OR-D<=15) [RHS<=5]` | #17800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #17654 `TYPE <- (ERECTED<=13, ID<=1, LANES<=0.9, LOCATION<=1, SPAN<=5) [RHS<=5]` | #17671, #17764, #17765 | condizione ridondante × 3 |
| RHS=TYPE, soglia 5 | #17683 `TYPE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=70, LOCATION<=1, SPAN<=5) [RHS<=5]` | #17701, #17793 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #17686 `TYPE <- (CLEAR-G<=15, ERECTED<=0, LANES<=1.5, RIVER<=1, T-OR-D<=15) [RHS<=5]` | #17738, #17753, #17813 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 4 | #17822 `TYPE <- (ERECTED<=15, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #17823, #17825, #17830, #17831 | condizione ridondante × 4 |
| RHS=TYPE, soglia 4 | #17833 `TYPE <- (ID<=1, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #17824 | condizione ridondante × 1 |
| RHS=TYPE, soglia 4 | #17827 `TYPE <- (LANES<=0.9, LENGTH<=0, REL-L<=0, SPAN<=5) [RHS<=4]` | #17835 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #17873 `TYPE <- (ERECTED<=15, LENGTH<=60, LOCATION<=15, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #17851, #17852, #17885, #17912, #17965, #17979, #17980, #18022, #18023, #18033, #18084, #18155, #18165, #18196, #18200, #18202, #18203, #18254, #18294, #18403, #18413, #18414, #18428, #18455, #18478, #18479, #18487, #18488, #18489, #18575, #18577, #18608, #18614, #18696, #18697, #18703, #18717, #18738, #18742, #18841 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=TYPE, soglia 0 | #17860 `TYPE <- (LENGTH<=20, LOCATION<=6, MATERIAL<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #17855, #17922, #18146, #18236, #18299, #18347, #18425, #18426, #18683, #18684, #18752, #18753, #18761 | condizione ridondante × 13 |
| RHS=TYPE, soglia 0 | #18075 `TYPE <- (LENGTH<=0, LOCATION<=2, MATERIAL<=2, T-OR-D<=15) [RHS<=0]` | #17861, #17898, #18133, #18149, #18237, #18383 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #18332 `TYPE <- (ID<=1, LANES<=1.5, LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #17866, #18017, #18776 | condizione ridondante × 3 |
| RHS=TYPE, soglia 0 | #17975 `TYPE <- (LENGTH<=20, LOCATION<=6, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #17910, #17911, #17982, #17983, #18021, #18044, #18090, #18137, #18138, #18139, #18140, #18141, #18147, #18194, #18241, #18251, #18300, #18308, #18324, #18395, #18396, #18450, #18504, #18518, #18533, #18553, #18558, #18559, #18560, #18583, #18589, #18606, #18665, #18666, #18667, #18668, #18669, #18725, #18744, #18745, #18746, #18747, #18754, #18768, #18769, #18782, #18800 | condizione ridondante × 46; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #17940 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=0, REL-L<=1) [RHS<=0]` | #18431, #18732 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #18012 `TYPE <- (CLEAR-G<=15, ERECTED<=6, ID<=1, LENGTH<=100, REL-L<=1, RIVER<=13, SPAN<=5) [RHS<=0]` | #17985 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #18080 `TYPE <- (ERECTED<=3, LENGTH<=10, LOCATION<=2) [RHS<=0]` | #17989, #18178, #18179, #18249, #18341, #18342, #18494, #18498, #18502, #18567, #18568, #18786, #18788, #18797 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #18011 `TYPE <- (CLEAR-G<=15, ERECTED<=6, ID<=1, LENGTH<=120, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=0]` | #18480 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #18225 `TYPE <- (ERECTED<=3, ID<=1, LENGTH<=150, LOCATION<=2) [RHS<=0]` | #18040, #18250, #18264, #18491, #18496, #18500, #18503, #18685, #18787 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=TYPE, soglia 0 | #18544 `TYPE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #18105 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #18301 `TYPE <- (CLEAR-G<=15, ID<=2, LENGTH<=40, LOCATION<=7, PURPOSE<=6, REL-L<=1, RIVER<=11) [RHS<=0]` | #18726 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #18336 `TYPE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=60, LOCATION<=1, SPAN<=5) [RHS<=0]` | #18337, #18529, #18730 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #18764 `TYPE <- (CLEAR-G<=15, ERECTED<=2, LANES<=1.5, LENGTH<=120, RIVER<=11, T-OR-D<=15) [RHS<=0]` | #18772 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 6683 | `PURPOSE <- (TYPE<=15) [RHS<=8]` | 540 |
| 6689 | `PURPOSE <- (LOCATION<=15) [RHS<=8]` | 362 |

Copertura: Cov(A→B) = 52.35%, Cov(B→A) = 100.00%; il minimo è 52.35%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18844 a 14490 regole riduce il termine quadratico di circa **1.7 volte** ((18844/14490)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 13448 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_70_4/soglia_15/rfd_potate_bridges_70_4_soglia_15.csv`
