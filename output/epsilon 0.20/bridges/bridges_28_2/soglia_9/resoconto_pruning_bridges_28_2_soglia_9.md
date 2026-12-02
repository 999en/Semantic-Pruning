# Potatura semantica delle RFD — bridges_28_2, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_bridges.csv`
- Dataset: `bridges_28_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 8961 |
| RFD dopo il pruning | 7684 |
| RFD rimosse | 1277 |
| Riduzione | 14.3% |
| Gruppi (RHS, soglia RHS) | 47 |
| Cluster totali | 7684 |
| Cluster con più di una RFD | 242 |
| Cluster da una sola RFD | 7442 |
| RFD con donor set vuoto (non fuse) | 7264 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.36x |

## Lettura del risultato

La riduzione è 14.3% (1277 regole su 8961). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 242 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 8 regole; rappresentante scelta: #2410 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, RIVER<=9, T-OR-D<=9) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 2410 | `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, RIVER<=9, T-OR-D<=9) [RHS<=7]` | 4 | 19 | 0.2967 | 0.0000 | **rappresentante** |
| 2442 | `PURPOSE <- (ERECTED<=3, RIVER<=9, SPAN<=9, TYPE<=7) [RHS<=7]` | 4 | 11 | 0.9231 | 0.1538 | sbilanciata (somma distanze 0.9231 contro 0.2967) |
| 2497 | `PURPOSE <- (CLEAR-G<=9, ERECTED<=4, MATERIAL<=2, RIVER<=9, T-OR-D<=9) [RHS<=7]` | 5 | 19 | 0.2967 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #2497 ha 5 attributi LHS contro 4 di #2410, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 10 regole; rappresentante scelta: #5066 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, TYPE<=4) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 5027 | `T-OR-D <- (LANES<=0.9, LENGTH<=50, PURPOSE<=6, REL-L<=0) [RHS<=0]` | 4 | 11 | 1.4167 | 0.1667 | sbilanciata (somma distanze 1.4167 contro 0.3333) |
| 5066 | `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, TYPE<=4) [RHS<=0]` | 4 | 12 | 0.3333 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #5066 ha la somma di distanze minima (0.3333). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #5027 (1.4167). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=PURPOSE, soglia 8 | #2393 `PURPOSE <- (T-OR-D<=9) [RHS<=8]` | #2394, #2397, #2398, #2399, #2401, #2402 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 7 | #2403 `PURPOSE <- (ERECTED<=6, REL-L<=0, RIVER<=9, SPAN<=5) [RHS<=7]` | #2475, #2477, #2541 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2404 `PURPOSE <- (ERECTED<=3, REL-L<=0, RIVER<=9, SPAN<=9) [RHS<=7]` | #2517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2509 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #2407, #2415, #2446, #2448, #2503, #2532 | condizione ridondante × 6 |
| RHS=PURPOSE, soglia 7 | #2410 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #2442, #2456, #2465, #2496, #2497, #2525, #2526 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2413 `PURPOSE <- (ERECTED<=6, LENGTH<=40, SPAN<=5) [RHS<=7]` | #2414, #2439, #2515 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2550 `PURPOSE <- (ERECTED<=1, LENGTH<=90) [RHS<=7]` | #2419, #2518, #2529, #2551 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2505 `PURPOSE <- (ERECTED<=3, LOCATION<=9, TYPE<=7) [RHS<=7]` | #2422, #2424, #2493 | sbilanciata × 3 |
| RHS=PURPOSE, soglia 7 | #2426 `PURPOSE <- (ERECTED<=3, ID<=1, RIVER<=9, T-OR-D<=9) [RHS<=7]` | #2476, #2489 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2427 `PURPOSE <- (ERECTED<=3, LOCATION<=9, MATERIAL<=4, RIVER<=9) [RHS<=7]` | #2428, #2459 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #2429 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #2462 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2546 `PURPOSE <- (ERECTED<=6, RIVER<=9, SPAN<=3) [RHS<=7]` | #2440, #2454, #2495, #2534 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #2464 `PURPOSE <- (ERECTED<=4, RIVER<=9, T-OR-D<=9, TYPE<=5) [RHS<=7]` | #2441, #2528 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2460 `PURPOSE <- (ERECTED<=2, RIVER<=9, TYPE<=7) [RHS<=7]` | #2467, #2492 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #2481 `PURPOSE <- (CLEAR-G<=9, ERECTED<=1) [RHS<=7]` | #2463, #2539 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #2468 `PURPOSE <- (CLEAR-G<=9, ERECTED<=3, ID<=1, LOCATION<=9) [RHS<=7]` | #2480, #2500, #2501 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #2483 `PURPOSE <- (LENGTH<=20, MATERIAL<=2, RIVER<=9) [RHS<=7]` | #2474, #2523 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #2548 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #2491 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #2547 `PURPOSE <- (LENGTH<=20, MATERIAL<=2, REL-L<=9) [RHS<=7]` | #2504 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #2946 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=0, RIVER<=9) [RHS<=0]` | #2637, #2638, #2927, #2928, #3107, #3111, #3112, #3113 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #2639 `PURPOSE <- (LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=0]` | #2919 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #3106 `PURPOSE <- (ERECTED<=0, ID<=1, LOCATION<=9, REL-L<=0) [RHS<=0]` | #2651, #2652, #2669, #2674, #2712, #2790, #2792, #2794, #2813, #2834, #2871, #2872, #2887, #2976, #2986, #2988, #3097, #3130, #3131, #3134 | condizione ridondante × 20 |
| RHS=PURPOSE, soglia 0 | #2692 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=0) [RHS<=0]` | #2683, #2767, #3108 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #2728 `PURPOSE <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, REL-L<=9) [RHS<=0]` | #2820, #2944, #2951 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LENGTH, soglia 0 | #3300 `LENGTH <- (ERECTED<=9, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #3328, #3353 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #3442 `LANES <- (CLEAR-G<=9, ERECTED<=1, REL-L<=1, RIVER<=1, SPAN<=5, T-OR-D<=9, TYPE<=6) [RHS<=0]` | #3443, #3554, #3642, #3666, #3678, #3752 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #3647 `LANES <- (CLEAR-G<=9, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #3444, #3523, #3524, #3537, #3546, #3576, #3754, #3788, #3810, #3829, #3928, #4084 | condizione ridondante × 12 |
| RHS=LANES, soglia 0 | #3470 `LANES <- (CLEAR-G<=9, ERECTED<=5, LENGTH<=90, LOCATION<=9, TYPE<=4) [RHS<=0]` | #3454, #3471, #3472, #3515, #3516, #3549, #3550, #3633, #3645, #3970, #4073, #4074 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 0 | #3701 `LANES <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=70, LOCATION<=9) [RHS<=0]` | #3927, #4091 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #5057 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=4, REL-L<=1) [RHS<=0]` | #4725, #4775, #4789, #4917, #5098 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #4741 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=4, PURPOSE<=6, REL-L<=9, TYPE<=5) [RHS<=0]` | #4726, #4962, #5014 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4738 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #4727, #4776, #4816, #4819, #4844, #4902, #4931, #4973, #4982, #5010, #5016, #5091, #5099, #5111, #5119, #5120, #5161, #5195, #5196 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5179 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=4) [RHS<=0]` | #4730, #5189, #5190 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4731 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=9) [RHS<=0]` | #5187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4732 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #5164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5193 `T-OR-D <- (ERECTED<=9, LENGTH<=10) [RHS<=0]` | #4735, #5056 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4934 `T-OR-D <- (LANES<=0.9, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #4736, #4766, #4780, #4882, #4901, #4976, #5156 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4737 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=9) [RHS<=0]` | #4773, #4790, #4907, #5109, #5178 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4739 `T-OR-D <- (LENGTH<=0, LOCATION<=9, TYPE<=5) [RHS<=0]` | #4903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4740 `T-OR-D <- (LENGTH<=10, LOCATION<=5, TYPE<=5) [RHS<=0]` | #4760, #4796, #4896, #4942, #5022, #5146, #5162 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #5172 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=50, LOCATION<=9, REL-L<=1) [RHS<=0]` | #4742, #4743, #4756, #4757, #4840, #4897, #4992, #5015, #5051, #5114 | condizione ridondante × 10 |
| RHS=T-OR-D, soglia 0 | #4927 `T-OR-D <- (LENGTH<=10, LOCATION<=4, SPAN<=5) [RHS<=0]` | #4744, #4951, #4957, #5000 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #4745 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=7) [RHS<=0]` | #4849, #4894 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4829 `T-OR-D <- (ERECTED<=9, LENGTH<=90, LOCATION<=4, TYPE<=6) [RHS<=0]` | #4747, #4831, #4841, #4848, #4865, #4923, #4924, #4955, #4961, #4994, #5017, #5019, #5034, #5046, #5047, #5059, #5080, #5086, #5153, #5155, #5191 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=T-OR-D, soglia 0 | #5048 `T-OR-D <- (ERECTED<=1, LANES<=0.9, SPAN<=5, TYPE<=4) [RHS<=0]` | #4755, #4874, #5141, #5160 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #4948 `T-OR-D <- (LANES<=0.9, LENGTH<=90, RIVER<=1, TYPE<=5) [RHS<=0]` | #4762, #4768, #4774, #4833, #4878, #4879, #4880, #4916, #4943, #4949, #4983, #4984, #5071, #5081, #5097, #5194 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #4764 `T-OR-D <- (ERECTED<=9, ID<=1, LANES<=0.9, LENGTH<=90) [RHS<=0]` | #4908 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4765 `T-OR-D <- (CLEAR-G<=9, LENGTH<=40, LOCATION<=9, TYPE<=5) [RHS<=0]` | #5148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5082 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, LOCATION<=4, TYPE<=6) [RHS<=0]` | #4767, #4806, #4893 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4810 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=90, LOCATION<=9, SPAN<=5) [RHS<=0]` | #4772, #4851 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #4877 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=1) [RHS<=0]` | #4777, #4778, #4788, #4795, #5145, #5150, #5151 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #4779 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=90, SPAN<=5, TYPE<=5) [RHS<=0]` | #4803, #4804, #4805, #5004, #5074 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4784 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #4911, #4935 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5188 `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #4791, #4843, #5035 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4952 `T-OR-D <- (CLEAR-G<=9, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | #4798 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4999 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=2, SPAN<=5) [RHS<=0]` | #4809, #4950 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #4909 `T-OR-D <- (ID<=1, LANES<=0.9, LENGTH<=50, REL-L<=0) [RHS<=0]` | #4824, #4958, #5006, #5112 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #4826 `T-OR-D <- (CLEAR-G<=9, ID<=1, LANES<=0.9, LENGTH<=40) [RHS<=0]` | #4910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5113 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=4, PURPOSE<=6, SPAN<=9, TYPE<=5) [RHS<=0]` | #4839 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4845 `T-OR-D <- (LENGTH<=40, LOCATION<=0) [RHS<=0]` | #4993, #5021, #5147 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4914 `T-OR-D <- (LANES<=0.9, LENGTH<=10, LOCATION<=4) [RHS<=0]` | #4846, #4944, #5064, #5077, #5166 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #4913 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=1) [RHS<=0]` | #4847 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4850 `T-OR-D <- (LENGTH<=40, LOCATION<=9, SPAN<=5, TYPE<=4) [RHS<=0]` | #5001, #5053, #5175 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #4853 `T-OR-D <- (CLEAR-G<=9, LENGTH<=20, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #5182 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4861 `T-OR-D <- (ID<=1, LANES<=0.9, LOCATION<=4, REL-L<=1, RIVER<=9, SPAN<=5) [RHS<=0]` | #5032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5163 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=4) [RHS<=0]` | #4863, #4872, #4912, #5067, #5110, #5184, #5185 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #5003 `T-OR-D <- (LENGTH<=20, LOCATION<=4, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #4866, #4868, #4870, #4933, #5167 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #5002 `T-OR-D <- (LENGTH<=40, LOCATION<=2, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #4869 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #4886 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=7, MATERIAL<=4) [RHS<=0]` | #4964, #5009, #5088, #5103, #5123 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=T-OR-D, soglia 0 | #5083 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, LOCATION<=3, TYPE<=6) [RHS<=0]` | #4892 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5066 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=50, TYPE<=4) [RHS<=0]` | #4895, #4959, #5027, #5044, #5045, #5068, #5069, #5104, #5186 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #4936 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=9, REL-L<=1) [RHS<=0]` | #5040 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5055 `T-OR-D <- (LANES<=0.9, LENGTH<=90, LOCATION<=3, SPAN<=5, TYPE<=6) [RHS<=0]` | #4937, #5173 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #5054 `T-OR-D <- (LANES<=0.9, LENGTH<=80, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #4938, #5029, #5033, #5065, #5134, #5174, #5176 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=T-OR-D, soglia 0 | #5011 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=9, TYPE<=5) [RHS<=0]` | #5020 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #5165 `T-OR-D <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, LOCATION<=2) [RHS<=0]` | #5063 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5092 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #5149 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #5171 `T-OR-D <- (LENGTH<=40, LOCATION<=4, REL-L<=1, SPAN<=5) [RHS<=0]` | #5108 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #5202 `MATERIAL <- (T-OR-D<=9) [RHS<=5]` | #5203, #5206 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #5208 `MATERIAL <- (ID<=1, LOCATION<=3, REL-L<=0) [RHS<=5]` | #5216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #5209 `MATERIAL <- (ID<=2, LOCATION<=2, REL-L<=0) [RHS<=5]` | #5210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5227 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #5222, #5245, #5263, #5293, #5298, #5312, #5326, #5356, #5357, #5369, #5370, #5371, #5436, #5447, #5448, #5449, #5455 | condizione ridondante × 17 |
| RHS=MATERIAL, soglia 3 | #5229 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=8, PURPOSE<=6, REL-L<=9) [RHS<=3]` | #5460 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5240 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, SPAN<=5) [RHS<=3]` | #5230, #5367, #5428, #5452 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5235 `MATERIAL <- (LENGTH<=90, PURPOSE<=6, REL-L<=0, RIVER<=9, SPAN<=5, T-OR-D<=9) [RHS<=3]` | #5374, #5380 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #5316 `MATERIAL <- (ERECTED<=9, LENGTH<=30, PURPOSE<=6) [RHS<=3]` | #5237, #5387, #5459 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5261 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #5242, #5314 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #5446 `MATERIAL <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, LOCATION<=8) [RHS<=3]` | #5280, #5289, #5305, #5309, #5372, #5373, #5381, #5393, #5401, #5408, #5411, #5423, #5458 | condizione ridondante × 13 |
| RHS=MATERIAL, soglia 3 | #5282 `MATERIAL <- (CLEAR-G<=9, LENGTH<=30, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #5360 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #5286 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=9, PURPOSE<=6, RIVER<=9, SPAN<=5) [RHS<=3]` | #5287, #5308, #5402 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #5361 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=3]` | #5362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5388 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, PURPOSE<=6, RIVER<=9, SPAN<=3) [RHS<=3]` | #5389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #5429 `MATERIAL <- (CLEAR-G<=9, LENGTH<=30, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #5390, #5440, #5441 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #5481 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #5506, #5546, #5547, #5548, #5696, #5955, #5956 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5505 `MATERIAL <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=0]` | #5490, #5491, #5502, #5503, #5541, #5542, #5558, #5559, #5560, #5561, #5569, #5595, #5596, #5597, #5727, #5746, #5747, #5775, #5819, #5834, #5842, #5943, #5979, #5982, #6010 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5719 `MATERIAL <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=0]` | #5501, #5550, #5614, #5651, #5849, #5851, #5908, #5992, #6013, #6033 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 0 | #6032 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, TYPE<=5) [RHS<=0]` | #5511, #5644, #5804, #5821, #5946, #5993 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #5525 `MATERIAL <- (LENGTH<=80, PURPOSE<=6, REL-L<=0, RIVER<=9, SPAN<=5, T-OR-D<=9) [RHS<=0]` | #5690, #5692, #5857, #5874, #5875, #5913 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5534 `MATERIAL <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=9, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #5606, #5639, #5640, #5641, #5645, #5648, #5654, #5655, #5657, #5658, #5661, #5666, #5667, #5678, #5688, #5711, #5716, #5717, #5728, #5793, #5801, #5802, #5833, #5853, #5854, #5855, #5856, #5879, #5881, #5883, #5900, #5911, #5912, #5914, #5928, #5940, #5962, #5968, #6003, #6006, #6020, #6021 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 18 |
| RHS=MATERIAL, soglia 0 | #5557 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #5691, #5715, #5823, #5876, #5994, #5996 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #5627 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #5562, #5765, #5967 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5995 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=7, REL-L<=0, SPAN<=5) [RHS<=0]` | #5689 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5812 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #5973 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #5822 `MATERIAL <- (CLEAR-G<=9, LENGTH<=70, PURPOSE<=6, REL-L<=9, TYPE<=5) [RHS<=0]` | #5830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #5902 `MATERIAL <- (CLEAR-G<=9, LENGTH<=20, PURPOSE<=7, RIVER<=9, SPAN<=5) [RHS<=0]` | #5924, #5969 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #5944 `MATERIAL <- (ERECTED<=0, LOCATION<=9, PURPOSE<=6) [RHS<=0]` | #6009 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #6062 `SPAN <- (LENGTH<=90, LOCATION<=3, REL-L<=0) [RHS<=6]` | #6041, #6044, #6045, #6063, #6100 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #6042 `SPAN <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6150 `SPAN <- (CLEAR-G<=9, ERECTED<=0, LOCATION<=9) [RHS<=6]` | #6056, #6096, #6097, #6104, #6155, #6207 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6058 `SPAN <- (CLEAR-G<=9, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #6071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6222 `SPAN <- (ERECTED<=9, LENGTH<=80) [RHS<=6]` | #6060, #6212 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6135 `SPAN <- (LENGTH<=90, LOCATION<=1) [RHS<=6]` | #6061, #6185, #6214 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #6119 `SPAN <- (ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, TYPE<=7) [RHS<=6]` | #6081, #6131, #6153, #6157, #6174 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6093 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #6162, #6172 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #6095 `SPAN <- (CLEAR-G<=9, LOCATION<=0, PURPOSE<=5, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6102 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=9) [RHS<=6]` | #6205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6103 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=9, T-OR-D<=9) [RHS<=6]` | #6197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #6121 `SPAN <- (LOCATION<=0, MATERIAL<=4, PURPOSE<=7, T-OR-D<=9, TYPE<=7) [RHS<=6]` | #6192, #6206 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #6232 `SPAN <- (ERECTED<=9, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=0]` | #6312, #6418 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #6242 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=1, PURPOSE<=6, REL-L<=1, TYPE<=7) [RHS<=0]` | #6243, #6287, #6349, #6469, #6474, #6530 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #6383 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=0, TYPE<=7) [RHS<=0]` | #6286 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #6537 `SPAN <- (ID<=1, LENGTH<=0, LOCATION<=1) [RHS<=0]` | #6295, #6299, #6336, #6358, #6390, #6410, #6417, #6452, #6454, #6487, #6500, #6509 | condizione ridondante × 12 |
| RHS=SPAN, soglia 0 | #6342 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=9, T-OR-D<=9) [RHS<=0]` | #6458, #6517 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6704 `REL-L <- (LANES<=0.9, LOCATION<=0, MATERIAL<=4) [RHS<=2]` | #6552 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6720 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #6554, #6751 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6555 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6556 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6582 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6813 `REL-L <- (ERECTED<=0, LENGTH<=70) [RHS<=2]` | #6558, #6570, #6581, #6590, #6614, #6642, #6710, #6728, #6742, #6759, #6785, #6796, #6814 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6660 `REL-L <- (ID<=1, LENGTH<=90, TYPE<=4) [RHS<=2]` | #6559, #6604, #6645, #6646, #6671, #6678, #6680, #6711, #6735, #6738 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #6562 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #6658 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6566 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #6568, #6699 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6572 `REL-L <- (ERECTED<=5, LENGTH<=90, RIVER<=9) [RHS<=2]` | #6618, #6665, #6669, #6770 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6651 `REL-L <- (ID<=1, LANES<=0.9, LOCATION<=4, MATERIAL<=4, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6574 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6578 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #6576, #6637 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6601 `REL-L <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #6577, #6599, #6600, #6622, #6627, #6629, #6663, #6688, #6721 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6737 `REL-L <- (ERECTED<=8, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6585, #6668, #6723 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #6589 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=9, T-OR-D<=9, TYPE<=7) [RHS<=2]` | #6588, #6776 | sbilanciata × 2 |
| RHS=REL-L, soglia 2 | #6638 `REL-L <- (ERECTED<=2, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=2]` | #6592 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6786 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=9, SPAN<=9) [RHS<=2]` | #6593, #6616, #6655, #6701 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #6594 `REL-L <- (ERECTED<=9, LOCATION<=3, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6609 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6595 `REL-L <- (ERECTED<=8, LOCATION<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6750, #6754, #6762 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #6679 `REL-L <- (ERECTED<=7, LENGTH<=70, LOCATION<=6) [RHS<=2]` | #6598, #6670, #6726 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6615 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=9, SPAN<=9) [RHS<=2]` | #6602, #6619, #6664 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6606 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=5) [RHS<=2]` | #6620 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6607 `REL-L <- (ERECTED<=2, LOCATION<=9, PURPOSE<=6, SPAN<=9) [RHS<=2]` | #6802 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6608 `REL-L <- (ID<=1, LANES<=0.9, LOCATION<=9, SPAN<=9, TYPE<=4) [RHS<=2]` | #6632 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6611 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6612 `REL-L <- (LENGTH<=30, LOCATION<=9, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #6623, #6643, #6644, #6700, #6729, #6747, #6811 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #6631 `REL-L <- (CLEAR-G<=9, LENGTH<=70, RIVER<=9, T-OR-D<=9) [RHS<=2]` | #6774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6634 `REL-L <- (CLEAR-G<=9, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #6635 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6649 `REL-L <- (LENGTH<=20, MATERIAL<=2, PURPOSE<=7, T-OR-D<=9) [RHS<=2]` | #6781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6654 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=2]` | #6771, #6806 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6656 `REL-L <- (ERECTED<=1, ID<=1, LOCATION<=9, T-OR-D<=9) [RHS<=2]` | #6692, #6763 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #6713 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=9) [RHS<=2]` | #6659, #6690, #6702 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #6672 `REL-L <- (LANES<=0.9, LOCATION<=9, MATERIAL<=4, PURPOSE<=6, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6764 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6675 `REL-L <- (ERECTED<=8, ID<=1, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6795 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6682 `REL-L <- (ERECTED<=4, LENGTH<=70, PURPOSE<=6) [RHS<=2]` | #6718, #6746, #6779, #6789 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #6691 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=9, SPAN<=9) [RHS<=2]` | #6799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6695 `REL-L <- (CLEAR-G<=9, LANES<=0.9, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=2]` | #6753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6712 `REL-L <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=2]` | #6775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6714 `REL-L <- (CLEAR-G<=9, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #6715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6719 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LOCATION<=0, SPAN<=9) [RHS<=2]` | #6730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6736 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #6757 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6740 `REL-L <- (ERECTED<=5, LOCATION<=4, MATERIAL<=4, T-OR-D<=9) [RHS<=2]` | #6743 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #6809 `REL-L <- (ID<=1, LENGTH<=90, LOCATION<=2, SPAN<=5) [RHS<=2]` | #6745 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6749 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, TYPE<=7) [RHS<=2]` | #6807 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #6766 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=9) [RHS<=2]` | #6767, #6800, #6801 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #6871 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #6819, #6827, #6830, #6832, #6835, #6836, #6837, #6838, #6842, #6847, #6853, #6854, #6862, #6867, #6912, #6913, #6914, #6916, #6918, #6921, #6922, #6932, #6934, #6949, #6957, #6962, #6964, #6969, #6981, #6983, #6985, #6986, #6987, #6988, #7003, #7004, #7005, #7008, #7009, #7010, #7011, #7023, #7024, #7032, #7040, #7052, #7055, #7057, #7058, #7075, #7080, #7081, #7082, #7084, #7087, #7091, #7097, #7098, #7099, #7100, #7101, #7105, #7106, #7113, #7114, #7115, #7120, #7134 | condizione ridondante × 64; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 1 | #6885 `REL-L <- (ERECTED<=9, ID<=1, LENGTH<=90, TYPE<=4) [RHS<=1]` | #6820, #6822, #6834, #6844, #6852, #6876, #6890, #6891, #6893, #6895, #6896, #6898, #6937, #6939, #6950, #6967, #6984, #6989, #7006, #7031, #7065, #7096, #7104 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 1 | #6956 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=9, T-OR-D<=9, TYPE<=4) [RHS<=1]` | #6821, #6861, #6917, #6919, #6944, #6997, #7128 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=REL-L, soglia 1 | #7050 `REL-L <- (ERECTED<=6, ID<=1, LANES<=0.9, LOCATION<=2, SPAN<=5) [RHS<=1]` | #6828, #6856 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #6886 `REL-L <- (ERECTED<=0, ID<=1, LENGTH<=90, TYPE<=5) [RHS<=1]` | #6833, #6843, #6846, #6897, #6899, #6924, #6931, #6933, #6938, #6951, #6953, #6972, #7001, #7035, #7038, #7039, #7095, #7103 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6845 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=6, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #6952, #6971, #6973, #7002, #7007, #7037, #7102 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6958 `REL-L <- (ERECTED<=2, LENGTH<=90, LOCATION<=2) [RHS<=1]` | #6857, #6863, #6907, #7044 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #6974 `REL-L <- (ERECTED<=2, LENGTH<=90, LOCATION<=9, T-OR-D<=9) [RHS<=1]` | #6858, #6864, #6908, #6941, #6966, #6975, #7022, #7026, #7045, #7061, #7062, #7072, #7076, #7078 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6859 `REL-L <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #6872, #6954 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #6860 `REL-L <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=3, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #6873, #6955 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #6945 `REL-L <- (ERECTED<=2, ID<=1, LENGTH<=90, RIVER<=9) [RHS<=1]` | #6865, #6991, #7077, #7093, #7094 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6874 `REL-L <- (ERECTED<=1, ID<=1, LANES<=0.9, RIVER<=9, SPAN<=9, T-OR-D<=9) [RHS<=1]` | #6926 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6894 `REL-L <- (ERECTED<=9, LENGTH<=70, LOCATION<=6, TYPE<=5) [RHS<=1]` | #6875, #6990, #7030, #7033, #7043 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #6877 `REL-L <- (ERECTED<=0, LANES<=0.9, PURPOSE<=6, T-OR-D<=9, TYPE<=5) [RHS<=1]` | #7047, #7130 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #6995 `REL-L <- (ERECTED<=0, LENGTH<=70, TYPE<=6) [RHS<=1]` | #6882, #6923, #7000, #7013, #7014, #7015, #7018, #7034, #7066, #7119 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #7049 `REL-L <- (ERECTED<=1, ID<=1, LANES<=0.9, LOCATION<=4, SPAN<=9) [RHS<=1]` | #6888, #6889, #6909, #6911, #6970, #7068, #7069, #7135 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #7108 `REL-L <- (ID<=1, LENGTH<=90, LOCATION<=6, RIVER<=9, TYPE<=4) [RHS<=1]` | #6920, #6942, #6998, #7025, #7042, #7129 | condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #6928 `REL-L <- (ERECTED<=0, ID<=1, LOCATION<=9, T-OR-D<=9) [RHS<=1]` | #6948 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7439 `REL-L <- (ERECTED<=0, LENGTH<=90, TYPE<=5) [RHS<=0]` | #7143, #7144, #7160, #7177, #7187, #7201, #7203, #7212, #7218, #7220, #7230, #7232, #7236, #7239, #7242, #7252, #7253, #7258, #7269, #7289, #7292, #7303, #7306, #7318, #7340, #7361, #7379, #7388, #7393, #7403, #7454, #7477, #7481, #7486, #7489, #7508, #7511, #7512, #7524, #7528, #7540, #7546, #7552, #7553, #7554, #7580, #7581, #7583, #7584, #7614, #7623, #7629, #7638, #7642, #7647, #7648 | condizione ridondante × 56 |
| RHS=REL-L, soglia 0 | #7332 `REL-L <- (ERECTED<=1, ID<=1, LENGTH<=90, RIVER<=9) [RHS<=0]` | #7145, #7265, #7286, #7324, #7334, #7346, #7364, #7525, #7564, #7601, #7613, #7617, #7650, #7651 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7155 `REL-L <- (ERECTED<=7, ID<=1, LANES<=0.9, LOCATION<=2, MATERIAL<=2, T-OR-D<=9) [RHS<=0]` | #7159, #7188, #7189, #7207, #7208, #7395, #7396, #7398, #7434, #7470, #7471 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 0 | #7351 `REL-L <- (ERECTED<=1, LENGTH<=90, LOCATION<=2) [RHS<=0]` | #7156, #7157, #7165, #7173, #7178, #7179, #7183, #7185, #7192, #7202, #7204, #7223, #7228, #7241, #7246, #7247, #7310, #7322, #7326, #7336, #7349, #7350, #7360, #7368, #7373, #7374, #7375, #7414, #7417, #7418, #7419, #7420, #7423, #7424, #7428, #7429, #7448, #7449, #7452, #7466, #7474, #7476, #7482, #7487, #7494, #7495, #7502, #7503, #7504, #7522, #7523, #7530, #7531, #7550, #7551, #7570, #7571, #7572, #7577, #7578, #7596, #7598, #7600, #7618, #7625, #7626 | condizione ridondante × 66 |
| RHS=REL-L, soglia 0 | #7389 `REL-L <- (ERECTED<=2, LANES<=0.9, LENGTH<=90, LOCATION<=2) [RHS<=0]` | #7166, #7167, #7169, #7180, #7191, #7195, #7224, #7225, #7244, #7261, #7266, #7268, #7294, #7321, #7330, #7344, #7348, #7400, #7401, #7441, #7490, #7561, #7637 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7168 `REL-L <- (CLEAR-G<=9, ERECTED<=9, LENGTH<=70, LOCATION<=6, TYPE<=5) [RHS<=0]` | #7263, #7558, #7622 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7198 `REL-L <- (ERECTED<=0, ID<=1, LANES<=0.9, LENGTH<=70) [RHS<=0]` | #7267, #7302, #7309, #7320, #7378, #7442, #7443, #7453, #7461, #7464, #7473, #7480, #7491, #7492, #7499, #7582, #7602, #7619, #7643, #7645, #7655, #7659, #7660, #7668 | a parità di distanza, si tiene la prima nell'ordine del file × 14; condizione ridondante × 10 |
| RHS=REL-L, soglia 0 | #7305 `REL-L <- (LANES<=0.9, LOCATION<=0, MATERIAL<=2, T-OR-D<=9) [RHS<=0]` | #7209, #7498, #7652 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7210 `REL-L <- (CLEAR-G<=9, LENGTH<=90, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #7211, #7226, #7312, #7506, #7542, #7568 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #7371 `REL-L <- (ERECTED<=0, ID<=1, MATERIAL<=4, SPAN<=9, T-OR-D<=9, TYPE<=5) [RHS<=0]` | #7221, #7510 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #7567 `REL-L <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=90, LOCATION<=3, TYPE<=4) [RHS<=0]` | #7227, #7313, #7505 | condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #7387 `REL-L <- (ERECTED<=7, ID<=1, LANES<=0.9, LOCATION<=2, PURPOSE<=6, T-OR-D<=9) [RHS<=0]` | #7240, #7435 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #7416 `REL-L <- (CLEAR-G<=9, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #7605 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #7588 `REL-L <- (ERECTED<=0, ID<=1, LOCATION<=9, PURPOSE<=6, T-OR-D<=9) [RHS<=0]` | #7526, #7591, #7594, #7595, #7627, #7631, #7632, #7634, #7658, #7661, #7665 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 8 | #7683 `TYPE <- (T-OR-D<=9) [RHS<=8]` | #7686, #7699 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7769 `TYPE <- (ERECTED<=7, LOCATION<=1, REL-L<=0, SPAN<=5) [RHS<=7]` | #7701, #7749, #7804, #7840, #7883 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7826 `TYPE <- (LANES<=0.9, LENGTH<=70, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #7702, #7706, #7836 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7703 `TYPE <- (LENGTH<=90, MATERIAL<=2, REL-L<=1, RIVER<=9, SPAN<=5) [RHS<=7]` | #7796, #7799, #7900 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7757 `TYPE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #7709, #7732, #7737, #7760, #7797, #7844, #7864 | condizione ridondante × 7 |
| RHS=TYPE, soglia 7 | #7906 `TYPE <- (ERECTED<=1, LENGTH<=90) [RHS<=7]` | #7714, #7720, #7721, #7789, #7790, #7865, #7887, #7907 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7851 `TYPE <- (ERECTED<=4, LENGTH<=90, REL-L<=0) [RHS<=7]` | #7719, #7731, #7743, #7752, #7783 | condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #7722 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=9, SPAN<=3) [RHS<=7]` | #7898 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7724 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=8, RIVER<=9) [RHS<=7]` | #7754, #7888 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #7726 `TYPE <- (LENGTH<=90, LOCATION<=1, REL-L<=0) [RHS<=7]` | #7750, #7822, #7825 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #7733 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=90, LOCATION<=9) [RHS<=7]` | #7762, #7847, #7899 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7845 `TYPE <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=7]` | #7738, #7771, #7773, #7782, #7795, #7802, #7812, #7816, #7827 | condizione ridondante × 9 |
| RHS=TYPE, soglia 7 | #7742 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=40, PURPOSE<=6) [RHS<=7]` | #7748, #7758, #7780, #7819, #7841, #7843, #7849, #7858, #7872, #7878, #7905 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #7746 `TYPE <- (LENGTH<=70, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #7798, #7815 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #7747 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=7]` | #7767 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7751 `TYPE <- (CLEAR-G<=9, LENGTH<=70, REL-L<=0, RIVER<=1) [RHS<=7]` | #7766, #7791 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7821 `TYPE <- (LENGTH<=90, LOCATION<=9, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #7756, #7809, #7824, #7873 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #7765 `TYPE <- (ERECTED<=9, LENGTH<=90, REL-L<=0, SPAN<=5) [RHS<=7]` | #7855, #7885, #7903 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #7776 `TYPE <- (LENGTH<=90, MATERIAL<=2, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #7768, #7777, #7778, #7786, #7810, #7817, #7818, #7828, #7829, #7830, #7862, #7863, #7868, #7869, #7870, #7896 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=TYPE, soglia 7 | #7886 `TYPE <- (ERECTED<=5, LENGTH<=90, MATERIAL<=2) [RHS<=7]` | #7814 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #7901 `TYPE <- (ERECTED<=5, LENGTH<=90, PURPOSE<=6) [RHS<=7]` | #7871 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8202 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=70, RIVER<=1, T-OR-D<=9) [RHS<=6]` | #7911 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #7975 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #7916, #7931, #8039, #8122, #8159, #8201, #8203 | condizione ridondante × 7 |
| RHS=TYPE, soglia 6 | #7919 `TYPE <- (CLEAR-G<=9, LENGTH<=60, LOCATION<=2) [RHS<=6]` | #7917, #7920, #7927, #8151, #8152 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #7921 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=1) [RHS<=6]` | #7947, #7948, #7965, #8033, #8083, #8150 | condizione ridondante × 6 |
| RHS=TYPE, soglia 6 | #7995 `TYPE <- (ERECTED<=0, LANES<=0.9, REL-L<=0) [RHS<=6]` | #7942, #7953, #7981, #7991, #8003, #8010, #8013, #8050, #8051, #8076, #8081, #8110, #8112, #8125, #8143, #8209 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #8167 `TYPE <- (LANES<=0.9, LENGTH<=70, MATERIAL<=4, RIVER<=1, T-OR-D<=9) [RHS<=6]` | #7987 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #8031 `TYPE <- (ERECTED<=7, LENGTH<=70, RIVER<=1, T-OR-D<=9) [RHS<=6]` | #8032 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8078 `TYPE <- (CLEAR-G<=9, ID<=1, LENGTH<=20, LOCATION<=9) [RHS<=6]` | #8037, #8070, #8175, #8193, #8212 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8066 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=2, SPAN<=5) [RHS<=6]` | #8100, #8206 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #8178 `TYPE <- (ERECTED<=3, LENGTH<=60, REL-L<=0) [RHS<=6]` | #8067, #8074, #8089, #8126 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #8068 `TYPE <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=6]` | #8069, #8090, #8091, #8092, #8148, #8164 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #8098 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=20, RIVER<=9) [RHS<=6]` | #8207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #8230 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1) [RHS<=5]` | #8223, #8229, #8233, #8239, #8240, #8245, #8247, #8252, #8256, #8262, #8268, #8274, #8280, #8291, #8292, #8300, #8310, #8322, #8326, #8332 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 5 | #8224 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=80, REL-L<=1, RIVER<=1, T-OR-D<=9) [RHS<=5]` | #8275 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #8271 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0, RIVER<=9) [RHS<=5]` | #8294, #8307, #8311 | condizione ridondante × 3 |
| RHS=TYPE, soglia 5 | #8287 `TYPE <- (CLEAR-G<=9, LENGTH<=70, LOCATION<=1, PURPOSE<=7, REL-L<=1, T-OR-D<=9) [RHS<=5]` | #8279, #8314 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8347 `TYPE <- (ERECTED<=0, ID<=1, PURPOSE<=6, RIVER<=1, T-OR-D<=9) [RHS<=0]` | #8349, #8355, #8363, #8369, #8440, #8533, #8591, #8634, #8643, #8708, #8819, #8839, #8842, #8951 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 5 |
| RHS=TYPE, soglia 0 | #8625 `TYPE <- (CLEAR-G<=9, LANES<=0.9, LENGTH<=0, REL-L<=1, RIVER<=9) [RHS<=0]` | #8354, #8374, #8375, #8480, #8508, #8560, #8646, #8722, #8736, #8836, #8901, #8936 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #8694 `TYPE <- (LENGTH<=70, LOCATION<=1, MATERIAL<=2, REL-L<=1, T-OR-D<=9) [RHS<=0]` | #8397, #8675, #8695, #8730, #8767, #8797, #8824, #8832, #8833, #8846, #8847 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #8809 `TYPE <- (CLEAR-G<=9, ERECTED<=3, LENGTH<=60, REL-L<=1) [RHS<=0]` | #8415, #8475, #8677, #8911 | condizione ridondante × 4 |
| RHS=TYPE, soglia 0 | #8546 `TYPE <- (ID<=2, LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0, RIVER<=9) [RHS<=0]` | #8740 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #8613 `TYPE <- (ERECTED<=2, LENGTH<=70, RIVER<=1, T-OR-D<=9) [RHS<=0]` | #8664, #8939, #8960 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 2392 | `PURPOSE <- (RIVER<=9) [RHS<=8]` | 256 |
| 2398 | `PURPOSE <- (REL-L<=9) [RHS<=8]` | 465 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 48.39%; il minimo è 48.39%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 8961 a 7684 regole riduce il termine quadratico di circa **1.4 volte** ((8961/7684)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 7264 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_28_2/soglia_9/rfd_potate_bridges_28_2_soglia_9.csv`
