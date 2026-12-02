# Potatura semantica delle RFD — bridges_28_3, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_bridges.csv`
- Dataset: `bridges_28_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 14711 |
| RFD dopo il pruning | 12449 |
| RFD rimosse | 2262 |
| Riduzione | 15.4% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 12449 |
| Cluster con più di una RFD | 286 |
| Cluster da una sola RFD | 12163 |
| RFD con donor set vuoto (non fuse) | 12044 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.40x |

## Lettura del risultato

La riduzione è 15.4% (2262 regole su 14711). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 286 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=CLEAR-G, soglia RHS=0. Cluster di 6 regole; rappresentante scelta: #8129 `CLEAR-G <- (LENGTH<=70, LOCATION<=12, MATERIAL<=2, SPAN<=5) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 7996 | `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | 4 | 7 | 0.5714 | 0.1429 | sbilanciata (somma distanze 0.5714 contro 0.2857) |
| 8129 | `CLEAR-G <- (LENGTH<=70, LOCATION<=12, MATERIAL<=2, SPAN<=5) [RHS<=0]` | 4 | 7 | 0.2857 | 0.0000 | **rappresentante** |
| 8148 | `CLEAR-G <- (LENGTH<=70, LOCATION<=12, MATERIAL<=2, RIVER<=12, SPAN<=5) [RHS<=0]` | 5 | 7 | 0.2857 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #8148 ha 5 attributi LHS contro 4 di #8129, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=CLEAR-G, soglia RHS=0. Cluster di 41 regole; rappresentante scelta: #7768 `CLEAR-G <- (LANES<=1.2, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 7768 | `CLEAR-G <- (LANES<=1.2, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | 4 | 3 | 0.0000 | 0.0000 | **rappresentante** |
| 8271 | `CLEAR-G <- (LENGTH<=40, LOCATION<=12, MATERIAL<=2, REL-L<=1) [RHS<=0]` | 4 | 4 | 1.4000 | 0.0000 | sbilanciata (somma distanze 1.4000 contro 0.0000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #7768 ha la somma di distanze minima (0.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #8271 (1.4000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 12 | #2509 `LOCATION <- (CLEAR-G<=12, ERECTED<=4, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=12]` | #2781 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2520 `LOCATION <- (ERECTED<=7, LANES<=1.2, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=12]` | #2555, #2682, #2710, #2776 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #2807 `LOCATION <- (CLEAR-G<=12, ID<=1, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=11]` | #2797, #2816, #2839, #2870, #2874, #2881, #2896, #2899 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2868 `LOCATION <- (ERECTED<=7, LANES<=1.2, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=11]` | #2852, #2910 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2908 `LOCATION <- (CLEAR-G<=12, ERECTED<=4, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #2856 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 11 | #2911 `LOCATION <- (ERECTED<=6, LANES<=1.2, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=11]` | #2873, #2902 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #2912 `LOCATION <- (ERECTED<=6, ID<=1, LANES<=1.2, RIVER<=1, SPAN<=5) [RHS<=11]` | #2915 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #2932 `LOCATION <- (CLEAR-G<=12, ID<=1, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=10]` | #2939, #2958, #2964, #2965, #2970 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 10 | #2963 `LOCATION <- (CLEAR-G<=12, ERECTED<=5, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=10]` | #2938 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 10 | #2949 `LOCATION <- (ERECTED<=7, LANES<=1.2, MATERIAL<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=7) [RHS<=10]` | #2944 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 8 | #4839 `PURPOSE <- (T-OR-D<=12) [RHS<=8]` | #4838, #4840, #4843, #4844, #4845, #4847, #4848 | sbilanciata × 7 |
| RHS=PURPOSE, soglia 7 | #4850 `PURPOSE <- (ERECTED<=6, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=7]` | #4916 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4872 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #4858, #4877, #4878, #4895, #4911, #4915, #4922, #4935, #4936, #4937, #4941, #4953, #4954, #4957, #4968, #4969, #4971, #4978, #4993, #4996, #4999 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 7 | #5014 `PURPOSE <- (ERECTED<=6, LOCATION<=12, SPAN<=3) [RHS<=7]` | #4859, #4931, #4945, #4964 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #4861 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, LOCATION<=12, SPAN<=12) [RHS<=7]` | #4903, #4924, #4967, #4985 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5029 `PURPOSE <- (ERECTED<=1, LENGTH<=120) [RHS<=7]` | #4863, #4864, #4865, #4885, #4889, #4891, #4923, #4946, #4983, #4986, #4989, #4990, #5004, #5005, #5025, #5030 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4867 `PURPOSE <- (LENGTH<=90, LOCATION<=1, TYPE<=4) [RHS<=7]` | #4868, #4870, #4871, #4883, #4884, #4896, #4899, #4904, #4949, #5016 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #4873 `PURPOSE <- (ERECTED<=3, LOCATION<=7, MATERIAL<=4) [RHS<=7]` | #5006 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4874 `PURPOSE <- (ERECTED<=4, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #4879, #4914, #4925, #4926, #4960, #4962, #4963, #4998, #5023 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #4958 `PURPOSE <- (CLEAR-G<=12, ERECTED<=2, LOCATION<=12) [RHS<=7]` | #4875, #4927, #4940, #4970, #4975, #4994, #4995, #5013 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=PURPOSE, soglia 7 | #4880 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=12, REL-L<=0, SPAN<=12) [RHS<=7]` | #5027 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5012 `PURPOSE <- (ERECTED<=6, LOCATION<=9, SPAN<=5) [RHS<=7]` | #4893, #4909, #4961, #5010, #5024 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5028 `PURPOSE <- (ERECTED<=1, SPAN<=5) [RHS<=7]` | #4905 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4910 `PURPOSE <- (ERECTED<=12, MATERIAL<=2, RIVER<=11, SPAN<=12) [RHS<=7]` | #4932 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4942 `PURPOSE <- (CLEAR-G<=12, ERECTED<=1) [RHS<=7]` | #4920, #5020 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4976 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #4921, #4952 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4939 `PURPOSE <- (ERECTED<=4, ID<=1, LOCATION<=9, TYPE<=5) [RHS<=7]` | #5003, #5017 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 6 | #5054 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, TYPE<=7) [RHS<=6]` | #5056, #5058, #5063, #5068 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5136 `PURPOSE <- (ERECTED<=0, ID<=1, LANES<=1.2, MATERIAL<=4) [RHS<=0]` | #5104, #5161, #5164, #5191, #5208, #5239, #5284, #5410, #5460, #5497, #5528, #5583, #5605, #5616, #5667, #5819 | condizione ridondante × 16 |
| RHS=PURPOSE, soglia 0 | #5610 `PURPOSE <- (ERECTED<=12, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=5, T-OR-D<=12) [RHS<=0]` | #5106, #5503, #5505 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #5623 `PURPOSE <- (ERECTED<=11, LOCATION<=1, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #5107, #5108, #5111, #5112, #5127, #5129, #5150, #5151, #5169, #5181, #5182, #5183, #5209, #5213, #5214, #5222, #5224, #5232, #5252, #5253, #5254, #5255, #5281, #5282, #5317, #5318, #5321, #5322, #5323, #5324, #5325, #5372, #5373, #5374, #5405, #5406, #5407, #5408, #5411, #5412, #5414, #5415, #5416, #5442, #5443, #5444, #5445, #5446, #5448, #5449, #5450, #5451, #5462, #5481, #5482, #5483, #5501, #5502, #5504, #5515, #5516, #5517, #5529, #5544, #5555, #5565, #5578, #5585, #5586, #5587, #5588, #5607, #5612, #5614, #5655, #5657, #5659, #5660, #5661, #5715, #5788, #5805, #5806, #5807, #5808, #5809, #5810 | condizione ridondante × 87 |
| RHS=PURPOSE, soglia 0 | #5155 `PURPOSE <- (ERECTED<=2, ID<=1, LANES<=1.2, LOCATION<=4, MATERIAL<=2) [RHS<=0]` | #5115, #5172, #5236, #5237, #5238, #5386, #5469, #5496, #5499, #5510, #5523, #5525, #5526, #5527, #5550, #5646, #5708, #5777, #5778, #5779 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5814 `PURPOSE <- (ID<=1, LENGTH<=90, LOCATION<=0) [RHS<=0]` | #5184, #5291, #5364, #5459, #5577, #5801, #5823 | condizione ridondante × 7 |
| RHS=PURPOSE, soglia 0 | #5467 `PURPOSE <- (CLEAR-G<=12, ERECTED<=0, LANES<=1.2, MATERIAL<=4, REL-L<=12, RIVER<=11) [RHS<=0]` | #5233, #5250, #5307, #5385, #5494, #5495, #5506, #5524, #5547, #5774 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #5375 `PURPOSE <- (ERECTED<=0, ID<=1, MATERIAL<=4, RIVER<=12, TYPE<=7) [RHS<=0]` | #5409, #5472 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6322 `LANES <- (ERECTED<=7, ID<=1, LENGTH<=100, MATERIAL<=4, SPAN<=5) [RHS<=1]` | #6180, #6286, #6438, #6471, #6474, #6518 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6275 `LANES <- (ERECTED<=11, ID<=3, LENGTH<=40, LOCATION<=6) [RHS<=1]` | #6183, #6316, #6317, #6443, #6455, #6457, #6509 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 1 | #6486 `LANES <- (ERECTED<=10, LENGTH<=70, LOCATION<=6, RIVER<=12, T-OR-D<=12) [RHS<=1]` | #6185, #6211, #6212, #6341, #6465, #6467 | condizione ridondante × 6 |
| RHS=LANES, soglia 1 | #6487 `LANES <- (ERECTED<=11, LENGTH<=70, LOCATION<=6, RIVER<=11, T-OR-D<=12) [RHS<=1]` | #6186, #6353, #6466, #6472, #6488, #6526 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6218 `LANES <- (CLEAR-G<=12, ERECTED<=9, LENGTH<=70, LOCATION<=6) [RHS<=1]` | #6220, #6298, #6355, #6426, #6427, #6494 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6262 `LANES <- (CLEAR-G<=12, ID<=1, LENGTH<=40, LOCATION<=4) [RHS<=1]` | #6271, #6404, #6405 | condizione ridondante × 3 |
| RHS=LANES, soglia 1 | #6435 `LANES <- (CLEAR-G<=12, ERECTED<=12, ID<=3, LENGTH<=70, LOCATION<=11, MATERIAL<=4) [RHS<=1]` | #6428, #6492 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #6440 `LANES <- (CLEAR-G<=12, ERECTED<=12, LOCATION<=1, REL-L<=0, SPAN<=5, T-OR-D<=12) [RHS<=1]` | #6453, #6454 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #7317 `LANES <- (CLEAR-G<=12, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #6535, #6582, #6613, #6614, #6639, #6640, #6835, #6903, #7114, #7232, #7262, #7408, #7418, #7462, #7577 | condizione ridondante × 15 |
| RHS=LANES, soglia 0 | #7180 `LANES <- (CLEAR-G<=12, ERECTED<=9, LENGTH<=90, LOCATION<=6, TYPE<=5) [RHS<=0]` | #6560, #6597, #6598, #6609, #6669, #6970, #6971, #6972, #6973, #6975, #7064, #7166, #7167, #7168, #7181, #7182, #7183, #7235, #7238, #7243, #7244, #7245, #7288, #7315, #7373, #7438, #7602, #7703, #7705, #7706 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=LANES, soglia 0 | #6601 `LANES <- (ERECTED<=12, ID<=3, LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=0]` | #6567, #6625, #6641, #6644, #6645, #6647, #6654, #6740, #6760, #6761, #6763, #6842, #6852, #6853, #6854, #6981, #7006, #7008, #7010, #7041, #7042, #7092, #7095, #7103, #7363, #7366, #7519, #7555, #7611, #7727 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 14 |
| RHS=LANES, soglia 0 | #6712 `LANES <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=110, LOCATION<=12, PURPOSE<=6, T-OR-D<=12, TYPE<=4) [RHS<=0]` | #6570, #7236, #7237, #7239, #7344, #7439, #7440, #7441 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #7045 `LANES <- (ERECTED<=7, ID<=1, LENGTH<=100, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #6595, #6618, #6635, #6912, #6963, #7192, #7222, #7353, #7378, #7468, #7497, #7506, #7551, #7574 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #6685 `LANES <- (ERECTED<=1, LENGTH<=110, LOCATION<=12, TYPE<=6) [RHS<=0]` | #6957, #7011, #7014, #7362, #7413, #7452, #7453, #7454, #7512 | condizione ridondante × 9 |
| RHS=LANES, soglia 0 | #6714 `LANES <- (CLEAR-G<=12, ERECTED<=1, ID<=1, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #6734, #6992, #7161, #7162, #7338, #7443 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #6751 `LANES <- (ERECTED<=11, LENGTH<=70, LOCATION<=6, PURPOSE<=7, RIVER<=12, T-OR-D<=12) [RHS<=0]` | #7165, #7719 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #7148 `LANES <- (CLEAR-G<=12, ERECTED<=12, LOCATION<=1, MATERIAL<=2, REL-L<=0, SPAN<=5, T-OR-D<=12) [RHS<=0]` | #6869, #7385, #7407 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #7209 `LANES <- (CLEAR-G<=12, ID<=1, LENGTH<=40, LOCATION<=4, PURPOSE<=7) [RHS<=0]` | #7170, #7171, #7337 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #7447 `LANES <- (ERECTED<=7, LENGTH<=20, TYPE<=5) [RHS<=0]` | #7266, #7268, #7449, #7450, #7496 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #7314 `LANES <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #7299 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #7415 `LANES <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=70, LOCATION<=6, PURPOSE<=7, SPAN<=12) [RHS<=0]` | #7410, #7412, #7487, #7599 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7733 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #7732, #7823, #7830, #7831, #7905, #8045, #8047, #8220, #8221, #8223, #8311, #8335, #8345, #8384, #8388 | condizione ridondante × 13; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7734 `CLEAR-G <- (LENGTH<=40, LOCATION<=7, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #7739, #7759, #7772, #7791, #7807, #7817, #7878, #7900, #7908, #7937, #7957, #7963, #7982, #7992, #7994, #8004, #8058, #8082, #8088, #8100, #8140, #8174, #8199, #8249, #8270, #8288, #8398, #8407 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #7806 `CLEAR-G <- (LANES<=1.2, LENGTH<=0, MATERIAL<=4) [RHS<=0]` | #7735, #7744, #7745, #7746, #7748, #7756, #7762, #7781, #7789, #7795, #7803, #7810, #7819, #7821, #7836, #7837, #7839, #7840, #7847, #7852, #7854, #7856, #7858, #7862, #7869, #7887, #7892, #7893, #7898, #7918, #7928, #7941, #7942, #7943, #7945, #7948, #7952, #7954, #7960, #7985, #7987, #8002, #8007, #8016, #8021, #8023, #8029, #8032, #8038, #8040, #8054, #8061, #8063, #8065, #8070, #8073, #8094, #8102, #8104, #8112, #8128, #8137, #8143, #8144, #8151, #8152, #8156, #8157, #8160, #8190, #8229, #8238, #8251, #8269, #8293, #8294, #8298, #8301, #8304, #8305, #8317, #8319, #8323, #8353, #8354, #8355, #8361, #8369, #8401, #8404, #8405, #8419, #8420, #8421, #8424 | condizione ridondante × 86; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=CLEAR-G, soglia 0 | #7736 `CLEAR-G <- (LENGTH<=120, LOCATION<=1, MATERIAL<=4, TYPE<=6) [RHS<=0]` | #7911, #8086, #8252 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #7737 `CLEAR-G <- (LENGTH<=70, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #7740, #8027, #8074, #8077, #8085, #8090, #8185, #8272, #8330, #8331 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #8111 `CLEAR-G <- (LENGTH<=10, LOCATION<=7, MATERIAL<=2) [RHS<=0]` | #7738, #7886, #7890, #8060, #8114, #8359 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7800 `CLEAR-G <- (ID<=1, LENGTH<=70, SPAN<=5, TYPE<=3) [RHS<=0]` | #7741, #7743, #7767, #7779, #7835, #7860, #7874, #7929, #7947, #7975, #7988, #7989, #8022, #8034, #8053, #8066, #8138, #8155, #8257, #8258, #8260, #8342, #8394, #8418 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #7761 `CLEAR-G <- (ERECTED<=12, LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #7742, #7775, #7793, #7808, #7833, #7879, #7901, #7912, #7927, #7953, #7981, #8003, #8030, #8078, #8087, #8089, #8168, #8175, #8200, #8256, #8273, #8396, #8399 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=CLEAR-G, soglia 0 | #8036 `CLEAR-G <- (ID<=1, LENGTH<=120, LOCATION<=1, REL-L<=1) [RHS<=0]` | #7747, #7760, #8283 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #7750 `CLEAR-G <- (LENGTH<=120, LOCATION<=0, TYPE<=3) [RHS<=0]` | #7804, #7811, #7814, #7959, #8024, #8031, #8141, #8147, #8154, #8375, #8389, #8428 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #8431 `CLEAR-G <- (ERECTED<=11, LENGTH<=0) [RHS<=0]` | #7751, #7757, #7845, #7855, #7857, #7868, #7909, #7984, #7986, #7991, #7993, #8015, #8079, #8099, #8109, #8115, #8159, #8161, #8245, #8337, #8382, #8397, #8400 | condizione ridondante × 23 |
| RHS=CLEAR-G, soglia 0 | #8417 `CLEAR-G <- (ID<=1, LENGTH<=120, LOCATION<=1, SPAN<=5) [RHS<=0]` | #7754, #7802, #8292, #8357 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #7768 `CLEAR-G <- (LANES<=1.2, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #7758, #7770, #7792, #7799, #7812, #7864, #7896, #7903, #7936, #7974, #7995, #8025, #8026, #8041, #8056, #8057, #8075, #8081, #8106, #8125, #8162, #8166, #8186, #8226, #8227, #8231, #8232, #8239, #8242, #8263, #8267, #8271, #8286, #8290, #8291, #8299, #8316, #8321, #8349, #8426 | condizione ridondante × 38; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7763 `CLEAR-G <- (ERECTED<=7, LENGTH<=50, RIVER<=1) [RHS<=0]` | #7764, #7784, #7785, #7815, #7844, #7871, #7913, #7915, #7916, #7939, #7940, #7950, #7951, #7966, #8006, #8019, #8052, #8067, #8095, #8123, #8163, #8165, #8167, #8170, #8173, #8192, #8219, #8255, #8364, #8365, #8367, #8370, #8373 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #7765 `CLEAR-G <- (ERECTED<=5, LENGTH<=70, RIVER<=1) [RHS<=0]` | #7782, #7783, #7788, #7866, #7914, #7923, #7967, #7997, #8001, #8051, #8122, #8146, #8193, #8194, #8196, #8197, #8198, #8213, #8214, #8215, #8217, #8366, #8432 | condizione ridondante × 23 |
| RHS=CLEAR-G, soglia 0 | #8096 `CLEAR-G <- (ERECTED<=12, LENGTH<=40, TYPE<=4) [RHS<=0]` | #7766, #7776, #7805, #7816, #7834, #7870, #7873, #7891, #7902, #7934, #7977, #8005, #8059, #8069, #8097, #8098, #8136, #8153, #8179, #8195, #8233, #8248, #8277, #8278, #8279, #8315, #8327, #8328, #8329, #8356 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #8084 `CLEAR-G <- (LENGTH<=70, LOCATION<=12, REL-L<=0, TYPE<=4) [RHS<=0]` | #7769, #7771, #7790, #7809, #7832, #7863, #7876, #7922, #7935, #7978, #8011, #8076, #8178, #8202, #8222, #8262, #8274, #8284, #8309, #8326, #8332, #8333, #8350, #8351, #8403 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #8207 `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, RIVER<=11, T-OR-D<=12) [RHS<=0]` | #7777 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8008 `CLEAR-G <- (LENGTH<=30, LOCATION<=12, MATERIAL<=2, T-OR-D<=12) [RHS<=0]` | #7778, #7964, #7965, #7971, #8187, #8208, #8212 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #7846 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | #7780, #7798, #7801, #7826, #7865, #7931, #7932, #7970, #7979, #8028, #8048, #8049, #8180, #8181, #8264, #8285 | condizione ridondante × 16 |
| RHS=CLEAR-G, soglia 0 | #8129 `CLEAR-G <- (LENGTH<=70, LOCATION<=12, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #7786, #7996, #8148, #8296, #8348 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #7921 `CLEAR-G <- (ID<=2, LENGTH<=20, MATERIAL<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #7787, #8033, #8071, #8145, #8236, #8406 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #8037 `CLEAR-G <- (ID<=1, LENGTH<=70, LOCATION<=7, REL-L<=0) [RHS<=0]` | #7794, #7825, #7859, #7882, #7910, #7919, #7955, #8080, #8182, #8362 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8250 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #7796, #7820, #7848, #7961, #8265, #8303 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #7925 `CLEAR-G <- (LANES<=1.2, LENGTH<=20, REL-L<=0, RIVER<=11) [RHS<=0]` | #7797, #7813, #7881, #7973, #7980, #8044, #8055, #8117, #8169, #8253, #8385, #8425 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #8336 `CLEAR-G <- (ERECTED<=11, LENGTH<=40, REL-L<=0) [RHS<=0]` | #7822, #7877, #7880, #7924, #7949, #8131, #8246, #8411 | condizione ridondante × 8 |
| RHS=CLEAR-G, soglia 0 | #7849 `CLEAR-G <- (LENGTH<=30, MATERIAL<=4, RIVER<=1, TYPE<=5) [RHS<=0]` | #7824, #7904, #7906, #8046, #8387 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7827 `CLEAR-G <- (ID<=1, LANES<=1.2, LOCATION<=1, SPAN<=5, TYPE<=7) [RHS<=0]` | #7861, #8108, #8312, #8409 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #8402 `CLEAR-G <- (LENGTH<=70, REL-L<=1, SPAN<=3, TYPE<=3) [RHS<=0]` | #7828, #7917, #7920, #7944, #7972, #8201, #8203, #8204, #8205, #8297 | condizione ridondante × 10 |
| RHS=CLEAR-G, soglia 0 | #7829 `CLEAR-G <- (LANES<=1.2, LENGTH<=40, MATERIAL<=4, T-OR-D<=12, TYPE<=6) [RHS<=0]` | #8139, #8206, #8429 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #8017 `CLEAR-G <- (ERECTED<=7, LENGTH<=70, LOCATION<=3) [RHS<=0]` | #7843, #7999, #8000, #8018, #8120, #8121, #8368 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7894 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #8344, #8346 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7895 `CLEAR-G <- (LENGTH<=40, MATERIAL<=4, SPAN<=5, T-OR-D<=12, TYPE<=6) [RHS<=0]` | #7962, #8177 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7958 `CLEAR-G <- (LANES<=1.2, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #7930, #8083 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7933 `CLEAR-G <- (LANES<=0.9, LENGTH<=120, LOCATION<=1, REL-L<=12, TYPE<=7) [RHS<=0]` | #7990, #8012 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #7938 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, RIVER<=11, SPAN<=5, T-OR-D<=12) [RHS<=0]` | #8352, #8383 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #7946 `CLEAR-G <- (ID<=1, LENGTH<=120, LOCATION<=1, MATERIAL<=4) [RHS<=0]` | #8127, #8282, #8392 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7976 `CLEAR-G <- (LANES<=1.2, LOCATION<=1, MATERIAL<=4, REL-L<=12, TYPE<=5) [RHS<=0]` | #8374 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8009 `CLEAR-G <- (LENGTH<=70, LOCATION<=2, MATERIAL<=4, T-OR-D<=12) [RHS<=0]` | #8130 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8010 `CLEAR-G <- (LENGTH<=30, LOCATION<=3, MATERIAL<=4, T-OR-D<=12) [RHS<=0]` | #8176, #8247 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #8171 `CLEAR-G <- (ERECTED<=12, LANES<=1.2, LENGTH<=40, TYPE<=5) [RHS<=0]` | #8039, #8105, #8107, #8126, #8209, #8237, #8320, #8410 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8042 `CLEAR-G <- (ERECTED<=12, LENGTH<=70, MATERIAL<=2, RIVER<=1, T-OR-D<=12) [RHS<=0]` | #8164, #8307 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8062 `CLEAR-G <- (LENGTH<=70, LOCATION<=1, REL-L<=0) [RHS<=0]` | #8072, #8091, #8113, #8132, #8133, #8149, #8150, #8235, #8266, #8322, #8339, #8360, #8377, #8427 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8134 `CLEAR-G <- (ERECTED<=12, LANES<=1.2, LOCATION<=1, TYPE<=5) [RHS<=0]` | #8064, #8183, #8184, #8224, #8343 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8093 `CLEAR-G <- (ERECTED<=3, LENGTH<=70, TYPE<=5) [RHS<=0]` | #8101, #8103, #8110, #8116, #8142, #8189, #8191, #8230, #8268, #8313, #8338, #8391 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8210 `CLEAR-G <- (ID<=1, LENGTH<=70, MATERIAL<=4, RIVER<=1, T-OR-D<=12) [RHS<=0]` | #8308, #8414 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8413 `CLEAR-G <- (ERECTED<=12, LENGTH<=30, REL-L<=12, TYPE<=6) [RHS<=0]` | #8216, #8295 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #8423 `CLEAR-G <- (LANES<=0.9, LENGTH<=30, LOCATION<=1, TYPE<=7) [RHS<=0]` | #8228, #8243, #8318, #8325, #8340, #8358, #8376, #8378, #8379, #8395 | condizione ridondante × 10 |
| RHS=CLEAR-G, soglia 0 | #8280 `CLEAR-G <- (ERECTED<=11, LENGTH<=40, RIVER<=12, TYPE<=5) [RHS<=0]` | #8234, #8241, #8281, #8287, #8372, #8422 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #8259 `CLEAR-G <- (LANES<=1.2, LENGTH<=70, LOCATION<=12, MATERIAL<=4, PURPOSE<=6, T-OR-D<=12) [RHS<=0]` | #8380 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8289 `CLEAR-G <- (LANES<=1.2, LENGTH<=70, LOCATION<=12, MATERIAL<=4, T-OR-D<=12) [RHS<=0]` | #8306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8310 `CLEAR-G <- (LENGTH<=20, REL-L<=0, RIVER<=11, TYPE<=7) [RHS<=0]` | #8334 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8371 `CLEAR-G <- (ERECTED<=12, LENGTH<=70, SPAN<=3, TYPE<=5) [RHS<=0]` | #8412 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8770 `T-OR-D <- (LANES<=1.2, LENGTH<=50, RIVER<=11, TYPE<=5) [RHS<=0]` | #8433, #8509, #8510, #8511, #8512, #8651, #8708, #8709, #8804, #8890, #8921, #8969, #8971, #8972 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8434 `T-OR-D <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8838 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=9, REL-L<=0, TYPE<=4) [RHS<=0]` | #8436, #8438, #8442, #8586, #8791, #8792 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #8587 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=12, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=0]` | #8437, #8687, #8793, #8823, #8824, #8825, #8973, #9003, #9004, #9031, #9033 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8542 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=6, SPAN<=12) [RHS<=0]` | #8443, #8470, #8471, #8472, #8473, #8479, #8491, #8498, #8500, #8564, #8588, #8591, #8618, #8619, #8620, #8621, #8622, #8691, #8750, #8751, #8752, #8753, #8891, #8892, #8893, #8912, #8983, #9032, #9068 | condizione ridondante × 29 |
| RHS=T-OR-D, soglia 0 | #8444 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #8449, #8457, #8710, #8754, #8956 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #8524 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #8450, #8492, #8493, #8505, #8553, #8593, #8610, #8627, #8630, #8631, #8632, #8641, #8642, #8643, #8670, #8672, #8673, #8697, #8700, #8701, #8702, #8761, #8778, #8878, #8966, #8967, #8992, #9006, #9091 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8454 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=4, PURPOSE<=6, REL-L<=12, TYPE<=5) [RHS<=0]` | #8595, #8845, #8993 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8455 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=9, PURPOSE<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #8814 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8456 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=7, PURPOSE<=6, REL-L<=12, TYPE<=4) [RHS<=0]` | #8994 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8705 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=1) [RHS<=0]` | #8458, #8483, #8484, #8486, #8503, #8504, #8522, #8523, #8552, #8606, #8609, #8615, #8626, #8663, #8680, #8720, #8742, #8749, #8757, #8915, #9072, #9073, #9074 | condizione ridondante × 23 |
| RHS=T-OR-D, soglia 0 | #8536 `T-OR-D <- (CLEAR-G<=12, ERECTED<=0, LANES<=1.2, LOCATION<=2) [RHS<=0]` | #8469, #8515, #8516, #8520, #8525, #8526, #8527, #8528, #8537, #8563, #8616, #8686, #8744, #8745, #8786, #8788, #8836, #8911, #8934, #8958, #8959, #8961, #9012, #9037, #9046, #9047, #9102 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=T-OR-D, soglia 0 | #9067 `T-OR-D <- (ERECTED<=3, LOCATION<=12, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #8476, #8490, #8667, #8822, #8848, #8870, #8884 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=T-OR-D, soglia 0 | #8477 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=10, PURPOSE<=6, RIVER<=12, SPAN<=12, TYPE<=4) [RHS<=0]` | #8497, #8596, #9040 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8478 `T-OR-D <- (ID<=1, LANES<=1.2, PURPOSE<=6, REL-L<=1, RIVER<=11, SPAN<=12, TYPE<=4) [RHS<=0]` | #8894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8920 `T-OR-D <- (LANES<=1.2, LENGTH<=120, REL-L<=1, TYPE<=4) [RHS<=0]` | #8485 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #9066 `T-OR-D <- (ERECTED<=4, LOCATION<=9, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #8489 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8740 `T-OR-D <- (CLEAR-G<=12, ID<=1, LENGTH<=10) [RHS<=0]` | #8494, #8495, #8572, #8594, #8684, #8766, #8767, #8846, #8919, #8987 | condizione ridondante × 10 |
| RHS=T-OR-D, soglia 0 | #8677 `T-OR-D <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=120, LOCATION<=12) [RHS<=0]` | #8501, #8502 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8787 `T-OR-D <- (ERECTED<=2, LOCATION<=7, REL-L<=1, TYPE<=4) [RHS<=0]` | #8521, #8864, #9069, #9103 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8860 `T-OR-D <- (LANES<=1.2, LENGTH<=50, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #8529, #8682, #8970 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8531 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=0) [RHS<=0]` | #9056 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8624 `T-OR-D <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=0]` | #8539, #8660, #8683 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8546 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=12, SPAN<=3, TYPE<=4) [RHS<=0]` | #8798, #8799, #8868 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8768 `T-OR-D <- (LANES<=1.2, LENGTH<=120, RIVER<=1, TYPE<=5) [RHS<=0]` | #8548, #8583, #8584, #8826, #8862, #8902, #8904, #8945, #9100 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8557 `T-OR-D <- (ERECTED<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=0]` | #8560, #8589, #8590, #8658, #8665, #8692, #8693, #8812, #8813, #8861, #8948, #8984 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8561 `T-OR-D <- (CLEAR-G<=12, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #8659, #8734, #8834, #8935, #9057 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #8571 `T-OR-D <- (ERECTED<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #8617, #8647, #8649, #8772, #8886, #8962, #8975, #8977, #9025, #9026, #9036, #9048 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #8739 `T-OR-D <- (LANES<=1.2, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #8585, #8681, #8694, #8743, #8805, #8827, #8880, #8881, #8882, #8903, #8999, #9075 | condizione ridondante × 12 |
| RHS=T-OR-D, soglia 0 | #8601 `T-OR-D <- (LENGTH<=40, LOCATION<=12, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #8931, #8986 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8703 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #8623, #8863 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #9083 `T-OR-D <- (CLEAR-G<=12, LENGTH<=20, TYPE<=4) [RHS<=0]` | #8625, #9084 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8637 `T-OR-D <- (LANES<=1.2, LOCATION<=0, REL-L<=1, SPAN<=12) [RHS<=0]` | #8815, #8853 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8653 `T-OR-D <- (LENGTH<=0, TYPE<=4) [RHS<=0]` | #8644, #8656, #8801, #8840, #8991, #9062 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #8645 `T-OR-D <- (ERECTED<=2, ID<=1, LANES<=1.2, RIVER<=11, SPAN<=12, TYPE<=4) [RHS<=0]` | #8779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9064 `T-OR-D <- (ERECTED<=1, ID<=1, LANES<=1.2, REL-L<=0, TYPE<=4) [RHS<=0]` | #8646, #9050 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8650 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=7, REL-L<=1, TYPE<=5) [RHS<=0]` | #8657, #8889 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8944 `T-OR-D <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, LOCATION<=12, TYPE<=5) [RHS<=0]` | #8678, #8679 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8988 `T-OR-D <- (CLEAR-G<=12, ID<=2, LENGTH<=30, TYPE<=4) [RHS<=0]` | #8704 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8755 `T-OR-D <- (CLEAR-G<=12, LENGTH<=40, LOCATION<=2, SPAN<=5) [RHS<=0]` | #9065 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8785 `T-OR-D <- (CLEAR-G<=12, ID<=1, LENGTH<=40, LOCATION<=12) [RHS<=0]` | #8918, #8982, #9085 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8796 `T-OR-D <- (CLEAR-G<=12, LENGTH<=30, SPAN<=5, TYPE<=5) [RHS<=0]` | #9043 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8899 `T-OR-D <- (ERECTED<=1, LANES<=1.2, SPAN<=5, TYPE<=4) [RHS<=0]` | #8797, #8923, #9027 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8803 `T-OR-D <- (ERECTED<=0, ID<=1, LANES<=1.2, TYPE<=4) [RHS<=0]` | #8885, #8913, #9002, #9013, #9039 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8820 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=2, SPAN<=5) [RHS<=0]` | #9058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9044 `T-OR-D <- (CLEAR-G<=12, LENGTH<=30, RIVER<=12, TYPE<=4) [RHS<=0]` | #8828 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8859 `T-OR-D <- (LANES<=1.2, LENGTH<=40, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #9045 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8960 `T-OR-D <- (ERECTED<=3, LOCATION<=7, SPAN<=5, TYPE<=4) [RHS<=0]` | #8865, #9076 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8905 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=3, SPAN<=5, TYPE<=6) [RHS<=0]` | #8946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #9107 `MATERIAL <- (T-OR-D<=12) [RHS<=5]` | #9108, #9111 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #9119 `MATERIAL <- (CLEAR-G<=12, ID<=1, LOCATION<=2) [RHS<=5]` | #9116 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #9123 `MATERIAL <- (ERECTED<=6, RIVER<=1) [RHS<=5]` | #9122 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9145 `MATERIAL <- (ERECTED<=12, LENGTH<=120, LOCATION<=7, PURPOSE<=6, REL-L<=12) [RHS<=3]` | #9126, #9139, #9140, #9154, #9164, #9268, #9287, #9306, #9333, #9352, #9355, #9373, #9375, #9376, #9396, #9398, #9446 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=MATERIAL, soglia 3 | #9278 `MATERIAL <- (ERECTED<=7, LENGTH<=80, LOCATION<=6) [RHS<=3]` | #9129, #9143, #9153, #9161, #9162, #9165, #9171, #9173, #9175, #9176, #9182, #9183, #9185, #9190, #9199, #9200, #9206, #9207, #9221, #9230, #9232, #9234, #9235, #9247, #9248, #9249, #9250, #9251, #9252, #9255, #9257, #9260, #9263, #9267, #9271, #9284, #9298, #9305, #9320, #9335, #9341, #9342, #9343, #9349, #9354, #9380, #9381, #9382, #9385, #9386, #9387, #9403, #9405, #9413, #9415, #9417, #9418, #9420, #9422, #9430, #9435, #9436, #9448, #9457, #9458, #9462, #9467, #9469, #9479, #9480, #9487, #9488, #9489, #9520, #9523, #9528, #9531, #9532, #9536 | condizione ridondante × 76; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #9217 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #9141, #9159, #9423, #9425 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #9277 `MATERIAL <- (ERECTED<=4, LENGTH<=80, LOCATION<=10) [RHS<=3]` | #9148, #9152, #9160, #9167, #9168, #9169, #9179, #9180, #9184, #9186, #9187, #9191, #9204, #9229, #9236, #9244, #9246, #9264, #9265, #9266, #9270, #9285, #9286, #9289, #9297, #9303, #9304, #9309, #9316, #9322, #9334, #9350, #9351, #9353, #9356, #9357, #9359, #9360, #9378, #9379, #9391, #9392, #9402, #9404, #9419, #9443, #9444, #9466, #9472, #9491, #9497, #9504, #9524, #9525, #9535, #9537 | condizione ridondante × 53; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #9310 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=6, SPAN<=3) [RHS<=3]` | #9177, #9416 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9201 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #9282, #9307, #9367, #9368, #9369, #9370, #9414, #9421, #9461, #9473, #9478, #9485, #9500, #9526 | condizione ridondante × 14 |
| RHS=MATERIAL, soglia 3 | #9208 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #9219, #9231, #9347, #9384, #9424 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9269 `MATERIAL <- (LANES<=1.2, LENGTH<=120, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=3]` | #9226, #9261, #9275, #9326, #9330, #9345, #9346, #9383, #9407, #9511, #9518, #9519 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #9437 `MATERIAL <- (LANES<=1.2, LENGTH<=120, LOCATION<=11, PURPOSE<=6, REL-L<=0) [RHS<=3]` | #9237, #9253, #9371, #9389, #9438, #9445 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9239 `MATERIAL <- (LANES<=1.2, LENGTH<=120, LOCATION<=11, REL-L<=0, TYPE<=7) [RHS<=3]` | #9240, #9276, #9411, #9412, #9484 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9406 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, PURPOSE<=6, RIVER<=11, SPAN<=3) [RHS<=3]` | #9254, #9492 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9296 `MATERIAL <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120) [RHS<=3]` | #9506 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9336 `MATERIAL <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6, REL-L<=12, TYPE<=7) [RHS<=3]` | #9348, #9408, #9442, #9493 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9508 `MATERIAL <- (CLEAR-G<=12, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=3, TYPE<=7) [RHS<=3]` | #9365, #9509 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9741 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #9546, #9575, #9576, #9613, #9648, #9777, #9788, #9790, #9820, #9858, #9878, #9891, #9896, #9926, #9943, #9968, #10046, #10047, #10065, #10074, #10129, #10130, #10190, #10199, #10248 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=MATERIAL, soglia 0 | #9555 `MATERIAL <- (ERECTED<=1, LENGTH<=110, SPAN<=3) [RHS<=0]` | #9550, #9556, #9562, #9574, #9578, #9588, #9594, #9599, #9609, #9619, #9623, #9628, #9640, #9656, #9660, #9673, #9679, #9683, #9684, #9690, #9693, #9694, #9695, #9696, #9697, #9701, #9706, #9707, #9708, #9709, #9716, #9717, #9719, #9731, #9732, #9733, #9737, #9744, #9746, #9758, #9759, #9760, #9763, #9768, #9803, #9808, #9810, #9814, #9815, #9824, #9827, #9831, #9836, #9837, #9857, #9862, #9863, #9869, #9871, #9883, #9889, #9890, #9893, #9895, #9911, #9914, #9931, #9945, #9959, #9969, #9978, #9979, #9984, #9993, #10002, #10005, #10012, #10014, #10015, #10016, #10032, #10040, #10042, #10043, #10080, #10082, #10085, #10089, #10096, #10097, #10108, #10110, #10112, #10124, #10140, #10148, #10149, #10151, #10170, #10171, #10172, #10174, #10176, #10177, #10178, #10185, #10192, #10193, #10197, #10200, #10210, #10211, #10213, #10215, #10223, #10233, #10235, #10236, #10237, #10243, #10252, #10259, #10275, #10276, #10278, #10290, #10295, #10296, #10297, #10298 | condizione ridondante × 124; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=MATERIAL, soglia 0 | #9864 `MATERIAL <- (ERECTED<=3, LENGTH<=80, LOCATION<=7) [RHS<=0]` | #9565, #9566, #9579, #9581, #9596, #9600, #9602, #9603, #9615, #9630, #9632, #9657, #9662, #9674, #9675, #9680, #9703, #9769, #9770, #9772, #9773, #9804, #9806, #9807, #9809, #9841, #9842, #9846, #9847, #9848, #9851, #9870, #9884, #9888, #9894, #9897, #9899, #9901, #9906, #9908, #9921, #9922, #9924, #9941, #9996, #9998, #10007, #10011, #10023, #10031, #10033, #10038, #10041, #10052, #10075, #10092, #10094, #10095, #10111, #10113, #10115, #10157, #10179, #10203, #10221, #10227, #10229, #10232, #10234, #10240, #10241, #10245, #10262, #10293, #10302 | condizione ridondante × 71; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #9834 `MATERIAL <- (CLEAR-G<=12, ERECTED<=4, LENGTH<=110, PURPOSE<=6) [RHS<=0]` | #9595, #9598, #9601, #9678, #9885, #9903, #9963, #9997, #10006, #10025, #10100, #10116, #10159, #10216, #10224, #10244, #10272, #10301 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #9775 `MATERIAL <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=80, REL-L<=1, SPAN<=5) [RHS<=0]` | #9611, #9636, #9637, #9776, #9779, #9787, #9859, #9902, #10017, #10117, #10219 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #9624 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=4, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #10138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9627 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, LOCATION<=6, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #10134 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9651 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #9711, #9712, #9725, #9750, #9751, #9757, #9764, #9765, #9792, #9821, #9823, #9835, #9850, #9879, #9925, #9965, #9966, #9973, #9974, #10063, #10064, #10086, #10087, #10133, #10247, #10282, #10283, #10284, #10285 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9789 `MATERIAL <- (LANES<=1.2, LENGTH<=120, LOCATION<=4, REL-L<=12, TYPE<=4) [RHS<=0]` | #9713, #9752, #9928, #10059, #10070 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #9819 `MATERIAL <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=80, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #9778, #9782, #9964, #10045, #10053, #10061, #10154, #10167, #10220, #10264 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9801 `MATERIAL <- (LANES<=1.2, LENGTH<=120, REL-L<=12, SPAN<=5, TYPE<=3) [RHS<=0]` | #9838, #9860, #10048, #10194 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10385 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #10315, #10318, #10319, #10338, #10339, #10340, #10387, #10427 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10316 `SPAN <- (CLEAR-G<=12, LANES<=0.9, LOCATION<=0, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #10329, #10366, #10386, #10412, #10487, #10505 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #10355 `SPAN <- (ERECTED<=12, ID<=1, LENGTH<=90) [RHS<=6]` | #10327, #10444 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10330 `SPAN <- (LENGTH<=40, PURPOSE<=6, RIVER<=11) [RHS<=6]` | #10357, #10375, #10517 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10392 `SPAN <- (ERECTED<=1, LOCATION<=5, PURPOSE<=3, REL-L<=0, T-OR-D<=12) [RHS<=6]` | #10332, #10382, #10383, #10483 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #10334 `SPAN <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #10353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10335 `SPAN <- (ERECTED<=3, ID<=1, LANES<=1.2, MATERIAL<=2, PURPOSE<=6, REL-L<=12, RIVER<=11) [RHS<=6]` | #10445 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10523 `SPAN <- (ERECTED<=3, LENGTH<=90) [RHS<=6]` | #10336, #10516 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10524 `SPAN <- (ERECTED<=9, LENGTH<=80) [RHS<=6]` | #10337, #10356 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10458 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #10341 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10351 `SPAN <- (ERECTED<=6, LANES<=1.2, LOCATION<=3, PURPOSE<=6, RIVER<=12, T-OR-D<=12) [RHS<=6]` | #10406, #10460 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10354 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=11) [RHS<=6]` | #10358, #10482, #10520 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #10359 `SPAN <- (ERECTED<=2, ID<=1, LANES<=1.2, PURPOSE<=6, REL-L<=12, RIVER<=11) [RHS<=6]` | #10457 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10381 `SPAN <- (CLEAR-G<=12, LOCATION<=0, PURPOSE<=5, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #10425 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10390 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=12) [RHS<=6]` | #10504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10391 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=12, T-OR-D<=12) [RHS<=6]` | #10467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10419 `SPAN <- (ID<=1, LOCATION<=3, MATERIAL<=2, PURPOSE<=3, REL-L<=0, RIVER<=11) [RHS<=6]` | #10399, #10446, #10447, #10480 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #10424 `SPAN <- (ERECTED<=4, ID<=1, LANES<=1.2, PURPOSE<=6, RIVER<=11, T-OR-D<=12, TYPE<=5) [RHS<=6]` | #10486 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10428 `SPAN <- (LENGTH<=20, LOCATION<=2) [RHS<=6]` | #10481, #10512 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10443 `SPAN <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=12) [RHS<=6]` | #10448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10451 `SPAN <- (LANES<=0.9, LOCATION<=0, MATERIAL<=2, T-OR-D<=12) [RHS<=6]` | #10453, #10489 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10522 `SPAN <- (ERECTED<=1, LENGTH<=120) [RHS<=6]` | #10515 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #10637 `SPAN <- (ERECTED<=1, LENGTH<=120, LOCATION<=12, TYPE<=6) [RHS<=0]` | #10834, #10876 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #10676 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=12, T-OR-D<=12) [RHS<=0]` | #10819, #10902 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10947 `REL-L <- (CLEAR-G<=12, LENGTH<=10, RIVER<=11) [RHS<=2]` | #10964 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10950 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11037 `REL-L <- (ERECTED<=12, ID<=1, SPAN<=5, TYPE<=4) [RHS<=2]` | #10951, #10952, #10971, #10981, #10999, #11121, #11176, #11189 | condizione ridondante × 8 |
| RHS=REL-L, soglia 2 | #11136 `REL-L <- (ERECTED<=8, LOCATION<=12, PURPOSE<=6, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #10953, #10954, #11084, #11190 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #10963 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #10965, #11113 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10967 `REL-L <- (ERECTED<=7, LENGTH<=70, RIVER<=11) [RHS<=2]` | #10980, #11053, #11080, #11081, #11082, #11091, #11145, #11154, #11155, #11163, #11196, #11209 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11066 `REL-L <- (LENGTH<=30, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #10972, #10974, #10995, #10996, #11028, #11073, #11086, #11104 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10982 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=2]` | #11128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11020 `REL-L <- (ERECTED<=12, SPAN<=5, TYPE<=4) [RHS<=2]` | #10984, #10990, #10991, #11138, #11157 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #10987 `REL-L <- (ERECTED<=8, ID<=1, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11010, #11087, #11233 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #10988 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=12, T-OR-D<=12, TYPE<=7) [RHS<=2]` | #11003, #11074, #11203 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11018 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=11, SPAN<=12) [RHS<=2]` | #10992, #11023, #11063, #11214, #11222 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11046 `REL-L <- (ERECTED<=2, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=2]` | #10993, #11011, #11106, #11223 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #10994 `REL-L <- (ERECTED<=8, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11188 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11031 `REL-L <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #10997 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11009 `REL-L <- (ERECTED<=2, LOCATION<=12, PURPOSE<=6, SPAN<=12) [RHS<=2]` | #11014, #11097, #11231 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #11019 `REL-L <- (CLEAR-G<=12, ERECTED<=6, ID<=1, LOCATION<=12, T-OR-D<=12) [RHS<=2]` | #11116, #11182 | sbilanciata × 2 |
| RHS=REL-L, soglia 2 | #11038 `REL-L <- (CLEAR-G<=12, LENGTH<=70, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #11201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11079 `REL-L <- (CLEAR-G<=12, ERECTED<=12, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11039, #11174, #11175, #11180 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11041 `REL-L <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #11042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11043 `REL-L <- (LANES<=1.2, LENGTH<=70, LOCATION<=12, MATERIAL<=4) [RHS<=2]` | #11177, #11185, #11194, #11195 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11129 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=12) [RHS<=2]` | #11056, #11057, #11117 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11061 `REL-L <- (ID<=1, LANES<=1.2, LOCATION<=3, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11059, #11178 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11216 `REL-L <- (CLEAR-G<=12, LENGTH<=70, RIVER<=11, TYPE<=5) [RHS<=2]` | #11062, #11085, #11159, #11197, #11235 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #11229 `REL-L <- (ERECTED<=2, LOCATION<=4, SPAN<=12) [RHS<=2]` | #11064 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11127 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=110, LOCATION<=12) [RHS<=2]` | #11065, #11202, #11230 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11130 `REL-L <- (CLEAR-G<=12, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #11067, #11131, #11172, #11236 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11075 `REL-L <- (ERECTED<=12, ID<=1, MATERIAL<=4, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11151, #11173 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11096 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #11078, #11107, #11207, #11208 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #11093 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=120, RIVER<=11, SPAN<=5) [RHS<=2]` | #11150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11105 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=11, SPAN<=12) [RHS<=2]` | #11227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11109 `REL-L <- (CLEAR-G<=12, LANES<=1.2, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11119 `REL-L <- (LANES<=1.2, LOCATION<=0, MATERIAL<=4) [RHS<=2]` | #11148 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11143 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, RIVER<=11) [RHS<=2]` | #11226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11192 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=12) [RHS<=2]` | #11160, #11164, #11228 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11210 `REL-L <- (ERECTED<=8, PURPOSE<=6, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11171 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11318 `REL-L <- (CLEAR-G<=12, ERECTED<=12, ID<=1, PURPOSE<=5, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=1]` | #11249, #11310, #11311, #11399, #11409, #11598 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11253 `REL-L <- (CLEAR-G<=12, ERECTED<=12, ID<=1, LANES<=1.2, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=1]` | #11569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11289 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=6, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11262, #11273, #11274, #11275, #11276, #11277, #11309, #11350, #11377, #11395, #11411, #11415, #11437, #11485, #11513, #11542, #11609, #11656 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11642 `REL-L <- (ERECTED<=11, LOCATION<=1, TYPE<=4) [RHS<=1]` | #11278, #11306, #11596 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #11287 `REL-L <- (ERECTED<=12, ID<=1, LOCATION<=3, T-OR-D<=12, TYPE<=4) [RHS<=1]` | #11316, #11392, #11410, #11414, #11438, #11486, #11514, #11543, #11651, #11658 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #11288 `REL-L <- (ERECTED<=4, ID<=1, LOCATION<=4, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11332, #11349, #11359, #11361, #11362, #11394, #11407, #11413, #11425, #11436, #11484, #11497, #11519, #11566, #11606, #11655, #11704 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11290 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=2, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11378, #11471, #11611, #11639 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11312 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #11313, #11314, #11330, #11331, #11439, #11440, #11669 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11618 `REL-L <- (ERECTED<=5, ID<=1, PURPOSE<=5, RIVER<=11, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11319, #11408, #11567, #11599, #11620 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11666 `REL-L <- (ERECTED<=11, LOCATION<=0) [RHS<=1]` | #11323, #11643 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11583 `REL-L <- (ERECTED<=1, ID<=1, LANES<=1.2, LOCATION<=4, SPAN<=12) [RHS<=1]` | #11360, #11393, #11404, #11412, #11424, #11466, #11488, #11516, #11654, #11661 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11588 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=1, TYPE<=5) [RHS<=1]` | #11379, #11610, #11677 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #11650 `REL-L <- (ERECTED<=12, ID<=1, LOCATION<=3, SPAN<=12, TYPE<=4) [RHS<=1]` | #11427, #11470, #11472, #11496, #11517, #11657 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11444 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=1]` | #11487, #11515, #11545, #11652, #11660 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #11762 `REL-L <- (ERECTED<=12, LOCATION<=0, MATERIAL<=4) [RHS<=0]` | #11724, #11870, #12096, #12097, #12314, #12428, #12430, #12509, #12521 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #11813 `REL-L <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #11730, #11790, #11814, #11853, #11854, #11981, #11983, #11984, #12281, #12282, #12283, #12340, #12376, #12377, #12444, #12445, #12537 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #11738 `REL-L <- (ERECTED<=7, ID<=1, LANES<=1.2, LOCATION<=2, MATERIAL<=2, T-OR-D<=12) [RHS<=0]` | #11742, #11806, #11807, #12212, #12213 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #11741 `REL-L <- (ERECTED<=7, ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=4, T-OR-D<=12) [RHS<=0]` | #11783, #12197, #12309, #12438 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #11964 `REL-L <- (ERECTED<=12, ID<=1, LOCATION<=0) [RHS<=0]` | #11804, #12391, #12415, #12447 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #12138 `REL-L <- (CLEAR-G<=12, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #12426 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #12198 `REL-L <- (ERECTED<=12, ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=4, RIVER<=11, TYPE<=4) [RHS<=0]` | #12307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #12557 `TYPE <- (ERECTED<=6, LOCATION<=12) [RHS<=8]` | #12574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #12559 `TYPE <- (T-OR-D<=12) [RHS<=8]` | #12562, #12575 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #12566 `TYPE <- (ERECTED<=12, ID<=2, LOCATION<=12) [RHS<=8]` | #12573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #12570 `TYPE <- (CLEAR-G<=12, ID<=1, LOCATION<=2) [RHS<=8]` | #12567 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12823 `TYPE <- (CLEAR-G<=12, ID<=1, LENGTH<=100, LOCATION<=11) [RHS<=7]` | #12576, #12732, #12783, #12784, #12813, #12824, #12855, #12866, #12970, #12987, #13018 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 7 | #12815 `TYPE <- (LANES<=1.2, LOCATION<=0, MATERIAL<=2) [RHS<=7]` | #12579, #12646, #12679, #12687, #12700, #12832, #12942, #13004 | condizione ridondante × 8 |
| RHS=TYPE, soglia 7 | #12590 `TYPE <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=70, RIVER<=11) [RHS<=7]` | #12600, #12601, #12604, #12614, #12615, #12617, #12618, #12633, #12635, #12663, #12664, #12671, #12673, #12674, #12675, #12685, #12692, #12696, #12701, #12726, #12733, #12749, #12751, #12752, #12778, #12782, #12806, #12807, #12817, #12828, #12829, #12833, #12862, #12901, #12907, #12908, #12909, #12915, #12920, #12921, #12943, #12947, #12966, #12968, #13013, #13027 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 13 |
| RHS=TYPE, soglia 7 | #12593 `TYPE <- (CLEAR-G<=12, LENGTH<=30, LOCATION<=8) [RHS<=7]` | #12808 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12865 `TYPE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=100, LOCATION<=12, REL-L<=1) [RHS<=7]` | #12641 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12936 `TYPE <- (LENGTH<=100, LOCATION<=12, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #12672, #12723 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12690 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=8, PURPOSE<=6) [RHS<=7]` | #12684 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12924 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=100, LOCATION<=12, PURPOSE<=6) [RHS<=7]` | #12952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13362 `TYPE <- (CLEAR-G<=12, ID<=1, LENGTH<=20, LOCATION<=12) [RHS<=6]` | #13031, #13043, #13294, #13295, #13351, #13392, #13570, #13582, #13603, #13618, #13628, #13634 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #13056 `TYPE <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=20, RIVER<=11) [RHS<=6]` | #13039, #13040, #13051, #13052, #13220, #13259, #13423, #13424, #13426, #13428, #13429, #13435, #13436, #13445, #13447, #13569, #13635 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13109 `TYPE <- (ID<=1, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #13044, #13087, #13256, #13275, #13301, #13302, #13346, #13375, #13376, #13441, #13509, #13599 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13646 `TYPE <- (ID<=1, LANES<=1.2, LOCATION<=0, MATERIAL<=2) [RHS<=5]` | #13647, #13707, #13740, #13743, #13749, #13803, #13830 | condizione ridondante × 7 |
| RHS=TYPE, soglia 5 | #13651 `TYPE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=80, REL-L<=1, RIVER<=1, T-OR-D<=12) [RHS<=5]` | #13703 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #13859 `TYPE <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=40, LOCATION<=12, PURPOSE<=7, REL-L<=1) [RHS<=0]` | #13860, #14043, #14199, #14438 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #14060 `TYPE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=0, REL-L<=1, RIVER<=11) [RHS<=0]` | #13863, #13877, #13878, #13940, #13962, #13981, #14012, #14044, #14079, #14154, #14166, #14237, #14298, #14327, #14632 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 4843 | `PURPOSE <- (SPAN<=12) [RHS<=8]` | 174 |
| 4846 | `PURPOSE <- (LOCATION<=12) [RHS<=8]` | 125 |

Copertura: Cov(A→B) = 59.41%, Cov(B→A) = 100.00%; il minimo è 59.41%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 14711 a 12449 regole riduce il termine quadratico di circa **1.4 volte** ((14711/12449)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 12044 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_28_3/soglia_12/rfd_potate_bridges_28_3_soglia_12.csv`
