# Potatura semantica delle RFD — bridges_28_2, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_bridges.csv`
- Dataset: `bridges_28_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 14711 |
| RFD dopo il pruning | 12677 |
| RFD rimosse | 2034 |
| Riduzione | 13.8% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 12677 |
| Cluster con più di una RFD | 316 |
| Cluster da una sola RFD | 12361 |
| RFD con donor set vuoto (non fuse) | 12151 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.35x |

## Lettura del risultato

La riduzione è 13.8% (2034 regole su 14711). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 316 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 8 regole; rappresentante scelta: #4858 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, RIVER<=11, T-OR-D<=12) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4858 | `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, RIVER<=11, T-OR-D<=12) [RHS<=7]` | 4 | 19 | 0.2967 | 0.0000 | **rappresentante** |
| 4895 | `PURPOSE <- (ERECTED<=3, RIVER<=11, SPAN<=12, TYPE<=7) [RHS<=7]` | 4 | 11 | 0.9231 | 0.1538 | sbilanciata (somma distanze 0.9231 contro 0.2967) |
| 4963 | `PURPOSE <- (CLEAR-G<=12, ERECTED<=4, MATERIAL<=2, RIVER<=11, T-OR-D<=12) [RHS<=7]` | 5 | 19 | 0.2967 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #4963 ha 5 attributi LHS contro 4 di #4858, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 12 regole; rappresentante scelta: #8455 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=9, PURPOSE<=6, REL-L<=1, TYPE<=4) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 8455 | `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=9, PURPOSE<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | 6 | 7 | 0.3429 | 0.0000 | **rappresentante** |
| 8456 | `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=7, PURPOSE<=6, REL-L<=12, TYPE<=4) [RHS<=0]` | 6 | 6 | 1.8286 | 0.1429 | sbilanciata (somma distanze 1.8286 contro 0.3429) |
| 8994 | `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=7, PURPOSE<=6, SPAN<=12, TYPE<=4) [RHS<=0]` | 6 | 4 | 2.0000 | 0.2000 | sbilanciata (somma distanze 2.0000 contro 0.3429) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #8455 ha la somma di distanze minima (0.3429). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #8994 (2.0000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=PURPOSE, soglia 8 | #4843 `PURPOSE <- (SPAN<=12) [RHS<=8]` | #4838, #4839, #4840, #4844, #4845, #4847, #4848 | sbilanciata × 7 |
| RHS=PURPOSE, soglia 7 | #4850 `PURPOSE <- (ERECTED<=6, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=7]` | #4935, #4937, #5017 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4851 `PURPOSE <- (ERECTED<=3, REL-L<=0, RIVER<=11, SPAN<=12) [RHS<=7]` | #4988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4897 `PURPOSE <- (LENGTH<=20, LOCATION<=12, MATERIAL<=2) [RHS<=7]` | #4852, #4900, #4934, #4947, #4973, #4992 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4856 `PURPOSE <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=120, TYPE<=5) [RHS<=7]` | #4912 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4858 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, RIVER<=11, T-OR-D<=12) [RHS<=7]` | #4895, #4911, #4922, #4962, #4963, #4998, #4999 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #5014 `PURPOSE <- (ERECTED<=6, LOCATION<=12, SPAN<=3) [RHS<=7]` | #4859, #4931, #4945, #4964 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #4985 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, LOCATION<=12, T-OR-D<=12) [RHS<=7]` | #4861, #4903, #4924, #4967 | sbilanciata × 4 |
| RHS=PURPOSE, soglia 7 | #4979 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #4862, #4972, #5008 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #4863 `PURPOSE <- (ERECTED<=3, LENGTH<=120, SPAN<=5) [RHS<=7]` | #4980, #4997 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4865 `PURPOSE <- (ERECTED<=6, LENGTH<=120, SPAN<=3) [RHS<=7]` | #4891, #4986 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #5030 `PURPOSE <- (ERECTED<=2, LENGTH<=80) [RHS<=7]` | #4869 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4978 `PURPOSE <- (ERECTED<=3, LOCATION<=9, TYPE<=7) [RHS<=7]` | #4872, #4874, #4960 | sbilanciata × 3 |
| RHS=PURPOSE, soglia 7 | #4875 `PURPOSE <- (ERECTED<=2, LOCATION<=12, MATERIAL<=2) [RHS<=7]` | #4958, #4975, #5013 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4877 `PURPOSE <- (ERECTED<=3, ID<=1, RIVER<=11, T-OR-D<=12) [RHS<=7]` | #4936, #4954 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4878 `PURPOSE <- (ERECTED<=3, LOCATION<=9, MATERIAL<=4, RIVER<=11) [RHS<=7]` | #4879, #4914, #5006 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #5000 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=9, REL-L<=0) [RHS<=7]` | #4880, #5001 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4881 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #4916, #4918, #4919 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #5024 `PURPOSE <- (ERECTED<=6, RIVER<=11, SPAN<=3) [RHS<=7]` | #4893, #4909, #4961, #5010 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #4921 `PURPOSE <- (ERECTED<=4, RIVER<=11, T-OR-D<=12, TYPE<=5) [RHS<=7]` | #4894, #5003 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4902 `PURPOSE <- (ERECTED<=4, LOCATION<=12, T-OR-D<=12, TYPE<=5) [RHS<=7]` | #4965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4915 `PURPOSE <- (ERECTED<=2, RIVER<=11, TYPE<=7) [RHS<=7]` | #4925, #4957 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #4942 `PURPOSE <- (CLEAR-G<=12, ERECTED<=1) [RHS<=7]` | #4920, #5020 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4926 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, ID<=1, LOCATION<=9) [RHS<=7]` | #4941, #4968, #4969 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #4927 `PURPOSE <- (CLEAR-G<=12, ERECTED<=2, ID<=1, LOCATION<=12) [RHS<=7]` | #4940, #4970, #4994 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #5026 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #4956 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #5029 `PURPOSE <- (ERECTED<=1, LENGTH<=120) [RHS<=7]` | #4989, #5004 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #5110 `PURPOSE <- (ERECTED<=0, MATERIAL<=4, REL-L<=12, RIVER<=12, TYPE<=5) [RHS<=0]` | #5640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5557 `PURPOSE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=0, RIVER<=11) [RHS<=0]` | #5124, #5125, #5531, #5532, #5785, #5791, #5792, #5793 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #5130 `PURPOSE <- (LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=0]` | #5520 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5154 `PURPOSE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=12) [RHS<=0]` | #5139, #5140, #5160, #5165, #5233, #5257, #5258, #5295, #5343, #5345, #5347, #5371, #5404, #5453, #5454, #5468, #5524, #5600, #5611, #5613, #5738, #5770, #5774, #5784, #5819, #5820, #5822 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5203 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=0) [RHS<=0]` | #5184, #5313, #5786 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #5256 `PURPOSE <- (CLEAR-G<=12, LANES<=0.9, LOCATION<=0, REL-L<=12) [RHS<=0]` | #5379, #5552, #5562, #5787 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #5375 `PURPOSE <- (ERECTED<=0, ID<=1, MATERIAL<=4, RIVER<=12, TYPE<=7) [RHS<=0]` | #5472 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5831 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #5832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 0 | #6006 `LENGTH <- (ERECTED<=12, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=12) [RHS<=0]` | #6039, #6073 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #6218 `LANES <- (CLEAR-G<=12, ERECTED<=9, LENGTH<=70, LOCATION<=6) [RHS<=1]` | #6355, #6406, #6426, #6427, #6428 | condizione ridondante × 5 |
| RHS=LANES, soglia 1 | #6220 `LANES <- (CLEAR-G<=12, ERECTED<=4, LENGTH<=70, LOCATION<=10) [RHS<=1]` | #6298, #6435, #6492, #6494 | condizione ridondante × 4 |
| RHS=LANES, soglia 1 | #6221 `LANES <- (CLEAR-G<=12, ERECTED<=5, LENGTH<=30, LOCATION<=12) [RHS<=1]` | #6493 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #7317 `LANES <- (CLEAR-G<=12, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #6535, #6582, #6613, #6614, #6639, #6640, #6835, #6903, #7114, #7232, #7262, #7408, #7418, #7462, #7577 | condizione ridondante × 15 |
| RHS=LANES, soglia 0 | #7180 `LANES <- (CLEAR-G<=12, ERECTED<=9, LENGTH<=90, LOCATION<=6, TYPE<=5) [RHS<=0]` | #6560, #6570, #6609, #6712, #6970, #6971, #6972, #6973, #7064, #7166, #7167, #7168, #7169, #7181, #7182, #7183, #7243, #7244, #7245, #7299, #7314, #7315, #7373, #7410, #7412, #7415, #7438, #7439, #7440, #7441, #7487, #7599, #7602, #7703, #7705, #7706 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=LANES, soglia 0 | #6714 `LANES <- (CLEAR-G<=12, ERECTED<=1, ID<=1, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #6734, #6992, #7161, #7162, #7246, #7338, #7406, #7443 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #6755 `LANES <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=30, LOCATION<=12) [RHS<=0]` | #6756, #6978, #7117 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8709 `T-OR-D <- (LANES<=1.2, LENGTH<=50, PURPOSE<=6, REL-L<=1, RIVER<=11) [RHS<=0]` | #8433, #8511 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8434 `T-OR-D <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8451 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #8435, #8559, #8562, #8601, #8655, #8689, #8731, #8790, #8800, #8842, #8847, #8954, #8990, #9000, #9060, #9101 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9082 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=4) [RHS<=0]` | #8440, #8468, #8866, #9088, #9089 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #8441 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #9086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8586 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=9, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=0]` | #8442, #8443, #8588, #8750, #8751, #8791, #8891, #8892, #9032, #9033 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #8444 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #9063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #9091 `T-OR-D <- (ERECTED<=12, LENGTH<=10) [RHS<=0]` | #8447, #8908 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8724 `T-OR-D <- (LENGTH<=10, LOCATION<=4, SPAN<=5) [RHS<=0]` | #8448, #8758, #8821 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8457 `T-OR-D <- (LANES<=1.2, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #8449, #8496, #8796, #9028 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #8524 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #8450, #8505, #8740 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8452 `T-OR-D <- (LENGTH<=0, LOCATION<=12, TYPE<=5) [RHS<=0]` | #8690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8453 `T-OR-D <- (LENGTH<=10, LOCATION<=5, TYPE<=5) [RHS<=0]` | #8481, #8748, #9061 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8454 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=4, PURPOSE<=6, REL-L<=12, TYPE<=5) [RHS<=0]` | #8595, #8845, #8993 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8455 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=9, PURPOSE<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #8456, #8477, #8478, #8497, #8596, #8684, #8814, #8846, #8894, #8994, #9040 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=T-OR-D, soglia 0 | #8458 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=120, LOCATION<=7) [RHS<=0]` | #8609, #8626, #8677 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8579 `T-OR-D <- (ERECTED<=12, LENGTH<=120, LOCATION<=4, TYPE<=6) [RHS<=0]` | #8463, #8464, #8465, #8466, #8514, #8573, #8581, #8597, #8598, #8612, #8613, #8614, #8633, #8634, #8695, #8699, #8716, #8722, #8727, #8737, #8738, #8762, #8763, #8764, #8773, #8774, #8795, #8849, #8851, #8871, #8872, #8873, #8876, #8895, #8896, #8897, #8898, #8925, #8926, #8927, #8928, #8942, #8952, #9005, #9019, #9023, #9049, #9052, #9055, #9092, #9093, #9098 | condizione ridondante × 46; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=T-OR-D, soglia 0 | #8899 `T-OR-D <- (ERECTED<=1, LANES<=1.2, SPAN<=5, TYPE<=4) [RHS<=0]` | #8476, #8646, #9027, #9050, #9064 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #8768 `T-OR-D <- (LANES<=1.2, LENGTH<=120, RIVER<=1, TYPE<=5) [RHS<=0]` | #8483, #8484, #8486, #8501, #8502, #8583, #8584, #8585, #8650, #8652, #8749, #8943, #8944, #9099, #9100 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #8570 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=50, REL-L<=1, TYPE<=5) [RHS<=0]` | #8485, #8508, #8719, #8766, #8835 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8769 `T-OR-D <- (LANES<=1.2, LENGTH<=50, RIVER<=12, TYPE<=4) [RHS<=0]` | #8487, #8721, #8767, #8806, #8889, #8890, #8914, #8918, #8920, #8921, #8982, #9085 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #9062 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=4) [RHS<=0]` | #8488, #8625, #8644, #8704, #8771, #8840, #8919, #8988, #9044, #9083, #9084 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8492 `T-OR-D <- (ERECTED<=9, ID<=1, LANES<=1.2, LENGTH<=120) [RHS<=0]` | #8493, #8698, #8816, #8877 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8494 `T-OR-D <- (CLEAR-G<=12, LENGTH<=40, LOCATION<=11, TYPE<=5) [RHS<=0]` | #8594, #9043 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #8495 `T-OR-D <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=12, TYPE<=5) [RHS<=0]` | #8756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8945 `T-OR-D <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=80, LOCATION<=4, TYPE<=6) [RHS<=0]` | #8503, #8548, #8681 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8770 `T-OR-D <- (LANES<=1.2, LENGTH<=50, RIVER<=11, TYPE<=5) [RHS<=0]` | #8509, #8651, #8678, #8679, #8720, #8804, #8805, #8880, #8881, #8882, #8969, #9001 | condizione ridondante × 12 |
| RHS=T-OR-D, soglia 0 | #8971 `T-OR-D <- (LANES<=1.2, LENGTH<=110, LOCATION<=6, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #8510, #8512, #8972, #8999 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8649 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=1) [RHS<=0]` | #8515, #8516, #8528, #8537, #9039, #9046, #9047 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #8522 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=120, SPAN<=5, TYPE<=5) [RHS<=0]` | #8545, #8546, #8547, #8831, #8868, #8930 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8739 `T-OR-D <- (LANES<=1.2, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #8523, #8657, #8694, #8827 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #8970 `T-OR-D <- (LANES<=1.2, LENGTH<=50, LOCATION<=12, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8529 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #9087 `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #8530, #8600, #8867 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8531 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=0) [RHS<=0]` | #8676, #8987, #9081 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8611 `T-OR-D <- (LENGTH<=40, LOCATION<=12, SPAN<=5, TYPE<=4) [RHS<=0]` | #8532, #8826, #8902, #8903, #9074 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #8538 `T-OR-D <- (LENGTH<=10, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #8605, #8685, #8854, #9041 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8765 `T-OR-D <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | #8540 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8820 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=2, SPAN<=5) [RHS<=0]` | #8551 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8552 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=120, LOCATION<=12, SPAN<=5) [RHS<=0]` | #8615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8702 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=40, REL-L<=1) [RHS<=0]` | #8572, #8592, #8593, #8610, #8701, #8778, #8878 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8604 `T-OR-D <- (LENGTH<=40, LOCATION<=0) [RHS<=0]` | #8815, #8853, #9042 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8705 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=1) [RHS<=0]` | #8606 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8608 `T-OR-D <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #9077 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8623 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=4, REL-L<=1, RIVER<=12, SPAN<=5) [RHS<=0]` | #8863 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8992 `T-OR-D <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=120, REL-L<=1) [RHS<=0]` | #8627 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8830 `T-OR-D <- (LENGTH<=20, LOCATION<=4, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #8635, #8636, #8638, #8640, #8736, #9054 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #8829 `T-OR-D <- (LENGTH<=40, LOCATION<=2, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #8639 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8841 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=12, TYPE<=5) [RHS<=0]` | #8654 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8991 `T-OR-D <- (LENGTH<=40, REL-L<=1, RIVER<=12, TYPE<=4) [RHS<=0]` | #8656, #8828 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8661 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=7, MATERIAL<=4) [RHS<=0]` | #8717, #8785, #8839, #8955, #8978, #8989, #9011 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2; sbilanciata × 2 |
| RHS=T-OR-D, soglia 0 | #9071 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=50, LOCATION<=12, REL-L<=1) [RHS<=0]` | #8663 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8860 `T-OR-D <- (LANES<=1.2, LENGTH<=50, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #8682 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8741 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=12, REL-L<=1) [RHS<=0]` | #8700, #8879 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8706 `T-OR-D <- (LANES<=1.2, LENGTH<=10, LOCATION<=4) [RHS<=0]` | #8916, #8932, #9059 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8708 `T-OR-D <- (LANES<=1.2, LENGTH<=80, PURPOSE<=6, REL-L<=0, RIVER<=12) [RHS<=0]` | #8801 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8859 `T-OR-D <- (LANES<=1.2, LENGTH<=40, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #8710 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #9053 `T-OR-D <- (ID<=1, LANES<=1.2, LENGTH<=50, SPAN<=5) [RHS<=0]` | #8723, #8735, #8747 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8905 `T-OR-D <- (LANES<=1.2, LENGTH<=120, LOCATION<=3, SPAN<=5, TYPE<=6) [RHS<=0]` | #8742, #9072 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8904 `T-OR-D <- (LANES<=1.2, LENGTH<=80, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #8743, #8862, #9073, #9075 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #9017 `T-OR-D <- (LENGTH<=40, LOCATION<=4, MATERIAL<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #8869, #8917 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #8956 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #9045 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #9107 `MATERIAL <- (T-OR-D<=12) [RHS<=5]` | #9108, #9111 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #9113 `MATERIAL <- (ID<=1, LOCATION<=3, REL-L<=0) [RHS<=5]` | #9121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9137 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #9132, #9174, #9210, #9245, #9259, #9279, #9300, #9338, #9339, #9364, #9365, #9366, #9494, #9507, #9508, #9509, #9514 | condizione ridondante × 17 |
| RHS=MATERIAL, soglia 3 | #9141 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=8, PURPOSE<=6, REL-L<=12) [RHS<=3]` | #9511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9163 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, SPAN<=5) [RHS<=3]` | #9142, #9363, #9465, #9512 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9181 `MATERIAL <- (ERECTED<=12, LENGTH<=80, LOCATION<=5, REL-L<=12) [RHS<=3]` | #9143, #9182, #9183, #9263, #9341, #9349, #9405 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9150 `MATERIAL <- (LENGTH<=120, PURPOSE<=6, REL-L<=0, RIVER<=11, SPAN<=5, T-OR-D<=12) [RHS<=3]` | #9372, #9383 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9201 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #9171, #9282 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9406 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, PURPOSE<=6, RIVER<=11, SPAN<=3) [RHS<=3]` | #9219, #9220, #9407 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9506 `MATERIAL <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, LOCATION<=8) [RHS<=3]` | #9226, #9239, #9240, #9253, #9269, #9276, #9367, #9368, #9369, #9370, #9371, #9389, #9411, #9412, #9421, #9437, #9438, #9445, #9495, #9496, #9518 | condizione ridondante × 21 |
| RHS=MATERIAL, soglia 3 | #9228 `MATERIAL <- (CLEAR-G<=12, LENGTH<=30, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #9336 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9275 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, LOCATION<=12, PURPOSE<=6, RIVER<=11, TYPE<=6) [RHS<=3]` | #9231, #9237, #9423, #9425 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9281 `MATERIAL <- (ERECTED<=12, LENGTH<=30, PURPOSE<=6) [RHS<=3]` | #9234, #9403, #9404, #9491, #9513 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9459 `MATERIAL <- (CLEAR-G<=12, LENGTH<=30, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #9330, #9408, #9492, #9493 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #9346 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #9345, #9384 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9625 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, LOCATION<=12, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #9546, #9575, #9576, #9611, #9637, #9711, #9750, #9751, #9752, #9756, #9757, #9764, #9765, #9775, #9776, #9778, #9779, #9782, #9787, #9788, #9790, #9801, #9819, #9850, #9858, #9859, #9860, #9878, #9902, #9925, #9927, #9928, #9964, #9965, #9966, #9974, #9975, #9977, #10017, #10045, #10046, #10047, #10048, #10050, #10059, #10060, #10061, #10063, #10065, #10070, #10117, #10129, #10130, #10132, #10133, #10154, #10167, #10192, #10193, #10200, #10210, #10211, #10253, #10254, #10255, #10264, #10265, #10282, #10283, #10285 | condizione ridondante × 48; a parità di distanza, si tiene la prima nell'ordine del file × 22 |
| RHS=MATERIAL, soglia 0 | #9551 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #9585, #9639, #9640, #9641, #9830, #10185, #10186 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9584 `MATERIAL <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=0]` | #9563, #9564, #9581, #9582, #9633, #9634, #9652, #9653, #9654, #9655, #9664, #9698, #9699, #9700, #9873, #9903, #9904, #9946, #10001, #10018, #10026, #10027, #10182, #10209, #10222, #10269, #10270, #10307 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9875 `MATERIAL <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=0]` | #9580, #9643, #9718, #9719, #9770, #10038, #10040, #10042, #10126, #10244, #10272, #10300 | condizione ridondante × 12 |
| RHS=MATERIAL, soglia 0 | #10299 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, TYPE<=5) [RHS<=0]` | #9592, #9755, #9982, #10008, #10166 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #9706 `MATERIAL <- (ERECTED<=12, LENGTH<=120, LOCATION<=6, TYPE<=5) [RHS<=0]` | #9593, #9992 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9614 `MATERIAL <- (LENGTH<=80, PURPOSE<=6, REL-L<=0, RIVER<=11, SPAN<=5, T-OR-D<=12) [RHS<=0]` | #9821, #9823, #10049, #10086, #10087, #10131 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9651 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #9822, #9856, #10010, #10088, #10247, #10249 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #9741 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #9656, #9926, #10199 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10248 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=7, REL-L<=0, SPAN<=5) [RHS<=0]` | #9820 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9988 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #10206 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #10009 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, REL-L<=12, TYPE<=5) [RHS<=0]` | #10013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10119 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, PURPOSE<=7, RIVER<=11, SPAN<=5) [RHS<=0]` | #10145, #10201, #10246 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #10339 `SPAN <- (LENGTH<=120, LOCATION<=3, REL-L<=0) [RHS<=6]` | #10315, #10318, #10319, #10340, #10387 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 6 | #10316 `SPAN <- (CLEAR-G<=12, LANES<=0.9, LOCATION<=0, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #10329, #10386, #10487 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10324 `SPAN <- (ERECTED<=4, LANES<=1.2, LOCATION<=1) [RHS<=6]` | #10404, #10472, #10502, #10503 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #10518 `SPAN <- (LENGTH<=120, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #10327, #10363, #10373, #10374, #10410, #10411, #10423, #10444, #10446, #10450, #10478 | condizione ridondante × 11 |
| RHS=SPAN, soglia 6 | #10443 `SPAN <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=12) [RHS<=6]` | #10332, #10382, #10383, #10392, #10448, #10483 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10334 `SPAN <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #10353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10524 `SPAN <- (ERECTED<=9, LENGTH<=80) [RHS<=6]` | #10336, #10337, #10356, #10394, #10455, #10510, #10511, #10525 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10427 `SPAN <- (LENGTH<=120, LOCATION<=1) [RHS<=6]` | #10338, #10481, #10512 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #10379 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #10391, #10456, #10467 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #10381 `SPAN <- (CLEAR-G<=12, LOCATION<=0, PURPOSE<=5, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #10425 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10390 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=12) [RHS<=6]` | #10504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10412 `SPAN <- (LOCATION<=0, MATERIAL<=4, PURPOSE<=7, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #10489, #10505 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #10536 `SPAN <- (ERECTED<=12, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=12) [RHS<=0]` | #10639, #10768 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #10585 `SPAN <- (CLEAR-G<=12, ID<=1, LENGTH<=120, LOCATION<=1, PURPOSE<=7) [RHS<=0]` | #10548, #10549, #10586, #10587, #10607, #10677, #10686, #10791, #10822, #10835, #10843, #10889, #10890, #10920, #10922 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=SPAN, soglia 0 | #10574 `SPAN <- (CLEAR-G<=12, ID<=1, LENGTH<=0, REL-L<=0, TYPE<=7) [RHS<=0]` | #10751 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10928 `SPAN <- (ID<=1, LENGTH<=0, LOCATION<=1) [RHS<=0]` | #10580, #10617, #10621, #10670, #10695, #10728, #10733, #10760, #10767, #10809, #10812, #10866, #10883, #10893 | condizione ridondante × 14 |
| RHS=SPAN, soglia 0 | #10725 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=0, TYPE<=7) [RHS<=0]` | #10601, #10684 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #10676 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=12, T-OR-D<=12) [RHS<=0]` | #10819, #10902 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11119 `REL-L <- (LANES<=1.2, LOCATION<=0, MATERIAL<=4) [RHS<=2]` | #10946 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11139 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #10948, #11177 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #10949 `REL-L <- (LENGTH<=120, LOCATION<=12, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #10977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10950 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10951 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #10981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11242 `REL-L <- (ERECTED<=0, LENGTH<=70) [RHS<=2]` | #10955, #10967, #10989, #11001, #11004, #11017, #11050, #11125, #11146, #11213, #11224, #11243 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10956 `REL-L <- (ID<=1, LENGTH<=120, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #10975, #11006, #11054 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10960 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #11071 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10963 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #10965, #11113 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10969 `REL-L <- (ERECTED<=5, LENGTH<=120, RIVER<=11) [RHS<=2]` | #11081, #11142, #11198, #11209 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #10976 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #10973, #11044 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11000 `REL-L <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #10974, #10995, #10996, #11028, #11033, #11036, #11045, #11073, #11102, #11140 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10980 `REL-L <- (ERECTED<=12, LENGTH<=70, PURPOSE<=7, RIVER<=11) [RHS<=2]` | #11194 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11063 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=7, T-OR-D<=12) [RHS<=2]` | #10987 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11214 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=12, SPAN<=12) [RHS<=2]` | #10988, #10992, #11019, #11116, #11203 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #11046 `REL-L <- (ERECTED<=2, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=2]` | #10991 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10994 `REL-L <- (ERECTED<=8, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11175 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11091 `REL-L <- (ERECTED<=7, LENGTH<=70, LOCATION<=6) [RHS<=2]` | #10998 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11068 `REL-L <- (ID<=1, LENGTH<=120, TYPE<=4) [RHS<=2]` | #11002, #11026, #11053, #11083, #11090, #11092, #11154, #11155, #11158 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11018 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=11, SPAN<=12) [RHS<=2]` | #11003, #11023, #11074 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11008 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=5) [RHS<=2]` | #11024, #11048 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11009 `REL-L <- (ERECTED<=2, LOCATION<=12, PURPOSE<=6, SPAN<=12) [RHS<=2]` | #11231 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11058 `REL-L <- (LENGTH<=110, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #11013 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11014 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #11097 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11015 `REL-L <- (LENGTH<=30, LOCATION<=12, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #11029, #11051, #11052, #11115, #11147, #11169, #11240 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #11126 `REL-L <- (ERECTED<=12, LENGTH<=120, TYPE<=4) [RHS<=2]` | #11021 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11038 `REL-L <- (CLEAR-G<=12, LENGTH<=70, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #11201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11041 `REL-L <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #11042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11057 `REL-L <- (LENGTH<=20, MATERIAL<=2, PURPOSE<=7, T-OR-D<=12) [RHS<=2]` | #11208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11062 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=2]` | #11197, #11235 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11065 `REL-L <- (CLEAR-G<=12, ID<=1, LANES<=1.2, LENGTH<=120, LOCATION<=12) [RHS<=2]` | #11135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11129 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=12) [RHS<=2]` | #11066, #11104, #11117 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11172 `REL-L <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=20, TYPE<=7) [RHS<=2]` | #11067, #11236 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11087 `REL-L <- (ERECTED<=8, ID<=1, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11075 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11138 `REL-L <- (ERECTED<=12, RIVER<=11, SPAN<=12, TYPE<=4) [RHS<=2]` | #11079, #11157 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #11082 `REL-L <- (ERECTED<=12, LENGTH<=70, LOCATION<=12, MATERIAL<=4) [RHS<=2]` | #11111, #11145, #11241 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #11084 `REL-L <- (LANES<=1.2, LOCATION<=11, MATERIAL<=4, PURPOSE<=6, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11093 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=120, RIVER<=11, SPAN<=5) [RHS<=2]` | #11230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11095 `REL-L <- (ERECTED<=4, LENGTH<=70, PURPOSE<=6) [RHS<=2]` | #11132, #11185, #11206, #11217 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #11205 `REL-L <- (ERECTED<=0, LOCATION<=4) [RHS<=2]` | #11100, #11168 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11105 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=11, SPAN<=12) [RHS<=2]` | #11227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11106 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=12, PURPOSE<=6, SPAN<=12) [RHS<=2]` | #11182, #11189 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11109 `REL-L <- (CLEAR-G<=12, LANES<=1.2, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11130 `REL-L <- (CLEAR-G<=12, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #11131 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11137 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, SPAN<=12) [RHS<=2]` | #11148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11150 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=120, LOCATION<=12, SPAN<=5) [RHS<=2]` | #11166 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11156 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #11238 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11160 `REL-L <- (ERECTED<=5, LOCATION<=4, MATERIAL<=4, T-OR-D<=12) [RHS<=2]` | #11164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11163 `REL-L <- (ERECTED<=12, LENGTH<=70, MATERIAL<=4, RIVER<=11) [RHS<=2]` | #11167 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11188 `REL-L <- (ERECTED<=12, LOCATION<=12, SPAN<=12, TYPE<=4) [RHS<=2]` | #11180 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11192 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=12) [RHS<=2]` | #11193, #11228, #11229 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #11329 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #11248, #11264, #11266, #11272, #11275, #11276, #11277, #11279, #11283, #11285, #11291, #11305, #11307, #11317, #11322, #11336, #11376, #11380, #11381, #11382, #11385, #11388, #11391, #11393, #11396, #11397, #11411, #11412, #11413, #11415, #11435, #11443, #11454, #11457, #11458, #11465, #11479, #11480, #11483, #11485, #11486, #11487, #11488, #11508, #11515, #11516, #11517, #11520, #11521, #11522, #11523, #11524, #11543, #11544, #11556, #11568, #11587, #11597, #11612, #11621, #11625, #11629, #11630, #11636, #11640, #11646, #11653, #11655, #11657, #11662, #11672, #11675, #11676, #11687, #11715 | condizione ridondante × 72; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #11472 `REL-L <- (ERECTED<=4, ID<=1, LANES<=1.2, LOCATION<=12, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11249, #11408, #11409 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #11352 `REL-L <- (ERECTED<=9, LENGTH<=90, LOCATION<=12, TYPE<=4) [RHS<=1]` | #11250, #11263, #11274, #11288, #11300, #11302, #11334, #11357, #11359, #11361, #11386, #11434, #11453, #11463, #11471, #11484, #11489, #11506, #11507, #11518, #11537, #11538, #11571, #11573, #11574, #11606, #11651, #11660 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11356 `REL-L <- (ERECTED<=9, LENGTH<=70, LOCATION<=6, TYPE<=5) [RHS<=1]` | #11251, #11252, #11298, #11303, #11328, #11333, #11403, #11490, #11552, #11558, #11559, #11572, #11575, #11577, #11602, #11678 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11444 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=1]` | #11253, #11316, #11392, #11395, #11427, #11496, #11695 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=REL-L, soglia 1 | #11584 `REL-L <- (ERECTED<=6, ID<=1, LANES<=1.2, LOCATION<=2, SPAN<=5) [RHS<=1]` | #11262, #11309 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11468 `REL-L <- (ERECTED<=2, LENGTH<=120, LOCATION<=11, T-OR-D<=12) [RHS<=1]` | #11265, #11269, #11270, #11273, #11326, #11374, #11407, #11414, #11455, #11502, #11509, #11546, #11557, #11650 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11642 `REL-L <- (ERECTED<=11, LOCATION<=1, TYPE<=4) [RHS<=1]` | #11278, #11306, #11570, #11596, #11631 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #11321 `REL-L <- (ERECTED<=0, ID<=1, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11286 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11500 `REL-L <- (ERECTED<=0, LENGTH<=120, TYPE<=5) [RHS<=1]` | #11287, #11290, #11347, #11360, #11362, #11399, #11410, #11436, #11438, #11469, #11513, #11561, #11566, #11567, #11634, #11659 | condizione ridondante × 16 |
| RHS=REL-L, soglia 1 | #11289 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=6, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11437, #11519, #11658 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11346 `REL-L <- (ERECTED<=12, ID<=1, LENGTH<=120, TYPE<=4) [RHS<=1]` | #11297, #11299, #11301, #11310, #11353, #11354, #11355, #11390, #11441, #11535, #11553, #11576, #11617, #11671, #11686, #11706, #11707 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 1 | #11445 `REL-L <- (ERECTED<=2, LENGTH<=120, LOCATION<=2) [RHS<=1]` | #11311, #11319, #11373, #11401, #11424, #11432, #11433, #11451, #11452, #11542, #11579, #11591, #11598, #11599, #11600, #11618, #11620, #11628 | condizione ridondante × 18 |
| RHS=REL-L, soglia 1 | #11312 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #11330, #11439 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11313 `REL-L <- (CLEAR-G<=12, LENGTH<=100, LOCATION<=3, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #11314, #11331, #11440, #11669 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11351 `REL-L <- (ERECTED<=2, LENGTH<=90, LOCATION<=12, TYPE<=6) [RHS<=1]` | #11318, #11383, #11420, #11461, #11474, #11504, #11541, #11578, #11684 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11428 `REL-L <- (ERECTED<=2, ID<=1, LENGTH<=120, RIVER<=11) [RHS<=1]` | #11320, #11586, #11649 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #11332 `REL-L <- (ERECTED<=1, ID<=1, LANES<=1.2, RIVER<=11, SPAN<=12, T-OR-D<=12) [RHS<=1]` | #11404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11335 `REL-L <- (ERECTED<=0, LANES<=1.2, PURPOSE<=6, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11492, #11582, #11697 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #11501 `REL-L <- (ERECTED<=0, LENGTH<=70, TYPE<=6) [RHS<=1]` | #11343, #11398, #11511, #11526, #11527, #11529, #11534, #11560, #11607, #11683 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11583 `REL-L <- (ERECTED<=1, ID<=1, LANES<=1.2, LOCATION<=4, SPAN<=12) [RHS<=1]` | #11349, #11350, #11377, #11379, #11466, #11610, #11704 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11467 `REL-L <- (ERECTED<=2, LENGTH<=90, LOCATION<=12, T-OR-D<=12) [RHS<=1]` | #11394, #11421, #11425, #11497, #11539, #11545, #11633, #11696 | condizione ridondante × 8 |
| RHS=REL-L, soglia 1 | #11406 `REL-L <- (ERECTED<=0, ID<=1, LOCATION<=9, T-OR-D<=12) [RHS<=1]` | #11430, #11565 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11442 `REL-L <- (ERECTED<=0, LENGTH<=120, RIVER<=11, T-OR-D<=12) [RHS<=1]` | #11491, #11615, #11619, #11648 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11470 `REL-L <- (ERECTED<=5, ID<=1, LANES<=1.2, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=1]` | #11514, #11569 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11702 `REL-L <- (ERECTED<=0, LOCATION<=2, SPAN<=5) [RHS<=1]` | #11589, #11592, #11594, #11622, #11624, #11645, #11652, #11654, #11656, #11661, #11664 | condizione ridondante × 11 |
| RHS=REL-L, soglia 0 | #12030 `REL-L <- (ERECTED<=2, LENGTH<=120, LOCATION<=2, MATERIAL<=4) [RHS<=0]` | #11717, #11720, #11721, #11727, #11743, #11763, #11789, #11797, #11799, #11801, #11810, #11812, #11819, #11821, #11856, #11869, #11915, #11918, #12006, #12008, #12018, #12043, #12057, #12069, #12101, #12103, #12110, #12134, #12158, #12181, #12193, #12228, #12256, #12326, #12453, #12461, #12466, #12474, #12477, #12479, #12489, #12491, #12498, #12501, #12510, #12535, #12554 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #12021 `REL-L <- (ERECTED<=1, ID<=1, LENGTH<=120, RIVER<=11) [RHS<=0]` | #11722, #11773, #11908, #11940, #12005, #12020, #12023, #12041, #12060, #12076, #12191, #12311, #12313, #12367, #12390, #12424 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #12377 `REL-L <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=100, LOCATION<=3, TYPE<=4) [RHS<=0]` | #11730, #11790, #11854, #11981, #11984, #12281, #12445, #12537 | condizione ridondante × 8 |
| RHS=REL-L, soglia 0 | #11738 `REL-L <- (ERECTED<=7, ID<=1, LANES<=1.2, LOCATION<=2, MATERIAL<=2, T-OR-D<=12) [RHS<=0]` | #11742, #11776, #11777, #11806, #11807, #12115, #12116, #12118, #12163, #12212, #12213 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 0 | #11739 `REL-L <- (ERECTED<=0, ID<=1, LANES<=1.2, LOCATION<=12, MATERIAL<=4, T-OR-D<=12) [RHS<=0]` | #11832, #12098, #12170, #12348 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #12047 `REL-L <- (ERECTED<=1, LENGTH<=120, LOCATION<=2) [RHS<=0]` | #11740, #11749, #11759, #11764, #11765, #11772, #11784, #11792, #11798, #11800, #11809, #11811, #11818, #11820, #11837, #11838, #11840, #11842, #11844, #11855, #11865, #11868, #11871, #11873, #11878, #11879, #11882, #11888, #11891, #11900, #11902, #11916, #11917, #11919, #11939, #11941, #11945, #11950, #11952, #11953, #11971, #11972, #11973, #11974, #11979, #11980, #11989, #11991, #11992, #11993, #11995, #12002, #12007, #12011, #12019, #12037, #12044, #12045, #12046, #12056, #12064, #12070, #12077, #12078, #12079, #12080, #12084, #12102, #12109, #12112, #12114, #12121, #12122, #12136, #12140, #12141, #12146, #12151, #12152, #12153, #12168, #12175, #12184, #12186, #12187, #12190, #12207, #12208, #12217, #12220, #12224, #12227, #12235, #12239, #12243, #12245, #12247, #12248, #12249, #12252, #12258, #12265, #12266, #12267, #12271, #12279, #12280, #12286, #12290, #12294, #12295, #12300, #12307, #12309, #12322, #12344, #12349, #12350, #12353, #12354, #12355, #12356, #12359, #12380, #12381, #12387, #12392, #12393, #12394, #12397, #12398, #12400, #12402, #12403, #12421, #12431, #12448, #12464, #12465 | condizione ridondante × 138; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #12104 `REL-L <- (ERECTED<=2, LANES<=0.9, LENGTH<=120, LOCATION<=2) [RHS<=0]` | #11752, #11756, #11766, #11779, #11815, #11830, #11849, #11851, #11852, #11895, #11896, #11907, #11913, #11947, #11955, #11956, #11963, #11965, #12016, #12036, #12120, #12171, #12253, #12328, #12337, #12372 | condizione ridondante × 26 |
| RHS=REL-L, soglia 0 | #12025 `REL-L <- (ERECTED<=0, LANES<=1.2, LOCATION<=2, MATERIAL<=4) [RHS<=0]` | #11753, #11754, #11758, #11770, #11780, #11816, #11831, #11875, #11904, #11912, #11937, #12039, #12142, #12180, #12255, #12364, #12371, #12460, #12480, #12514 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #11755 `REL-L <- (CLEAR-G<=12, ERECTED<=9, LENGTH<=70, LOCATION<=6, TYPE<=5) [RHS<=0]` | #11850, #11906, #12338, #12360, #12373, #12459 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #12242 `REL-L <- (ERECTED<=2, ID<=1, LENGTH<=120, LOCATION<=10) [RHS<=0]` | #11775, #11791, #11793, #11817, #11823, #11858, #11914, #12003, #12035, #12072, #12145, #12150, #12161, #12238, #12240, #12269, #12270, #12284, #12287, #12289, #12324, #12365, #12366, #12382, #12383, #12395, #12396, #12419, #12423, #12439, #12451 | condizione ridondante × 31 |
| RHS=REL-L, soglia 0 | #11787 `REL-L <- (ERECTED<=0, ID<=1, LANES<=1.2, LENGTH<=70) [RHS<=0]` | #11911, #11967, #11978, #11998, #12083, #12174, #12176, #12192, #12201, #12204, #12221, #12237, #12259, #12260, #12274, #12312, #12362, #12425, #12456, #12506, #12508, #12520, #12522, #12523, #12524 | a parità di distanza, si tiene la prima nell'ordine del file × 14; condizione ridondante × 11 |
| RHS=REL-L, soglia 0 | #11968 `REL-L <- (LANES<=1.2, LOCATION<=0, MATERIAL<=2, T-OR-D<=12) [RHS<=0]` | #11808, #12275, #12516 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #11813 `REL-L <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #11814, #11853, #11983, #12282, #12340, #12376, #12444 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #11881 `REL-L <- (ERECTED<=3, LENGTH<=120, LOCATION<=9, TYPE<=5) [RHS<=0]` | #11836, #11841, #11860, #11990, #11996, #12026, #12040, #12086, #12087, #12089, #12100, #12133, #12139, #12159, #12177, #12254, #12316, #12329, #12404, #12405, #12413, #12416, #12441, #12454, #12463, #12469, #12475, #12478, #12488, #12490, #12494, #12499, #12505, #12511, #12539 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #12097 `REL-L <- (ERECTED<=7, ID<=1, LANES<=1.2, LOCATION<=2, PURPOSE<=6, T-OR-D<=12) [RHS<=0]` | #11870, #12164 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #11877 `REL-L <- (ERECTED<=0, ID<=1, LOCATION<=12, PURPOSE<=6, T-OR-D<=12, TYPE<=6) [RHS<=0]` | #12004, #12074, #12200, #12292 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #12138 `REL-L <- (CLEAR-G<=12, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #12426 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #12251 `REL-L <- (ERECTED<=3, LENGTH<=100, LOCATION<=11, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #12226, #12278, #12308, #12318, #12389, #12410, #12417, #12418, #12442, #12484, #12485, #12487, #12526, #12527, #12531 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=REL-L, soglia 0 | #12375 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, LOCATION<=2, TYPE<=4) [RHS<=0]` | #12283 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #12446 `REL-L <- (ERECTED<=1, LENGTH<=90, RIVER<=11, SPAN<=5, T-OR-D<=12) [RHS<=0]` | #12455, #12513, #12515 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #12559 `TYPE <- (T-OR-D<=12) [RHS<=8]` | #12562, #12575 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #12566 `TYPE <- (ERECTED<=12, ID<=2, LOCATION<=12) [RHS<=8]` | #12573 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12593 `TYPE <- (CLEAR-G<=12, LENGTH<=30, LOCATION<=8) [RHS<=7]` | #12576, #12641 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12963 `TYPE <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=7]` | #12577, #12616, #12645, #12676, #12710, #12883, #12914 | condizione ridondante × 7 |
| RHS=TYPE, soglia 7 | #12578 `TYPE <- (LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=7]` | #12671, #12696, #12782, #12909, #12920 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #12699 `TYPE <- (LANES<=1.2, LENGTH<=70, LOCATION<=12, MATERIAL<=4) [RHS<=7]` | #12580, #12615, #12718, #12953 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=TYPE, soglia 7 | #12581 `TYPE <- (ID<=1, LENGTH<=120, RIVER<=11, SPAN<=5) [RHS<=7]` | #12647, #12704, #12725, #12729, #12731, #12910 | condizione ridondante × 6 |
| RHS=TYPE, soglia 7 | #12583 `TYPE <- (ERECTED<=2, LENGTH<=120, SPAN<=5) [RHS<=7]` | #12604, #12654, #12662, #12712, #12713, #12714, #12800, #12821, #12833, #12894, #12999, #13001, #13030 | condizione ridondante × 13 |
| RHS=TYPE, soglia 7 | #12650 `TYPE <- (LENGTH<=100, MATERIAL<=2, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #12584, #12620, #12621, #12651, #12652, #12681, #12682, #12688, #12690, #12736, #12737, #12787, #12877, #12878, #12884, #12944, #12945, #12946, #12989, #12991, #12992, #13023 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=TYPE, soglia 7 | #12592 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=2) [RHS<=7]` | #12585, #12599, #12680, #12816 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #12973 `TYPE <- (ERECTED<=4, LENGTH<=100, REL-L<=0) [RHS<=7]` | #12586, #12819, #12835, #12852 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #13028 `TYPE <- (ERECTED<=1, LENGTH<=120) [RHS<=7]` | #12588, #12589, #12613, #12661, #12677, #12743, #12801, #12887, #12888, #12889, #12890, #12895, #12982, #13016 | condizione ridondante × 14 |
| RHS=TYPE, soglia 7 | #13029 `TYPE <- (ERECTED<=2, LENGTH<=80) [RHS<=7]` | #12590, #12594, #12595 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12618 `TYPE <- (CLEAR-G<=12, LENGTH<=70, REL-L<=0, RIVER<=1) [RHS<=7]` | #12600, #12601, #12614, #12635, #12673, #12943 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12860 `TYPE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #12602, #12626, #12642, #12644, #12648, #12678, #12741, #12763, #12797, #12827, #12892, #12905, #12913, #12935, #12962 | condizione ridondante × 15 |
| RHS=TYPE, soglia 7 | #12643 `TYPE <- (ERECTED<=7, LOCATION<=1, REL-L<=0, SPAN<=5) [RHS<=7]` | #12608, #12653, #12687, #12697, #12762, #12912, #12925 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #12612 `TYPE <- (CLEAR-G<=12, ID<=1, LENGTH<=40, PURPOSE<=6) [RHS<=7]` | #12691, #12709, #12788, #12831, #12861, #12881, #12959, #12971, #12980, #12996, #13005 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=TYPE, soglia 7 | #12810 `TYPE <- (LENGTH<=90, LOCATION<=1, REL-L<=0) [RHS<=7]` | #12617, #12633, #12634, #12683, #12694, #12724, #12937, #12938, #12939, #12983, #12984, #12985 | condizione ridondante × 12 |
| RHS=TYPE, soglia 7 | #13014 `TYPE <- (ERECTED<=3, LENGTH<=120, MATERIAL<=2) [RHS<=7]` | #12627, #12657, #12706, #12930 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #12972 `TYPE <- (ERECTED<=3, LENGTH<=120, REL-L<=0) [RHS<=7]` | #12636, #12665, #12719, #12739, #12740, #12834, #12851, #12858, #12974 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #13015 `TYPE <- (ERECTED<=5, LENGTH<=100, MATERIAL<=2) [RHS<=7]` | #12658, #12720, #12931 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12806 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=10, SPAN<=3) [RHS<=7]` | #12663, #12778, #12862 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12807 `TYPE <- (CLEAR-G<=12, LENGTH<=30, LOCATION<=12, SPAN<=5) [RHS<=7]` | #12664, #12901 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12936 `TYPE <- (LENGTH<=100, LOCATION<=12, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #12672, #12674, #12692, #12723 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #12693 `TYPE <- (LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=7]` | #12685, #12747, #12828, #12829 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #12868 `TYPE <- (ERECTED<=11, LENGTH<=100, REL-L<=0, SPAN<=5) [RHS<=7]` | #12726, #12785, #12786 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12823 `TYPE <- (CLEAR-G<=12, ID<=1, LENGTH<=100, LOCATION<=11) [RHS<=7]` | #12732, #12783, #12784, #12813, #12824, #12865, #12866, #12970, #12987 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #12911 `TYPE <- (ERECTED<=2, LANES<=0.9, LENGTH<=120) [RHS<=7]` | #12754, #12766, #12767, #12820, #12893, #12947 | condizione ridondante × 6 |
| RHS=TYPE, soglia 7 | #12780 `TYPE <- (ERECTED<=5, LENGTH<=100, PURPOSE<=6) [RHS<=7]` | #12995 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12950 `TYPE <- (LANES<=1.2, LENGTH<=70, MATERIAL<=4, RIVER<=11) [RHS<=7]` | #12789 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12808 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=8, RIVER<=11) [RHS<=7]` | #12855, #13018 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #12837 `TYPE <- (LENGTH<=70, LOCATION<=10, MATERIAL<=2) [RHS<=7]` | #12817, #12907, #12933 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12838 `TYPE <- (LENGTH<=30, LOCATION<=12, MATERIAL<=2) [RHS<=7]` | #12908, #12918, #12932 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12841 `TYPE <- (ERECTED<=6, LENGTH<=120, LOCATION<=12, PURPOSE<=7) [RHS<=7]` | #12853, #12876 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #12867 `TYPE <- (ERECTED<=3, LENGTH<=120, REL-L<=12, SPAN<=5) [RHS<=7]` | #13025 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #12891 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=7]` | #12900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12916 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, LOCATION<=12, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #12979 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #13011 `TYPE <- (ERECTED<=11, LENGTH<=100, MATERIAL<=4, REL-L<=0, SPAN<=5) [RHS<=7]` | #13012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13618 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, RIVER<=1, T-OR-D<=12) [RHS<=6]` | #13031, #13043 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #13488 `TYPE <- (ERECTED<=3, LANES<=1.2, LENGTH<=120, PURPOSE<=7, REL-L<=1, RIVER<=12) [RHS<=6]` | #13035 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13573 `TYPE <- (ERECTED<=3, LENGTH<=60, REL-L<=0) [RHS<=6]` | #13041, #13078, #13111, #13113, #13145, #13169, #13188, #13193, #13228, #13238, #13241, #13326, #13348, #13357, #13379, #13415, #13430, #13443, #13458, #13569 | condizione ridondante × 20 |
| RHS=TYPE, soglia 6 | #13171 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #13050, #13065, #13299, #13431, #13533, #13617, #13623 | condizione ridondante × 7 |
| RHS=TYPE, soglia 6 | #13057 `TYPE <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=2) [RHS<=6]` | #13054, #13058, #13066, #13519, #13520 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13059 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=1) [RHS<=6]` | #13114, #13115, #13150, #13151, #13152, #13186, #13187, #13284 | condizione ridondante × 8 |
| RHS=TYPE, soglia 6 | #13206 `TYPE <- (ERECTED<=0, LANES<=1.2, REL-L<=0) [RHS<=6]` | #13082, #13083, #13099, #13116, #13127, #13178, #13179, #13198, #13207, #13222, #13223, #13243, #13247, #13261, #13293, #13304, #13317, #13318, #13342, #13359, #13370, #13410, #13413, #13442, #13452, #13508, #13594, #13612, #13630, #13631 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #13339 `TYPE <- (ID<=1, LANES<=1.2, LENGTH<=120, RIVER<=1, SPAN<=5) [RHS<=6]` | #13121, #13122, #13504, #13505 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #13551 `TYPE <- (LANES<=1.2, LENGTH<=70, MATERIAL<=4, RIVER<=1, T-OR-D<=12) [RHS<=6]` | #13192 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13212 `TYPE <- (CLEAR-G<=12, ERECTED<=1, LENGTH<=100, SPAN<=5, T-OR-D<=12) [RHS<=6]` | #13292, #13305, #13306, #13307, #13308, #13354, #13372, #13398, #13461, #13462, #13464, #13465, #13466, #13480, #13522, #13523, #13524, #13525, #13526, #13578, #13579, #13580, #13581, #13610 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=TYPE, soglia 6 | #13282 `TYPE <- (ERECTED<=7, LENGTH<=70, RIVER<=1, T-OR-D<=12) [RHS<=6]` | #13283 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13362 `TYPE <- (CLEAR-G<=12, ID<=1, LENGTH<=20, LOCATION<=12) [RHS<=6]` | #13294, #13295, #13351, #13570, #13582, #13603, #13634 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13347 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=2, SPAN<=5) [RHS<=6]` | #13395, #13627 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13349 `TYPE <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=6]` | #13350, #13366, #13367, #13373, #13380, #13381, #13382, #13515, #13517, #13545, #13546 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 6 | #13369 `TYPE <- (LANES<=1.2, LENGTH<=120, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5, T-OR-D<=12) [RHS<=6]` | #13432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13392 `TYPE <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=20, RIVER<=11) [RHS<=6]` | #13628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #13543 `TYPE <- (ERECTED<=3, LANES<=0.9, LENGTH<=120, REL-L<=1, RIVER<=12) [RHS<=6]` | #13438, #13601 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #13657 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1) [RHS<=5]` | #13649, #13656, #13662, #13663, #13680, #13690, #13697, #13702, #13710, #13711, #13722, #13724, #13725, #13726, #13739, #13746, #13748, #13759, #13760, #13762, #13768, #13772, #13773, #13775, #13778, #13784, #13786, #13791, #13794, #13810, #13831, #13832 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 5 | #13651 `TYPE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=80, REL-L<=1, RIVER<=1, T-OR-D<=12) [RHS<=5]` | #13703 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #13701 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=5]` | #13727, #13821, #13822, #13823 | condizione ridondante × 4 |
| RHS=TYPE, soglia 5 | #13756 `TYPE <- (CLEAR-G<=12, ERECTED<=1, LENGTH<=70, T-OR-D<=12) [RHS<=5]` | #13761 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #13807 `TYPE <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=1, PURPOSE<=7, REL-L<=1, T-OR-D<=12) [RHS<=5]` | #13798, #13799, #13800, #13811, #13812, #13813, #13824, #13825 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #14067 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1, T-OR-D<=12) [RHS<=0]` | #13855, #13876, #13921, #14034, #14074, #14140, #14174, #14218, #14228, #14229, #14340, #14350, #14351, #14352, #14353, #14400, #14452 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 8 |
| RHS=TYPE, soglia 0 | #14215 `TYPE <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=60, REL-L<=1) [RHS<=0]` | #13858, #13883, #13884, #13885, #13961, #14024, #14107, #14134, #14203, #14288, #14336, #14337, #14338, #14381, #14386, #14388, #14389, #14404, #14477, #14478, #14479, #14507, #14532, #14533, #14534, #14565, #14664, #14672, #14708 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #14060 `TYPE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=0, REL-L<=1, RIVER<=11) [RHS<=0]` | #13863, #13877, #13878, #13940, #13962, #13981, #14012, #14044, #14079, #14154, #14166, #14237, #14298, #14327, #14632 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #14120 `TYPE <- (LENGTH<=70, LOCATION<=1, MATERIAL<=2, REL-L<=1, T-OR-D<=12) [RHS<=0]` | #13900, #14106, #14121, #14191, #14224, #14225, #14553, #14609, #14640, #14649, #14650 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #13905 `TYPE <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=120, REL-L<=1, RIVER<=12, SPAN<=5) [RHS<=0]` | #14652 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #14651 `TYPE <- (ID<=1, LANES<=1.2, LENGTH<=120, MATERIAL<=2, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=0]` | #14007 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #14325 `TYPE <- (CLEAR-G<=12, ERECTED<=2, LENGTH<=60, T-OR-D<=12) [RHS<=0]` | #14083, #14346, #14501 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #14200 `TYPE <- (ERECTED<=2, LANES<=0.9, LENGTH<=120, RIVER<=1, T-OR-D<=12) [RHS<=0]` | #14202, #14279, #14286, #14424, #14457, #14512, #14590, #14642 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=TYPE, soglia 0 | #14463 `TYPE <- (ID<=2, LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=0]` | #14555 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 4843 | `PURPOSE <- (SPAN<=12) [RHS<=8]` | 344 |
| 4849 | `PURPOSE <- (LANES<=1.2) [RHS<=8]` | 247 |

Copertura: Cov(A→B) = 50.33%, Cov(B→A) = 100.00%; il minimo è 50.33%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 14711 a 12677 regole riduce il termine quadratico di circa **1.3 volte** ((14711/12677)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 12151 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_28_2/soglia_12/rfd_potate_bridges_28_2_soglia_12.csv`
