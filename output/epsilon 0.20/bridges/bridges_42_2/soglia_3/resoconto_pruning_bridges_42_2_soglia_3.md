# Potatura semantica delle RFD — bridges_42_2, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_bridges.csv`
- Dataset: `bridges_42_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1830 |
| RFD dopo il pruning | 1417 |
| RFD rimosse | 413 |
| Riduzione | 22.6% |
| Gruppi (RHS, soglia RHS) | 25 |
| Cluster totali | 1417 |
| Cluster con più di una RFD | 102 |
| Cluster da una sola RFD | 1315 |
| RFD con donor set vuoto (non fuse) | 1258 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.67x |

## Lettura del risultato

La riduzione è 22.6% (413 regole su 1830). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 102 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=CLEAR-G, soglia RHS=0. Cluster di 4 regole; rappresentante scelta: #826 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 803 | `CLEAR-G <- (LENGTH<=10, MATERIAL<=3, PURPOSE<=3, RIVER<=1) [RHS<=0]` | 4 | 6 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 826 | `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | 3 | 6 | 0.0000 | 0.0000 | **rappresentante** |

La regola #803 ha 4 attributi LHS contro 3 di #826, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 12 regole; rappresentante scelta: #1059 `T-OR-D <- (CLEAR-G<=3, LENGTH<=20, TYPE<=3) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 915 | `T-OR-D <- (LENGTH<=30, LOCATION<=3, TYPE<=3) [RHS<=0]` | 3 | 5 | 1.0000 | 0.0000 | sbilanciata (somma distanze 1.0000 contro 0.0000) |
| 1027 | `T-OR-D <- (LENGTH<=30, RIVER<=1, TYPE<=3) [RHS<=0]` | 3 | 6 | 0.1667 | 0.0000 | sbilanciata (somma distanze 0.1667 contro 0.0000) |
| 1059 | `T-OR-D <- (CLEAR-G<=3, LENGTH<=20, TYPE<=3) [RHS<=0]` | 3 | 3 | 0.0000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1059 ha la somma di distanze minima (0.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #915 (1.0000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=PURPOSE, soglia 0 | #384 `PURPOSE <- (LANES<=0.3, LOCATION<=0, REL-L<=0) [RHS<=0]` | #390, #456, #484, #496 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #412 `PURPOSE <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, T-OR-D<=3) [RHS<=0]` | #432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #750 `LANES <- (ERECTED<=3, LENGTH<=10) [RHS<=0]` | #632, #651 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #645 `LANES <- (CLEAR-G<=3, ERECTED<=0, RIVER<=1, SPAN<=3, TYPE<=3) [RHS<=0]` | #633, #646, #661, #670, #685, #694, #697, #698, #715, #723, #724, #730, #731, #732 | condizione ridondante × 14 |
| RHS=LANES, soglia 0 | #634 `LANES <- (ERECTED<=3, LENGTH<=30, SPAN<=3) [RHS<=0]` | #648, #660, #716 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #682 `LANES <- (CLEAR-G<=3, ERECTED<=0, LOCATION<=1, PURPOSE<=3) [RHS<=0]` | #635, #638, #639, #640, #641, #643, #649, #650, #654, #655, #656, #657, #662, #663, #665, #666, #673, #674, #675, #676, #678, #680, #681, #684, #690, #691, #692, #695, #696, #699, #700, #701, #703, #718, #722, #726, #727, #734, #735, #736, #739, #744, #747, #751 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #644 `LANES <- (ERECTED<=3, LENGTH<=30, RIVER<=3) [RHS<=0]` | #637, #672, #702, #717, #741, #742, #748 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #652 `LANES <- (ID<=1, LENGTH<=0, PURPOSE<=3, SPAN<=3) [RHS<=0]` | #653, #658, #659, #664, #687, #705, #711, #733 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #728 `LANES <- (CLEAR-G<=3, ERECTED<=3, LOCATION<=1, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #667 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #737 `LANES <- (CLEAR-G<=3, ERECTED<=0, PURPOSE<=3, RIVER<=1, SPAN<=3) [RHS<=0]` | #677 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #679 `LANES <- (LENGTH<=30, LOCATION<=1, PURPOSE<=3, TYPE<=3) [RHS<=0]` | #686, #712 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #689 `LANES <- (CLEAR-G<=3, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #752 `CLEAR-G <- (LENGTH<=30, LOCATION<=3, MATERIAL<=3, TYPE<=3) [RHS<=0]` | #779, #829, #839, #864, #901 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #753 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, REL-L<=1, SPAN<=3) [RHS<=0]` | #755, #774, #776, #780, #791, #808, #812, #816, #820, #835, #837, #846, #862, #865, #871, #880, #894 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #754 `CLEAR-G <- (ID<=2, LENGTH<=20, MATERIAL<=2, RIVER<=3, SPAN<=3) [RHS<=0]` | #783 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #758 `CLEAR-G <- (LOCATION<=0, MATERIAL<=3, TYPE<=3) [RHS<=0]` | #873 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #761 `CLEAR-G <- (ID<=1, LENGTH<=30, RIVER<=3, SPAN<=3) [RHS<=0]` | #854, #863, #900 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #772 `CLEAR-G <- (LANES<=0.3, LENGTH<=30, MATERIAL<=3, REL-L<=1) [RHS<=0]` | #765, #782, #789, #813, #822, #834, #841, #845, #849 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #766 `CLEAR-G <- (LENGTH<=30, LOCATION<=2, TYPE<=3) [RHS<=0]` | #768, #770, #781, #787, #794, #798, #809, #811, #879 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #769 `CLEAR-G <- (ERECTED<=3, LENGTH<=30, RIVER<=3) [RHS<=0]` | #893, #896 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #771 `CLEAR-G <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #804, #814, #827 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #805 `CLEAR-G <- (LENGTH<=0, MATERIAL<=2, SPAN<=3) [RHS<=0]` | #777, #785, #797, #890, #895 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #793 `CLEAR-G <- (LENGTH<=30, LOCATION<=3, MATERIAL<=3, SPAN<=3) [RHS<=0]` | #855 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #802 `CLEAR-G <- (ERECTED<=3, ID<=1, LANES<=0.3, LOCATION<=1) [RHS<=0]` | #840, #899 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #826 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #803, #852, #853 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #806 `CLEAR-G <- (LENGTH<=20, PURPOSE<=3, REL-L<=0, RIVER<=3) [RHS<=0]` | #824, #832, #857 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #902 `CLEAR-G <- (ERECTED<=0, LENGTH<=30) [RHS<=0]` | #810, #838, #884 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #818 `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, RIVER<=3, T-OR-D<=3) [RHS<=0]` | #815 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #817 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, RIVER<=1, T-OR-D<=3) [RHS<=0]` | #874 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #823 `CLEAR-G <- (LANES<=0.3, LOCATION<=1, PURPOSE<=3, REL-L<=3, TYPE<=3) [RHS<=0]` | #878, #882 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #831 `CLEAR-G <- (LENGTH<=30, LOCATION<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #888 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #860 `CLEAR-G <- (LENGTH<=30, REL-L<=0, RIVER<=3, TYPE<=3) [RHS<=0]` | #836, #844, #885 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #842 `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, REL-L<=1, RIVER<=3) [RHS<=0]` | #876 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #847 `CLEAR-G <- (LANES<=0.3, LENGTH<=30, MATERIAL<=3, RIVER<=3, SPAN<=3) [RHS<=0]` | #875 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #866 `CLEAR-G <- (ERECTED<=3, LENGTH<=30, REL-L<=0) [RHS<=0]` | #848, #868, #872, #881 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #886 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, RIVER<=1, SPAN<=3) [RHS<=0]` | #858 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #906 `T-OR-D <- (LANES<=0.3, LENGTH<=30, SPAN<=3, TYPE<=3) [RHS<=0]` | #905, #933, #940, #989 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #953 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #907 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #910 `T-OR-D <- (LENGTH<=0, SPAN<=3) [RHS<=0]` | #1048 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #921 `T-OR-D <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=2, SPAN<=3) [RHS<=0]` | #911 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #913 `T-OR-D <- (LANES<=0.3, LENGTH<=10, PURPOSE<=3, RIVER<=3) [RHS<=0]` | #957, #960 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #914 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=3) [RHS<=0]` | #926, #938, #1016 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #1059 `T-OR-D <- (CLEAR-G<=3, LENGTH<=20, TYPE<=3) [RHS<=0]` | #915, #923, #954, #956, #963, #986, #998, #1017, #1026, #1027, #1034 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=T-OR-D, soglia 0 | #917 `T-OR-D <- (LANES<=0.3, LENGTH<=20, PURPOSE<=3, SPAN<=3) [RHS<=0]` | #1002 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #922 `T-OR-D <- (CLEAR-G<=3, LENGTH<=20, LOCATION<=3, SPAN<=3) [RHS<=0]` | #918, #944, #969 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #1057 `T-OR-D <- (LENGTH<=10, LOCATION<=3, SPAN<=3) [RHS<=0]` | #945, #1052 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #947 `T-OR-D <- (LENGTH<=30, LOCATION<=2, MATERIAL<=3, SPAN<=3) [RHS<=0]` | #1006 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #948 `T-OR-D <- (LENGTH<=20, LOCATION<=3, MATERIAL<=3, SPAN<=3) [RHS<=0]` | #1005 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #958 `T-OR-D <- (ID<=1, LANES<=0.3, LOCATION<=0) [RHS<=0]` | #949, #959, #968, #1029, #1041, #1054 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #979 `T-OR-D <- (ID<=1, LENGTH<=30, SPAN<=3) [RHS<=0]` | #975 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1042 `T-OR-D <- (LANES<=0.3, LENGTH<=10, LOCATION<=3) [RHS<=0]` | #976, #983, #984, #1060 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #987 `T-OR-D <- (LENGTH<=30, LOCATION<=0) [RHS<=0]` | #985, #1033, #1043 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #988 `T-OR-D <- (ID<=1, LANES<=0.3, LENGTH<=30, RIVER<=3) [RHS<=0]` | #1000, #1014, #1024 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #990 `T-OR-D <- (CLEAR-G<=3, LENGTH<=20, LOCATION<=3, PURPOSE<=3) [RHS<=0]` | #991, #1049, #1050, #1053 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1039 `T-OR-D <- (ID<=1, LANES<=0.3, LOCATION<=2, REL-L<=1, SPAN<=3) [RHS<=0]` | #996 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1047 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=3) [RHS<=0]` | #1001 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #1083 `MATERIAL <- (LANES<=0.3, LOCATION<=2, PURPOSE<=3, REL-L<=0, RIVER<=3, SPAN<=3) [RHS<=3]` | #1066, #1091, #1098 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1077 `MATERIAL <- (CLEAR-G<=3, LENGTH<=20, LOCATION<=3) [RHS<=3]` | #1067, #1069, #1072, #1079, #1103 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1070 `MATERIAL <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=30) [RHS<=3]` | #1087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1078 `MATERIAL <- (LENGTH<=30, LOCATION<=1, REL-L<=0) [RHS<=3]` | #1081, #1092 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #1088 `MATERIAL <- (LENGTH<=20, REL-L<=0, RIVER<=3) [RHS<=3]` | #1094, #1101 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #1095 `MATERIAL <- (ID<=1, LOCATION<=0, REL-L<=0) [RHS<=3]` | #1089 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1111 `MATERIAL <- (LENGTH<=20, LOCATION<=2, TYPE<=3) [RHS<=0]` | #1105, #1106, #1109, #1120, #1129, #1137, #1140, #1148, #1150, #1170, #1175, #1179, #1183, #1195, #1210, #1212, #1213, #1216 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1121 `MATERIAL <- (LENGTH<=20, RIVER<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #1110, #1136, #1193 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #1112 `MATERIAL <- (LENGTH<=30, LOCATION<=1, TYPE<=3) [RHS<=0]` | #1127, #1206 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #1134 `MATERIAL <- (CLEAR-G<=3, LOCATION<=0, REL-L<=0, TYPE<=3) [RHS<=0]` | #1113 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1117 `MATERIAL <- (ERECTED<=3, LENGTH<=30, RIVER<=3) [RHS<=0]` | #1116, #1122, #1131, #1143, #1147, #1151, #1152, #1153, #1156, #1158, #1164, #1168, #1172, #1178, #1180, #1181, #1200, #1202, #1204, #1214, #1218, #1223, #1229 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #1230 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #1128, #1142 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #1203 `MATERIAL <- (ERECTED<=3, LENGTH<=10, REL-L<=3) [RHS<=0]` | #1132, #1174 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #1227 `MATERIAL <- (CLEAR-G<=3, LENGTH<=20, TYPE<=3) [RHS<=0]` | #1133, #1173, #1192, #1220, #1224 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #1146 `MATERIAL <- (ID<=1, LOCATION<=0, REL-L<=0, TYPE<=3) [RHS<=0]` | #1160 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1184 `MATERIAL <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=20, REL-L<=3, SPAN<=3) [RHS<=0]` | #1191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1190 `MATERIAL <- (LANES<=0.3, LENGTH<=20, REL-L<=0, RIVER<=3) [RHS<=0]` | #1185, #1228 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #1225 `MATERIAL <- (ERECTED<=3, LENGTH<=30, LOCATION<=3) [RHS<=0]` | #1201 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #1246 `SPAN <- (ERECTED<=1, ID<=1, LANES<=0.3, LOCATION<=3, MATERIAL<=3, REL-L<=3) [RHS<=0]` | #1251, #1262, #1274, #1283, #1292, #1298, #1336, #1338, #1340 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #1344 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, PURPOSE<=3) [RHS<=2]` | #1383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1346 `REL-L <- (LENGTH<=10, MATERIAL<=3, RIVER<=3) [RHS<=2]` | #1370, #1373 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1348 `REL-L <- (ERECTED<=3, ID<=1, PURPOSE<=3, RIVER<=3, T-OR-D<=3) [RHS<=2]` | #1351, #1401 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #1407 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=3, SPAN<=3) [RHS<=2]` | #1349 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1350 `REL-L <- (LENGTH<=30, LOCATION<=0) [RHS<=2]` | #1364, #1394 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1395 `REL-L <- (LENGTH<=10, MATERIAL<=2, SPAN<=3) [RHS<=2]` | #1352, #1396 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1353 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=3) [RHS<=2]` | #1372 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1354 `REL-L <- (ID<=1, LENGTH<=30, PURPOSE<=3) [RHS<=2]` | #1358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1359 `REL-L <- (LENGTH<=30, LOCATION<=3, TYPE<=3) [RHS<=2]` | #1367, #1371, #1376, #1385, #1386, #1389, #1410 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #1361 `REL-L <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=3) [RHS<=2]` | #1360 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1366 `REL-L <- (LANES<=0.3, LENGTH<=30, PURPOSE<=3) [RHS<=2]` | #1365, #1377 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1379 `REL-L <- (ID<=1, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #1388, #1397, #1402 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1404 `REL-L <- (ERECTED<=2, PURPOSE<=3, RIVER<=3, T-OR-D<=3) [RHS<=2]` | #1413 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1437 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, SPAN<=3) [RHS<=1]` | #1416 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #1423 `REL-L <- (LENGTH<=20, LOCATION<=3, TYPE<=3) [RHS<=1]` | #1428, #1445, #1449, #1457, #1473, #1480, #1490, #1493, #1494 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1451 `REL-L <- (ID<=1, LANES<=0.3, LOCATION<=0) [RHS<=1]` | #1425, #1427, #1439, #1443, #1446, #1479, #1488, #1498, #1501 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #1491 `REL-L <- (LENGTH<=0, RIVER<=3, TYPE<=3) [RHS<=1]` | #1433, #1450 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #1447 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=3, SPAN<=3, TYPE<=3) [RHS<=1]` | #1466, #1499 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1453 `REL-L <- (ERECTED<=0, ID<=2, T-OR-D<=3, TYPE<=3) [RHS<=1]` | #1464, #1478 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #1626 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #1504, #1583 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #1514 `REL-L <- (LENGTH<=10, RIVER<=1, SPAN<=3, TYPE<=3) [RHS<=0]` | #1505, #1510, #1529, #1532, #1537, #1550, #1556, #1559, #1574, #1585, #1587, #1588, #1596 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #1631 `REL-L <- (LENGTH<=0, LOCATION<=0, SPAN<=3) [RHS<=0]` | #1507, #1509, #1517, #1520, #1544, #1554, #1558, #1568, #1597, #1606, #1640, #1647 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #1521 `REL-L <- (LENGTH<=30, LOCATION<=0, TYPE<=3) [RHS<=0]` | #1508, #1522, #1528, #1552, #1553, #1561, #1575, #1595, #1621 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #1513 `REL-L <- (LENGTH<=0, RIVER<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #1530, #1560, #1562, #1570, #1622 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #1639 `REL-L <- (ID<=1, LENGTH<=30, LOCATION<=0) [RHS<=0]` | #1527, #1551, #1557, #1563, #1580, #1598, #1609, #1645 | condizione ridondante × 8 |
| RHS=REL-L, soglia 0 | #1650 `REL-L <- (LANES<=0.3, LENGTH<=30, LOCATION<=3, TYPE<=3) [RHS<=0]` | #1549, #1586, #1599, #1610 | condizione ridondante × 4 |
| RHS=REL-L, soglia 0 | #1594 `REL-L <- (LANES<=0.3, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #1642 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=REL-L, soglia RHS=2) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1356 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, RIVER<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | 19 |
| 1357 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=2]` | 22 |

Copertura: Cov(A→B) = 73.68%, Cov(B→A) = 70.00%; il minimo è 70.00%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1830 a 1417 regole riduce il termine quadratico di circa **1.7 volte** ((1830/1417)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1258 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_42_2/soglia_3/rfd_potate_bridges_42_2_soglia_3.csv`
