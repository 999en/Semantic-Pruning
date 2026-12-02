# Potatura semantica delle RFD — bridges_70_3, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_bridges.csv`
- Dataset: `bridges_70_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1830 |
| RFD dopo il pruning | 1438 |
| RFD rimosse | 392 |
| Riduzione | 21.4% |
| Gruppi (RHS, soglia RHS) | 25 |
| Cluster totali | 1438 |
| Cluster con più di una RFD | 101 |
| Cluster da una sola RFD | 1337 |
| RFD con donor set vuoto (non fuse) | 1265 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.62x |

## Lettura del risultato

La riduzione è 21.4% (392 regole su 1830). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 101 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=REL-L, soglia RHS=2. Cluster di 3 regole; rappresentante scelta: #1411 `REL-L <- (LENGTH<=10, PURPOSE<=3) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1368 | `REL-L <- (LENGTH<=20, PURPOSE<=3, T-OR-D<=3) [RHS<=2]` | 3 | 11 | 0.1538 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 1411 | `REL-L <- (LENGTH<=10, PURPOSE<=3) [RHS<=2]` | 2 | 13 | 0.1333 | 0.0000 | **rappresentante** |

La regola #1368 ha 3 attributi LHS contro 2 di #1411, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 5 regole; rappresentante scelta: #1027 `T-OR-D <- (LENGTH<=30, RIVER<=1, TYPE<=3) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1027 | `T-OR-D <- (LENGTH<=30, RIVER<=1, TYPE<=3) [RHS<=0]` | 3 | 4 | 0.4000 | 0.0000 | **rappresentante** |
| 1059 | `T-OR-D <- (CLEAR-G<=3, LENGTH<=20, TYPE<=3) [RHS<=0]` | 3 | 5 | 0.6000 | 0.2000 | sbilanciata (somma distanze 0.6000 contro 0.4000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1027 ha la somma di distanze minima (0.4000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1059 (0.6000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 3 | #258 `LOCATION <- (LANES<=0.3, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=3]` | #249, #255, #257, #263, #270, #272, #277, #278 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 3 | #260 `LOCATION <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=0, REL-L<=0, SPAN<=3) [RHS<=3]` | #273 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #262 `LOCATION <- (LANES<=0.3, LENGTH<=0, MATERIAL<=3, RIVER<=3) [RHS<=3]` | #266 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #287 `LOCATION <- (ID<=1, LENGTH<=0, REL-L<=0, RIVER<=3) [RHS<=2]` | #288, #291, #298, #300, #303, #306, #312, #316, #321, #328, #331, #335 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 20 | #517 `LENGTH <- (CLEAR-G<=3, ERECTED<=0, LOCATION<=3, PURPOSE<=3, TYPE<=3) [RHS<=20]` | #513, #524, #529, #533, #536, #538, #544, #548, #550, #553, #557, #560, #568 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 20 | #520 `LENGTH <- (CLEAR-G<=3, ERECTED<=0, LANES<=0.3, LOCATION<=2, MATERIAL<=3) [RHS<=20]` | #516, #522, #526, #528, #531, #535, #541, #545, #555, #556, #558, #562, #563, #566 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LENGTH, soglia 20 | #549 `LENGTH <- (CLEAR-G<=3, ERECTED<=0, LOCATION<=1, PURPOSE<=3) [RHS<=20]` | #518, #525, #530, #532, #534, #537, #540, #542, #546, #551, #552, #554, #559, #567, #570 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 0 | #601 `LENGTH <- (CLEAR-G<=3, ERECTED<=0, ID<=1, LOCATION<=3, PURPOSE<=3) [RHS<=0]` | #572, #605, #606, #607, #612, #615, #616, #621, #623, #626 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #886 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, RIVER<=1, SPAN<=3) [RHS<=0]` | #754 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #799 `CLEAR-G <- (ID<=1, LOCATION<=0, TYPE<=3) [RHS<=0]` | #800, #823, #873, #883, #897, #899 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #803 `CLEAR-G <- (LENGTH<=10, MATERIAL<=3, PURPOSE<=3, RIVER<=1) [RHS<=0]` | #815, #817, #818, #874 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #872 `CLEAR-G <- (LANES<=0.3, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #810, #884 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #826 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #853 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1039 `T-OR-D <- (ID<=1, LANES<=0.3, LOCATION<=2, REL-L<=1, SPAN<=3) [RHS<=0]` | #904 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #906 `T-OR-D <- (LANES<=0.3, LENGTH<=30, SPAN<=3, TYPE<=3) [RHS<=0]` | #986 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #907 `T-OR-D <- (CLEAR-G<=3, ID<=1, LENGTH<=10) [RHS<=0]` | #946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #908 `T-OR-D <- (LENGTH<=0, PURPOSE<=3, RIVER<=3) [RHS<=0]` | #976, #984, #990, #991, #1053, #1060 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #910 `T-OR-D <- (LENGTH<=0, SPAN<=3) [RHS<=0]` | #1052 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1058 `T-OR-D <- (ID<=1, LANES<=0.3, LOCATION<=2, PURPOSE<=3, REL-L<=1) [RHS<=0]` | #916, #925, #982 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #920 `T-OR-D <- (CLEAR-G<=3, LENGTH<=10, PURPOSE<=3) [RHS<=0]` | #964 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1057 `T-OR-D <- (LENGTH<=10, LOCATION<=3, SPAN<=3) [RHS<=0]` | #921, #922 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #923 `T-OR-D <- (LANES<=0.3, LENGTH<=30, RIVER<=3, TYPE<=3) [RHS<=0]` | #988, #1014, #1016, #1024 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #924 `T-OR-D <- (ERECTED<=0, ID<=1, RIVER<=3, TYPE<=3) [RHS<=0]` | #997, #1025 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #929 `T-OR-D <- (ERECTED<=1, ID<=1, LANES<=0.3, REL-L<=3, RIVER<=3, TYPE<=3) [RHS<=0]` | #1040 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #933 `T-OR-D <- (CLEAR-G<=3, LENGTH<=30, SPAN<=3, TYPE<=3) [RHS<=0]` | #940 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #935 `T-OR-D <- (ERECTED<=0, ID<=1, LANES<=0.3, TYPE<=3) [RHS<=0]` | #1030 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1042 `T-OR-D <- (LANES<=0.3, LENGTH<=10, LOCATION<=3) [RHS<=0]` | #944, #945, #969, #1043, #1049, #1050 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #987 `T-OR-D <- (LENGTH<=30, LOCATION<=0) [RHS<=0]` | #947, #948 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #1027 `T-OR-D <- (LENGTH<=30, RIVER<=1, TYPE<=3) [RHS<=0]` | #954, #1017, #1034, #1059 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #956 `T-OR-D <- (LENGTH<=30, PURPOSE<=3, RIVER<=1, TYPE<=3) [RHS<=0]` | #957, #963, #998, #1026 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #968 `T-OR-D <- (ID<=1, LANES<=0.3, LOCATION<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #972 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #974 `T-OR-D <- (ERECTED<=0, SPAN<=3, TYPE<=3) [RHS<=0]` | #977 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #979 `T-OR-D <- (ID<=1, LENGTH<=30, SPAN<=3) [RHS<=0]` | #975 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #1076 `MATERIAL <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=1) [RHS<=3]` | #1066, #1074, #1078, #1081, #1082, #1083, #1092 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #1069 `MATERIAL <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=3, PURPOSE<=3) [RHS<=3]` | #1075 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1071 `MATERIAL <- (CLEAR-G<=3, ID<=1, LENGTH<=30) [RHS<=3]` | #1103 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #1087 `MATERIAL <- (CLEAR-G<=3, LENGTH<=20, SPAN<=3) [RHS<=3]` | #1085 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #1088 `MATERIAL <- (LENGTH<=20, REL-L<=0, RIVER<=3) [RHS<=3]` | #1094 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1098 `MATERIAL <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=2, PURPOSE<=3, REL-L<=0, SPAN<=3) [RHS<=3]` | #1091 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1105 `MATERIAL <- (ERECTED<=3, ID<=1, LOCATION<=2, PURPOSE<=3, SPAN<=3) [RHS<=0]` | #1106 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1131 `MATERIAL <- (CLEAR-G<=3, ID<=1, LENGTH<=20, PURPOSE<=3) [RHS<=0]` | #1110, #1137, #1183, #1207 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #1230 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #1112, #1116, #1143, #1152, #1156, #1157, #1159, #1166, #1176, #1198, #1206 | condizione ridondante × 11 |
| RHS=MATERIAL, soglia 0 | #1164 `MATERIAL <- (LENGTH<=30, LOCATION<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #1113, #1136, #1171, #1172, #1175, #1185, #1223 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1117 `MATERIAL <- (ERECTED<=3, LENGTH<=30, RIVER<=3) [RHS<=0]` | #1142, #1174, #1187, #1199, #1225, #1229 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #1147 `MATERIAL <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=3) [RHS<=0]` | #1122, #1138, #1153, #1158, #1168, #1181, #1202, #1228 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #1124 `MATERIAL <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=0]` | #1125, #1154, #1162, #1197, #1211 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1128 `MATERIAL <- (ERECTED<=3, LENGTH<=30, TYPE<=3) [RHS<=0]` | #1127, #1129, #1151, #1200, #1204, #1214, #1218 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1196 `MATERIAL <- (ERECTED<=3, LOCATION<=1, PURPOSE<=3) [RHS<=0]` | #1130, #1215, #1231 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #1203 `MATERIAL <- (ERECTED<=3, LENGTH<=10, REL-L<=3) [RHS<=0]` | #1132, #1155, #1179, #1191, #1220 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #1173 `MATERIAL <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=30, TYPE<=3) [RHS<=0]` | #1177, #1193 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #1180 `MATERIAL <- (CLEAR-G<=3, LENGTH<=30, PURPOSE<=3, TYPE<=3) [RHS<=0]` | #1217 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #1296 `SPAN <- (ERECTED<=0, LOCATION<=1) [RHS<=0]` | #1233, #1250, #1266, #1322 | condizione ridondante × 4 |
| RHS=SPAN, soglia 0 | #1267 `SPAN <- (ERECTED<=0, LOCATION<=3, TYPE<=3) [RHS<=0]` | #1234, #1277, #1291, #1306, #1315, #1338 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #1239 `SPAN <- (ID<=1, LENGTH<=0, REL-L<=0, RIVER<=3) [RHS<=0]` | #1261, #1279, #1281, #1293, #1316, #1318 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #1240 `SPAN <- (ERECTED<=0, LANES<=0.3, LOCATION<=2) [RHS<=0]` | #1256, #1257 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #1288 `SPAN <- (ERECTED<=0, ID<=1, LANES<=0.3, RIVER<=3) [RHS<=0]` | #1245, #1246, #1247, #1251, #1253, #1258, #1262, #1274, #1283, #1298, #1324, #1326, #1336, #1337 | condizione ridondante × 14 |
| RHS=SPAN, soglia 0 | #1282 `SPAN <- (ERECTED<=0, LANES<=0.3, RIVER<=3, T-OR-D<=3, TYPE<=3) [RHS<=0]` | #1248, #1273, #1292, #1302, #1303, #1307, #1313, #1323, #1329, #1330, #1340 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #1269 `SPAN <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=0]` | #1309, #1310 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #1284 `SPAN <- (CLEAR-G<=3, ID<=1, LENGTH<=0, TYPE<=3) [RHS<=0]` | #1290 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #1332 `SPAN <- (ID<=1, LANES<=0.3, LOCATION<=0, TYPE<=3) [RHS<=0]` | #1304, #1335 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1344 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, PURPOSE<=3) [RHS<=2]` | #1383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1347 `REL-L <- (CLEAR-G<=3, LENGTH<=10, RIVER<=3) [RHS<=2]` | #1361 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1348 `REL-L <- (ERECTED<=3, ID<=1, PURPOSE<=3, RIVER<=3, T-OR-D<=3) [RHS<=2]` | #1401 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1413 `REL-L <- (ERECTED<=2, PURPOSE<=3, RIVER<=3, SPAN<=3) [RHS<=2]` | #1351 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1395 `REL-L <- (LENGTH<=10, MATERIAL<=2, SPAN<=3) [RHS<=2]` | #1352 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1411 `REL-L <- (LENGTH<=10, PURPOSE<=3) [RHS<=2]` | #1353, #1368 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1354 `REL-L <- (ID<=1, LENGTH<=30, PURPOSE<=3) [RHS<=2]` | #1374, #1380, #1388 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1358 `REL-L <- (ID<=1, LENGTH<=30, RIVER<=3) [RHS<=2]` | #1402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1359 `REL-L <- (LENGTH<=30, LOCATION<=3, TYPE<=3) [RHS<=2]` | #1376, #1389, #1409 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #1360 `REL-L <- (CLEAR-G<=3, LENGTH<=30, RIVER<=3, T-OR-D<=3) [RHS<=2]` | #1378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1362 `REL-L <- (ERECTED<=3, LENGTH<=30, RIVER<=3) [RHS<=2]` | #1398, #1399, #1406 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #1366 `REL-L <- (LANES<=0.3, LENGTH<=30, PURPOSE<=3) [RHS<=2]` | #1363 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1369 `REL-L <- (ERECTED<=3, LOCATION<=3, T-OR-D<=3) [RHS<=2]` | #1379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1371 `REL-L <- (LENGTH<=20, PURPOSE<=3, TYPE<=3) [RHS<=2]` | #1400 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1377 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=30, RIVER<=3) [RHS<=2]` | #1387 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1382 `REL-L <- (ERECTED<=0, LOCATION<=3) [RHS<=2]` | #1414 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1415 `REL-L <- (ERECTED<=2, LENGTH<=30) [RHS<=2]` | #1403 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #1436 `REL-L <- (LENGTH<=0, LOCATION<=2, MATERIAL<=2) [RHS<=1]` | #1416, #1433, #1450, #1491 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1454 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=3) [RHS<=1]` | #1417, #1434 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #1420 `REL-L <- (ERECTED<=3, LANES<=0.3, LOCATION<=1) [RHS<=1]` | #1462, #1475 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1460 `REL-L <- (ERECTED<=3, ID<=1, LANES<=0.3, LOCATION<=2, SPAN<=3) [RHS<=1]` | #1422, #1458, #1461, #1500 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #1423 `REL-L <- (LENGTH<=20, LOCATION<=3, TYPE<=3) [RHS<=1]` | #1428, #1429, #1432, #1442, #1445, #1449, #1457, #1473, #1480, #1490, #1493, #1494 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1431 `REL-L <- (ERECTED<=3, LENGTH<=30, TYPE<=3) [RHS<=1]` | #1425, #1438, #1443, #1446, #1472, #1489 | condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #1501 `REL-L <- (LENGTH<=30, LOCATION<=0, SPAN<=3) [RHS<=1]` | #1426, #1427 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #1430 `REL-L <- (ERECTED<=0, ID<=1, RIVER<=3, T-OR-D<=3) [RHS<=1]` | #1452, #1456 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #1453 `REL-L <- (ERECTED<=0, ID<=2, T-OR-D<=3, TYPE<=3) [RHS<=1]` | #1478 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1479 `REL-L <- (CLEAR-G<=3, ID<=1, LENGTH<=10, TYPE<=3) [RHS<=1]` | #1471 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #1521 `REL-L <- (LENGTH<=30, LOCATION<=0, TYPE<=3) [RHS<=0]` | #1504, #1522, #1528, #1552, #1553, #1561, #1575, #1583, #1595, #1621, #1623 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #1508 `REL-L <- (ID<=2, LANES<=0.3, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #1551, #1560, #1572, #1605, #1626 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #1637 `REL-L <- (ERECTED<=3, LENGTH<=10, LOCATION<=2) [RHS<=0]` | #1516, #1524, #1525, #1526, #1536, #1554, #1565, #1567, #1568, #1570, #1577, #1578, #1591, #1606, #1622 | condizione ridondante × 15 |
| RHS=REL-L, soglia 0 | #1530 `REL-L <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=0, SPAN<=3) [RHS<=0]` | #1580, #1581 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #1539 `REL-L <- (ERECTED<=3, ID<=1, LOCATION<=2, PURPOSE<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #1541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #1544 `REL-L <- (CLEAR-G<=3, ID<=1, LENGTH<=30, LOCATION<=2) [RHS<=0]` | #1609 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #1545 `REL-L <- (ERECTED<=3, ID<=1, LANES<=0.3, LOCATION<=1, MATERIAL<=3) [RHS<=0]` | #1632 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #1594 `REL-L <- (LANES<=0.3, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #1549, #1586, #1599, #1610, #1642, #1643, #1650 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #1640 `REL-L <- (ID<=1, LENGTH<=20, LOCATION<=1) [RHS<=0]` | #1557, #1645 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #1611 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=30, LOCATION<=1, SPAN<=3) [RHS<=0]` | #1612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #1773 `TYPE <- (ERECTED<=0, LOCATION<=1, PURPOSE<=3) [RHS<=0]` | #1651, #1688, #1725, #1726, #1746, #1799, #1802, #1825 | condizione ridondante × 8 |
| RHS=TYPE, soglia 0 | #1669 `TYPE <- (LANES<=0.3, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #1678, #1689, #1692, #1701, #1718, #1720, #1724, #1742, #1748, #1749, #1768, #1770, #1777, #1791, #1797, #1803, #1804, #1822, #1823 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #1769 `TYPE <- (LANES<=0.3, LENGTH<=20, REL-L<=0, RIVER<=3, T-OR-D<=3) [RHS<=0]` | #1672, #1673, #1806, #1807, #1809, #1810 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #1757 `TYPE <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=0, REL-L<=0, SPAN<=3) [RHS<=0]` | #1790 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=REL-L, soglia RHS=2) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1356 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, RIVER<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | 40 |
| 1357 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=2]` | 41 |

Copertura: Cov(A→B) = 55.00%, Cov(B→A) = 50.00%; il minimo è 50.00%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1830 a 1438 regole riduce il termine quadratico di circa **1.6 volte** ((1830/1438)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1265 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_70_3/soglia_3/rfd_potate_bridges_70_3_soglia_3.csv`
