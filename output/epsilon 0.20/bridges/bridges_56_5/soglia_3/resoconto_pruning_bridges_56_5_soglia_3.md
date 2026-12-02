# Potatura semantica delle RFD — bridges_56_5, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_bridges.csv`
- Dataset: `bridges_56_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1830 |
| RFD dopo il pruning | 1483 |
| RFD rimosse | 347 |
| Riduzione | 19.0% |
| Gruppi (RHS, soglia RHS) | 25 |
| Cluster totali | 1483 |
| Cluster con più di una RFD | 111 |
| Cluster da una sola RFD | 1372 |
| RFD con donor set vuoto (non fuse) | 1267 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.52x |

## Lettura del risultato

La riduzione è 19.0% (347 regole su 1830). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 111 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=REL-L, soglia RHS=2. Cluster di 3 regole; rappresentante scelta: #1411 `REL-L <- (LENGTH<=10, PURPOSE<=3) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1353 | `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=3) [RHS<=2]` | 3 | 13 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 1411 | `REL-L <- (LENGTH<=10, PURPOSE<=3) [RHS<=2]` | 2 | 13 | 0.0000 | 0.0000 | **rappresentante** |

La regola #1353 ha 3 attributi LHS contro 2 di #1411, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=REL-L, soglia RHS=1. Cluster di 4 regole; rappresentante scelta: #1490 `REL-L <- (LENGTH<=10, RIVER<=1, TYPE<=3) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1490 | `REL-L <- (LENGTH<=10, RIVER<=1, TYPE<=3) [RHS<=1]` | 3 | 6 | 0.1667 | 0.0000 | **rappresentante** |
| 1491 | `REL-L <- (LENGTH<=0, RIVER<=3, TYPE<=3) [RHS<=1]` | 3 | 5 | 0.3333 | 0.1667 | sbilanciata (somma distanze 0.3333 contro 0.1667) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1490 ha la somma di distanze minima (0.1667). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1491 (0.3333). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 3 | #264 `LOCATION <- (ERECTED<=3, LENGTH<=30, PURPOSE<=3, RIVER<=3) [RHS<=3]` | #252, #283 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 3 | #256 `LOCATION <- (ERECTED<=3, LENGTH<=20, RIVER<=3) [RHS<=3]` | #253, #272, #275, #277, #278 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 3 | #285 `LOCATION <- (ERECTED<=0, LENGTH<=30) [RHS<=3]` | #276 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 2 | #317 `LOCATION <- (ERECTED<=3, LENGTH<=30, PURPOSE<=3, TYPE<=3) [RHS<=2]` | #294, #304, #324 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 1 | #339 `LOCATION <- (ERECTED<=0, LENGTH<=30, TYPE<=3) [RHS<=1]` | #338, #341, #343, #344, #345, #348 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #368 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=3, MATERIAL<=3, TYPE<=3) [RHS<=0]` | #376, #379, #400, #440, #454, #483, #487 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #394 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=3, TYPE<=3) [RHS<=0]` | #375, #386, #396, #402, #414, #415, #416, #420, #424, #425, #428, #437, #446, #459, #470, #503 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #381 `PURPOSE <- (ERECTED<=0, LANES<=0.3, REL-L<=0, T-OR-D<=3) [RHS<=0]` | #387, #392, #399, #469, #493, #506 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #383 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=3, TYPE<=3) [RHS<=0]` | #398 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #384 `PURPOSE <- (LANES<=0.3, LOCATION<=0, REL-L<=0) [RHS<=0]` | #390 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #403 `PURPOSE <- (ID<=1, LANES<=0.3, LOCATION<=3, MATERIAL<=2, SPAN<=3) [RHS<=0]` | #404, #510 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #412 `PURPOSE <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, T-OR-D<=3) [RHS<=0]` | #432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #450 `PURPOSE <- (LANES<=0.3, LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #426, #431, #452, #460, #477, #486 | condizione ridondante × 6 |
| RHS=CLEAR-G, soglia 0 | #788 `CLEAR-G <- (LENGTH<=10, LOCATION<=3, MATERIAL<=3) [RHS<=0]` | #752, #804, #814, #827, #893 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #886 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, RIVER<=1, SPAN<=3) [RHS<=0]` | #754 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #794 `CLEAR-G <- (ERECTED<=3, LANES<=0.3, LOCATION<=1, TYPE<=3) [RHS<=0]` | #764, #802, #840, #899 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #772 `CLEAR-G <- (LANES<=0.3, LENGTH<=30, MATERIAL<=3, REL-L<=1) [RHS<=0]` | #765, #782, #806, #808, #832, #834, #841, #842, #844, #845, #849, #852 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #771 `CLEAR-G <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #779, #829, #864, #901 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #826 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #789, #803, #813, #815, #817, #818, #824, #853, #857, #860, #876, #878, #885, #888 | condizione ridondante × 14 |
| RHS=CLEAR-G, soglia 0 | #810 `CLEAR-G <- (LANES<=0.3, LOCATION<=1, REL-L<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #823 `CLEAR-G <- (LANES<=0.3, LOCATION<=1, PURPOSE<=3, REL-L<=3, TYPE<=3) [RHS<=0]` | #881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #872 `CLEAR-G <- (LANES<=0.3, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #882 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1039 `T-OR-D <- (ID<=1, LANES<=0.3, LOCATION<=2, REL-L<=1, SPAN<=3) [RHS<=0]` | #904, #916, #925, #982, #1058 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #915 `T-OR-D <- (LENGTH<=30, LOCATION<=3, TYPE<=3) [RHS<=0]` | #905, #1053 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #906 `T-OR-D <- (LANES<=0.3, LENGTH<=30, SPAN<=3, TYPE<=3) [RHS<=0]` | #933, #940 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #953 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #907 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #911 `T-OR-D <- (LANES<=0.3, LENGTH<=20, PURPOSE<=3, RIVER<=3, SPAN<=3) [RHS<=0]` | #918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #1060 `T-OR-D <- (LENGTH<=10, LOCATION<=3, PURPOSE<=3) [RHS<=0]` | #913, #976, #990 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #914 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=3) [RHS<=0]` | #958, #1016, #1029, #1054 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #1057 `T-OR-D <- (LENGTH<=10, LOCATION<=3, SPAN<=3) [RHS<=0]` | #922, #944, #945, #969 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #1027 `T-OR-D <- (LENGTH<=30, RIVER<=1, TYPE<=3) [RHS<=0]` | #923, #954, #956, #963, #1005, #1034 | condizione ridondante × 6 |
| RHS=T-OR-D, soglia 0 | #931 `T-OR-D <- (ERECTED<=2, LOCATION<=3, REL-L<=3, TYPE<=3) [RHS<=0]` | #937, #951, #967, #1003, #1022, #1028, #1063 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #938 `T-OR-D <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, SPAN<=3) [RHS<=0]` | #959, #1041 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #943 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=3, REL-L<=3, RIVER<=3) [RHS<=0]` | #955, #993, #1045 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #947 `T-OR-D <- (LENGTH<=30, LOCATION<=2, MATERIAL<=3, SPAN<=3) [RHS<=0]` | #984, #991, #1006, #1052 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #948 `T-OR-D <- (LENGTH<=20, LOCATION<=3, MATERIAL<=3, SPAN<=3) [RHS<=0]` | #989, #1026 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #960 `T-OR-D <- (LANES<=0.3, LENGTH<=30, PURPOSE<=3, REL-L<=1) [RHS<=0]` | #964, #1002 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #965 `T-OR-D <- (CLEAR-G<=3, LENGTH<=30, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #992, #1035 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #968 `T-OR-D <- (ID<=1, LANES<=0.3, LOCATION<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #972, #996 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #970 `T-OR-D <- (ERECTED<=3, REL-L<=0, RIVER<=1, SPAN<=3, TYPE<=3) [RHS<=0]` | #971, #1018, #1019, #1025, #1046 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #979 `T-OR-D <- (ID<=1, LENGTH<=30, SPAN<=3) [RHS<=0]` | #975 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #987 `T-OR-D <- (LENGTH<=30, LOCATION<=0) [RHS<=0]` | #985, #1043 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #1059 `T-OR-D <- (CLEAR-G<=3, LENGTH<=20, TYPE<=3) [RHS<=0]` | #986, #998, #1017 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #988 `T-OR-D <- (ID<=1, LANES<=0.3, LENGTH<=30, RIVER<=3) [RHS<=0]` | #1000, #1014, #1024 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #1042 `T-OR-D <- (LANES<=0.3, LENGTH<=10, LOCATION<=3) [RHS<=0]` | #1049, #1050 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #1065 `MATERIAL <- (LENGTH<=0, LOCATION<=0) [RHS<=3]` | #1102 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #1083 `MATERIAL <- (LANES<=0.3, LOCATION<=2, PURPOSE<=3, REL-L<=0, RIVER<=3, SPAN<=3) [RHS<=3]` | #1066, #1098 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1067 `MATERIAL <- (ID<=1, LENGTH<=30, LOCATION<=3, REL-L<=0) [RHS<=3]` | #1072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1099 `MATERIAL <- (ID<=1, LENGTH<=20, LOCATION<=1) [RHS<=3]` | #1068, #1103 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #1069 `MATERIAL <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=3, PURPOSE<=3) [RHS<=3]` | #1093 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1076 `MATERIAL <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=1) [RHS<=3]` | #1078 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1077 `MATERIAL <- (CLEAR-G<=3, LENGTH<=20, LOCATION<=3) [RHS<=3]` | #1079, #1088 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #1147 `MATERIAL <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=3) [RHS<=0]` | #1105, #1106, #1120, #1143, #1152, #1153, #1200 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #1108 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=3) [RHS<=0]` | #1135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1109 `MATERIAL <- (ID<=1, LENGTH<=30, PURPOSE<=3, TYPE<=3) [RHS<=0]` | #1126, #1137, #1148, #1178, #1192, #1207, #1210, #1213 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #1114 `MATERIAL <- (ID<=1, LANES<=0.3, LENGTH<=30, LOCATION<=1) [RHS<=0]` | #1110, #1141, #1171, #1179, #1186 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #1111 `MATERIAL <- (LENGTH<=20, LOCATION<=2, TYPE<=3) [RHS<=0]` | #1227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1112 `MATERIAL <- (LENGTH<=30, LOCATION<=1, TYPE<=3) [RHS<=0]` | #1118, #1134 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1113 `MATERIAL <- (CLEAR-G<=3, LOCATION<=1, PURPOSE<=3, REL-L<=0, TYPE<=3) [RHS<=0]` | #1159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1119 `MATERIAL <- (LENGTH<=0, LOCATION<=0, REL-L<=1) [RHS<=0]` | #1115, #1144, #1222 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1116 `MATERIAL <- (LENGTH<=30, PURPOSE<=3, RIVER<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #1136, #1156, #1177, #1193 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #1117 `MATERIAL <- (ERECTED<=3, LENGTH<=30, RIVER<=3) [RHS<=0]` | #1174, #1187, #1221, #1229 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1121 `MATERIAL <- (LENGTH<=20, RIVER<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #1164, #1224 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #1165 `MATERIAL <- (LANES<=0.3, LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #1122, #1129, #1130, #1138, #1168, #1173, #1176, #1180, #1181, #1198, #1215, #1218 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #1128 `MATERIAL <- (ERECTED<=3, LENGTH<=30, TYPE<=3) [RHS<=0]` | #1195, #1204, #1225 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1203 `MATERIAL <- (ERECTED<=3, LENGTH<=10, REL-L<=3) [RHS<=0]` | #1131, #1132 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #1226 `MATERIAL <- (ID<=1, LENGTH<=30, LOCATION<=0) [RHS<=0]` | #1133, #1155, #1183 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #1140 `MATERIAL <- (LENGTH<=20, PURPOSE<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #1170 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1216 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #1150, #1161, #1190, #1231 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #1151 `MATERIAL <- (CLEAR-G<=3, LENGTH<=30, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #1185, #1208, #1214 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #1157 `MATERIAL <- (LANES<=0.3, LOCATION<=2, PURPOSE<=3, REL-L<=0, SPAN<=3, TYPE<=3) [RHS<=0]` | #1217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1158 `MATERIAL <- (LENGTH<=30, LOCATION<=2, PURPOSE<=3, TYPE<=3) [RHS<=0]` | #1228 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1162 `MATERIAL <- (ERECTED<=0, PURPOSE<=3, RIVER<=3) [RHS<=0]` | #1211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1223 `MATERIAL <- (LENGTH<=30, REL-L<=0, SPAN<=3, TYPE<=3) [RHS<=0]` | #1172, #1175, #1202 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #1201 `MATERIAL <- (CLEAR-G<=3, LENGTH<=20, PURPOSE<=3, SPAN<=3) [RHS<=0]` | #1184 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1191 `MATERIAL <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=20, RIVER<=3, SPAN<=3) [RHS<=0]` | #1199 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #1240 `SPAN <- (ERECTED<=0, LANES<=0.3, LOCATION<=2) [RHS<=0]` | #1256, #1257 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #1269 `SPAN <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=0]` | #1309, #1310 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1413 `REL-L <- (ERECTED<=2, PURPOSE<=3, RIVER<=3, SPAN<=3) [RHS<=2]` | #1351 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1411 `REL-L <- (LENGTH<=10, PURPOSE<=3) [RHS<=2]` | #1353, #1368 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1359 `REL-L <- (LENGTH<=30, LOCATION<=3, TYPE<=3) [RHS<=2]` | #1371, #1375 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1360 `REL-L <- (CLEAR-G<=3, LENGTH<=30, RIVER<=3, T-OR-D<=3) [RHS<=2]` | #1378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1361 `REL-L <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=3) [RHS<=2]` | #1373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1415 `REL-L <- (ERECTED<=2, LENGTH<=30) [RHS<=2]` | #1362, #1406, #1414 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #1365 `REL-L <- (ID<=2, LENGTH<=30, PURPOSE<=3, RIVER<=3) [RHS<=2]` | #1387 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1366 `REL-L <- (LANES<=0.3, LENGTH<=30, PURPOSE<=3) [RHS<=2]` | #1372 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1376 `REL-L <- (LENGTH<=30, MATERIAL<=3, TYPE<=3) [RHS<=2]` | #1389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1392 `REL-L <- (ERECTED<=3, RIVER<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | #1380, #1397 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1386 `REL-L <- (LANES<=0.3, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #1395, #1396 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1403 `REL-L <- (ERECTED<=3, LOCATION<=3, SPAN<=3) [RHS<=2]` | #1407 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #1454 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=3) [RHS<=1]` | #1417, #1434, #1453, #1478 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #1423 `REL-L <- (LENGTH<=20, LOCATION<=3, TYPE<=3) [RHS<=1]` | #1432, #1442, #1449, #1457, #1480, #1494 | condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #1424 `REL-L <- (ERECTED<=2, ID<=1, LANES<=0.3, LOCATION<=3, MATERIAL<=2, T-OR-D<=3) [RHS<=1]` | #1444, #1461, #1500 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1498 `REL-L <- (ID<=1, LENGTH<=20, LOCATION<=2) [RHS<=1]` | #1425, #1443 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #1501 `REL-L <- (LENGTH<=30, LOCATION<=0, SPAN<=3) [RHS<=1]` | #1427 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #1428 `REL-L <- (LANES<=0.3, LENGTH<=10, RIVER<=3, TYPE<=3) [RHS<=1]` | #1489, #1493 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #1490 `REL-L <- (LENGTH<=10, RIVER<=1, TYPE<=3) [RHS<=1]` | #1429, #1445, #1491 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 1 | #1485 `REL-L <- (ERECTED<=0, LOCATION<=1) [RHS<=1]` | #1430, #1465, #1477, #1497 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #1433 `REL-L <- (LENGTH<=0, MATERIAL<=3, PURPOSE<=3, TYPE<=3) [RHS<=1]` | #1450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1438 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=3, T-OR-D<=3, TYPE<=3) [RHS<=1]` | #1447, #1483, #1499 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #1451 `REL-L <- (ID<=1, LANES<=0.3, LOCATION<=0) [RHS<=1]` | #1439 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #1488 `REL-L <- (ID<=1, LENGTH<=0, TYPE<=3) [RHS<=1]` | #1446, #1479 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #1475 `REL-L <- (ERECTED<=3, LOCATION<=1, TYPE<=3) [RHS<=1]` | #1462 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #1599 `REL-L <- (LANES<=0.3, LENGTH<=10, MATERIAL<=3, RIVER<=3, TYPE<=3) [RHS<=0]` | #1505 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #1631 `REL-L <- (LENGTH<=0, LOCATION<=0, SPAN<=3) [RHS<=0]` | #1509, #1513, #1517, #1520, #1530, #1544, #1562, #1563, #1568, #1580, #1584, #1598, #1606, #1622, #1639, #1640, #1645 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #1514 `REL-L <- (LENGTH<=10, RIVER<=1, SPAN<=3, TYPE<=3) [RHS<=0]` | #1510, #1529, #1532, #1537, #1550, #1556, #1581, #1585, #1587, #1588, #1594, #1596 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #1521 `REL-L <- (LENGTH<=30, LOCATION<=0, TYPE<=3) [RHS<=0]` | #1522, #1575 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #1523 `REL-L <- (ERECTED<=3, ID<=1, LANES<=0.3, LOCATION<=2, MATERIAL<=3, SPAN<=3) [RHS<=0]` | #1524, #1617 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #1531 `REL-L <- (CLEAR-G<=3, LENGTH<=0, LOCATION<=2, SPAN<=3) [RHS<=0]` | #1611 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #1650 `REL-L <- (LANES<=0.3, LENGTH<=30, LOCATION<=3, TYPE<=3) [RHS<=0]` | #1549, #1559, #1574, #1610 | condizione ridondante × 4 |
| RHS=REL-L, soglia 0 | #1612 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=10, LOCATION<=2, SPAN<=3) [RHS<=0]` | #1646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=REL-L, soglia RHS=2) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1356 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, RIVER<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | 51 |
| 1357 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=2]` | 53 |

Copertura: Cov(A→B) = 58.54%, Cov(B→A) = 54.55%; il minimo è 54.55%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1830 a 1483 regole riduce il termine quadratico di circa **1.5 volte** ((1830/1483)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1267 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_56_5/soglia_3/rfd_potate_bridges_56_5_soglia_3.csv`
