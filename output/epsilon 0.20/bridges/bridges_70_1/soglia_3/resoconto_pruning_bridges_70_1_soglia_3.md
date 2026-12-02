# Potatura semantica delle RFD — bridges_70_1, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_bridges.csv`
- Dataset: `bridges_70_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1830 |
| RFD dopo il pruning | 1506 |
| RFD rimosse | 324 |
| Riduzione | 17.7% |
| Gruppi (RHS, soglia RHS) | 25 |
| Cluster totali | 1506 |
| Cluster con più di una RFD | 90 |
| Cluster da una sola RFD | 1416 |
| RFD con donor set vuoto (non fuse) | 1336 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.48x |

## Lettura del risultato

La riduzione è 17.7% (324 regole su 1830). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 90 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=REL-L, soglia RHS=2. Cluster di 6 regole; rappresentante scelta: #1411 `REL-L <- (LENGTH<=10, PURPOSE<=3) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1353 | `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=3) [RHS<=2]` | 3 | 10 | 0.4889 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 1411 | `REL-L <- (LENGTH<=10, PURPOSE<=3) [RHS<=2]` | 2 | 10 | 0.4889 | 0.0000 | **rappresentante** |

La regola #1353 ha 3 attributi LHS contro 2 di #1411, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=REL-L, soglia RHS=2. Cluster di 3 regole; rappresentante scelta: #1371 `REL-L <- (LENGTH<=20, PURPOSE<=3, TYPE<=3) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1346 | `REL-L <- (LENGTH<=10, MATERIAL<=3, RIVER<=3) [RHS<=2]` | 3 | 6 | 0.4000 | 0.2000 | sbilanciata (somma distanze 0.4000 contro 0.2000) |
| 1371 | `REL-L <- (LENGTH<=20, PURPOSE<=3, TYPE<=3) [RHS<=2]` | 3 | 4 | 0.2000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1371 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1346 (0.4000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 3 | #259 `LOCATION <- (LENGTH<=0, RIVER<=3, SPAN<=3, TYPE<=3) [RHS<=3]` | #261, #267, #279 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #380 `PURPOSE <- (ID<=1, LANES<=0.3, LENGTH<=30, LOCATION<=3) [RHS<=0]` | #372, #462, #478, #499 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #381 `PURPOSE <- (ERECTED<=0, LANES<=0.3, REL-L<=0, T-OR-D<=3) [RHS<=0]` | #399, #469, #493 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #384 `PURPOSE <- (LANES<=0.3, LOCATION<=0, REL-L<=0) [RHS<=0]` | #390, #484 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #396 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, TYPE<=3) [RHS<=0]` | #386, #407, #409, #414, #415, #428, #429, #441, #457 | condizione ridondante × 9 |
| RHS=PURPOSE, soglia 0 | #405 `PURPOSE <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, SPAN<=3) [RHS<=0]` | #432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #490 `PURPOSE <- (ID<=1, LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #449 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #456 `PURPOSE <- (LANES<=0.3, LOCATION<=0, T-OR-D<=3, TYPE<=3) [RHS<=0]` | #496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #461 `PURPOSE <- (LANES<=0.3, LENGTH<=30, LOCATION<=3, MATERIAL<=3) [RHS<=0]` | #471, #494 | condizione ridondante × 2 |
| RHS=LENGTH, soglia 0 | #574 `LENGTH <- (ID<=1, LANES<=0.3, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #580, #582, #584, #586, #589, #590, #610, #614, #618, #624, #625, #629, #631 | condizione ridondante × 13 |
| RHS=LANES, soglia 0 | #750 `LANES <- (ERECTED<=3, LENGTH<=10) [RHS<=0]` | #632, #652 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #634 `LANES <- (ERECTED<=3, LENGTH<=30, SPAN<=3) [RHS<=0]` | #637, #644, #648, #660, #671, #702, #742 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #749 `LANES <- (ERECTED<=1, LENGTH<=30) [RHS<=0]` | #641, #643, #645, #649, #676, #677, #679, #681, #682, #699, #722, #732, #737, #744, #751 | condizione ridondante × 15 |
| RHS=LANES, soglia 0 | #658 `LANES <- (LENGTH<=0, PURPOSE<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #659, #664, #693, #705, #709, #714, #721, #733 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #703 `LANES <- (CLEAR-G<=3, ID<=1, LOCATION<=1, PURPOSE<=3, REL-L<=0, T-OR-D<=3) [RHS<=0]` | #665 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #689 `LANES <- (CLEAR-G<=3, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #753 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, REL-L<=1, SPAN<=3) [RHS<=0]` | #755, #841, #842, #876 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #886 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, RIVER<=1, SPAN<=3) [RHS<=0]` | #754 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #770 `CLEAR-G <- (LENGTH<=30, LOCATION<=1, REL-L<=0) [RHS<=0]` | #771, #787, #788, #826, #839, #853 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #875 `CLEAR-G <- (LENGTH<=30, MATERIAL<=3, PURPOSE<=3, RIVER<=1, SPAN<=3) [RHS<=0]` | #783 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #904 `T-OR-D <- (CLEAR-G<=3, ID<=1, LANES<=0.3, LOCATION<=3, PURPOSE<=3, REL-L<=1) [RHS<=0]` | #916, #925, #982 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #963 `T-OR-D <- (LENGTH<=10, MATERIAL<=3, PURPOSE<=3, RIVER<=1) [RHS<=0]` | #905, #936, #992, #1001, #1026 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #906 `T-OR-D <- (LANES<=0.3, LENGTH<=30, SPAN<=3, TYPE<=3) [RHS<=0]` | #933, #940 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #907 `T-OR-D <- (CLEAR-G<=3, ID<=1, LENGTH<=10) [RHS<=0]` | #1016 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #910 `T-OR-D <- (LENGTH<=0, SPAN<=3) [RHS<=0]` | #1048 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #953 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #914, #946, #1024 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #917 `T-OR-D <- (LANES<=0.3, LENGTH<=20, PURPOSE<=3, SPAN<=3) [RHS<=0]` | #960 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #974 `T-OR-D <- (ERECTED<=0, SPAN<=3, TYPE<=3) [RHS<=0]` | #924, #927, #970, #997, #1008, #1011, #1018, #1020, #1025, #1031 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #1021 `T-OR-D <- (ERECTED<=3, LOCATION<=1, PURPOSE<=3) [RHS<=0]` | #928, #943, #967, #993 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #1010 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=1) [RHS<=0]` | #931, #937, #941, #952, #971, #978, #995, #1013, #1019, #1028, #1032, #1036, #1037, #1038 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #942 `T-OR-D <- (ERECTED<=3, LOCATION<=3, PURPOSE<=3, REL-L<=1, RIVER<=3) [RHS<=0]` | #994 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #1027 `T-OR-D <- (LENGTH<=30, RIVER<=1, TYPE<=3) [RHS<=0]` | #954, #1034 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #955 `T-OR-D <- (CLEAR-G<=3, ERECTED<=3, LANES<=0.3, LOCATION<=2, SPAN<=3) [RHS<=0]` | #999 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #962 `T-OR-D <- (CLEAR-G<=3, ERECTED<=2, LANES<=0.3, LOCATION<=1) [RHS<=0]` | #1045 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #986 `T-OR-D <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=30, TYPE<=3) [RHS<=0]` | #1017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #990 `T-OR-D <- (CLEAR-G<=3, LENGTH<=20, LOCATION<=3, PURPOSE<=3) [RHS<=0]` | #1050, #1053 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1002 `T-OR-D <- (LENGTH<=20, PURPOSE<=3, REL-L<=1, SPAN<=3) [RHS<=0]` | #1035 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #1069 `MATERIAL <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=3, PURPOSE<=3) [RHS<=3]` | #1075, #1085 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #1088 `MATERIAL <- (LENGTH<=20, REL-L<=0, RIVER<=3) [RHS<=3]` | #1072, #1094 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #1104 `MATERIAL <- (ERECTED<=3, LENGTH<=30) [RHS<=3]` | #1093 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #1196 `MATERIAL <- (ERECTED<=3, LOCATION<=1, PURPOSE<=3) [RHS<=0]` | #1105, #1106, #1143, #1152, #1153 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #1121 `MATERIAL <- (LENGTH<=20, RIVER<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #1110, #1133, #1184, #1191, #1192, #1224 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #1230 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #1117, #1162, #1174, #1187, #1225 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #1151 `MATERIAL <- (CLEAR-G<=3, LENGTH<=30, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #1122, #1168, #1214 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1173 `MATERIAL <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=30, TYPE<=3) [RHS<=0]` | #1136, #1193 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #1197 `MATERIAL <- (ERECTED<=0, LOCATION<=3, PURPOSE<=3) [RHS<=0]` | #1229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1216 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #1213 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #1341 `SPAN <- (ERECTED<=1, LENGTH<=30) [RHS<=0]` | #1235, #1259, #1327 | condizione ridondante × 3 |
| RHS=SPAN, soglia 0 | #1332 `SPAN <- (ID<=1, LANES<=0.3, LOCATION<=0, TYPE<=3) [RHS<=0]` | #1304, #1335 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1350 `REL-L <- (LENGTH<=30, LOCATION<=0) [RHS<=2]` | #1344 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1371 `REL-L <- (LENGTH<=20, PURPOSE<=3, TYPE<=3) [RHS<=2]` | #1346, #1367 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1348 `REL-L <- (ERECTED<=3, ID<=1, PURPOSE<=3, RIVER<=3, T-OR-D<=3) [RHS<=2]` | #1380 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1404 `REL-L <- (ERECTED<=2, PURPOSE<=3, RIVER<=3, T-OR-D<=3) [RHS<=2]` | #1351, #1401, #1413 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1395 `REL-L <- (LENGTH<=10, MATERIAL<=2, SPAN<=3) [RHS<=2]` | #1352, #1374 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1411 `REL-L <- (LENGTH<=10, PURPOSE<=3) [RHS<=2]` | #1353, #1363, #1366, #1368, #1372 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #1354 `REL-L <- (ID<=1, LENGTH<=30, PURPOSE<=3) [RHS<=2]` | #1388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1358 `REL-L <- (ID<=1, LENGTH<=30, RIVER<=3) [RHS<=2]` | #1402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1359 `REL-L <- (LENGTH<=30, LOCATION<=3, TYPE<=3) [RHS<=2]` | #1392, #1399 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1361 `REL-L <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=3) [RHS<=2]` | #1360, #1378 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1362 `REL-L <- (ERECTED<=3, LENGTH<=30, RIVER<=3) [RHS<=2]` | #1375, #1385, #1412 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1377 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=30, RIVER<=3) [RHS<=2]` | #1365, #1387 | sbilanciata × 2 |
| RHS=REL-L, soglia 2 | #1369 `REL-L <- (ERECTED<=3, LOCATION<=3, T-OR-D<=3) [RHS<=2]` | #1376, #1403 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #1370 `REL-L <- (ID<=2, LENGTH<=30, MATERIAL<=3, RIVER<=3) [RHS<=2]` | #1405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1373 `REL-L <- (LENGTH<=30, LOCATION<=3, MATERIAL<=3) [RHS<=2]` | #1406 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1415 `REL-L <- (ERECTED<=2, LENGTH<=30) [RHS<=2]` | #1386, #1389, #1398 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #1417 `REL-L <- (CLEAR-G<=3, ERECTED<=0, ID<=2, TYPE<=3) [RHS<=1]` | #1434 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1485 `REL-L <- (ERECTED<=0, LOCATION<=1) [RHS<=1]` | #1418, #1435, #1452, #1465, #1475, #1476, #1481, #1497 | condizione ridondante × 8 |
| RHS=REL-L, soglia 1 | #1503 `REL-L <- (ERECTED<=2, LENGTH<=0) [RHS<=1]` | #1419, #1441, #1468, #1487, #1492 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #1423 `REL-L <- (LENGTH<=20, LOCATION<=3, TYPE<=3) [RHS<=1]` | #1438, #1440, #1483, #1494 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #1425 `REL-L <- (ID<=1, LANES<=0.3, LENGTH<=30, LOCATION<=2) [RHS<=1]` | #1443, #1446, #1479, #1489 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 1 | #1437 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, SPAN<=3) [RHS<=1]` | #1427 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #1490 `REL-L <- (LENGTH<=10, RIVER<=1, TYPE<=3) [RHS<=1]` | #1428, #1429, #1432, #1442, #1445, #1449, #1473, #1480, #1493 | condizione ridondante × 9 |
| RHS=REL-L, soglia 1 | #1431 `REL-L <- (ERECTED<=3, LENGTH<=30, TYPE<=3) [RHS<=1]` | #1457, #1472, #1496 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #1436 `REL-L <- (LENGTH<=0, LOCATION<=2, MATERIAL<=2) [RHS<=1]` | #1433, #1439, #1447, #1450, #1474, #1488, #1491, #1499 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #1453 `REL-L <- (ERECTED<=0, ID<=2, T-OR-D<=3, TYPE<=3) [RHS<=1]` | #1464, #1469 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #1454 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=3) [RHS<=1]` | #1478 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #1514 `REL-L <- (LENGTH<=10, RIVER<=1, SPAN<=3, TYPE<=3) [RHS<=0]` | #1505, #1510, #1525, #1532, #1537, #1543, #1550, #1566, #1582, #1596, #1619 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #1533 `REL-L <- (ERECTED<=2, LENGTH<=20, RIVER<=3) [RHS<=0]` | #1509, #1513, #1517, #1526, #1557, #1577, #1584, #1613, #1637, #1645 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #1635 `REL-L <- (ERECTED<=2, LENGTH<=30, LOCATION<=2) [RHS<=0]` | #1511, #1519, #1529, #1567, #1574, #1578, #1591, #1628 | condizione ridondante × 8 |
| RHS=REL-L, soglia 0 | #1540 `REL-L <- (ERECTED<=1, LENGTH<=30, TYPE<=3) [RHS<=0]` | #1518, #1542, #1564, #1571, #1573, #1575, #1604, #1607, #1630, #1638, #1641 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #1530 `REL-L <- (CLEAR-G<=3, LENGTH<=30, LOCATION<=0, SPAN<=3) [RHS<=0]` | #1580, #1611 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #1531 `REL-L <- (CLEAR-G<=3, LENGTH<=0, LOCATION<=2, SPAN<=3) [RHS<=0]` | #1539, #1562, #1579, #1597, #1620 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #1636 `REL-L <- (ERECTED<=2, LENGTH<=20, LOCATION<=3) [RHS<=0]` | #1536, #1554, #1568, #1570, #1606, #1622 | condizione ridondante × 6 |
| RHS=REL-L, soglia 0 | #1544 `REL-L <- (CLEAR-G<=3, ID<=1, LENGTH<=30, LOCATION<=2) [RHS<=0]` | #1565, #1609, #1624 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #1549 `REL-L <- (LANES<=0.3, LENGTH<=20, PURPOSE<=3, RIVER<=3, TYPE<=3) [RHS<=0]` | #1586, #1599, #1642, #1643 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #1556 `REL-L <- (LANES<=0.3, LENGTH<=10, RIVER<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #1559, #1576, #1585, #1588 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #1612 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=10, LOCATION<=2, SPAN<=3) [RHS<=0]` | #1581 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #1644 `REL-L <- (ERECTED<=2, LENGTH<=0, PURPOSE<=3) [RHS<=0]` | #1587, #1617 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #1594 `REL-L <- (LANES<=0.3, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #1610, #1650 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #1829 `TYPE <- (ERECTED<=2, LENGTH<=0) [RHS<=0]` | #1655, #1693, #1743, #1787, #1796, #1812 | condizione ridondante × 6 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=REL-L, soglia RHS=2) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1356 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, RIVER<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | 37 |
| 1357 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=2]` | 43 |

Copertura: Cov(A→B) = 73.33%, Cov(B→A) = 53.66%; il minimo è 53.66%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1830 a 1506 regole riduce il termine quadratico di circa **1.5 volte** ((1830/1506)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1336 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_70_1/soglia_3/rfd_potate_bridges_70_1_soglia_3.csv`
