# Potatura semantica delle RFD — bridges_28_2, soglia di scoperta X=15

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_15_bridges.csv`
- Dataset: `bridges_28_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18844 |
| RFD dopo il pruning | 16145 |
| RFD rimosse | 2699 |
| Riduzione | 14.3% |
| Gruppi (RHS, soglia RHS) | 61 |
| Cluster totali | 16145 |
| Cluster con più di una RFD | 389 |
| Cluster da una sola RFD | 15756 |
| RFD con donor set vuoto (non fuse) | 15520 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.36x |

## Lettura del risultato

La riduzione è 14.3% (2699 regole su 18844). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 389 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 3 regole; rappresentante scelta: #6771 `PURPOSE <- (ERECTED<=14, MATERIAL<=2, RIVER<=11, SPAN<=15) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6715 | `PURPOSE <- (ERECTED<=14, MATERIAL<=2, RIVER<=11, SPAN<=15, T-OR-D<=15) [RHS<=7]` | 5 | 36 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 6771 | `PURPOSE <- (ERECTED<=14, MATERIAL<=2, RIVER<=11, SPAN<=15) [RHS<=7]` | 4 | 36 | 0.0000 | 0.0000 | **rappresentante** |

La regola #6715 ha 5 attributi LHS contro 4 di #6771, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 22 regole; rappresentante scelta: #11453 `T-OR-D <- (LANES<=1.5, LENGTH<=150, RIVER<=1, TYPE<=4) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 11453 | `T-OR-D <- (LANES<=1.5, LENGTH<=150, RIVER<=1, TYPE<=4) [RHS<=0]` | 4 | 10 | 0.8000 | 0.0000 | **rappresentante** |
| 11457 | `T-OR-D <- (LANES<=1.5, LENGTH<=130, RIVER<=1, TYPE<=5) [RHS<=0]` | 4 | 10 | 0.8000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 12015 | `T-OR-D <- (LANES<=1.5, LENGTH<=130, LOCATION<=4, TYPE<=5) [RHS<=0]` | 4 | 9 | 2.0667 | 0.1000 | sbilanciata (somma distanze 2.0667 contro 0.8000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #11453 ha la somma di distanze minima (0.8000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #12015 (2.0667). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=ERECTED, soglia 15 | #6528 `ERECTED <- (ID<=1, LENGTH<=0, SPAN<=3) [RHS<=15]` | #6397, #6414, #6437, #6442, #6448, #6457, #6458, #6481, #6497, #6498, #6509, #6510, #6512, #6551, #6579, #6580, #6588, #6589, #6595, #6621, #6622, #6642, #6651 | condizione ridondante × 23 |
| RHS=PURPOSE, soglia 8 | #6686 `PURPOSE <- (SPAN<=15) [RHS<=8]` | #6681, #6682, #6683, #6687, #6688, #6690, #6691 | sbilanciata × 7 |
| RHS=PURPOSE, soglia 7 | #6693 `PURPOSE <- (ERECTED<=6, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=7]` | #6748, #6805, #6807, #6906 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6694 `PURPOSE <- (ERECTED<=3, REL-L<=0, RIVER<=11, SPAN<=15) [RHS<=7]` | #6867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6751 `PURPOSE <- (LENGTH<=20, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #6695, #6754, #6803, #6821, #6851, #6871 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6699 `PURPOSE <- (CLEAR-G<=15, ERECTED<=14, LENGTH<=150, TYPE<=5) [RHS<=7]` | #6775 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6738 `PURPOSE <- (ERECTED<=14, LENGTH<=150, TYPE<=3) [RHS<=7]` | #6700, #6763, #6804, #6808, #6814, #6882, #6883, #6911 | condizione ridondante × 8 |
| RHS=PURPOSE, soglia 7 | #6800 `PURPOSE <- (ERECTED<=15, LOCATION<=2, MATERIAL<=2, SPAN<=15) [RHS<=7]` | #6702 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6799 `PURPOSE <- (ERECTED<=14, LOCATION<=15, MATERIAL<=2, SPAN<=15) [RHS<=7]` | #6703, #6764 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6704 `PURPOSE <- (CLEAR-G<=15, ERECTED<=3, RIVER<=11, T-OR-D<=15) [RHS<=7]` | #6749, #6773, #6785, #6836, #6839, #6878, #6879 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6902 `PURPOSE <- (ERECTED<=6, LOCATION<=15, SPAN<=3) [RHS<=7]` | #6705, #6798, #6816 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6760 `PURPOSE <- (ERECTED<=3, LOCATION<=15, T-OR-D<=15, TYPE<=7) [RHS<=7]` | #6707, #6845, #6864 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6857 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #6709, #6850, #6887 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6710 `PURPOSE <- (ERECTED<=3, LENGTH<=150, SPAN<=5) [RHS<=7]` | #6858, #6877 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6712 `PURPOSE <- (ERECTED<=6, LENGTH<=150, SPAN<=3) [RHS<=7]` | #6743, #6865 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6771 `PURPOSE <- (ERECTED<=14, MATERIAL<=2, RIVER<=11, SPAN<=15) [RHS<=7]` | #6715, #6895 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6747 `PURPOSE <- (ERECTED<=14, RIVER<=11, SPAN<=15, TYPE<=5) [RHS<=7]` | #6718, #6720, #6795 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 7 | #6922 `PURPOSE <- (ERECTED<=2, LENGTH<=80) [RHS<=7]` | #6719 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6856 `PURPOSE <- (ERECTED<=3, LOCATION<=9, TYPE<=7) [RHS<=7]` | #6723, #6725, #6834 | sbilanciata × 3 |
| RHS=PURPOSE, soglia 7 | #6726 `PURPOSE <- (ERECTED<=2, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #6832, #6853, #6903 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6728 `PURPOSE <- (ERECTED<=3, ID<=1, RIVER<=11, T-OR-D<=15) [RHS<=7]` | #6806, #6828 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6729 `PURPOSE <- (ERECTED<=3, LOCATION<=9, MATERIAL<=4, RIVER<=11) [RHS<=7]` | #6730, #6777, #6891 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #6881 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=15, REL-L<=0) [RHS<=7]` | #6731 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6732 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #6781 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6915 `PURPOSE <- (ERECTED<=6, RIVER<=11, SPAN<=3) [RHS<=7]` | #6746, #6770, #6835, #6896 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #6901 `PURPOSE <- (ERECTED<=4, LOCATION<=13, SPAN<=5) [RHS<=7]` | #6774, #6840 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6778 `PURPOSE <- (ERECTED<=2, RIVER<=11, TYPE<=7) [RHS<=7]` | #6788, #6831 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #6779 `PURPOSE <- (ERECTED<=6, LOCATION<=15, REL-L<=0, SPAN<=5) [RHS<=7]` | #6782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6813 `PURPOSE <- (CLEAR-G<=15, ERECTED<=1) [RHS<=7]` | #6783, #6909 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #6784 `PURPOSE <- (ERECTED<=4, RIVER<=11, T-OR-D<=15, TYPE<=5) [RHS<=7]` | #6885 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6789 `PURPOSE <- (CLEAR-G<=15, ERECTED<=3, ID<=1, LOCATION<=9) [RHS<=7]` | #6812, #6846, #6847 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #6790 `PURPOSE <- (CLEAR-G<=15, ERECTED<=2, ID<=1, LOCATION<=15) [RHS<=7]` | #6811, #6848, #6873, #6874 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #6841 `PURPOSE <- (ERECTED<=14, LOCATION<=15, SPAN<=15, TYPE<=5) [RHS<=7]` | #6794, #6892 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #6917 `PURPOSE <- (LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #6830 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #6921 `PURPOSE <- (ERECTED<=1, LENGTH<=150) [RHS<=7]` | #6868, #6888 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #7003 `PURPOSE <- (ERECTED<=0, MATERIAL<=4, REL-L<=15, RIVER<=13, TYPE<=5) [RHS<=0]` | #7610 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7513 `PURPOSE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=0, RIVER<=11) [RHS<=0]` | #7021, #7022, #7480, #7481, #7787, #7794, #7795, #7796 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #7028 `PURPOSE <- (LANES<=0.9, LOCATION<=0, REL-L<=0) [RHS<=0]` | #7468 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7053 `PURPOSE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=13) [RHS<=0]` | #7037, #7038, #7063, #7064, #7147, #7177, #7178, #7215, #7268, #7270, #7272, #7294, #7337, #7402, #7403, #7407, #7472, #7565, #7580, #7582, #7732, #7772, #7776, #7786, #7826, #7827, #7829 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7114 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=0) [RHS<=0]` | #7089, #7235, #7788 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #7176 `PURPOSE <- (CLEAR-G<=15, LANES<=0.9, LOCATION<=0, REL-L<=15) [RHS<=0]` | #7308, #7508, #7518, #7789 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 0 | #7304 `PURPOSE <- (ERECTED<=0, ID<=1, MATERIAL<=4, RIVER<=13, TYPE<=7) [RHS<=0]` | #7411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7420 `PURPOSE <- (ERECTED<=15, LENGTH<=20, MATERIAL<=2, RIVER<=11, T-OR-D<=15) [RHS<=0]` | #7429 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #7851 `PURPOSE <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #7852 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 0 | #8056 `LENGTH <- (ERECTED<=15, LOCATION<=0, MATERIAL<=2, PURPOSE<=6, T-OR-D<=15) [RHS<=0]` | #8057, #8071, #8084, #8097, #8120, #8136 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 1 | #8307 `LANES <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=20, SPAN<=5, T-OR-D<=15) [RHS<=1]` | #8419, #8524 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 1 | #8318 `LANES <- (CLEAR-G<=15, ERECTED<=9, LENGTH<=70, LOCATION<=6) [RHS<=1]` | #8536, #8603, #8638, #8639 | condizione ridondante × 4 |
| RHS=LANES, soglia 1 | #8320 `LANES <- (CLEAR-G<=15, ERECTED<=4, LENGTH<=70, LOCATION<=10) [RHS<=1]` | #8440, #8644, #8659, #8723, #8726 | condizione ridondante × 5 |
| RHS=LANES, soglia 1 | #8323 `LANES <- (CLEAR-G<=15, ERECTED<=5, LENGTH<=30, LOCATION<=15) [RHS<=1]` | #8643, #8724 | condizione ridondante × 2 |
| RHS=LANES, soglia 1 | #8388 `LANES <- (CLEAR-G<=15, ERECTED<=13, LENGTH<=140, LOCATION<=6, SPAN<=5) [RHS<=1]` | #8389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 1 | #8730 `LANES <- (ERECTED<=13, LOCATION<=0, T-OR-D<=15) [RHS<=1]` | #8545, #8605, #8614, #8619 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #9886 `LANES <- (CLEAR-G<=15, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #8782, #8843, #8893, #8894, #8924, #8925, #9178, #9590, #9761, #9801, #10014, #10035, #10113, #10258 | condizione ridondante × 14 |
| RHS=LANES, soglia 0 | #9689 `LANES <- (CLEAR-G<=15, ERECTED<=9, LENGTH<=90, LOCATION<=6, TYPE<=5) [RHS<=0]` | #8810, #8825, #8826, #8884, #8885, #9014, #9015, #9393, #9394, #9395, #9396, #9397, #9398, #9399, #9472, #9545, #9667, #9668, #9669, #9670, #9690, #9691, #9692, #9775, #9776, #9777, #9778, #9793, #9858, #9883, #9884, #9974, #10068, #10069, #10070, #10071, #10146, #10283, #10289, #10411, #10413, #10416 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=LANES, soglia 0 | #9019 `LANES <- (CLEAR-G<=15, ERECTED<=1, ID<=1, RIVER<=11, SPAN<=5, T-OR-D<=15, TYPE<=5) [RHS<=0]` | #9051, #9433, #9662, #9663, #9779, #9914, #10012, #10080 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #9077 `LANES <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=30, LOCATION<=15) [RHS<=0]` | #9078, #9408, #9597 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #9161 `LANES <- (ERECTED<=15, LENGTH<=20, MATERIAL<=2, RIVER<=11, T-OR-D<=15) [RHS<=0]` | #9162, #9865 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #10423 `LANES <- (ERECTED<=13, LOCATION<=0, PURPOSE<=7, T-OR-D<=15) [RHS<=0]` | #9227, #9334, #9473, #9746, #10424 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11231 `T-OR-D <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #11686, #11848 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11824 `T-OR-D <- (LANES<=1.5, LENGTH<=50, PURPOSE<=6, REL-L<=1, RIVER<=11) [RHS<=0]` | #11232, #11714 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11414 `T-OR-D <- (ERECTED<=15, LENGTH<=20, LOCATION<=7) [RHS<=0]` | #11233, #11235, #11236, #11238, #11240, #11250, #11251, #11255, #11257, #11261, #11266, #11306, #11319, #11326, #11329, #11358, #11367, #11381, #11398, #11428, #11440, #11479, #11521, #11533, #11555, #11557, #11560, #11573, #11575, #11578, #11586, #11608, #11625, #11630, #11659, #11674, #11692, #11724, #11740, #11745, #11749, #11802, #11817, #11850, #11866, #11891, #11910, #11968, #11970, #11974, #11977, #11978, #11984, #11986, #11987, #11990, #11995, #12004 | condizione ridondante × 57; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11327 `T-OR-D <- (ERECTED<=13, ID<=1, LOCATION<=7, PURPOSE<=6, REL-L<=15, TYPE<=4) [RHS<=0]` | #11234, #11443, #11527, #11865 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11237 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #11996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11664 `T-OR-D <- (ERECTED<=13, LENGTH<=10) [RHS<=0]` | #11239, #11531 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11241 `T-OR-D <- (LENGTH<=40, LOCATION<=7, TYPE<=4) [RHS<=0]` | #11253, #11340, #11384, #11395, #11422, #11466, #11493, #11496, #11564, #11581, #11599, #11610, #11643, #11673, #11698, #11753, #11756, #11765, #11794, #11852, #11913, #12016 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11242 `T-OR-D <- (LENGTH<=0, LOCATION<=15, TYPE<=5) [RHS<=0]` | #11396 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11243 `T-OR-D <- (LENGTH<=10, LOCATION<=5, TYPE<=5) [RHS<=0]` | #11274, #11611, #11644, #11708, #11843 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #11244 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #11657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11246 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=150, LOCATION<=7) [RHS<=0]` | #11344, #11355 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #12005 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=4) [RHS<=0]` | #11254, #11535, #11661, #11662, #11679 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #11298 `T-OR-D <- (ID<=1, LANES<=1.5, LOCATION<=0) [RHS<=0]` | #11258, #11259, #11264, #11265, #11311, #11351, #11360, #11368, #11391, #11394, #11403, #11415, #11420, #11429, #11462, #11519, #11525, #11543, #11556, #11558, #11571, #11574, #11577, #11579, #11587, #11603, #11614, #11629, #11640, #11670, #11676, #11694, #11727, #11744, #11748, #11781, #11800, #11805, #11807, #11819, #11830, #11834, #11844, #11856, #11869, #11876, #11879, #11882, #11888, #11890, #11897, #11911, #11922, #11933, #11944, #11946, #11954, #11965, #11981, #11991, #12003 | condizione ridondante × 58; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #11929 `T-OR-D <- (ERECTED<=1, LANES<=1.5, SPAN<=5, TYPE<=4) [RHS<=0]` | #11260, #11371, #11626, #11646, #11992 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #11400 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=50, REL-L<=0) [RHS<=0]` | #11267, #11312, #11458, #11486, #11711, #11831, #11857 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #11453 `T-OR-D <- (LANES<=1.5, LENGTH<=150, RIVER<=1, TYPE<=4) [RHS<=0]` | #11268, #11276, #11277, #11304, #11457, #11563, #11565, #11566, #11701, #11702, #11764, #11766, #11767, #11768, #11769, #11790, #11792, #11849, #11899, #12014, #12015 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #11454 `T-OR-D <- (LANES<=1.5, LENGTH<=50, RIVER<=13, TYPE<=4) [RHS<=0]` | #11269, #11459, #11544, #11545, #11547, #11548, #11549, #11656, #11833, #11875, #11924, #11934, #11938, #11960 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #11645 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=4) [RHS<=0]` | #11270, #11354, #11456, #11491, #11635, #11788, #11822, #11939, #11966, #12012, #12013 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #11271 `T-OR-D <- (ERECTED<=9, ID<=1, LANES<=1.5, LENGTH<=150) [RHS<=0]` | #11272, #11820, #11907 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11321 `T-OR-D <- (ERECTED<=15, LENGTH<=150, LOCATION<=4, TYPE<=6) [RHS<=0]` | #11273, #11313, #11337, #11348, #11363, #11393, #11399, #11425, #11426, #11447, #11450, #11461, #11490, #11501, #11509, #11539, #11542, #11562, #11572, #11576, #11622, #11639, #11641, #11642, #11672, #11689, #11725, #11726, #11743, #11816, #11829, #11836, #11837, #11870, #11871, #11894, #11928, #11967 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #11275 `T-OR-D <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=150, SPAN<=5) [RHS<=0]` | #11308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11567 `T-OR-D <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=80, LOCATION<=4, TYPE<=6) [RHS<=0]` | #11278, #11303, #11388 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11653 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=50, LOCATION<=15, REL-L<=1) [RHS<=0]` | #11282, #11335, #11389, #11598, #11627, #11685, #11699, #11700, #11880, #11896, #11932 | condizione ridondante × 11 |
| RHS=T-OR-D, soglia 0 | #11287 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #11309, #11324, #11328, #11357, #11361, #11376, #11397, #11404, #11423, #11431, #11444, #11482, #11528, #11584, #11606, #11624, #11660, #11665, #11675, #11683, #11710, #11742, #11747, #11761, #11803, #11818, #11841, #11864, #11889, #11909, #11958 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11288 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=150, SPAN<=5, TYPE<=5) [RHS<=0]` | #11485, #11553, #11732, #11733, #11734, #11936 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11430 `T-OR-D <- (LANES<=1.5, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #11289, #11378, #11382, #11477, #11678, #11815, #11902 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #11316 `T-OR-D <- (ERECTED<=11, LENGTH<=40, LOCATION<=15, TYPE<=6) [RHS<=0]` | #11291, #11292, #11323, #11336, #11346, #11347, #11362, #11410, #11411, #11412, #11427, #11448, #11449, #11460, #11498, #11499, #11500, #11513, #11514, #11515, #11516, #11540, #11541, #11620, #11666, #11667, #11690, #11691, #11925, #11926, #11927 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #11374 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=1) [RHS<=0]` | #11295, #11300, #11631, #11636, #11637, #11716, #11717 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #11592 `T-OR-D <- (LANES<=1.5, LENGTH<=50, LOCATION<=13, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #11296, #11297, #11595 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11554 `T-OR-D <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #11301 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11658 `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #11302, #11339, #11526 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11884 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=2, SPAN<=5) [RHS<=0]` | #11307 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11597 `T-OR-D <- (ID<=1, LANES<=1.5, LOCATION<=4, PURPOSE<=6, SPAN<=15, TYPE<=5) [RHS<=0]` | #11334, #11684, #11895 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11401 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=40, REL-L<=1) [RHS<=0]` | #11341, #11345, #11763, #11777, #11940 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11342 `T-OR-D <- (LENGTH<=40, LOCATION<=0) [RHS<=0]` | #11633, #11881, #11900 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11343 `T-OR-D <- (LENGTH<=40, LOCATION<=15, SPAN<=5, TYPE<=4) [RHS<=0]` | #11352, #11416, #11417, #11476, #11478, #11648, #11649, #11917, #11918, #11921 | condizione ridondante × 10 |
| RHS=T-OR-D, soglia 0 | #11350 `T-OR-D <- (CLEAR-G<=15, LENGTH<=20, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #12010 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11601 `T-OR-D <- (CLEAR-G<=15, ID<=1, LANES<=1.5, LENGTH<=150, REL-L<=1) [RHS<=0]` | #11356, #11809 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #11887 `T-OR-D <- (LENGTH<=20, LOCATION<=4, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #11365, #11366, #11785, #11787, #11840, #12007 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #11379 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=7, MATERIAL<=4) [RHS<=0]` | #11409, #11463, #11613, #11893, #11948, #11959, #11964 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2; sbilanciata × 2 |
| RHS=T-OR-D, soglia 0 | #11455 `T-OR-D <- (LANES<=1.5, LENGTH<=50, RIVER<=11, TYPE<=5) [RHS<=0]` | #11383, #11385, #11386, #11591, #11612, #11712, #11791, #11832, #11873, #11874, #11912, #11914, #11915, #11916 | condizione ridondante × 14 |
| RHS=T-OR-D, soglia 0 | #11508 `T-OR-D <- (LANES<=1.5, LENGTH<=50, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #11390, #11467, #11823 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #12008 `T-OR-D <- (ID<=1, LANES<=1.5, LENGTH<=50, SPAN<=5) [RHS<=0]` | #11424, #11835, #11842 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11432 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=15, REL-L<=1) [RHS<=0]` | #11821, #11941 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11920 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=3, SPAN<=5, TYPE<=6) [RHS<=0]` | #11435, #11650 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11919 `T-OR-D <- (LANES<=1.5, LENGTH<=80, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #11436, #11647, #11651, #11903 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11439 `T-OR-D <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | #11736 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11838 `T-OR-D <- (LENGTH<=10, LOCATION<=4, SPAN<=5) [RHS<=0]` | #11442, #11687, #11846, #11885 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #11464 `T-OR-D <- (CLEAR-G<=15, LENGTH<=30, SPAN<=5, TYPE<=5) [RHS<=0]` | #11682, #11688, #11709, #11971, #12009 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11923 `T-OR-D <- (ID<=1, LENGTH<=30, SPAN<=5) [RHS<=0]` | #11475, #11908 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11600 `T-OR-D <- (LENGTH<=40, REL-L<=1, RIVER<=15, TYPE<=4) [RHS<=0]` | #11484, #11795 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11492 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=13, TYPE<=5) [RHS<=0]` | #11738, #11793 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #11632 `T-OR-D <- (LENGTH<=10, LOCATION<=7, MATERIAL<=4, PURPOSE<=6) [RHS<=0]` | #11503, #11735, #11773, #11810 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #11507 `T-OR-D <- (LANES<=1.5, LENGTH<=40, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #11825 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11827 `T-OR-D <- (LANES<=1.5, LENGTH<=10, LOCATION<=4) [RHS<=0]` | #11537, #11947, #11998 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #11619 `T-OR-D <- (LENGTH<=40, LOCATION<=4, MATERIAL<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #11538, #11905 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11593 `T-OR-D <- (LANES<=1.5, LENGTH<=110, LOCATION<=6, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #11594, #11609, #11713, #11715 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11707 `T-OR-D <- (CLEAR-G<=15, LENGTH<=40, LOCATION<=11, TYPE<=5) [RHS<=0]` | #11634, #11770 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11826 `T-OR-D <- (LANES<=1.5, LENGTH<=150, LOCATION<=1) [RHS<=0]` | #11774 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11784 `T-OR-D <- (ID<=1, LANES<=1.5, LOCATION<=4, REL-L<=1, RIVER<=13, SPAN<=5) [RHS<=0]` | #11904 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #11886 `T-OR-D <- (LENGTH<=40, LOCATION<=2, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #11786 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #11949 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #11989 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #12040 `MATERIAL <- (ERECTED<=6, RIVER<=1) [RHS<=5]` | #12021 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #12027 `MATERIAL <- (ERECTED<=3) [RHS<=5]` | #12022 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 5 | #12024 `MATERIAL <- (T-OR-D<=15) [RHS<=5]` | #12025, #12028 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #12030 `MATERIAL <- (ID<=1, LOCATION<=3, REL-L<=0) [RHS<=5]` | #12038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12041 `MATERIAL <- (CLEAR-G<=15, ID<=2, LENGTH<=110, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #12273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12359 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #12046, #12084, #12118, #12313, #12389, #12451, #12464, #12498, #12499, #12500, #12581, #12582, #12583 | condizione ridondante × 13 |
| RHS=MATERIAL, soglia 3 | #12180 `MATERIAL <- (LENGTH<=20, LOCATION<=15, REL-L<=0) [RHS<=3]` | #12047, #12209, #12288, #12321, #12374, #12471, #12555 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #12126 `MATERIAL <- (CLEAR-G<=15, ERECTED<=13, LENGTH<=110, LOCATION<=6) [RHS<=3]` | #12049, #12190, #12237, #12395, #12396, #12397, #12490 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12056 `MATERIAL <- (LENGTH<=130, PURPOSE<=6, REL-L<=0, RIVER<=11, SPAN<=5, T-OR-D<=15) [RHS<=3]` | #12218, #12512, #12514 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #12075 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #12067, #12298, #12538 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12076 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, REL-L<=0) [RHS<=3]` | #12082, #12096, #12097, #12098, #12145, #12146, #12204, #12220, #12242, #12243, #12268, #12269, #12270, #12274, #12314, #12417, #12433, #12447, #12587 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12099 `MATERIAL <- (CLEAR-G<=15, LENGTH<=30, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #12489 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12238 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, PURPOSE<=6, RIVER<=11, SPAN<=3) [RHS<=3]` | #12105, #12239 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12201 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=3]` | #12106, #12230, #12252, #12312, #12323, #12432, #12434 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #12107 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, LOCATION<=13, PURPOSE<=6, REL-L<=15, SPAN<=5) [RHS<=3]` | #12253 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12152 `MATERIAL <- (ERECTED<=13, LENGTH<=30, PURPOSE<=6) [RHS<=3]` | #12108, #12217, #12234, #12235, #12236, #12453, #12462, #12463, #12566, #12567, #12568 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #12111 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=15, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=3]` | #12422, #12423 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12114 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, SPAN<=3) [RHS<=3]` | #12115, #12181, #12282, #12585 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12200 `MATERIAL <- (CLEAR-G<=15, LENGTH<=110, PURPOSE<=6, RIVER<=1, TYPE<=6) [RHS<=3]` | #12140, #12199, #12255, #12513 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=MATERIAL, soglia 3 | #12147 `MATERIAL <- (ERECTED<=15, LOCATION<=1, PURPOSE<=6, TYPE<=15) [RHS<=3]` | #12485, #12592 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #12293 `MATERIAL <- (CLEAR-G<=15, LENGTH<=30, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #12184, #12240, #12569, #12570 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #12586 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=130, LOCATION<=15) [RHS<=3]` | #12219, #12315, #12449, #12457, #12501, #12502, #12503, #12504, #12505, #12534 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 3 | #12290 `MATERIAL <- (LENGTH<=40, LOCATION<=13, REL-L<=0, SPAN<=5, TYPE<=7) [RHS<=3]` | #12455 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #12361 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=8, PURPOSE<=6, REL-L<=15) [RHS<=3]` | #12594 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #12460 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=120) [RHS<=3]` | #12371, #12540 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #13416 `MATERIAL <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, TYPE<=4) [RHS<=0]` | #12604, #12651, #12652, #12656, #12660, #12669, #12679, #12736, #12737, #12738, #12739, #12740, #12744, #12745, #12750, #12751, #12762, #12763, #12777, #12786, #12827, #12828, #12829, #12831, #12859, #12925, #12949, #12953, #12969, #12971, #12975, #12994, #12996, #13003, #13024, #13052, #13065, #13121, #13221, #13243, #13246, #13249, #13271, #13302, #13305, #13335, #13344, #13347, #13373, #13387, #13410, #13422, #13466 | condizione ridondante × 53 |
| RHS=MATERIAL, soglia 0 | #12713 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, RIVER<=11) [RHS<=0]` | #12622, #12623, #12699, #12926, #12931, #13028, #13146, #13147, #13149, #13173, #13174, #13188, #13189, #13190, #13192, #13220, #13297, #13298, #13317, #13352, #13367, #13437, #13439, #13470, #13471, #13481 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #13480 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, TYPE<=5) [RHS<=0]` | #12626, #12743, #12891, #13027, #13054, #13312, #13340, #13354, #13455 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 0 | #12706 `MATERIAL <- (ERECTED<=13, LENGTH<=150, LOCATION<=6, TYPE<=5) [RHS<=0]` | #12633, #12911 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12653 `MATERIAL <- (LENGTH<=80, PURPOSE<=6, REL-L<=0, RIVER<=11, SPAN<=5, T-OR-D<=15) [RHS<=0]` | #12789, #12791, #12947, #13386, #13388, #13417 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13134 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #12671, #12672, #12673, #13150, #13273, #13431, #13432 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #13048 `MATERIAL <- (LENGTH<=50, LOCATION<=15, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #12680, #13068, #13235, #13304, #13338, #13428 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #13185 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #12697, #12766, #12790, #12817, #12998, #13010, #13356, #13389, #13456, #13458 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 0 | #12759 `MATERIAL <- (CLEAR-G<=15, LENGTH<=80, LOCATION<=13, PURPOSE<=7, REL-L<=0, SPAN<=5) [RHS<=0]` | #13142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13457 `MATERIAL <- (CLEAR-G<=15, LENGTH<=70, PURPOSE<=7, REL-L<=0, SPAN<=5) [RHS<=0]` | #12760 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12833 `MATERIAL <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=0]` | #12768, #12880, #12941, #12943, #12945, #13112, #13145, #13232, #13287, #13452 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 0 | #12788 `MATERIAL <- (CLEAR-G<=15, LENGTH<=80, PURPOSE<=7, REL-L<=0, RIVER<=11, SPAN<=5) [RHS<=0]` | #12846 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12923 `MATERIAL <- (CLEAR-G<=15, LENGTH<=130, PURPOSE<=6, RIVER<=11, TYPE<=5) [RHS<=0]` | #12818, #12997, #13161 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #12830 `MATERIAL <- (ERECTED<=15, LOCATION<=1, PURPOSE<=6, TYPE<=7) [RHS<=0]` | #13187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #12920 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #13064 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #12924 `MATERIAL <- (CLEAR-G<=15, LENGTH<=150, PURPOSE<=6, RIVER<=11, TYPE<=4) [RHS<=0]` | #12948, #12950, #12968, #12970, #12973, #12993, #12995, #13017, #13050, #13055, #13066, #13082, #13083, #13084, #13103, #13104, #13106, #13141, #13227, #13245, #13248, #13284, #13303, #13334, #13336, #13345, #13372, #13374, #13409, #13418, #13429, #13467 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 13 |
| RHS=MATERIAL, soglia 0 | #13058 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #12978 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #13321 `MATERIAL <- (LENGTH<=20, LOCATION<=15, REL-L<=0, TYPE<=5) [RHS<=0]` | #12980, #12989, #13011, #13102, #13151, #13228, #13430 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #13179 `MATERIAL <- (ERECTED<=13, LENGTH<=30, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #13120, #13233, #13415 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #13153 `MATERIAL <- (CLEAR-G<=15, LENGTH<=20, LOCATION<=13, PURPOSE<=7, REL-L<=0) [RHS<=0]` | #13339 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13514 `SPAN <- (LENGTH<=140, LOCATION<=3, REL-L<=0) [RHS<=6]` | #13488, #13492, #13572 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #13489 `SPAN <- (CLEAR-G<=15, LANES<=0.9, LOCATION<=0, T-OR-D<=15, TYPE<=7) [RHS<=6]` | #13503, #13565, #13678 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13490 `SPAN <- (ERECTED<=15, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=15) [RHS<=6]` | #13541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13564 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #13493, #13515, #13569 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #13498 `SPAN <- (ERECTED<=4, LANES<=1.5, LOCATION<=1) [RHS<=6]` | #13588, #13660, #13693, #13694 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #13715 `SPAN <- (LENGTH<=150, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #13501, #13542, #13557, #13558, #13594, #13595, #13608, #13630, #13632, #13637, #13667 | condizione ridondante × 11 |
| RHS=SPAN, soglia 6 | #13629 `SPAN <- (CLEAR-G<=15, ERECTED<=0, LOCATION<=15) [RHS<=6]` | #13507, #13561, #13562, #13574, #13635, #13671 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13509 `SPAN <- (CLEAR-G<=15, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #13529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13511 `SPAN <- (ERECTED<=15, LENGTH<=90, RIVER<=1) [RHS<=6]` | #13512, #13533, #13566, #13584 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13613 `SPAN <- (LENGTH<=140, LOCATION<=1) [RHS<=6]` | #13513, #13717 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #13722 `SPAN <- (ERECTED<=9, LENGTH<=80) [RHS<=6]` | #13532, #13579, #13642, #13643, #13702, #13704, #13705, #13706, #13723 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13553 `SPAN <- (CLEAR-G<=15, LOCATION<=0, PURPOSE<=5, T-OR-D<=15, TYPE<=7) [RHS<=6]` | #13610 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13560 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #13573, #13644, #13655 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #13571 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=15) [RHS<=6]` | #13695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #13596 `SPAN <- (LOCATION<=0, MATERIAL<=4, PURPOSE<=7, T-OR-D<=15, TYPE<=7) [RHS<=6]` | #13680, #13696 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #13670 `SPAN <- (LENGTH<=140, LOCATION<=2, RIVER<=13) [RHS<=6]` | #13707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #13734 `SPAN <- (ERECTED<=13, LOCATION<=0, MATERIAL<=2, PURPOSE<=7, T-OR-D<=15) [RHS<=0]` | #13853, #13997 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #13784 `SPAN <- (CLEAR-G<=15, ID<=1, LENGTH<=150, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #13742, #13749, #13750, #13785, #13786, #13787, #13788, #13815, #13893, #13897, #13905, #13906, #13909, #14029, #14063, #14086, #14105, #14139, #14140, #14151, #14171, #14172, #14176, #14178 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=SPAN, soglia 0 | #13777 `SPAN <- (CLEAR-G<=15, ID<=1, LENGTH<=0, REL-L<=0, TYPE<=7) [RHS<=0]` | #13980 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #14185 `SPAN <- (ID<=1, LENGTH<=0, LOCATION<=1) [RHS<=0]` | #13782, #13826, #13831, #13888, #13919, #13955, #13960, #13989, #14000, #14045, #14052, #14109, #14133, #14144 | condizione ridondante × 14 |
| RHS=SPAN, soglia 0 | #13952 `SPAN <- (ID<=1, LANES<=0.9, LOCATION<=0, TYPE<=7) [RHS<=0]` | #13809, #13904 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #13896 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=12, T-OR-D<=15) [RHS<=0]` | #14060, #14154 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14409 `REL-L <- (LANES<=1.5, LOCATION<=0, MATERIAL<=4) [RHS<=2]` | #14205 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14206 `REL-L <- (CLEAR-G<=15, LENGTH<=10, RIVER<=11) [RHS<=2]` | #14226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14436 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #14207, #14334, #14486 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14439 `REL-L <- (LENGTH<=70, LOCATION<=4, MATERIAL<=4) [RHS<=2]` | #14208, #14335, #14368, #14369, #14443 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #14425 `REL-L <- (ERECTED<=15, LENGTH<=150, TYPE<=4) [RHS<=2]` | #14209, #14210, #14240, #14295, #14340 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #14211 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14212 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14244 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14566 `REL-L <- (ERECTED<=0, LENGTH<=70) [RHS<=2]` | #14214, #14229, #14253, #14269, #14273, #14291, #14365, #14424, #14444, #14532, #14543, #14567 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14434 `REL-L <- (ERECTED<=8, LOCATION<=15, PURPOSE<=6, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14216 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14217 `REL-L <- (ID<=1, LENGTH<=150, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14238, #14257, #14270, #14271, #14275, #14300, #14336, #14474, #14475 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14221 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #14353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14222 `REL-L <- (LENGTH<=40, LOCATION<=15, TYPE<=4) [RHS<=2]` | #14492 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14224 `REL-L <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #14227, #14403, #14419, #14420 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #14225 `REL-L <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=12) [RHS<=2]` | #14416, #14495 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14231 `REL-L <- (ERECTED<=5, LENGTH<=150, RIVER<=11) [RHS<=2]` | #14364, #14440, #14512, #14523 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #14539 `REL-L <- (ERECTED<=15, LENGTH<=70, LOCATION<=6, SPAN<=5) [RHS<=2]` | #14232, #14303 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14485 `REL-L <- (ID<=1, LANES<=1.5, LOCATION<=15, MATERIAL<=4, SPAN<=15, TYPE<=4) [RHS<=2]` | #14233 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14239 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #14236, #14321 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14268 `REL-L <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #14237, #14263, #14264, #14302, #14309, #14312, #14412, #14437, #14504, #14528, #14529, #14530 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14243 `REL-L <- (ERECTED<=15, LENGTH<=70, PURPOSE<=7, RIVER<=11) [RHS<=2]` | #14467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14454 `REL-L <- (ERECTED<=8, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14248 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14251 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=12, T-OR-D<=15, TYPE<=7) [RHS<=2]` | #14517 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14252 `REL-L <- (ERECTED<=8, ID<=1, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14482 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14324 `REL-L <- (ERECTED<=2, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=2]` | #14255 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14533 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=13, SPAN<=15) [RHS<=2]` | #14258, #14293, #14406 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14260 `REL-L <- (ERECTED<=8, LOCATION<=15, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14484 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14261 `REL-L <- (ERECTED<=14, LOCATION<=3, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14283 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14262 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=110, LOCATION<=15, PURPOSE<=6) [RHS<=2]` | #14347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14378 `REL-L <- (ERECTED<=7, LENGTH<=70, LOCATION<=6) [RHS<=2]` | #14266, #14331, #14379, #14456, #14460, #14461 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14292 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=11, SPAN<=15) [RHS<=2]` | #14272, #14297, #14356 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14277 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=5) [RHS<=2]` | #14298, #14326 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14278 `REL-L <- (ERECTED<=2, LOCATION<=15, PURPOSE<=6, SPAN<=15) [RHS<=2]` | #14552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14290 `REL-L <- (LENGTH<=30, LOCATION<=12, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #14280, #14281, #14282, #14304, #14323, #14329, #14330, #14332, #14355, #14373, #14374, #14392, #14405, #14445, #14453, #14476, #14564 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=REL-L, soglia 2 | #14284 `REL-L <- (ERECTED<=8, LOCATION<=4, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14286 `REL-L <- (LENGTH<=110, MATERIAL<=4, RIVER<=11, TYPE<=4) [RHS<=2]` | #14493 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14287 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14314 `REL-L <- (CLEAR-G<=15, LENGTH<=70, RIVER<=11, T-OR-D<=15) [RHS<=2]` | #14515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14317 `REL-L <- (CLEAR-G<=15, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #14318 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14319 `REL-L <- (LANES<=1.5, LENGTH<=60, LOCATION<=15, MATERIAL<=4) [RHS<=2]` | #14401 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14524 `REL-L <- (LENGTH<=70, LOCATION<=13, MATERIAL<=4, SPAN<=5, TYPE<=5) [RHS<=2]` | #14322, #14469 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14350 `REL-L <- (ID<=1, LENGTH<=150, TYPE<=4) [RHS<=2]` | #14333, #14370, #14377, #14381, #14457, #14458, #14459, #14462 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #14339 `REL-L <- (LENGTH<=20, MATERIAL<=2, PURPOSE<=7, T-OR-D<=15) [RHS<=2]` | #14522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14344 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=2]` | #14511, #14558 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14426 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=15) [RHS<=2]` | #14348, #14394, #14407, #14525 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #14481 `REL-L <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=20, TYPE<=7) [RHS<=2]` | #14349, #14559 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14371 `REL-L <- (ERECTED<=8, ID<=1, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14357 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14359 `REL-L <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=30, LOCATION<=15) [RHS<=2]` | #14393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14432 `REL-L <- (ERECTED<=15, RIVER<=11, SPAN<=15, TYPE<=4) [RHS<=2]` | #14362 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14380 `REL-L <- (ERECTED<=0, LENGTH<=150, LOCATION<=15) [RHS<=2]` | #14433, #14561 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #14382 `REL-L <- (CLEAR-G<=15, ID<=1, LENGTH<=150, RIVER<=11, SPAN<=5) [RHS<=2]` | #14551 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14384 `REL-L <- (ERECTED<=4, LENGTH<=70, PURPOSE<=6) [RHS<=2]` | #14431, #14494, #14520, #14536 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #14389 `REL-L <- (ERECTED<=13, ID<=1, LENGTH<=150, LOCATION<=13, SPAN<=5) [RHS<=2]` | #14390, #14471, #14473 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14395 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=11, SPAN<=15) [RHS<=2]` | #14550 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14396 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=15, PURPOSE<=6, SPAN<=15) [RHS<=2]` | #14499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14399 `REL-L <- (CLEAR-G<=15, LANES<=1.5, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=2]` | #14487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14447 `REL-L <- (LENGTH<=70, LOCATION<=12, MATERIAL<=4, SPAN<=5) [RHS<=2]` | #14413, #14502, #14553 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #14503 `REL-L <- (LENGTH<=60, LOCATION<=15, MATERIAL<=4, SPAN<=5, T-OR-D<=15) [RHS<=2]` | #14414, #14554 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14427 `REL-L <- (CLEAR-G<=15, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #14428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14435 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LOCATION<=0, SPAN<=15) [RHS<=2]` | #14446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14464 `REL-L <- (ERECTED<=5, LOCATION<=4, MATERIAL<=4, T-OR-D<=15) [RHS<=2]` | #14468 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #14498 `REL-L <- (ERECTED<=15, LOCATION<=15, SPAN<=15, TYPE<=4) [RHS<=2]` | #14489 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #14506 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=15) [RHS<=2]` | #14507, #14548, #14549 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #14674 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #14568, #14573, #14578, #14590, #14592, #14599, #14600, #14604, #14605, #14606, #14607, #14608, #14611, #14618, #14625, #14626, #14646, #14648, #14659, #14667, #14685, #14688, #14716, #14740, #14741, #14745, #14752, #14755, #14756, #14763, #14787, #14788, #14789, #14791, #14803, #14810, #14818, #14831, #14840, #14858, #14862, #14863, #14867, #14869, #14870, #14871, #14872, #14903, #14912, #14913, #14935, #14938, #14948, #14972, #14995, #15004, #15008, #15010, #15032, #15049, #15055, #15057, #15059, #15071, #15083, #15085, #15087, #15093, #15104, #15108, #15109, #15124 | condizione ridondante × 70; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14856 `REL-L <- (ERECTED<=4, ID<=1, LANES<=1.5, LOCATION<=12, T-OR-D<=15, TYPE<=5) [RHS<=1]` | #14574, #14784, #14785 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #14706 `REL-L <- (ERECTED<=9, LENGTH<=90, LOCATION<=15, TYPE<=4) [RHS<=1]` | #14575, #14576, #14589, #14603, #14621, #14634, #14639, #14643, #14675, #14680, #14714, #14715, #14718, #14725, #14747, #14800, #14809, #14844, #14868, #14873, #14892, #14909, #14923, #14977, #14980, #14985, #15038, #15082, #15092, #15125 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14710 `REL-L <- (ERECTED<=9, LENGTH<=70, LOCATION<=6, TYPE<=5) [RHS<=1]` | #14577, #14579, #14635, #14637, #14644, #14668, #14673, #14679, #14711, #14746, #14772, #14774, #14864, #14874, #14878, #14954, #14956, #14957, #14960, #14965, #14978, #14981, #14984, #15016, #15111 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14819 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=11, T-OR-D<=15, TYPE<=4) [RHS<=1]` | #14580, #14658, #14758, #14761, #14801, #14838, #14854, #14905, #14975, #15139 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=REL-L, soglia 1 | #14991 `REL-L <- (ERECTED<=6, ID<=1, LANES<=1.5, LOCATION<=2, SPAN<=5) [RHS<=1]` | #14588, #14650 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #14851 `REL-L <- (ERECTED<=2, LENGTH<=150, LOCATION<=11, T-OR-D<=15) [RHS<=1]` | #14591, #14594, #14595, #14596, #14602, #14610, #14631, #14670, #14684, #14732, #14757, #14786, #14828, #14887, #14899, #14949, #15014, #15042, #15048, #15064, #15091, #15096, #15121, #15152, #15160 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14846 `REL-L <- (ERECTED<=0, LANES<=1.5, LOCATION<=2) [RHS<=1]` | #14601, #14609, #14616, #14638, #14640, #14642, #14682, #14699, #14707, #14708, #14709, #14739, #14748, #14749, #14750, #14759, #14766, #14816, #14834, #14906, #14955, #14967, #15002, #15077, #15127, #15129 | condizione ridondante × 26 |
| RHS=REL-L, soglia 1 | #15073 `REL-L <- (ERECTED<=11, LOCATION<=1, TYPE<=4) [RHS<=1]` | #14612, #14623, #14647, #14686, #14687, #14753, #14969, #14976, #15007, #15060, #15090, #15147 | condizione ridondante × 12 |
| RHS=REL-L, soglia 1 | #14666 `REL-L <- (ERECTED<=0, ID<=1, T-OR-D<=15, TYPE<=5) [RHS<=1]` | #14619 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #14853 `REL-L <- (ERECTED<=2, LENGTH<=90, LOCATION<=13, T-OR-D<=15) [RHS<=1]` | #14620, #14624, #14641, #14657, #14672, #14717, #14719, #14742, #14783, #14790, #14811, #14813, #14889, #14904, #14941, #14973, #14974, #15021, #15044, #15062, #15081 | condizione ridondante × 21 |
| RHS=REL-L, soglia 1 | #14622 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=6, T-OR-D<=15, TYPE<=5) [RHS<=1]` | #14812, #14910, #15089 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14885 `REL-L <- (ERECTED<=0, LENGTH<=150, TYPE<=5) [RHS<=1]` | #14651, #14661, #14700, #14733, #14770, #14797, #14852, #14933, #14986 | condizione ridondante × 9 |
| RHS=REL-L, soglia 1 | #14820 `REL-L <- (ERECTED<=2, LENGTH<=150, LOCATION<=2) [RHS<=1]` | #14652, #14662, #14713, #14734, #14777, #14781, #14805, #14807, #14808, #14826, #14936, #14987, #15011, #15012, #15039, #15041 | condizione ridondante × 16 |
| RHS=REL-L, soglia 1 | #14653 `REL-L <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #14676, #14814 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #14654 `REL-L <- (CLEAR-G<=15, LENGTH<=100, LOCATION<=3, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #14655, #14677, #14815, #15102 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14802 `REL-L <- (ERECTED<=2, ID<=1, LENGTH<=150, RIVER<=11) [RHS<=1]` | #14660, #14994, #15080 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #14678 `REL-L <- (ERECTED<=1, ID<=1, LANES<=1.5, RIVER<=11, SPAN<=15, T-OR-D<=15) [RHS<=1]` | #14776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #14683 `REL-L <- (ERECTED<=0, LANES<=1.5, PURPOSE<=6, T-OR-D<=15, TYPE<=5) [RHS<=1]` | #14876, #14993, #15026, #15138 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 1 | #14886 `REL-L <- (ERECTED<=0, LENGTH<=70, TYPE<=6) [RHS<=1]` | #14696, #14765, #14894, #14916, #14918, #14920, #14927, #14961, #15013, #15120 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14990 `REL-L <- (ERECTED<=1, ID<=1, LANES<=1.5, LOCATION<=4, SPAN<=15) [RHS<=1]` | #14702, #14703, #14736, #14738, #14847, #15029, #15148 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #15027 `REL-L <- (ERECTED<=1, ID<=1, LANES<=1.5, LOCATION<=12, T-OR-D<=15) [RHS<=1]` | #14704, #14848 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #14767 `REL-L <- (CLEAR-G<=15, ERECTED<=15, ID<=1, LENGTH<=140, TYPE<=4) [RHS<=1]` | #14760, #14829, #14879, #14929, #14966, #14982, #15036, #15123, #15128, #15150 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #14951 `REL-L <- (ERECTED<=7, ID<=1, LENGTH<=150, LOCATION<=2) [RHS<=1]` | #14764, #14796, #14832, #14855, #14895, #15001, #15023, #15045, #15063, #15110 | condizione ridondante × 10 |
| RHS=REL-L, soglia 1 | #14779 `REL-L <- (ERECTED<=0, ID<=1, LOCATION<=9, T-OR-D<=15) [RHS<=1]` | #14780, #14836, #14971, #15151 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #15017 `REL-L <- (ERECTED<=13, LENGTH<=150, LOCATION<=3, SPAN<=15, TYPE<=4) [RHS<=1]` | #14782, #14827, #14839, #14857, #14898, #14939, #14945, #14959, #15043, #15052, #15105, #15140 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #14817 `REL-L <- (ERECTED<=0, LENGTH<=150, RIVER<=11, T-OR-D<=15) [RHS<=1]` | #14875, #15035, #15040, #15079 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #14962 `REL-L <- (ERECTED<=3, LANES<=1.5, LENGTH<=90, TYPE<=4) [RHS<=1]` | #14893, #14907, #14922, #14979, #14983, #15031, #15101 | condizione ridondante × 7 |
| RHS=REL-L, soglia 1 | #15144 `REL-L <- (ERECTED<=0, LOCATION<=2, SPAN<=5) [RHS<=1]` | #14901, #14902, #14908, #14911, #14914, #14937, #14944, #14958, #14999, #15009, #15024, #15046, #15054, #15056, #15058, #15076, #15084, #15086, #15088, #15094, #15112 | condizione ridondante × 21 |
| RHS=REL-L, soglia 0 | #15413 `REL-L <- (ERECTED<=1, LENGTH<=150, LOCATION<=2) [RHS<=0]` | #15162, #15163, #15164, #15178, #15182, #15188, #15195, #15196, #15197, #15198, #15203, #15205, #15210, #15211, #15213, #15220, #15223, #15229, #15230, #15231, #15232, #15233, #15236, #15246, #15248, #15255, #15257, #15261, #15269, #15272, #15275, #15279, #15281, #15282, #15285, #15287, #15296, #15297, #15300, #15305, #15306, #15308, #15309, #15310, #15311, #15312, #15325, #15335, #15340, #15342, #15370, #15372, #15379, #15380, #15386, #15387, #15388, #15393, #15405, #15409, #15412, #15421, #15424, #15429, #15437, #15441, #15443, #15446, #15447, #15453, #15454, #15455, #15459, #15460, #15476, #15477, #15479, #15480, #15483, #15484, #15485, #15486, #15488, #15503, #15504, #15515, #15516, #15517, #15518, #15519, #15520, #15528, #15530, #15531, #15540, #15547, #15552, #15553, #15557, #15558, #15559, #15560, #15562, #15564, #15577, #15579, #15583, #15587, #15589, #15593, #15594, #15595, #15599, #15600, #15603, #15609, #15613, #15614, #15615, #15620, #15626, #15631, #15634, #15636, #15637, #15639, #15641, #15662, #15663, #15666, #15667, #15669, #15670, #15673, #15674, #15676, #15678, #15680, #15689, #15691, #15695, #15715, #15718, #15725, #15737, #15744, #15748, #15751, #15761, #15769, #15775, #15792, #15812, #15814, #15817, #15828, #15837, #15838, #15839, #15840, #15843, #15844, #15845, #15846, #15861, #15864, #15870, #15880, #15883, #15884, #15898, #15908, #15909, #15910, #15914, #15919, #15928, #15929, #15931, #15932, #15942, #15946, #15947, #15948, #15949, #15951, #15954, #15968, #15971, #15972, #15973, #15974, #15975, #15976, #15992, #15993, #15994, #16013, #16014, #16015, #16034, #16036, #16037, #16042, #16050, #16053, #16069, #16071, #16072, #16085, #16109, #16112, #16126, #16131, #16144, #16145, #16146, #16157, #16174, #16175 | condizione ridondante × 219; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15654 `REL-L <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=100, LOCATION<=3, TYPE<=4) [RHS<=0]` | #15168, #15219, #15268, #15359, #15362, #15596, #15598, #16198 | condizione ridondante × 8 |
| RHS=REL-L, soglia 0 | #15176 `REL-L <- (ERECTED<=7, ID<=1, LANES<=1.5, LOCATION<=2, MATERIAL<=2, T-OR-D<=15) [RHS<=0]` | #15180, #15238, #15239, #15461, #15462, #15464, #15830, #15831, #16032, #16051, #16052 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 0 | #15177 `REL-L <- (ERECTED<=0, ID<=1, LANES<=1.5, LOCATION<=15, MATERIAL<=4, T-OR-D<=15) [RHS<=0]` | #15264, #15371, #15440, #15501, #16096 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15822 `REL-L <- (CLEAR-G<=15, ERECTED<=9, LENGTH<=70, LOCATION<=6, TYPE<=5) [RHS<=0]` | #15189, #15625, #15646, #15659, #15660, #15731, #15866, #15893, #15905, #15939, #15984, #15985, #16023 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15286 `REL-L <- (ERECTED<=3, LENGTH<=130, LOCATION<=9, TYPE<=5) [RHS<=0]` | #15194, #15208, #15218, #15221, #15224, #15244, #15250, #15256, #15259, #15263, #15270, #15273, #15277, #15307, #15324, #15331, #15337, #15341, #15353, #15400, #15406, #15410, #15422, #15427, #15432, #15444, #15487, #15490, #15505, #15506, #15507, #15508, #15509, #15522, #15544, #15549, #15554, #15570, #15578, #15581, #15585, #15588, #15619, #15628, #15638, #15640, #15645, #15668, #15671, #15681, #15682, #15690, #15709, #15710, #15711, #15712, #15724, #15734, #15743, #15755, #15762, #15772, #15803, #15809, #15854, #15873, #15875, #15889, #15943, #15945, #15986, #15999, #16002, #16003, #16004, #16016, #16017, #16021, #16024, #16038, #16060, #16061, #16062, #16063, #16067, #16077, #16088, #16093, #16094, #16104, #16106, #16124, #16132, #16139, #16140, #16141, #16149, #16153, #16154, #16172, #16177, #16182, #16199 | condizione ridondante × 100; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #15217 `REL-L <- (ERECTED<=0, ID<=1, LANES<=1.5, LENGTH<=70) [RHS<=0]` | #15355, #15358, #15433, #15497, #15523, #15538, #15546, #15572, #15573, #15617, #15728, #15756, #15758, #15784, #15786, #15787, #15896, #15953, #16041, #16048, #16064, #16079, #16143, #16161, #16197 | a parità di distanza, si tiene la prima nell'ordine del file × 14; condizione ridondante × 11 |
| RHS=REL-L, soglia 0 | #15930 `REL-L <- (LANES<=1.5, LOCATION<=0, MATERIAL<=2, T-OR-D<=15) [RHS<=0]` | #15240, #15590, #16190 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15241 `REL-L <- (CLEAR-G<=15, LENGTH<=150, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #15242, #15267, #15361, #15597, #15653, #16121, #16165 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #15280 `REL-L <- (ERECTED<=0, ID<=1, LOCATION<=15, PURPOSE<=6, T-OR-D<=15, TYPE<=6) [RHS<=0]` | #15431, #15635, #16045 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #15647 `REL-L <- (ERECTED<=0, LENGTH<=100, RIVER<=11, TYPE<=6) [RHS<=0]` | #15304, #15332, #15389, #15527, #15616, #15618, #15717, #15777, #15810, #15829, #15956, #15961, #15962, #15969, #15978, #15996, #16142, #16160 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #15448 `REL-L <- (ERECTED<=2, LANES<=0.9, LENGTH<=150, LOCATION<=2) [RHS<=0]` | #15334, #15351, #15366, #15404, #15407, #15411, #15436, #15498, #15514, #15548, #15561, #15571, #15584, #15624, #15629, #15661, #15721, #15733, #15764, #15773, #15808, #15818, #15823, #15855, #15865, #15868, #15869, #15897, #15901, #15902, #15903, #15906, #15921, #15922, #15959, #15967, #16082, #16084, #16171, #16176, #16179, #16196 | condizione ridondante × 41; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15374 `REL-L <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=20, LOCATION<=1) [RHS<=0]` | #15376, #16031, #16162, #16163 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15439 `REL-L <- (ERECTED<=7, ID<=1, LANES<=1.5, LOCATION<=2, PURPOSE<=6, T-OR-D<=15) [RHS<=0]` | #15885, #16033 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #15652 `REL-L <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=2, TYPE<=4) [RHS<=0]` | #16166 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #15965 `REL-L <- (ERECTED<=0, LANES<=1.5, LOCATION<=2, MATERIAL<=4) [RHS<=0]` | #15656, #15657, #15658, #15664, #15722, #15745, #15768, #15774, #15782, #15794, #15819, #15820, #15827, #15856, #15891, #15904, #16083, #16188 | condizione ridondante × 18 |
| RHS=REL-L, soglia 0 | #15688 `REL-L <- (ERECTED<=0, ID<=1, LOCATION<=9, PURPOSE<=6, T-OR-D<=15) [RHS<=0]` | #15694, #15702, #15726, #15742, #15747, #15750, #15753, #15788, #15836, #15863, #15935, #15991, #16108 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=REL-L, soglia 0 | #16020 `REL-L <- (CLEAR-G<=15, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #15697 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #16136 `REL-L <- (LANES<=0.9, LENGTH<=100, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #15887, #15915, #15936, #15944, #15952, #15987, #16001, #16078, #16090, #16111, #16155, #16159 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #16170 `REL-L <- (ERECTED<=2, ID<=1, LENGTH<=150, MATERIAL<=4, RIVER<=11) [RHS<=0]` | #16189 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #16213 `TYPE <- (ERECTED<=6, LOCATION<=14) [RHS<=8]` | #16212, #16230 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=TYPE, soglia 8 | #16215 `TYPE <- (T-OR-D<=15) [RHS<=8]` | #16218, #16231 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 8 | #16222 `TYPE <- (ERECTED<=15, ID<=2, LOCATION<=14) [RHS<=8]` | #16229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16249 `TYPE <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=8) [RHS<=7]` | #16232, #16286 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16687 `TYPE <- (ERECTED<=6, LOCATION<=1, PURPOSE<=6) [RHS<=7]` | #16233, #16273, #16302, #16306, #16345, #16387, #16595, #16629 | condizione ridondante × 8 |
| RHS=TYPE, soglia 7 | #16234 `TYPE <- (LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=11, SPAN<=5) [RHS<=7]` | #16340, #16370, #16473, #16614 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16374 `TYPE <- (LANES<=1.5, LENGTH<=70, LOCATION<=15, MATERIAL<=4) [RHS<=7]` | #16235, #16272, #16396, #16674 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=TYPE, soglia 7 | #16237 `TYPE <- (ID<=1, LENGTH<=140, RIVER<=11, SPAN<=5) [RHS<=7]` | #16308, #16382, #16404, #16408, #16410, #16625 | condizione ridondante × 6 |
| RHS=TYPE, soglia 7 | #16239 `TYPE <- (ERECTED<=2, LENGTH<=140, SPAN<=5) [RHS<=7]` | #16270, #16316, #16376, #16377, #16390, #16391, #16392, #16496, #16606, #16694, #16729, #16730, #16732, #16734 | condizione ridondante × 14 |
| RHS=TYPE, soglia 7 | #16770 `TYPE <- (ERECTED<=1, LENGTH<=140) [RHS<=7]` | #16240, #16242, #16364, #16421, #16520, #16601, #16602, #16751 | condizione ridondante × 8 |
| RHS=TYPE, soglia 7 | #16697 `TYPE <- (ERECTED<=4, LENGTH<=100, REL-L<=0) [RHS<=7]` | #16243, #16519, #16536, #16559 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #16311 `TYPE <- (LENGTH<=100, MATERIAL<=2, PURPOSE<=6, RIVER<=1) [RHS<=7]` | #16245, #16276, #16278, #16312, #16313, #16351, #16352, #16357, #16359, #16415, #16416, #16479, #16588, #16589, #16590, #16596, #16665, #16666, #16667, #16719, #16720, #16722, #16761 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=TYPE, soglia 7 | #16248 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=2) [RHS<=7]` | #16246, #16255, #16350, #16516 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #16771 `TYPE <- (ERECTED<=2, LENGTH<=80) [RHS<=7]` | #16250, #16251 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16275 `TYPE <- (CLEAR-G<=15, LENGTH<=70, REL-L<=0, RIVER<=1) [RHS<=7]` | #16256, #16257, #16271, #16295, #16343, #16662 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16568 `TYPE <- (ERECTED<=0, REL-L<=0) [RHS<=7]` | #16260, #16283, #16303, #16305, #16309, #16347, #16420, #16451, #16491, #16527, #16603, #16620, #16628, #16653, #16686 | condizione ridondante × 15 |
| RHS=TYPE, soglia 7 | #16495 `TYPE <- (ERECTED<=7, LANES<=0.9, LENGTH<=140, LOCATION<=15) [RHS<=7]` | #16261, #16604 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16304 `TYPE <- (ERECTED<=7, LOCATION<=1, REL-L<=0, SPAN<=5) [RHS<=7]` | #16265, #16292, #16314, #16360, #16372, #16450, #16504, #16627, #16641, #16681, #16759 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=TYPE, soglia 7 | #16269 `TYPE <- (CLEAR-G<=15, ID<=1, LENGTH<=40, PURPOSE<=6) [RHS<=7]` | #16361, #16388, #16480, #16560, #16561, #16569, #16593, #16683, #16702, #16707, #16724, #16725, #16739 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 6 |
| RHS=TYPE, soglia 7 | #16510 `TYPE <- (LENGTH<=90, LOCATION<=1, REL-L<=0) [RHS<=7]` | #16274, #16293, #16294, #16353, #16366, #16403, #16658, #16659, #16660, #16712, #16713, #16714 | condizione ridondante × 12 |
| RHS=TYPE, soglia 7 | #16750 `TYPE <- (ERECTED<=5, LENGTH<=100, MATERIAL<=2) [RHS<=7]` | #16284, #16322, #16329, #16379, #16399, #16646 | condizione ridondante × 6 |
| RHS=TYPE, soglia 7 | #16696 `TYPE <- (ERECTED<=3, LENGTH<=140, REL-L<=0) [RHS<=7]` | #16296, #16330, #16331, #16332, #16398, #16418, #16419, #16481, #16535, #16558, #16566, #16583, #16698, #16708 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16431 `TYPE <- (CLEAR-G<=15, ERECTED<=6, LENGTH<=140, LOCATION<=14) [RHS<=7]` | #16297, #16432, #16433, #16454, #16455, #16458, #16460, #16545, #16663 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16456 `TYPE <- (ERECTED<=15, LENGTH<=100, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #16298, #16521, #16607 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16626 `TYPE <- (ERECTED<=2, LANES<=0.9, LENGTH<=140) [RHS<=7]` | #16317, #16346, #16543, #16772 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #16600 `TYPE <- (ERECTED<=15, LENGTH<=100, MATERIAL<=2, RIVER<=11) [RHS<=7]` | #16325, #16326, #16710 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16505 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=10, SPAN<=3) [RHS<=7]` | #16327, #16470, #16571 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16506 `TYPE <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=15, SPAN<=5) [RHS<=7]` | #16328, #16613 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16656 `TYPE <- (LENGTH<=100, LOCATION<=12, MATERIAL<=2, REL-L<=1) [RHS<=7]` | #16341, #16342, #16363, #16402, #16492, #16657, #16711 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16344 `TYPE <- (CLEAR-G<=15, LENGTH<=90, LOCATION<=12, MATERIAL<=4, REL-L<=0) [RHS<=7]` | #16530, #16615 | condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16354 `TYPE <- (CLEAR-G<=15, LENGTH<=100, LOCATION<=15, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #16375, #16425, #16427, #16542 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16365 `TYPE <- (LENGTH<=100, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=7]` | #16355, #16429, #16528, #16529 | condizione ridondante × 4 |
| RHS=TYPE, soglia 7 | #16577 `TYPE <- (ERECTED<=11, LENGTH<=100, REL-L<=0, SPAN<=5) [RHS<=7]` | #16405, #16477, #16478 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16523 `TYPE <- (CLEAR-G<=15, ID<=1, LENGTH<=100, LOCATION<=11) [RHS<=7]` | #16411, #16471, #16472, #16513, #16524, #16575, #16576, #16695, #16717 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16437 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=70, LOCATION<=11) [RHS<=7]` | #16438, #16692 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16475 `TYPE <- (ERECTED<=5, LENGTH<=100, PURPOSE<=6) [RHS<=7]` | #16727 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16673 `TYPE <- (LANES<=1.5, LENGTH<=70, MATERIAL<=4, RIVER<=11) [RHS<=7]` | #16483 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16502 `TYPE <- (ID<=1, LANES<=1.5, LENGTH<=140, MATERIAL<=2, SPAN<=5) [RHS<=7]` | #16703 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16508 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=8, RIVER<=11) [RHS<=7]` | #16533, #16753 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #16538 `TYPE <- (LENGTH<=70, LOCATION<=10, MATERIAL<=2) [RHS<=7]` | #16517, #16621, #16649 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #16539 `TYPE <- (LENGTH<=30, LOCATION<=15, MATERIAL<=2) [RHS<=7]` | #16622, #16631, #16647 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16544 `TYPE <- (ERECTED<=6, LENGTH<=140, LOCATION<=14, PURPOSE<=7) [RHS<=7]` | #16664 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16546 `TYPE <- (ERECTED<=6, LENGTH<=100, LOCATION<=15, PURPOSE<=7) [RHS<=7]` | #16556, #16557, #16564, #16582, #16584, #16701 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=TYPE, soglia 7 | #16578 `TYPE <- (ERECTED<=5, LENGTH<=100, REL-L<=15, SPAN<=5) [RHS<=7]` | #16763 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16599 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, PURPOSE<=6, RIVER<=11, SPAN<=5) [RHS<=7]` | #16610 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16630 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=150, LOCATION<=15, PURPOSE<=6, SPAN<=5) [RHS<=7]` | #16706 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #16731 `TYPE <- (ERECTED<=11, LENGTH<=100, LOCATION<=15, SPAN<=3) [RHS<=7]` | #16680 | condizione ridondante × 1 |
| RHS=TYPE, soglia 7 | #16746 `TYPE <- (ERECTED<=11, LENGTH<=100, MATERIAL<=4, REL-L<=0, SPAN<=5) [RHS<=7]` | #16747 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17004 `TYPE <- (CLEAR-G<=15, ID<=1, LENGTH<=20, LOCATION<=15) [RHS<=6]` | #16773, #16957, #16958, #16997, #17162, #17185, #17200, #17498 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17131 `TYPE <- (ERECTED<=11, LENGTH<=100, LOCATION<=15, REL-L<=0, RIVER<=13, SPAN<=5) [RHS<=6]` | #16779, #16782, #16784 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #17228 `TYPE <- (CLEAR-G<=15, LENGTH<=60, LOCATION<=2) [RHS<=6]` | #16803, #17227, #17229, #17469, #17470 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17157 `TYPE <- (ERECTED<=3, LENGTH<=60, REL-L<=0) [RHS<=6]` | #16806, #16833, #16868, #16879, #16916, #16994, #17013, #17047, #17061, #17068, #17089, #17219, #17259, #17280, #17328, #17344, #17396 | condizione ridondante × 17 |
| RHS=TYPE, soglia 6 | #16891 `TYPE <- (ERECTED<=0, LANES<=1.5, REL-L<=0) [RHS<=6]` | #16810, #16812, #16950, #16962, #16971, #16973, #17002, #17070, #17082, #17113, #17179, #17256, #17261, #17265, #17301, #17302, #17312, #17315, #17322, #17323, #17347, #17348, #17353, #17383, #17400, #17415, #17416, #17523, #17536, #17537 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #17139 `TYPE <- (ERECTED<=3, LANES<=0.9, LENGTH<=140, REL-L<=1, RIVER<=13) [RHS<=6]` | #16816, #17021, #17091, #17121, #17184, #17482 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16836 `TYPE <- (CLEAR-G<=15, LENGTH<=30, LOCATION<=3, REL-L<=1) [RHS<=6]` | #16837, #16856, #16857, #16858, #16945, #17031, #17123, #17307, #17403, #17484 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #17381 `TYPE <- (ID<=1, LANES<=1.5, LENGTH<=140, RIVER<=1, SPAN<=5) [RHS<=6]` | #16841, #16842, #17459, #17460 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #16860 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=6]` | #16959, #17062, #17125, #17192, #17197, #17226, #17240 | condizione ridondante × 7 |
| RHS=TYPE, soglia 6 | #16892 `TYPE <- (CLEAR-G<=15, ERECTED<=1, LENGTH<=100, SPAN<=5, T-OR-D<=15) [RHS<=6]` | #16870, #17025, #17077, #17080, #17163, #17164, #17165, #17166, #17362, #17370, #17371, #17387, #17390, #17394, #17395, #17435, #17471, #17508, #17509, #17510, #17513, #17515, #17516, #17518, #17519 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=TYPE, soglia 6 | #16904 `TYPE <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=60, MATERIAL<=2, T-OR-D<=15) [RHS<=6]` | #17309 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #16972 `TYPE <- (ERECTED<=15, LENGTH<=20, MATERIAL<=2, RIVER<=11, T-OR-D<=15) [RHS<=6]` | #17212 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #16976 `TYPE <- (ERECTED<=15, LENGTH<=60, LOCATION<=15, MATERIAL<=2, T-OR-D<=15) [RHS<=6]` | #17154 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #16995 `TYPE <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=6]` | #16996, #17018, #17019, #17020, #17032, #17120, #17230, #17308, #17483 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #17076 `TYPE <- (ERECTED<=15, LANES<=0.9, LENGTH<=100, RIVER<=1, T-OR-D<=15) [RHS<=6]` | #16999, #17079, #17081, #17368, #17472, #17473, #17474, #17475 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #17009 `TYPE <- (LANES<=1.5, LENGTH<=140, MATERIAL<=4, PURPOSE<=6, RIVER<=1, SPAN<=5, T-OR-D<=15) [RHS<=6]` | #17063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17026 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=20, RIVER<=11) [RHS<=6]` | #17534 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17384 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=2, SPAN<=5) [RHS<=6]` | #17035, #17533 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17054 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=40, LOCATION<=15, T-OR-D<=15) [RHS<=6]` | #17060, #17203, #17217, #17218 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17056 `TYPE <- (CLEAR-G<=15, ERECTED<=15, LENGTH<=60, LOCATION<=7, T-OR-D<=15) [RHS<=6]` | #17092, #17093 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 6 | #17143 `TYPE <- (LANES<=1.5, LENGTH<=70, MATERIAL<=4, RIVER<=1, T-OR-D<=15) [RHS<=6]` | #17311 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17196 `TYPE <- (CLEAR-G<=15, LANES<=1.5, LENGTH<=70, RIVER<=1, T-OR-D<=15) [RHS<=6]` | #17220 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17458 `TYPE <- (ERECTED<=3, LANES<=1.5, LENGTH<=140, PURPOSE<=7, REL-L<=1, RIVER<=13) [RHS<=6]` | #17215 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17360 `TYPE <- (ERECTED<=7, LENGTH<=70, RIVER<=1, T-OR-D<=15) [RHS<=6]` | #17361 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #17369 `TYPE <- (ERECTED<=3, LANES<=1.5, LENGTH<=140, MATERIAL<=4, RIVER<=11, T-OR-D<=15) [RHS<=6]` | #17511 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #17410 `TYPE <- (CLEAR-G<=15, ERECTED<=1, LANES<=1.5, LENGTH<=100, T-OR-D<=15) [RHS<=6]` | #17517 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #17557 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1) [RHS<=5]` | #17547, #17556, #17563, #17564, #17582, #17595, #17604, #17611, #17624, #17625, #17630, #17642, #17646, #17647, #17648, #17670, #17684, #17686, #17703, #17704, #17706, #17714, #17719, #17720, #17726, #17730, #17736, #17738, #17746, #17753, #17776, #17813, #17814 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 5 | #17549 `TYPE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=80, REL-L<=1, RIVER<=1, T-OR-D<=15) [RHS<=5]` | #17612 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #17609 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=5]` | #17649, #17794, #17800, #17801 | condizione ridondante × 4 |
| RHS=TYPE, soglia 5 | #17655 `TYPE <- (ERECTED<=1, LANES<=1.5, LENGTH<=140, RIVER<=1, T-OR-D<=15) [RHS<=5]` | #17656, #17688, #17689, #17727, #17752, #17761, #17802, #17803, #17810 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 5 | #17700 `TYPE <- (CLEAR-G<=15, ERECTED<=1, LENGTH<=70, T-OR-D<=15) [RHS<=5]` | #17705 | condizione ridondante × 1 |
| RHS=TYPE, soglia 5 | #17771 `TYPE <- (CLEAR-G<=15, LENGTH<=70, LOCATION<=1, PURPOSE<=7, REL-L<=1, T-OR-D<=15) [RHS<=5]` | #17758, #17759, #17760, #17777, #17778, #17779, #17805, #17806 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #18091 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1, T-OR-D<=15) [RHS<=0]` | #17847, #17869, #17921, #18053, #18102, #18175, #18176, #18218, #18273, #18290, #18291, #18418, #18430, #18432, #18433, #18434, #18486, #18538, #18550 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=TYPE, soglia 0 | #18264 `TYPE <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=60, REL-L<=1) [RHS<=0]` | #17850, #17881, #17882, #17883, #17964, #18040, #18134, #18164, #18250, #18356, #18414, #18415, #18416, #18464, #18469, #18471, #18472, #18494, #18576, #18578, #18641, #18642, #18643, #18787, #18797 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #18083 `TYPE <- (CLEAR-G<=15, LANES<=0.9, LENGTH<=0, REL-L<=1, RIVER<=11) [RHS<=0]` | #17855, #17871, #17872, #17922, #17943, #17965, #17988, #18022, #18067, #18106, #18193, #18206, #18300, #18367, #18404, #18752 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #18148 `TYPE <- (LENGTH<=70, LOCATION<=1, MATERIAL<=2, REL-L<=1, T-OR-D<=15) [RHS<=0]` | #17898, #18133, #18149, #18237, #18280, #18281, #18664, #18728, #18762, #18773, #18774 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #17904 `TYPE <- (CLEAR-G<=15, ERECTED<=3, LENGTH<=120, REL-L<=1, RIVER<=13, SPAN<=5) [RHS<=0]` | #18772 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #17912 `TYPE <- (ERECTED<=15, LENGTH<=50, LOCATION<=15, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #18002, #18636, #18637 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #18776 `TYPE <- (ID<=1, LANES<=1.5, LENGTH<=140, MATERIAL<=2, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=0]` | #18017 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #18402 `TYPE <- (CLEAR-G<=15, ERECTED<=2, LENGTH<=60, T-OR-D<=15) [RHS<=0]` | #18122, #18424, #18601 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #18246 `TYPE <- (ERECTED<=2, LANES<=0.9, LENGTH<=120, RIVER<=1, T-OR-D<=15) [RHS<=0]` | #18171, #18185, #18248, #18345, #18353, #18355, #18508, #18513, #18515, #18555, #18613, #18640, #18706, #18764, #18804 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=TYPE, soglia 0 | #18267 `TYPE <- (ERECTED<=15, LENGTH<=140, LOCATION<=14, PURPOSE<=3, REL-L<=1, RIVER<=13, SPAN<=5) [RHS<=0]` | #18269, #18271, #18272 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #18561 `TYPE <- (ID<=2, LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=0]` | #18666 | condizione ridondante × 1 |
| RHS=TYPE, soglia 0 | #18577 `TYPE <- (ERECTED<=15, LENGTH<=50, LOCATION<=15, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #18608, #18677, #18841 | condizione ridondante × 3 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 6686 | `PURPOSE <- (SPAN<=15) [RHS<=8]` | 344 |
| 6689 | `PURPOSE <- (LOCATION<=15) [RHS<=8]` | 271 |

Copertura: Cov(A→B) = 51.76%, Cov(B→A) = 100.00%; il minimo è 51.76%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18844 a 16145 regole riduce il termine quadratico di circa **1.4 volte** ((18844/16145)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 15520 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_28_2/soglia_15/rfd_potate_bridges_28_2_soglia_15.csv`
