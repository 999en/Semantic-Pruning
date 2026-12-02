# Potatura semantica delle RFD — bridges_56_5, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_bridges.csv`
- Dataset: `bridges_56_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5381 |
| RFD dopo il pruning | 3862 |
| RFD rimosse | 1519 |
| Riduzione | 28.2% |
| Gruppi (RHS, soglia RHS) | 38 |
| Cluster totali | 3862 |
| Cluster con più di una RFD | 329 |
| Cluster da una sola RFD | 3533 |
| RFD con donor set vuoto (non fuse) | 3347 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.94x |

## Lettura del risultato

La riduzione è 28.2% (1519 regole su 5381). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 329 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=MATERIAL, soglia RHS=0. Cluster di 5 regole; rappresentante scelta: #3605 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, TYPE<=5) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3605 | `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, TYPE<=5) [RHS<=0]` | 4 | 15 | 0.2500 | 0.0000 | **rappresentante** |
| 3680 | `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, PURPOSE<=6, TYPE<=5) [RHS<=0]` | 5 | 15 | 0.2500 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #3680 ha 5 attributi LHS contro 4 di #3605, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=REL-L, soglia RHS=1. Cluster di 6 regole; rappresentante scelta: #4249 `REL-L <- (LENGTH<=20, LOCATION<=6, TYPE<=4) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4249 | `REL-L <- (LENGTH<=20, LOCATION<=6, TYPE<=4) [RHS<=1]` | 3 | 6 | 0.1667 | 0.0000 | **rappresentante** |
| 4323 | `REL-L <- (LENGTH<=0, RIVER<=6, TYPE<=4) [RHS<=1]` | 3 | 5 | 0.6667 | 0.1667 | sbilanciata (somma distanze 0.6667 contro 0.1667) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #4249 ha la somma di distanze minima (0.1667). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #4323 (0.6667). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 6 | #928 `LOCATION <- (CLEAR-G<=6, ERECTED<=1, ID<=1, LENGTH<=60) [RHS<=6]` | #744, #764, #872, #926 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 6 | #818 `LOCATION <- (ERECTED<=1, ID<=1, LANES<=0.6, MATERIAL<=4, RIVER<=1, TYPE<=4) [RHS<=6]` | #745, #746, #812, #813, #814, #836, #840, #841, #873, #894, #895, #901, #911, #912, #913, #929, #930, #931, #935 | condizione ridondante × 19 |
| RHS=LOCATION, soglia 6 | #802 `LOCATION <- (ERECTED<=3, LENGTH<=40, REL-L<=0, RIVER<=6) [RHS<=6]` | #749, #782, #783, #784, #785, #786, #789, #790, #796, #797, #799, #808, #819, #820, #821, #827, #831, #838, #853, #863, #864, #865, #868, #871, #881, #882, #883, #888, #905, #906, #918, #922, #923, #927, #933 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 6 | #902 `LOCATION <- (ERECTED<=2, LENGTH<=40, REL-L<=0) [RHS<=6]` | #750, #759, #787, #793, #801, #809, #810, #823, #832, #833, #844, #848, #854, #855, #876, #884, #885, #903, #914, #917, #925, #932 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #753 `LOCATION <- (CLEAR-G<=6, ERECTED<=0, LENGTH<=60, RIVER<=6) [RHS<=6]` | #781, #828, #880, #907 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #754 `LOCATION <- (ERECTED<=5, LENGTH<=30, RIVER<=1) [RHS<=6]` | #755, #869, #870 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #817 `LOCATION <- (ERECTED<=6, ID<=1, LENGTH<=30, RIVER<=6) [RHS<=6]` | #757, #835, #898 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #761 `LOCATION <- (CLEAR-G<=6, ERECTED<=6, ID<=1, LANES<=0.6, LENGTH<=60, RIVER<=6) [RHS<=6]` | #758, #788 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 6 | #765 `LOCATION <- (LENGTH<=20, REL-L<=1, RIVER<=6, SPAN<=5, T-OR-D<=6, TYPE<=4) [RHS<=6]` | #822, #826 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 6 | #766 `LOCATION <- (CLEAR-G<=6, ERECTED<=3, LANES<=0.6, LENGTH<=60, RIVER<=6) [RHS<=6]` | #875 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #879 `LOCATION <- (CLEAR-G<=6, ERECTED<=2, LENGTH<=60, REL-L<=0) [RHS<=6]` | #768, #800, #829, #830, #852, #878, #896 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 6 | #806 `LOCATION <- (CLEAR-G<=6, ERECTED<=1, LENGTH<=30) [RHS<=6]` | #794, #795, #803, #904, #934 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #834 `LOCATION <- (LENGTH<=20, PURPOSE<=6, REL-L<=6, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=6]` | #811, #847 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 6 | #837 `LOCATION <- (ERECTED<=1, LENGTH<=30, TYPE<=6) [RHS<=6]` | #858, #859, #890, #919, #920 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 6 | #845 `LOCATION <- (ID<=1, LENGTH<=40, PURPOSE<=6, RIVER<=6, SPAN<=5, TYPE<=6) [RHS<=6]` | #924 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 5 | #936 `LOCATION <- (ERECTED<=0, REL-L<=0, RIVER<=1, SPAN<=5) [RHS<=5]` | #939, #941, #950, #952, #969, #982, #984, #988, #990, #1003, #1005, #1008, #1010, #1036, #1040, #1042, #1060 | condizione ridondante × 17 |
| RHS=LOCATION, soglia 5 | #951 `LOCATION <- (LANES<=0.6, LENGTH<=10, RIVER<=6) [RHS<=5]` | #937, #946, #948, #971, #976, #993, #1006, #1030, #1048, #1053, #1073 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 5 | #954 `LOCATION <- (LENGTH<=30, PURPOSE<=6, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=5]` | #938, #940, #972, #981, #987, #991, #1024, #1025, #1027, #1038, #1063, #1067, #1069, #1071 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #958 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=5]` | #944, #957, #995, #1018, #1054, #1055, #1056 | condizione ridondante × 7 |
| RHS=LOCATION, soglia 5 | #974 `LOCATION <- (ERECTED<=0, ID<=1, LANES<=0.6, RIVER<=1) [RHS<=5]` | #953, #955, #979, #983, #986, #996, #997, #1004, #1007, #1009, #1011, #1037, #1039, #1041, #1045, #1065 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #1026 `LOCATION <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, SPAN<=5, TYPE<=3) [RHS<=5]` | #961, #975, #1035, #1074, #1075, #1076 | condizione ridondante × 6 |
| RHS=LOCATION, soglia 5 | #962 `LOCATION <- (LENGTH<=10, RIVER<=6, SPAN<=5, T-OR-D<=6, TYPE<=6) [RHS<=5]` | #1019, #1021 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 5 | #1064 `LOCATION <- (LENGTH<=20, PURPOSE<=6, RIVER<=6, SPAN<=5, T-OR-D<=6, TYPE<=6) [RHS<=5]` | #1001, #1070 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 4 | #1086 `LOCATION <- (CLEAR-G<=6, ID<=1, LANES<=0.6, LENGTH<=60, PURPOSE<=6, RIVER<=6, SPAN<=5) [RHS<=4]` | #1091, #1117 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 4 | #1090 `LOCATION <- (ERECTED<=6, LENGTH<=20, RIVER<=6) [RHS<=4]` | #1087, #1106, #1107, #1111, #1116 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 4 | #1088 `LOCATION <- (CLEAR-G<=6, ERECTED<=5, LANES<=0.6, LENGTH<=60, PURPOSE<=6, TYPE<=6) [RHS<=4]` | #1128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #1092 `LOCATION <- (ERECTED<=6, LENGTH<=60, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=4]` | #1112 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 4 | #1103 `LOCATION <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6, TYPE<=4) [RHS<=4]` | #1093, #1100, #1102, #1104, #1110, #1114, #1115, #1124, #1127, #1132 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #1095 `LOCATION <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6, RIVER<=1) [RHS<=4]` | #1099, #1123, #1126, #1131 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 4 | #1101 `LOCATION <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6, SPAN<=5, TYPE<=6) [RHS<=4]` | #1113, #1129, #1134 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 3 | #1156 `LOCATION <- (ERECTED<=3, LENGTH<=30, PURPOSE<=6, RIVER<=6) [RHS<=3]` | #1139, #1162, #1173, #1196 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 3 | #1218 `LOCATION <- (ERECTED<=0, LENGTH<=30) [RHS<=3]` | #1141, #1150, #1151, #1176, #1205 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 3 | #1148 `LOCATION <- (ERECTED<=3, LENGTH<=20, RIVER<=6) [RHS<=3]` | #1143, #1145, #1165, #1170, #1177, #1206, #1208, #1210, #1212 | condizione ridondante × 9 |
| RHS=LOCATION, soglia 3 | #1146 `LOCATION <- (CLEAR-G<=6, ERECTED<=3, LENGTH<=30, PURPOSE<=6, T-OR-D<=6) [RHS<=3]` | #1167, #1178, #1216 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 3 | #1154 `LOCATION <- (LENGTH<=0, RIVER<=6, SPAN<=5, TYPE<=4) [RHS<=3]` | #1147, #1166, #1180, #1187 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 3 | #1186 `LOCATION <- (CLEAR-G<=6, ERECTED<=6, ID<=1, LANES<=0.6, LENGTH<=60, PURPOSE<=6) [RHS<=3]` | #1198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #1248 `LOCATION <- (ERECTED<=3, LENGTH<=30, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #1226, #1231, #1233, #1235, #1249, #1250, #1251, #1255, #1256, #1266, #1267, #1296, #1307, #1309 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 2 | #1303 `LOCATION <- (CLEAR-G<=6, ERECTED<=3, LENGTH<=60, PURPOSE<=6, REL-L<=1) [RHS<=2]` | #1280, #1304 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 1 | #1318 `LOCATION <- (ERECTED<=0, LENGTH<=30, T-OR-D<=6) [RHS<=1]` | #1310, #1311, #1312, #1315, #1316, #1317, #1322, #1323, #1324, #1325, #1326, #1327, #1328, #1330, #1332, #1334, #1335, #1336, #1337, #1338, #1339, #1340, #1343, #1344, #1345, #1347, #1349, #1351, #1352 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=LOCATION, soglia 1 | #1314 `LOCATION <- (CLEAR-G<=6, ERECTED<=0, LENGTH<=60, TYPE<=6) [RHS<=1]` | #1313, #1319, #1342, #1346, #1348 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 0 | #1362 `LOCATION <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LENGTH<=60) [RHS<=0]` | #1359 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #1393 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, T-OR-D<=6, TYPE<=6) [RHS<=6]` | #1383, #1384, #1388, #1389, #1390 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 6 | #1394 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=2, MATERIAL<=4, TYPE<=6) [RHS<=6]` | #1395, #1397, #1401, #1402, #1403, #1409 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 4 | #1413 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #1415, #1420, #1424, #1427, #1428, #1433 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #1414 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #1417, #1421, #1425, #1431, #1441 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #1422 `PURPOSE <- (ERECTED<=1, ID<=1, LOCATION<=4, MATERIAL<=4, TYPE<=6) [RHS<=4]` | #1435, #1438 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #1423 `PURPOSE <- (ERECTED<=2, ID<=1, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #1430, #1437, #1439 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1460 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=6, TYPE<=5) [RHS<=0]` | #1445, #1479, #1595 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1472 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #1446, #1449, #1452, #1475, #1486, #1497, #1504, #1512, #1514, #1539, #1578, #1592, #1594, #1609, #1611, #1612, #1613, #1614, #1627, #1636, #1655, #1657, #1662, #1668, #1672, #1673, #1704, #1711, #1712, #1718, #1719, #1731, #1774, #1776, #1819, #1828, #1839 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #1637 `PURPOSE <- (ERECTED<=1, LOCATION<=4, REL-L<=0, T-OR-D<=6, TYPE<=4) [RHS<=0]` | #1447, #1451, #1492, #1503, #1510, #1516, #1538, #1572, #1626, #1689, #1703, #1716, #1733, #1760 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #1457 `PURPOSE <- (ERECTED<=6, LENGTH<=20, MATERIAL<=2, REL-L<=0) [RHS<=0]` | #1453, #1507, #1508, #1532, #1535, #1536, #1563, #1570, #1582, #1584, #1587, #1599, #1602, #1617, #1618, #1619, #1620, #1649, #1694, #1700, #1714, #1715, #1722, #1723, #1729, #1745, #1751, #1755, #1762, #1766, #1767, #1768, #1771, #1773, #1807, #1808, #1812, #1814, #1827, #1838 | a parità di distanza, si tiene la prima nell'ordine del file × 21; condizione ridondante × 19 |
| RHS=PURPOSE, soglia 0 | #1481 `PURPOSE <- (ERECTED<=2, ID<=1, LANES<=0.6, LOCATION<=4, MATERIAL<=2) [RHS<=0]` | #1454, #1455, #1483, #1493, #1518, #1519, #1520, #1521, #1522, #1523, #1556, #1557, #1600, #1642, #1651, #1652, #1653, #1666, #1667, #1724, #1725, #1726, #1727, #1728, #1740, #1754, #1796, #1798, #1803, #1804, #1805 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #1456 `PURPOSE <- (ERECTED<=0, LANES<=0.6, REL-L<=0, T-OR-D<=6) [RHS<=0]` | #1466, #1480, #1608, #1638, #1665, #1783 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #1461 `PURPOSE <- (LANES<=0.6, LOCATION<=0, REL-L<=0) [RHS<=0]` | #1664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1474 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #1477, #1494, #1499, #1509, #1513, #1534, #1545, #1579, #1580, #1697, #1707, #1759, #1775, #1818, #1820, #1829, #1840 | condizione ridondante × 17 |
| RHS=PURPOSE, soglia 0 | #1482 `PURPOSE <- (ERECTED<=1, ID<=1, LANES<=0.6, LOCATION<=4, MATERIAL<=4) [RHS<=0]` | #1476, #1644, #1645, #1795 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #1601 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=6, T-OR-D<=6) [RHS<=0]` | #1487 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1527 `PURPOSE <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, REL-L<=6) [RHS<=0]` | #1680, #1687 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #1558 `PURPOSE <- (LANES<=0.6, LOCATION<=0, T-OR-D<=6, TYPE<=6) [RHS<=0]` | #1598, #1811 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #1581 `PURPOSE <- (LANES<=0.6, LENGTH<=60, LOCATION<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #1583, #1606, #1621, #1663, #1690, #1743, #1788, #1836 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #1678 `PURPOSE <- (ID<=1, LANES<=0.6, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #1639, #1679, #1764 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=PURPOSE, soglia 0 | #1659 `PURPOSE <- (ID<=1, LANES<=0.6, LOCATION<=2, MATERIAL<=2, SPAN<=6, T-OR-D<=6) [RHS<=0]` | #1660, #1797 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #1661 `PURPOSE <- (ID<=1, LANES<=0.6, LOCATION<=1, MATERIAL<=4, SPAN<=5, T-OR-D<=6) [RHS<=0]` | #1831 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #2132 `LANES <- (CLEAR-G<=6, ERECTED<=0, ID<=1, LOCATION<=6, TYPE<=6) [RHS<=0]` | #2031, #2032, #2100, #2355 | condizione ridondante × 4 |
| RHS=LANES, soglia 0 | #2066 `LANES <- (CLEAR-G<=6, ERECTED<=6, LENGTH<=60, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=0]` | #2131 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2393 `CLEAR-G <- (LENGTH<=60, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2674 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2394 `CLEAR-G <- (LENGTH<=40, LOCATION<=6, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #2414, #2437, #2453, #2553, #2577, #2675, #2711, #2713, #2726, #2730, #2744, #2791, #2800 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #2395 `CLEAR-G <- (LENGTH<=10, LOCATION<=6, MATERIAL<=4, TYPE<=6) [RHS<=0]` | #2418, #2419, #2439, #2471, #2481, #2613, #2676, #2763 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #2631 `CLEAR-G <- (LENGTH<=10, LOCATION<=6, MATERIAL<=2) [RHS<=0]` | #2396, #2427, #2434, #2435, #2451, #2472, #2561, #2568, #2594, #2597, #2611, #2614, #2666, #2682, #2693, #2694, #2696, #2697, #2712, #2724, #2729, #2743, #2757, #2796, #2807 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2406 `CLEAR-G <- (LENGTH<=40, LOCATION<=2, TYPE<=4) [RHS<=0]` | #2397, #2420, #2425, #2491, #2494, #2495, #2508, #2523, #2569, #2605, #2609, #2630, #2640, #2753, #2809, #2810 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2517 `CLEAR-G <- (ID<=1, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #2399, #2400, #2433, #2445, #2476, #2477, #2479, #2486, #2502, #2507, #2524, #2533, #2534, #2537, #2548, #2602, #2612, #2623, #2624, #2633, #2641, #2673, #2695, #2728, #2758, #2759, #2799, #2816, #2830 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #2449 `CLEAR-G <- (ERECTED<=3, ID<=1, LANES<=0.6, LOCATION<=1) [RHS<=0]` | #2403, #2412, #2496, #2575, #2638, #2735 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2415 `CLEAR-G <- (ERECTED<=5, LENGTH<=60, RIVER<=1) [RHS<=0]` | #2416, #2417, #2428, #2464, #2468, #2512, #2530, #2566, #2573, #2574, #2592, #2621, #2622, #2661, #2662, #2698, #2699, #2700, #2701, #2741, #2781, #2782, #2829 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=CLEAR-G, soglia 0 | #2422 `CLEAR-G <- (LANES<=0.6, LENGTH<=40, MATERIAL<=4, REL-L<=1) [RHS<=0]` | #2432, #2443, #2444, #2454, #2455, #2469, #2498, #2499, #2500, #2503, #2505, #2506, #2526, #2543, #2547, #2554, #2555, #2564, #2565, #2586, #2591, #2618, #2663, #2689, #2708, #2732, #2734, #2751, #2764, #2812 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #2563 `CLEAR-G <- (LENGTH<=60, MATERIAL<=2, RIVER<=1, SPAN<=5) [RHS<=0]` | #2430 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2485 `CLEAR-G <- (LENGTH<=60, LOCATION<=6, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #2446, #2457, #2482, #2504, #2514, #2516, #2521, #2546, #2551, #2625, #2626, #2634, #2723, #2746, #2748, #2752, #2755, #2769, #2770, #2771 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #2632 `CLEAR-G <- (LENGTH<=10, LOCATION<=3, MATERIAL<=4) [RHS<=0]` | #2452, #2560, #2570, #2665, #2725, #2731 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2459 `CLEAR-G <- (LANES<=0.6, LENGTH<=60, MATERIAL<=4, T-OR-D<=6, TYPE<=5) [RHS<=0]` | #2497, #2550, #2627, #2754 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #2460 `CLEAR-G <- (LANES<=0.6, LENGTH<=40, MATERIAL<=4, T-OR-D<=6, TYPE<=6) [RHS<=0]` | #2685, #2760, #2761 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2470 `CLEAR-G <- (LENGTH<=0, MATERIAL<=4, RIVER<=6, TYPE<=6) [RHS<=0]` | #2480 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2705 `CLEAR-G <- (ERECTED<=6, LANES<=0.6, LOCATION<=1, T-OR-D<=6) [RHS<=0]` | #2501, #2532, #2604 | condizione ridondante × 3 |
| RHS=CLEAR-G, soglia 0 | #2511 `CLEAR-G <- (ID<=2, LENGTH<=20, MATERIAL<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #2579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2601 `CLEAR-G <- (LENGTH<=20, LOCATION<=3, REL-L<=0) [RHS<=0]` | #2519, #2520, #2557, #2607 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #2535 `CLEAR-G <- (LANES<=0.6, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #2549, #2805 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #2540 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, PURPOSE<=6, RIVER<=1, T-OR-D<=6) [RHS<=0]` | #2541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2762 `CLEAR-G <- (LENGTH<=60, REL-L<=0, RIVER<=6, TYPE<=4) [RHS<=0]` | #2576, #2590, #2595, #2619, #2688, #2704, #2716, #2733, #2750, #2767, #2813 | condizione ridondante × 11 |
| RHS=CLEAR-G, soglia 0 | #2588 `CLEAR-G <- (LENGTH<=60, MATERIAL<=4, REL-L<=0, RIVER<=1, TYPE<=6) [RHS<=0]` | #2589, #2706, #2707 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #2639 `CLEAR-G <- (LENGTH<=60, LOCATION<=6, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #2790 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #2642 `CLEAR-G <- (ERECTED<=6, LANES<=0.6, LOCATION<=1, TYPE<=5) [RHS<=0]` | #2745 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2671 `CLEAR-G <- (LANES<=0.6, LOCATION<=1, REL-L<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #2672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2709 `CLEAR-G <- (LANES<=0.6, LOCATION<=1, PURPOSE<=6, REL-L<=6, TYPE<=3) [RHS<=0]` | #2797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #2835 `CLEAR-G <- (LANES<=0.6, LENGTH<=10, LOCATION<=4, TYPE<=6) [RHS<=0]` | #2722, #2747, #2836, #2837 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2993 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #2843, #2857, #2858, #2935, #2936, #3038, #3074, #3157, #3158, #3210 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3166 `T-OR-D <- (ERECTED<=6, LENGTH<=60, REL-L<=0) [RHS<=0]` | #2845, #2854, #2878, #2915, #2962, #2997, #3040, #3109, #3203, #3220 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=T-OR-D, soglia 0 | #2846 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=6, SPAN<=5) [RHS<=0]` | #2860, #2917, #2943, #2974, #3016, #3042, #3045, #3149, #3164, #3218 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2847 `T-OR-D <- (LENGTH<=0, PURPOSE<=6, RIVER<=6) [RHS<=0]` | #3216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2851 `T-OR-D <- (ERECTED<=6, LENGTH<=20, SPAN<=5) [RHS<=0]` | #3047, #3049, #3096, #3190 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2853 `T-OR-D <- (ID<=1, LENGTH<=10, RIVER<=6) [RHS<=0]` | #2898, #2989, #3153, #3208 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2855 `T-OR-D <- (LENGTH<=0, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2985 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2856 `T-OR-D <- (LENGTH<=10, LOCATION<=5, TYPE<=5) [RHS<=0]` | #2904, #2980, #3020, #3194 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #2859 `T-OR-D <- (LANES<=0.6, LENGTH<=20, PURPOSE<=6, RIVER<=6, SPAN<=5) [RHS<=0]` | #3028, #3029 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2908 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=6, SPAN<=6) [RHS<=0]` | #2861, #2873, #2888, #2890, #2895, #2919, #2976, #3003, #3043, #3058, #3131, #3140, #3150, #3152 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2926 `T-OR-D <- (ERECTED<=6, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=0]` | #2862, #2928, #2929, #3112, #3192 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #2863 `T-OR-D <- (ERECTED<=6, LENGTH<=20, RIVER<=6) [RHS<=0]` | #2914, #2927, #3007, #3133, #3134, #3201, #3204 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2870 `T-OR-D <- (ID<=1, LANES<=0.6, PURPOSE<=6, REL-L<=1, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=0]` | #3105 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2872 `T-OR-D <- (ID<=2, LENGTH<=20, MATERIAL<=4, RIVER<=6, TYPE<=5) [RHS<=0]` | #2961, #3013, #3114, #3207 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3026 `T-OR-D <- (LANES<=0.6, LENGTH<=60, RIVER<=1, TYPE<=5) [RHS<=0]` | #2874, #3027 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2877 `T-OR-D <- (ERECTED<=6, ID<=1, LANES<=0.6, LENGTH<=60) [RHS<=0]` | #2922, #3004, #3005, #3196 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2879 `T-OR-D <- (ID<=2, LENGTH<=30, SPAN<=5, TYPE<=4) [RHS<=0]` | #2958 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3142 `T-OR-D <- (ERECTED<=2, LOCATION<=3, SPAN<=6, TYPE<=5) [RHS<=0]` | #2882, #2893, #2896, #2948, #3121, #3132, #3151 | condizione ridondante × 7 |
| RHS=T-OR-D, soglia 0 | #3056 `T-OR-D <- (ERECTED<=5, ID<=1, LENGTH<=60, REL-L<=1) [RHS<=0]` | #2883, #2923, #3205 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3073 `T-OR-D <- (ID<=1, LENGTH<=40, RIVER<=6, TYPE<=5) [RHS<=0]` | #2889, #2956, #3070, #3079, #3171, #3202 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2891 `T-OR-D <- (CLEAR-G<=6, LENGTH<=40, LOCATION<=5, PURPOSE<=6, TYPE<=6) [RHS<=0]` | #3090 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2892 `T-OR-D <- (ID<=1, LENGTH<=0) [RHS<=0]` | #3015 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2906 `T-OR-D <- (CLEAR-G<=6, LENGTH<=20, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #2981, #3084, #3085, #3139, #3168 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2907 `T-OR-D <- (CLEAR-G<=6, LENGTH<=30, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3124, #3186 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2910 `T-OR-D <- (ID<=1, LANES<=0.6, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #2953, #3089 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2996 `T-OR-D <- (LANES<=0.6, LENGTH<=10, LOCATION<=4) [RHS<=0]` | #2913, #3009, #3062 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2916 `T-OR-D <- (ERECTED<=4, REL-L<=0, RIVER<=1, SPAN<=5, TYPE<=4) [RHS<=0]` | #2971, #3086 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2984 `T-OR-D <- (LENGTH<=40, RIVER<=1, TYPE<=4) [RHS<=0]` | #2918, #3021, #3072, #3155, #3222 | condizione ridondante × 5 |
| RHS=T-OR-D, soglia 0 | #2925 `T-OR-D <- (CLEAR-G<=6, ID<=1, LANES<=0.6, LENGTH<=40) [RHS<=0]` | #2973, #3110 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2938 `T-OR-D <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6, REL-L<=1) [RHS<=0]` | #2945, #2960, #3064 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2939 `T-OR-D <- (LENGTH<=40, LOCATION<=0) [RHS<=0]` | #2941, #2995 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #2940 `T-OR-D <- (LANES<=0.6, LENGTH<=10, LOCATION<=6, PURPOSE<=6) [RHS<=0]` | #3022, #3113 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2979 `T-OR-D <- (ERECTED<=5, LENGTH<=60, REL-L<=1, RIVER<=6) [RHS<=0]` | #2942, #3174 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3209 `T-OR-D <- (ID<=1, LENGTH<=40, LOCATION<=4) [RHS<=0]` | #2944, #3071, #3135 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #3217 `T-OR-D <- (LENGTH<=10, LOCATION<=5, PURPOSE<=6) [RHS<=0]` | #2946, #3095, #3211 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #2947 `T-OR-D <- (ERECTED<=0, ID<=1, SPAN<=6, TYPE<=4) [RHS<=0]` | #3051 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3214 `T-OR-D <- (CLEAR-G<=6, LENGTH<=10, TYPE<=5) [RHS<=0]` | #2955, #2994, #3030, #3117, #3154, #3213 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=T-OR-D, soglia 0 | #2990 `T-OR-D <- (ERECTED<=6, ID<=1, LENGTH<=60, SPAN<=5) [RHS<=0]` | #2957, #3178 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3197 `T-OR-D <- (LENGTH<=30, REL-L<=1, TYPE<=4) [RHS<=0]` | #2963 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #2964 `T-OR-D <- (ERECTED<=2, ID<=1, LANES<=0.6, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=0]` | #3044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #2970 `T-OR-D <- (LANES<=0.6, LENGTH<=60, LOCATION<=6, REL-L<=1, TYPE<=5) [RHS<=0]` | #3120 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3165 `T-OR-D <- (ERECTED<=6, LENGTH<=50, REL-L<=1) [RHS<=0]` | #2983, #3006, #3167 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3046 `T-OR-D <- (ERECTED<=1, LENGTH<=60, TYPE<=6) [RHS<=0]` | #2991, #3226 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #3052 `T-OR-D <- (ERECTED<=1, ID<=1, LENGTH<=60) [RHS<=0]` | #2992 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3077 `T-OR-D <- (ERECTED<=5, ID<=1, LENGTH<=60, LOCATION<=6) [RHS<=0]` | #3032, #3078, #3170, #3172 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3034 `T-OR-D <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=4, SPAN<=5) [RHS<=0]` | #3063, #3200 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #3116 `T-OR-D <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=50, TYPE<=4) [RHS<=0]` | #3035 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3126 `T-OR-D <- (ERECTED<=6, LENGTH<=60, RIVER<=6, TYPE<=5) [RHS<=0]` | #3037, #3127, #3128 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3048 `T-OR-D <- (ERECTED<=3, LENGTH<=60, TYPE<=5) [RHS<=0]` | #3156 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3075 `T-OR-D <- (LENGTH<=40, PURPOSE<=6, RIVER<=1, TYPE<=4) [RHS<=0]` | #3054, #3055, #3162, #3163, #3221 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3060 `T-OR-D <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, SPAN<=6) [RHS<=0]` | #3081, #3193 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #3065 `T-OR-D <- (LENGTH<=20, LOCATION<=4, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #3184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3082 `T-OR-D <- (ERECTED<=6, LANES<=0.6, LENGTH<=60, TYPE<=4) [RHS<=0]` | #3083 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #3141 `T-OR-D <- (ERECTED<=3, LOCATION<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #3087, #3088, #3093, #3212 | condizione ridondante × 4 |
| RHS=T-OR-D, soglia 0 | #3119 `T-OR-D <- (LANES<=0.6, LENGTH<=50, REL-L<=1, TYPE<=5) [RHS<=0]` | #3108 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #3115 `T-OR-D <- (CLEAR-G<=6, LENGTH<=40, LOCATION<=4, SPAN<=5, TYPE<=6) [RHS<=0]` | #3173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3245 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60) [RHS<=3]` | #3274 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3246 `MATERIAL <- (ID<=1, LENGTH<=60, LOCATION<=6, REL-L<=0) [RHS<=3]` | #3308, #3314, #3358 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3356 `MATERIAL <- (ID<=1, LENGTH<=20, LOCATION<=1) [RHS<=3]` | #3247 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3275 `MATERIAL <- (LANES<=0.6, LOCATION<=2, PURPOSE<=6, REL-L<=0, RIVER<=6, SPAN<=3) [RHS<=3]` | #3249, #3295 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3250 `MATERIAL <- (ID<=1, LANES<=0.6, LENGTH<=60, RIVER<=6, SPAN<=5) [RHS<=3]` | #3289, #3315, #3318 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3301 `MATERIAL <- (LENGTH<=0, LOCATION<=0) [RHS<=3]` | #3251, #3270 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3252 `MATERIAL <- (CLEAR-G<=6, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #3348 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3255 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, SPAN<=3) [RHS<=3]` | #3287 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3259 `MATERIAL <- (LENGTH<=20, LOCATION<=6, REL-L<=0) [RHS<=3]` | #3279 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3260 `MATERIAL <- (LENGTH<=0, RIVER<=6, SPAN<=3, TYPE<=6) [RHS<=3]` | #3262, #3294, #3310, #3337, #3351 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #3309 `MATERIAL <- (LENGTH<=10, LOCATION<=5, SPAN<=3, TYPE<=6) [RHS<=3]` | #3261, #3302, #3311, #3328, #3330 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3263 `MATERIAL <- (LENGTH<=20, RIVER<=6, SPAN<=3, T-OR-D<=6, TYPE<=6) [RHS<=3]` | #3335 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3265 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=6) [RHS<=3]` | #3297 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3350 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=40, REL-L<=0) [RHS<=3]` | #3266 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3364 `MATERIAL <- (LANES<=0.6, LENGTH<=20, LOCATION<=4, TYPE<=6) [RHS<=3]` | #3269, #3324 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3313 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, PURPOSE<=6) [RHS<=3]` | #3276 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3347 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, LOCATION<=6) [RHS<=3]` | #3277 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3281 `MATERIAL <- (ID<=1, LENGTH<=40, PURPOSE<=6, REL-L<=6, RIVER<=6, TYPE<=6) [RHS<=3]` | #3290, #3317 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3293 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, REL-L<=0) [RHS<=3]` | #3282 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3339 `MATERIAL <- (LENGTH<=20, PURPOSE<=6, RIVER<=6, SPAN<=3, T-OR-D<=6, TYPE<=6) [RHS<=3]` | #3283, #3284 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #3327 `MATERIAL <- (LENGTH<=50, LOCATION<=6, REL-L<=1, SPAN<=3, TYPE<=6) [RHS<=3]` | #3285, #3329, #3336, #3346 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3288 `MATERIAL <- (ID<=1, LENGTH<=30, LOCATION<=6, PURPOSE<=6, TYPE<=6) [RHS<=3]` | #3323 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #3291 `MATERIAL <- (LENGTH<=10, LOCATION<=2, PURPOSE<=6, TYPE<=6) [RHS<=3]` | #3340 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3359 `MATERIAL <- (LENGTH<=0, LOCATION<=1, PURPOSE<=6) [RHS<=3]` | #3292, #3325, #3365, #3366 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #3362 `MATERIAL <- (ERECTED<=5, LENGTH<=30) [RHS<=3]` | #3300 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3304 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, RIVER<=1, SPAN<=5) [RHS<=3]` | #3303, #3305 | sbilanciata × 2 |
| RHS=MATERIAL, soglia 3 | #3349 `MATERIAL <- (CLEAR-G<=6, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=3, TYPE<=6) [RHS<=3]` | #3307 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #3332 `MATERIAL <- (ERECTED<=4, LENGTH<=60, REL-L<=0) [RHS<=3]` | #3312, #3333, #3334, #3355, #3357 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #3326 `MATERIAL <- (CLEAR-G<=6, LENGTH<=30, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #3338, #3343 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3509 `MATERIAL <- (ERECTED<=3, LENGTH<=60, LOCATION<=6) [RHS<=0]` | #3367, #3379, #3434, #3587 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #3370 `MATERIAL <- (ID<=1, LENGTH<=60, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #3368, #3399, #3405, #3419, #3430, #3441, #3448, #3462, #3482, #3494, #3540, #3573, #3588, #3623, #3657, #3667, #3676 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #3369 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #3391, #3522, #3562, #3645 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3371 `MATERIAL <- (ERECTED<=1, LENGTH<=60, SPAN<=3) [RHS<=0]` | #3384, #3440, #3496 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #3372 `MATERIAL <- (LENGTH<=20, LOCATION<=0, TYPE<=5) [RHS<=0]` | #3373, #3374, #3400, #3401, #3411, #3528, #3534, #3539, #3559 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #3678 `MATERIAL <- (ID<=1, LENGTH<=60, LOCATION<=0) [RHS<=0]` | #3376, #3380, #3385, #3402, #3404, #3426, #3427, #3447, #3523, #3567, #3613, #3614, #3615 | condizione ridondante × 13 |
| RHS=MATERIAL, soglia 0 | #3377 `MATERIAL <- (CLEAR-G<=6, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #3378, #3542, #3665 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3381 `MATERIAL <- (LENGTH<=40, PURPOSE<=6, RIVER<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #3483, #3506, #3556, #3579, #3580, #3582, #3583, #3598, #3608, #3654 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #3382 `MATERIAL <- (ERECTED<=6, LENGTH<=0, RIVER<=6) [RHS<=0]` | #3507, #3543, #3619 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #3383 `MATERIAL <- (ERECTED<=3, LENGTH<=30, RIVER<=6) [RHS<=0]` | #3437, #3499, #3544, #3575, #3673 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=MATERIAL, soglia 0 | #3424 `MATERIAL <- (ERECTED<=6, LENGTH<=60, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3386, #3403, #3487, #3679 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3413 `MATERIAL <- (ERECTED<=1, LOCATION<=6, REL-L<=0, SPAN<=5) [RHS<=0]` | #3387, #3421, #3517 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3412 `MATERIAL <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=5) [RHS<=0]` | #3388, #3409, #3410, #3414, #3420, #3422, #3518, #3643, #3644 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #3389 `MATERIAL <- (ERECTED<=6, LOCATION<=0, REL-L<=0) [RHS<=0]` | #3472, #3572, #3612, #3616 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3451 `MATERIAL <- (LENGTH<=40, LOCATION<=2, SPAN<=5, TYPE<=4) [RHS<=0]` | #3392, #3452, #3454, #3456, #3457, #3533, #3538, #3634, #3637, #3641, #3647, #3675 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #3406 `MATERIAL <- (ID<=1, LANES<=0.6, LENGTH<=60, SPAN<=5, TYPE<=3) [RHS<=0]` | #3394, #3460, #3498, #3511, #3520, #3537, #3622 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3395 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=60, REL-L<=0, TYPE<=5) [RHS<=0]` | #3459, #3502, #3527 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #3439 `MATERIAL <- (ERECTED<=6, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=0]` | #3396, #3470, #3557, #3577, #3586 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #3584 `MATERIAL <- (LANES<=0.6, LOCATION<=2, PURPOSE<=6, REL-L<=0, SPAN<=5, TYPE<=4) [RHS<=0]` | #3397, #3442, #3666 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3398 `MATERIAL <- (CLEAR-G<=6, ID<=1, LENGTH<=20, PURPOSE<=6) [RHS<=0]` | #3553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3417 `MATERIAL <- (LENGTH<=20, PURPOSE<=6, REL-L<=0, RIVER<=6) [RHS<=0]` | #3407, #3480, #3550, #3593, #3601, #3630, #3685 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #3408 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #3589 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3547 `MATERIAL <- (ERECTED<=5, LENGTH<=30, TYPE<=5) [RHS<=0]` | #3415, #3416, #3435, #3519, #3609 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #3453 `MATERIAL <- (LENGTH<=40, LOCATION<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #3423, #3458, #3500, #3501, #3633, #3635, #3636, #3638, #3639, #3640, #3648, #3674 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3617 `MATERIAL <- (ERECTED<=3, LENGTH<=10, REL-L<=6) [RHS<=0]` | #3428, #3429, #3481, #3488, #3526, #3531, #3671 | condizione ridondante × 7 |
| RHS=MATERIAL, soglia 0 | #3431 `MATERIAL <- (LENGTH<=40, LOCATION<=2, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #3432, #3658, #3672 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3433 `MATERIAL <- (LENGTH<=60, LOCATION<=0, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #3632, #3684 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3444 `MATERIAL <- (LENGTH<=60, LOCATION<=6, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #3467, #3473, #3503, #3505, #3549, #3607 | condizione ridondante × 6 |
| RHS=MATERIAL, soglia 0 | #3446 `MATERIAL <- (CLEAR-G<=6, LENGTH<=30, LOCATION<=3, PURPOSE<=6, SPAN<=5) [RHS<=0]` | #3524, #3555, #3594, #3668 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3510 `MATERIAL <- (LENGTH<=0, LOCATION<=0, SPAN<=5) [RHS<=0]` | #3449, #3450, #3525, #3529, #3532, #3536, #3552, #3649 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3455 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #3469, #3659 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #3568 `MATERIAL <- (ERECTED<=6, LENGTH<=20, REL-L<=6, SPAN<=5) [RHS<=0]` | #3461, #3485, #3521, #3663 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #3683 `MATERIAL <- (LANES<=0.6, LENGTH<=40, LOCATION<=4, TYPE<=4) [RHS<=0]` | #3463, #3464, #3474, #3476, #3513, #3551, #3564, #3590, #3592, #3611, #3631 | condizione ridondante × 11 |
| RHS=MATERIAL, soglia 0 | #3465 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #3561 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3468 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=20, REL-L<=6, SPAN<=5) [RHS<=0]` | #3495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3497 `MATERIAL <- (ERECTED<=0, REL-L<=0, RIVER<=6) [RHS<=0]` | #3471, #3546 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3477 `MATERIAL <- (ERECTED<=6, LENGTH<=20, RIVER<=6, SPAN<=5) [RHS<=0]` | #3554, #3558, #3662 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3478 `MATERIAL <- (ERECTED<=5, LENGTH<=30, RIVER<=6, SPAN<=5) [RHS<=0]` | #3484, #3514, #3570, #3681 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #3479 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=20, RIVER<=6, SPAN<=5) [RHS<=0]` | #3504, #3627, #3628 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3618 `MATERIAL <- (ERECTED<=3, LENGTH<=60, REL-L<=0) [RHS<=0]` | #3486, #3530, #3574 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #3605 `MATERIAL <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=60, TYPE<=5) [RHS<=0]` | #3489, #3560, #3599, #3680 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #3491 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=0]` | #3492 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3493 `MATERIAL <- (CLEAR-G<=6, LENGTH<=60, PURPOSE<=6, REL-L<=1, RIVER<=6, SPAN<=3) [RHS<=0]` | #3548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #3512 `MATERIAL <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=0]` | #3606, #3656 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3664 `MATERIAL <- (LENGTH<=20, REL-L<=0, TYPE<=3) [RHS<=0]` | #3535, #3621 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #3545 `MATERIAL <- (ERECTED<=6, LENGTH<=20, TYPE<=5) [RHS<=0]` | #3610 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3566 `MATERIAL <- (LENGTH<=20, PURPOSE<=6, SPAN<=3, TYPE<=3) [RHS<=0]` | #3597 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3682 `MATERIAL <- (ERECTED<=2, LENGTH<=30) [RHS<=0]` | #3569, #3596, #3653 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #3591 `MATERIAL <- (LANES<=0.6, LOCATION<=1, PURPOSE<=6, REL-L<=0, TYPE<=3) [RHS<=0]` | #3585 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #3651 `MATERIAL <- (CLEAR-G<=6, ERECTED<=6, ID<=1, LENGTH<=60, PURPOSE<=6) [RHS<=0]` | #3655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3718 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=6) [RHS<=6]` | #3686, #3725, #3737, #3738, #3743, #3762, #3776, #3843 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 6 | #3707 `SPAN <- (LENGTH<=60, LOCATION<=3, REL-L<=0) [RHS<=6]` | #3687, #3690, #3729, #3757, #3845 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3708 `SPAN <- (LENGTH<=40, LOCATION<=6, REL-L<=0) [RHS<=6]` | #3691 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3734 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #3693, #3794 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3694 `SPAN <- (ERECTED<=0, LANES<=0.6, LOCATION<=6) [RHS<=6]` | #3703, #3811, #3812, #3832, #3834 | condizione ridondante × 5 |
| RHS=SPAN, soglia 6 | #3804 `SPAN <- (ID<=1, LENGTH<=60, TYPE<=5) [RHS<=6]` | #3698, #3803 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3710 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=3, PURPOSE<=6, T-OR-D<=6) [RHS<=6]` | #3716, #3717, #3726, #3727, #3759, #3760, #3761, #3764, #3822, #3823, #3837, #3838, #3850 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=SPAN, soglia 6 | #3830 `SPAN <- (LANES<=0.6, LENGTH<=60) [RHS<=6]` | #3715 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3844 `SPAN <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6) [RHS<=6]` | #3730 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #3739 `SPAN <- (LENGTH<=20, REL-L<=0) [RHS<=6]` | #3740, #3741 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #3742 `SPAN <- (ID<=1, LENGTH<=60, RIVER<=6, T-OR-D<=6) [RHS<=6]` | #3784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3768 `SPAN <- (LOCATION<=0, PURPOSE<=5, REL-L<=6, T-OR-D<=6, TYPE<=6) [RHS<=6]` | #3769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3770 `SPAN <- (LENGTH<=60, LOCATION<=1) [RHS<=6]` | #3771, #3816, #3841 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #3833 `SPAN <- (ERECTED<=4, LANES<=0.6, LOCATION<=3, REL-L<=1) [RHS<=6]` | #3810, #3813 | condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #3861 `SPAN <- (ERECTED<=0, LANES<=0.6, LOCATION<=2) [RHS<=0]` | #3875, #3876, #3895 | condizione ridondante × 3 |
| RHS=SPAN, soglia 0 | #3865 `SPAN <- (ID<=1, LENGTH<=0, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #3915, #3964, #4021, #4039 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #3882 `SPAN <- (ERECTED<=6, LENGTH<=0, RIVER<=6) [RHS<=0]` | #3900, #3977, #4024, #4062 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=SPAN, soglia 0 | #3889 `SPAN <- (ERECTED<=0, LOCATION<=2, REL-L<=0) [RHS<=0]` | #3943, #4001, #4038 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4088 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #4130 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4089 `REL-L <- (ID<=2, LENGTH<=60, MATERIAL<=4, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #4135 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4091 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4092 `REL-L <- (LENGTH<=40, PURPOSE<=6, RIVER<=6, SPAN<=5, T-OR-D<=6) [RHS<=2]` | #4181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4095 `REL-L <- (ID<=1, LENGTH<=60, RIVER<=6, SPAN<=5) [RHS<=2]` | #4240 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4152 `REL-L <- (ERECTED<=2, LOCATION<=6, PURPOSE<=6, SPAN<=6) [RHS<=2]` | #4096 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4230 `REL-L <- (LENGTH<=10, PURPOSE<=6) [RHS<=2]` | #4097, #4121 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4098 `REL-L <- (ID<=1, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #4205 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4100 `REL-L <- (CLEAR-G<=6, LANES<=0.6, RIVER<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4101 `REL-L <- (ID<=1, LENGTH<=30, RIVER<=6) [RHS<=2]` | #4226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4103 `REL-L <- (LENGTH<=0, LOCATION<=6, TYPE<=6) [RHS<=2]` | #4210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4104 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #4211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4105 `REL-L <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #4151, #4168 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4106 `REL-L <- (CLEAR-G<=6, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4177, #4197 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4241 `REL-L <- (ERECTED<=2, LENGTH<=60) [RHS<=2]` | #4107, #4161, #4238 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #4109 `REL-L <- (LANES<=0.6, LENGTH<=30, RIVER<=6, TYPE<=6) [RHS<=2]` | #4242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4169 `REL-L <- (LENGTH<=40, LOCATION<=6, SPAN<=5, TYPE<=6) [RHS<=2]` | #4112 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4196 `REL-L <- (ID<=1, LANES<=0.6, LOCATION<=4, MATERIAL<=4, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4113 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4114 `REL-L <- (LANES<=0.6, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #4129 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4144 `REL-L <- (LANES<=0.6, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #4115, #4131, #4175 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #4116 `REL-L <- (CLEAR-G<=6, ID<=1, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #4198 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4150 `REL-L <- (LENGTH<=10, MATERIAL<=2, SPAN<=5) [RHS<=2]` | #4122, #4132, #4213 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #4123 `REL-L <- (CLEAR-G<=6, LENGTH<=20, SPAN<=5, TYPE<=5) [RHS<=2]` | #4195 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4124 `REL-L <- (ERECTED<=6, RIVER<=6, SPAN<=6, TYPE<=4) [RHS<=2]` | #4201 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4125 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4165, #4179 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4126 `REL-L <- (LANES<=0.6, LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4192, #4236 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4127 `REL-L <- (ERECTED<=6, LENGTH<=60, MATERIAL<=4, PURPOSE<=6) [RHS<=2]` | #4216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4133 `REL-L <- (LENGTH<=60, LOCATION<=6, MATERIAL<=4) [RHS<=2]` | #4190 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4141 `REL-L <- (ERECTED<=6, LOCATION<=6, T-OR-D<=6, TYPE<=4) [RHS<=2]` | #4182 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4149 `REL-L <- (ERECTED<=5, LOCATION<=4, MATERIAL<=4, T-OR-D<=6) [RHS<=2]` | #4154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4209 `REL-L <- (ID<=1, LENGTH<=20, TYPE<=6) [RHS<=2]` | #4153, #4178 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4193 `REL-L <- (LENGTH<=60, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #4155, #4157 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4156 `REL-L <- (ERECTED<=2, PURPOSE<=6, RIVER<=6, T-OR-D<=6) [RHS<=2]` | #4229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4160 `REL-L <- (ERECTED<=6, SPAN<=5, TYPE<=4) [RHS<=2]` | #4176 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4183 `REL-L <- (LENGTH<=40, LOCATION<=6, PURPOSE<=6, SPAN<=5) [RHS<=2]` | #4167 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4232 `REL-L <- (LENGTH<=30, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #4180, #4207 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #4202 `REL-L <- (ERECTED<=5, LOCATION<=1) [RHS<=2]` | #4186 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #4187 `REL-L <- (ERECTED<=0, ID<=1, LOCATION<=6) [RHS<=2]` | #4219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4188 `REL-L <- (ERECTED<=5, LOCATION<=3, T-OR-D<=6) [RHS<=2]` | #4227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4189 `REL-L <- (ERECTED<=2, LOCATION<=4, T-OR-D<=6) [RHS<=2]` | #4228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4194 `REL-L <- (LENGTH<=30, MATERIAL<=4, PURPOSE<=6, T-OR-D<=6) [RHS<=2]` | #4206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4200 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=6, T-OR-D<=6) [RHS<=2]` | #4214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #4237 `REL-L <- (ERECTED<=6, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #4218 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4256 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=3, PURPOSE<=6, SPAN<=6, TYPE<=5) [RHS<=1]` | #4243, #4257, #4258, #4300, #4301, #4302, #4329, #4330, #4331, #4333, #4391, #4392, #4401, #4417, #4418, #4428, #4430 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 8 |
| RHS=REL-L, soglia 1 | #4244 `REL-L <- (LENGTH<=20, LOCATION<=6, MATERIAL<=4, TYPE<=5) [RHS<=1]` | #4261, #4271, #4290, #4291, #4292, #4318, #4337, #4395 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 1 | #4287 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=4) [RHS<=1]` | #4247, #4263, #4282, #4283, #4406, #4438 | condizione ridondante × 6 |
| RHS=REL-L, soglia 1 | #4264 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=3, T-OR-D<=6, TYPE<=4) [RHS<=1]` | #4248, #4265, #4266, #4278, #4312, #4313, #4314, #4324, #4325, #4326, #4334, #4340, #4341, #4342, #4343, #4355, #4356, #4363, #4364, #4371, #4374, #4375, #4376, #4377, #4420, #4442, #4443, #4444, #4445, #4447 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=REL-L, soglia 1 | #4249 `REL-L <- (LENGTH<=20, LOCATION<=6, TYPE<=4) [RHS<=1]` | #4322, #4323, #4359, #4387, #4460 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=REL-L, soglia 1 | #4250 `REL-L <- (LENGTH<=10, LOCATION<=5, TYPE<=5) [RHS<=1]` | #4457, #4461, #4467 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #4251 `REL-L <- (LENGTH<=0, LOCATION<=6, TYPE<=5) [RHS<=1]` | #4464 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4252 `REL-L <- (ERECTED<=2, ID<=1, LANES<=0.6, LOCATION<=5, MATERIAL<=2, T-OR-D<=6) [RHS<=1]` | #4275, #4298, #4470 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4471 `REL-L <- (ID<=1, LENGTH<=20, LOCATION<=2) [RHS<=1]` | #4253, #4386 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #4262 `REL-L <- (LENGTH<=0, MATERIAL<=4, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #4274, #4396 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4267 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=2, T-OR-D<=6, TYPE<=5) [RHS<=1]` | #4339, #4378, #4408, #4446 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #4269 `REL-L <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=6, TYPE<=5) [RHS<=1]` | #4327 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4284 `REL-L <- (ID<=1, LANES<=0.6, LOCATION<=0) [RHS<=1]` | #4270, #4367, #4449 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #4352 `REL-L <- (ERECTED<=3, LANES<=0.6, LOCATION<=1) [RHS<=1]` | #4285, #4286, #4412 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #4361 `REL-L <- (LANES<=0.6, LENGTH<=10, RIVER<=6, TYPE<=5) [RHS<=1]` | #4303, #4304, #4473 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4452 `REL-L <- (ERECTED<=0, LOCATION<=1) [RHS<=1]` | #4316, #4321, #4366, #4414, #4469 | condizione ridondante × 5 |
| RHS=REL-L, soglia 1 | #4320 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LOCATION<=0, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #4427 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4328 `REL-L <- (ID<=1, LENGTH<=0, TYPE<=5) [RHS<=1]` | #4388, #4439 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #4348 `REL-L <- (ID<=2, LENGTH<=20, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=1]` | #4338, #4419 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4345 `REL-L <- (LENGTH<=60, LOCATION<=0, SPAN<=5) [RHS<=1]` | #4358 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4346 `REL-L <- (ID<=1, LANES<=0.6, LOCATION<=1, TYPE<=4) [RHS<=1]` | #4403 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4435 `REL-L <- (ERECTED<=5, LOCATION<=1, TYPE<=5) [RHS<=1]` | #4385, #4415 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #4398 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=6, TYPE<=5) [RHS<=1]` | #4450 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #4436 `REL-L <- (ERECTED<=6, LOCATION<=1, TYPE<=4) [RHS<=1]` | #4410, #4465 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #4425 `REL-L <- (ERECTED<=6, ID<=1, LANES<=0.6, LOCATION<=2, T-OR-D<=6) [RHS<=1]` | #4437 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #4462 `REL-L <- (LENGTH<=20, LOCATION<=0, RIVER<=1, TYPE<=5) [RHS<=1]` | #4463 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4608 `REL-L <- (LENGTH<=0, LOCATION<=0, SPAN<=5) [RHS<=0]` | #4481, #4486, #4498, #4500, #4534, #4535, #4551, #4560, #4561, #4563, #4565, #4580, #4592, #4593, #4621, #4623, #4637, #4638, #4643, #4647, #4652, #4679, #4695, #4696, #4724, #4757, #4805, #4806 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #4483 `REL-L <- (LENGTH<=60, LOCATION<=0, TYPE<=4) [RHS<=0]` | #4484, #4485, #4518, #4519, #4536, #4537, #4538, #4774, #4820 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #4487 `REL-L <- (ERECTED<=6, ID<=1, LANES<=0.6, LOCATION<=2, MATERIAL<=4, T-OR-D<=6) [RHS<=0]` | #4603, #4629, #4630, #4654, #4784, #4785 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #4557 `REL-L <- (LENGTH<=20, LOCATION<=6, SPAN<=3, TYPE<=4) [RHS<=0]` | #4497, #4501, #4516, #4548, #4555, #4558, #4559, #4562, #4564, #4566, #4567, #4599, #4624, #4635, #4636, #4639, #4640, #4641, #4653, #4666, #4673, #4702, #4703, #4722, #4723, #4728, #4758, #4814 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=REL-L, soglia 0 | #4556 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=10, RIVER<=6, TYPE<=5) [RHS<=0]` | #4744 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4572 `REL-L <- (LANES<=0.6, LENGTH<=10, LOCATION<=2, MATERIAL<=2) [RHS<=0]` | #4619, #4622, #4736, #4755, #4780 | condizione ridondante × 5 |
| RHS=REL-L, soglia 0 | #4581 `REL-L <- (ID<=1, LENGTH<=60, LOCATION<=2, MATERIAL<=4) [RHS<=0]` | #4610, #4694, #4777, #4813 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #4818 `REL-L <- (LANES<=0.6, LENGTH<=20, LOCATION<=4, TYPE<=5) [RHS<=0]` | #4665, #4684, #4711, #4730, #4747, #4772, #4773, #4819 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4731 `REL-L <- (CLEAR-G<=6, LENGTH<=20, LOCATION<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #4735, #4800 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #4748 `REL-L <- (LANES<=0.6, LENGTH<=20, LOCATION<=6, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #4771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #4809 `REL-L <- (CLEAR-G<=6, LANES<=0.6, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #4810 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 6 | #4939 `TYPE <- (ERECTED<=1, LOCATION<=1, PURPOSE<=6) [RHS<=6]` | #4824, #4858, #4870, #4901, #4902, #4930 | condizione ridondante × 6 |
| RHS=TYPE, soglia 6 | #4826 `TYPE <- (ID<=2, LANES<=0.6, LOCATION<=0, MATERIAL<=2) [RHS<=6]` | #4864, #4999 | condizione ridondante × 2 |
| RHS=TYPE, soglia 6 | #4932 `TYPE <- (ERECTED<=0, LANES<=0.6, REL-L<=0) [RHS<=6]` | #4831, #4891, #4943, #4958, #4962 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 0 | #5349 `TYPE <- (CLEAR-G<=6, ID<=2, LANES<=0.6, LOCATION<=0, MATERIAL<=2) [RHS<=0]` | #5287 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 3230 | `MATERIAL <- (TYPE<=6) [RHS<=5]` | 568 |
| 3233 | `MATERIAL <- (SPAN<=6) [RHS<=5]` | 711 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 57.98%; il minimo è 57.98%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5381 a 3862 regole riduce il termine quadratico di circa **1.9 volte** ((5381/3862)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 3347 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_56_5/soglia_6/rfd_potate_bridges_56_5_soglia_6.csv`
