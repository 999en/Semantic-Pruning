# Potatura semantica delle RFD — bridges_28_4, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_bridges.csv`
- Dataset: `bridges_28_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 14711 |
| RFD dopo il pruning | 12955 |
| RFD rimosse | 1756 |
| Riduzione | 11.9% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 12955 |
| Cluster con più di una RFD | 307 |
| Cluster da una sola RFD | 12648 |
| RFD con donor set vuoto (non fuse) | 12457 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.29x |

## Lettura del risultato

La riduzione è 11.9% (1756 regole su 14711). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 307 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 5 regole; rappresentante scelta: #9087 `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 8765 | `T-OR-D <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | 3 | 9 | 0.6222 | 0.1111 | sbilanciata (somma distanze 0.6222 contro 0.5111) |
| 8867 | `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6, RIVER<=11) [RHS<=0]` | 4 | 9 | 0.5111 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 9087 | `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | 3 | 9 | 0.5111 | 0.0000 | **rappresentante** |

La regola #8867 ha 4 attributi LHS contro 3 di #9087, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 7 regole; rappresentante scelta: #5024 `PURPOSE <- (ERECTED<=6, RIVER<=11, SPAN<=3) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 5023 | `PURPOSE <- (ERECTED<=4, RIVER<=11, SPAN<=5) [RHS<=7]` | 3 | 5 | 1.0000 | 0.1667 | sbilanciata (somma distanze 1.0000 contro 0.1667) |
| 5024 | `PURPOSE <- (ERECTED<=6, RIVER<=11, SPAN<=3) [RHS<=7]` | 3 | 6 | 0.1667 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #5024 ha la somma di distanze minima (0.1667). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #5023 (1.0000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 12 | #2509 `LOCATION <- (CLEAR-G<=12, ERECTED<=4, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=12]` | #2781 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2665 `LOCATION <- (ERECTED<=6, LANES<=1.2, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #2520, #2555, #2710 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #2784 `LOCATION <- (ERECTED<=2, LANES<=1.2, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=12]` | #2551, #2556, #2682, #2776, #2780 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 12 | #2609 `LOCATION <- (CLEAR-G<=12, ERECTED<=4, ID<=1, LENGTH<=120, REL-L<=0, RIVER<=12, TYPE<=7) [RHS<=12]` | #2742 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2617 `LOCATION <- (ERECTED<=1, LANES<=1.2, RIVER<=1, TYPE<=4) [RHS<=12]` | #2664, #2707, #2745 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 11 | #2912 `LOCATION <- (ERECTED<=6, ID<=1, LANES<=1.2, RIVER<=1, SPAN<=5) [RHS<=11]` | #2797, #2806, #2826, #2839, #2881, #2896, #2899 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 11 | #2833 `LOCATION <- (ERECTED<=1, LANES<=1.2, REL-L<=1, RIVER<=1) [RHS<=11]` | #2805, #2807, #2816, #2827, #2840, #2858, #2869, #2870, #2873, #2874, #2893, #2902, #2907, #2913, #2914, #2915 | condizione ridondante × 16 |
| RHS=LOCATION, soglia 11 | #2850 `LOCATION <- (ERECTED<=6, LANES<=1.2, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=11]` | #2852, #2868, #2882, #2910, #2911 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 11 | #2908 `LOCATION <- (CLEAR-G<=12, ERECTED<=4, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #2856 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #2969 `LOCATION <- (ERECTED<=0, RIVER<=1, SPAN<=5) [RHS<=10]` | #2924, #2932, #2933, #2938, #2939, #2942, #2950, #2962, #2963, #2965, #2970, #2974 | condizione ridondante × 12 |
| RHS=LOCATION, soglia 10 | #2925 `LOCATION <- (CLEAR-G<=12, ERECTED<=4, MATERIAL<=4, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=10]` | #2968 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #2931 `LOCATION <- (ERECTED<=0, LANES<=1.2, RIVER<=1) [RHS<=10]` | #2953 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #2967 `LOCATION <- (ERECTED<=6, LANES<=1.2, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=10]` | #2944, #2945, #2949 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 10 | #2975 `LOCATION <- (ERECTED<=12, ID<=1, LANES<=1.2, MATERIAL<=4, RIVER<=1, SPAN<=5) [RHS<=10]` | #2958, #2964 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 9 | #2990 `LOCATION <- (ERECTED<=1, LANES<=1.2, MATERIAL<=4, REL-L<=0, RIVER<=1) [RHS<=9]` | #2980, #2982, #2985, #2992 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 9 | #2989 `LOCATION <- (ERECTED<=3, LANES<=1.2, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=9]` | #2991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #3065 `LOCATION <- (ERECTED<=0, LANES<=1.2, REL-L<=0, RIVER<=1) [RHS<=8]` | #2995, #2996, #3003, #3025, #3026, #3041, #3068, #3092 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 8 | #3008 `LOCATION <- (CLEAR-G<=12, ERECTED<=5, ID<=1, LENGTH<=120, PURPOSE<=6, REL-L<=0, TYPE<=7) [RHS<=8]` | #3014 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3134 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, REL-L<=1) [RHS<=7]` | #3175, #3421 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #3510 `LOCATION <- (ERECTED<=1, ID<=1, LANES<=1.2, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=6]` | #3440, #3441, #3541, #3542, #3598, #3605, #3639, #3641, #3761, #3762, #3763, #3799, #3876, #3878 | condizione ridondante × 14 |
| RHS=LOCATION, soglia 6 | #3489 `LOCATION <- (CLEAR-G<=12, ERECTED<=5, ID<=1, LENGTH<=120, REL-L<=0, RIVER<=11) [RHS<=6]` | #3672, #3815, #3847 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #3581 `LOCATION <- (ERECTED<=3, LANES<=1.2, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=6]` | #3599, #3600, #3640, #3645, #3877 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=LOCATION, soglia 5 | #3930 `LOCATION <- (ERECTED<=0, ID<=1, RIVER<=1, SPAN<=5) [RHS<=5]` | #3901, #3907, #3908, #3920, #3922, #3923, #3926, #3933, #3934, #3935, #3936, #3937, #3938, #3939, #3959, #3960, #3961, #3962, #3976, #3982, #3983, #3984, #3989, #3995, #4002, #4005, #4006, #4010, #4014, #4036, #4037, #4038, #4040, #4042, #4056, #4059 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #3965 `LOCATION <- (CLEAR-G<=12, ERECTED<=12, ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=11) [RHS<=5]` | #3932 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #4020 `LOCATION <- (ERECTED<=2, LANES<=1.2, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=5]` | #3952, #4039 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 4 | #4133 `LOCATION <- (CLEAR-G<=12, ERECTED<=5, ID<=1, LENGTH<=120, PURPOSE<=6, RIVER<=11) [RHS<=4]` | #4144, #4188 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 8 | #4839 `PURPOSE <- (T-OR-D<=12) [RHS<=8]` | #4840, #4843, #4844, #4845, #4847, #4848 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 7 | #5024 `PURPOSE <- (ERECTED<=6, RIVER<=11, SPAN<=3) [RHS<=7]` | #4850, #4893, #4909, #4961, #5010, #5023 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #4851 `PURPOSE <- (ERECTED<=3, REL-L<=0, RIVER<=11, SPAN<=12) [RHS<=7]` | #4988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4856 `PURPOSE <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=120, TYPE<=5) [RHS<=7]` | #4912 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4858 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, RIVER<=11, T-OR-D<=12) [RHS<=7]` | #4895, #4911, #4922, #4962, #4963, #4998, #4999 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #5013 `PURPOSE <- (ERECTED<=4, LOCATION<=12, SPAN<=5) [RHS<=7]` | #4859, #4916, #4931, #4945, #4964, #5014 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4872 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #4861, #4873, #4875, #4903, #4958, #4960, #4967, #4975, #4978, #4985, #5006 | condizione ridondante × 5; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #5007 `PURPOSE <- (LENGTH<=40, REL-L<=0, TYPE<=5) [RHS<=7]` | #4862 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4863 `PURPOSE <- (ERECTED<=3, LENGTH<=120, SPAN<=5) [RHS<=7]` | #4946, #4993, #4994, #4995, #4997, #5018 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #4864 `PURPOSE <- (ERECTED<=6, LENGTH<=40, SPAN<=5) [RHS<=7]` | #4869, #4886, #4902, #4939, #4944, #4952, #4990 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #4865 `PURPOSE <- (ERECTED<=6, LENGTH<=120, SPAN<=3) [RHS<=7]` | #4891, #4907, #4986 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #4948 `PURPOSE <- (LENGTH<=20, LOCATION<=0) [RHS<=7]` | #4868, #4896 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4874 `PURPOSE <- (ERECTED<=4, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #4924 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4877 `PURPOSE <- (ERECTED<=3, ID<=1, RIVER<=11, T-OR-D<=12) [RHS<=7]` | #4936, #4954 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4878 `PURPOSE <- (ERECTED<=3, LOCATION<=9, MATERIAL<=4, RIVER<=11) [RHS<=7]` | #4914, #4953 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #4881 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #4880, #4918, #4981, #5027 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4885 `PURPOSE <- (ERECTED<=3, LENGTH<=120, TYPE<=7) [RHS<=7]` | #4889, #4989, #5004 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #4887 `PURPOSE <- (ERECTED<=12, LENGTH<=120, TYPE<=3) [RHS<=7]` | #5002 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4938 `PURPOSE <- (ERECTED<=12, ID<=1, LENGTH<=120, TYPE<=3) [RHS<=7]` | #4890, #4930, #4955, #4980, #5022 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4897 `PURPOSE <- (LENGTH<=20, LOCATION<=12, MATERIAL<=2) [RHS<=7]` | #4947 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4900 `PURPOSE <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=12, TYPE<=5) [RHS<=7]` | #4973, #4992 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4906 `PURPOSE <- (ERECTED<=1, ID<=1, REL-L<=0) [RHS<=7]` | #4908 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4915 `PURPOSE <- (ERECTED<=2, RIVER<=11, TYPE<=7) [RHS<=7]` | #4925, #4957 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #4919 `PURPOSE <- (ERECTED<=2, LOCATION<=12, MATERIAL<=4, REL-L<=0) [RHS<=7]` | #4926, #4927, #4940, #4941, #4968, #4969, #4970, #5000, #5001 | a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=PURPOSE, soglia 7 | #4920 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #4942, #5020 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #4921 `PURPOSE <- (ERECTED<=4, RIVER<=11, T-OR-D<=12, TYPE<=5) [RHS<=7]` | #5003, #5017 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4923 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #5009 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #5029 `PURPOSE <- (ERECTED<=1, LENGTH<=120) [RHS<=7]` | #4929, #4971 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #5026 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #4956 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #5008 `PURPOSE <- (LENGTH<=40, REL-L<=1, TYPE<=4) [RHS<=7]` | #4972 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4976 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #5021 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4991 `PURPOSE <- (ERECTED<=2, REL-L<=0, RIVER<=11) [RHS<=7]` | #4996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #5033 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #5034, #5041, #5048, #5049, #5054, #5056, #5067, #5068, #5070 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 4 | #5102 `PURPOSE <- (ERECTED<=1, ID<=1, LOCATION<=4, REL-L<=0) [RHS<=4]` | #5078, #5083, #5097, #5101, #5103 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 0 | #5113 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=120, LOCATION<=4) [RHS<=0]` | #5376, #5812 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #5437 `PURPOSE <- (ERECTED<=1, LENGTH<=120, LOCATION<=5) [RHS<=0]` | #5114, #5117, #5139, #5165, #5185, #5194, #5195, #5198, #5199, #5216, #5217, #5220, #5221, #5233, #5236, #5247, #5248, #5251, #5257, #5273, #5294, #5368, #5381, #5382, #5383, #5393, #5394, #5399, #5423, #5424, #5425, #5426, #5453, #5474, #5484, #5558, #5568, #5589, #5590, #5599, #5642, #5663, #5729, #5730, #5751, #5770, #5825, #5826 | condizione ridondante × 48 |
| RHS=PURPOSE, soglia 0 | #5793 `PURPOSE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=70, LOCATION<=3) [RHS<=0]` | #5124 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #5400 `PURPOSE <- (LANES<=1.2, LENGTH<=80, LOCATION<=0) [RHS<=0]` | #5125, #5126, #5256, #5263, #5330, #5531, #5552, #5562, #5687, #5747, #5791, #5837 | condizione ridondante × 12 |
| RHS=PURPOSE, soglia 0 | #5278 `PURPOSE <- (LANES<=0.9, LENGTH<=20, REL-L<=0, T-OR-D<=12, TYPE<=7) [RHS<=0]` | #5142, #5283, #5303, #5359, #5470, #5485, #5508, #5732, #5748, #5767, #5789, #5790 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=PURPOSE, soglia 0 | #5698 `PURPOSE <- (ERECTED<=0, LOCATION<=2, MATERIAL<=4, T-OR-D<=12, TYPE<=7) [RHS<=0]` | #5164, #5691, #5693, #5819 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #5349 `PURPOSE <- (LANES<=0.9, LENGTH<=120, LOCATION<=5, REL-L<=0, TYPE<=4) [RHS<=0]` | #5167, #5302, #5351, #5352, #5354, #5396, #5518, #5569, #5766 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=PURPOSE, soglia 0 | #5361 `PURPOSE <- (ID<=1, LENGTH<=40, LOCATION<=5, MATERIAL<=2) [RHS<=0]` | #5243, #5285, #5418, #5432, #5456, #5537, #5576, #5626, #5662, #5670, #5676, #5753, #5831, #5832 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5328 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #5261 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #5401 `PURPOSE <- (LANES<=0.9, LENGTH<=120, LOCATION<=0) [RHS<=0]` | #5313, #5379, #5520, #5596, #5733, #5785, #5787, #5794, #5838 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5355 `PURPOSE <- (LANES<=1.2, LENGTH<=40, LOCATION<=4, REL-L<=1, TYPE<=4) [RHS<=0]` | #5356, #5398 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5550 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #5469, #5510, #5511, #5551, #5708 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5509 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=2, MATERIAL<=2, SPAN<=12, T-OR-D<=12) [RHS<=0]` | #5765 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #5674 `PURPOSE <- (LANES<=0.9, LENGTH<=120, LOCATION<=4, SPAN<=5, TYPE<=4) [RHS<=0]` | #5582, #5754 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #5764 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=4, SPAN<=12, T-OR-D<=12, TYPE<=4) [RHS<=0]` | #5821 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 0 | #6006 `LENGTH <- (ERECTED<=12, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=12) [RHS<=0]` | #6039, #6073 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #6528 `LANES <- (ERECTED<=11, LENGTH<=80, LOCATION<=12, MATERIAL<=4, SPAN<=5) [RHS<=1]` | #6185, #6333, #6491, #6526 | condizione ridondante × 4 |
| RHS=LANES, soglia 1 | #6218 `LANES <- (CLEAR-G<=12, ERECTED<=9, LENGTH<=70, LOCATION<=6) [RHS<=1]` | #6355, #6406, #6426, #6427 | condizione ridondante × 4 |
| RHS=LANES, soglia 1 | #6220 `LANES <- (CLEAR-G<=12, ERECTED<=4, LENGTH<=70, LOCATION<=10) [RHS<=1]` | #6298, #6435, #6493, #6494 | condizione ridondante × 4 |
| RHS=LANES, soglia 1 | #6221 `LANES <- (CLEAR-G<=12, ERECTED<=5, LENGTH<=30, LOCATION<=12) [RHS<=1]` | #6492 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #7536 `LANES <- (CLEAR-G<=12, ERECTED<=1, LOCATION<=7, REL-L<=0, SPAN<=12, TYPE<=5) [RHS<=0]` | #6535, #6664, #6835, #7667 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #7659 `LANES <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=4, TYPE<=5) [RHS<=0]` | #6547, #6750, #6826, #6828, #6834, #6930, #6952, #7078, #7079, #7263, #7387, #7409, #7484, #7533, #7585, #7693, #7694, #7696, #7698, #7699, #7701 | condizione ridondante × 21 |
| RHS=LANES, soglia 0 | #7180 `LANES <- (CLEAR-G<=12, ERECTED<=9, LENGTH<=90, LOCATION<=6, TYPE<=5) [RHS<=0]` | #6560, #6570, #6597, #6598, #6609, #6669, #6712, #6970, #6971, #6972, #6973, #6975, #7064, #7166, #7167, #7168, #7169, #7181, #7182, #7183, #7235, #7236, #7237, #7238, #7239, #7243, #7244, #7245, #7288, #7299, #7314, #7315, #7344, #7373, #7438, #7439, #7440, #7441, #7487, #7602, #7703, #7705, #7706 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=LANES, soglia 0 | #7317 `LANES <- (CLEAR-G<=12, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #6582, #6614, #6639, #6640, #6903, #7114, #7418, #7462, #7577 | condizione ridondante × 9 |
| RHS=LANES, soglia 0 | #6613 `LANES <- (CLEAR-G<=12, ERECTED<=0, ID<=2, LOCATION<=12, REL-L<=0, T-OR-D<=12) [RHS<=0]` | #7232, #7262, #7408 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #7723 `LANES <- (ERECTED<=12, LENGTH<=80, LOCATION<=12, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #6653, #6759, #6760, #6842, #6902, #7040, #7042, #7076, #7308, #7411, #7412, #7598, #7719, #7722 | condizione ridondante × 14 |
| RHS=LANES, soglia 0 | #6714 `LANES <- (CLEAR-G<=12, ERECTED<=1, ID<=1, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #6734, #6992, #7161, #7162, #7246, #7338, #7406, #7443 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #7212 `LANES <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=12, REL-L<=0, TYPE<=5) [RHS<=0]` | #6732, #6791, #7695, #7697 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #6755 `LANES <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=30, LOCATION<=12) [RHS<=0]` | #6756, #6978, #7117 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #7205 `LANES <- (CLEAR-G<=12, ERECTED<=1, LOCATION<=12, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=0]` | #7702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8431 `CLEAR-G <- (ERECTED<=11, LENGTH<=0) [RHS<=0]` | #7733, #7806, #7819, #7834, #8007, #8029, #8136, #8245, #8270, #8337, #8382 | condizione ridondante × 11 |
| RHS=CLEAR-G, soglia 0 | #7734 `CLEAR-G <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #7758, #7770, #7992, #8271 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7751 `CLEAR-G <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=0]` | #7735, #7737, #7738, #7739, #7740, #7757, #7796, #7797, #7799, #7820, #7821, #7847, #7848, #7849, #7852, #7854, #7855, #7904, #7961, #7973, #7991, #7993, #7994, #8027, #8055, #8077, #8090, #8111, #8112, #8114, #8250, #8251, #8265, #8272, #8303, #8359, #8361, #8397, #8400 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #8096 `CLEAR-G <- (ERECTED<=12, LENGTH<=40, TYPE<=4) [RHS<=0]` | #7742, #7782, #7783, #7788, #7792, #7793, #7807, #7808, #7817, #7826, #7870, #7873, #7880, #7881, #7900, #7901, #7902, #7903, #7922, #7927, #7934, #7935, #7937, #7977, #7979, #7997, #8005, #8051, #8058, #8059, #8081, #8082, #8106, #8122, #8146, #8167, #8168, #8169, #8171, #8195, #8196, #8197, #8203, #8204, #8213, #8214, #8231, #8232, #8233, #8248, #8249, #8277, #8278, #8279, #8281, #8284, #8285, #8286, #8287, #8295, #8297, #8315, #8316, #8321, #8356, #8422, #8426 | condizione ridondante × 67 |
| RHS=CLEAR-G, soglia 0 | #7761 `CLEAR-G <- (ERECTED<=12, LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #7768, #7924 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7846 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | #7798, #7863, #7864, #7865, #8028, #8048, #8049, #8056, #8057, #8162, #8166, #8174, #8175, #8226, #8227, #8349, #8351 | condizione ridondante × 17 |
| RHS=CLEAR-G, soglia 0 | #7906 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #7974, #8046, #8290 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #8291 `CLEAR-G <- (LENGTH<=50, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=1) [RHS<=0]` | #8239 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8605 `T-OR-D <- (LANES<=1.2, LENGTH<=10, LOCATION<=7, PURPOSE<=6) [RHS<=0]` | #8433, #8511, #8529, #8709, #8970 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #8451 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #8435, #8559, #8655, #8689, #8842, #9060 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8712 `T-OR-D <- (ERECTED<=3, LANES<=1.2, LOCATION<=3, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8436, #8438, #8442, #8456, #8586, #8616, #8666, #8792, #8993, #9076 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8534 `T-OR-D <- (ERECTED<=5, LENGTH<=120, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #8437, #8439, #8506, #8518, #8568, #8699, #8737, #8808, #8844, #8968, #9055 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8440 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=11, SPAN<=5) [RHS<=0]` | #8661, #8700, #8717, #8735, #8866, #8978, #9089 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8441 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #9086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8445 `T-OR-D <- (CLEAR-G<=12, ERECTED<=4, LANES<=1.2, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #8443, #8446, #8750, #8751, #8752, #8753, #8834, #8957, #8958 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8448 `T-OR-D <- (LANES<=1.2, LENGTH<=20, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=0]` | #8758, #8986, #9045 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8457 `T-OR-D <- (LANES<=1.2, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #8449, #8956, #9014 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #8524 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #8450, #8677 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8452 `T-OR-D <- (LENGTH<=0, LOCATION<=12, TYPE<=5) [RHS<=0]` | #8453, #8690, #9061 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8959 `T-OR-D <- (ERECTED<=3, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #8454, #8469, #8470, #8472, #8473, #8491, #8539, #8595, #8658, #8734, #8845, #9068 | condizione ridondante × 12 |
| RHS=T-OR-D, soglia 0 | #8455 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=9, PURPOSE<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #8478, #8684, #8814, #8846, #8894 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #9081 `T-OR-D <- (ID<=1, LENGTH<=10, LOCATION<=7) [RHS<=0]` | #8458, #8609, #8626, #8663, #8776, #9071 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #8577 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=7, TYPE<=5) [RHS<=0]` | #8462, #8569, #8671, #8805, #8881, #8939, #8951, #8953, #9096 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8463 `T-OR-D <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=120, LOCATION<=8, TYPE<=6) [RHS<=0]` | #8464, #8727 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8465 `T-OR-D <- (CLEAR-G<=12, ERECTED<=9, LENGTH<=100, LOCATION<=12, TYPE<=6) [RHS<=0]` | #8773, #8774, #9029 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8466 `T-OR-D <- (CLEAR-G<=12, ERECTED<=11, LENGTH<=70, LOCATION<=12, TYPE<=6) [RHS<=0]` | #8633, #8634, #8764 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8906 `T-OR-D <- (ID<=1, LENGTH<=30, SPAN<=5) [RHS<=0]` | #8468, #8654 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8542 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=6, SPAN<=12) [RHS<=0]` | #8471, #8500, #8520, #8521, #8526, #8558, #8618, #8619, #8645, #8660, #8703, #8711, #8714, #8786, #8787, #8788, #8794, #8836, #8864, #8912, #8924, #8961, #9012, #9037, #9039, #9046, #9047, #9069, #9102, #9103 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=T-OR-D, soglia 0 | #8476 `T-OR-D <- (ERECTED<=3, LANES<=1.2, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #8490, #8667, #8822, #8848, #8884, #9067 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8477 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=10, PURPOSE<=6, RIVER<=12, SPAN<=12, TYPE<=4) [RHS<=0]` | #8497, #8596, #8964, #9040 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8768 `T-OR-D <- (LANES<=1.2, LENGTH<=120, RIVER<=1, TYPE<=5) [RHS<=0]` | #8483, #8486, #8501, #8503, #8548, #8583, #8584, #8749, #8943, #8945, #8946, #9100 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8770 `T-OR-D <- (LANES<=1.2, LENGTH<=50, RIVER<=11, TYPE<=5) [RHS<=0]` | #8484, #8502, #8585, #8944, #9101 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8485 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=120, RIVER<=12, TYPE<=4) [RHS<=0]` | #8570, #8777 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8918 `T-OR-D <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, TYPE<=4) [RHS<=0]` | #8487, #8767 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8771 `T-OR-D <- (LANES<=1.2, LENGTH<=10, RIVER<=12, TYPE<=5) [RHS<=0]` | #8488 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8782 `T-OR-D <- (ERECTED<=3, LENGTH<=120, TYPE<=5) [RHS<=0]` | #8489, #8517, #8533, #8556, #8580, #8707, #8843, #8896, #9020, #9066 | condizione ridondante × 10 |
| RHS=T-OR-D, soglia 0 | #8780 `T-OR-D <- (ERECTED<=1, LENGTH<=120, TYPE<=6) [RHS<=0]` | #8492, #8698, #8802, #8858 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8494 `T-OR-D <- (CLEAR-G<=12, LENGTH<=40, LOCATION<=11, TYPE<=5) [RHS<=0]` | #8594, #9043 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8495 `T-OR-D <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=12, TYPE<=5) [RHS<=0]` | #8644, #8790, #8990 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8496 `T-OR-D <- (ID<=2, LENGTH<=30, SPAN<=5, TYPE<=4) [RHS<=0]` | #9028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8498 `T-OR-D <- (ERECTED<=3, LOCATION<=4, PURPOSE<=6, REL-L<=1, RIVER<=12) [RHS<=0]` | #8557, #8561, #8588, #8591, #8621, #8622, #8624, #8688, #8691, #8791, #8888, #8892, #8893, #8983, #9057 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #8505 `T-OR-D <- (ID<=1, LENGTH<=30, REL-L<=1) [RHS<=0]` | #8785, #9011 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8578 `T-OR-D <- (ERECTED<=12, LENGTH<=70, LOCATION<=11, TYPE<=5) [RHS<=0]` | #8507, #8519, #8603, #8722, #8804, #8833, #8882, #8936, #8937, #8942, #8950, #8952, #9035, #9095, #9098 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8740 `T-OR-D <- (CLEAR-G<=12, ID<=1, LENGTH<=10) [RHS<=0]` | #8508, #8572, #8835 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8513 `T-OR-D <- (CLEAR-G<=12, LENGTH<=40, LOCATION<=5, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #8869 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8554 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=4, REL-L<=1) [RHS<=0]` | #8515, #8516, #8528, #8883, #8965 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #9053 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=50, SPAN<=5) [RHS<=0]` | #8522, #8719, #8747 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8739 `T-OR-D <- (LANES<=1.2, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #8523, #8694, #8827 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8530 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, RIVER<=11) [RHS<=0]` | #8540, #8599, #8600 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8931 `T-OR-D <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #8532 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8746 `T-OR-D <- (ERECTED<=11, LANES<=1.2, LOCATION<=0) [RHS<=0]` | #8537, #8555, #8907, #9007 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8538 `T-OR-D <- (LENGTH<=10, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #8685, #8854, #9041 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8545 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #8547, #8563, #8564, #8623, #8659, #8686, #8831, #9013 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8546 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=12, SPAN<=3, TYPE<=4) [RHS<=0]` | #8868, #8930 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #9009 `T-OR-D <- (ERECTED<=7, LENGTH<=70, REL-L<=0) [RHS<=0]` | #8549, #8670, #8672, #9010 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8820 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=2, SPAN<=5) [RHS<=0]` | #8551, #8757, #8915 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8960 `T-OR-D <- (ERECTED<=3, LOCATION<=7, SPAN<=5, TYPE<=4) [RHS<=0]` | #8560, #8589, #8590, #8665, #8692, #8693, #8812, #8813, #8865, #8948, #8984 | condizione ridondante × 11 |
| RHS=T-OR-D, soglia 0 | #8562 `T-OR-D <- (LENGTH<=40, LOCATION<=7, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #8625, #8704, #8828, #8847 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8579 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=4, TYPE<=6) [RHS<=0]` | #8573, #8678, #8880, #8999 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8574 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=10, TYPE<=5) [RHS<=0]` | #8652, #8695, #8874, #9052 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8575 `T-OR-D <- (ERECTED<=9, LENGTH<=120, LOCATION<=12, TYPE<=5) [RHS<=0]` | #8587, #8795, #8926, #9024, #9080 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8878 `T-OR-D <- (ID<=1, LENGTH<=40, REL-L<=0, RIVER<=12) [RHS<=0]` | #8592 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8741 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=12, REL-L<=1) [RHS<=0]` | #8593, #8839, #8989 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8602 `T-OR-D <- (ERECTED<=9, LANES<=1.2, LENGTH<=120, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #9094 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9087 `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #8608, #8765, #8867, #9077 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #8610 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=40, RIVER<=12) [RHS<=0]` | #8702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8940 `T-OR-D <- (ERECTED<=9, LENGTH<=120, RIVER<=11, TYPE<=5) [RHS<=0]` | #8612, #8613, #8775, #8826, #8862, #8873, #8902, #8905, #8927, #9073, #9075, #9092, #9093, #9097 | condizione ridondante × 14 |
| RHS=T-OR-D, soglia 0 | #8617 `T-OR-D <- (ERECTED<=0, ID<=1, SPAN<=12, TYPE<=4) [RHS<=0]` | #8803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8620 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=3, PURPOSE<=5, REL-L<=1) [RHS<=0]` | #8683, #8713, #8861, #8891, #8994, #9032 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8992 `T-OR-D <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=120, REL-L<=1) [RHS<=0]` | #8627 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8635 `T-OR-D <- (ID<=2, LENGTH<=20, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #8636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8637 `T-OR-D <- (LANES<=1.2, LOCATION<=0, REL-L<=1, SPAN<=12) [RHS<=0]` | #8815, #8853 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8638 `T-OR-D <- (LENGTH<=10, LOCATION<=12, MATERIAL<=4, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #8736 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8641 `T-OR-D <- (ERECTED<=12, LANES<=1.2, LENGTH<=120, REL-L<=0) [RHS<=0]` | #8682, #8967 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8642 `T-OR-D <- (ERECTED<=12, LANES<=1.2, LENGTH<=40, REL-L<=1) [RHS<=0]` | #8673, #8981 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8643 `T-OR-D <- (ERECTED<=9, LANES<=1.2, LENGTH<=120, REL-L<=1) [RHS<=0]` | #8966 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8919 `T-OR-D <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=10, TYPE<=5) [RHS<=0]` | #8650, #8651 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8656 `T-OR-D <- (ID<=2, LENGTH<=40, PURPOSE<=6, RIVER<=12, TYPE<=4) [RHS<=0]` | #8800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8929 `T-OR-D <- (LANES<=1.2, LENGTH<=70, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=0]` | #8679 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8871 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=8, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #8680, #8720, #8949 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8872 `T-OR-D <- (ERECTED<=7, LENGTH<=120, LOCATION<=12, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #8681, #8742, #8743, #8875, #8904, #8925, #9072, #9074 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8798 `T-OR-D <- (ERECTED<=6, ID<=1, LANES<=1.2, LOCATION<=12, SPAN<=5, TYPE<=4) [RHS<=0]` | #8687, #8799, #8823, #8824, #9003, #9004 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8701 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=50, REL-L<=0) [RHS<=0]` | #8778 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8706 `T-OR-D <- (LANES<=1.2, LENGTH<=10, LOCATION<=4) [RHS<=0]` | #9059 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8754 `T-OR-D <- (LANES<=1.2, LENGTH<=10, PURPOSE<=6, RIVER<=12) [RHS<=0]` | #8710, #8859, #8916, #8932 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #8769 `T-OR-D <- (LANES<=1.2, LENGTH<=50, RIVER<=12, TYPE<=4) [RHS<=0]` | #8721, #8806, #8890, #8921 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #8852 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=7, TYPE<=5) [RHS<=0]` | #8723, #9088 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8724 `T-OR-D <- (LENGTH<=10, LOCATION<=4, SPAN<=5) [RHS<=0]` | #8756 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8731 `T-OR-D <- (LENGTH<=40, LOCATION<=12, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=0]` | #8954, #9054 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8732 `T-OR-D <- (ERECTED<=7, LENGTH<=120, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #8870 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8987 `T-OR-D <- (CLEAR-G<=12, ID<=1, LENGTH<=30, TYPE<=5) [RHS<=0]` | #8748 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8762 `T-OR-D <- (CLEAR-G<=12, ERECTED<=12, ID<=1, LENGTH<=120, LOCATION<=8) [RHS<=0]` | #8763, #9005 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8797 `T-OR-D <- (ERECTED<=2, ID<=1, LANES<=1.2, LOCATION<=12, SPAN<=12, TYPE<=4) [RHS<=0]` | #8793, #8825 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8816 `T-OR-D <- (ERECTED<=12, ID<=1, LENGTH<=100, RIVER<=12, SPAN<=5) [RHS<=0]` | #8877 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8857 `T-OR-D <- (ERECTED<=12, LANES<=1.2, LENGTH<=70, TYPE<=4) [RHS<=0]` | #8832, #9000, #9051 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8850 `T-OR-D <- (ERECTED<=5, ID<=1, LENGTH<=120, LOCATION<=12) [RHS<=0]` | #8837, #9016 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8838 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=9, REL-L<=0, TYPE<=4) [RHS<=0]` | #8895 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9083 `T-OR-D <- (CLEAR-G<=12, LENGTH<=20, TYPE<=4) [RHS<=0]` | #8840, #8988, #8991, #9044, #9062 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #8860 `T-OR-D <- (LANES<=1.2, LENGTH<=50, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #9078 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8863 `T-OR-D <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LOCATION<=4, REL-L<=1, SPAN<=5) [RHS<=0]` | #8934, #8935, #9002 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8879 `T-OR-D <- (ID<=1, LENGTH<=40, REL-L<=1, RIVER<=11) [RHS<=0]` | #8955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8889 `T-OR-D <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, REL-L<=1, TYPE<=5) [RHS<=0]` | #8914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8899 `T-OR-D <- (ERECTED<=1, LANES<=1.2, SPAN<=5, TYPE<=4) [RHS<=0]` | #8923, #9027 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8909 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=4, REL-L<=1) [RHS<=0]` | #9058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8917 `T-OR-D <- (CLEAR-G<=12, LENGTH<=40, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #9017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8922 `T-OR-D <- (CLEAR-G<=12, ERECTED<=4, LENGTH<=120, REL-L<=1) [RHS<=0]` | #9070 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9031 `T-OR-D <- (ERECTED<=3, ID<=1, LOCATION<=12, PURPOSE<=6, REL-L<=0, RIVER<=12, TYPE<=4) [RHS<=0]` | #8973, #9033, #9050 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #9099 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=7, TYPE<=4) [RHS<=0]` | #8979, #9001 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #9082 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=4) [RHS<=0]` | #9079 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #9107 `MATERIAL <- (T-OR-D<=12) [RHS<=5]` | #9108, #9111 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9393 `MATERIAL <- (ID<=1, LENGTH<=120, LOCATION<=2, REL-L<=12, TYPE<=7) [RHS<=3]` | #9124, #9125, #9158, #9225, #9374 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #9132 `MATERIAL <- (CLEAR-G<=12, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #9364, #9507 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9134 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=8) [RHS<=3]` | #9218 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9145 `MATERIAL <- (ERECTED<=12, LENGTH<=120, LOCATION<=7, PURPOSE<=6, REL-L<=12) [RHS<=3]` | #9136, #9160, #9472 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9137 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #9174 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9271 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=40, REL-L<=0) [RHS<=3]` | #9139, #9140, #9148, #9164, #9167, #9168, #9169, #9176, #9229, #9253, #9298, #9310, #9316, #9351, #9356, #9373, #9376, #9389, #9414, #9415, #9431, #9438, #9443, #9444, #9461, #9462, #9473, #9484, #9528, #9531, #9532 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 3 | #9141 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=8, PURPOSE<=6, REL-L<=12) [RHS<=3]` | #9511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9142 `MATERIAL <- (LENGTH<=20, RIVER<=11, SPAN<=3, T-OR-D<=12, TYPE<=7) [RHS<=3]` | #9481 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9304 `MATERIAL <- (ERECTED<=12, LANES<=0.9, LENGTH<=120, LOCATION<=12) [RHS<=3]` | #9143, #9382, #9405 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9330 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=3]` | #9150, #9171, #9372, #9383 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #9322 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=110, LOCATION<=10) [RHS<=3]` | #9154 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9180 `MATERIAL <- (ERECTED<=12, LENGTH<=120, LOCATION<=7, REL-L<=0) [RHS<=3]` | #9165, #9269, #9309, #9320, #9392, #9435, #9478 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 3 | #9181 `MATERIAL <- (ERECTED<=12, LENGTH<=80, LOCATION<=5, REL-L<=12) [RHS<=3]` | #9183, #9263, #9341, #9385, #9391, #9458 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9201 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #9492, #9493 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9245 `MATERIAL <- (ID<=1, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=5) [RHS<=3]` | #9210, #9300, #9365, #9366, #9508 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9406 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, PURPOSE<=6, RIVER<=11, SPAN<=3) [RHS<=3]` | #9219, #9220, #9407 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #9228 `MATERIAL <- (CLEAR-G<=12, LENGTH<=30, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #9336 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9231 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=12, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=3]` | #9237 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9239 `MATERIAL <- (LANES<=1.2, LENGTH<=120, LOCATION<=11, REL-L<=0, TYPE<=7) [RHS<=3]` | #9240, #9268, #9306, #9371, #9375, #9377, #9412, #9430, #9433, #9445 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #9254 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, REL-L<=12, SPAN<=3, T-OR-D<=12) [RHS<=3]` | #9442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9259 `MATERIAL <- (ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0) [RHS<=3]` | #9339, #9494, #9509 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9274 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=2, PURPOSE<=6, RIVER<=11, TYPE<=5) [RHS<=3]` | #9441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9275 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, LOCATION<=12, PURPOSE<=6, RIVER<=11, TYPE<=6) [RHS<=3]` | #9423, #9425 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #9411 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, LOCATION<=12, REL-L<=0, SPAN<=5) [RHS<=3]` | #9276 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9279 `MATERIAL <- (ERECTED<=12, LOCATION<=1, PURPOSE<=6, TYPE<=12) [RHS<=3]` | #9338, #9514 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9281 `MATERIAL <- (ERECTED<=12, LENGTH<=30, PURPOSE<=6) [RHS<=3]` | #9403, #9513 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9289 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=110, REL-L<=0, SPAN<=5) [RHS<=3]` | #9398 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9297 `MATERIAL <- (ID<=1, LENGTH<=120, LOCATION<=7, REL-L<=0) [RHS<=3]` | #9437, #9446, #9504 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9314 `MATERIAL <- (LENGTH<=20, LOCATION<=12, REL-L<=0) [RHS<=3]` | #9363 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9345 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, RIVER<=1, TYPE<=7) [RHS<=3]` | #9346, #9384 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9421 `MATERIAL <- (LANES<=1.2, LENGTH<=120, REL-L<=0, RIVER<=11, TYPE<=7) [RHS<=3]` | #9367, #9368, #9369, #9370 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #9404 `MATERIAL <- (ERECTED<=12, LANES<=0.9, LENGTH<=120) [RHS<=3]` | #9491 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9518 `MATERIAL <- (LENGTH<=110, LOCATION<=7, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=3]` | #9495, #9519 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9563 `MATERIAL <- (CLEAR-G<=12, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #9564, #10270 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9775 `MATERIAL <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=80, REL-L<=1, SPAN<=5) [RHS<=0]` | #9565, #9588, #9589, #9611, #9637, #9648, #9657, #9678, #9776, #9777, #9779, #9787, #9819, #9859, #9902, #9964, #10017, #10061, #10115, #10117, #10167, #10179 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=MATERIAL, soglia 0 | #9612 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #9567, #9621, #9854, #9985, #10150 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #9788 `MATERIAL <- (LANES<=1.2, LENGTH<=90, LOCATION<=12, REL-L<=0, TYPE<=5) [RHS<=0]` | #9575, #9576, #9790, #9801, #9858, #9860, #9878, #10046, #10047, #10048, #10129, #10130, #10192, #10193, #10200, #10210, #10211 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=MATERIAL, soglia 0 | #9875 `MATERIAL <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=0]` | #9580, #9643, #9770, #10038, #10244, #10272 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #9653 `MATERIAL <- (ERECTED<=12, LOCATION<=2, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #9581, #9582, #9634, #9655, #9903, #9904, #10027, #10269 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9584 `MATERIAL <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=0]` | #9585, #9640, #9664, #9830, #9946, #10185, #10209 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #10267 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #9590, #9625, #9649, #9723, #9753, #9755, #9756, #9757, #9764, #9765, #9879, #9880, #9882, #9949, #9982, #10008, #10133, #10166, #10281, #10282, #10283, #10284, #10285 | condizione ridondante × 23 |
| RHS=MATERIAL, soglia 0 | #9593 `MATERIAL <- (ERECTED<=12, LENGTH<=120, LOCATION<=3, PURPOSE<=7, REL-L<=12) [RHS<=0]` | #9626 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9599 `MATERIAL <- (ERECTED<=11, LENGTH<=120, LOCATION<=6, PURPOSE<=7, REL-L<=1) [RHS<=0]` | #9601, #9602, #9899, #10006, #10094, #10095, #10148 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9856 `MATERIAL <- (LENGTH<=70, PURPOSE<=6, REL-L<=0, RIVER<=11, T-OR-D<=12) [RHS<=0]` | #9614, #10049, #10086, #10087, #10088, #10131 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #9704 `MATERIAL <- (ERECTED<=12, LENGTH<=120, LOCATION<=2, TYPE<=5) [RHS<=0]` | #9629, #9672, #9716, #9855, #9907, #9931, #10035, #10037, #10077, #10089, #10226, #10228, #10233, #10250, #10308 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9699 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #9633, #9654, #9698, #9700, #9785, #9988, #10001, #10018, #10026, #10206, #10222, #10307 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9724 `MATERIAL <- (LENGTH<=40, LOCATION<=12, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #9636, #9725, #10045, #10052, #10053, #10144, #10219, #10220, #10221, #10264 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9639 `MATERIAL <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=5) [RHS<=0]` | #9641, #10186 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9651 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #10247, #10248 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #10182 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #9652, #9873 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9706 `MATERIAL <- (ERECTED<=12, LENGTH<=120, LOCATION<=6, TYPE<=5) [RHS<=0]` | #9857, #10138, #10252 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #10043 `MATERIAL <- (ERECTED<=12, LANES<=1.2, LENGTH<=120, TYPE<=3) [RHS<=0]` | #9713, #9789, #10163, #10303 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9718 `MATERIAL <- (ERECTED<=12, LANES<=1.2, LENGTH<=120, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #10300 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10040 `MATERIAL <- (ERECTED<=12, LANES<=0.9, LENGTH<=120, TYPE<=5) [RHS<=0]` | #9719 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9728 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=12, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #9781, #10074 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9778 `MATERIAL <- (CLEAR-G<=12, LENGTH<=80, LOCATION<=7, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #9782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9820 `MATERIAL <- (CLEAR-G<=12, LENGTH<=80, PURPOSE<=7, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=0]` | #9823 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9821 `MATERIAL <- (CLEAR-G<=12, LENGTH<=80, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=0]` | #9822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10154 `MATERIAL <- (LANES<=1.2, LENGTH<=80, LOCATION<=12, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #9941, #9969, #10025, #10084, #10116, #10178, #10229, #10262, #10293 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #10009 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, REL-L<=12, TYPE<=5) [RHS<=0]` | #10013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10157 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=80, PURPOSE<=7, REL-L<=0, SPAN<=5) [RHS<=0]` | #10159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10198 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #10246 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10458 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #10314, #10317, #10320, #10322, #10328, #10333, #10336, #10341, #10343, #10345, #10346, #10347, #10352, #10360, #10361, #10367, #10368, #10369, #10370, #10371, #10372, #10374, #10376, #10377, #10378, #10384, #10389, #10393, #10395, #10398, #10400, #10401, #10403, #10406, #10407, #10408, #10409, #10411, #10413, #10414, #10415, #10416, #10417, #10418, #10438, #10439, #10440, #10442, #10449, #10454, #10461, #10462, #10463, #10470, #10473, #10474, #10475, #10476, #10477, #10479, #10486, #10490, #10491, #10492, #10493, #10494, #10506, #10518, #10521 | condizione ridondante × 69 |
| RHS=SPAN, soglia 6 | #10323 `SPAN <- (ERECTED<=0, LANES<=1.2, LOCATION<=12) [RHS<=6]` | #10315, #10318, #10321, #10331, #10338, #10339, #10397, #10481, #10502, #10512 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=SPAN, soglia 6 | #10385 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #10319, #10340, #10427, #10428 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #10326 `SPAN <- (ID<=1, LENGTH<=50, PURPOSE<=6) [RHS<=6]` | #10337, #10456 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #10498 `SPAN <- (LANES<=1.2, LENGTH<=120) [RHS<=6]` | #10327, #10444, #10482 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #10443 `SPAN <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=12) [RHS<=6]` | #10332, #10342, #10382, #10383, #10392, #10422, #10423, #10424, #10432, #10433, #10434, #10435, #10436, #10448, #10452, #10465, #10483, #10503 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10365 `SPAN <- (ERECTED<=0, RIVER<=11) [RHS<=6]` | #10335, #10354, #10359, #10457, #10515, #10522, #10523 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #10349 `SPAN <- (ERECTED<=9, LENGTH<=90, TYPE<=5) [RHS<=6]` | #10350, #10388, #10514 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #10468 `SPAN <- (ID<=1, LENGTH<=90, TYPE<=5) [RHS<=6]` | #10351, #10363, #10364, #10373, #10394, #10420, #10421, #10471, #10484, #10509, #10510, #10511, #10513 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #10355 `SPAN <- (ERECTED<=12, ID<=1, LENGTH<=90) [RHS<=6]` | #10358 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10524 `SPAN <- (ERECTED<=9, LENGTH<=80) [RHS<=6]` | #10356, #10455, #10516 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #10390 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=12) [RHS<=6]` | #10504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10404 `SPAN <- (ERECTED<=4, LANES<=1.2, LOCATION<=2, T-OR-D<=12) [RHS<=6]` | #10396, #10399, #10419, #10446, #10447, #10450, #10460, #10469, #10472, #10480, #10485, #10495, #10526 | condizione ridondante × 13 |
| RHS=SPAN, soglia 6 | #10412 `SPAN <- (LOCATION<=0, MATERIAL<=4, PURPOSE<=7, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #10453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10496 `SPAN <- (ID<=1, LENGTH<=90, LOCATION<=12, T-OR-D<=12) [RHS<=6]` | #10466, #10501 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 4 | #10535 `SPAN <- (ERECTED<=0, LENGTH<=120) [RHS<=4]` | #10527, #10528, #10533, #10534 | condizione ridondante × 4 |
| RHS=SPAN, soglia 4 | #10530 `SPAN <- (ERECTED<=1, ID<=1, LENGTH<=70) [RHS<=4]` | #10529, #10531, #10532 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10536 `SPAN <- (ERECTED<=12, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=12) [RHS<=0]` | #10601, #10639, #10768 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #10568 `SPAN <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=0]` | #10539, #10540, #10541, #10543, #10544, #10545, #10546, #10547, #10550, #10552, #10555, #10560, #10565, #10570, #10571, #10572, #10577, #10578, #10581, #10582, #10583, #10588, #10589, #10590, #10594, #10595, #10596, #10602, #10603, #10606, #10611, #10618, #10622, #10624, #10631, #10632, #10633, #10637, #10640, #10641, #10642, #10643, #10646, #10655, #10656, #10657, #10663, #10666, #10667, #10672, #10673, #10680, #10685, #10687, #10690, #10701, #10702, #10704, #10705, #10713, #10717, #10719, #10726, #10730, #10735, #10739, #10744, #10750, #10756, #10757, #10758, #10761, #10769, #10770, #10771, #10772, #10781, #10789, #10796, #10798, #10799, #10800, #10801, #10802, #10803, #10804, #10805, #10806, #10807, #10815, #10824, #10829, #10830, #10831, #10833, #10834, #10836, #10838, #10839, #10840, #10841, #10842, #10845, #10846, #10847, #10855, #10857, #10867, #10871, #10872, #10873, #10876, #10877, #10878, #10879, #10880, #10882, #10885, #10901, #10903, #10905, #10911, #10912, #10916, #10926, #10929, #10930, #10936, #10937, #10939, #10944 | condizione ridondante × 125; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=SPAN, soglia 0 | #10561 `SPAN <- (ERECTED<=0, LENGTH<=120, RIVER<=11) [RHS<=0]` | #10556, #10557, #10579, #10592, #10597, #10625, #10626, #10654, #10659, #10660, #10669, #10679, #10694, #10734, #10773, #10816, #10825, #10826, #10851, #10852, #10896, #10907, #10917, #10931 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=SPAN, soglia 0 | #10850 `SPAN <- (ERECTED<=2, LANES<=1.2, LENGTH<=80) [RHS<=0]` | #10558, #10608, #10675, #10693, #10766, #10774, #10775, #10827, #10865, #10895, #10923 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10736 `SPAN <- (ERECTED<=0, LANES<=0.9, LOCATION<=2) [RHS<=0]` | #10676, #10697, #10703, #10714, #10729, #10731, #10749, #10783, #10819, #10902, #10904, #10924, #10938, #10940 | condizione ridondante × 14 |
| RHS=REL-L, soglia 2 | #10946 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #11137, #11148 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #10950 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10963 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #10965, #11113 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10966 `REL-L <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=70, RIVER<=11) [RHS<=2]` | #11077, #11103 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11066 `REL-L <- (LENGTH<=30, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #10972, #10995, #10996, #11104, #11117 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11031 `REL-L <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #10997, #11085, #11114, #11159, #11197, #11216, #11235 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11038 `REL-L <- (CLEAR-G<=12, LENGTH<=70, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #11201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11041 `REL-L <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #11042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11127 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=110, LOCATION<=12) [RHS<=2]` | #11065, #11202, #11230 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11130 `REL-L <- (CLEAR-G<=12, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #11067, #11131, #11172, #11236 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11093 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=120, RIVER<=11, SPAN<=5) [RHS<=2]` | #11150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11109 `REL-L <- (CLEAR-G<=12, LANES<=1.2, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11129 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=12) [RHS<=2]` | #11112 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11143 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, RIVER<=11) [RHS<=2]` | #11226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11512 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, SPAN<=5) [RHS<=1]` | #11247, #11405, #11608 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #11312 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #11313, #11314, #11330, #11331, #11439, #11440, #11669 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #11813 `REL-L <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #11730, #11790, #11814, #11853, #11854, #11981, #11983, #11984, #12281, #12282, #12283, #12340, #12376, #12377, #12427, #12444, #12445, #12537 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 8 | #12559 `TYPE <- (T-OR-D<=12) [RHS<=8]` | #12562, #12575 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #12565 `TYPE <- (ID<=2, LOCATION<=2, REL-L<=0) [RHS<=8]` | #12569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12646 `TYPE <- (LOCATION<=0, REL-L<=0, SPAN<=5, T-OR-D<=12) [RHS<=7]` | #12577, #12608, #12700, #12942 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12679 `TYPE <- (LANES<=1.2, LOCATION<=0, MATERIAL<=4, SPAN<=12) [RHS<=7]` | #12832, #12879, #13004 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #13509 `TYPE <- (ID<=1, LOCATION<=0, SPAN<=12) [RHS<=6]` | #13176, #13224, #13275, #13302, #13375, #13376, #13419 | condizione ridondante × 7 |
| RHS=TYPE, soglia 6 | #13256 `TYPE <- (ID<=2, LANES<=1.2, LOCATION<=0, REL-L<=0, SPAN<=12) [RHS<=6]` | #13301, #13346, #13441, #13644 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 4838 | `PURPOSE <- (RIVER<=12) [RHS<=8]` | 389 |
| 4845 | `PURPOSE <- (CLEAR-G<=12) [RHS<=8]` | 500 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 74.80%; il minimo è 74.80%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 14711 a 12955 regole riduce il termine quadratico di circa **1.3 volte** ((14711/12955)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 12457 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_28_4/soglia_12/rfd_potate_bridges_28_4_soglia_12.csv`
