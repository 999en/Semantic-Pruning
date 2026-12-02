# Potatura semantica delle RFD — bridges_56_3, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_bridges.csv`
- Dataset: `bridges_56_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1830 |
| RFD dopo il pruning | 1448 |
| RFD rimosse | 382 |
| Riduzione | 20.9% |
| Gruppi (RHS, soglia RHS) | 25 |
| Cluster totali | 1448 |
| Cluster con più di una RFD | 88 |
| Cluster da una sola RFD | 1360 |
| RFD con donor set vuoto (non fuse) | 1307 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.60x |

## Lettura del risultato

La riduzione è 20.9% (382 regole su 1830). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 88 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=CLEAR-G, soglia RHS=0. Cluster di 4 regole; rappresentante scelta: #818 `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, RIVER<=3, T-OR-D<=3) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 815 | `CLEAR-G <- (ID<=2, LENGTH<=20, MATERIAL<=2, RIVER<=3, T-OR-D<=3) [RHS<=0]` | 5 | 6 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 818 | `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, RIVER<=3, T-OR-D<=3) [RHS<=0]` | 4 | 6 | 0.0000 | 0.0000 | **rappresentante** |
| 842 | `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, REL-L<=1, RIVER<=3) [RHS<=0]` | 4 | 5 | 0.0000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |

La regola #815 ha 5 attributi LHS contro 4 di #818, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=REL-L, soglia RHS=2. Cluster di 4 regole; rappresentante scelta: #1373 `REL-L <- (LENGTH<=30, LOCATION<=3, MATERIAL<=3) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1346 | `REL-L <- (LENGTH<=10, MATERIAL<=3, RIVER<=3) [RHS<=2]` | 3 | 7 | 0.4286 | 0.1429 | sbilanciata (somma distanze 0.4286 contro 0.1429) |
| 1373 | `REL-L <- (LENGTH<=30, LOCATION<=3, MATERIAL<=3) [RHS<=2]` | 3 | 6 | 0.1429 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1373 ha la somma di distanze minima (0.1429). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1346 (0.4286). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=PURPOSE, soglia 0 | #383 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=3, TYPE<=3) [RHS<=0]` | #368, #370, #379, #386, #394, #396, #397, #398, #400, #401, #402, #407, #409, #414, #415, #424, #428, #429, #440, #441, #445, #446, #447, #457, #483, #488, #491, #501, #503, #504 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=PURPOSE, soglia 0 | #381 `PURPOSE <- (ERECTED<=0, LANES<=0.3, REL-L<=0, T-OR-D<=3) [RHS<=0]` | #387, #392, #399, #469, #485, #493, #506 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #689 `LANES <- (CLEAR-G<=3, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #766 `CLEAR-G <- (LENGTH<=30, LOCATION<=2, TYPE<=3) [RHS<=0]` | #752, #779, #811, #864, #901 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #753 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, REL-L<=1, SPAN<=3) [RHS<=0]` | #754, #755, #759, #765, #783, #806, #824, #832, #835, #837, #844, #845, #857, #865, #875, #885 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #770 `CLEAR-G <- (LENGTH<=30, LOCATION<=1, REL-L<=0) [RHS<=0]` | #756, #757, #787, #833, #892 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #769 `CLEAR-G <- (ERECTED<=3, LENGTH<=30, RIVER<=3) [RHS<=0]` | #773, #781, #792, #801, #859, #896 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #771 `CLEAR-G <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #788, #839, #893 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #772 `CLEAR-G <- (LANES<=0.3, LENGTH<=30, MATERIAL<=3, REL-L<=1) [RHS<=0]` | #819, #825, #888 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #776 `CLEAR-G <- (LENGTH<=30, RIVER<=1, SPAN<=3, TYPE<=3) [RHS<=0]` | #774, #780, #791, #816, #820, #836, #846, #847, #858, #880, #886 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #826 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #782, #803, #812, #834, #852, #853, #874 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #813 `CLEAR-G <- (LENGTH<=30, MATERIAL<=3, RIVER<=1, TYPE<=3) [RHS<=0]` | #789, #808, #817, #849, #855, #862, #878 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=CLEAR-G, soglia 0 | #793 `CLEAR-G <- (LENGTH<=30, LOCATION<=3, MATERIAL<=3, SPAN<=3) [RHS<=0]` | #829, #831 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #794 `CLEAR-G <- (ERECTED<=3, LANES<=0.3, LOCATION<=1, TYPE<=3) [RHS<=0]` | #802, #822, #899 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #795 `CLEAR-G <- (LANES<=0.3, LENGTH<=0, MATERIAL<=3) [RHS<=0]` | #869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #818 `CLEAR-G <- (LENGTH<=20, MATERIAL<=2, RIVER<=3, T-OR-D<=3) [RHS<=0]` | #815, #842, #876 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #841 `CLEAR-G <- (LENGTH<=30, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #860, #871, #894 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #882 `CLEAR-G <- (LANES<=0.3, LOCATION<=1, MATERIAL<=3, REL-L<=3, TYPE<=3) [RHS<=0]` | #884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #904 `T-OR-D <- (CLEAR-G<=3, ID<=1, LANES<=0.3, LOCATION<=3, PURPOSE<=3, REL-L<=1) [RHS<=0]` | #925 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #916 `T-OR-D <- (ID<=1, LANES<=0.3, LOCATION<=3, PURPOSE<=3, REL-L<=3, TYPE<=3) [RHS<=0]` | #982 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #979 `T-OR-D <- (ID<=1, LENGTH<=30, SPAN<=3) [RHS<=0]` | #917, #975 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #1048 `T-OR-D <- (LANES<=0.3, LENGTH<=0) [RHS<=0]` | #920, #986 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #1008 `T-OR-D <- (ERECTED<=0, ID<=1, LOCATION<=3) [RHS<=0]` | #927, #1031, #1032, #1038 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #938 `T-OR-D <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, SPAN<=3) [RHS<=0]` | #959 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #953 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #946 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #950 `T-OR-D <- (CLEAR-G<=3, ERECTED<=2, LANES<=0.3, LOCATION<=3, REL-L<=1) [RHS<=0]` | #951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #961 `T-OR-D <- (CLEAR-G<=3, ERECTED<=0, LANES<=0.3, LOCATION<=2) [RHS<=0]` | #955, #999 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #958 `T-OR-D <- (ID<=1, LANES<=0.3, LOCATION<=0) [RHS<=0]` | #1058 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1010 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=1) [RHS<=0]` | #962, #1036, #1037 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #990 `T-OR-D <- (CLEAR-G<=3, LENGTH<=20, LOCATION<=3, PURPOSE<=3) [RHS<=0]` | #1050, #1053 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #1015 `T-OR-D <- (LENGTH<=0, TYPE<=3) [RHS<=0]` | #998, #1017, #1059 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #1070 `MATERIAL <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=30) [RHS<=3]` | #1087, #1088, #1094, #1101 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #1081 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #1074, #1092 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #1162 `MATERIAL <- (ERECTED<=0, PURPOSE<=3, RIVER<=3) [RHS<=0]` | #1211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #1190 `MATERIAL <- (LANES<=0.3, LENGTH<=20, REL-L<=0, RIVER<=3) [RHS<=0]` | #1184, #1185, #1191, #1228 | condizione ridondante × 4 |
| RHS=SPAN, soglia 0 | #1233 `SPAN <- (ERECTED<=3, LOCATION<=1, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #1249, #1317, #1325 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #1240 `SPAN <- (ERECTED<=0, LANES<=0.3, LOCATION<=2) [RHS<=0]` | #1246, #1251, #1257, #1269, #1274, #1277, #1292, #1307, #1309, #1323, #1338 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #1256 `SPAN <- (ERECTED<=2, LANES<=0.3, LOCATION<=2, MATERIAL<=2, REL-L<=3) [RHS<=0]` | #1245, #1248, #1302, #1313, #1324 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #1267 `SPAN <- (ERECTED<=0, LOCATION<=3, TYPE<=3) [RHS<=0]` | #1247, #1253, #1273, #1291, #1306, #1315, #1329 | condizione ridondante × 7 |
| RHS=SPAN, soglia 0 | #1288 `SPAN <- (ERECTED<=0, ID<=1, LANES<=0.3, RIVER<=3) [RHS<=0]` | #1258 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #1321 `SPAN <- (ID<=1, LENGTH<=0, LOCATION<=1) [RHS<=0]` | #1275, #1279, #1286, #1290 | condizione ridondante × 4 |
| RHS=SPAN, soglia 0 | #1310 `SPAN <- (ERECTED<=0, LOCATION<=2, MATERIAL<=3, REL-L<=1) [RHS<=0]` | #1282, #1298, #1326, #1336 | condizione ridondante × 4 |
| RHS=SPAN, soglia 0 | #1303 `SPAN <- (ERECTED<=2, ID<=1, LOCATION<=3, MATERIAL<=3, PURPOSE<=3, REL-L<=0) [RHS<=0]` | #1337 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1344 `REL-L <- (CLEAR-G<=3, LANES<=0.3, LOCATION<=0, PURPOSE<=3) [RHS<=2]` | #1383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1367 `REL-L <- (LANES<=0.3, LENGTH<=30, MATERIAL<=3, RIVER<=3) [RHS<=2]` | #1345 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1373 `REL-L <- (LENGTH<=30, LOCATION<=3, MATERIAL<=3) [RHS<=2]` | #1346, #1370, #1405 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #1347 `REL-L <- (CLEAR-G<=3, LENGTH<=10, RIVER<=3) [RHS<=2]` | #1360 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1362 `REL-L <- (ERECTED<=3, LENGTH<=30, RIVER<=3) [RHS<=2]` | #1348, #1369, #1374, #1398 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #1350 `REL-L <- (LENGTH<=30, LOCATION<=0) [RHS<=2]` | #1364, #1394 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #1352 `REL-L <- (ID<=2, LENGTH<=20, MATERIAL<=2, SPAN<=3) [RHS<=2]` | #1390 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1411 `REL-L <- (LENGTH<=10, PURPOSE<=3) [RHS<=2]` | #1353, #1363, #1368, #1372 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #1359 `REL-L <- (LENGTH<=30, LOCATION<=3, TYPE<=3) [RHS<=2]` | #1389 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1365 `REL-L <- (ID<=2, LENGTH<=30, PURPOSE<=3, RIVER<=3) [RHS<=2]` | #1387 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1371 `REL-L <- (LENGTH<=20, PURPOSE<=3, TYPE<=3) [RHS<=2]` | #1376, #1409 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #1386 `REL-L <- (LANES<=0.3, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #1377 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1379 `REL-L <- (ID<=1, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #1388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #1399 `REL-L <- (ERECTED<=3, LENGTH<=30, LOCATION<=3) [RHS<=2]` | #1380 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1406 `REL-L <- (ERECTED<=3, LENGTH<=30, PURPOSE<=3) [RHS<=2]` | #1392 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #1414 `REL-L <- (ERECTED<=0, PURPOSE<=3, RIVER<=3) [RHS<=2]` | #1404, #1413 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #1436 `REL-L <- (LENGTH<=0, LOCATION<=2, MATERIAL<=2) [RHS<=1]` | #1416, #1482 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #1454 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=3) [RHS<=1]` | #1417 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #1420 `REL-L <- (ERECTED<=3, LANES<=0.3, LOCATION<=1) [RHS<=1]` | #1462, #1475 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1423 `REL-L <- (LENGTH<=20, LOCATION<=3, TYPE<=3) [RHS<=1]` | #1429, #1432, #1442, #1445, #1449, #1457, #1480, #1490, #1494 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1425 `REL-L <- (ID<=1, LANES<=0.3, LENGTH<=30, LOCATION<=2) [RHS<=1]` | #1443 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1431 `REL-L <- (ERECTED<=3, LENGTH<=30, TYPE<=3) [RHS<=1]` | #1438, #1446, #1466, #1471, #1472, #1489 | condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #1491 `REL-L <- (LENGTH<=0, RIVER<=3, TYPE<=3) [RHS<=1]` | #1433, #1450 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #1434 `REL-L <- (CLEAR-G<=3, ERECTED<=0, LANES<=0.3, TYPE<=3) [RHS<=1]` | #1478 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1453 `REL-L <- (ERECTED<=0, ID<=2, T-OR-D<=3, TYPE<=3) [RHS<=1]` | #1469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #1473 `REL-L <- (CLEAR-G<=3, LENGTH<=20, PURPOSE<=3, TYPE<=3) [RHS<=1]` | #1493 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #1504 `REL-L <- (LANES<=0.3, LENGTH<=0, MATERIAL<=3, PURPOSE<=3, TYPE<=3) [RHS<=0]` | #1586 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #1521 `REL-L <- (LENGTH<=30, LOCATION<=0, TYPE<=3) [RHS<=0]` | #1508, #1522, #1528, #1552, #1553, #1561, #1575, #1583, #1595, #1605, #1621, #1623 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #1637 `REL-L <- (ERECTED<=3, LENGTH<=10, LOCATION<=2) [RHS<=0]` | #1516, #1524, #1525, #1526, #1536, #1554, #1565, #1567, #1568, #1577, #1578, #1591, #1606 | condizione ridondante × 13 |
| RHS=REL-L, soglia 0 | #1545 `REL-L <- (ERECTED<=3, ID<=1, LANES<=0.3, LOCATION<=1, MATERIAL<=3) [RHS<=0]` | #1632 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #1650 `REL-L <- (LANES<=0.3, LENGTH<=30, LOCATION<=3, TYPE<=3) [RHS<=0]` | #1549, #1599, #1610, #1643 | condizione ridondante × 4 |
| RHS=REL-L, soglia 0 | #1585 `REL-L <- (CLEAR-G<=3, LENGTH<=10, RIVER<=3, SPAN<=3, TYPE<=3) [RHS<=0]` | #1596 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #1594 `REL-L <- (LANES<=0.3, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #1626 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #1773 `TYPE <- (ERECTED<=0, LOCATION<=1, PURPOSE<=3) [RHS<=0]` | #1651, #1652, #1664, #1671, #1674, #1688, #1710, #1725, #1726, #1740, #1746, #1756, #1766, #1767, #1799, #1802, #1825 | condizione ridondante × 17 |
| RHS=TYPE, soglia 0 | #1667 `TYPE <- (LENGTH<=30, LOCATION<=0, REL-L<=0) [RHS<=0]` | #1653, #1657, #1661, #1665, #1668, #1676, #1689, #1694, #1695, #1715, #1729, #1735, #1749, #1777, #1788, #1814, #1827 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #1658 `TYPE <- (LENGTH<=20, LOCATION<=3, MATERIAL<=2, REL-L<=1, SPAN<=3) [RHS<=0]` | #1670, #1677, #1681, #1731, #1760, #1805, #1807, #1809, #1810 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 0 | #1734 `TYPE <- (LANES<=0.3, LENGTH<=30, LOCATION<=1, REL-L<=0) [RHS<=0]` | #1660, #1675, #1678, #1680, #1685, #1700, #1724, #1738, #1752, #1768, #1775, #1780, #1794, #1801, #1808, #1822 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 0 | #1733 `TYPE <- (LANES<=0.3, LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #1663, #1705, #1737, #1769, #1806, #1824 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #1669 `TYPE <- (LANES<=0.3, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #1701, #1748, #1762, #1770, #1789 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #1679 `TYPE <- (CLEAR-G<=3, LENGTH<=20, LOCATION<=3, PURPOSE<=3, REL-L<=1) [RHS<=0]` | #1672, #1673, #1699, #1823 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #1751 `TYPE <- (LANES<=0.3, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #1684, #1692, #1718, #1742, #1765, #1792, #1811 | condizione ridondante × 7 |
| RHS=TYPE, soglia 0 | #1687 `TYPE <- (LENGTH<=30, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #1704, #1730, #1747, #1761, #1771, #1793, #1815 | condizione ridondante × 7 |
| RHS=TYPE, soglia 0 | #1821 `TYPE <- (ID<=1, LENGTH<=30, LOCATION<=0) [RHS<=0]` | #1690, #1691, #1696, #1697, #1720, #1723, #1732, #1736, #1753, #1754, #1758, #1774, #1776, #1779, #1791, #1797, #1798, #1803, #1804, #1813 | condizione ridondante × 20 |
| RHS=TYPE, soglia 0 | #1739 `TYPE <- (CLEAR-G<=3, LENGTH<=0, LOCATION<=2, PURPOSE<=3, SPAN<=3) [RHS<=0]` | #1728, #1778 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #1757 `TYPE <- (CLEAR-G<=3, LANES<=0.3, LENGTH<=0, REL-L<=0, SPAN<=3) [RHS<=0]` | #1790 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=REL-L, soglia RHS=2) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1356 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, RIVER<=3, T-OR-D<=3, TYPE<=3) [RHS<=2]` | 34 |
| 1357 | `REL-L <- (CLEAR-G<=3, LANES<=0.3, SPAN<=3, TYPE<=3) [RHS<=2]` | 25 |

Copertura: Cov(A→B) = 61.11%, Cov(B→A) = 50.00%; il minimo è 50.00%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1830 a 1448 regole riduce il termine quadratico di circa **1.6 volte** ((1830/1448)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1307 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_56_3/soglia_3/rfd_potate_bridges_56_3_soglia_3.csv`
