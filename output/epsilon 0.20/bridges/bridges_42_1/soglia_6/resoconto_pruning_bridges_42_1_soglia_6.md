# Potatura semantica delle RFD — bridges_42_1, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_bridges.csv`
- Dataset: `bridges_42_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5381 |
| RFD dopo il pruning | 4172 |
| RFD rimosse | 1209 |
| Riduzione | 22.5% |
| Gruppi (RHS, soglia RHS) | 38 |
| Cluster totali | 4172 |
| Cluster con più di una RFD | 209 |
| Cluster da una sola RFD | 3963 |
| RFD con donor set vuoto (non fuse) | 3873 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.66x |

## Lettura del risultato

La riduzione è 22.5% (1209 regole su 5381). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 209 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 4 regole; rappresentante scelta: #2857 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=4, PURPOSE<=6, REL-L<=6, TYPE<=5) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 2857 | `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=4, PURPOSE<=6, REL-L<=6, TYPE<=5) [RHS<=0]` | 6 | 6 | 0.0000 | 0.0000 | **rappresentante** |
| 2935 | `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=4, PURPOSE<=6, REL-L<=6, RIVER<=6, TYPE<=5) [RHS<=0]` | 7 | 6 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 3157 | `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=4, PURPOSE<=6, SPAN<=6, TYPE<=5) [RHS<=0]` | 6 | 5 | 0.0000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |

La regola #2935 ha 7 attributi LHS contro 6 di #2857, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 7 regole; rappresentante scelta: #3030 `T-OR-D <- (CLEAR-G<=6, LENGTH<=10, PURPOSE<=6) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 2996 | `T-OR-D <- (LANES<=0.6, LENGTH<=10, LOCATION<=4) [RHS<=0]` | 3 | 4 | 0.4000 | 0.0000 | sbilanciata (somma distanze 0.4000 contro 0.0000) |
| 3030 | `T-OR-D <- (CLEAR-G<=6, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | 3 | 1 | 0.0000 | 0.0000 | **rappresentante** |
| 3217 | `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | 3 | 6 | 0.6000 | 0.0000 | sbilanciata (somma distanze 0.6000 contro 0.0000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #3030 ha la somma di distanze minima (0.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #3217 (0.6000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 6 | #753 `LOCATION <- (CLEAR-G<=6, ERECTED<=0, LENGTH<=60, RIVER<=6) [RHS<=6]` | #744, #761, #766, #768, #788, #800, #828, #875, #879, #880, #907, #926, #928 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LOCATION, soglia 6 | #818 `LOCATION <- (ERECTED<=1, ID<=1, LANES<=0.6, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=6]` | #745, #746, #812, #813, #814, #836, #840, #841, #873, #894, #895, #901, #911, #912, #913, #929, #930, #931, #935 | condizione ridondante × 19 |
| RHS=LOCATION, soglia 6 | #754 `LOCATION <- (ERECTED<=5, LENGTH<=30, RIVER<=1) [RHS<=6]` | #747, #801, #823, #844, #856, #866, #869, #889, #922, #933 | condizione ridondante × 10 |
| RHS=LOCATION, soglia 6 | #835 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #748, #749, #752, #756, #757, #763, #765, #769, #770, #771, #772, #773, #774, #776, #777, #779, #780, #782, #784, #789, #792, #797, #799, #808, #810, #819, #821, #826, #827, #831, #832, #833, #838, #842, #843, #848, #862, #863, #864, #865, #874, #882, #883, #884, #885, #893, #897, #905, #908, #914, #916, #917, #918, #925, #927 | condizione ridondante × 54; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #750 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #787, #811, #834, #847 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 6 | #764 `LOCATION <- (CLEAR-G<=6, ID<=1, LANES<=0.6, LENGTH<=60, REL-L<=0, SPAN<=5) [RHS<=6]` | #758 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #786 `LOCATION <- (CLEAR-G<=6, LENGTH<=30, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=6]` | #759, #854, #855, #871, #876, #881, #888, #906 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 6 | #852 `LOCATION <- (CLEAR-G<=6, ID<=2, LENGTH<=60, REL-L<=0, RIVER<=6, SPAN<=5, TYPE<=6) [RHS<=6]` | #781, #829, #830, #872, #878, #896 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #783 `LOCATION <- (LANES<=0.6, LENGTH<=50, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=6]` | #785, #790, #796, #798, #804, #809, #820, #822, #839, #868, #886, #915 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #936 `LOCATION <- (ERECTED<=0, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=5]` | #939, #941, #950, #952, #953, #955, #969, #974, #979, #982, #983, #984, #986, #988, #990, #996, #997, #1003, #1004, #1005, #1007, #1008, #1009, #1010, #1011, #1036, #1037, #1039, #1040, #1041, #1042, #1045, #1060, #1065 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #964 `LOCATION <- (CLEAR-G<=6, ID<=1, LENGTH<=20, REL-L<=0, TYPE<=6) [RHS<=5]` | #937, #1006, #1028, #1068, #1085 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1038 `LOCATION <- (CLEAR-G<=6, LENGTH<=30, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=5]` | #938, #1027 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 5 | #958 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=5]` | #940, #944, #945, #949, #954, #957, #961, #967, #970, #972, #973, #977, #985, #987, #991, #994, #999, #1001, #1015, #1021, #1025, #1026, #1043, #1054, #1055, #1056, #1057, #1058, #1059, #1063, #1067, #1070, #1074, #1075, #1076, #1077, #1078, #1079, #1081 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #948 `LOCATION <- (LANES<=0.6, LENGTH<=20, PURPOSE<=6, RIVER<=6, SPAN<=5) [RHS<=5]` | #962, #995, #1018, #1024, #1032, #1035, #1062, #1064, #1069, #1071 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #951 `LOCATION <- (LANES<=0.6, LENGTH<=10, RIVER<=6) [RHS<=5]` | #993, #1049, #1084 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 5 | #1022 `LOCATION <- (LANES<=0.6, LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=5]` | #959, #966, #992, #1002, #1033, #1050 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1044 `LOCATION <- (CLEAR-G<=6, LENGTH<=10, REL-L<=0, TYPE<=5) [RHS<=5]` | #963, #968, #1000, #1012, #1016, #1082, #1083 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 5 | #1020 `LOCATION <- (CLEAR-G<=6, LENGTH<=20, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=5]` | #975 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #980 `LOCATION <- (ERECTED<=6, ID<=2, LENGTH<=30, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=5]` | #981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1051 `LOCATION <- (LENGTH<=10, REL-L<=0, RIVER<=6, TYPE<=6) [RHS<=5]` | #1013 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1053 `LOCATION <- (CLEAR-G<=6, ID<=1, LENGTH<=10, RIVER<=6) [RHS<=5]` | #1073 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #1126 `LOCATION <- (CLEAR-G<=6, ERECTED<=3, LENGTH<=60, PURPOSE<=6, RIVER<=6, SPAN<=5) [RHS<=4]` | #1086, #1131 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #1090 `LOCATION <- (ERECTED<=6, LENGTH<=20, RIVER<=6) [RHS<=4]` | #1087, #1093, #1095, #1099, #1100, #1101, #1102, #1103, #1104, #1105, #1110, #1111, #1113, #1120, #1121, #1124, #1125, #1127, #1129, #1132, #1133, #1134 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #1088 `LOCATION <- (CLEAR-G<=6, ERECTED<=5, LANES<=0.6, LENGTH<=60, PURPOSE<=6, TYPE<=6) [RHS<=4]` | #1091, #1128 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #1092 `LOCATION <- (ERECTED<=6, LENGTH<=60, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=4]` | #1098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #1094 `LOCATION <- (LENGTH<=0, RIVER<=6, SPAN<=5, TYPE<=6) [RHS<=4]` | #1112, #1114, #1115, #1116, #1123 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 4 | #1118 `LOCATION <- (CLEAR-G<=6, LENGTH<=0, REL-L<=0, TYPE<=6) [RHS<=4]` | #1122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #1153 `LOCATION <- (LANES<=0.6, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=3]` | #1135, #1142, #1144, #1157, #1161, #1171, #1172, #1181, #1184, #1185, #1190, #1193, #1194 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=LOCATION, soglia 3 | #1204 `LOCATION <- (CLEAR-G<=6, ERECTED<=0, LENGTH<=60) [RHS<=3]` | #1139, #1173, #1186, #1198 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 3 | #1154 `LOCATION <- (LENGTH<=0, RIVER<=6, SPAN<=5, TYPE<=4) [RHS<=3]` | #1140, #1147, #1155, #1158, #1166, #1179, #1180, #1199, #1201, #1202, #1207, #1213 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 3 | #1149 `LOCATION <- (ERECTED<=6, LENGTH<=0, RIVER<=6) [RHS<=3]` | #1163, #1168, #1169, #1197, #1217 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #1189 `LOCATION <- (CLEAR-G<=6, LENGTH<=0, REL-L<=0, TYPE<=5) [RHS<=3]` | #1164, #1175, #1203, #1214 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 3 | #1174 `LOCATION <- (CLEAR-G<=6, ID<=1, LENGTH<=0, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #1210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #1182 `LOCATION <- (CLEAR-G<=6, LENGTH<=0, REL-L<=0, SPAN<=5, TYPE<=6) [RHS<=3]` | #1187, #1188 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 2 | #1303 `LOCATION <- (CLEAR-G<=6, ERECTED<=3, LENGTH<=60, PURPOSE<=6, REL-L<=1) [RHS<=2]` | #1229, #1280, #1304 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 2 | #1234 `LOCATION <- (CLEAR-G<=6, ID<=1, LENGTH<=0, REL-L<=0, TYPE<=6) [RHS<=2]` | #1242, #1257, #1269, #1277, #1279, #1295, #1308 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 1 | #1314 `LOCATION <- (CLEAR-G<=6, ERECTED<=0, LENGTH<=60, TYPE<=6) [RHS<=1]` | #1313, #1319, #1342, #1346, #1348 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 0 | #1362 `LOCATION <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LENGTH<=60) [RHS<=0]` | #1359 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #1380 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #1382, #1391, #1411 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #1404 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=2, T-OR-D<=6, TYPE<=6) [RHS<=6]` | #1383, #1389, #1390, #1397 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 6 | #1393 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, T-OR-D<=6, TYPE<=6) [RHS<=6]` | #1384, #1407 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 4 | #1413 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #1414, #1427, #1429, #1431, #1433, #1437, #1438 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #1424 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, TYPE<=5) [RHS<=4]` | #1415, #1420, #1421, #1425, #1434, #1436 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #1417 `PURPOSE <- (ERECTED<=4, LOCATION<=4, MATERIAL<=4, REL-L<=0, T-OR-D<=6, TYPE<=5) [RHS<=4]` | #1428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #1418 `PURPOSE <- (ERECTED<=1, LOCATION<=4, REL-L<=0, RIVER<=6, T-OR-D<=6) [RHS<=4]` | #1441 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #1419 `PURPOSE <- (ERECTED<=1, LOCATION<=2, REL-L<=0, T-OR-D<=6) [RHS<=4]` | #1440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1486 `PURPOSE <- (CLEAR-G<=6, ERECTED<=2, LANES<=0.6, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #1442, #1513, #1516, #1633, #1689, #1707 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1460 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=6, TYPE<=5) [RHS<=0]` | #1445, #1638, #1676, #1746, #1783, #1817 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #1468 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=5, REL-L<=0, SPAN<=3) [RHS<=0]` | #1449, #1450, #1451, #1454, #1455, #1469, #1481, #1482, #1495, #1503, #1512, #1514, #1515, #1529, #1530, #1534, #1547, #1548, #1552, #1553, #1578, #1579, #1580, #1600, #1629, #1630, #1651, #1652, #1653, #1654, #1697, #1703, #1704, #1711, #1712, #1713, #1770, #1774, #1775, #1800, #1832 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=PURPOSE, soglia 0 | #1497 `PURPOSE <- (CLEAR-G<=6, ERECTED<=1, LANES<=0.6, LOCATION<=4, REL-L<=0) [RHS<=0]` | #1452, #1549, #1681, #1716, #1776 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1453 `PURPOSE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=20, LOCATION<=4, RIVER<=6) [RHS<=0]` | #1532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1456 `PURPOSE <- (ERECTED<=0, LANES<=0.6, REL-L<=0, T-OR-D<=6) [RHS<=0]` | #1471, #1475, #1477, #1478, #1485, #1487, #1492, #1494, #1510, #1594, #1601, #1613, #1627, #1635, #1644, #1645, #1657, #1665, #1671, #1709, #1730, #1739, #1740, #1741, #1757, #1794, #1823, #1828, #1829, #1833, #1841 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #1457 `PURPOSE <- (ERECTED<=6, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #1470, #1507, #1508, #1535, #1536, #1540, #1545, #1570, #1582, #1599, #1602, #1617, #1618, #1619, #1620, #1648, #1649, #1669, #1700, #1722, #1723, #1729, #1751, #1755, #1762, #1766, #1767, #1768, #1771, #1772, #1773, #1785, #1813, #1827 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 14 |
| RHS=PURPOSE, soglia 0 | #1467 `PURPOSE <- (ERECTED<=1, ID<=1, LOCATION<=5, REL-L<=0, SPAN<=6) [RHS<=0]` | #1528, #1554, #1575, #1684, #1717, #1752 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #1479 `PURPOSE <- (ERECTED<=0, MATERIAL<=4, RIVER<=6, TYPE<=4) [RHS<=0]` | #1551 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1826 `PURPOSE <- (ID<=1, LENGTH<=60, LOCATION<=0) [RHS<=0]` | #1496, #1546, #1590, #1702 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #1818 `PURPOSE <- (ERECTED<=1, LOCATION<=5, REL-L<=0, SPAN<=6, TYPE<=5) [RHS<=0]` | #1499, #1572, #1662, #1820, #1839, #1840 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #1672 `PURPOSE <- (ERECTED<=1, LOCATION<=4, REL-L<=0, TYPE<=4) [RHS<=0]` | #1504, #1636, #1637, #1673, #1683, #1691, #1692, #1763, #1769, #1793 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1718 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, SPAN<=6, TYPE<=5) [RHS<=0]` | #1509, #1526, #1611, #1614, #1668 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 0 | #1527 `PURPOSE <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, REL-L<=6) [RHS<=0]` | #1687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1537 `PURPOSE <- (LANES<=0.6, LENGTH<=20, REL-L<=0, T-OR-D<=6, TYPE<=6) [RHS<=0]` | #1586, #1658 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #1581 `PURPOSE <- (LANES<=0.6, LENGTH<=60, LOCATION<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #1555, #1583, #1606, #1621, #1663 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #1561 `PURPOSE <- (LANES<=0.6, LENGTH<=60, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #1837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1563 `PURPOSE <- (LANES<=0.6, LENGTH<=20, LOCATION<=4, MATERIAL<=4) [RHS<=0]` | #1814, #1838 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #1639 `PURPOSE <- (ID<=1, LANES<=0.6, LOCATION<=3, MATERIAL<=4, REL-L<=6, SPAN<=5) [RHS<=0]` | #1659, #1831 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1678 `PURPOSE <- (ID<=1, LANES<=0.6, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #1660 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1690 `PURPOSE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, LOCATION<=4, REL-L<=1) [RHS<=0]` | #1799 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1743 `PURPOSE <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #1788, #1836 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #2342 `LANES <- (CLEAR-G<=6, ERECTED<=1, REL-L<=0, RIVER<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #2029, #2030, #2129, #2200, #2334, #2336 | condizione ridondante × 6 |
| RHS=LANES, soglia 0 | #2256 `LANES <- (CLEAR-G<=6, ERECTED<=1, LOCATION<=4, SPAN<=6, TYPE<=5) [RHS<=0]` | #2031, #2103, #2166, #2219, #2238, #2373 | condizione ridondante × 6 |
| RHS=LANES, soglia 0 | #2132 `LANES <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LOCATION<=6, TYPE<=6) [RHS<=0]` | #2032, #2100, #2355 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #2144 `LANES <- (ID<=1, LENGTH<=0, LOCATION<=6, MATERIAL<=2) [RHS<=0]` | #2034, #2038, #2060, #2071, #2080, #2118, #2136, #2159, #2227, #2277, #2304, #2327, #2368 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #2226 `LANES <- (ID<=1, LENGTH<=40, LOCATION<=4, PURPOSE<=6) [RHS<=0]` | #2040, #2316, #2362 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #2383 `LANES <- (LENGTH<=40, LOCATION<=0, PURPOSE<=6) [RHS<=0]` | #2041, #2058, #2077, #2104, #2105, #2114, #2120, #2122, #2162, #2223, #2274, #2293, #2332, #2346, #2347, #2352, #2371, #2384 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2066 `LANES <- (CLEAR-G<=6, ERECTED<=6, LENGTH<=60, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=0]` | #2131 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2075 `LANES <- (CLEAR-G<=6, ERECTED<=1, LOCATION<=6, REL-L<=0, TYPE<=4) [RHS<=0]` | #2083, #2101, #2157, #2167, #2179, #2191, #2198, #2220, #2255, #2259, #2390 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2153 `LANES <- (ID<=1, LENGTH<=0, TYPE<=5) [RHS<=0]` | #2086, #2127, #2134, #2139, #2145, #2161, #2217, #2300, #2377 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2194 `LANES <- (LENGTH<=40, LOCATION<=4, PURPOSE<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #2112, #2195, #2196, #2205, #2263, #2264, #2301, #2348 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #2121 `LANES <- (LENGTH<=20, LOCATION<=2, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #2182, #2351, #2372 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #2215 `LANES <- (ID<=1, LENGTH<=0, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #2135, #2143, #2151, #2160, #2237, #2302 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2225 `LANES <- (LENGTH<=0, PURPOSE<=6, SPAN<=3, TYPE<=6) [RHS<=0]` | #2258 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #2272 `LANES <- (CLEAR-G<=6, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #2369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2296 `LANES <- (LENGTH<=0, LOCATION<=6, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #2273, #2297 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2841 `CLEAR-G <- (ERECTED<=6, LENGTH<=0) [RHS<=0]` | #2392, #2442, #2450, #2464, #2571, #2644, #2738, #2782 | condizione ridondante × 8 |
| RHS=CLEAR-G, soglia 0 | #2393 `CLEAR-G <- (LENGTH<=60, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2394, #2577 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2601 `CLEAR-G <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #2395, #2396, #2413, #2414, #2418, #2419, #2452, #2453, #2470, #2480, #2481, #2482, #2485, #2503, #2506, #2560, #2561, #2588, #2590, #2631, #2632, #2681, #2682, #2725, #2742, #2743, #2744, #2763, #2791, #2792, #2796 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #2630 `CLEAR-G <- (LENGTH<=60, LOCATION<=1, MATERIAL<=4) [RHS<=0]` | #2397, #2420, #2491, #2508, #2545, #2605, #2640, #2773, #2776, #2777 | condizione ridondante × 10 |
| RHS=CLEAR-G, soglia 0 | #2406 `CLEAR-G <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=0]` | #2616, #2707 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2411 `CLEAR-G <- (ERECTED<=6, LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #2422, #2512 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2415 `CLEAR-G <- (ERECTED<=5, LENGTH<=60, RIVER<=1) [RHS<=0]` | #2416, #2428, #2566, #2620, #2741 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2511 `CLEAR-G <- (ID<=2, LENGTH<=20, MATERIAL<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #2429, #2579, #2824 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2563 `CLEAR-G <- (LENGTH<=60, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #2430 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2469 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=0]` | #2432, #2540, #2543, #2576 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #2724 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #2434, #2435, #2451, #2455, #2471, #2472, #2504, #2505, #2541, #2544, #2546, #2547, #2589, #2591, #2594, #2663, #2693, #2694, #2696, #2697, #2716, #2750, #2751, #2757, #2812 | condizione ridondante × 25 |
| RHS=CLEAR-G, soglia 0 | #2799 `CLEAR-G <- (ID<=1, LENGTH<=60, REL-L<=0, TYPE<=3) [RHS<=0]` | #2476, #2477, #2673 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #2642 `CLEAR-G <- (ERECTED<=6, LANES<=0.6, LOCATION<=1, TYPE<=5) [RHS<=0]` | #2501, #2532, #2797, #2805 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #2704 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, TYPE<=5) [RHS<=0]` | #2595 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2613 `CLEAR-G <- (LENGTH<=50, LOCATION<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #2607, #2614, #2706, #2708, #2762, #2764 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #2639 `CLEAR-G <- (LENGTH<=60, LOCATION<=6, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #2790 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2843 `T-OR-D <- (CLEAR-G<=6, ID<=1, LANES<=0.6, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #3038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2854 `T-OR-D <- (LENGTH<=40, LOCATION<=6, TYPE<=4) [RHS<=0]` | #2844, #2845, #2849, #2850, #2878, #2890, #2907, #2918, #2984, #3072 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2863 `T-OR-D <- (ERECTED<=6, LENGTH<=20, RIVER<=6) [RHS<=0]` | #2846, #2937, #2944, #2974, #3005, #3076, #3078, #3149, #3218 | condizione ridondante × 9 |
| RHS=T-OR-D, soglia 0 | #2847 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=6) [RHS<=0]` | #2899, #3216 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #2848 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #3117, #3198, #3214 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3224 `T-OR-D <- (ERECTED<=6, LENGTH<=10) [RHS<=0]` | #2851, #2883, #3015 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #2852 `T-OR-D <- (LANES<=0.6, LENGTH<=20, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #2957, #3113 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2853 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=6) [RHS<=0]` | #2860, #2943, #3045, #3071, #3135, #3208, #3209 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2855 `T-OR-D <- (LENGTH<=0, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2856, #2985, #3194 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2857 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=4, PURPOSE<=6, REL-L<=6, TYPE<=5) [RHS<=0]` | #2935, #3074, #3157 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2911 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #2858, #2936, #3158 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #3009 `T-OR-D <- (LENGTH<=10, LOCATION<=4, SPAN<=5) [RHS<=0]` | #2859, #3029 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3046 `T-OR-D <- (ERECTED<=1, LENGTH<=60, TYPE<=6) [RHS<=0]` | #2861, #2873, #2896, #2902, #2976, #3010, #3017, #3018, #3031, #3058, #3097, #3121, #3132, #3144, #3151, #3159, #3176, #3177 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2927 `T-OR-D <- (ERECTED<=6, LENGTH<=60, LOCATION<=4, TYPE<=6) [RHS<=0]` | #2862, #2891, #2928, #2929, #2942, #3006, #3037, #3090, #3091, #3112, #3127, #3128, #3133, #3192, #3219 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #2864 `T-OR-D <- (ERECTED<=6, ID<=1, LOCATION<=3, REL-L<=1, SPAN<=5) [RHS<=0]` | #2865, #2870, #2905, #2921, #2931, #2972, #3170 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2908 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=6, SPAN<=6) [RHS<=0]` | #2866, #2882, #2895, #2917, #2948, #2949, #3000, #3003, #3041, #3043, #3120, #3142, #3147, #3183, #3225 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #2900 `T-OR-D <- (ERECTED<=6, LENGTH<=60, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #2867, #2868, #2869, #2875, #2876, #2880, #2886, #2888, #2893, #2901, #2914, #2915, #2916, #2920, #2932, #2933, #2934, #2951, #2952, #2970, #2971, #2975, #2977, #2978, #2986, #2987, #2988, #2998, #3001, #3002, #3012, #3057, #3059, #3086, #3100, #3104, #3107, #3114, #3150, #3152, #3201, #3203, #3220 | condizione ridondante × 39; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #2872 `T-OR-D <- (ID<=2, LENGTH<=20, MATERIAL<=4, RIVER<=6, TYPE<=5) [RHS<=0]` | #3020 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2903 `T-OR-D <- (CLEAR-G<=6, ERECTED<=2, LANES<=0.6, LOCATION<=1) [RHS<=0]` | #2874, #2887, #2930, #3021, #3026, #3027, #3053, #3054, #3055, #3162, #3163, #3215, #3221, #3222 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=T-OR-D, soglia 0 | #3096 `T-OR-D <- (ERECTED<=5, LANES<=0.6, LENGTH<=20) [RHS<=0]` | #2877, #2925, #2990, #3099, #3205 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3047 `T-OR-D <- (ERECTED<=5, LENGTH<=30, TYPE<=5) [RHS<=0]` | #2879, #2963, #3035, #3048, #3049, #3050, #3082, #3116, #3118, #3119, #3154, #3167, #3204 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #3008 `T-OR-D <- (ERECTED<=6, LENGTH<=60, LOCATION<=2) [RHS<=0]` | #2881, #2894, #2909, #2926, #2960, #2979, #2997, #3011, #3024, #3025, #3033, #3067, #3087, #3092, #3098, #3109, #3123, #3126, #3131, #3134, #3136, #3143, #3146, #3161, #3174 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2892 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #2884, #2992, #3178 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #3111 `T-OR-D <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, REL-L<=1) [RHS<=0]` | #2885, #2897, #2919, #2938, #2994, #2999, #3130, #3148 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #3213 `T-OR-D <- (CLEAR-G<=6, LENGTH<=20, TYPE<=4) [RHS<=0]` | #2889, #2922, #2923, #2958, #3056 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #2904 `T-OR-D <- (LENGTH<=10, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #2980, #3164, #3184 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2912 `T-OR-D <- (ERECTED<=6, LENGTH<=60, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #2945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3062 `T-OR-D <- (LANES<=0.6, LENGTH<=60, LOCATION<=2, SPAN<=5) [RHS<=0]` | #2913, #2983, #3028, #3168, #3206 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #2939 `T-OR-D <- (LENGTH<=40, LOCATION<=0) [RHS<=0]` | #2959 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3030 `T-OR-D <- (CLEAR-G<=6, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | #2940, #2996, #3022, #3032, #3095, #3217 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=T-OR-D, soglia 0 | #2995 `T-OR-D <- (LANES<=0.6, LENGTH<=60, LOCATION<=1) [RHS<=0]` | #2941, #3185 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3007 `T-OR-D <- (ERECTED<=6, LENGTH<=20, LOCATION<=6) [RHS<=0]` | #2946, #2961, #3004, #3077, #3211 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #2950 `T-OR-D <- (ERECTED<=6, ID<=1, LOCATION<=3, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #2953, #2954, #2982, #3191 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #3165 `T-OR-D <- (ERECTED<=6, LENGTH<=50, REL-L<=1) [RHS<=0]` | #2962 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3181 `T-OR-D <- (ERECTED<=6, ID<=1, LOCATION<=2, SPAN<=5) [RHS<=0]` | #2964, #2973, #2993, #3069, #3187, #3188 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2969 `T-OR-D <- (LENGTH<=0, TYPE<=4) [RHS<=0]` | #3153 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3200 `T-OR-D <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=20, LOCATION<=4) [RHS<=0]` | #3013 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3016 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=6, REL-L<=1) [RHS<=0]` | #3068, #3110, #3210 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3023 `T-OR-D <- (CLEAR-G<=6, ERECTED<=6, ID<=1, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #3103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3034 `T-OR-D <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=4, SPAN<=5) [RHS<=0]` | #3065, #3101 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3040 `T-OR-D <- (LENGTH<=40, LOCATION<=6, REL-L<=1, TYPE<=5) [RHS<=0]` | #3155 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3042 `T-OR-D <- (ERECTED<=2, LOCATION<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #3202, #3226 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3171 `T-OR-D <- (ERECTED<=1, ID<=1, REL-L<=0, RIVER<=6, TYPE<=4) [RHS<=0]` | #3044 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3064 `T-OR-D <- (LENGTH<=40, LOCATION<=2, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #3195 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3066 `T-OR-D <- (ID<=1, LANES<=0.6, RIVER<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #3105 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3182 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=2, SPAN<=6) [RHS<=0]` | #3070, #3169 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3075 `T-OR-D <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=0]` | #3138, #3199 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3083 `T-OR-D <- (ERECTED<=5, LANES<=0.6, LENGTH<=60, TYPE<=6) [RHS<=0]` | #3190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3166 `T-OR-D <- (ERECTED<=6, LENGTH<=60, REL-L<=0) [RHS<=0]` | #3085 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3140 `T-OR-D <- (ERECTED<=3, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #3088, #3093, #3137, #3141, #3212 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3106 `T-OR-D <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #3122, #3129 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #3115 `T-OR-D <- (CLEAR-G<=6, LENGTH<=40, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #3173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3124 `T-OR-D <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #3186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #3229 `MATERIAL <- (T-OR-D<=6) [RHS<=5]` | #3233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3252 `MATERIAL <- (CLEAR-G<=6, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #3249, #3267, #3275, #3282, #3283, #3295, #3307, #3316, #3341, #3348, #3349 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #3253 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=1) [RHS<=3]` | #3254, #3258, #3259, #3279, #3352, #3354 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=MATERIAL, soglia 3 | #3255 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, SPAN<=3) [RHS<=3]` | #3257, #3265, #3287, #3306, #3360 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3313 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #3276 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3293 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, REL-L<=0) [RHS<=3]` | #3284, #3320, #3361 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3342 `MATERIAL <- (ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0) [RHS<=3]` | #3331 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3490 `MATERIAL <- (LANES<=0.6, LOCATION<=0, REL-L<=0, TYPE<=3) [RHS<=0]` | #3377, #3378, #3397, #3442, #3542, #3581, #3584, #3585, #3591, #3600, #3665, #3666 | condizione ridondante × 12 |
| RHS=MATERIAL, soglia 0 | #3418 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3393, #3408, #3444, #3465, #3467, #3505, #3549, #3561, #3563, #3589 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #3573 `MATERIAL <- (ID<=1, LENGTH<=60, LOCATION<=4, TYPE<=5) [RHS<=0]` | #3441, #3511, #3604 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #3559 `MATERIAL <- (CLEAR-G<=6, LOCATION<=0, REL-L<=0, TYPE<=4) [RHS<=0]` | #3552 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3706 `SPAN <- (LENGTH<=60, LOCATION<=2, REL-L<=1) [RHS<=6]` | #3687, #3690, #3707, #3816, #3841 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3708 `SPAN <- (LENGTH<=40, LOCATION<=6, REL-L<=0) [RHS<=6]` | #3691, #3740 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3783 `SPAN <- (CLEAR-G<=6, ERECTED<=0, LOCATION<=6) [RHS<=6]` | #3702 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3739 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #3727, #3813, #3819, #3838 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #3794 `SPAN <- (ID<=1, LENGTH<=50, T-OR-D<=6) [RHS<=6]` | #3742, #3803, #3804 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #3961 `SPAN <- (ERECTED<=2, ID<=1, LENGTH<=60, TYPE<=5) [RHS<=0]` | #3986, #4025, #4047, #4072 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 2 | #4166 `REL-L <- (LENGTH<=60, LOCATION<=0) [RHS<=2]` | #4088, #4090, #4109, #4130, #4142, #4180, #4206, #4242 | condizione ridondante × 8 |
| RHS=REL-L, soglia 2 | #4139 `REL-L <- (ID<=1, LENGTH<=60, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #4089, #4135, #4140, #4172, #4231, #4234 | condizione ridondante × 6 |
| RHS=REL-L, soglia 2 | #4091 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4092 `REL-L <- (LENGTH<=40, PURPOSE<=6, RIVER<=6, SPAN<=5, T-OR-D<=6) [RHS<=2]` | #4167 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4205 `REL-L <- (ID<=1, LENGTH<=60, MATERIAL<=4, PURPOSE<=6) [RHS<=2]` | #4094, #4145 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4095 `REL-L <- (ID<=1, LENGTH<=60, RIVER<=6, SPAN<=5) [RHS<=2]` | #4240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4230 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #4097, #4111, #4121, #4129 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #4208 `REL-L <- (ID<=1, LENGTH<=60, TYPE<=4) [RHS<=2]` | #4099, #4128 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4138 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, RIVER<=6) [RHS<=2]` | #4100, #4171, #4185 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=REL-L, soglia 2 | #4125 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4102, #4122, #4123, #4195 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #4105 `REL-L <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #4168 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4106 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4177, #4197 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4160 `REL-L <- (ERECTED<=6, SPAN<=5, TYPE<=4) [RHS<=2]` | #4108, #4136, #4137, #4176, #4184 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #4110 `REL-L <- (LANES<=0.6, LOCATION<=0, MATERIAL<=4) [RHS<=2]` | #4163, #4175, #4194, #4207 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4169 `REL-L <- (LENGTH<=40, LOCATION<=6, SPAN<=5, TYPE<=6) [RHS<=2]` | #4112, #4117 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4153 `REL-L <- (ID<=1, LANES<=0.6, LOCATION<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4113, #4178, #4196 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #4114 `REL-L <- (LANES<=0.6, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #4165 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4116 `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4126 `REL-L <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4192 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4133 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #4157, #4190 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4193 `REL-L <- (LENGTH<=60, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #4143, #4155, #4221, #4224 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #4174 `REL-L <- (CLEAR-G<=6, LANES<=0.6, SPAN<=5, TYPE<=4) [RHS<=2]` | #4151 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4183 `REL-L <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #4181 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4310 `REL-L <- (CLEAR-G<=6, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #4338, #4348, #4405, #4416, #4419 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #4380 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, SPAN<=5) [RHS<=1]` | #4320, #4427 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #4398 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=1]` | #4450 | condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #4526 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=1, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #4710, #4727, #4770 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4581 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=2, MATERIAL<=4) [RHS<=0]` | #4534, #4730 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #4695 `REL-L <- (ID<=1, LENGTH<=40, LOCATION<=4, TYPE<=5) [RHS<=0]` | #4535, #4621, #4725 | condizione ridondante × 3 |
| RHS=REL-L, soglia 0 | #4592 `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=60, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #4542, #4737 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #4549 `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=0]` | #4777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4580 `REL-L <- (ID<=1, LENGTH<=60, PURPOSE<=6, RIVER<=6, TYPE<=5) [RHS<=0]` | #4647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4593 `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #4648 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4610 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #4661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4755 `REL-L <- (CLEAR-G<=6, LENGTH<=20, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #4619, #4729, #4809, #4810 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #4662 `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=2) [RHS<=0]` | #4694, #4747 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4826 `TYPE <- (ID<=2, LANES<=0.6, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #4864, #4897, #4968, #4999 | condizione ridondante × 4 |
| RHS=TYPE, soglia 6 | #4903 `TYPE <- (LENGTH<=0, LOCATION<=0) [RHS<=6]` | #4838, #4839, #4843, #4844, #4849, #4866, #4867, #4875, #4882, #4883, #4904, #4919, #4920, #4921, #4979, #4985 | condizione ridondante × 16 |
| RHS=TYPE, soglia 0 | #5208 `TYPE <- (LENGTH<=0, LOCATION<=0, SPAN<=5) [RHS<=0]` | #5092, #5107, #5201, #5225, #5226, #5232, #5234, #5235, #5237, #5243, #5244, #5251, #5261, #5262, #5294, #5295, #5308, #5320, #5321 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 0 | #5349 `TYPE <- (CLEAR-G<=6, ID<=2, LANES<=0.6, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #5287 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 3229 | `MATERIAL <- (T-OR-D<=6) [RHS<=5]` | 231 |
| 3230 | `MATERIAL <- (TYPE<=6) [RHS<=5]` | 171 |

Copertura: Cov(A→B) = 55.41%, Cov(B→A) = 82.55%; il minimo è 55.41%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5381 a 4172 regole riduce il termine quadratico di circa **1.7 volte** ((5381/4172)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 3873 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_42_1/soglia_6/rfd_potate_bridges_42_1_soglia_6.csv`
