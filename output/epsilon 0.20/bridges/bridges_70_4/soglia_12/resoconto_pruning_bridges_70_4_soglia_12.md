# Potatura semantica delle RFD — bridges_70_4, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_bridges.csv`
- Dataset: `bridges_70_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 14711 |
| RFD dopo il pruning | 11167 |
| RFD rimosse | 3544 |
| Riduzione | 24.1% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 11167 |
| Cluster con più di una RFD | 611 |
| Cluster da una sola RFD | 10556 |
| RFD con donor set vuoto (non fuse) | 10307 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.74x |

## Lettura del risultato

La riduzione è 24.1% (3544 regole su 14711). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 611 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 5 regole; rappresentante scelta: #5014 `PURPOSE <- (ERECTED<=6, LOCATION<=12, SPAN<=3) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4859 | `PURPOSE <- (CLEAR-G<=12, ERECTED<=6, LOCATION<=12, SPAN<=5) [RHS<=7]` | 4 | 15 | 0.1333 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 5012 | `PURPOSE <- (ERECTED<=6, LOCATION<=9, SPAN<=5) [RHS<=7]` | 3 | 13 | 0.5429 | 0.1333 | sbilanciata (somma distanze 0.5429 contro 0.1333) |
| 5014 | `PURPOSE <- (ERECTED<=6, LOCATION<=12, SPAN<=3) [RHS<=7]` | 3 | 15 | 0.1333 | 0.0000 | **rappresentante** |

La regola #4859 ha 4 attributi LHS contro 3 di #5014, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=CLEAR-G, soglia RHS=0. Cluster di 31 regole; rappresentante scelta: #7878 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 7878 | `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | 4 | 8 | 0.6111 | 0.0000 | **rappresentante** |
| 8089 | `CLEAR-G <- (LENGTH<=50, LOCATION<=12, REL-L<=0, TYPE<=5) [RHS<=0]` | 4 | 9 | 2.8889 | 0.1111 | sbilanciata (somma distanze 2.8889 contro 0.6111) |
| 8273 | `CLEAR-G <- (LENGTH<=50, LOCATION<=12, MATERIAL<=2, REL-L<=0) [RHS<=0]` | 4 | 6 | 3.1667 | 0.1667 | sbilanciata (somma distanze 3.1667 contro 0.6111) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #7878 ha la somma di distanze minima (0.6111). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #8273 (3.1667). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 12 | #2663 `LOCATION <- (ERECTED<=5, LANES<=1.2, RIVER<=1, SPAN<=5) [RHS<=12]` | #2509, #2781 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2599 `LOCATION <- (LANES<=1.2, LENGTH<=110, PURPOSE<=6, RIVER<=1, T-OR-D<=12) [RHS<=12]` | #2523, #2598, #2600, #2620, #2652, #2714, #2749 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #2709 `LOCATION <- (ERECTED<=7, LENGTH<=100, REL-L<=1, RIVER<=1) [RHS<=12]` | #2547, #2548, #2666, #2746 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2784 `LOCATION <- (ERECTED<=2, LANES<=1.2, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=12]` | #2551, #2780 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2665 `LOCATION <- (ERECTED<=6, LANES<=1.2, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #2555, #2710 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2556 `LOCATION <- (ERECTED<=2, LANES<=1.2, PURPOSE<=6, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=12]` | #2682, #2776 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2617 `LOCATION <- (ERECTED<=1, LANES<=1.2, RIVER<=1, TYPE<=4) [RHS<=12]` | #2664, #2707 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 11 | #2806 `LOCATION <- (ERECTED<=6, ID<=1, LANES<=1.2, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=11]` | #2797, #2807, #2839, #2840, #2874, #2896 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2805 `LOCATION <- (ERECTED<=1, ID<=1, LANES<=1.2, REL-L<=12, RIVER<=1) [RHS<=11]` | #2816, #2858, #2913 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2827 `LOCATION <- (ERECTED<=2, ID<=1, LANES<=1.2, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=11]` | #2869, #2907, #2914 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 11 | #2833 `LOCATION <- (ERECTED<=1, LANES<=1.2, REL-L<=1, RIVER<=1) [RHS<=11]` | #2893 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2836 `LOCATION <- (ERECTED<=4, LENGTH<=120, REL-L<=1, RIVER<=1) [RHS<=11]` | #2837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2849 `LOCATION <- (ERECTED<=5, LANES<=1.2, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=11]` | #2856, #2908 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #2850 `LOCATION <- (ERECTED<=6, LANES<=1.2, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=11]` | #2852, #2868, #2870 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 11 | #2910 `LOCATION <- (ERECTED<=7, LANES<=1.2, PURPOSE<=6, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=11]` | #2873, #2881, #2882, #2902, #2911 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2912 `LOCATION <- (ERECTED<=6, ID<=1, LANES<=1.2, RIVER<=1, SPAN<=5) [RHS<=11]` | #2915 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #2925 `LOCATION <- (CLEAR-G<=12, ERECTED<=4, MATERIAL<=4, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=10]` | #2968 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #2963 `LOCATION <- (CLEAR-G<=12, ERECTED<=5, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=10]` | #2938 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #2972 `LOCATION <- (ID<=2, LANES<=1.2, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=10]` | #2977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3106 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=110, REL-L<=0, RIVER<=1, T-OR-D<=12) [RHS<=7]` | #3160, #3238, #3432 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 7 | #3123 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #3129, #3134, #3175, #3291, #3319, #3344 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3152 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=110, RIVER<=1) [RHS<=7]` | #3127, #3262, #3421 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 6 | #3466 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=6]` | #3611 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #3755 `LOCATION <- (CLEAR-G<=12, ID<=2, LANES<=1.2, LENGTH<=110, REL-L<=0, RIVER<=1, SPAN<=5, T-OR-D<=12) [RHS<=6]` | #3805 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #3868 `LOCATION <- (ID<=1, LANES<=1.2, LENGTH<=110, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=6]` | #3890, #3891 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 4 | #4075 `LOCATION <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=4]` | #4158, #4231 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 8 | #4839 `PURPOSE <- (T-OR-D<=12) [RHS<=8]` | #4840, #4843, #4844, #4845, #4847, #4848 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 7 | #4850 `PURPOSE <- (ERECTED<=6, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=7]` | #4988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4869 `PURPOSE <- (ERECTED<=3, LENGTH<=80, RIVER<=11) [RHS<=7]` | #4851, #4929 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4897 `PURPOSE <- (LENGTH<=20, LOCATION<=12, MATERIAL<=2) [RHS<=7]` | #4852, #4862, #4934, #4947, #4956, #5007 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #4853 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #4888 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4863 `PURPOSE <- (ERECTED<=3, LENGTH<=120, SPAN<=5) [RHS<=7]` | #4856, #4885, #4906, #4907, #4997 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #4858 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, RIVER<=11, T-OR-D<=12) [RHS<=7]` | #4895, #4962 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #5014 `PURPOSE <- (ERECTED<=6, LOCATION<=12, SPAN<=3) [RHS<=7]` | #4859, #4945, #4964, #5012 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #5013 `PURPOSE <- (ERECTED<=4, LOCATION<=12, SPAN<=5) [RHS<=7]` | #4861, #4903, #4960, #4967, #4978, #4985 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #5032 `PURPOSE <- (ERECTED<=6, LENGTH<=0) [RHS<=7]` | #4864, #4891 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4865 `PURPOSE <- (ERECTED<=6, LENGTH<=120, SPAN<=3) [RHS<=7]` | #4887, #4930, #4944, #4986, #5002, #5022 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4866 `PURPOSE <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=7]` | #4867, #4892, #4898, #4899, #4904, #4949, #4950, #5009, #5011 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 7 | #4872 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #4875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4874 `PURPOSE <- (ERECTED<=4, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #4873, #4924, #5006 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #4877 `PURPOSE <- (ERECTED<=3, ID<=1, RIVER<=11, T-OR-D<=12) [RHS<=7]` | #4935 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5023 `PURPOSE <- (ERECTED<=4, RIVER<=11, SPAN<=5) [RHS<=7]` | #4878, #4879, #4911, #4922, #4953, #4963, #4998, #4999 | condizione ridondante × 8 |
| RHS=PURPOSE, soglia 7 | #4889 `PURPOSE <- (ERECTED<=3, ID<=1, LENGTH<=120) [RHS<=7]` | #4880, #4938, #4981, #5027 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4881 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #4890, #4943 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #5024 `PURPOSE <- (ERECTED<=6, RIVER<=11, SPAN<=3) [RHS<=7]` | #4893, #4909, #4961, #5010 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #4900 `PURPOSE <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=12, TYPE<=5) [RHS<=7]` | #4972, #4973, #4992 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #4976 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #4902 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #5018 `PURPOSE <- (ERECTED<=3, LENGTH<=80, LOCATION<=7) [RHS<=7]` | #4914 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4925 `PURPOSE <- (CLEAR-G<=12, ERECTED<=2, RIVER<=11) [RHS<=7]` | #4915, #4957 | sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #4991 `PURPOSE <- (ERECTED<=2, REL-L<=0, RIVER<=11) [RHS<=7]` | #4919 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4920 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #4942 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4921 `PURPOSE <- (ERECTED<=4, RIVER<=11, T-OR-D<=12, TYPE<=5) [RHS<=7]` | #4952, #5003 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4926 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, ID<=1, LOCATION<=9) [RHS<=7]` | #4941, #4994 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #4927 `PURPOSE <- (CLEAR-G<=12, ERECTED<=2, ID<=1, LOCATION<=12) [RHS<=7]` | #4940 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5031 `PURPOSE <- (ERECTED<=3, LENGTH<=10) [RHS<=7]` | #4936, #4971, #4974 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #4958 `PURPOSE <- (CLEAR-G<=12, ERECTED<=2, LOCATION<=12) [RHS<=7]` | #4975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4968 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #4969 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4979 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #5008 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4989 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=120) [RHS<=7]` | #5000 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4993 `PURPOSE <- (ERECTED<=6, ID<=1, LOCATION<=9, SPAN<=5) [RHS<=7]` | #4995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5029 `PURPOSE <- (ERECTED<=1, LENGTH<=120) [RHS<=7]` | #5001 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #5033 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #5048, #5049, #5053, #5054, #5055, #5068, #5069 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 6 | #5051 `PURPOSE <- (ERECTED<=2, LOCATION<=2, REL-L<=0, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #5034, #5035, #5036, #5037, #5038, #5039, #5040, #5042, #5043, #5044, #5045, #5046, #5047, #5050, #5052, #5058, #5059, #5060, #5062, #5063, #5064, #5065, #5066, #5067, #5070, #5071, #5072 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=PURPOSE, soglia 4 | #5073 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #5075, #5076, #5077, #5079, #5082, #5085, #5088, #5089, #5094, #5095, #5096, #5099 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #5074 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #5078, #5080, #5081, #5086, #5090, #5091, #5093, #5098, #5100, #5103 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5131 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=12, TYPE<=5) [RHS<=0]` | #5104, #5110, #5121, #5143, #5145, #5152, #5153, #5162, #5164, #5186, #5191, #5239, #5250, #5284, #5298, #5342, #5347, #5387, #5409, #5463, #5465, #5467, #5468, #5475, #5500, #5506, #5528, #5534, #5535, #5546, #5547, #5556, #5583, #5605, #5606, #5616, #5619, #5620, #5621, #5622, #5640, #5645, #5653, #5654, #5656, #5666, #5667, #5689, #5693, #5697, #5701, #5736, #5738, #5760, #5762, #5795, #5811, #5818, #5820, #5822, #5843 | condizione ridondante × 54; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=PURPOSE, soglia 0 | #5146 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #5105, #5106, #5107, #5108, #5111, #5118, #5119, #5120, #5122, #5123, #5127, #5128, #5129, #5148, #5149, #5150, #5151, #5163, #5169, #5171, #5172, #5173, #5174, #5175, #5180, #5181, #5182, #5183, #5192, #5200, #5201, #5209, #5210, #5211, #5212, #5213, #5214, #5222, #5223, #5224, #5225, #5226, #5227, #5232, #5242, #5251, #5252, #5253, #5254, #5255, #5266, #5268, #5282, #5290, #5292, #5293, #5295, #5296, #5317, #5318, #5320, #5321, #5322, #5323, #5324, #5325, #5340, #5345, #5346, #5370, #5372, #5373, #5405, #5407, #5411, #5412, #5415, #5416, #5443, #5444, #5445, #5446, #5449, #5450, #5451, #5461, #5462, #5464, #5476, #5481, #5482, #5483, #5501, #5502, #5503, #5504, #5505, #5507, #5512, #5513, #5514, #5515, #5516, #5517, #5529, #5536, #5544, #5555, #5565, #5566, #5578, #5581, #5584, #5585, #5586, #5587, #5588, #5600, #5601, #5604, #5607, #5608, #5610, #5611, #5612, #5613, #5614, #5615, #5623, #5641, #5646, #5647, #5648, #5649, #5655, #5657, #5658, #5659, #5660, #5661, #5699, #5700, #5714, #5715, #5716, #5721, #5722, #5734, #5735, #5763, #5797, #5798, #5805, #5806, #5807, #5808, #5809, #5810, #5817, #5842 | condizione ridondante × 159; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5281 `PURPOSE <- (ERECTED<=5, LOCATION<=5, MATERIAL<=4, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #5112, #5165, #5371, #5374, #5404, #5406, #5408, #5413, #5414, #5441, #5442, #5447, #5448, #5788 | condizione ridondante × 14 |
| RHS=PURPOSE, soglia 0 | #5113 `PURPOSE <- (ID<=1, LANES<=0.9, LENGTH<=120, LOCATION<=4) [RHS<=0]` | #5315, #5376, #5377, #5378, #5759, #5802, #5803 | condizione ridondante × 7 |
| RHS=PURPOSE, soglia 0 | #5550 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #5115, #5233, #5236, #5237, #5238, #5307, #5385, #5386, #5469, #5494, #5496, #5499, #5510, #5523, #5524, #5525, #5526, #5527, #5708, #5774, #5777, #5778, #5779 | condizione ridondante × 23 |
| RHS=PURPOSE, soglia 0 | #5793 `PURPOSE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=70, LOCATION<=3) [RHS<=0]` | #5124 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #5557 `PURPOSE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=0, RIVER<=11) [RHS<=0]` | #5125, #5142, #5470, #5518, #5532, #5569, #5767, #5791 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5130 `PURPOSE <- (LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=0]` | #5313, #5379, #5520, #5787 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5133 `PURPOSE <- (ERECTED<=0, LANES<=1.2, REL-L<=0, T-OR-D<=12) [RHS<=0]` | #5144, #5147, #5161, #5170, #5208, #5240, #5294, #5319, #5343, #5390, #5410, #5460, #5683, #5691, #5694, #5698, #5702, #5739, #5761, #5796, #5816, #5819, #5841 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #5135 `PURPOSE <- (ERECTED<=3, LENGTH<=20, RIVER<=11) [RHS<=0]` | #5199, #5247, #5248, #5393, #5394, #5395, #5399, #5435, #5438, #5440, #5474, #5558, #5589, #5590, #5591, #5634, #5642, #5751, #5755 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #5140 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=5, REL-L<=0, SPAN<=3) [RHS<=0]` | #5141, #5258, #5259, #5299, #5300, #5554, #5570, #5704 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5288 `PURPOSE <- (LANES<=0.9, LENGTH<=0, LOCATION<=12, REL-L<=1, SPAN<=5) [RHS<=0]` | #5289, #5531, #5766 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #5297 `PURPOSE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=10, RIVER<=11, TYPE<=5) [RHS<=0]` | #5314, #5711, #5712, #5713, #5723 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #5509 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=2, MATERIAL<=2, SPAN<=12, T-OR-D<=12) [RHS<=0]` | #5765 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #5551 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #5511, #5821 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #5684 `PURPOSE <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, REL-L<=1) [RHS<=0]` | #5597, #5785, #5792 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5834 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=3, TYPE<=7) [RHS<=0]` | #5670, #5676 | condizione ridondante × 2 |
| RHS=LENGTH, soglia 80 | #5875 `LENGTH <- (ERECTED<=0, LANES<=1.2, LOCATION<=2, PURPOSE<=6) [RHS<=80]` | #5852, #5853, #5854, #5855, #5856, #5857, #5858, #5859, #5860, #5863, #5865, #5868, #5869, #5870, #5872, #5873, #5877, #5879, #5881, #5882, #5884, #5885, #5890, #5891, #5892, #5894, #5895, #5896 | condizione ridondante × 28 |
| RHS=LENGTH, soglia 80 | #5862 `LENGTH <- (ERECTED<=0, ID<=1, LANES<=1.2, LOCATION<=4, MATERIAL<=4) [RHS<=80]` | #5866, #5867, #5871, #5874, #5876, #5878, #5880, #5883, #5888, #5889, #5893 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LENGTH, soglia 30 | #5914 `LENGTH <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=4, PURPOSE<=6, SPAN<=5) [RHS<=30]` | #5915 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 20 | #5923 `LENGTH <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=2, PURPOSE<=6, TYPE<=6) [RHS<=20]` | #5916, #5918, #5919, #5921, #5924, #5927, #5929, #5931, #5933, #5936, #5937, #5938, #5939, #5941, #5943, #5944, #5946, #5948, #5950, #5951, #5952, #5954, #5956, #5959, #5960, #5962, #5964, #5966, #5967, #5968, #5969, #5971, #5975, #5978, #5979, #5980, #5981, #5982, #5983, #5984, #5986, #5987, #5988, #5990, #5991, #5992, #5994, #5995, #5996, #5999, #6002 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 11 |
| RHS=LENGTH, soglia 20 | #5945 `LENGTH <- (CLEAR-G<=12, ERECTED<=2, LOCATION<=1, REL-L<=0, TYPE<=4) [RHS<=20]` | #5920, #5922, #5926, #5928, #5930, #5932, #5935, #5947, #5949, #5961, #5963, #5972, #5977, #5989, #5993, #5998, #6000, #6001, #6003 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LENGTH, soglia 20 | #5942 `LENGTH <- (CLEAR-G<=12, ERECTED<=1, LANES<=1.2, LOCATION<=1, REL-L<=0) [RHS<=20]` | #5953, #5955, #5965, #5997 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LENGTH, soglia 0 | #6036 `LENGTH <- (CLEAR-G<=12, ERECTED<=0, ID<=1, LOCATION<=4, PURPOSE<=6) [RHS<=0]` | #6005, #6014, #6026, #6046, #6051, #6056, #6057, #6067, #6096, #6097, #6098, #6099, #6101, #6104, #6118, #6120, #6121, #6122, #6123, #6130, #6139, #6151, #6157, #6165 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6171 `LANES <- (ERECTED<=11, LENGTH<=20, SPAN<=5) [RHS<=1]` | #6204, #6205, #6206, #6223, #6224, #6225, #6249, #6250, #6251, #6252, #6254, #6324, #6510, #6511, #6513, #6515 | condizione ridondante × 16 |
| RHS=LANES, soglia 1 | #6232 `LANES <- (ERECTED<=11, LENGTH<=20, LOCATION<=7) [RHS<=1]` | #6173, #6219, #6233, #6236, #6275, #6281, #6284, #6299, #6356, #6379, #6380, #6381, #6383, #6455, #6457, #6459, #6461, #6466, #6487, #6488, #6509, #6512 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 1 | #6194 `LANES <- (CLEAR-G<=12, ID<=1, LOCATION<=0, REL-L<=12, T-OR-D<=12) [RHS<=1]` | #6182, #6290, #6303, #6338, #6354, #6359, #6365, #6367, #6452 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 1 | #6231 `LANES <- (ERECTED<=9, LENGTH<=40, LOCATION<=6) [RHS<=1]` | #6189, #6190, #6203, #6218, #6220, #6221, #6234, #6235, #6239, #6240, #6262, #6267, #6276, #6277, #6278, #6282, #6283, #6294, #6298, #6320, #6357, #6372, #6373, #6374, #6382, #6384, #6410, #6413, #6414, #6441, #6453, #6456, #6458, #6462, #6463, #6464, #6467, #6486, #6524 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=LANES, soglia 1 | #6208 `LANES <- (ERECTED<=6, ID<=1, LOCATION<=0) [RHS<=1]` | #6295, #6319 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6210 `LANES <- (ID<=1, LENGTH<=40, LOCATION<=4, MATERIAL<=4) [RHS<=1]` | #6255, #6289 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 1 | #6307 `LANES <- (ID<=1, LENGTH<=100, LOCATION<=4, SPAN<=5, T-OR-D<=12) [RHS<=1]` | #6213, #6259, #6301, #6302, #6304, #6309, #6310, #6352, #6364, #6376, #6508 | condizione ridondante × 11 |
| RHS=LANES, soglia 1 | #6230 `LANES <- (ERECTED<=12, LENGTH<=110, LOCATION<=1) [RHS<=1]` | #6217, #6238, #6279, #6280, #6416, #6460, #6465, #6484 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6321 `LANES <- (ERECTED<=11, LENGTH<=10, REL-L<=0) [RHS<=1]` | #6264, #6308, #6505 | condizione ridondante × 3 |
| RHS=LANES, soglia 1 | #6270 `LANES <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=120, LOCATION<=6, SPAN<=5) [RHS<=1]` | #6287, #6333, #6360, #6361, #6428, #6480, #6481, #6482, #6489, #6490, #6491, #6501, #6526 | condizione ridondante × 13 |
| RHS=LANES, soglia 1 | #6271 `LANES <- (CLEAR-G<=12, ID<=1, LENGTH<=70, LOCATION<=4, RIVER<=11, T-OR-D<=12) [RHS<=1]` | #6300, #6337, #6495 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 1 | #6415 `LANES <- (ID<=1, LENGTH<=120, LOCATION<=0, T-OR-D<=12) [RHS<=1]` | #6305, #6306, #6340, #6355, #6363, #6366, #6442, #6507 | condizione ridondante × 8 |
| RHS=LANES, soglia 1 | #6358 `LANES <- (ID<=1, LENGTH<=110, LOCATION<=3, MATERIAL<=4, T-OR-D<=12) [RHS<=1]` | #6330, #6331, #6349, #6368, #6400, #6401, #6404, #6405, #6506, #6520 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 1 | #6477 `LANES <- (CLEAR-G<=12, ERECTED<=9, ID<=1, LOCATION<=1, REL-L<=0, TYPE<=4) [RHS<=1]` | #6375, #6429 | condizione ridondante × 2 |
| RHS=LANES, soglia 1 | #6402 `LANES <- (ID<=1, LENGTH<=120, LOCATION<=1, REL-L<=1, T-OR-D<=12) [RHS<=1]` | #6406, #6426, #6427, #6504, #6516, #6517 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #6537 `LANES <- (CLEAR-G<=12, ERECTED<=9, ID<=1, LOCATION<=1, PURPOSE<=7, REL-L<=0, TYPE<=4) [RHS<=0]` | #6667, #6840 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #6885 `LANES <- (CLEAR-G<=12, ERECTED<=6, LENGTH<=120, LOCATION<=6, SPAN<=5) [RHS<=0]` | #6538, #6539, #6540, #6570, #6717, #6718, #6719, #6767, #6768, #6769, #6825, #6913, #6914, #7036, #7037, #7038, #7057, #7076, #7180, #7197, #7198, #7199, #7200, #7235, #7236, #7237, #7239, #7243, #7281, #7326, #7344, #7360, #7410, #7411, #7412, #7413, #7414, #7438, #7439, #7440, #7441, #7451, #7452, #7453, #7454, #7476, #7587, #7588, #7589, #7596, #7597, #7598, #7640, #7641, #7642, #7643, #7645, #7646, #7719 | condizione ridondante × 58; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #6709 `LANES <- (ERECTED<=12, LENGTH<=30, LOCATION<=12, PURPOSE<=6, T-OR-D<=12) [RHS<=0]` | #6553, #6731 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #7379 `LANES <- (ID<=1, LENGTH<=90, LOCATION<=0, T-OR-D<=12) [RHS<=0]` | #6561, #6609, #6616, #6628, #6629, #6630, #6631, #6632, #6637, #6710, #6713, #6773, #6775, #6976, #7328, #7489, #7527, #7528, #7580, #7583, #7604, #7626, #7627, #7635, #7636, #7637, #7688 | condizione ridondante × 27 |
| RHS=LANES, soglia 0 | #7659 `LANES <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=4, TYPE<=5) [RHS<=0]` | #6566, #6587, #6588, #6589, #6639, #6640, #6675, #6676, #6714, #6715, #6778, #6779, #6780, #6781, #6889, #6901, #6949, #6950, #6951, #6952, #6965, #6992, #7161, #7162, #7231, #7316, #7317, #7318, #7418, #7535, #7539, #7577, #7584, #7585, #7586, #7594, #7595, #7628, #7632, #7633, #7666, #7667, #7685, #7686, #7687, #7716, #7729, #7730, #7731 | condizione ridondante × 49 |
| RHS=LANES, soglia 0 | #6730 `LANES <- (ID<=1, LENGTH<=40, LOCATION<=4, MATERIAL<=2) [RHS<=0]` | #6599, #6831, #6923, #7024, #7033, #7248, #7287, #7455, #7494 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #6635 `LANES <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #6724, #6963, #7026 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #6774 `LANES <- (ID<=1, LENGTH<=100, LOCATION<=3, PURPOSE<=6, T-OR-D<=12) [RHS<=0]` | #6638, #6696, #6711, #6752, #6776, #6937, #6938, #6939, #6940, #6967, #6979, #6980, #7003, #7083, #7084, #7089, #7090, #7091, #7108, #7109, #7110, #7111, #7116, #7151, #7169, #7171, #7193, #7210, #7284, #7285, #7286, #7297, #7333, #7430, #7490, #7605, #7653, #7660 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LANES, soglia 0 | #6648 `LANES <- (ERECTED<=11, LENGTH<=10, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #6662, #7120, #7224, #7475 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #7143 `LANES <- (ERECTED<=3, LENGTH<=10) [RHS<=0]` | #6753, #6755, #6756, #6793, #6799, #6859, #6915, #6920, #6921, #7048, #7178, #7250, #7252, #7254, #7346, #7541, #7543 | condizione ridondante × 17 |
| RHS=LANES, soglia 0 | #7034 `LANES <- (ERECTED<=12, LOCATION<=0, PURPOSE<=5) [RHS<=0]` | #6829, #7465, #7712 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #6968 `LANES <- (LENGTH<=80, LOCATION<=2, PURPOSE<=6, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #7327, #7334, #7437, #7491, #7625, #7661 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #6978 `LANES <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #7117 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #7072 `LANES <- (LENGTH<=70, LOCATION<=0, PURPOSE<=6, T-OR-D<=12) [RHS<=0]` | #6988, #6998, #7085, #7160, #7163, #7170, #7241, #7296, #7298, #7337, #7488 | condizione ridondante × 11 |
| RHS=LANES, soglia 0 | #7213 `LANES <- (CLEAR-G<=12, ERECTED<=1, LOCATION<=7, REL-L<=0, TYPE<=4) [RHS<=0]` | #7205, #7234, #7578, #7702 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #7732 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=0]` | #7744, #7745, #7767, #7810, #7882, #7941, #7942, #8022, #8101, #8102, #8151, #8190, #8294 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #7734 `CLEAR-G <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #7758, #7824, #7906, #7974, #8075, #8186, #8271, #8290 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7736 `CLEAR-G <- (LENGTH<=120, LOCATION<=1, MATERIAL<=4, TYPE<=6) [RHS<=0]` | #7851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7753 `CLEAR-G <- (LENGTH<=20, LOCATION<=0, TYPE<=7) [RHS<=0]` | #7738, #7796, #7820, #7848, #7850, #7852, #7854, #7961, #7971, #7990, #8009, #8010, #8114, #8176, #8247, #8354, #8359 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7842 `CLEAR-G <- (ERECTED<=11, LENGTH<=70, LOCATION<=12, REL-L<=0) [RHS<=0]` | #7742, #7957, #7999, #8131, #8287, #8411 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7746 `CLEAR-G <- (ID<=1, LENGTH<=40, RIVER<=11, SPAN<=5) [RHS<=0]` | #7781, #7795, #7928, #8023, #8238, #8257, #8258, #8304, #8305, #8383, #8418, #8420 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=CLEAR-G, soglia 0 | #8111 `CLEAR-G <- (LENGTH<=10, LOCATION<=7, MATERIAL<=2) [RHS<=0]` | #7757, #7821, #7904, #7973, #8008, #8112, #8207, #8208, #8211, #8212, #8250, #8251, #8265, #8303, #8361 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #7878 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #7759, #7790, #7798, #7823, #7846, #7905, #7908, #7912, #8003, #8025, #8028, #8047, #8048, #8049, #8056, #8057, #8076, #8089, #8162, #8166, #8222, #8226, #8227, #8273, #8274, #8288, #8350, #8388, #8396, #8398 | condizione ridondante × 25; sbilanciata × 5 |
| RHS=CLEAR-G, soglia 0 | #7763 `CLEAR-G <- (ERECTED<=7, LENGTH<=50, RIVER<=1) [RHS<=0]` | #7764, #7765, #7775, #7833, #7845, #7870, #7873, #7949, #8016, #8019, #8029, #8164, #8165, #8192, #8193, #8194, #8277, #8279, #8336, #8410 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=CLEAR-G, soglia 0 | #7891 `CLEAR-G <- (LENGTH<=40, LOCATION<=12, SPAN<=3, TYPE<=4) [RHS<=0]` | #7766, #7776, #7825, #7960, #8054, #8069 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7768 `CLEAR-G <- (LANES<=1.2, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #7829, #8206 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #8084 `CLEAR-G <- (LENGTH<=70, LOCATION<=12, REL-L<=0, TYPE<=4) [RHS<=0]` | #7769, #7780, #7865, #7896, #7970, #8026, #8175, #8223, #8239, #8291, #8309, #8311, #8349, #8399 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #8087 `CLEAR-G <- (LENGTH<=40, LOCATION<=12, REL-L<=0, TYPE<=7) [RHS<=0]` | #7770, #8046, #8078, #8221 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #8088 `CLEAR-G <- (LENGTH<=50, LOCATION<=7, REL-L<=0, TYPE<=7) [RHS<=0]` | #7771, #7772, #7791, #7801, #7864, #8045, #8220 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #7890 `CLEAR-G <- (LENGTH<=10, LOCATION<=5, SPAN<=3, TYPE<=7) [RHS<=0]` | #7777, #7812, #7813, #7886, #7980, #8044, #8071, #8117, #8145, #8334 | condizione ridondante × 10 |
| RHS=CLEAR-G, soglia 0 | #7964 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=12) [RHS<=0]` | #7778, #7965, #8177, #8380 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=CLEAR-G, soglia 0 | #7782 `CLEAR-G <- (ERECTED<=12, LENGTH<=70, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #7783, #7784, #7785, #7844, #7866, #7913, #7916, #7939, #7940, #7950, #7951, #7966, #7967, #8051, #8067, #8122, #8123, #8163, #8173, #8213, #8214, #8255, #8295, #8364, #8365 | a parità di distanza, si tiene la prima nell'ordine del file × 15; condizione ridondante × 10 |
| RHS=CLEAR-G, soglia 0 | #7786 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=0]` | #7830, #8328, #8348 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #7808 `CLEAR-G <- (LANES<=1.2, LENGTH<=50, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=0]` | #7793, #7805, #7826, #7901, #7902, #7903, #7931, #7937, #7978, #7981, #8041, #8082, #8216, #8231, #8232, #8233, #8259, #8264, #8299, #8356 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #8362 `CLEAR-G <- (ID<=1, LENGTH<=70, REL-L<=0, TYPE<=3) [RHS<=0]` | #7794, #7858, #7859, #7860, #7938, #8065, #8229 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #7800 `CLEAR-G <- (ID<=1, LENGTH<=70, SPAN<=5, TYPE<=3) [RHS<=0]` | #7836, #7919, #7962, #8040, #8182, #8189, #8191, #8293, #8313, #8404, #8405 | condizione ridondante × 11 |
| RHS=CLEAR-G, soglia 0 | #7932 `CLEAR-G <- (LANES<=1.2, LENGTH<=70, LOCATION<=7, REL-L<=0, TYPE<=7) [RHS<=0]` | #7809, #7876, #7922, #7936, #7977, #8059, #8140, #8249, #8262, #8289, #8315 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #7815 `CLEAR-G <- (ERECTED<=12, LENGTH<=30, PURPOSE<=7, TYPE<=6) [RHS<=0]` | #8167, #8413 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #8096 `CLEAR-G <- (ERECTED<=12, LENGTH<=40, TYPE<=4) [RHS<=0]` | #7816, #7877, #8098, #8153, #8371, #8372 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8017 `CLEAR-G <- (ERECTED<=7, LENGTH<=70, LOCATION<=3) [RHS<=0]` | #7817, #7843, #7869, #7871, #7924, #8006, #8021, #8121 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7819 `CLEAR-G <- (LENGTH<=0, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #8007 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8063 `CLEAR-G <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #7822, #7900, #7934, #7935, #7982, #8104, #8105, #8106, #8195, #8234, #8246, #8316, #8317, #8319, #8320, #8321, #8323, #8424, #8425, #8426 | condizione ridondante × 20 |
| RHS=CLEAR-G, soglia 0 | #7828 `CLEAR-G <- (LANES<=1.2, LENGTH<=70, MATERIAL<=4, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #7944, #8203, #8204, #8205, #8297 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #7918 `CLEAR-G <- (ID<=1, LENGTH<=40, MATERIAL<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #7831, #7975, #8128, #8329 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #7996 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #7832, #7963, #8100, #8129, #8148, #8199, #8200, #8326, #8333, #8403 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #8337 `CLEAR-G <- (ERECTED<=11, LENGTH<=10, REL-L<=1) [RHS<=0]` | #7834, #7881, #8005, #8052, #8215, #8412 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #7856 `CLEAR-G <- (ERECTED<=12, ID<=1, LENGTH<=30, TYPE<=6) [RHS<=0]` | #8110 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7857 `CLEAR-G <- (ERECTED<=12, ID<=1, LENGTH<=40, TYPE<=5) [RHS<=0]` | #8146, #8268 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #7945 `CLEAR-G <- (ID<=1, LENGTH<=40, LOCATION<=7, MATERIAL<=4) [RHS<=0]` | #7874, #8038, #8260, #8419 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7879 `CLEAR-G <- (LENGTH<=40, LOCATION<=12, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #7992, #8004, #8030, #8387 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #8094 `CLEAR-G <- (ERECTED<=12, LENGTH<=0, TYPE<=7) [RHS<=0]` | #7880, #8097, #8170, #8171, #8280, #8281 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7892 `CLEAR-G <- (LENGTH<=0, LOCATION<=12, SPAN<=3, TYPE<=7) [RHS<=0]` | #7995, #8039, #8060, #8061, #8070, #8107, #8125, #8126, #8137, #8179, #8209, #8236, #8237, #8241, #8242, #8267, #8331, #8385 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #8402 `CLEAR-G <- (LENGTH<=70, REL-L<=1, SPAN<=3, TYPE<=3) [RHS<=0]` | #7894, #7917, #7920, #7972, #8201, #8344, #8346 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #7895 `CLEAR-G <- (LENGTH<=40, MATERIAL<=4, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=0]` | #8345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8037 `CLEAR-G <- (ID<=1, LENGTH<=70, LOCATION<=7, REL-L<=0) [RHS<=0]` | #7907, #7929, #8034, #8394 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #7925 `CLEAR-G <- (LANES<=1.2, LENGTH<=20, REL-L<=0, RIVER<=11) [RHS<=0]` | #8253, #8263, #8310 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #7947 `CLEAR-G <- (ID<=1, LENGTH<=70, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #8079, #8130 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7948 `CLEAR-G <- (ID<=1, LENGTH<=50, LOCATION<=12, MATERIAL<=4, REL-L<=0) [RHS<=0]` | #7987, #8210, #8414 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #8284 `CLEAR-G <- (LANES<=1.2, LENGTH<=70, LOCATION<=7, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #7953, #8011, #8081, #8178, #8180, #8181, #8256, #8306, #8429 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #8275 `CLEAR-G <- (ERECTED<=3, LANES<=1.2, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #7956, #7983, #8188, #8343 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #7958 `CLEAR-G <- (LANES<=1.2, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #8228 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #7988 `CLEAR-G <- (ID<=1, LENGTH<=70, LOCATION<=4, MATERIAL<=4, RIVER<=1) [RHS<=0]` | #7989, #8230 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #8035 `CLEAR-G <- (LOCATION<=0, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #8086, #8092 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #8224 `CLEAR-G <- (ERECTED<=12, LANES<=0.9, LOCATION<=1, T-OR-D<=12) [RHS<=0]` | #8064, #8068, #8240, #8408 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #8272 `CLEAR-G <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #8074 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8093 `CLEAR-G <- (ERECTED<=3, LENGTH<=70, TYPE<=5) [RHS<=0]` | #8120, #8159, #8347 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #8095 `CLEAR-G <- (ERECTED<=7, LENGTH<=30, TYPE<=6) [RHS<=0]` | #8169 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8113 `CLEAR-G <- (LENGTH<=70, LOCATION<=1, MATERIAL<=4) [RHS<=0]` | #8187, #8266, #8355, #8360 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #8156 `CLEAR-G <- (ID<=1, LENGTH<=40, LOCATION<=4, TYPE<=5) [RHS<=0]` | #8342 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8168 `CLEAR-G <- (ERECTED<=12, LANES<=0.9, LENGTH<=70, TYPE<=5) [RHS<=0]` | #8278, #8422 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8351 `CLEAR-G <- (LENGTH<=70, LOCATION<=4, MATERIAL<=2, REL-L<=1, RIVER<=12) [RHS<=0]` | #8174 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8202 `CLEAR-G <- (LENGTH<=70, REL-L<=0, SPAN<=5, T-OR-D<=12, TYPE<=3) [RHS<=0]` | #8327, #8335, #8407 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8431 `CLEAR-G <- (ERECTED<=11, LENGTH<=0) [RHS<=0]` | #8245 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8276 `CLEAR-G <- (ERECTED<=12, ID<=1, LANES<=1.2, LOCATION<=1, T-OR-D<=12) [RHS<=0]` | #8357 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8296 `CLEAR-G <- (LENGTH<=70, LOCATION<=12, MATERIAL<=2, SPAN<=5, T-OR-D<=12) [RHS<=0]` | #8332, #8352, #8384 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8435 `T-OR-D <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #8433, #8484, #8511, #8562, #8651, #8731, #8971, #9099 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8542 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=6, SPAN<=12) [RHS<=0]` | #8434, #8445, #8446, #8471, #8472, #8473, #8498, #8500, #8515, #8516, #8526, #8528, #8618, #8619, #8620, #8621, #8622, #8711, #8712, #8713, #8714, #8734, #8750, #8751, #8752, #8753, #8888, #8891, #8892, #8893, #8958, #9036, #9039, #9046, #9047, #9048, #9079 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #8440 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=11, SPAN<=5) [RHS<=0]` | #8463, #8514, #8641, #8722, #8862, #8866, #9073, #9088, #9089 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8441 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #8599, #8608, #8867, #9077, #9086, #9087 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8447 `T-OR-D <- (ERECTED<=12, LENGTH<=20, SPAN<=5) [RHS<=0]` | #8553, #8642, #8707, #8965 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8450 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=12) [RHS<=0]` | #8505, #8702, #8740 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8451 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #8502, #8605, #8969 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8452 `T-OR-D <- (LENGTH<=0, LOCATION<=12, TYPE<=5) [RHS<=0]` | #8453, #8509, #8607, #8690, #8970, #9000, #9042 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8458 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=120, LOCATION<=7) [RHS<=0]` | #8593, #8626, #8879 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8567 `T-OR-D <- (ERECTED<=7, ID<=1, LENGTH<=70, TYPE<=5) [RHS<=0]` | #8460, #8522, #8858 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9008 `T-OR-D <- (ERECTED<=4, LENGTH<=80, REL-L<=1) [RHS<=0]` | #8461, #8507, #8569, #8576, #8675, #8807, #8809, #8833, #8950 | condizione ridondante × 9 |
| RHS=T-OR-D, soglia 0 | #8937 `T-OR-D <- (ERECTED<=12, LENGTH<=120, RIVER<=11, TYPE<=4) [RHS<=0]` | #8462, #8775, #8939, #8940, #8941 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8556 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=12, REL-L<=0) [RHS<=0]` | #8464, #8551, #8643, #8727, #8821, #8910 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8661 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=7, MATERIAL<=4) [RHS<=0]` | #8465, #8697, #8717, #8764, #8905, #8978 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8467 `T-OR-D <- (ERECTED<=12, LENGTH<=20, RIVER<=11) [RHS<=0]` | #8466, #8552, #8579, #8612, #8613, #8614, #8634, #8673, #8716, #8725, #8726, #8795, #8849, #9029 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8878 `T-OR-D <- (ID<=1, LENGTH<=40, REL-L<=0, RIVER<=12) [RHS<=0]` | #8468, #8592, #8662, #8700 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8469 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=3, REL-L<=1, SPAN<=5) [RHS<=0]` | #8564, #8616, #8623, #8703, #8863, #8935 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8478 `T-OR-D <- (ID<=1, LANES<=1.2, PURPOSE<=6, REL-L<=1, RIVER<=11, SPAN<=12, TYPE<=4) [RHS<=0]` | #8894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9013 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=7, SPAN<=5, TYPE<=4) [RHS<=0]` | #8479, #8687, #8824, #9004 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8625 `T-OR-D <- (CLEAR-G<=12, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #8481, #8510, #8538, #8644, #8685, #8704, #8709, #8748, #8749, #8770, #8804, #8847, #8882, #8915, #8932 | condizione ridondante × 11; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8768 `T-OR-D <- (LANES<=1.2, LENGTH<=120, RIVER<=1, TYPE<=5) [RHS<=0]` | #8483, #8486, #8501, #8583, #8584, #8652, #8678, #8720, #8805, #8880, #8881, #8943 | condizione ridondante × 12 |
| RHS=T-OR-D, soglia 0 | #8918 `T-OR-D <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, TYPE<=4) [RHS<=0]` | #8487, #8710, #8721, #8767, #8769, #8806, #8890, #8921, #8982, #8991, #9085 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=T-OR-D, soglia 0 | #8601 `T-OR-D <- (LENGTH<=40, LOCATION<=12, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #8488, #8512, #8771, #8919, #8954 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8557 `T-OR-D <- (ERECTED<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=0]` | #8489, #8490, #8558, #8658, #8822, #8848, #8870, #9066, #9067 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8492 `T-OR-D <- (ERECTED<=9, ID<=1, LANES<=1.2, LENGTH<=120) [RHS<=0]` | #8686, #8778, #9002 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #9006 `T-OR-D <- (ERECTED<=12, LENGTH<=30, REL-L<=1) [RHS<=0]` | #8493, #8554, #8631, #8671, #8747, #8967 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #8689 `T-OR-D <- (LENGTH<=40, RIVER<=1, TYPE<=4) [RHS<=0]` | #8494, #8529, #8594, #8680, #8790, #8842, #8916, #8944, #8972, #8990, #8999, #9043, #9060, #9101 | condizione ridondante × 14 |
| RHS=T-OR-D, soglia 0 | #8495 `T-OR-D <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=12, TYPE<=5) [RHS<=0]` | #8585, #8679, #8860 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8496 `T-OR-D <- (ID<=2, LENGTH<=30, SPAN<=5, TYPE<=4) [RHS<=0]` | #9028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8546 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=12, SPAN<=3, TYPE<=4) [RHS<=0]` | #8497, #8868 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8945 `T-OR-D <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=80, LOCATION<=4, TYPE<=6) [RHS<=0]` | #8503, #8548 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #9007 `T-OR-D <- (ERECTED<=3, LENGTH<=120, REL-L<=1) [RHS<=0]` | #8506, #8555, #8575, #8580, #8832, #8850, #9080 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #8513 `T-OR-D <- (CLEAR-G<=12, LENGTH<=40, LOCATION<=5, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #8681 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8780 `T-OR-D <- (ERECTED<=1, LENGTH<=120, TYPE<=6) [RHS<=0]` | #8519, #8533, #8534, #8573, #8936, #9092, #9093, #9094, #9095, #9096, #9097, #9098 | condizione ridondante × 12 |
| RHS=T-OR-D, soglia 0 | #8521 `T-OR-D <- (CLEAR-G<=12, ERECTED<=2, LOCATION<=7, REL-L<=12, TYPE<=4) [RHS<=0]` | #8864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8739 `T-OR-D <- (LANES<=1.2, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #8523, #8657, #8694, #8827, #9014 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #8524 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #9071 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8530 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, RIVER<=11) [RHS<=0]` | #8600 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8611 `T-OR-D <- (LENGTH<=40, LOCATION<=12, SPAN<=5, TYPE<=4) [RHS<=0]` | #8532, #8852, #8869 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8624 `T-OR-D <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=0]` | #8539 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8765 `T-OR-D <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | #8540 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8541 `T-OR-D <- (CLEAR-G<=12, LENGTH<=30, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #8650, #8708, #9001, #9061 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8559 `T-OR-D <- (LENGTH<=40, MATERIAL<=4, RIVER<=1, TYPE<=5) [RHS<=0]` | #8606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8560 `T-OR-D <- (CLEAR-G<=12, ERECTED<=3, LOCATION<=7, PURPOSE<=6, REL-L<=12, TYPE<=4) [RHS<=0]` | #8948 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9037 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=2, SPAN<=5) [RHS<=0]` | #8563, #8934 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8781 `T-OR-D <- (ERECTED<=5, LENGTH<=30, TYPE<=5) [RHS<=0]` | #8565, #8968 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8568 `T-OR-D <- (ERECTED<=4, ID<=1, LENGTH<=120, TYPE<=5) [RHS<=0]` | #8808, #8922 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8572 `T-OR-D <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=40) [RHS<=0]` | #8610, #8741 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8574 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=10, TYPE<=5) [RHS<=0]` | #8577, #8674, #8715, #8838, #8912, #8949, #8951, #8953 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #9009 `T-OR-D <- (ERECTED<=7, LENGTH<=70, REL-L<=0) [RHS<=0]` | #8581, #8630, #8632, #8670, #8672, #8761, #8810, #8851, #9010 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9026 `T-OR-D <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=7, TYPE<=4) [RHS<=0]` | #8589, #8693, #8760, #8812 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8604 `T-OR-D <- (LENGTH<=40, LOCATION<=0) [RHS<=0]` | #8800, #9041 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #9081 `T-OR-D <- (ID<=1, LENGTH<=10, LOCATION<=7) [RHS<=0]` | #8609, #8677 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8617 `T-OR-D <- (ERECTED<=0, ID<=1, SPAN<=12, TYPE<=4) [RHS<=0]` | #8772 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8992 `T-OR-D <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=120, REL-L<=1) [RHS<=0]` | #8627 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8701 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=50, REL-L<=0) [RHS<=0]` | #8628, #8633, #8762, #8830, #9005 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8668 `T-OR-D <- (ERECTED<=12, LENGTH<=120, REL-L<=0, RIVER<=1) [RHS<=0]` | #8629, #8669, #8696, #8820 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8637 `T-OR-D <- (LANES<=1.2, LOCATION<=0, REL-L<=1, SPAN<=12) [RHS<=0]` | #8815, #8853, #9056 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8646 `T-OR-D <- (ERECTED<=2, ID<=1, LANES<=1.2, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=0]` | #9050 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8653 `T-OR-D <- (LENGTH<=0, TYPE<=4) [RHS<=0]` | #8801 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8796 `T-OR-D <- (CLEAR-G<=12, LENGTH<=30, SPAN<=5, TYPE<=5) [RHS<=0]` | #8654 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8754 `T-OR-D <- (LANES<=1.2, LENGTH<=10, PURPOSE<=6, RIVER<=12) [RHS<=0]` | #8655, #9100 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8859 `T-OR-D <- (LANES<=1.2, LENGTH<=40, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8656, #8828 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #9076 `T-OR-D <- (ERECTED<=3, LANES<=1.2, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=0]` | #8659, #8861 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #9062 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=4) [RHS<=0]` | #8682, #8840, #8988, #9044, #9083, #9084 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=T-OR-D, soglia 0 | #8688 `T-OR-D <- (ERECTED<=12, ID<=1, LANES<=1.2, LOCATION<=3, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #9057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8698 `T-OR-D <- (ERECTED<=7, ID<=1, LENGTH<=120, SPAN<=5) [RHS<=0]` | #8883, #9049 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8829 `T-OR-D <- (LENGTH<=40, LOCATION<=2, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #8699, #8737, #8738, #8917, #8925, #8926, #8927, #8928, #8952, #9072 | condizione ridondante × 10 |
| RHS=T-OR-D, soglia 0 | #8705 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=1) [RHS<=0]` | #8946 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8706 `T-OR-D <- (LANES<=1.2, LENGTH<=10, LOCATION<=4) [RHS<=0]` | #8909, #9058, #9059 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8906 `T-OR-D <- (ID<=1, LENGTH<=30, SPAN<=5) [RHS<=0]` | #8723, #8877, #9022 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8724 `T-OR-D <- (LENGTH<=10, LOCATION<=4, SPAN<=5) [RHS<=0]` | #8755, #8756, #8904 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #9053 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=50, SPAN<=5) [RHS<=0]` | #8735, #8966, #9065 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8763 `T-OR-D <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=120, LOCATION<=12) [RHS<=0]` | #9016 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8773 `T-OR-D <- (CLEAR-G<=12, ERECTED<=7, LENGTH<=120, RIVER<=11, TYPE<=6) [RHS<=0]` | #9017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8942 `T-OR-D <- (ERECTED<=12, LENGTH<=50, RIVER<=11, TYPE<=6) [RHS<=0]` | #8774, #9052 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8776 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=4, PURPOSE<=6, REL-L<=1, RIVER<=12) [RHS<=0]` | #8834, #8957 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #9082 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=4) [RHS<=0]` | #8785, #9011 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8787 `T-OR-D <- (ERECTED<=2, LOCATION<=7, REL-L<=1, TYPE<=4) [RHS<=0]` | #9069 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8837 `T-OR-D <- (ERECTED<=1, ID<=1, LOCATION<=12, REL-L<=0, TYPE<=4) [RHS<=0]` | #8797, #8825, #8923, #9064 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8816 `T-OR-D <- (ERECTED<=12, ID<=1, LENGTH<=100, RIVER<=12, SPAN<=5) [RHS<=0]` | #9021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8839 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=7, PURPOSE<=7) [RHS<=0]` | #8955, #8989 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8841 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=12, TYPE<=5) [RHS<=0]` | #8987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8843 `T-OR-D <- (ERECTED<=7, LENGTH<=120, REL-L<=0, SPAN<=5) [RHS<=0]` | #9020 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8920 `T-OR-D <- (LANES<=1.2, LENGTH<=120, REL-L<=1, TYPE<=4) [RHS<=0]` | #8889, #8914 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8956 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #9045 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #9107 `MATERIAL <- (T-OR-D<=12) [RHS<=5]` | #9108, #9111 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9265 `MATERIAL <- (CLEAR-G<=12, ERECTED<=4, LENGTH<=110, LOCATION<=8) [RHS<=3]` | #9126, #9148, #9156, #9157, #9161, #9162, #9179, #9196, #9197, #9322, #9334, #9359, #9360, #9394, #9395, #9396, #9457, #9472 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 3 | #9128 `MATERIAL <- (ERECTED<=12, LENGTH<=20, SPAN<=5) [RHS<=3]` | #9247, #9343, #9411 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9132 `MATERIAL <- (CLEAR-G<=12, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #9364, #9507 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9215 `MATERIAL <- (LENGTH<=0, LOCATION<=12, SPAN<=3, TYPE<=7) [RHS<=3]` | #9135, #9150, #9276, #9315, #9326, #9370, #9481 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9137 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #9174, #9494 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9141 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=8, PURPOSE<=6, REL-L<=12) [RHS<=3]` | #9254, #9423, #9442, #9492, #9511 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9214 `MATERIAL <- (LENGTH<=10, LOCATION<=5, SPAN<=3, TYPE<=7) [RHS<=3]` | #9142, #9171, #9212, #9253, #9260, #9261, #9317, #9329, #9400, #9460, #9461, #9462, #9465, #9473 | condizione ridondante × 14 |
| RHS=MATERIAL, soglia 3 | #9180 `MATERIAL <- (ERECTED<=12, LENGTH<=120, LOCATION<=7, REL-L<=0) [RHS<=3]` | #9143, #9154, #9184, #9199, #9263, #9341, #9342, #9350, #9387, #9405, #9458, #9499 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 3 | #9144 `MATERIAL <- (ERECTED<=12, LENGTH<=70, LOCATION<=12, PURPOSE<=6, REL-L<=12) [RHS<=3]` | #9288 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9264 `MATERIAL <- (CLEAR-G<=12, ERECTED<=4, LENGTH<=120, LOCATION<=7) [RHS<=3]` | #9145, #9165, #9267, #9356, #9498 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9189 `MATERIAL <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, REL-L<=0) [RHS<=3]` | #9146, #9198, #9210, #9224, #9233, #9302, #9327, #9337, #9365, #9366, #9508 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9147 `MATERIAL <- (ERECTED<=12, LENGTH<=70, PURPOSE<=6, RIVER<=11) [RHS<=3]` | #9391 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9256 `MATERIAL <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=20) [RHS<=3]` | #9149, #9152, #9153, #9402 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9217 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #9159, #9208, #9348, #9408, #9424, #9493 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #9266 `MATERIAL <- (CLEAR-G<=12, ERECTED<=4, LENGTH<=110, LOCATION<=10) [RHS<=3]` | #9164, #9173, #9229, #9292, #9293, #9297, #9357, #9373, #9375, #9376, #9446, #9478, #9484 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9298 `MATERIAL <- (ID<=1, LENGTH<=40, LOCATION<=12, REL-L<=0) [RHS<=3]` | #9166, #9377, #9420 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9175 `MATERIAL <- (ERECTED<=10, LENGTH<=40, PURPOSE<=7, REL-L<=0) [RHS<=3]` | #9181, #9183, #9185, #9235, #9249, #9286, #9381, #9385, #9436, #9523, #9525 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9310 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=6, SPAN<=3) [RHS<=3]` | #9177 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9277 `MATERIAL <- (ERECTED<=4, LENGTH<=80, LOCATION<=10) [RHS<=3]` | #9182, #9187, #9221, #9251, #9252, #9278, #9380, #9386, #9467, #9469 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #9466 `MATERIAL <- (ERECTED<=4, LENGTH<=110, REL-L<=0) [RHS<=3]` | #9186, #9204, #9236, #9250, #9303, #9392 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #9419 `MATERIAL <- (CLEAR-G<=12, ERECTED<=6, LENGTH<=110, REL-L<=0) [RHS<=3]` | #9191, #9200, #9524 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9406 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, PURPOSE<=6, RIVER<=11, SPAN<=3) [RHS<=3]` | #9219, #9220, #9231, #9237, #9275, #9407, #9425 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9269 `MATERIAL <- (LANES<=1.2, LENGTH<=120, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=3]` | #9226, #9324, #9371, #9389, #9438, #9451, #9519 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9271 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=40, REL-L<=0) [RHS<=3]` | #9230, #9335 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9354 `MATERIAL <- (ERECTED<=12, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #9232, #9270, #9412, #9486, #9488, #9489 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #9234 `MATERIAL <- (ERECTED<=12, LANES<=1.2, LENGTH<=40, REL-L<=12) [RHS<=3]` | #9268, #9520 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9314 `MATERIAL <- (LENGTH<=20, LOCATION<=12, REL-L<=0) [RHS<=3]` | #9239, #9240, #9363 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9353 `MATERIAL <- (ERECTED<=10, LENGTH<=110, REL-L<=0, SPAN<=5) [RHS<=3]` | #9246, #9287, #9480 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9248 `MATERIAL <- (ERECTED<=6, LENGTH<=120, REL-L<=0, RIVER<=11) [RHS<=3]` | #9285, #9349, #9435, #9456 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #9313 `MATERIAL <- (LENGTH<=70, LOCATION<=1, REL-L<=0) [RHS<=3]` | #9262, #9294, #9299, #9323, #9361, #9521 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9279 `MATERIAL <- (ERECTED<=12, LOCATION<=1, PURPOSE<=6, TYPE<=12) [RHS<=3]` | #9338, #9339, #9426, #9514 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 3 | #9280 `MATERIAL <- (ERECTED<=12, LENGTH<=20, PURPOSE<=7) [RHS<=3]` | #9295, #9403 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9281 `MATERIAL <- (ERECTED<=12, LENGTH<=30, PURPOSE<=6) [RHS<=3]` | #9476 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9282 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=3]` | #9320 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9479 `MATERIAL <- (ERECTED<=12, LENGTH<=120, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=3]` | #9291, #9471 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9304 `MATERIAL <- (ERECTED<=12, LANES<=0.9, LENGTH<=120, LOCATION<=12) [RHS<=3]` | #9344, #9379, #9382, #9477 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9307 `MATERIAL <- (ID<=1, LENGTH<=120, REL-L<=0, RIVER<=11, SPAN<=5, T-OR-D<=12) [RHS<=3]` | #9448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9331 `MATERIAL <- (CLEAR-G<=12, LOCATION<=0, REL-L<=0, SPAN<=5, TYPE<=7) [RHS<=3]` | #9332, #9490, #9509, #9534 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9506 `MATERIAL <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, LOCATION<=8) [RHS<=3]` | #9345 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9346 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #9347, #9384 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9367 `MATERIAL <- (LANES<=1.2, LENGTH<=120, REL-L<=1, RIVER<=11, SPAN<=5, TYPE<=6) [RHS<=3]` | #9368, #9369 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9543 `MATERIAL <- (LANES<=0.9, LENGTH<=20, LOCATION<=4, TYPE<=7) [RHS<=3]` | #9372, #9437, #9449, #9495, #9496, #9518 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 3 | #9404 `MATERIAL <- (ERECTED<=12, LANES<=0.9, LENGTH<=120) [RHS<=3]` | #9491, #9537 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9421 `MATERIAL <- (LANES<=1.2, LENGTH<=120, REL-L<=0, RIVER<=11, TYPE<=7) [RHS<=3]` | #9413 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9541 `MATERIAL <- (ERECTED<=12, LENGTH<=110, PURPOSE<=6, RIVER<=11, TYPE<=7) [RHS<=3]` | #9441 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9445 `MATERIAL <- (LENGTH<=120, LOCATION<=7, PURPOSE<=6, REL-L<=0, SPAN<=5) [RHS<=3]` | #9501 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9538 `MATERIAL <- (ERECTED<=7, LENGTH<=20) [RHS<=3]` | #9468, #9540 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9535 `MATERIAL <- (ERECTED<=3, LANES<=1.2, LENGTH<=120, SPAN<=5) [RHS<=3]` | #9542 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9551 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #9785, #9988, #10206 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9553 `MATERIAL <- (ID<=1, LENGTH<=110, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #9613, #9636, #9650, #9671, #9672, #9683, #9731, #9799, #9800, #9810, #9824, #9896, #10035, #10052, #10053, #10084, #10096, #10097, #10178, #10179, #10237 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9555 `MATERIAL <- (ERECTED<=1, LENGTH<=110, SPAN<=3) [RHS<=0]` | #9701, #10076, #10301 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #10223 `MATERIAL <- (ERECTED<=6, LENGTH<=120, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=0]` | #9562, #10276, #10277 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #9563 `MATERIAL <- (CLEAR-G<=12, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #9564, #10270 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9735 `MATERIAL <- (LENGTH<=0, LOCATION<=12, SPAN<=3, TYPE<=5) [RHS<=0]` | #9569, #9571, #9592, #9614, #9656, #9711, #9738, #9739, #9743, #9835, #9836, #9858, #9859, #9900, #9913, #9916, #9917, #9920, #9925, #9926, #9936, #9937, #9964, #9965, #9966, #9968, #9973, #9974, #10004, #10019, #10046, #10068, #10106, #10107, #10167, #10190, #10192, #10193, #10195, #10199, #10201, #10263, #10265, #10290 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=MATERIAL, soglia 0 | #9737 `MATERIAL <- (LENGTH<=40, LOCATION<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #9570, #9624, #9627, #9744, #9837, #9838, #9914, #9915, #10005, #10108, #10127, #10194, #10197, #10215, #10218 | condizione ridondante × 15 |
| RHS=MATERIAL, soglia 0 | #9572 `MATERIAL <- (ERECTED<=6, LENGTH<=0, RIVER<=11) [RHS<=0]` | #9578, #9593, #9594, #9597, #9604, #9606, #9608, #9643, #9660, #9661, #9694, #9706, #9707, #9708, #9709, #9710, #9866, #9991, #9992, #9994, #9995, #9999, #10006, #10007, #10014, #10015, #10016, #10077, #10078, #10079, #10081, #10094, #10095, #10136, #10137, #10140, #10171, #10172, #10173, #10175, #10256, #10257, #10260, #10261, #10295, #10298 | condizione ridondante × 45; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9573 `MATERIAL <- (ERECTED<=3, LENGTH<=30, RIVER<=11) [RHS<=0]` | #9839, #9864, #9865, #10029, #10085, #10202 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #9574 `MATERIAL <- (ERECTED<=1, LENGTH<=120, RIVER<=11) [RHS<=0]` | #9758 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9662 `MATERIAL <- (ERECTED<=6, LENGTH<=110, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #9579, #9889, #10176 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #9645 `MATERIAL <- (ERECTED<=12, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #9580, #9802, #10148, #10225, #10312 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #9581 `MATERIAL <- (ERECTED<=2, ID<=1, LOCATION<=7, REL-L<=0, SPAN<=3) [RHS<=0]` | #9582, #10186 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9584 `MATERIAL <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=0]` | #9664, #9946, #10018, #10209 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #9591 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=8, PURPOSE<=7, REL-L<=1) [RHS<=0]` | #9648, #9730, #9780, #9781, #9783, #10074, #10145 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9772 `MATERIAL <- (ERECTED<=7, LANES<=0.9, LENGTH<=120, REL-L<=1) [RHS<=0]` | #9595, #9596, #9599, #9600, #9601, #9602, #9603, #9907, #9909, #9993, #9996, #9998, #10092, #10259 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 0 | #9997 `MATERIAL <- (ERECTED<=4, LENGTH<=110, LOCATION<=12, PURPOSE<=6) [RHS<=0]` | #9598, #9718, #10258 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #9605 `MATERIAL <- (ERECTED<=6, LENGTH<=110, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #9607, #9803, #10310 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9818 `MATERIAL <- (LANES<=1.2, LOCATION<=0, REL-L<=0, TYPE<=3) [RHS<=0]` | #9610, #9715, #9938, #9939, #9983, #9987, #10051, #10071, #10072, #10118 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9956 `MATERIAL <- (ERECTED<=3, LENGTH<=30, TYPE<=7) [RHS<=0]` | #9612, #9615, #9769, #9922, #9923, #9986, #10113, #10234 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9625 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, LOCATION<=12, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #9752, #9860, #9928, #9977, #10134 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #9628 `MATERIAL <- (ID<=1, LANES<=1.2, LENGTH<=120, SPAN<=5, TYPE<=3) [RHS<=0]` | #9697, #9732, #10110 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9633 `MATERIAL <- (ERECTED<=1, LOCATION<=10, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=0]` | #9634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9635 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=0, REL-L<=1) [RHS<=0]` | #9929 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9639 `MATERIAL <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=5) [RHS<=0]` | #9641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9642 `MATERIAL <- (ERECTED<=12, LENGTH<=20, PURPOSE<=7, TYPE<=7) [RHS<=0]` | #9647, #9658, #9663, #9771, #9930, #10039 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9644 `MATERIAL <- (ERECTED<=10, LENGTH<=110, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #9807, #10080, #10309 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9646 `MATERIAL <- (ERECTED<=4, LENGTH<=110, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #9851, #9908, #10252, #10308, #10311 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10267 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #9649, #9712, #9723, #9790, #9792, #9795, #9882, #9942, #9949, #9980, #10045, #10055, #10131, #10161, #10166, #10210, #10211, #10213, #10264, #10284, #10305 | condizione ridondante × 21 |
| RHS=MATERIAL, soglia 0 | #9651 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #10010 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9652 `MATERIAL <- (ERECTED<=12, LOCATION<=1, PURPOSE<=6, SPAN<=12) [RHS<=0]` | #9873, #10222 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9654 `MATERIAL <- (ERECTED<=1, LOCATION<=7, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #9655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9659 `MATERIAL <- (ERECTED<=12, LENGTH<=30, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #9888, #10149, #10226 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #10203 `MATERIAL <- (ERECTED<=3, LENGTH<=110, REL-L<=0) [RHS<=0]` | #9674, #9675, #9680, #9703, #9814, #9815, #9841, #9842, #10031, #10033 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 0 | #10023 `MATERIAL <- (ERECTED<=6, LENGTH<=110, REL-L<=0, SPAN<=5) [RHS<=0]` | #9684, #9695, #9696, #9884, #9978, #10278, #10296, #10297 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #10182 `MATERIAL <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #9698, #10001 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #10303 `MATERIAL <- (LANES<=1.2, LENGTH<=40, LOCATION<=4, TYPE<=4) [RHS<=0]` | #9713, #9789, #9943, #9981, #10070, #10125, #10138, #10162, #10163 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 0 | #10040 `MATERIAL <- (ERECTED<=12, LANES<=0.9, LENGTH<=120, TYPE<=5) [RHS<=0]` | #9719, #9804, #10011, #10043 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9724 `MATERIAL <- (LENGTH<=40, LOCATION<=12, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #9725, #9750, #9756, #9757, #9764, #9765, #9787, #9788, #9849, #9850, #9856, #9879, #9880, #10049, #10050, #10061, #10064, #10090, #10129, #10144, #10154, #10253, #10254, #10255, #10282, #10283, #10285 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9728 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=12, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #9729, #9784, #10119, #10246 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10121 `MATERIAL <- (LANES<=0.9, LENGTH<=20, LOCATION<=12, REL-L<=0) [RHS<=0]` | #9751, #9755, #10057, #10063, #10065, #10153, #10281 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #9753 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #10009 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10299 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, TYPE<=5) [RHS<=0]` | #9754 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9827 `MATERIAL <- (CLEAR-G<=12, ERECTED<=1, LENGTH<=110) [RHS<=0]` | #9770, #9834, #9901, #9990, #10012, #10038, #10272 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #9801 `MATERIAL <- (LANES<=1.2, LENGTH<=120, REL-L<=12, SPAN<=5, TYPE<=3) [RHS<=0]` | #10048 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9955 `MATERIAL <- (ERECTED<=6, LENGTH<=0, TYPE<=7) [RHS<=0]` | #9805, #9808, #9887, #9957, #9960, #10022, #10024, #10042, #10204, #10251 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #9874 `MATERIAL <- (ERECTED<=12, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #9843, #9875, #10128 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9857 `MATERIAL <- (ERECTED<=12, LANES<=1.2, LENGTH<=120, LOCATION<=12, TYPE<=5) [RHS<=0]` | #9885, #10227 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9869 `MATERIAL <- (ERECTED<=1, LENGTH<=110, LOCATION<=12) [RHS<=0]` | #10075 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9871 `MATERIAL <- (ERECTED<=1, LENGTH<=120, LOCATION<=7) [RHS<=0]` | #10032, #10100 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9890 `MATERIAL <- (ERECTED<=7, LANES<=1.2, LENGTH<=120, REL-L<=0, TYPE<=5) [RHS<=0]` | #10174, #10228 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9895 `MATERIAL <- (ID<=1, LENGTH<=120, REL-L<=0, RIVER<=11, SPAN<=5, TYPE<=5) [RHS<=0]` | #9911, #10124 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #10069 `MATERIAL <- (LENGTH<=70, PURPOSE<=6, REL-L<=12, SPAN<=3, TYPE<=3) [RHS<=0]` | #9927, #9975, #10132 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #9931 `MATERIAL <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=120, TYPE<=5) [RHS<=0]` | #10047, #10200 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9959 `MATERIAL <- (ERECTED<=1, LENGTH<=110, TYPE<=5) [RHS<=0]` | #10302 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10003 `MATERIAL <- (LANES<=0.9, LENGTH<=20, RIVER<=11, SPAN<=5, TYPE<=7) [RHS<=0]` | #9969, #9970, #10271 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #10111 `MATERIAL <- (ERECTED<=2, LANES<=0.9, LENGTH<=120) [RHS<=0]` | #10041, #10112, #10245 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10059 `MATERIAL <- (LANES<=1.2, LENGTH<=120, LOCATION<=11, PURPOSE<=6, REL-L<=12, TYPE<=4) [RHS<=0]` | #10060 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10183 `MATERIAL <- (ERECTED<=0, LOCATION<=12, PURPOSE<=6) [RHS<=0]` | #10073 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10093 `MATERIAL <- (LANES<=1.2, LOCATION<=1, PURPOSE<=6, REL-L<=0, TYPE<=3) [RHS<=0]` | #10269 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10126 `MATERIAL <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, TYPE<=5) [RHS<=0]` | #10300 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10216 `MATERIAL <- (CLEAR-G<=12, ERECTED<=6, ID<=1, LENGTH<=110, PURPOSE<=6) [RHS<=0]` | #10232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10385 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #10315, #10318, #10319, #10339, #10340, #10387 | condizione ridondante × 6 |
| RHS=SPAN, soglia 6 | #10468 `SPAN <- (ID<=1, LENGTH<=90, TYPE<=5) [RHS<=6]` | #10316, #10329, #10344, #10366, #10399, #10402, #10410, #10419, #10423, #10446, #10447, #10452, #10480, #10488, #10499, #10505 | condizione ridondante × 16 |
| RHS=SPAN, soglia 6 | #10317 `SPAN <- (ID<=1, LANES<=1.2, LOCATION<=3, MATERIAL<=2, PURPOSE<=6, REL-L<=12, RIVER<=11) [RHS<=6]` | #10363, #10421, #10450 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10321 `SPAN <- (ERECTED<=6, ID<=1, LANES<=1.2, LOCATION<=3, PURPOSE<=6, T-OR-D<=12) [RHS<=6]` | #10331, #10370, #10465 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10365 `SPAN <- (ERECTED<=0, RIVER<=11) [RHS<=6]` | #10322, #10323, #10341, #10342, #10352, #10409, #10443, #10448, #10466, #10490, #10493 | condizione ridondante × 11 |
| RHS=SPAN, soglia 6 | #10324 `SPAN <- (ERECTED<=4, LANES<=1.2, LOCATION<=1) [RHS<=6]` | #10432, #10433, #10435 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #10325 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=1) [RHS<=6]` | #10508 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10326 `SPAN <- (ID<=1, LENGTH<=50, PURPOSE<=6) [RHS<=6]` | #10327, #10444 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10330 `SPAN <- (LENGTH<=40, PURPOSE<=6, RIVER<=11) [RHS<=6]` | #10375, #10517 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10333 `SPAN <- (ERECTED<=4, LANES<=1.2, LOCATION<=3, MATERIAL<=2, REL-L<=12) [RHS<=6]` | #10343, #10491, #10509 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #10334 `SPAN <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #10353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10359 `SPAN <- (ERECTED<=2, ID<=1, LANES<=1.2, PURPOSE<=6, REL-L<=12, RIVER<=11) [RHS<=6]` | #10335, #10400, #10445, #10457 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10337 `SPAN <- (ERECTED<=12, LENGTH<=80, RIVER<=12) [RHS<=6]` | #10356 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10481 `SPAN <- (LENGTH<=120, LOCATION<=2, RIVER<=12) [RHS<=6]` | #10338, #10512 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10349 `SPAN <- (ERECTED<=9, LENGTH<=90, TYPE<=5) [RHS<=6]` | #10372, #10388, #10394, #10420, #10455, #10495, #10514, #10526 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10350 `SPAN <- (ERECTED<=4, LANES<=1.2, LOCATION<=7, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=6]` | #10407, #10408 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #10351 `SPAN <- (ERECTED<=6, LANES<=1.2, LOCATION<=3, PURPOSE<=6, RIVER<=12, T-OR-D<=12) [RHS<=6]` | #10389, #10406, #10460, #10484 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #10524 `SPAN <- (ERECTED<=9, LENGTH<=80) [RHS<=6]` | #10355 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10511 `SPAN <- (ERECTED<=9, LENGTH<=120, LOCATION<=4) [RHS<=6]` | #10364 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10371 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=3, RIVER<=12, T-OR-D<=12, TYPE<=5) [RHS<=6]` | #10494 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10513 `SPAN <- (ID<=1, LENGTH<=120, LOCATION<=4) [RHS<=6]` | #10373 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10518 `SPAN <- (LENGTH<=120, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #10374, #10411 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10380 `SPAN <- (CLEAR-G<=12, LOCATION<=0, PURPOSE<=7, T-OR-D<=12, TYPE<=4) [RHS<=6]` | #10381, #10425, #10426 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #10497 `SPAN <- (LENGTH<=40, REL-L<=0, TYPE<=5) [RHS<=6]` | #10386, #10489 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10390 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=12) [RHS<=6]` | #10504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10456 `SPAN <- (ID<=1, LENGTH<=50, T-OR-D<=12) [RHS<=6]` | #10391, #10467 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10395 `SPAN <- (ERECTED<=5, LANES<=0.9, LOCATION<=2, RIVER<=12, T-OR-D<=12) [RHS<=6]` | #10470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10404 `SPAN <- (ERECTED<=4, LANES<=1.2, LOCATION<=2, T-OR-D<=12) [RHS<=6]` | #10503 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10451 `SPAN <- (LANES<=0.9, LOCATION<=0, MATERIAL<=2, T-OR-D<=12) [RHS<=6]` | #10412, #10422, #10487 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #10437 `SPAN <- (ERECTED<=6, LANES<=1.2, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #10441, #10500 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10453 `SPAN <- (CLEAR-G<=12, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=12) [RHS<=6]` | #10478 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10502 `SPAN <- (ERECTED<=4, LANES<=1.2, LOCATION<=3, REL-L<=1) [RHS<=6]` | #10472 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10492 `SPAN <- (ERECTED<=4, LANES<=1.2, LOCATION<=3, PURPOSE<=6, REL-L<=12) [RHS<=6]` | #10485 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10522 `SPAN <- (ERECTED<=1, LENGTH<=120) [RHS<=6]` | #10515 | condizione ridondante × 1 |
| RHS=SPAN, soglia 4 | #10535 `SPAN <- (ERECTED<=0, LENGTH<=120) [RHS<=4]` | #10528 | condizione ridondante × 1 |
| RHS=SPAN, soglia 4 | #10530 `SPAN <- (ERECTED<=1, ID<=1, LENGTH<=70) [RHS<=4]` | #10529 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #10927 `SPAN <- (ID<=1, LENGTH<=90, LOCATION<=0) [RHS<=0]` | #10537, #10538, #10542, #10548, #10549, #10553, #10554, #10564, #10574, #10584, #10585, #10586, #10587, #10601, #10607, #10614, #10615, #10616, #10621, #10627, #10628, #10629, #10630, #10639, #10662, #10665, #10668, #10670, #10671, #10674, #10677, #10683, #10684, #10686, #10696, #10700, #10712, #10725, #10728, #10732, #10733, #10751, #10752, #10754, #10755, #10760, #10782, #10791, #10792, #10793, #10794, #10812, #10813, #10820, #10822, #10835, #10837, #10843, #10848, #10866, #10868, #10869, #10883, #10884, #10886, #10887, #10888, #10889, #10890, #10892, #10893, #10910, #10918, #10920, #10922, #10928, #10933, #10934, #10935 | condizione ridondante × 78; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10603 `SPAN <- (ERECTED<=0, ID<=1, LANES<=1.2, LOCATION<=8) [RHS<=0]` | #10560, #10577, #10578, #10595, #10657, #10676, #10703, #10704, #10730, #10731, #10773, #10819, #10878, #10882 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=SPAN, soglia 0 | #10563 `SPAN <- (ERECTED<=6, LENGTH<=0, RIVER<=11) [RHS<=0]` | #10566, #10612, #10716, #10743, #10763, #10817, #10828, #10909 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #10897 `SPAN <- (ERECTED<=6, LENGTH<=0, REL-L<=0) [RHS<=0]` | #10575, #10613, #10780 | condizione ridondante × 3 |
| RHS=SPAN, soglia 0 | #10941 `SPAN <- (ERECTED<=1, LENGTH<=30) [RHS<=0]` | #10579, #10734, #10775, #10795, #10816, #10850, #10851, #10852, #10907, #10923 | condizione ridondante × 10 |
| RHS=SPAN, soglia 0 | #10943 `SPAN <- (ERECTED<=3, LENGTH<=0) [RHS<=0]` | #10580 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #10591 `SPAN <- (CLEAR-G<=12, ERECTED<=6, LANES<=1.2, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #10645, #10647, #10648, #10652, #10653, #10691, #10692, #10753, #10764, #10787, #10858, #10874, #10925 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=SPAN, soglia 0 | #10898 `SPAN <- (ERECTED<=0, LOCATION<=1) [RHS<=0]` | #10602, #10663, #10685, #10902 | condizione ridondante × 4 |
| RHS=SPAN, soglia 0 | #10853 `SPAN <- (ERECTED<=6, LANES<=1.2, LENGTH<=0) [RHS<=0]` | #10854, #10908 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10946 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #11137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10947 `REL-L <- (CLEAR-G<=12, LENGTH<=10, RIVER<=11) [RHS<=2]` | #10964, #11038 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10950 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11157 `REL-L <- (ERECTED<=8, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #10951, #10952, #11075, #11166, #11210 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #10984 `REL-L <- (ERECTED<=10, MATERIAL<=4, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #10953, #11079, #11171, #11174, #11180 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #10956 `REL-L <- (ID<=1, LENGTH<=120, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #11004, #11101, #11132, #11206 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #10963 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #10965, #11113, #11165, #11201 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10968 `REL-L <- (ERECTED<=12, LENGTH<=0, RIVER<=11) [RHS<=2]` | #10966, #10980, #11077, #11082, #11089, #11139, #11140, #11141, #11144, #11145, #11163, #11170, #11177, #11195 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 2 | #10975 `REL-L <- (LENGTH<=120, MATERIAL<=4, PURPOSE<=6, TYPE<=4) [RHS<=2]` | #10973, #10974, #11056 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10976 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #10983, #10998, #11044 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11058 `REL-L <- (LENGTH<=110, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #10977, #11057 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11078 `REL-L <- (LENGTH<=10, MATERIAL<=2, PURPOSE<=7) [RHS<=2]` | #10978, #10979, #11040, #11133, #11207, #11208 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10981 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=11, SPAN<=12) [RHS<=2]` | #11105 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10982 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=2]` | #11146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10994 `REL-L <- (ERECTED<=8, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #10987, #10988, #11087, #11136, #11189, #11222 | condizione ridondante × 6 |
| RHS=REL-L, soglia 2 | #11046 `REL-L <- (ERECTED<=2, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=2]` | #10991, #11121 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11242 `REL-L <- (ERECTED<=0, LENGTH<=70) [RHS<=2]` | #11017, #11095, #11125, #11243 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11018 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=11, SPAN<=12) [RHS<=2]` | #11023 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11041 `REL-L <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #11042, #11117 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11237 `REL-L <- (LENGTH<=30, LOCATION<=12, PURPOSE<=6) [RHS<=2]` | #11066, #11186 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11130 `REL-L <- (CLEAR-G<=12, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #11067, #11131, #11172, #11200 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11096 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #11107, #11129 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11127 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=110, LOCATION<=12) [RHS<=2]` | #11154, #11155 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11143 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, RIVER<=11) [RHS<=2]` | #11226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11253 `REL-L <- (CLEAR-G<=12, ERECTED<=12, ID<=1, LANES<=1.2, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=1]` | #11310, #11311, #11318, #11319 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11263 `REL-L <- (ERECTED<=9, ID<=1, LENGTH<=120, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #11400, #11462, #11539, #11540, #11554 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11282 `REL-L <- (LENGTH<=0, MATERIAL<=4, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #11281, #11384 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11501 `REL-L <- (ERECTED<=0, LENGTH<=70, TYPE<=6) [RHS<=1]` | #11343, #11511, #11534 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11512 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, SPAN<=5) [RHS<=1]` | #11405, #11608 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #11744 `REL-L <- (ERECTED<=12, ID<=1, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #11969, #11970, #11971, #12088, #12089, #12091, #12222, #12223, #12224, #12232, #12233, #12235 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 0 | #12138 `REL-L <- (CLEAR-G<=12, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #12426, #12427 | condizione ridondante × 2 |
| RHS=TYPE, soglia 8 | #12559 `TYPE <- (T-OR-D<=12) [RHS<=8]` | #12562, #12575 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #12630 `TYPE <- (LANES<=0.9, LENGTH<=100, MATERIAL<=4, REL-L<=1, RIVER<=11) [RHS<=7]` | #12576, #12715, #12783 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12822 `TYPE <- (CLEAR-G<=12, ID<=1, LENGTH<=120, LOCATION<=4) [RHS<=7]` | #12577, #12619 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12578 `TYPE <- (LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=7]` | #12733 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12579 `TYPE <- (ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #12623, #12717, #12791 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12950 `TYPE <- (LANES<=1.2, LENGTH<=70, MATERIAL<=4, RIVER<=11) [RHS<=7]` | #12580, #12610, #12923 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12581 `TYPE <- (ID<=1, LENGTH<=120, RIVER<=11, SPAN<=5) [RHS<=7]` | #12708, #12954 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12704 `TYPE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=120, REL-L<=0, SPAN<=5) [RHS<=7]` | #12582, #12731, #12795 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12583 `TYPE <- (ERECTED<=2, LENGTH<=120, SPAN<=5) [RHS<=7]` | #12627, #12706, #12721, #12722, #12781, #12830, #12851, #12867, #12885, #12911, #13025 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #12635 `TYPE <- (CLEAR-G<=12, LENGTH<=90, LOCATION<=11, REL-L<=0) [RHS<=7]` | #12584, #12601, #12675, #12682, #12692 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #12586 `TYPE <- (ERECTED<=5, LENGTH<=100, MATERIAL<=4, REL-L<=0) [RHS<=7]` | #12631, #12668, #12818, #12845, #12904, #13011 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #12588 `TYPE <- (CLEAR-G<=12, ERECTED<=4, LENGTH<=120, RIVER<=11) [RHS<=7]` | #12589, #12638, #12748, #12873, #12969 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12590 `TYPE <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=70, RIVER<=11) [RHS<=7]` | #12606, #12637, #12656, #12749, #12768, #12799, #12842, #12872, #12888, #12895, #12896, #12966, #12968, #12982, #13007, #13009 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 8 |
| RHS=TYPE, soglia 7 | #12838 `TYPE <- (LENGTH<=30, LOCATION<=12, MATERIAL<=2) [RHS<=7]` | #12593, #12908 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12594 `TYPE <- (ERECTED<=6, LENGTH<=80, RIVER<=11) [RHS<=7]` | #12639, #12753, #12760, #12836, #12898, #12974, #12975, #12976 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #12595 `TYPE <- (ERECTED<=11, LENGTH<=70, RIVER<=11) [RHS<=7]` | #12666, #12669, #12774, #12776, #12777, #12897, #12899, #12915 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #12596 `TYPE <- (ID<=1, LANES<=1.2, LENGTH<=100, MATERIAL<=4, PURPOSE<=6) [RHS<=7]` | #12732, #13017 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #12600 `TYPE <- (CLEAR-G<=12, LENGTH<=100, LOCATION<=7, PURPOSE<=7, REL-L<=0) [RHS<=7]` | #12701, #12909, #12920, #12957 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #12755 `TYPE <- (LANES<=1.2, LENGTH<=120, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=7]` | #12603, #12640, #12647, #12812, #12814, #12864 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12714 `TYPE <- (ERECTED<=11, LENGTH<=100, RIVER<=11, SPAN<=5) [RHS<=7]` | #12604, #12997, #12998, #13000 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12700 `TYPE <- (LANES<=1.2, LOCATION<=0, REL-L<=0, SPAN<=12) [RHS<=7]` | #12608, #12942 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12917 `TYPE <- (CLEAR-G<=12, LENGTH<=100, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=7]` | #12609, #12978, #13002 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12611 `TYPE <- (LANES<=1.2, LENGTH<=100, LOCATION<=12, MATERIAL<=4, PURPOSE<=6) [RHS<=7]` | #12924 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12728 `TYPE <- (ID<=1, LENGTH<=20, MATERIAL<=2) [RHS<=7]` | #12612, #12617, #12670, #12691, #12694, #12709, #12854 | condizione ridondante × 7 |
| RHS=TYPE, soglia 7 | #12837 `TYPE <- (LENGTH<=70, LOCATION<=10, MATERIAL<=2) [RHS<=7]` | #12615, #12621, #12690, #12718, #12907, #12992 | condizione ridondante × 6 |
| RHS=TYPE, soglia 7 | #12618 `TYPE <- (CLEAR-G<=12, LENGTH<=70, REL-L<=0, RIVER<=1) [RHS<=7]` | #12652, #12787, #12943 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12989 `TYPE <- (LENGTH<=100, LOCATION<=12, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #12620 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12625 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=100, PURPOSE<=6, RIVER<=11) [RHS<=7]` | #12940, #12941 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12626 `TYPE <- (ERECTED<=0, LANES<=0.9, RIVER<=11) [RHS<=7]` | #12642, #12648, #12797, #12892, #12913 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12628 `TYPE <- (LANES<=1.2, LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=11) [RHS<=7]` | #12813, #12965 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12629 `TYPE <- (LANES<=1.2, LENGTH<=90, MATERIAL<=4, REL-L<=1, RIVER<=11) [RHS<=7]` | #12784, #12964 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12665 `TYPE <- (ERECTED<=6, LENGTH<=120, LOCATION<=12, REL-L<=0) [RHS<=7]` | #12632, #12744, #12750, #12835, #12875 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12634 `TYPE <- (CLEAR-G<=12, LENGTH<=90, LOCATION<=2, REL-L<=1) [RHS<=7]` | #12939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12667 `TYPE <- (ERECTED<=7, LENGTH<=120, LOCATION<=11, REL-L<=0) [RHS<=7]` | #12636, #12754, #12931, #12986, #13030 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #12756 `TYPE <- (LANES<=0.9, LENGTH<=100, LOCATION<=12, MATERIAL<=4, REL-L<=1) [RHS<=7]` | #12641, #12865, #12866 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12644 `TYPE <- (CLEAR-G<=12, ERECTED<=0, LANES<=1.2, RIVER<=11) [RHS<=7]` | #12763, #12905, #12935 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #12918 `TYPE <- (LENGTH<=20, MATERIAL<=2, RIVER<=1) [RHS<=7]` | #12649, #12734, #12932 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12650 `TYPE <- (LENGTH<=100, MATERIAL<=2, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #12737, #12808, #12884 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #12933 `TYPE <- (LENGTH<=70, LOCATION<=10, MATERIAL<=2, RIVER<=1) [RHS<=7]` | #12651, #12688, #12736, #12877, #12878, #12953, #12991, #13023 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #12653 `TYPE <- (ERECTED<=12, LOCATION<=1, PURPOSE<=6, SPAN<=12) [RHS<=7]` | #12912 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12743 `TYPE <- (CLEAR-G<=12, ERECTED<=2, LENGTH<=120) [RHS<=7]` | #12657 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12780 `TYPE <- (ERECTED<=5, LENGTH<=100, PURPOSE<=6) [RHS<=7]` | #12658, #12726, #12757, #12769, #12833, #12868, #12886, #12893, #12993, #13001, #13020, #13021 | condizione ridondante × 12 |
| RHS=TYPE, soglia 7 | #12752 `TYPE <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=40, LOCATION<=12) [RHS<=7]` | #12662, #12846, #12927, #12929 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12663 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=10, RIVER<=11, SPAN<=5) [RHS<=7]` | #13003 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12807 `TYPE <- (CLEAR-G<=12, LENGTH<=30, LOCATION<=12, SPAN<=5) [RHS<=7]` | #12664 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12782 `TYPE <- (CLEAR-G<=12, LENGTH<=90, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=7]` | #12671, #12696 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12936 `TYPE <- (LENGTH<=100, LOCATION<=12, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #12672, #12723 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12685 `TYPE <- (CLEAR-G<=12, LENGTH<=90, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=7]` | #12673, #12828, #12829 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=TYPE, soglia 7 | #12806 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=10, SPAN<=3) [RHS<=7]` | #12684, #12702, #12862 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12689 `TYPE <- (CLEAR-G<=12, LENGTH<=110, LOCATION<=1, PURPOSE<=6) [RHS<=7]` | #12990, #13022 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12693 `TYPE <- (LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=7]` | #12747 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12758 `TYPE <- (LANES<=1.2, LENGTH<=100, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=7]` | #12695, #12951 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12697 `TYPE <- (LANES<=1.2, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=7]` | #12879 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12698 `TYPE <- (LENGTH<=100, PURPOSE<=6, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=7]` | #12945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12699 `TYPE <- (LANES<=1.2, LENGTH<=70, LOCATION<=12, MATERIAL<=4) [RHS<=7]` | #13018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12972 `TYPE <- (ERECTED<=3, LENGTH<=120, REL-L<=0) [RHS<=7]` | #12705, #12834, #13014, #13016 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #12824 `TYPE <- (CLEAR-G<=12, ID<=1, LENGTH<=40, LOCATION<=12) [RHS<=7]` | #12711, #12746 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12719 `TYPE <- (ID<=1, LENGTH<=100, LOCATION<=12, MATERIAL<=4) [RHS<=7]` | #12823 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12720 `TYPE <- (ERECTED<=5, LANES<=1.2, LENGTH<=120, REL-L<=12, SPAN<=5) [RHS<=7]` | #12805 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12727 `TYPE <- (ERECTED<=6, LENGTH<=120, REL-L<=0, RIVER<=11) [RHS<=7]` | #12759, #13019 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12730 `TYPE <- (LANES<=1.2, LENGTH<=90, MATERIAL<=4, REL-L<=0, SPAN<=5) [RHS<=7]` | #12742, #12934 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12775 `TYPE <- (ERECTED<=10, LENGTH<=80, LOCATION<=7) [RHS<=7]` | #12739, #12740, #12745, #12766, #12779, #12785, #12786, #12790, #12800, #12819, #12820, #12831, #12841, #12843, #12852, #12856, #12858, #12874, #12876, #12903, #12971, #12973, #12994, #12995, #13012, #13015 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 7 | #12741 `TYPE <- (ERECTED<=0, LANES<=1.2, PURPOSE<=6) [RHS<=7]` | #12827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12751 `TYPE <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=100, LOCATION<=11) [RHS<=7]` | #12801, #12821, #12844, #13013 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12762 `TYPE <- (ERECTED<=6, LANES<=1.2, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #12914 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12767 `TYPE <- (ERECTED<=12, LENGTH<=100, LOCATION<=12, MATERIAL<=2) [RHS<=7]` | #12802, #12857, #12947 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12771 `TYPE <- (ERECTED<=7, LENGTH<=120, LOCATION<=7, MATERIAL<=4) [RHS<=7]` | #12869, #12999, #13005 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12778 `TYPE <- (CLEAR-G<=12, ID<=3, LENGTH<=70, RIVER<=11, SPAN<=5) [RHS<=7]` | #12789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12861 `TYPE <- (ID<=1, LENGTH<=40, PURPOSE<=6, REL-L<=0) [RHS<=7]` | #12788 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12792 `TYPE <- (ID<=1, LENGTH<=120, LOCATION<=4, REL-L<=0) [RHS<=7]` | #12967 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12794 `TYPE <- (ID<=1, LENGTH<=40, LOCATION<=12, REL-L<=0) [RHS<=7]` | #12959 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12881 `TYPE <- (ID<=1, LENGTH<=40, REL-L<=0, SPAN<=5) [RHS<=7]` | #12882, #12980, #12988 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12891 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=7]` | #12900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12916 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, LOCATION<=12, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #12979 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12919 `TYPE <- (LENGTH<=0, MATERIAL<=2, RIVER<=11) [RHS<=7]` | #12956 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12955 `TYPE <- (ID<=1, LENGTH<=90, MATERIAL<=4, RIVER<=11) [RHS<=7]` | #12970, #12987 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13107 `TYPE <- (LANES<=0.9, LENGTH<=100, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=6]` | #13031, #13075, #13089, #13090, #13183, #13214, #13255, #13294, #13351, #13402, #13626 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #13345 `TYPE <- (ERECTED<=7, ID<=1, LANES<=1.2, LENGTH<=60, REL-L<=1) [RHS<=6]` | #13032, #13036, #13189, #13208, #13303, #13321, #13615 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13496 `TYPE <- (CLEAR-G<=12, LENGTH<=90, LOCATION<=3, REL-L<=0, SPAN<=5) [RHS<=6]` | #13034, #13204, #13545 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #13163 `TYPE <- (ERECTED<=12, LENGTH<=70, LOCATION<=6, PURPOSE<=6, T-OR-D<=12) [RHS<=6]` | #13039, #13040, #13073, #13235, #13242, #13287, #13325, #13354, #13423, #13424, #13426, #13428, #13435, #13445, #13447, #13467, #13470, #13479, #13526, #13589, #13593 | a parità di distanza, si tiene la prima nell'ordine del file × 11; condizione ridondante × 10 |
| RHS=TYPE, soglia 6 | #13135 `TYPE <- (ERECTED<=6, LENGTH<=120, LOCATION<=3, REL-L<=0) [RHS<=6]` | #13041, #13111, #13112, #13143, #13145, #13193, #13257, #13330, #13379, #13415, #13417, #13453, #13458, #13585 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=TYPE, soglia 6 | #13053 `TYPE <- (ID<=1, LANES<=1.2, LENGTH<=120, LOCATION<=1) [RHS<=6]` | #13042, #13047, #13080, #13081, #13092, #13093, #13094, #13095, #13132, #13160, #13161, #13176, #13194, #13215, #13216, #13218, #13234, #13252, #13302, #13338, #13339, #13363, #13376, #13399, #13404, #13419, #13440, #13481, #13484, #13485, #13504, #13511, #13535, #13568, #13584 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=TYPE, soglia 6 | #13355 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, LOCATION<=4, T-OR-D<=12) [RHS<=6]` | #13043, #13134, #13192, #13340, #13459, #13503, #13527, #13567, #13596 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13284 `TYPE <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, T-OR-D<=12) [RHS<=6]` | #13048, #13108, #13395 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #13049 `TYPE <- (ID<=1, LENGTH<=20, RIVER<=11, SPAN<=5) [RHS<=6]` | #13088, #13159, #13172, #13217, #13300, #13390, #13642 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #13431 `TYPE <- (LENGTH<=70, LOCATION<=4, MATERIAL<=4, PURPOSE<=6, T-OR-D<=12) [RHS<=6]` | #13050, #13617, #13623 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=TYPE, soglia 6 | #13405 `TYPE <- (ERECTED<=11, LENGTH<=20, REL-L<=0, SPAN<=5) [RHS<=6]` | #13051, #13052, #13153, #13154, #13155, #13157, #13158, #13220, #13262, #13263, #13265, #13266, #13267, #13268, #13269, #13536, #13537, #13609, #13610, #13635 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13627 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, LOCATION<=2) [RHS<=6]` | #13054, #13162, #13346 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #13061 `TYPE <- (ERECTED<=11, LENGTH<=20, RIVER<=11) [RHS<=6]` | #13056, #13136, #13137, #13138, #13139, #13141, #13142, #13144, #13258, #13259, #13288, #13289, #13290, #13291, #13331, #13332, #13334, #13425, #13446, #13454, #13455, #13457, #13528, #13529, #13565, #13586, #13588 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 6 | #13066 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=3, RIVER<=11, T-OR-D<=12) [RHS<=6]` | #13148 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13271 `TYPE <- (LANES<=1.2, LENGTH<=100, PURPOSE<=6, REL-L<=0, RIVER<=1) [RHS<=6]` | #13096, #13097, #13098, #13191, #13233, #13547 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13105 `TYPE <- (LANES<=1.2, LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=6]` | #13110, #13253, #13341, #13401 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #13106 `TYPE <- (LANES<=1.2, LENGTH<=90, MATERIAL<=4, REL-L<=1, RIVER<=1) [RHS<=6]` | #13117, #13254, #13295, #13352, #13625 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #13109 `TYPE <- (ID<=1, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #13509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13114 `TYPE <- (CLEAR-G<=12, LENGTH<=30, LOCATION<=3, REL-L<=1) [RHS<=6]` | #13324 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13115 `TYPE <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=3, REL-L<=0) [RHS<=6]` | #13373, #13515 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13318 `TYPE <- (ERECTED<=0, LANES<=0.9, RIVER<=11, T-OR-D<=12) [RHS<=6]` | #13116, #13207, #13261 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #13121 `TYPE <- (LANES<=1.2, LENGTH<=120, MATERIAL<=2, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=6]` | #13513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13122 `TYPE <- (LANES<=0.9, LENGTH<=120, MATERIAL<=4, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=6]` | #13505 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13350 `TYPE <- (LENGTH<=70, LOCATION<=1, REL-L<=0) [RHS<=6]` | #13140, #13260, #13282, #13314, #13430, #13530, #13566, #13638 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13164 `TYPE <- (ERECTED<=12, LENGTH<=60, LOCATION<=12, PURPOSE<=6, T-OR-D<=12) [RHS<=6]` | #13285, #13308, #13326, #13429, #13436, #13460, #13461, #13469, #13472, #13569, #13590 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 6 | #13171 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #13203, #13533, #13553 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #13382 `TYPE <- (LENGTH<=70, LOCATION<=1, MATERIAL<=4) [RHS<=6]` | #13173, #13182, #13602, #13608 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #13181 `TYPE <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=8, PURPOSE<=6) [RHS<=6]` | #13174, #13607 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13397 `TYPE <- (LENGTH<=70, LOCATION<=2, MATERIAL<=4, SPAN<=5) [RHS<=6]` | #13175, #13520 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13247 `TYPE <- (ERECTED<=0, REL-L<=0, RIVER<=9) [RHS<=6]` | #13178, #13179, #13359 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #13380 `TYPE <- (LENGTH<=60, LOCATION<=2, MATERIAL<=4) [RHS<=6]` | #13180, #13606 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13362 `TYPE <- (CLEAR-G<=12, ID<=1, LENGTH<=20, LOCATION<=12) [RHS<=6]` | #13210, #13239 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13312 `TYPE <- (ID<=1, LENGTH<=70, LOCATION<=4, REL-L<=0) [RHS<=6]` | #13211, #13315, #13427, #13564 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13574 `TYPE <- (ERECTED<=7, LENGTH<=20, REL-L<=0) [RHS<=6]` | #13225, #13230, #13231, #13272, #13273, #13333, #13377, #13414, #13416, #13418, #13437, #13456, #13570, #13576, #13587 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13573 `TYPE <- (ERECTED<=3, LENGTH<=60, REL-L<=0) [RHS<=6]` | #13227, #13228 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13243 `TYPE <- (ERECTED<=0, ID<=1, LANES<=1.2) [RHS<=6]` | #13370, #13442, #13508 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #13361 `TYPE <- (CLEAR-G<=12, ID<=1, LENGTH<=70, LOCATION<=4) [RHS<=6]` | #13248, #13277, #13360, #13582, #13599, #13604, #13644 | condizione ridondante × 7 |
| RHS=TYPE, soglia 6 | #13256 `TYPE <- (ID<=2, LANES<=1.2, LOCATION<=0, REL-L<=0, SPAN<=12) [RHS<=6]` | #13441 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13276 `TYPE <- (ID<=1, LENGTH<=70, LOCATION<=12, MATERIAL<=4, RIVER<=11) [RHS<=6]` | #13296, #13506, #13507 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13313 `TYPE <- (ID<=1, LENGTH<=20, LOCATION<=12, REL-L<=0) [RHS<=6]` | #13510 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13364 `TYPE <- (CLEAR-G<=12, ID<=1, LENGTH<=110, LOCATION<=3) [RHS<=6]` | #13634 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13421 `TYPE <- (ID<=1, LENGTH<=20, REL-L<=1, SPAN<=5) [RHS<=6]` | #13365 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13368 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, LOCATION<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=12) [RHS<=6]` | #13369, #13432 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #13392 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=20, RIVER<=11) [RHS<=6]` | #13628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13393 `TYPE <- (ID<=1, LENGTH<=0, PURPOSE<=6, SPAN<=5) [RHS<=6]` | #13422 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13497 `TYPE <- (CLEAR-G<=12, LENGTH<=90, LOCATION<=3, REL-L<=1, SPAN<=3) [RHS<=6]` | #13494, #13495, #13498, #13546 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13522 `TYPE <- (CLEAR-G<=12, ERECTED<=6, LANES<=1.2, LENGTH<=120, RIVER<=1, T-OR-D<=12) [RHS<=6]` | #13523, #13524, #13525 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #13551 `TYPE <- (LANES<=1.2, LENGTH<=70, MATERIAL<=4, RIVER<=1, T-OR-D<=12) [RHS<=6]` | #13618 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13594 `TYPE <- (CLEAR-G<=12, ERECTED<=0, LANES<=1.2, RIVER<=11, T-OR-D<=12) [RHS<=6]` | #13612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13641 `TYPE <- (ID<=1, LENGTH<=110, LOCATION<=4, SPAN<=5) [RHS<=6]` | #13643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13789 `TYPE <- (LANES<=1.2, LENGTH<=120, LOCATION<=4, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=5]` | #13645, #13755 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #13702 `TYPE <- (ERECTED<=0, LANES<=0.9, RIVER<=1, T-OR-D<=12) [RHS<=5]` | #13649, #13680, #13711, #13746, #13759, #13772, #13791, #13810 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13692 `TYPE <- (LANES<=1.2, LENGTH<=90, LOCATION<=4, MATERIAL<=2, REL-L<=1) [RHS<=5]` | #13651, #13659, #13660, #13670, #13703, #13721, #13834 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13652 `TYPE <- (CLEAR-G<=12, LENGTH<=100, LOCATION<=3, MATERIAL<=2, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=5]` | #13731, #13811 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 5 | #13653 `TYPE <- (ERECTED<=12, LENGTH<=70, LOCATION<=6, PURPOSE<=6, REL-L<=1) [RHS<=5]` | #13719 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #13686 `TYPE <- (LANES<=1.2, LENGTH<=70, LOCATION<=1, MATERIAL<=2) [RHS<=5]` | #13658, #13665, #13666, #13667, #13679, #13687, #13688, #13740, #13741, #13744, #13747, #13766, #13788, #13805, #13806, #13819 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 5 | #13701 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=5]` | #13671, #13672, #13676, #13714, #13730, #13742, #13767, #13776, #13777, #13779, #13780, #13792 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 5 | #13787 `TYPE <- (LANES<=1.2, LENGTH<=50, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=1) [RHS<=5]` | #13675, #13677, #13678, #13733, #13774, #13795, #13802 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13694 `TYPE <- (LANES<=0.9, LENGTH<=80, LOCATION<=4, MATERIAL<=4, REL-L<=1) [RHS<=5]` | #13691, #13709, #13763, #13835 | condizione ridondante × 4 |
| RHS=TYPE, soglia 5 | #13700 `TYPE <- (LENGTH<=40, LOCATION<=11, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=5]` | #13729, #13793 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #13707 `TYPE <- (CLEAR-G<=12, ID<=1, LOCATION<=0, MATERIAL<=2, T-OR-D<=12) [RHS<=5]` | #13830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13821 `TYPE <- (LENGTH<=70, LOCATION<=11, PURPOSE<=6, REL-L<=0, RIVER<=11, T-OR-D<=12) [RHS<=5]` | #13708, #13823 | condizione ridondante × 2 |
| RHS=TYPE, soglia 5 | #13712 `TYPE <- (CLEAR-G<=12, LENGTH<=40, LOCATION<=7, PURPOSE<=6, REL-L<=1, RIVER<=11) [RHS<=5]` | #13808 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13727 `TYPE <- (LENGTH<=70, LOCATION<=11, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=11, T-OR-D<=12) [RHS<=5]` | #13822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13732 `TYPE <- (ERECTED<=12, ID<=1, LANES<=0.9, LOCATION<=1, SPAN<=5) [RHS<=5]` | #13801 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #13745 `TYPE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=70, LOCATION<=1, SPAN<=5) [RHS<=5]` | #13757, #13820 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #13748 `TYPE <- (CLEAR-G<=12, ERECTED<=0, LANES<=1.2, RIVER<=1, T-OR-D<=12) [RHS<=5]` | #13786, #13794, #13831 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 4 | #13847 `TYPE <- (ID<=1, LENGTH<=20, PURPOSE<=6, REL-L<=0) [RHS<=4]` | #13839 | condizione ridondante × 1 |
| RHS=TYPE, soglia 4 | #13841 `TYPE <- (LANES<=0.9, LENGTH<=0, REL-L<=0, SPAN<=5) [RHS<=4]` | #13849 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #13881 `TYPE <- (ERECTED<=12, LENGTH<=60, LOCATION<=12, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #13859, #13860, #13887, #13912, #13962, #13969, #13970, #14012, #14018, #14061, #14124, #14135, #14157, #14160, #14162, #14163, #14207, #14232, #14326, #14335, #14336, #14349, #14372, #14394, #14395, #14416, #14417, #14418, #14476, #14478, #14507, #14513, #14581, #14582, #14587, #14604, #14618, #14622, #14708 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=TYPE, soglia 0 | #13867 `TYPE <- (LENGTH<=20, LOCATION<=6, MATERIAL<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #13863, #14118, #14119, #14190, #14237, #14280, #14347, #14556, #14570, #14571, #14632, #14639 | condizione ridondante × 12 |
| RHS=TYPE, soglia 0 | #14052 `TYPE <- (LENGTH<=0, LOCATION<=2, MATERIAL<=2, T-OR-D<=12) [RHS<=0]` | #13868, #13900, #14106, #14121, #14191, #14309 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #14267 `TYPE <- (ID<=1, LANES<=1.2, LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #13873, #14007, #14651 | condizione ridondante × 3 |
| RHS=TYPE, soglia 0 | #13965 `TYPE <- (LENGTH<=20, LOCATION<=6, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #13911, #13976, #14011, #14025, #14066, #14110, #14111, #14112, #14113, #14155, #14195, #14204, #14239, #14246, #14254, #14321, #14322, #14366, #14421, #14425, #14439, #14455, #14460, #14461, #14462, #14484, #14490, #14505, #14554, #14555, #14557, #14607, #14624, #14625, #14626, #14627, #14631, #14643, #14644, #14659, #14674 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #13937 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=0, REL-L<=1) [RHS<=0]` | #14529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #14003 `TYPE <- (CLEAR-G<=12, ERECTED<=6, ID<=1, LENGTH<=100, REL-L<=1, RIVER<=12, SPAN<=5) [RHS<=0]` | #13978 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #14057 `TYPE <- (ERECTED<=3, LENGTH<=10, LOCATION<=2) [RHS<=0]` | #13982, #14141, #14142, #14203, #14275, #14276, #14406, #14409, #14414, #14469, #14470, #14663, #14665, #14672 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #14002 `TYPE <- (CLEAR-G<=12, ERECTED<=6, ID<=1, LENGTH<=120, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=0]` | #14396 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #14177 `TYPE <- (ERECTED<=3, ID<=1, LENGTH<=120, LOCATION<=2) [RHS<=0]` | #14024, #14215, #14404, #14408, #14411, #14415, #14572, #14664 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #14446 `TYPE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #14078 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #14238 `TYPE <- (CLEAR-G<=12, ID<=2, LENGTH<=40, LOCATION<=7, PURPOSE<=6, REL-L<=1, RIVER<=11) [RHS<=0]` | #14606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #14270 `TYPE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=60, LOCATION<=1, SPAN<=5) [RHS<=0]` | #14271, #14435, #14611 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #14642 `TYPE <- (CLEAR-G<=12, ERECTED<=2, LANES<=1.2, LENGTH<=120, RIVER<=11, T-OR-D<=12) [RHS<=0]` | #14652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 4838 | `PURPOSE <- (RIVER<=12) [RHS<=8]` | 512 |
| 4848 | `PURPOSE <- (MATERIAL<=12) [RHS<=8]` | 552 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 70.65%; il minimo è 70.65%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 14711 a 11167 regole riduce il termine quadratico di circa **1.7 volte** ((14711/11167)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 10307 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_70_4/soglia_12/rfd_potate_bridges_70_4_soglia_12.csv`
