# Potatura semantica delle RFD — bridges_56_2, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_bridges.csv`
- Dataset: `bridges_56_2.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5381 |
| RFD dopo il pruning | 3784 |
| RFD rimosse | 1597 |
| Riduzione | 29.7% |
| Gruppi (RHS, soglia RHS) | 38 |
| Cluster totali | 3784 |
| Cluster con più di una RFD | 249 |
| Cluster da una sola RFD | 3535 |
| RFD con donor set vuoto (non fuse) | 3426 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.02x |

## Lettura del risultato

La riduzione è 29.7% (1597 regole su 5381). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 249 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=SPAN, soglia RHS=6. Cluster di 3 regole; rappresentante scelta: #3770 `SPAN <- (LENGTH<=60, LOCATION<=1) [RHS<=6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3770 | `SPAN <- (LENGTH<=60, LOCATION<=1) [RHS<=6]` | 2 | 9 | 0.1000 | 0.0000 | **rappresentante** |
| 3816 | `SPAN <- (LENGTH<=60, LOCATION<=2, RIVER<=6) [RHS<=6]` | 3 | 9 | 0.1000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #3816 ha 3 attributi LHS contro 2 di #3770, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=T-OR-D, soglia RHS=0. Cluster di 10 regole; rappresentante scelta: #3116 `T-OR-D <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=50, TYPE<=4) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3084 | `T-OR-D <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, REL-L<=1) [RHS<=0]` | 4 | 8 | 1.3500 | 0.1250 | sbilanciata (somma distanze 1.3500 contro 0.1250) |
| 3085 | `T-OR-D <- (LANES<=0.6, LENGTH<=50, PURPOSE<=6, REL-L<=0) [RHS<=0]` | 4 | 8 | 0.7250 | 0.0000 | sbilanciata (somma distanze 0.7250 contro 0.1250) |
| 3116 | `T-OR-D <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=50, TYPE<=4) [RHS<=0]` | 4 | 8 | 0.1250 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #3116 ha la somma di distanze minima (0.1250). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #3084 (1.3500). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 6 | #806 `LOCATION <- (CLEAR-G<=6, ERECTED<=1, LENGTH<=30) [RHS<=6]` | #745, #746, #753, #794, #795, #803, #828, #837, #858, #859, #880, #890, #904, #907, #919, #920, #931, #934 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #754 `LOCATION <- (ERECTED<=5, LENGTH<=30, RIVER<=1) [RHS<=6]` | #747, #755, #766, #767, #768, #793, #800, #801, #802, #823, #844, #853, #856, #857, #866, #869, #870, #873, #879, #889, #894, #895, #902, #903, #922, #923, #929, #930, #932, #933 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 6 | #774 `LOCATION <- (LENGTH<=40, MATERIAL<=2, PURPOSE<=6, REL-L<=6, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #748, #792, #862, #886 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #927 `LOCATION <- (LENGTH<=30, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=6]` | #749, #752, #756, #763, #769, #770, #771, #772, #773, #776, #777, #779, #780, #781, #782, #784, #789, #796, #797, #798, #799, #804, #809, #810, #819, #820, #821, #827, #829, #830, #831, #833, #838, #839, #842, #843, #848, #852, #863, #864, #865, #868, #872, #874, #882, #884, #893, #896, #905, #908, #915, #916, #917, #918, #925 | condizione ridondante × 55 |
| RHS=LOCATION, soglia 6 | #750 `LOCATION <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=6]` | #787 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #807 `LOCATION <- (ID<=1, LENGTH<=30, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=6]` | #751, #762, #764, #778, #805, #824, #825, #846, #851, #861, #875, #887, #899, #900, #926 | condizione ridondante × 15 |
| RHS=LOCATION, soglia 6 | #835 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #757, #765, #822, #826, #877 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 6 | #845 `LOCATION <- (ID<=1, LENGTH<=40, PURPOSE<=6, RIVER<=6, SPAN<=5, TYPE<=6) [RHS<=6]` | #758, #788, #860, #891, #924 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 6 | #786 `LOCATION <- (CLEAR-G<=6, LENGTH<=30, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=6]` | #759, #854, #855, #871, #876, #881, #888, #906 | condizione ridondante × 8 |
| RHS=LOCATION, soglia 6 | #783 `LOCATION <- (LANES<=0.6, LENGTH<=50, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=6]` | #785, #790, #808, #832, #878, #883, #885, #897, #914 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 6 | #834 `LOCATION <- (LENGTH<=20, PURPOSE<=6, REL-L<=6, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #811, #847 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #867 `LOCATION <- (LANES<=0.6, LENGTH<=20, MATERIAL<=2, REL-L<=0, TYPE<=5) [RHS<=6]` | #892 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #911 `LOCATION <- (ERECTED<=3, ID<=1, LANES<=0.6, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #935 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #936 `LOCATION <- (ERECTED<=0, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=5]` | #952, #988, #990, #1003, #1004, #1042 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 5 | #937 `LOCATION <- (CLEAR-G<=6, ID<=1, LENGTH<=30, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=5]` | #971, #1029, #1031, #1080 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #1038 `LOCATION <- (CLEAR-G<=6, LENGTH<=30, PURPOSE<=6, SPAN<=5, TYPE<=5) [RHS<=5]` | #938, #975, #1027 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 5 | #996 `LOCATION <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LANES<=0.6, MATERIAL<=4, SPAN<=6, TYPE<=5) [RHS<=5]` | #939 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #954 `LOCATION <- (LENGTH<=30, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=5]` | #940, #945, #961, #967, #970, #972, #977, #987, #991, #994, #1015, #1025, #1032, #1057, #1067, #1071, #1075, #1077 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #980 `LOCATION <- (ERECTED<=6, ID<=2, LENGTH<=30, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=5]` | #941, #981, #1005, #1041, #1060 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #946 `LOCATION <- (ID<=1, LENGTH<=10, RIVER<=6, SPAN<=5) [RHS<=5]` | #942, #943, #947, #956, #960, #964, #965, #976, #989, #998, #1006, #1014, #1023, #1028, #1030, #1034, #1046, #1047, #1048, #1052, #1053, #1061, #1066, #1068, #1072, #1073, #1085 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LOCATION, soglia 5 | #958 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=5]` | #944, #948, #949, #957, #962, #973, #985, #995, #1018, #1021, #1054, #1055, #1056, #1058, #1059, #1078, #1081 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #951 `LOCATION <- (LANES<=0.6, LENGTH<=10, RIVER<=6) [RHS<=5]` | #959, #966, #993, #1017, #1033, #1049, #1084 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 5 | #1044 `LOCATION <- (CLEAR-G<=6, LENGTH<=10, REL-L<=0, TYPE<=5) [RHS<=5]` | #963, #968, #1000, #1012, #1016, #1082, #1083 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 5 | #1022 `LOCATION <- (LANES<=0.6, LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=5]` | #992, #1002, #1050 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1026 `LOCATION <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, SPAN<=5, TYPE<=3) [RHS<=5]` | #999, #1024, #1035, #1062, #1063, #1069, #1074, #1076, #1079 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 5 | #1064 `LOCATION <- (LENGTH<=20, PURPOSE<=6, RIVER<=6, SPAN<=5, T-OR-D<=6, TYPE<=6) [RHS<=5]` | #1001, #1070 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 5 | #1051 `LOCATION <- (LENGTH<=10, REL-L<=0, RIVER<=6, TYPE<=6) [RHS<=5]` | #1013 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #1106 `LOCATION <- (ID<=1, LANES<=0.6, LENGTH<=60, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=4]` | #1086, #1096, #1107, #1108, #1117 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #1095 `LOCATION <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6, RIVER<=1) [RHS<=4]` | #1088, #1091, #1092, #1093, #1099, #1100, #1101, #1102, #1103, #1104, #1110, #1112, #1113, #1114, #1115, #1120, #1121, #1123, #1124, #1126, #1127, #1128, #1129, #1131, #1132, #1134 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 4 | #1094 `LOCATION <- (LENGTH<=0, RIVER<=6, SPAN<=5, TYPE<=6) [RHS<=4]` | #1097, #1109, #1119, #1130 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 3 | #1153 `LOCATION <- (LANES<=0.6, LENGTH<=0, MATERIAL<=2, REL-L<=0) [RHS<=3]` | #1135, #1142, #1144, #1157, #1171, #1181, #1184, #1190, #1193, #1194 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 3 | #1138 `LOCATION <- (ID<=1, LENGTH<=0, RIVER<=6, SPAN<=5) [RHS<=3]` | #1136, #1137, #1140, #1143, #1147, #1152, #1154, #1155, #1158, #1159, #1163, #1165, #1166, #1174, #1180, #1191, #1195, #1199, #1200, #1201, #1202, #1210, #1212, #1213 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=LOCATION, soglia 3 | #1156 `LOCATION <- (ERECTED<=3, LENGTH<=30, PURPOSE<=6, RIVER<=6) [RHS<=3]` | #1139, #1146, #1162, #1167, #1173, #1178, #1192, #1196, #1216 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 3 | #1218 `LOCATION <- (ERECTED<=0, LENGTH<=30) [RHS<=3]` | #1141, #1150, #1151, #1176, #1204, #1205, #1209 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 3 | #1161 `LOCATION <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=0, RIVER<=6) [RHS<=3]` | #1172, #1183, #1185 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 3 | #1189 `LOCATION <- (CLEAR-G<=6, LENGTH<=0, REL-L<=0, TYPE<=5) [RHS<=3]` | #1164, #1175, #1203, #1214 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 3 | #1182 `LOCATION <- (CLEAR-G<=6, LENGTH<=0, REL-L<=0, SPAN<=5, TYPE<=6) [RHS<=3]` | #1187, #1188 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 2 | #1220 `LOCATION <- (ID<=1, LENGTH<=0, PURPOSE<=6, TYPE<=3) [RHS<=2]` | #1221, #1230, #1232, #1234, #1237, #1238, #1239, #1240, #1241, #1242, #1252, #1253, #1257, #1259, #1260, #1261, #1262, #1268, #1269, #1270, #1272, #1274, #1275, #1277, #1278, #1279, #1281, #1282, #1283, #1284, #1288, #1289, #1290, #1291, #1294, #1295, #1299, #1300, #1301, #1302, #1306, #1308 | condizione ridondante × 39; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 2 | #1248 `LOCATION <- (ERECTED<=3, LENGTH<=30, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #1226, #1231, #1233, #1235, #1249, #1250, #1251, #1255, #1256, #1266, #1267, #1280, #1296, #1303, #1304, #1307, #1309 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 1 | #1318 `LOCATION <- (ERECTED<=0, LENGTH<=30, T-OR-D<=6) [RHS<=1]` | #1310, #1311, #1312, #1313, #1314, #1315, #1316, #1317, #1319, #1320, #1322, #1323, #1324, #1325, #1326, #1327, #1328, #1329, #1330, #1332, #1333, #1334, #1335, #1336, #1337, #1338, #1339, #1340, #1342, #1343, #1344, #1345, #1346, #1347, #1348, #1349, #1351, #1352 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=PURPOSE, soglia 6 | #1380 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=2, REL-L<=0) [RHS<=6]` | #1382, #1384, #1386, #1388, #1389, #1390, #1391, #1392, #1393, #1394, #1395, #1396, #1397, #1401, #1402, #1403, #1404, #1407, #1408, #1409, #1411 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=PURPOSE, soglia 4 | #1413 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #1415, #1417, #1421, #1423, #1424, #1426, #1427, #1428, #1430, #1433, #1434, #1437, #1439 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #1414 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #1438 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1474 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #1442, #1446, #1449, #1450, #1451, #1454, #1455, #1468, #1469, #1476, #1477, #1481, #1483, #1484, #1486, #1488, #1493, #1494, #1495, #1499, #1503, #1504, #1509, #1510, #1512, #1513, #1514, #1515, #1516, #1518, #1519, #1520, #1521, #1522, #1523, #1526, #1529, #1530, #1534, #1539, #1545, #1547, #1548, #1552, #1553, #1556, #1557, #1572, #1578, #1579, #1592, #1600, #1612, #1627, #1629, #1630, #1633, #1636, #1639, #1642, #1645, #1651, #1652, #1653, #1657, #1659, #1660, #1662, #1666, #1667, #1668, #1673, #1678, #1683, #1689, #1691, #1695, #1696, #1697, #1703, #1704, #1707, #1711, #1712, #1713, #1724, #1725, #1726, #1727, #1728, #1731, #1740, #1754, #1759, #1763, #1764, #1769, #1770, #1774, #1775, #1796, #1797, #1798, #1800, #1803, #1804, #1805, #1812, #1819, #1820, #1829, #1831, #1832, #1840 | condizione ridondante × 113; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1479 `PURPOSE <- (ERECTED<=0, MATERIAL<=4, RIVER<=6, TYPE<=4) [RHS<=0]` | #1445 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1538 `PURPOSE <- (ERECTED<=5, LOCATION<=5, MATERIAL<=4, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #1447, #1594, #1609, #1611, #1613, #1614, #1626 | condizione ridondante × 7 |
| RHS=PURPOSE, soglia 0 | #1448 `PURPOSE <- (ID<=1, LANES<=0.6, LENGTH<=60, LOCATION<=4) [RHS<=0]` | #1559, #1596, #1597, #1792, #1821 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 0 | #1751 `PURPOSE <- (LANES<=0.6, LENGTH<=20, LOCATION<=4, REL-L<=1) [RHS<=0]` | #1453, #1470, #1640, #1700, #1814 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1456 `PURPOSE <- (ERECTED<=0, LANES<=0.6, REL-L<=0, T-OR-D<=6) [RHS<=0]` | #1608, #1746, #1783 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #1471 `PURPOSE <- (ERECTED<=0, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #1472, #1473, #1475, #1478, #1485, #1551, #1638, #1644, #1655, #1676, #1718, #1719, #1730, #1794, #1795, #1817, #1828, #1830 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #1607 `PURPOSE <- (LANES<=0.6, LENGTH<=60, LOCATION<=0) [RHS<=0]` | #1527, #1680, #1749 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #1543 `PURPOSE <- (LANES<=0.6, LENGTH<=0, LOCATION<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #1544, #1669, #1810 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 0 | #1682 `PURPOSE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=0, RIVER<=6) [RHS<=0]` | #1815 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1690 `PURPOSE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, LOCATION<=4, REL-L<=1) [RHS<=0]` | #1799 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1837 `PURPOSE <- (LANES<=0.6, LENGTH<=60, LOCATION<=3, TYPE<=6) [RHS<=0]` | #1743 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1791 `PURPOSE <- (CLEAR-G<=6, ERECTED<=4, LOCATION<=0, T-OR-D<=6) [RHS<=0]` | #1822 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 50 | #1852 `LENGTH <- (CLEAR-G<=6, ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0, TYPE<=4) [RHS<=50]` | #1844, #1846, #1850, #1851 | condizione ridondante × 4 |
| RHS=LENGTH, soglia 20 | #1906 `LENGTH <- (CLEAR-G<=6, ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=20]` | #1858, #1859, #1860, #1861, #1868, #1869, #1872, #1874, #1875, #1878, #1879, #1880, #1881, #1882, #1885, #1886, #1887, #1888, #1889, #1893, #1894, #1895, #1896, #1897, #1898, #1899, #1900, #1901, #1902, #1903, #1907, #1908, #1911, #1912, #1914, #1918, #1919, #1920, #1921, #1922, #1923, #1924, #1925, #1926, #1927, #1928, #1929, #1930, #1931, #1933, #1935, #1936 | condizione ridondante × 52 |
| RHS=LENGTH, soglia 0 | #1979 `LENGTH <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LOCATION<=4, PURPOSE<=6) [RHS<=0]` | #1940, #1941, #1942, #1947, #1955, #1958, #1962, #1963, #1964, #1965, #1966, #1975, #1982, #1983, #1985, #1986, #1990, #1991, #1992, #1995, #1996, #1998, #2002, #2004, #2012, #2016, #2021, #2022, #2023 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 0 | #1954 `LENGTH <- (CLEAR-G<=6, ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0, T-OR-D<=6, TYPE<=4) [RHS<=0]` | #1952, #1960, #1961 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #2291 `LANES <- (CLEAR-G<=6, ERECTED<=6, LENGTH<=60, LOCATION<=6, MATERIAL<=2) [RHS<=0]` | #2040, #2367 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #2342 `LANES <- (CLEAR-G<=6, ERECTED<=1, REL-L<=0, RIVER<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #2200, #2336 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #2272 `LANES <- (CLEAR-G<=6, ERECTED<=3, LENGTH<=30, REL-L<=1) [RHS<=0]` | #2369 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2438 `CLEAR-G <- (ID<=1, LENGTH<=60, SPAN<=5, TYPE<=3) [RHS<=0]` | #2391, #2400, #2418, #2421, #2430, #2454, #2461, #2463, #2476, #2486, #2494, #2503, #2508, #2510, #2523, #2538, #2545, #2564, #2565, #2590, #2605, #2614, #2624, #2641, #2677, #2684, #2687, #2706, #2708, #2762, #2764, #2773, #2774, #2777, #2778, #2780, #2786, #2787, #2788, #2790, #2799, #2810, #2819, #2822, #2825 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=CLEAR-G, soglia 0 | #2392 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #2738 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2394 `CLEAR-G <- (LENGTH<=40, LOCATION<=6, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2414, #2419, #2427, #2432, #2439, #2469, #2482, #2543, #2561, #2591, #2595, #2611, #2663, #2666, #2675, #2682, #2743, #2791, #2807 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2401 `CLEAR-G <- (ID<=1, LENGTH<=40, RIVER<=6, SPAN<=5) [RHS<=0]` | #2420, #2425, #2433, #2445, #2456, #2462, #2465, #2477, #2483, #2485, #2491, #2495, #2506, #2509, #2517, #2524, #2529, #2537, #2539, #2548, #2558, #2580, #2581, #2602, #2613, #2623, #2639, #2673, #2683, #2686, #2695, #2707, #2728, #2744, #2753, #2758, #2759, #2830, #2833 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=CLEAR-G, soglia 0 | #2840 `CLEAR-G <- (ERECTED<=0, LENGTH<=30) [RHS<=0]` | #2404, #2415, #2416, #2417, #2428, #2513, #2522, #2698, #2703, #2720, #2808 | condizione ridondante × 11 |
| RHS=CLEAR-G, soglia 0 | #2781 `CLEAR-G <- (ERECTED<=6, LENGTH<=40, REL-L<=0) [RHS<=0]` | #2411, #2512 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2422 `CLEAR-G <- (LANES<=0.6, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #2497, #2526, #2586, #2619, #2685, #2712, #2771 | condizione ridondante × 7 |
| RHS=CLEAR-G, soglia 0 | #2453 `CLEAR-G <- (LENGTH<=20, PURPOSE<=6, REL-L<=0, RIVER<=6) [RHS<=0]` | #2429, #2504, #2546 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2451 `CLEAR-G <- (LENGTH<=10, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #2434, #2435, #2471, #2472, #2544, #2594, #2693, #2694, #2696, #2697 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #2443 `CLEAR-G <- (LANES<=0.6, LENGTH<=40, MATERIAL<=4, REL-L<=1, RIVER<=6) [RHS<=0]` | #2436, #2437, #2444, #2457, #2459, #2480, #2499, #2519, #2552, #2618, #2627, #2689, #2722, #2746, #2748, #2760, #2761, #2800 | a parità di distanza, si tiene la prima nell'ordine del file × 10; condizione ridondante × 8 |
| RHS=CLEAR-G, soglia 0 | #2505 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #2455, #2481, #2547, #2577, #2589, #2716, #2750, #2751, #2812 | condizione ridondante × 9 |
| RHS=CLEAR-G, soglia 0 | #2460 `CLEAR-G <- (LANES<=0.6, LENGTH<=40, MATERIAL<=4, T-OR-D<=6, TYPE<=6) [RHS<=0]` | #2498, #2514, #2551, #2597, #2688, #2729, #2767 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2837 `CLEAR-G <- (LANES<=0.6, LENGTH<=40, LOCATION<=4, TYPE<=4) [RHS<=0]` | #2500, #2520, #2550, #2596, #2681, #2711, #2723, #2747, #2752, #2754, #2792 | condizione ridondante × 11 |
| RHS=CLEAR-G, soglia 0 | #2540 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=6) [RHS<=0]` | #2541, #2576, #2704 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2821 `CLEAR-G <- (LENGTH<=60, REL-L<=1, SPAN<=3, TYPE<=3) [RHS<=0]` | #2588, #2793, #2809, #2813, #2823 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #2724 `CLEAR-G <- (LENGTH<=10, MATERIAL<=2, RIVER<=1) [RHS<=0]` | #2757 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2843 `T-OR-D <- (CLEAR-G<=6, ID<=1, LANES<=0.6, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #3038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3026 `T-OR-D <- (LANES<=0.6, LENGTH<=60, RIVER<=1, TYPE<=5) [RHS<=0]` | #2844, #2874, #2885, #2886, #2897, #2970, #2998, #2999, #3021, #3027, #3054, #3055, #3120, #3130, #3148, #3220, #3221 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #2854 `T-OR-D <- (LENGTH<=40, LOCATION<=6, TYPE<=4) [RHS<=0]` | #2845, #2918, #2984, #3072 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2846 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=6, SPAN<=5) [RHS<=0]` | #2974, #3149, #3218 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #2847 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=6) [RHS<=0]` | #3216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2849 `T-OR-D <- (CLEAR-G<=6, ERECTED<=4, LANES<=0.6, LOCATION<=4, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #2850, #2920, #2978 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #2853 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=6) [RHS<=0]` | #3208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2855 `T-OR-D <- (LENGTH<=0, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2985 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2856 `T-OR-D <- (LENGTH<=10, LOCATION<=5, TYPE<=5) [RHS<=0]` | #3040, #3155, #3194 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #2860 `T-OR-D <- (ID<=1, LANES<=0.6, LENGTH<=60, LOCATION<=6) [RHS<=0]` | #2857, #2943, #3074, #3158 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2923 `T-OR-D <- (ID<=1, LANES<=0.6, LENGTH<=50, REL-L<=1, TYPE<=5) [RHS<=0]` | #2858, #3068, #3157 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3063 `T-OR-D <- (LANES<=0.6, LENGTH<=20, LOCATION<=4, SPAN<=5) [RHS<=0]` | #2859, #3029, #3207 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #2864 `T-OR-D <- (ERECTED<=6, ID<=1, LOCATION<=3, REL-L<=1, SPAN<=5) [RHS<=0]` | #2887, #2890, #2894, #2921, #3123 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2908 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=6, SPAN<=6) [RHS<=0]` | #2866, #2867, #2868, #2880, #2882, #2948, #2950, #2951, #2952, #3001, #3002, #3003, #3103, #3104, #3107 | condizione ridondante × 15 |
| RHS=T-OR-D, soglia 0 | #2991 `T-OR-D <- (ID<=1, LANES<=0.6, LENGTH<=50, REL-L<=0) [RHS<=0]` | #2870, #3105 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2904 `T-OR-D <- (LENGTH<=10, MATERIAL<=4, PURPOSE<=6, RIVER<=1) [RHS<=0]` | #2872, #2940, #2980, #3020, #3113 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2916 `T-OR-D <- (ERECTED<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=0]` | #2875, #2917, #2919, #2932, #2933, #2971, #2975, #2977, #2987, #2988, #3086, #3152 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #2878 `T-OR-D <- (CLEAR-G<=6, LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=0]` | #3185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3139 `T-OR-D <- (LENGTH<=20, PURPOSE<=6, REL-L<=1, SPAN<=5) [RHS<=0]` | #2879, #3186 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3071 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=6, PURPOSE<=6) [RHS<=0]` | #2883, #2889, #2910, #2911, #3079, #3205 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2892 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #2884 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2924 `T-OR-D <- (ERECTED<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #2888, #2893, #2896, #2902, #2903, #2947, #2966, #2968, #3017, #3018, #3036, #3094, #3143, #3144, #3146, #3176, #3177 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #2891 `T-OR-D <- (CLEAR-G<=6, LENGTH<=40, LOCATION<=5, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #3129 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3041 `T-OR-D <- (ERECTED<=2, LOCATION<=4, REL-L<=1, TYPE<=5) [RHS<=0]` | #2895, #3069, #3225 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #3217 `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #2899, #2938, #2946, #3095, #3211 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #2954 `T-OR-D <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=6, TYPE<=4) [RHS<=0]` | #2905, #2973, #2982, #3191 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3030 `T-OR-D <- (CLEAR-G<=6, LENGTH<=10, PURPOSE<=6) [RHS<=0]` | #2906 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2907 `T-OR-D <- (CLEAR-G<=6, LENGTH<=30, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3117 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3033 `T-OR-D <- (CLEAR-G<=6, LENGTH<=40, LOCATION<=2, SPAN<=5) [RHS<=0]` | #2913, #2960, #3028, #3062 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2925 `T-OR-D <- (CLEAR-G<=6, ID<=1, LANES<=0.6, LENGTH<=40) [RHS<=0]` | #2944, #2992, #3039 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2986 `T-OR-D <- (ERECTED<=3, LOCATION<=4, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=0]` | #2934, #3023, #3024, #3025 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #3156 `T-OR-D <- (CLEAR-G<=6, ID<=1, LANES<=0.6, LENGTH<=60, REL-L<=1) [RHS<=0]` | #2935, #2936 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2939 `T-OR-D <- (LENGTH<=40, LOCATION<=0) [RHS<=0]` | #2959, #3060 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2995 `T-OR-D <- (LANES<=0.6, LENGTH<=60, LOCATION<=1) [RHS<=0]` | #2941, #3081, #3183 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #2949 `T-OR-D <- (ERECTED<=2, ID<=2, LOCATION<=4, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #3000, #3012 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2953 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=4, REL-L<=1, RIVER<=6, SPAN<=5) [RHS<=0]` | #3089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3197 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=4) [RHS<=0]` | #2955, #2994, #3154, #3213 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3065 `T-OR-D <- (LENGTH<=20, LOCATION<=4, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #2958, #2961, #3013, #3124 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #3214 `T-OR-D <- (CLEAR-G<=6, LENGTH<=10, TYPE<=5) [RHS<=0]` | #2963 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3201 `T-OR-D <- (ERECTED<=4, LOCATION<=4, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #2972 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3116 `T-OR-D <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=50, TYPE<=4) [RHS<=0]` | #2981, #3035, #3084, #3085, #3100, #3108, #3118, #3119, #3215 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=T-OR-D, soglia 0 | #2996 `T-OR-D <- (LANES<=0.6, LENGTH<=10, LOCATION<=4) [RHS<=0]` | #3022, #3184, #3200 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #3009 `T-OR-D <- (LENGTH<=10, LOCATION<=4, SPAN<=5) [RHS<=0]` | #3034 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3014 `T-OR-D <- (LANES<=0.6, LENGTH<=60, SPAN<=5, TYPE<=5) [RHS<=0]` | #3122, #3168 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3016 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=6, REL-L<=1) [RHS<=0]` | #3110 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3042 `T-OR-D <- (ERECTED<=2, LOCATION<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #3087, #3202, #3226 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #3043 `T-OR-D <- (ERECTED<=2, LOCATION<=3, REL-L<=6, TYPE<=5) [RHS<=0]` | #3125, #3142, #3169 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3209 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=4) [RHS<=0]` | #3045, #3164 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3050 `T-OR-D <- (CLEAR-G<=6, LENGTH<=30, SPAN<=5, TYPE<=5) [RHS<=0]` | #3204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3051 `T-OR-D <- (ERECTED<=0, ID<=1, LANES<=0.6, TYPE<=4) [RHS<=0]` | #3137, #3170 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3075 `T-OR-D <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=0]` | #3053, #3138, #3163, #3222 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3203 `T-OR-D <- (ERECTED<=4, LOCATION<=6, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #3057, #3059, #3131 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #3073 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=6, TYPE<=5) [RHS<=0]` | #3066, #3135 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3140 `T-OR-D <- (ERECTED<=3, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #3070, #3092 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3141 `T-OR-D <- (ERECTED<=3, LOCATION<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #3088, #3093, #3212 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #3106 `T-OR-D <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #3090 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3102 `T-OR-D <- (ERECTED<=1, LANES<=0.6, SPAN<=5, TYPE<=4) [RHS<=0]` | #3179 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3111 `T-OR-D <- (LANES<=0.6, LENGTH<=60, LOCATION<=4, REL-L<=1) [RHS<=0]` | #3147, #3162 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3199 `T-OR-D <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, LOCATION<=2) [RHS<=0]` | #3114 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3206 `T-OR-D <- (LENGTH<=40, LOCATION<=4, REL-L<=1, SPAN<=5) [RHS<=0]` | #3115 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3182 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=2, SPAN<=6) [RHS<=0]` | #3121, #3187 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3180 `T-OR-D <- (ERECTED<=1, ID<=1, LOCATION<=4, SPAN<=6) [RHS<=0]` | #3189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3181 `T-OR-D <- (ERECTED<=6, ID<=1, LOCATION<=2, SPAN<=5) [RHS<=0]` | #3188 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 5 | #3229 `MATERIAL <- (T-OR-D<=6) [RHS<=5]` | #3233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3278 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, SPAN<=5) [RHS<=3]` | #3263, #3279, #3330, #3352, #3354 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3264 `MATERIAL <- (ERECTED<=2, LOCATION<=1, REL-L<=0) [RHS<=3]` | #3286 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3296 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, REL-L<=0, SPAN<=5) [RHS<=3]` | #3285 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3369 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #3391, #3412, #3413, #3414, #3497, #3643, #3644 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #3389 `MATERIAL <- (ERECTED<=6, LOCATION<=0, REL-L<=0) [RHS<=0]` | #3472, #3612 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #3390 `MATERIAL <- (ERECTED<=1, LOCATION<=1, REL-L<=0) [RHS<=0]` | #3425, #3541, #3650 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #3669 `MATERIAL <- (CLEAR-G<=6, LENGTH<=20, TYPE<=5) [RHS<=0]` | #3392, #3621, #3641 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #3455 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #3423, #3639 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3562 `MATERIAL <- (ERECTED<=0, PURPOSE<=6, SPAN<=3) [RHS<=0]` | #3471, #3645 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3706 `SPAN <- (LENGTH<=60, LOCATION<=2, REL-L<=1) [RHS<=6]` | #3690, #3707 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3708 `SPAN <- (LENGTH<=40, LOCATION<=6, REL-L<=0) [RHS<=6]` | #3691 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3693 `SPAN <- (ID<=1, LENGTH<=50, PURPOSE<=6) [RHS<=6]` | #3698 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3694 `SPAN <- (ERECTED<=0, LANES<=0.6, LOCATION<=6) [RHS<=6]` | #3702, #3703, #3709, #3710, #3717, #3737, #3743, #3744, #3761, #3776, #3778, #3843 | condizione ridondante × 12 |
| RHS=SPAN, soglia 6 | #3704 `SPAN <- (CLEAR-G<=6, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #3715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3725 `SPAN <- (ERECTED<=3, LOCATION<=6, PURPOSE<=3, REL-L<=0, RIVER<=6) [RHS<=6]` | #3716, #3760 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3719 `SPAN <- (LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=6]` | #3829 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3751 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=6]` | #3723, #3765 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3728 `SPAN <- (ID<=1, LENGTH<=60, LOCATION<=6, PURPOSE<=6) [RHS<=6]` | #3805, #3828 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3845 `SPAN <- (LENGTH<=60, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #3729 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3844 `SPAN <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6) [RHS<=6]` | #3730 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3735 `SPAN <- (CLEAR-G<=6, LOCATION<=0, PURPOSE<=6, T-OR-D<=6, TYPE<=4) [RHS<=6]` | #3769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3736 `SPAN <- (CLEAR-G<=6, LOCATION<=0, PURPOSE<=5, T-OR-D<=6, TYPE<=6) [RHS<=6]` | #3768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3742 `SPAN <- (ID<=1, LENGTH<=60, RIVER<=6, T-OR-D<=6) [RHS<=6]` | #3784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3795 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #3746, #3752, #3759, #3783, #3788, #3810, #3812, #3813, #3818, #3819, #3821, #3822, #3823, #3824, #3832, #3833, #3840 | condizione ridondante × 17 |
| RHS=SPAN, soglia 6 | #3770 `SPAN <- (LENGTH<=60, LOCATION<=1) [RHS<=6]` | #3816, #3841 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #3918 `SPAN <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #3955, #4029 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #4026 `SPAN <- (ERECTED<=0, LOCATION<=1) [RHS<=0]` | #3943, #3950, #3997, #4005, #4028, #4038 | condizione ridondante × 6 |
| RHS=SPAN, soglia 0 | #4032 `SPAN <- (ID<=1, LANES<=0.6, LOCATION<=1, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #3948, #3973, #4053 | condizione ridondante × 3 |
| RHS=SPAN, soglia 0 | #4085 `SPAN <- (ERECTED<=3, LENGTH<=0) [RHS<=0]` | #3977 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4088 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #4142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4120 `REL-L <- (ERECTED<=6, LENGTH<=20, TYPE<=6) [RHS<=2]` | #4089, #4102, #4112, #4132, #4141, #4164, #4167, #4168, #4183, #4185 | condizione ridondante × 10 |
| RHS=REL-L, soglia 2 | #4091 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4104 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #4092, #4117, #4123, #4133, #4151, #4169, #4181, #4231 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4159 `REL-L <- (ERECTED<=6, ID<=1, RIVER<=6, SPAN<=6) [RHS<=2]` | #4093 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4145 `REL-L <- (ID<=1, LANES<=0.6, MATERIAL<=4, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4094 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4118 `REL-L <- (ERECTED<=3, LENGTH<=60, TYPE<=6) [RHS<=2]` | #4095, #4158, #4208 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4096 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=6, SPAN<=6) [RHS<=2]` | #4225 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4097 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6) [RHS<=2]` | #4109, #4111, #4121, #4140, #4144, #4155, #4194, #4207 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #4100 `REL-L <- (CLEAR-G<=6, LANES<=0.6, RIVER<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4125 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4105, #4135, #4179, #4211 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4107 `REL-L <- (ERECTED<=6, LENGTH<=60, RIVER<=6) [RHS<=2]` | #4119, #4127, #4175, #4218, #4232, #4237, #4238 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #4153 `REL-L <- (ID<=1, LANES<=0.6, LOCATION<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4113, #4178 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4114 `REL-L <- (LANES<=0.6, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #4129, #4165, #4180, #4206 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #4116 `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4124 `REL-L <- (ERECTED<=6, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4126 `REL-L <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4192 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4136 `REL-L <- (ERECTED<=6, MATERIAL<=4, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=2]` | #4137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4146 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #4148 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4233 `REL-L <- (ERECTED<=6, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4149, #4154, #4212 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #4157 `REL-L <- (LENGTH<=60, MATERIAL<=4, RIVER<=6, T-OR-D<=6) [RHS<=2]` | #4242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4241 `REL-L <- (ERECTED<=2, LENGTH<=60) [RHS<=2]` | #4161 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4230 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #4163 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4223 `REL-L <- (ERECTED<=6, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #4173, #4182, #4195, #4213 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #4177 `REL-L <- (CLEAR-G<=6, LENGTH<=60, RIVER<=6, T-OR-D<=6) [RHS<=2]` | #4197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4189 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=6) [RHS<=2]` | #4228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4193 `REL-L <- (LENGTH<=60, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #4216 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4201 `REL-L <- (ID<=1, LANES<=0.6, LOCATION<=3, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4196 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4200 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=6, T-OR-D<=6) [RHS<=2]` | #4214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4221 `REL-L <- (LANES<=0.6, LOCATION<=6, MATERIAL<=4, SPAN<=6, TYPE<=4) [RHS<=2]` | #4224 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4249 `REL-L <- (LENGTH<=20, LOCATION<=6, TYPE<=4) [RHS<=1]` | #4244, #4269, #4291, #4299, #4338, #4348, #4422, #4424, #4460, #4467 | condizione ridondante × 10 |
| RHS=REL-L, soglia 1 | #4287 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #4247, #4263, #4282, #4283, #4308, #4309, #4406, #4413, #4438 | condizione ridondante × 9 |
| RHS=REL-L, soglia 1 | #4312 `REL-L <- (ERECTED<=5, ID<=1, LANES<=0.6, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=1]` | #4248, #4314, #4334, #4371, #4465 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #4296 `REL-L <- (ERECTED<=6, ID<=1, LENGTH<=60, TYPE<=4) [RHS<=1]` | #4254, #4317, #4382, #4421, #4441, #4458, #4459 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #4310 `REL-L <- (CLEAR-G<=6, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #4261, #4274, #4303, #4318, #4395, #4419 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4264 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=3, T-OR-D<=6, TYPE<=4) [RHS<=1]` | #4266, #4341, #4342 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4265 `REL-L <- (ERECTED<=4, ID<=1, LOCATION<=4, T-OR-D<=6, TYPE<=5) [RHS<=1]` | #4324, #4326, #4339, #4355, #4363, #4375, #4377, #4420, #4443, #4447 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #4391 `REL-L <- (ERECTED<=5, ID<=1, PURPOSE<=6, RIVER<=6, SPAN<=6, TYPE<=5) [RHS<=1]` | #4276, #4280, #4333, #4404, #4417, #4418, #4428, #4430 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #4278 `REL-L <- (ERECTED<=3, ID<=1, RIVER<=6, SPAN<=6, TYPE<=5) [RHS<=1]` | #4343 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4288 `REL-L <- (ERECTED<=1, ID<=1, LANES<=0.6, RIVER<=6, SPAN<=6, T-OR-D<=6) [RHS<=1]` | #4319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4298 `REL-L <- (ERECTED<=2, ID<=1, LANES<=0.6, LOCATION<=5, SPAN<=6, T-OR-D<=6) [RHS<=1]` | #4470 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4473 `REL-L <- (LANES<=0.6, LENGTH<=20, LOCATION<=6, TYPE<=5) [RHS<=1]` | #4306, #4394, #4405, #4416 | condizione ridondante × 4 |
| RHS=REL-L, soglia 1 | #4322 `REL-L <- (LENGTH<=10, RIVER<=1, TYPE<=4) [RHS<=1]` | #4359, #4387, #4457 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #4444 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=1]` | #4325, #4340, #4356, #4364, #4376, #4403 | condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #4407 `REL-L <- (ERECTED<=1, ID<=1, LANES<=0.6, LOCATION<=4, SPAN<=6) [RHS<=1]` | #4374, #4378, #4442, #4445, #4446 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #4527 `REL-L <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #4478, #4496, #4497, #4529, #4541, #4545, #4547, #4548, #4552, #4554, #4557, #4564, #4567, #4568, #4578, #4585, #4599, #4600, #4614, #4619, #4622, #4641, #4656, #4665, #4666, #4684, #4687, #4688, #4689, #4691, #4693, #4703, #4714, #4722, #4726, #4729, #4731, #4734, #4735, #4736, #4740, #4741, #4744, #4748, #4752, #4755, #4772, #4780, #4781, #4783, #4787, #4788, #4794, #4800, #4809, #4812, #4818 | condizione ridondante × 51; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=REL-L, soglia 0 | #4526 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=1, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #4745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4843 `TYPE <- (LENGTH<=60, LOCATION<=1, REL-L<=0) [RHS<=6]` | #4821, #4823, #4861, #4866, #4876, #4881, #4883, #4901, #4908, #4909, #4913, #4915, #4919, #4921, #4935, #4949, #4959, #4963, #4970, #4977, #4993 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #4850 `TYPE <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, LOCATION<=4, T-OR-D<=6) [RHS<=6]` | #4825 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4929 `TYPE <- (ERECTED<=3, LANES<=0.6, LENGTH<=60, REL-L<=1) [RHS<=6]` | #4827, #4834, #4837, #4854, #4961, #4982 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4831 `TYPE <- (ERECTED<=0, LANES<=0.6, RIVER<=6, T-OR-D<=6) [RHS<=6]` | #4828, #4885 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #4829 `TYPE <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=4, PURPOSE<=6, T-OR-D<=6) [RHS<=6]` | #4890, #4923, #4924 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4832 `TYPE <- (ERECTED<=0, LANES<=0.6, LOCATION<=2) [RHS<=6]` | #4851, #4884 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4833 `TYPE <- (ERECTED<=6, LENGTH<=60, LOCATION<=6, T-OR-D<=6) [RHS<=6]` | #4895 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4839 `TYPE <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=3) [RHS<=6]` | #4849, #4871, #4875, #4920, #4978 | condizione ridondante × 5 |
| RHS=TYPE, soglia 6 | #4856 `TYPE <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=4) [RHS<=6]` | #4842, #4873, #4874, #4887, #4904, #4911, #4925, #4940, #4976, #4996 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 6 | #4852 `TYPE <- (ERECTED<=6, LOCATION<=0, REL-L<=0) [RHS<=6]` | #4922 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4855 `TYPE <- (ERECTED<=0, PURPOSE<=6, REL-L<=0, T-OR-D<=6) [RHS<=6]` | #4891, #4899 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=TYPE, soglia 6 | #4928 `TYPE <- (ERECTED<=0, REL-L<=0, SPAN<=5, T-OR-D<=6) [RHS<=6]` | #4859 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4860 `TYPE <- (ERECTED<=0, ID<=1, LENGTH<=60) [RHS<=6]` | #4880, #4892, #4944, #4945, #4951, #4972, #4986 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=TYPE, soglia 6 | #4865 `TYPE <- (ERECTED<=6, ID<=1, LENGTH<=60, REL-L<=1) [RHS<=6]` | #4898, #4955, #4984 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #4967 `TYPE <- (ERECTED<=0, ID<=2, LOCATION<=4, REL-L<=0) [RHS<=6]` | #4878 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #4962 `TYPE <- (ERECTED<=0, REL-L<=0, RIVER<=6) [RHS<=6]` | #4910, #4943 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #4932 `TYPE <- (ERECTED<=0, LANES<=0.6, REL-L<=0) [RHS<=6]` | #4912, #4958 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=TYPE, soglia 6 | #4969 `TYPE <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, PURPOSE<=6, RIVER<=6, T-OR-D<=6) [RHS<=6]` | #4974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #5003 `TYPE <- (ERECTED<=0, ID<=1, REL-L<=0, RIVER<=1) [RHS<=5]` | #5002, #5009, #5012, #5043 | condizione ridondante × 4 |
| RHS=TYPE, soglia 5 | #5015 `TYPE <- (ERECTED<=0, PURPOSE<=6, REL-L<=1, RIVER<=1) [RHS<=5]` | #5005, #5008, #5025, #5050 | condizione ridondante × 4 |
| RHS=TYPE, soglia 5 | #5011 `TYPE <- (CLEAR-G<=6, ERECTED<=3, LANES<=0.6, LENGTH<=60, REL-L<=1) [RHS<=5]` | #5033 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #5027 `TYPE <- (LENGTH<=60, LOCATION<=4, PURPOSE<=6, REL-L<=0, RIVER<=6) [RHS<=5]` | #5014, #5032, #5047, #5049 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 5 | #5021 `TYPE <- (ERECTED<=0, REL-L<=0, RIVER<=1, T-OR-D<=6) [RHS<=5]` | #5017, #5019, #5029, #5035, #5037, #5040, #5041, #5052 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=TYPE, soglia 0 | #5300 `TYPE <- (CLEAR-G<=6, ERECTED<=3, LENGTH<=60, REL-L<=1) [RHS<=0]` | #5060, #5106, #5140, #5233, #5257, #5304, #5369 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 0 | #5108 `TYPE <- (ERECTED<=0, ID<=1, LANES<=0.6, LOCATION<=4) [RHS<=0]` | #5062, #5064, #5067, #5068, #5083, #5110, #5111, #5112, #5152, #5184, #5215, #5218, #5252, #5285, #5289, #5305, #5307, #5311, #5313, #5314, #5324, #5345, #5356, #5375 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=TYPE, soglia 0 | #5087 `TYPE <- (ERECTED<=6, LENGTH<=60, LOCATION<=6, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #5172, #5173, #5214, #5238, #5380 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #5234 `TYPE <- (LENGTH<=60, LOCATION<=0, REL-L<=0) [RHS<=0]` | #5099, #5100, #5107, #5127, #5133, #5155, #5157, #5159, #5160, #5212, #5232, #5251, #5271, #5301, #5303, #5308, #5329, #5330, #5373 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #5151 `TYPE <- (ERECTED<=6, ID<=1, LOCATION<=0) [RHS<=0]` | #5185, #5344 | condizione ridondante × 2 |
| RHS=TYPE, soglia 0 | #5261 `TYPE <- (LENGTH<=60, LOCATION<=0, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #5162, #5225, #5237, #5294, #5302, #5312 | condizione ridondante × 6 |
| RHS=TYPE, soglia 0 | #5366 `TYPE <- (CLEAR-G<=6, ERECTED<=2, LENGTH<=60, T-OR-D<=6) [RHS<=0]` | #5258 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 3227 | `MATERIAL <- (LANES<=0.6) [RHS<=5]` | 171 |
| 3229 | `MATERIAL <- (T-OR-D<=6) [RHS<=5]` | 245 |

Copertura: Cov(A→B) = 88.59%, Cov(B→A) = 64.08%; il minimo è 64.08%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5381 a 3784 regole riduce il termine quadratico di circa **2.0 volte** ((5381/3784)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 3426 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_56_2/soglia_6/rfd_potate_bridges_56_2_soglia_6.csv`
