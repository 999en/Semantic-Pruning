# Potatura semantica delle RFD — bridges_14_5, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_bridges.csv`
- Dataset: `bridges_14_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5381 |
| RFD dopo il pruning | 5009 |
| RFD rimosse | 372 |
| Riduzione | 6.9% |
| Gruppi (RHS, soglia RHS) | 38 |
| Cluster totali | 5009 |
| Cluster con più di una RFD | 65 |
| Cluster da una sola RFD | 4944 |
| RFD con donor set vuoto (non fuse) | 4887 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.15x |

## Lettura del risultato

La riduzione è 6.9% (372 regole su 5381). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 65 cluster fusi la copertura reciproca minima è 0.8556, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=LOCATION, soglia RHS=6. Cluster di 4 regole; rappresentante scelta: #776 `LOCATION <- (ID<=2, LENGTH<=60, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 776 | `LOCATION <- (ID<=2, LENGTH<=60, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | 7 | 4 | 0.0000 | 0.0000 | **rappresentante** |
| 796 | `LOCATION <- (ID<=2, LENGTH<=60, REL-L<=0, RIVER<=1, SPAN<=5, T-OR-D<=6, TYPE<=6) [RHS<=6]` | 7 | 4 | 0.0000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 915 | `LOCATION <- (ID<=2, LENGTH<=60, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5, T-OR-D<=6, TYPE<=6) [RHS<=6]` | 8 | 4 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #915 ha 8 attributi LHS contro 7 di #776, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Nessun cluster con estremi numerici tra regole a parità di dimensionalità: non c'è un esempio del Criterio 2.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 6 | #750 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #748, #749, #758, #764, #770, #771, #772, #773, #774, #781, #782, #783, #784, #785, #787, #788, #789, #790, #792, #798, #799, #804, #805, #808, #809, #810, #819, #820, #821, #829, #830, #831, #832, #833, #838, #842, #843, #845, #846, #848, #860, #861, #862, #863, #864, #865, #872, #874, #877, #878, #881, #882, #883, #884, #885, #886, #891, #892, #893, #896, #897, #899, #900, #914, #917, #918, #924, #925, #926 | condizione ridondante × 66; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 6 | #835 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #752, #756, #757, #765, #769, #779, #786, #822, #826, #839, #888, #908, #927 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #876 `LOCATION <- (CLEAR-G<=6, LENGTH<=40, PURPOSE<=6, SPAN<=5, T-OR-D<=6, TYPE<=4) [RHS<=6]` | #759, #854, #855 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 6 | #824 `LOCATION <- (ID<=1, LENGTH<=40, REL-L<=0, RIVER<=6, SPAN<=5, TYPE<=6) [RHS<=6]` | #762 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #868 `LOCATION <- (LENGTH<=60, REL-L<=0, SPAN<=5, T-OR-D<=6, TYPE<=3) [RHS<=6]` | #763, #780, #827, #871, #905 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #776 `LOCATION <- (ID<=2, LENGTH<=60, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #796, #852, #915 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #777 `LOCATION <- (ID<=2, LENGTH<=40, MATERIAL<=4, REL-L<=0, RIVER<=6, SPAN<=5, TYPE<=6) [RHS<=6]` | #797, #916 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1038 `LOCATION <- (CLEAR-G<=6, LENGTH<=30, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=5]` | #938, #968, #1016, #1082, #1083 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #1026 `LOCATION <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, SPAN<=5, TYPE<=3) [RHS<=5]` | #945, #947, #961, #967, #970, #977, #999, #1029, #1035, #1057, #1074, #1075, #1076 | condizione ridondante × 13 |
| RHS=LOCATION, soglia 5 | #958 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=5]` | #949, #957, #962, #963, #973, #1013, #1020, #1021, #1044, #1050, #1051, #1054, #1055, #1056, #1058, #1059, #1078 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 5 | #951 `LOCATION <- (LANES<=0.6, LENGTH<=10, RIVER<=6) [RHS<=5]` | #993 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #1106 `LOCATION <- (ID<=1, LANES<=0.6, LENGTH<=60, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=4]` | #1086, #1096, #1097, #1107, #1108, #1109, #1117, #1119, #1130 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 4 | #1094 `LOCATION <- (LENGTH<=0, RIVER<=6, SPAN<=5, TYPE<=6) [RHS<=4]` | #1118, #1122 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 3 | #1154 `LOCATION <- (LENGTH<=0, RIVER<=6, SPAN<=5, TYPE<=4) [RHS<=3]` | #1142, #1144, #1155, #1158, #1180, #1182, #1189, #1193, #1199, #1201, #1213 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LENGTH, soglia 0 | #1994 `LENGTH <- (CLEAR-G<=6, ERECTED<=4, LOCATION<=0, T-OR-D<=6) [RHS<=0]` | #2018 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #2051 `LANES <- (CLEAR-G<=6, ERECTED<=6, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2040, #2066, #2131, #2291, #2367 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #2272 `LANES <- (CLEAR-G<=6, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #2369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2449 `CLEAR-G <- (ERECTED<=3, ID<=1, LANES<=0.6, LOCATION<=1) [RHS<=0]` | #2458, #2496, #2575, #2638, #2642, #2702, #2705, #2735, #2739, #2745 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #2535 `CLEAR-G <- (LANES<=0.6, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #2671, #2672 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2583 `CLEAR-G <- (LOCATION<=0, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #2536, #2549, #2679, #2680, #2709, #2797, #2805 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #2920 `T-OR-D <- (CLEAR-G<=6, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #3195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #3229 `MATERIAL <- (T-OR-D<=6) [RHS<=5]` | #3233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3244 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=30) [RHS<=3]` | #3350 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3254 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=6) [RHS<=3]` | #3256 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3255 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, SPAN<=3) [RHS<=3]` | #3287, #3347 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3354 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, TYPE<=6) [RHS<=3]` | #3274, #3319 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3343 `MATERIAL <- (CLEAR-G<=6, LENGTH<=50, PURPOSE<=6, REL-L<=6, SPAN<=3) [RHS<=3]` | #3321, #3338, #3344 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3664 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #3418, #3465, #3466, #3560, #3561, #3669 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3479 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=20, RIVER<=6, SPAN<=5) [RHS<=0]` | #3504, #3627, #3628 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3489 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #3659, #3660 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #3513 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, REL-L<=1, RIVER<=6) [RHS<=0]` | #3564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4088 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #4130, #4142 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4091 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4186 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=1) [RHS<=2]` | #4093, #4156, #4189, #4229 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4201 `REL-L <- (ID<=1, LANES<=0.6, LOCATION<=3, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4094, #4113, #4196 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #4096 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=6, SPAN<=6) [RHS<=2]` | #4225 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4100 `REL-L <- (CLEAR-G<=6, LANES<=0.6, RIVER<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4106 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4177, #4197 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4124 `REL-L <- (ERECTED<=6, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4128 `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=60, PURPOSE<=6) [RHS<=2]` | #4198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4141 `REL-L <- (ERECTED<=6, LOCATION<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4188 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=6) [RHS<=2]` | #4149, #4154, #4227 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4215 `REL-L <- (CLEAR-G<=6, LENGTH<=60, RIVER<=6, TYPE<=5) [RHS<=2]` | #4151, #4236 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4153 `REL-L <- (ID<=1, LANES<=0.6, LOCATION<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4178 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4200 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=6, T-OR-D<=6) [RHS<=2]` | #4214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4202 `REL-L <- (ERECTED<=5, LOCATION<=1) [RHS<=2]` | #4220 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4380 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, SPAN<=5) [RHS<=1]` | #4246, #4320, #4427 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #4312 `REL-L <- (ERECTED<=5, ID<=1, LANES<=0.6, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=1]` | #4248, #4334, #4465 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4410 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=1, TYPE<=5) [RHS<=1]` | #4264, #4267, #4280, #4300, #4301, #4302, #4342, #4351, #4401, #4428, #4430 | condizione ridondante × 11 |
| RHS=REL-L, soglia 1 | #4265 `REL-L <- (ERECTED<=4, ID<=1, LOCATION<=4, T-OR-D<=6, TYPE<=5) [RHS<=1]` | #4324, #4325, #4326, #4339, #4340, #4363, #4364, #4376, #4420, #4443, #4444, #4447 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #4266 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=6, T-OR-D<=6, TYPE<=5) [RHS<=1]` | #4341, #4343, #4445 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4435 `REL-L <- (ERECTED<=5, LOCATION<=1, TYPE<=5) [RHS<=1]` | #4286, #4385, #4412, #4415, #4436 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4314 `REL-L <- (ERECTED<=4, ID<=1, LANES<=0.6, RIVER<=6, SPAN<=6, TYPE<=5) [RHS<=1]` | #4371 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4355 `REL-L <- (ERECTED<=5, ID<=1, LANES<=0.6, LOCATION<=6, T-OR-D<=6, TYPE<=4) [RHS<=1]` | #4356, #4375, #4377, #4403 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #4524 `REL-L <- (CLEAR-G<=6, ERECTED<=5, LANES<=0.6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #4569, #4570, #4584, #4631, #4651, #4706, #4707, #4763, #4765, #4801, #4807 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #4526 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=1, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #4710, #4727, #4745 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4644 `REL-L <- (CLEAR-G<=6, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #4771 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4853 `TYPE <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=6]` | #4824, #4828, #4855, #4858, #4859, #4861, #4870, #4877, #4878, #4885, #4887, #4891, #4896, #4901, #4902, #4908, #4910, #4918, #4928, #4930, #4939, #4949, #4970, #4976, #4995 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4829 `TYPE <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=4, PURPOSE<=6, T-OR-D<=6) [RHS<=6]` | #4842, #4890 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #4839 `TYPE <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=3) [RHS<=6]` | #4867, #4871, #4916, #4927, #4934, #4964, #4978 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4862 `TYPE <- (CLEAR-G<=6, ID<=1, LENGTH<=20, PURPOSE<=6) [RHS<=6]` | #4848, #4926 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4851 `TYPE <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=6]` | #4884, #4962, #4967 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4969 `TYPE <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, PURPOSE<=6, RIVER<=6, T-OR-D<=6) [RHS<=6]` | #4974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #5003 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1) [RHS<=5]` | #5002, #5005, #5006, #5012, #5013, #5014, #5015, #5016, #5017, #5018, #5019, #5021, #5022, #5032, #5035, #5036, #5038, #5039, #5040, #5041, #5046, #5047, #5048, #5052 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=TYPE, soglia 0 | #5332 `TYPE <- (ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #5062, #5067, #5079, #5080, #5083, #5084, #5112, #5136, #5139, #5152, #5153, #5184, #5211, #5215, #5218, #5252, #5289, #5290, #5309, #5313, #5314, #5356, #5375 | condizione ridondante × 23 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 3227 | `MATERIAL <- (LANES<=0.6) [RHS<=5]` | 59 |
| 3233 | `MATERIAL <- (SPAN<=6) [RHS<=5]` | 91 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 64.56%; il minimo è 64.56%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5381 a 5009 regole riduce il termine quadratico di circa **1.2 volte** ((5381/5009)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 4887 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_14_5/soglia_6/rfd_potate_bridges_14_5_soglia_6.csv`
