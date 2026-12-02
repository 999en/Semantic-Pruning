# Potatura semantica delle RFD — bridges_14_2, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_bridges.csv`
- Dataset: `bridges_14_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 8961 |
| RFD dopo il pruning | 8136 |
| RFD rimosse | 825 |
| Riduzione | 9.2% |
| Gruppi (RHS, soglia RHS) | 47 |
| Cluster totali | 8136 |
| Cluster con più di una RFD | 151 |
| Cluster da una sola RFD | 7985 |
| RFD con donor set vuoto (non fuse) | 7894 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.21x |

## Lettura del risultato

La riduzione è 9.2% (825 regole su 8961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 151 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=REL-L, soglia RHS=2. Cluster di 3 regole; rappresentante scelta: #6595 `REL-L <- (ERECTED<=8, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6595 | `REL-L <- (ERECTED<=8, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | 4 | 11 | 0.0000 | 0.0000 | **rappresentante** |
| 6754 | `REL-L <- (CLEAR-G<=9, ERECTED<=9, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | 5 | 11 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 6762 | `REL-L <- (ERECTED<=9, LOCATION<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | 4 | 9 | 0.0000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |

La regola #6754 ha 5 attributi LHS contro 4 di #6595, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=PURPOSE, soglia RHS=0. Cluster di 10 regole; rappresentante scelta: #2795 `PURPOSE <- (LANES<=0.9, LENGTH<=90, LOCATION<=5, REL-L<=0, TYPE<=4) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 2795 | `PURPOSE <- (LANES<=0.9, LENGTH<=90, LOCATION<=5, REL-L<=0, TYPE<=4) [RHS<=0]` | 5 | 4 | 0.6000 | 0.0000 | **rappresentante** |
| 2797 | `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, REL-L<=1, TYPE<=7) [RHS<=0]` | 5 | 4 | 0.6000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 2954 | `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, LOCATION<=4, REL-L<=1) [RHS<=0]` | 5 | 5 | 1.4000 | 0.2000 | sbilanciata (somma distanze 1.4000 contro 0.6000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #2795 ha la somma di distanze minima (0.6000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #2954 (1.4000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 8 | #1233 `LOCATION <- (ID<=1, LENGTH<=90, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=8]` | #1200, #1234 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #1447 `LOCATION <- (LENGTH<=90, REL-L<=0, RIVER<=9, TYPE<=4) [RHS<=7]` | #1290, #1292, #1306, #1319, #1320, #1326, #1327, #1382, #1393, #1424, #1425, #1428, #1473 | condizione ridondante × 13 |
| RHS=LOCATION, soglia 6 | #1684 `LOCATION <- (LENGTH<=70, REL-L<=0, SPAN<=5, T-OR-D<=9, TYPE<=3) [RHS<=6]` | #1508, #1510, #1515, #1542, #1544, #1546, #1547, #1549, #1569, #1571, #1572, #1587, #1608, #1615, #1619, #1620, #1656, #1657, #1658, #1681, #1688, #1689, #1693, #1694, #1695, #1733, #1747 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 8 | #2393 `PURPOSE <- (T-OR-D<=9) [RHS<=8]` | #2394, #2397, #2398, #2399, #2401, #2402 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 7 | #2405 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #2443, #2466, #2533 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2406 `PURPOSE <- (LENGTH<=40, SPAN<=5, TYPE<=4) [RHS<=7]` | #2436 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2548 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #2415, #2491, #2531 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #2484 `PURPOSE <- (LENGTH<=20, LOCATION<=0) [RHS<=7]` | #2418, #2445 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2463 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #2450, #2451, #2453, #2481, #2539, #2549 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #2532 `PURPOSE <- (LENGTH<=40, REL-L<=1, TYPE<=4) [RHS<=7]` | #2503 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2509 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #2504 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2630 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=4) [RHS<=0]` | #2817, #2957, #3123 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #3113 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, LOCATION<=3) [RHS<=0]` | #2637 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2832 `PURPOSE <- (LANES<=0.9, LENGTH<=90, LOCATION<=0) [RHS<=0]` | #2638, #2728, #2734, #2772, #2927, #2944, #2951, #3035, #3063, #3107, #3111 | condizione ridondante × 11 |
| RHS=PURPOSE, soglia 0 | #2795 `PURPOSE <- (LANES<=0.9, LENGTH<=90, LOCATION<=5, REL-L<=0, TYPE<=4) [RHS<=0]` | #2676, #2763, #2797, #2798, #2799, #2831, #2917, #2954, #3091 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=PURPOSE, soglia 0 | #2804 `PURPOSE <- (ID<=1, LENGTH<=40, LOCATION<=5, MATERIAL<=2) [RHS<=0]` | #2719, #2748, #2847, #2855, #2874, #2918, #2933, #2964, #2971, #3019, #3025, #3028, #3079, #3080, #3140 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2773 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #2733, #3142 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #2919 `PURPOSE <- (LANES<=0.9, LOCATION<=0, MATERIAL<=4) [RHS<=0]` | #2767, #2820, #2928, #2973, #3062, #3075, #3108, #3144 | condizione ridondante × 8 |
| RHS=PURPOSE, soglia 0 | #3143 `PURPOSE <- (LANES<=0.9, LENGTH<=90, LOCATION<=3, TYPE<=4) [RHS<=0]` | #2913, #3089, #3090, #3133 | condizione ridondante × 4 |
| RHS=LENGTH, soglia 0 | #3300 `LENGTH <- (ERECTED<=9, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #3328, #3353 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3523 `LANES <- (CLEAR-G<=9, ERECTED<=0, ID<=2, LOCATION<=9, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #3432, #3537, #3578, #3850, #3868, #3890, #3892, #3940, #4049, #4112 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LANES, soglia 0 | #3938 `LANES <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=1, T-OR-D<=9, TYPE<=7) [RHS<=0]` | #3433, #3434, #3723, #3724, #3805, #3869, #3871, #3893, #3894, #3963 | condizione ridondante × 10 |
| RHS=LANES, soglia 0 | #3442 `LANES <- (CLEAR-G<=9, ERECTED<=1, REL-L<=1, RIVER<=1, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #3678 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3443 `LANES <- (CLEAR-G<=9, ERECTED<=1, REL-L<=1, RIVER<=9, SPAN<=5, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #3554, #3642, #3666, #3752 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3647 `LANES <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #3444, #3524, #3546, #3576, #3754, #3788, #3810, #3829, #3928, #4084 | condizione ridondante × 10 |
| RHS=LANES, soglia 0 | #3497 `LANES <- (CLEAR-G<=9, ERECTED<=1, LOCATION<=9, REL-L<=0, RIVER<=9, TYPE<=4) [RHS<=0]` | #3453, #4069 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3470 `LANES <- (CLEAR-G<=9, ERECTED<=5, LENGTH<=90, LOCATION<=9, TYPE<=4) [RHS<=0]` | #3454, #3471, #3472, #3504, #3505, #3515, #3516, #3549, #3550, #3633, #3645, #3970, #4073, #4074 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 0 | #3569 `LANES <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=2, REL-L<=0, T-OR-D<=9) [RHS<=0]` | #3536, #3718, #3867, #3870, #3891, #3939, #3998, #4098 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #3542 `LANES <- (CLEAR-G<=9, ERECTED<=7, ID<=1, LENGTH<=90, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #3658, #3912, #3975 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #3927 `LANES <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #4091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4738 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #4727, #4730, #4745, #4747, #4759, #4762, #4764, #4765, #4768, #4772, #4779, #4780, #4782, #4804, #4810, #4812, #4813, #4814, #4815, #4816, #4822, #4823, #4824, #4826, #4827, #4828, #4830, #4831, #4848, #4849, #4850, #4864, #4865, #4871, #4873, #4879, #4880, #4883, #4885, #4886, #4890, #4891, #4894, #4900, #4901, #4902, #4908, #4909, #4910, #4915, #4922, #4923, #4924, #4934, #4936, #4943, #4949, #4955, #4958, #4959, #4961, #4964, #4965, #4967, #4970, #4972, #4973, #4977, #4978, #4979, #4981, #4985, #4986, #4987, #4988, #4994, #4997, #4998, #5004, #5008, #5009, #5010, #5011, #5012, #5013, #5018, #5019, #5020, #5024, #5025, #5028, #5030, #5031, #5036, #5040, #5048, #5058, #5059, #5060, #5068, #5070, #5074, #5078, #5079, #5080, #5088, #5094, #5103, #5111, #5121, #5122, #5123, #5125, #5126, #5127, #5128, #5131, #5132, #5133, #5135, #5140, #5148, #5157, #5161, #5169, #5170, #5175, #5177, #5189, #5190, #5196 | condizione ridondante × 123; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=T-OR-D, soglia 0 | #5066 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, TYPE<=4) [RHS<=0]` | #4805, #4884, #5069, #5072, #5112, #5141, #5155, #5160, #5172, #5183, #5194, #5198 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4999 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=2, SPAN<=5) [RHS<=0]` | #4806, #5029, #5054, #5055, #5057, #5082, #5083, #5165, #5195 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #4818 `T-OR-D <- (CLEAR-G<=9, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #5159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4948 `T-OR-D <- (LANES<=0.9, LENGTH<=90, RIVER<=1, TYPE<=5) [RHS<=0]` | #4833, #4878, #4882, #5001, #5044, #5053, #5071, #5081 | condizione ridondante × 8 |
| RHS=MATERIAL, soglia 5 | #5202 `MATERIAL <- (T-OR-D<=9) [RHS<=5]` | #5203, #5206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #5207 `MATERIAL <- (ID<=1, LOCATION<=0) [RHS<=5]` | #5213 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #5214 `MATERIAL <- (CLEAR-G<=9, ID<=1, LOCATION<=2) [RHS<=5]` | #5211 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5223 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=1) [RHS<=3]` | #5273, #5460 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5240 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, SPAN<=5) [RHS<=3]` | #5230, #5282, #5363, #5390, #5429, #5435 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #5238 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=6, PURPOSE<=6, TYPE<=6) [RHS<=3]` | #5308, #5362 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #5333 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=6, SPAN<=3) [RHS<=3]` | #5247, #5266, #5286, #5396 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #5311 `MATERIAL <- (ERECTED<=7, LENGTH<=80, LOCATION<=6) [RHS<=3]` | #5301, #5302, #5312, #5329, #5355, #5356, #5359, #5378, #5403, #5442, #5443, #5455, #5474 | condizione ridondante × 13 |
| RHS=MATERIAL, soglia 3 | #5304 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=90, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #5385 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5446 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, LOCATION<=8) [RHS<=3]` | #5388, #5389 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5483 `MATERIAL <- (ERECTED<=1, LENGTH<=90, SPAN<=3) [RHS<=0]` | #5695, #5894, #5987 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5518 `MATERIAL <- (ERECTED<=6, LENGTH<=90, PURPOSE<=6, RIVER<=9) [RHS<=0]` | #5558, #5559, #5599, #5601, #5727, #5752, #5815, #5871, #5999, #6035 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5527 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=1, TYPE<=5) [RHS<=0]` | #5622, #5662, #5712, #5907, #5917, #5959, #6033 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #5532 `MATERIAL <- (CLEAR-G<=9, ID<=1, LENGTH<=80, LOCATION<=3, PURPOSE<=7) [RHS<=0]` | #5686, #5975, #6007 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5642 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #5534 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5535 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=2, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #5536, #5830 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5943 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #5595, #5600, #5614, #5751, #5814, #5866, #6002 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #5812 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #5699, #5810, #5973, #5980, #5981, #6034 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #5747 `MATERIAL <- (ERECTED<=9, ID<=1, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #5982 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5791 `MATERIAL <- (ERECTED<=1, LENGTH<=90, TYPE<=5) [RHS<=0]` | #5768, #5988 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #5966 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #5902, #5924 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6062 `SPAN <- (LENGTH<=90, LOCATION<=3, REL-L<=0) [RHS<=6]` | #6041, #6044, #6045, #6063, #6100 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6050 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=1) [RHS<=6]` | #6043, #6047, #6055, #6057, #6065, #6081, #6084, #6101, #6106, #6110, #6112, #6114, #6118, #6129, #6145, #6146, #6148, #6170, #6174, #6187, #6194, #6201, #6211, #6213 | condizione ridondante × 24 |
| RHS=SPAN, soglia 6 | #6049 `SPAN <- (ERECTED<=0, LANES<=0.9, LOCATION<=9) [RHS<=6]` | #6064, #6107, #6113, #6150, #6155 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6199 `SPAN <- (LANES<=0.9, LENGTH<=90) [RHS<=6]` | #6051, #6052, #6218, #6221 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6104 `SPAN <- (ERECTED<=1, LOCATION<=5, PURPOSE<=3, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6056, #6096, #6097, #6207 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #6058 `SPAN <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #6071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6077 `SPAN <- (ERECTED<=3, ID<=1, LANES<=0.9, PURPOSE<=6, REL-L<=1, RIVER<=9) [RHS<=6]` | #6059, #6078, #6132, #6165, #6186, #6189 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6060 `SPAN <- (ERECTED<=9, LENGTH<=90, RIVER<=1) [RHS<=6]` | #6212 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6136 `SPAN <- (LENGTH<=20, LOCATION<=2) [RHS<=6]` | #6061 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6204 `SPAN <- (ERECTED<=4, LANES<=0.9, LOCATION<=2, REL-L<=9) [RHS<=6]` | #6072, #6117, #6140, #6157, #6180, #6188, #6195 | condizione ridondante × 7 |
| RHS=SPAN, soglia 6 | #6073 `SPAN <- (ERECTED<=6, LANES<=0.9, LOCATION<=3, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6116, #6166 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6074 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=9) [RHS<=6]` | #6149, #6220 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6168 `SPAN <- (ERECTED<=2, LOCATION<=4, REL-L<=0, RIVER<=9, TYPE<=4) [RHS<=6]` | #6086, #6182, #6209 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6093 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #6162, #6172 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6095 `SPAN <- (CLEAR-G<=9, LOCATION<=0, PURPOSE<=5, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6102 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6103 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6135 `SPAN <- (LENGTH<=90, LOCATION<=1) [RHS<=6]` | #6185, #6214 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6163 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #6156 | condizione ridondante × 1 |
| RHS=SPAN, soglia 4 | #6226 `SPAN <- (ERECTED<=1, ID<=1, LENGTH<=70) [RHS<=4]` | #6225 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #6232 `SPAN <- (ERECTED<=9, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #6286, #6312, #6418 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #6276 `SPAN <- (CLEAR-G<=9, ERECTED<=6, LANES<=0.9, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #6245, #6316, #6318, #6319, #6362, #6399, #6403, #6414, #6432, #6469, #6474, #6477, #6484, #6494, #6532 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #6273 `SPAN <- (ERECTED<=0, LOCATION<=4, T-OR-D<=9, TYPE<=4) [RHS<=0]` | #6275, #6314, #6325, #6332, #6333, #6391, #6478, #6483, #6492, #6516 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #6548 `SPAN <- (ERECTED<=1, LENGTH<=30) [RHS<=0]` | #6288, #6415, #6419, #6438, #6479, #6534 | condizione ridondante × 6 |
| RHS=SPAN, soglia 0 | #6537 `SPAN <- (ID<=1, LENGTH<=0, LOCATION<=1) [RHS<=0]` | #6295, #6299, #6336, #6358, #6390, #6410, #6417, #6452, #6454, #6487, #6500, #6509 | condizione ridondante × 12 |
| RHS=SPAN, soglia 0 | #6342 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=9, T-OR-D<=9) [RHS<=0]` | #6458, #6517 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6552 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #6719, #6730 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6720 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #6554, #6636, #6731, #6751 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #6555 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6556 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6582, #6619 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6732 `REL-L <- (ID<=1, LANES<=0.9, MATERIAL<=4, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6557, #6745 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6561 `REL-L <- (LENGTH<=30, LOCATION<=9, TYPE<=5) [RHS<=2]` | #6562, #6563, #6612, #6623, #6644, #6658, #6700, #6747, #6811, #6812 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #6570 `REL-L <- (ERECTED<=7, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6565, #6572, #6581, #6624, #6626, #6642, #6682, #6746, #6785 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6566 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #6568, #6699 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6569 `REL-L <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=70, RIVER<=9) [RHS<=2]` | #6718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6573 `REL-L <- (ID<=2, LENGTH<=40, RIVER<=9, SPAN<=5, TYPE<=7) [RHS<=2]` | #6729 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6692 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=9, PURPOSE<=6, SPAN<=9) [RHS<=2]` | #6574, #6651, #6763 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6578 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6576, #6598, #6637, #6673, #6686, #6771, #6806 | condizione ridondante × 7 |
| RHS=REL-L, soglia 2 | #6683 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #6577, #6579, #6584, #6643, #6667, #6693, #6734, #6760 | condizione ridondante × 8 |
| RHS=REL-L, soglia 2 | #6585 `REL-L <- (ERECTED<=9, MATERIAL<=4, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6588 `REL-L <- (ERECTED<=8, ID<=1, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6589, #6608, #6632, #6776 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6590 `REL-L <- (LANES<=0.9, LENGTH<=70, MATERIAL<=4, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #6597, #6674, #6687, #6739, #6759 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 2 | #6593 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=9, MATERIAL<=2, SPAN<=9) [RHS<=2]` | #6701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6594 `REL-L <- (ERECTED<=9, LOCATION<=3, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6653 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6595 `REL-L <- (ERECTED<=8, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6754, #6762 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6713 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=9) [RHS<=2]` | #6599, #6648, #6659, #6702, #6748, #6780 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6721 `REL-L <- (LENGTH<=30, LOCATION<=9, MATERIAL<=4) [RHS<=2]` | #6600 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6615 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=9, SPAN<=9) [RHS<=2]` | #6602, #6664 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6606 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=5) [RHS<=2]` | #6640, #6665 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #6650 `REL-L <- (LENGTH<=90, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #6610, #6788 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6611 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6786 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=9, SPAN<=9) [RHS<=2]` | #6616, #6758 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6618 `REL-L <- (ERECTED<=0, PURPOSE<=6, RIVER<=9) [RHS<=2]` | #6620, #6638 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6722 `REL-L <- (LENGTH<=70, LOCATION<=4, MATERIAL<=4) [RHS<=2]` | #6625, #6787 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6631 `REL-L <- (CLEAR-G<=9, LENGTH<=70, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6777 `REL-L <- (ERECTED<=5, LOCATION<=1) [RHS<=2]` | #6639, #6766, #6795, #6800 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #6641 `REL-L <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6662 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6649 `REL-L <- (LENGTH<=20, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=2]` | #6781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6723 `REL-L <- (ERECTED<=9, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6668, #6737 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6672 `REL-L <- (LANES<=0.9, LOCATION<=9, MATERIAL<=4, PURPOSE<=6, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6764 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6742 `REL-L <- (ERECTED<=9, LENGTH<=70, MATERIAL<=4, RIVER<=9) [RHS<=2]` | #6690 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6691 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=9, SPAN<=9) [RHS<=2]` | #6799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6695 `REL-L <- (CLEAR-G<=9, LANES<=0.9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6712 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=2]` | #6775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6714 `REL-L <- (CLEAR-G<=9, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #6715, #6749, #6807 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6740 `REL-L <- (ERECTED<=5, LOCATION<=4, MATERIAL<=4, T-OR-D<=9) [RHS<=2]` | #6743 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6744 `REL-L <- (LENGTH<=70, MATERIAL<=4, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6767 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=9) [RHS<=2]` | #6801 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6772 `REL-L <- (ERECTED<=0, LOCATION<=9, PURPOSE<=6) [RHS<=2]` | #6802 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #7012 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, SPAN<=5) [RHS<=1]` | #6818, #6927, #7067 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #6819 `REL-L <- (CLEAR-G<=9, ERECTED<=0, ID<=2, TYPE<=4) [RHS<=1]` | #6842, #6847, #6853, #6854, #6862, #6867, #6874, #6912, #6957, #7006, #7032, #7040, #7051, #7055, #7058, #7080, #7091, #7106, #7114, #7115 | a parità di distanza, si tiene la prima nell'ordine del file × 13; condizione ridondante × 7 |
| RHS=REL-L, soglia 1 | #6833 `REL-L <- (ERECTED<=9, ID<=1, LOCATION<=3, PURPOSE<=6, SPAN<=9, TYPE<=4) [RHS<=1]` | #6820, #6835, #6836, #6837, #6897, #6899, #6924, #6937, #6967 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #6821 `REL-L <- (CLEAR-G<=9, ERECTED<=9, ID<=1, LANES<=0.9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=1]` | #7128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6865 `REL-L <- (ERECTED<=0, LANES<=0.9, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=1]` | #6830, #6832, #6877, #6916, #6949, #6981, #7009, #7010, #7077, #7113, #7130 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #6843 `REL-L <- (ERECTED<=9, ID<=1, LOCATION<=3, T-OR-D<=9, TYPE<=4) [RHS<=1]` | #6932, #6934, #6950, #6953, #6987, #7001, #7095, #7097, #7105 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #6968 `REL-L <- (ERECTED<=3, LANES<=0.9, LOCATION<=1) [RHS<=1]` | #6844, #6845, #6846, #6869, #6889, #6910, #6914, #6931, #6933, #6951, #6952, #6969, #6972, #7017, #7047, #7053, #7054, #7056, #7086, #7088, #7089, #7096, #7102, #7103, #7116, #7135 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #6863 `REL-L <- (CLEAR-G<=9, ERECTED<=9, ID<=1, PURPOSE<=5, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=1]` | #6857, #6858, #6864, #7044, #7045 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #6859 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #6860, #6872, #6873, #6947, #6948, #6954, #6955, #7041, #7042, #7064 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #6861 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=9, SPAN<=9, TYPE<=5) [RHS<=1]` | #6956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7111 `REL-L <- (ERECTED<=0, LOCATION<=1) [RHS<=1]` | #6866, #6870, #6871, #6909, #6911, #6913, #6922, #6928, #6961, #6983, #6991, #7008, #7011, #7049, #7050, #7052, #7057, #7059, #7065, #7069, #7070, #7081, #7087, #7134 | condizione ridondante × 24 |
| RHS=REL-L, soglia 1 | #6917 `REL-L <- (ERECTED<=5, ID<=1, LANES<=0.9, RIVER<=9, SPAN<=9, TYPE<=4) [RHS<=1]` | #6919, #6944, #6997 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #6918 `REL-L <- (ERECTED<=9, ID<=1, LANES<=0.9, RIVER<=9, SPAN<=5, TYPE<=4) [RHS<=1]` | #6920, #6998, #7129 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7022 `REL-L <- (ERECTED<=5, ID<=1, PURPOSE<=6, RIVER<=9, SPAN<=9, TYPE<=5) [RHS<=1]` | #6941, #7061, #7062, #7076, #7078 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #7023 `REL-L <- (ERECTED<=9, ID<=1, PURPOSE<=6, RIVER<=9, SPAN<=5, TYPE<=4) [RHS<=1]` | #6942, #7025 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6962 `REL-L <- (CLEAR-G<=9, ERECTED<=0, LANES<=0.9, LOCATION<=4, TYPE<=6) [RHS<=1]` | #6984, #7104 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7068 `REL-L <- (ERECTED<=1, ID<=1, LANES<=0.9, LOCATION<=9, T-OR-D<=9) [RHS<=1]` | #6971, #6988, #7101 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7100 `REL-L <- (ERECTED<=1, ID<=1, LOCATION<=9, SPAN<=5, TYPE<=5) [RHS<=1]` | #6973, #6986, #7002 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #7098 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=8, SPAN<=5, TYPE<=5) [RHS<=1]` | #6985, #7007, #7099 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #7003 `REL-L <- (ERECTED<=9, ID<=1, LANES<=0.9, LOCATION<=9, SPAN<=5, TYPE<=4) [RHS<=1]` | #7005, #7037 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7414 `REL-L <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=4, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #7157, #7183, #7202, #7423, #7424, #7448, #7466, #7551, #7577, #7661 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 0 | #7210 `REL-L <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7211, #7542 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7567 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, LOCATION<=3, TYPE<=4) [RHS<=0]` | #7226, #7227, #7312, #7313, #7505, #7506, #7507, #7508, #7540, #7568, #7572, #7575 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #7451 `REL-L <- (LENGTH<=90, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #7274, #7407, #7463 | condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #7416 `REL-L <- (CLEAR-G<=9, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #7605 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #7694 `TYPE <- (CLEAR-G<=9, ID<=1, LOCATION<=2) [RHS<=8]` | #7691 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 5199 | `MATERIAL <- (LANES<=0.9) [RHS<=5]` | 58 |
| 5202 | `MATERIAL <- (T-OR-D<=9) [RHS<=5]` | 100 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 63.95%; il minimo è 63.95%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 8961 a 8136 regole riduce il termine quadratico di circa **1.2 volte** ((8961/8136)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 7894 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_14_2/soglia_9/rfd_potate_bridges_14_2_soglia_9.csv`
